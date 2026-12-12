#!/usr/bin/env python3
"""snapshot-shrink - refuse a snapshot that keeps only a fraction of the rows the last one held.

The board reads the newest snapshot per platform and nothing else, so a fetch that comes back short does not
look like a failed fetch: it replaces a platform's whole programme list with the smaller file, and the board
regenerates cleanly on top of it. That is not hypothetical - a one-row intigriti snapshot written on
2026-12-09 cut the platform from 138 rows to 1 and the board from 188 rows to 51, and only a person reading
the counts caught it.

The rule: for each source in `_ingest/sources.json`, compare the newest snapshot with the one before it. If
the newest holds less than nine tenths of the previous count, refuse, naming the platform, the old count, the
new count and the file. Nine tenths is the stated line rather than a tuned one: a platform's programme list
does not lose a tenth of its rows between two fetches.

    python3 scripts/snapshot-shrink.py --repo .     # exit 1 on any refusal
"""
import argparse
import glob
import json
import os
import sys

# The newest snapshot may hold nine tenths of the previous one; less than that is a refusal.
KEEP_NUM, KEEP_DEN = 9, 10


def rows_in(path, source_id):
    """How many rows in this snapshot belong to that source."""
    n = 0
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.strip():
                continue
            if json.loads(line).get("source_id") == source_id:
                n += 1
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    # `--root` names the ingest register itself rather than the repository that holds it, so a fixture tree can be
    # judged without building a repository around it. The loop passes `--repo`.
    ap.add_argument("--root", default="")
    a = ap.parse_args()
    root = a.root or os.path.join(a.repo, "_ingest")
    with open(os.path.join(root, "sources.json"), encoding="utf-8") as fh:
        reg = json.load(fh)
    refusals = []
    compared = []
    for s in reg["sources"]:
        sid = s["source_id"]
        snaps = sorted(glob.glob(os.path.join(root, s["pattern"])))
        if len(snaps) < 2:
            continue
        old_n = rows_in(snaps[-2], sid)
        new_n = rows_in(snaps[-1], sid)
        if old_n == 0:
            continue
        compared.append(sid)
        if new_n * KEEP_DEN < old_n * KEEP_NUM:
            refusals.append((sid, old_n, new_n, os.path.relpath(snaps[-1], a.repo if not a.root else root)))
    for sid, old_n, new_n, path in refusals:
        print("REFUSED %s: the previous snapshot held %d rows and %s holds %d - more than a tenth smaller, so it "
              "is a failed fetch rather than a new programme list" % (sid.split(":")[-1], old_n, path, new_n))
    if not refusals:
        print("snapshot-shrink: %d source(s) compared against their previous snapshot, none smaller than nine "
              "tenths of it" % len(compared))
    return 1 if refusals else 0


if __name__ == "__main__":
    sys.exit(main())
