#!/usr/bin/env python3
"""Build the estate wordlists: one MASTER.txt and one TARGET.txt per programme.

Every output line is traceable to a source: the .provenance.tsv sidecar maps
token -> comma-separated source ids, and the .meta.json carries sha256, line
count, per-source counts, generated_at and the git sha the run was made at.

Run from the repository root:

    python3 wordlists/build.py                 # fetch/cache sources, rebuild everything
    python3 wordlists/build.py --check         # prove every TARGET is a subset of MASTER
    python3 wordlists/build.py --offline       # use the cache only, no network

Exit codes: 0 ok, 1 check failed, 2 a required source is missing offline.
"""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone

MAX_LINE = 128

# ---------------------------------------------------------------- sources
# id, kind (path | param), public (True = public corpus, False = target-derived),
# url, cache file, programme (None for public)
SOURCES = [
    dict(id="seclists-api-endpoints", kind="path", public=True,
         url="https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/api/api-endpoints.txt",
         cache="seclists-api-endpoints.txt"),
    dict(id="seclists-api-objects", kind="path", public=True,
         url="https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/api/objects.txt",
         cache="seclists-api-objects.txt"),
    dict(id="seclists-burp-parameter-names", kind="param", public=True,
         url="https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/burp-parameter-names.txt",
         cache="seclists-burp-parameter-names.txt"),
    dict(id="seclists-common", kind="path", public=True,
         url="https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/common.txt",
         cache="seclists-common.txt"),
    dict(id="seclists-raft-medium-directories", kind="path", public=True,
         url="https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/raft-medium-directories.txt",
         cache="seclists-raft-medium-directories.txt"),
    dict(id="seclists-graphql", kind="path", public=True,
         url="https://raw.githubusercontent.com/danielmiessler/SecLists/master/Discovery/Web-Content/graphql.txt",
         cache="seclists-graphql.txt"),
    dict(id="assetnote-apiroutes-2026-02-27", kind="path", public=True,
         url="https://wordlists-cdn.assetnote.io/data/automated/httparchive_apiroutes_2026_02_27.txt",
         cache="assetnote-apiroutes.txt"),
    dict(id="assetnote-parameters-2026-02-27", kind="param", public=True,
         url="https://wordlists-cdn.assetnote.io/data/automated/httparchive_parameters_top_1m_2026_02_27.txt",
         cache="assetnote-parameters.txt"),
]

TARGETS = {
    "superdrug": [
        dict(id="superdrug-occ-paths-238", kind="path", file="_targets/superdrug/occ-paths.txt"),
        dict(id="superdrug-api-docs-parameters", kind="param", file="_targets/superdrug/occ-params.txt"),
    ],
    "shopify": [
        dict(id="shopify-admin-persisted-operations", kind="term", file="_targets/shopify/ops-raw.json"),
        dict(id="shopify-robots-routes", kind="path", file="_targets/shopify/endpoints.txt"),
    ],
}


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_sha(root):
    try:
        out = subprocess.run(["git", "-C", root, "rev-parse", "HEAD"],
                             capture_output=True, text=True, timeout=10)
        if out.returncode == 0:
            return out.stdout.strip()
    except Exception:
        pass
    return None


def clean(token):
    """Return the token, or None when it must be dropped."""
    t = token.strip()
    if not t or t.startswith("#"):
        return None
    if len(t) > MAX_LINE:
        return None
    # printable ASCII, no whitespace: a fuzz word, not a sentence
    if any(c < "!" or c > "~" for c in t):
        return None
    return t


def fetch(src, cache_dir, offline):
    path = os.path.join(cache_dir, src["cache"])
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    if offline:
        raise SystemExit("offline and missing cache: " + path)
    os.makedirs(cache_dir, exist_ok=True)
    tmp = path + ".part"
    urllib.request.urlretrieve(src["url"], tmp)
    os.replace(tmp, path)
    return path


def read_terms(path, kind):
    """Yield cleaned tokens from a plain-text source."""
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        for line in f:
            t = clean(line)
            if t:
                yield t


def read_json_terms(path):
    """Shopify persisted operations: operation names and variable keys."""
    with open(path, "r", encoding="utf-8") as f:
        doc = json.load(f)
    for row in doc.get("unique", []):
        name = clean(row.get("name", ""))
        if name:
            yield name
        for var in row.get("vars", []):
            v = clean(var)
            if v:
                yield v


def add(terms, token, source_id, prov):
    terms.add(token)
    prov.setdefault(token, set()).add(source_id)


def path_tokens(path):
    """Segments and path-parameter names of a path template."""
    out = set()
    for seg in path.strip("/").split("/"):
        if not seg:
            continue
        out.add(seg)
        if seg.startswith("{") and seg.endswith("}"):
            out.add(seg[1:-1])
    return out


def camel_split(token):
    out, cur = [], ""
    for ch in token:
        if ch.isupper() and cur and not cur[-1].isupper():
            out.append(cur)
            cur = ch
        else:
            cur += ch
    if cur:
        out.append(cur)
    return out


