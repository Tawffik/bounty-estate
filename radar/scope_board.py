#!/usr/bin/env python3
"""radar/scope_board.py - the programme board the radar reads from the scope dumps.

Reads the platform scope snapshots under `_ingest/scopes/<platform>/<stamp>.jsonl`
(the `scope:*` sources registered in `_ingest/sources.json`) and writes one board.

Why this file exists: `radar/programme_board.py` ranks the 74 programmes a
hand-kept ranking file names. `_ingest/scopes/` holds the platform's own
programme list. Nothing joined the two, so the larger collection fed no board.

Design rules it inherits from the estate:
  * never edit the output by hand - regenerate, and `--check` fails when the
    committed board and the inputs disagree
  * a source with zero records is printed on the face of the board with the
    reason, not quietly dropped and not counted as clean
  * a field the snapshot does not carry is `missing`, never inferred
  * `access` answers one question - do we hold a working account on the platform - and the
    programme's own visibility is `programme_status`, a separate column

Usage:
    python3 radar/scope_board.py --repo . --write
    python3 radar/scope_board.py --repo . --check
"""

import argparse
import glob
import hashlib
import json
import os
import re
import sys

OUT_MD = "radar/SCOPE-BOARD.md"
OUT_JSON = "radar/scope-board.json"

# Registered in _ingest/sources.json. `blocked` means the source is registered and
# holds nothing; the board prints that line so the gap is visible.
PLATFORMS = [
    ("hackerone", "scope:hackerone"),
    ("bugcrowd", "scope:bugcrowd"),
    ("intigriti", "scope:intigriti"),
    ("yeswehack", "scope:yeswehack"),
]

# `access` answers one question: do we hold a working account on the platform. It is not the programme's own
# visibility - a public programme nobody can sign in to is not access to it - so the snapshot's `status` goes to
# `programme_status` instead. Ruling by main, 2026-12-09, and the source is `_shared/ACCOUNTS.md`: HackerOne and
# Bugcrowd are verified signed in there, Intigriti's sign-in has been refused since 2026-12-09 14:44 (the stored
# password is rejected at the authenticator step), and the file carries no YesWeHack row at all. Neither platform
# on this board therefore holds a working account, and every row reads `missing`.
ACCOUNTS_HELD = {}  # platform -> the evidence line for holding a working account; empty means none does
ACCESS_SOURCE = "_shared/ACCOUNTS.md"


def norm(s):
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


def load_source(repo, platform):
    """Latest snapshot for one platform. Returns (stamp, records, path)."""
    paths = sorted(glob.glob(os.path.join(repo, "_ingest", "scopes", platform, "*.jsonl")))
    if not paths:
        return None, [], None
    path = paths[-1]
    records = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    stamp = re.sub(r"\.jsonl$", "", os.path.basename(path))
    return stamp, records, path


def estate_slugs(repo):
    """Programme folders the estate already works, as normalised keys."""
    base = os.path.join(repo, "programmes")
    if not os.path.isdir(base):
        return {}
    out = {}
    for name in sorted(os.listdir(base)):
        full = os.path.join(base, name)
        if os.path.isdir(full) and os.path.isfile(os.path.join(full, "STATE.md")):
            out[norm(name)] = name
        elif os.path.isdir(full):
            out[norm(name)] = name
    return out


def money(m):
    if isinstance(m, (int, float)):
        return {"value": m, "currency": "?"}
    if not isinstance(m, dict):
        return None
    v = m.get("value")
    if v is None:
        return None
    return {"value": v, "currency": m.get("currency") or "?"}


