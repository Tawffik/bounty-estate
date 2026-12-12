#!/usr/bin/env python3
"""plan-check - every path and every commit PLAN.md cites must exist in the tree.

The plan is the file a cold agent reads, so a citation in it that points at nothing is worse than no citation: it sends
a reader to a file that was renamed, or to a commit that was never made, and the reader believes the plan because the
plan is the authority. This check does not judge the prose. It answers one question per citation - is the thing there -
and fails if any answer is no.

A path that is planned and not yet written is written `planned:<path>` in PLAN.md and is skipped here, and a recording id
in `_shared/OWNER-RULES.md` is written `rec:<id>` and skipped the same way. Both are declared classes rather than prose
judgements: the token says what it is, and a token that says `planned:` or `rec:` is not a citation of something in this
tree. Nothing else is skipped.

Usage:
  python3 scripts/plan-check.py --repo .        # exit 1 if a cited path or commit is missing
  python3 scripts/plan-check.py --repo . --list # print what was checked, then the verdict

It also checks that PLAN.md agrees with itself: the counts it states twice - skill rows, verified case records,
skills carrying a published case, rows in the nine-section standard, unrevised rows, supporting-only records, skills
with no case - must be the same number wherever they appear. On 2026-12-10 the file shipped with the resume block
saying 36 skill rows and 32 case records while the workstream rows still said 22 and 16, because the two copies were
edited separately and nothing compared them.

Exit codes: 0 everything cited exists and no count disagrees, 1 something is missing or a count disagrees, 2 usage error.
"""

from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys

PLAN = "PLAN.md"
BACKTICK = re.compile(r"`([^`\n]+)`")
PATHISH = re.compile(r"^[\w][\w./-]*\.(?:md|py|json|jsonl|tsv|txt|ya?ml|sh|html|js|ts|gz)$")
SHA = re.compile(r"^[0-9a-f]{7,40}$")
PLANNED = "planned:"
REC = "rec:"  # a recording id in _shared/OWNER-RULES.md, not a commit in this repo

# One number per noun. PLAN.md states its counts twice - once in the resume block a cold agent reads first, once in the
# workstream row for the same work - and on 2026-12-10 it shipped with the block saying 36 skill rows and 32 case
# records while rows 1 and 2 still said 22 and 16. Two edits had missed their target strings and nothing compared the
# copies. This is that comparison, and it is mechanical: one noun carrying two different numbers in one file is a
# disagreement, whichever copy is right. It does not judge which number is true.
#
# The noun is matched by every spelling the plan uses for it, and a qualified count is not that noun: "23 skills with a
# verified published case" is the case count and not the size of the library, and "2 skills with no case" is its own
# row. A count that appears once is not compared with anything and passes. Number words are read as numbers, because the
# file writes some counts as words ("four of them marked supporting-only") and a digit on one side and a word on the
# other would otherwise never be compared at all.
NUMBERED = (
    ("skill rows", re.compile(r"(?<!\d)(?<!behind )(\d+)\s+(?:skill rows?|skills)\b(?!\s+with no case)")),
    ("verified case records", re.compile(r"(?<!\d)(\d+)\s+(?:verified case records?|verified cases?)\b")),
    ("skills carrying a published case",
     re.compile(r"(?<!\d)(\d+)\s+(?:carrying|with)\s+a\s+verified published case\b")),
    ("rows in the nine-section standard", re.compile(r"(?<!\d)(\d+)\s+in the nine-section")),
    ("unrevised rows", re.compile(r"(?<!\d)(\d+)\s+(?:still\s+unrevised|that predate the standard)")),
    ("supporting-only records", re.compile(r"(?<!\d)(\d+)\s+(?:of them\s+|marked\s+)?supporting-only")),
    ("skills with no case", re.compile(r"(?<!\d)(\d+)\s+(?:skills?\s+with no case|no-case)")),
)
WORDS = re.compile(r"\b(one|two|three|four|five|six|seven|eight|nine|ten)\b", re.I)
DIGIT = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
         "six": "6", "seven": "7", "eight": "8", "nine": "9", "ten": "10"}


def disagreements(text):
    """[(noun, sorted numbers)] for every noun PLAN.md gives more than one number."""
    text = WORDS.sub(lambda m: DIGIT[m.group(1).lower()], text)
    out = []
    for noun, rx in NUMBERED:
        seen = sorted(set(rx.findall(text)))
        if len(seen) > 1:
            out.append((noun, seen))
    return out



def git(root: str, *argv: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", root, *argv], capture_output=True, text=True)


def classify(token: str) -> tuple[str, str] | None:
    """Return (kind, value) for a citation, or None when the token is not one."""
    token = token.strip()
    if not token or token.startswith(PLANNED) or token.startswith(REC):
        return None
    if SHA.match(token):
        return ("commit", token)
    # A citation may be written with its command in front, e.g. `scripts/plan-check.py --repo .`
    head = token.split()[0]
    if PATHISH.match(head):
        return ("path", head)
    return None


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Fail if PLAN.md cites a path or commit that is not in the tree.")
    ap.add_argument("--repo", default=".", help="repository root (default: .)")
    ap.add_argument("--plan", default=PLAN, help=f"plan file relative to the root (default: {PLAN})")
    ap.add_argument("--list", action="store_true", help="print every citation and its verdict")
    args = ap.parse_args(argv)

    root = os.path.abspath(args.repo)
    path = os.path.join(root, args.plan)
    if not os.path.isfile(path):
        print(f"FAIL: {args.plan} is not in {root}", file=sys.stderr)
        return 2

    text = open(path, encoding="utf-8").read()
    if git(root, "rev-parse", "--git-dir").returncode != 0:
        print(f"FAIL: {root} is not a git checkout, so commits cannot be resolved", file=sys.stderr)
        return 2

    seen: dict[str, str] = {}
    for token in BACKTICK.findall(text):
        c = classify(token)
        if c and c[1] not in seen:
            seen[c[1]] = c[0]

    bad = disagreements(text)
    for noun, seen in bad:
        print(f"FAIL: {args.plan} gives {noun} more than one number: {', '.join(seen)}"
              f" - the block and the rows are two copies of one count, so one of them is stale", file=sys.stderr)
    if bad:
        return 1

    missing: list[str] = []
    commits = paths = planned = 0
    for value, kind in sorted(seen.items()):
        if kind == "commit":
            ok = git(root, "cat-file", "-e", f"{value}^{{commit}}").returncode == 0
            commits += 1
            what = "commit"
        else:
            ok = os.path.exists(os.path.join(root, value))
            paths += 1
            what = "path"
        if args.list:
            print(f"  {'ok  ' if ok else 'MISS'}  {what:6s}  {value}")
        if not ok:
            missing.append(f"{what} {value}")

    planned = sum(1 for t in BACKTICK.findall(text) if t.strip().startswith(PLANNED))
    recs = sum(1 for t in BACKTICK.findall(text) if t.strip().startswith(REC))

    if missing:
        print(f"FAIL: {args.plan} cites {len(missing)} thing(s) that are not in the tree:", file=sys.stderr)
        for m in missing:
            print(f"  {m}", file=sys.stderr)
        print("A citation of something that is not there sends a reader to nothing. Fix the citation, land the file, or "
              f"mark a path that is not written yet as {PLANNED}<path>.", file=sys.stderr)
        return 1

    print(f"plan-check: {commits} commit(s) and {paths} path(s) cited in {args.plan} all exist; "
          f"{planned} declared {PLANNED} citation(s) and {recs} {REC} recording id(s) skipped")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