def write_list(path, tokens, prov, meta):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    ordered = sorted(tokens)
    body = "\n".join(ordered) + ("\n" if ordered else "")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    with open(path + ".provenance.tsv", "w", encoding="utf-8", newline="\n") as f:
        for t in ordered:
            f.write("%s\t%s\n" % (t, ",".join(sorted(prov.get(t, [])))))
    meta["path"] = path
    meta["sha256"] = sha256_bytes(body.encode("utf-8"))
    meta["line_count"] = len(ordered)
    with open(path + ".meta.json", "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=2, sort_keys=True)
        f.write("\n")
    return meta


def build(root, out, cache, offline, only=None):
    master_terms, master_prov = set(), {}
    source_rows = []
    for src in SOURCES:
        p = fetch(src, cache, offline)
        raw = sum(1 for _ in open(p, "r", encoding="utf-8", errors="replace"))
        kept = 0
        for t in read_terms(p, src["kind"]):
            add(master_terms, t, src["id"], master_prov)
            kept += 1
        source_rows.append(dict(id=src["id"], kind=src["kind"], public=True,
                                url=src["url"], cache=src["cache"],
                                cache_sha256=sha256_file(p),
                                raw_lines=raw, kept_lines=kept))

    # target-derived sources also enter MASTER, so every TARGET is a subset of it
    target_terms = {}
    for prog, inputs in TARGETS.items():
        if only and prog not in only:
            continue
        terms, prov = set(), {}
        for inp in inputs:
            path = os.path.join(out, inp["file"])
            if not os.path.exists(path):
                raise SystemExit("missing target source: " + path)
            n = 0
            if inp["file"].endswith(".json"):
                it = read_json_terms(path)
            else:
                it = read_terms(path, inp["kind"])
            for t in it:
                add(terms, t, inp["id"], prov)
                add(master_terms, t, inp["id"], master_prov)
                n += 1
            source_rows.append(dict(id=inp["id"], kind=inp["kind"], public=False,
                                    programme=prog, file=inp["file"],
                                    file_sha256=sha256_file(path), kept_lines=n))
        target_terms[prog] = (terms, prov)

    gsha = git_sha(root)
    meta = dict(
        generated_at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
        git_sha=gsha,
        git_sha_note=None if gsha else "not a git checkout at generation time; re-run inside the repo to fill",
        max_line_length=MAX_LINE,
        sources=source_rows,
    )
    m = write_list(os.path.join(out, "MASTER.txt"), master_terms, master_prov, dict(meta))
    print("MASTER.txt lines=%d sha256=%s" % (m["line_count"], m["sha256"]))

    for prog, (terms, prov) in target_terms.items():
        # subset-plus-target-terms: target terms, plus any MASTER token that is
        # already a segment or parameter of this target's own paths
        surface = set()
        for t in terms:
            if t.startswith("/") or "{" in t:
                surface |= path_tokens(t)
            surface |= set(camel_split(t))
        extra = {t for t in master_terms if t in surface}
        final = set(terms) | extra
        prov2 = {t: set(prov.get(t, [])) for t in final}
        for t in extra:
            prov2.setdefault(t, set()).add("master-surface-match")
        tmeta = dict(meta)
        tmeta["programme"] = prog
        tmeta["master_sha256"] = m["sha256"]
        tmeta["master_line_count"] = m["line_count"]
        tmeta["derivation"] = "target terms + MASTER tokens matching the target's own path segments and parameter names"
        tm = write_list(os.path.join(out, "targets", prog, "TARGET.txt"), final, prov2, tmeta)
        print("%-10s TARGET.txt lines=%d sha256=%s" % (prog, tm["line_count"], tm["sha256"]))
    return m


def check(out):
    master_path = os.path.join(out, "MASTER.txt")
    if not os.path.exists(master_path):
        print("REFUSE: no MASTER.txt at " + master_path)
        return 1
    with open(master_path, "r", encoding="utf-8") as f:
        master = {line.rstrip("\n") for line in f if line.strip()}
    bad = 0
    targets_dir = os.path.join(out, "targets")
    for prog in sorted(os.listdir(targets_dir)):
        tpath = os.path.join(targets_dir, prog, "TARGET.txt")
        if not os.path.exists(tpath):
            print("FAIL %s: no TARGET.txt" % prog)
            bad += 1
            continue
        with open(tpath, "r", encoding="utf-8") as f:
            lines = [l.rstrip("\n") for l in f if l.strip()]
        outside = [l for l in lines if l not in master]
        meta = json.load(open(tpath + ".meta.json"))
        disk = sha256_file(tpath)
        sha_ok = disk == meta["sha256"]
        print("%s: %d lines, %d outside MASTER, sha %s" %
              (prog, len(lines), len(outside), "ok" if sha_ok else "MISMATCH"))
        if outside or not sha_ok:
            bad += 1
            for l in outside[:5]:
                print("   outside: %r" % l)
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd(), help="repository root")
    ap.add_argument("--out", default=None, help="output dir (default <root>/wordlists)")
    ap.add_argument("--cache", default=None, help="source cache dir (default <out>/_sources)")
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", default=None, help="comma-separated programme names")
    a = ap.parse_args()
    out = a.out or os.path.join(a.root, "wordlists")
    cache = a.cache or os.path.join(out, "_sources")
    if a.check:
        return check(out)
    only = set(a.only.split(",")) if a.only else None
    build(a.root, out, cache, a.offline, only)
    return 0


if __name__ == "__main__":
    sys.exit(main())
