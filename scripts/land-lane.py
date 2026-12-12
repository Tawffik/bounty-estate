#!/usr/bin/env python3
"""land-lane.py - land a file a lane wrote, for a lane that cannot push.

A lane that cannot write to this repository hands its file over; this script puts it where it belongs, commits it with
a message that says who wrote it and where it came from, and pushes through `scripts/push.sh` - the one route that runs
the pre-push gates. Nothing here bypasses a gate: if the tree is red the push is refused and the file stays staged.

    python3 scripts/land-lane.py --from /tmp/lane/zoho.md --to programmes/zoho/STATE.md \
        --lane "the zoho lane" --why "records the day's target" [--push]

The source is read, hashed and copied; the sha256 goes in the commit message so the lane's copy can be checked against
what landed. A target outside `programmes/` or `_knowledge/` is refused: a landing route is not a general write key.
"""
import argparse
import hashlib
import os
import subprocess
import sys

ALLOWED = ("programmes/", "_knowledge/")


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git(repo, *args, **kw):
    return subprocess.run(["git", "-C", repo] + list(args), capture_output=True, text=True, **kw)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="land-lane")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--from", dest="src", required=True, help="the file the lane wrote")
    ap.add_argument("--to", dest="dst", required=True, help="where it belongs in this repo")
    ap.add_argument("--lane", required=True, help="who wrote it, in one phrase")
    ap.add_argument("--why", default="", help="what the file is, in one line")
    ap.add_argument("--push", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.repo)
    dst_rel = a.dst.strip().lstrip("./")
    if not dst_rel.startswith(ALLOWED):
        print("land-lane: refused - %s is outside programmes/ and _knowledge/, so it is not a lane's artefact"
              % dst_rel)
        return 1
    if not os.path.isfile(a.src):
        print("land-lane: refused - no file at %s" % a.src)
        return 1
    digest = sha(a.src)
    dst = os.path.join(root, dst_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    body = open(a.src, encoding="utf-8", errors="replace").read()
    old = open(dst, encoding="utf-8", errors="replace").read() if os.path.isfile(dst) else None
    if old == body:
        print("land-lane: nothing to land - %s already holds this file byte for byte" % dst_rel)
        return 0
    open(dst, "w", encoding="utf-8").write(body)
    msg = ("land: %s from %s\n\nWritten by %s. %sThe source file's sha256 is %s, so the copy that landed can be "
           "checked against the one the lane holds.\n" % (dst_rel, os.path.basename(a.src), a.lane,
                                                          (a.why.strip() + " ") if a.why else "", digest))
    subprocess.run(["git", "-C", root, "add", dst_rel], check=True)
    c = git(root, "commit", "-m", msg)
    if c.returncode != 0:
        print("land-lane: commit refused: %s" % (c.stderr or c.stdout).strip()[:300])
        return 1
    head = git(root, "rev-parse", "HEAD").stdout.strip()
    print("land-lane: committed %s (%s)" % (head[:12], dst_rel))
    if a.push:
        p = subprocess.run(["sh", "scripts/push.sh"], cwd=root, capture_output=True, text=True)
        tail = [l for l in (p.stdout or p.stderr or "").splitlines() if l.strip()][-3:]
        print("\n".join(tail))
        return p.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
