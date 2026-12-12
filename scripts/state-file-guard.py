#!/usr/bin/env python3
"""state-file-guard - the loop's own state files must not be committed.

`_shared/GATE-STATE.json` and `_shared/GATE-STATE.md` are written by `scripts/gate-loop.py` on every run. They are the
loop talking to itself, and a commit that carries them is a diff of that conversation rather than a change to the estate.
On 2026-12-10 one landed by accident: a chained `git apply && git commit` ran the commit after the apply had failed, and the
commit carried nothing but these two files under a patch's message. It was reverted; this gate exists so the next one cannot
land at all.

    python3 scripts/state-file-guard.py --repo .                 # the newest commit, and anything staged
    python3 scripts/state-file-guard.py --repo . --range A..B    # every commit in a range

Exit 0 when no commit in scope touches either path, 1 when one does and names it, 3 when it cannot tell (no git, no commit).
"""
import argparse
import os
import subprocess
import sys

PATHS = ("_shared/GATE-STATE.json", "_shared/GATE-STATE.md")


def git(root, *args):
    return subprocess.run(["git", "-C", root] + list(args), capture_output=True, text=True)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="state-file-guard")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--range", default=None, help="a git range; default is the newest commit")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.repo)

    if git(root, "rev-parse", "--git-dir").returncode != 0:
        print("state-file-guard/1  CANNOT CHECK  this is not a git checkout")
        return 3

    # What must never land is a commit whose whole content is the loop's state. A branch that ran the loop will differ
    # from its base in these files and that is normal; a commit that carries nothing else is the loop talking to itself,
    # which is what landed by accident on 2026-12-10 when a chained apply-and-commit ran the commit after the apply failed.
    if a.range:
        commits = git(root, "rev-list", a.range).stdout.split()
    else:
        head = git(root, "rev-list", "-1", "HEAD").stdout.strip()
        commits = [head] if head else []
    if not commits:
        print("state-file-guard/1  CANNOT CHECK  no commit to judge")
        return 3

    offenders = []
    for sha in commits:
        files = [f.strip() for f in git(root, "show", "--name-only", "--pretty=format:", sha).stdout.split("\n") if f.strip()]
        hit = sorted({f for f in files if f in PATHS})
        if hit and len(files) == len(hit):
            offenders.append((sha, hit))
    rng = a.range or "HEAD"

    staged = [l[3:].strip() for l in git(root, "status", "--porcelain").stdout.splitlines()
              if l[:2].strip() and l[3:].strip() in PATHS]

    if offenders or staged:
        for sha, hit in offenders:
            print("state-file-guard/1  RED  %s carries nothing but the loop's own state: %s" % (sha[:9], ", ".join(hit)))
        for f in staged:
            print("state-file-guard/1  RED  %s is staged; the loop writes it, not a commit" % f)
        print("state-file-guard/1  a commit whose only content is the gate loop's state is the loop talking to itself")
        return 1

    print("state-file-guard/1  CLEAN  %d commit(s) checked in %s, none carries only the loop's state" % (len(commits), rng))
    return 0


if __name__ == "__main__":
    sys.exit(main())
