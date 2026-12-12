#!/usr/bin/env python3
"""Serial, rate-limited path probe driven by a programme's wordlist.

The list path and its sha256 come from the programme's SYSTEM-MAP.md WORDLISTS
section, never from a flag. The runner refuses to start when the sha on disk
differs from the sha in the map, which is what makes the map the single place
of record.

    python3 wordlists/fuzz_paths.py --root . --programme superdrug \
        --base https://api.superdrug.com/api/v2/sd --limit 12 --rps 0.8

Every row records status, byte count, body sha256 and a classification:
  app      - a JSON/empty body: the application answered
  edge     - the Akamai "Access Denied" page: the edge refused the client
  other    - anything else, kept for reading
A run stops on the first `edge` answer unless --continue-on-edge is given,
because the estate's rule is: after an edge refusal, stop.
"""

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

EDGE_MARKERS = (b"errors.edgesuite.net", b"Access Denied")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def map_entry(root, programme):
    path = os.path.join(root, "programmes", programme, "SYSTEM-MAP.md")
    text = open(path, "r", encoding="utf-8", errors="replace").read()
    m = re.search(r"(wordlists/targets/%s/TARGET\.txt)\D+?([0-9a-f]{64})" % re.escape(programme), text)
    if not m:
        raise SystemExit("REFUSE: %s carries no WORDLISTS line for %s" % (path, programme))
    return m.group(1), m.group(2)


PARAM_DEFAULTS = {"baseSiteId": "sd", "site": "sd"}


def substitute(path):
    """Fill {param} templates with a benign value so the route is reached."""
    def rep(m):
        name = m.group(1)
        return PARAM_DEFAULTS.get(name, "1")
    return re.sub(r"\{([A-Za-z0-9_]+)\}", rep, path)


def classify(status, body):
    if status == 403 and any(m in body for m in EDGE_MARKERS):
        return "edge"
    if body[:1] in (b"{", b"[") or body == b"":
        return "app"
    if b"<html" in body[:200].lower() or b"<!doctype" in body[:200].lower():
        return "html"
    return "other"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--programme", required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--only-from", default=None, help="restrict to lines of this file (map sha still enforced)")
    ap.add_argument("--rps", type=float, default=0.8, help="requests per second (0.8 = 1.25s apart)")
    ap.add_argument("--timeout", type=float, default=15.0)
    ap.add_argument("--ua", default="intigriti-0xtefasoliman-recon/1.0")
    ap.add_argument("--attribution", default="0xtefasoliman")
    ap.add_argument("--out", default=None)
    ap.add_argument("--continue-on-edge", action="store_true")
    ap.add_argument("--method", default="GET", help="GET, HEAD or OPTIONS only")
    ap.add_argument("--body", default=None, help="refused unless --parse-error-probe")
    ap.add_argument("--parse-error-probe", action="store_true",
                    help="send a deliberately malformed body so the parser rejects it before any handler runs")
    a = ap.parse_args()

    # ---- the body rule (playbooks/anonymous-path-walk.md, step 6) ----
    m = a.method.upper()
    if m not in ("GET", "HEAD", "OPTIONS") and not (m == "POST" and a.parse_error_probe):
        raise SystemExit(
            "REFUSE: method %s is not sent by this instrument. A well-formed object body can execute - "
            "on api.superdrug.com a probe body created a cart (201) and wrote agreements (200). "
            "Writes need a named authorization, a read-back and a cleanup plan, not a flag." % m)
    if a.body is not None and not a.parse_error_probe:
        raise SystemExit(
            "REFUSE: refusing to attach a body. A well-formed JSON object with unknown properties can write "
            "rather than fail. If you need to learn whether a route exists, use --parse-error-probe, which sends "
            "a body the parser cannot accept.")
    body = b"{" if a.parse_error_probe else None

    rel, want = map_entry(a.root, a.programme)
    disk = sha256_file(os.path.join(a.root, rel))
    if disk != want:
        raise SystemExit("REFUSE: sha mismatch for %s\n  map  %s\n  disk %s" % (rel, want, disk))
    words = [l.rstrip("\n") for l in open(os.path.join(a.root, rel), encoding="utf-8") if l.strip()]
    # a path run uses path lines only; parameter lines belong to a parameter run
    words = [w for w in words if w.startswith("/")]
    if a.only_from:
        allow = {l.strip() for l in open(a.only_from, encoding="utf-8") if l.strip()}
        words = [w for w in words if w in allow]
    words = [substitute(w) for w in words]

    out = a.out or "/tmp/fuzz-%s-%s.jsonl" % (a.programme, datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    gap = 1.0 / a.rps
    rows = []
    print("list=%s sha=%s lines=%d base=%s rps=%s out=%s" % (rel, disk, len(words), a.base, a.rps, out))
    with open(out, "w", encoding="utf-8") as f:
        for w in words[a.offset: a.offset + a.limit]:
            url = a.base.rstrip("/") + "/" + w.lstrip("/")
            req = urllib.request.Request(url, data=body, method=m, headers={
                "User-Agent": a.ua,
                "X-Intigriti-Username": a.attribution,
                "Accept": "application/json, text/plain, */*",
            })
            t0 = time.time()
            try:
                with urllib.request.urlopen(req, timeout=a.timeout) as r:
                    status, body = r.status, r.read()
            except urllib.error.HTTPError as e:
                status, body = e.code, e.read()
            except Exception as e:
                status, body = 0, str(e).encode()
            kind = classify(status, body)
            row = dict(ts=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                       path=w, url=url, status=status, bytes=len(body),
                       body_sha256=hashlib.sha256(body).hexdigest()[:16],
                       kind=kind, ms=int((time.time() - t0) * 1000))
            rows.append(row)
            f.write(json.dumps(row) + "\n")
            f.flush()
            print("%-4s %-6s %5d %s" % (status, kind, row["bytes"], w))
            if kind == "edge" and not a.continue_on_edge:
                print("STOP: edge refusal at %s; not sending the rest of the list" % w)
                break
            time.sleep(gap)
    print("wrote %s (%d rows)" % (out, len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
