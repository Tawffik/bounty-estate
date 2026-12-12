#!/usr/bin/env python3
"""Gate: every programme under programmes/ must have a wordlist, and every
wordlist must match the sha its meta and SYSTEM-MAP.md claim.

    python3 wordlists/gate.py --root .            # check everything, exit 1 on refusal
    python3 wordlists/gate.py --root . --programme superdrug

A programme passes when all three hold:
  1. wordlists/targets/<programme>/TARGET.txt exists
  2. TARGET.txt.meta.json exists and its sha256 equals the file on disk
  3. SYSTEM-MAP.md carries a WORDLISTS line for that programme with the same sha
     (only checked when --map is given or the programme has a SYSTEM-MAP.md)

Nothing here is aspirational: a mismatch is a refusal, not a warning.
"""

import argparse
import hashlib
import json
import os
import re
import sys


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def map_sha(map_path, programme):
    """Pull `TARGET.txt <sha256>` for a programme out of a SYSTEM-MAP WORDLISTS section."""
    if not os.path.exists(map_path):
        return None
    text = open(map_path, "r", encoding="utf-8", errors="replace").read()
    m = re.search(r"wordlists/targets/%s/TARGET\.txt[^\n]*?([0-9a-f]{64})" % re.escape(programme), text)
    return m.group(1) if m else None


def check(root, only=None, require_map=False):
    progs_dir = os.path.join(root, "programmes")
    if not os.path.isdir(progs_dir):
        print("REFUSE: no programmes/ under %s" % root)
        return 1
    programmes = sorted(d for d in os.listdir(progs_dir)
                        if os.path.isdir(os.path.join(progs_dir, d)))
    if only:
        programmes = [p for p in programmes if p in only]

    refused, ok = [], 0
    for prog in programmes:
        tdir = os.path.join(root, "wordlists", "targets", prog)
        tpath = os.path.join(tdir, "TARGET.txt")
        if not os.path.exists(tpath):
            refused.append((prog, "no wordlists/targets/%s/TARGET.txt" % prog))
            continue
        meta_path = tpath + ".meta.json"
        if not os.path.exists(meta_path):
            refused.append((prog, "TARGET.txt has no meta.json"))
            continue
        try:
            meta = json.load(open(meta_path))
        except Exception as e:
            refused.append((prog, "meta.json unreadable: %s" % e))
            continue
        disk = sha256_file(tpath)
        if disk != meta.get("sha256"):
            refused.append((prog, "meta sha %s != disk %s" % (meta.get("sha256", "?")[:12], disk[:12])))
            continue
        mpath = os.path.join(progs_dir, prog, "SYSTEM-MAP.md")
        if os.path.exists(mpath):
            claimed = map_sha(mpath, prog)
            if claimed is None and require_map:
                refused.append((prog, "SYSTEM-MAP.md has no WORDLISTS line for it"))
                continue
            if claimed is not None and claimed != disk:
                refused.append((prog, "SYSTEM-MAP sha %s != disk %s" % (claimed[:12], disk[:12])))
                continue
        ok += 1

    for prog, why in refused:
        print("REFUSED %-24s %s" % (prog, why))
    print("gate: %d passed, %d refused" % (ok, len(refused)))
    return 1 if refused else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--programme", default=None, help="comma-separated")
    ap.add_argument("--require-map", action="store_true",
                    help="also require a SYSTEM-MAP WORDLISTS line for every programme that has a SYSTEM-MAP.md")
    a = ap.parse_args()
    only = set(a.programme.split(",")) if a.programme else None
    return check(a.root, only, a.require_map)


if __name__ == "__main__":
    sys.exit(main())