def row(rec, platform):
    d = rec.get("data") or {}
    targets = d.get("targets") or {}
    in_scope = targets.get("in_scope") or []
    out_scope = targets.get("out_of_scope") or []
    # Access: one meaning only - do we hold a working account on the platform (ACCOUNTS_HELD above). The
    # programme's own visibility is carried separately as `programme_status`, which is `None` where the
    # snapshot does not hold it (the intigriti flatten drops tacRequired/confidentiality_level).
    access = "held" if platform in ACCOUNTS_HELD else "missing"
    first = None
    for t in in_scope:
        cand = t.get("target") or t.get("endpoint") or t.get("asset_identifier")
        if cand:
            first = cand
            break
    return {
        "name": d.get("name"),
        "platform": d.get("platform") or platform,
        "handle": d.get("handle"),
        "url": d.get("url"),
        "status": d.get("status"),
        "programme_status": d.get("status"),
        "min_bounty": money(d.get("min_bounty")),
        "max_bounty": money(d.get("max_bounty")),
        "target_count": d.get("target_count"),
        "in_scope_count": len(in_scope),
        "out_of_scope_count": len(out_scope),
        "first_asset": first,
        "access": access,
        "record_hash": rec.get("content_hash"),
        "fetched_at": rec.get("fetched_at"),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    repo = args.repo

    sources = []
    rows = []
    for platform, source_id in PLATFORMS:
        stamp, records, path = load_source(repo, platform)
        if not records:
            sources.append({
                "platform": platform, "source_id": source_id, "stamp": stamp,
                "records": 0, "status": "blocked",
                "reason": ("no snapshot under _ingest/scopes/%s/ - registered in "
                           "_ingest/sources.json with 0 records" % platform),
            })
            continue
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        sources.append({
            "platform": platform, "source_id": source_id, "stamp": stamp,
            "records": len(records), "status": "live", "path": path, "sha256": sha,
        })
        for rec in records:
            rows.append(row(rec, platform))

    slugs = estate_slugs(repo)
    for r in rows:
        keys = [norm(r["handle"]), norm(r["name"])]
        hit = None
        for k in keys:
            if k and k in slugs:
                hit = slugs[k]
                break
        r["estate_slug"] = hit

    pays = [r for r in rows if (r["max_bounty"] or {}).get("value")]
    held_access = [r for r in rows if r["access"] == "held"]
    missing_access = [r for r in rows if r["access"] == "missing"]
    status_public = [r for r in rows if (r["programme_status"] or "") == "public"]
    status_unknown = [r for r in rows if not r["programme_status"]]
    joined = [r for r in rows if r["estate_slug"]]

    # The queue: a platform we can sign in to first, then pays, then the widest named surface.
    def rank(r):
        return (
            0 if r["access"] == "held" else 1,
            0 if (r["max_bounty"] or {}).get("value") else 1,
            -((r["max_bounty"] or {}).get("value") or 0),
            -(r["in_scope_count"] or 0),
            r["name"] or "",
        )

    queue = sorted(rows, key=rank)

    doc = {
        "board": "programmes the scope dumps hold, ordered for a first testable surface",
        "generated_by": "radar/scope_board.py",
        "sources": sources,
        "counts": {
            "rows": len(rows),
            "pays": len(pays),
            "access_held": len(held_access),
            "access_missing": len(missing_access),
            "programme_status_public": len(status_public),
            "programme_status_unknown": len(status_unknown),
            "joined_to_estate": len(joined),
            "sources_live": sum(1 for s in sources if s["status"] == "live"),
            "sources_blocked": sum(1 for s in sources if s["status"] != "live"),
        },
        "queue": queue,
    }

    L = []
    L.append("# SCOPE BOARD - the programmes the scope dumps hold, and which to open first")
    L.append("")
    L.append("Generated by `radar/scope_board.py` from `_ingest/scopes/*/*.jsonl`. Never edit by hand:")
    L.append("regenerate with `--write`. `--check` fails when this file and the inputs disagree.")
    L.append("")
    L.append("**What this is.** Every programme row the estate's platform snapshots carry, one row each,")
    L.append("ordered so the top of the list is the nearest first testable surface: a platform we hold a")
    L.append("working account on, then pays, then the widest named scope.")
    L.append("")
    L.append("**What `access` means.** One question: do we hold a working account on the platform. It is not the")
    L.append("programme's own visibility, which is the separate `programme status` column - a public programme")
    L.append("nobody can sign in to is not access to it. Read from `%s`, and no platform on this" % ACCESS_SOURCE)
    L.append("board holds a working account, so every row reads `missing`.")
    L.append("")
    L.append("**What it is not.** Not a ranking of quality and not an authorisation. A row here says a")
    L.append("programme exists in a snapshot; the programme's own policy page still decides what may be")
    L.append("touched, and nothing in this file widens a scope.")
    L.append("")
    L.append("## The sources, and what each one really holds")
    L.append("")
    L.append("| platform | source_id | snapshot | records | status |")
    L.append("| --- | --- | --- | --- | --- |")
    for s in sources:
        L.append("| %s | `%s` | %s | %d | %s |" % (
            s["platform"], s["source_id"], s.get("stamp") or "-", s["records"], s["status"]))
    L.append("")
    for s in sources:
        if s["status"] != "live":
            L.append("- **%s is registered and holds nothing.** %s" % (s["platform"], s["reason"]))
    L.append("")
    c = doc["counts"]
    L.append("## What the rows support")
    L.append("")
    L.append("| criterion | held | what would supply the gap |")
    L.append("| --- | --- | --- |")
    L.append("| rows | %d | - |" % c["rows"])
    L.append("| pays (a max bounty above zero) | %d | - |" % c["pays"])
    L.append("| access held (a working account on the platform) | %d | a sign-in that reaches a page behind authentication on each platform, recorded in `%s` |" % (c["access_held"], ACCESS_SOURCE))
    L.append("| access missing | %d | that sign-in: the stored Intigriti password is rejected at the authenticator step, and `%s` carries no YesWeHack row at all |" % (c["access_missing"], ACCESS_SOURCE))
    L.append("| programme status public (the platform's own visibility, not access) | %d | - |" % c["programme_status_public"])
    L.append("| programme status not carried by the snapshot | %d | - ; the intigriti dump carries `status` = `open` on all of its rows and drops `tacRequired` and `confidentiality_level` at flatten time, so what that field means there is not established by this board |" % c["programme_status_unknown"])
    L.append("| joined to a folder the estate works | %d | a slug key: platform handles and estate folder names share no id today |" % c["joined_to_estate"])
    L.append("")
    L.append("## The queue")
    L.append("")
    L.append("| # | programme | platform | access | programme status | max bounty | in-scope assets | first asset | estate folder |")
    L.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for i, r in enumerate(queue[:60], 1):
        mb = r["max_bounty"] or {}
        L.append("| %d | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            i, r["name"], r["platform"], r["access"], r["programme_status"] or "-",
            (("%s %s" % (mb.get("value"), mb.get("currency"))).strip().replace(" ?", "")) if mb else "-",
            r["in_scope_count"], (r["first_asset"] or "-")[:60].replace("|", "\\|"),
            r["estate_slug"] or "-"))
    L.append("")
    L.append("_%d of %d rows shown._" % (min(60, len(queue)), len(queue)))
    L.append("")

    text = "\n".join(L) + "\n"
    jtext = json.dumps(doc, indent=1, sort_keys=True) + "\n"

    if args.check:
        bad = 0
        for path, want in ((os.path.join(repo, OUT_MD), text), (os.path.join(repo, OUT_JSON), jtext)):
            have = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
            if have != want:
                print("DRIFT %s" % path)
                bad += 1
        print("verdict: %s" % ("PASS" if not bad else "FAIL"))
        return 0 if not bad else 1

    if args.write:
        for path, want in ((os.path.join(repo, OUT_MD), text), (os.path.join(repo, OUT_JSON), jtext)):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "w", encoding="utf-8").write(want)
        print("wrote %s and %s" % (OUT_MD, OUT_JSON))

    print(json.dumps(c, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
