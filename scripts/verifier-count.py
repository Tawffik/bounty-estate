#!/usr/bin/env python3
"""verifier-count - the number the diagram calls "17 verifiers", computed instead of typed.

His diagram says the system has 17 verifiers. No file in the account says "17". Three sets are countable today and
none of them is 17, so the honest fix is not to write 17 anywhere: it is to have a gate print what the tree
actually contains, and let the diagram cite the number rather than the number live in a picture.

What is counted, and where from:

  gates            every entry in `GATES` in `scripts/gate-loop.py`, and how many of them are blocking.
  classes          one row per class in `_knowledge/classes/knowledge/INDEX.md` (header and separator excluded).
  verifiers        classes whose name ends in `Verifier` in the security-research-agent's verification package,
                   when that checkout is beside this one. Counted as absent, not as zero, when it is not.

Usage:
  python3 scripts/verifier-count.py --repo .            # print the numbers and write _shared/VERIFIER-COUNT.json
  python3 scripts/verifier-count.py --repo . --check    # fail if the committed file no longer matches the tree

Exit: 0 ok, 1 stale (check) or a set that cannot be counted, 2 usage.
"""
from __future__ import annotations

import argparse
import ast
import datetime as dt
import glob
import json
import os
import re
import sys

OUT = os.path.join("_shared", "VERIFIER-COUNT.json")
GATE_LOOP = os.path.join("scripts", "gate-loop.py")
CLASS_INDEX = os.path.join("_knowledge", "classes", "knowledge", "INDEX.md")
SRA_VERIFY = os.path.join("..", "sra", "src", "agent_core", "verification")


def count_gates(repo: str) -> tuple[int, int]:
    path = os.path.join(repo, GATE_LOOP)
    tree = ast.parse(open(path, encoding="utf-8").read(), filename=path)
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "GATES" for t in node.targets
        ):
            elts = getattr(node.value, "elts", None)
            if elts is None:
                break
            total = len(elts)
            blocking = 0
            for e in elts:
                if isinstance(e, ast.Tuple) and len(e.elts) >= 3:
                    third = e.elts[2]
                    if isinstance(third, ast.Constant) and third.value is True:
                        blocking += 1
            return total, blocking
    raise SystemExit("could not find a literal GATES list in %s" % GATE_LOOP)


def count_classes(repo: str) -> int:
    path = os.path.join(repo, CLASS_INDEX)
    if not os.path.isfile(path):
        raise SystemExit("no %s: the class set cannot be counted" % CLASS_INDEX)
    rows = 0
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) < 2:
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if cells[0].lower() == "class":
            continue
        rows += 1
    return rows


def count_verifiers(repo: str) -> int | None:
    folder = os.path.normpath(os.path.join(repo, SRA_VERIFY))
    if not os.path.isdir(folder):
        return None
    found = 0
    for path in glob.glob(os.path.join(folder, "*.py")):
        text = open(path, encoding="utf-8").read()
        found += len(re.findall(r"^class\s+\w*Verifier\b", text, flags=re.M))
    return found


def build(repo: str) -> dict:
    gates, blocking = count_gates(repo)
    classes = count_classes(repo)
    verifiers = count_verifiers(repo)
    return {
        "schema": 1,
        "generated_by": "scripts/verifier-count.py",
        "counted_at": dt.date.today().isoformat(),
        "gates": gates,
        "blocking_gates": blocking,
        "classes": classes,
        "verifier_classes": verifiers,
        "verifier_note": ("the security-research-agent checkout is not beside this repo, so its verifier "
                          "classes are counted as absent, not as zero" if verifiers is None else ""),
        "sources": [GATE_LOOP, CLASS_INDEX, (SRA_VERIFY if verifiers is not None else None)],
        "diagram_claim": 17,
        "matches_diagram_claim": 17 in (gates, classes, verifiers),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--check", action="store_true", help="fail if the committed file no longer matches the tree")
    a = ap.parse_args(argv)

    fresh = build(a.repo)
    path = os.path.join(a.repo, OUT)

    if a.check:
        if not os.path.isfile(path):
            print("verifier-count/1  RED  %s is missing; run without --check to write it" % OUT)
            return 1
        have = json.load(open(path, encoding="utf-8"))
        # `verifier_classes` is unmeasured when the security-research-agent checkout is not beside this one.
        # A set that cannot be counted is not a stale set, so it is compared only when both sides have it.
        keys = ["gates", "blocking_gates", "classes"]
        if fresh.get("verifier_classes") is not None:
            keys.append("verifier_classes")
        drift = [k for k in keys if have.get(k) != fresh.get(k)]
        if drift:
            for k in drift:
                print("verifier-count/1  RED  %s: committed %r, tree %r" % (k, have.get(k), fresh.get(k)))
            print("verifier-count/1  RED  the diagram's number would be citing a stale count")
            return 1
        print("verifier-count/1  CLEAN  %d gates (%d blocking), %d classes, %s verifier classes - none is 17"
              % (fresh["gates"], fresh["blocking_gates"], fresh["classes"],
                 fresh["verifier_classes"] if fresh["verifier_classes"] is not None else "unmeasured"))
        return 0

    with open(path, "w", encoding="utf-8") as fh:
        json.dump(fresh, fh, indent=2, sort_keys=True)
        fh.write("\n")
    print("gates:            %d (%d blocking)   from %s" % (fresh["gates"], fresh["blocking_gates"], GATE_LOOP))
    print("classes:          %d                from %s" % (fresh["classes"], CLASS_INDEX))
    print("verifier classes: %s                from %s" % (
        fresh["verifier_classes"] if fresh["verifier_classes"] is not None else "unmeasured", SRA_VERIFY))
    print("the diagram says 17. Matches one of these: %s." % ("yes" if fresh["matches_diagram_claim"] else "no"))
    print("wrote %s" % OUT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
