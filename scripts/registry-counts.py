#!/usr/bin/env python3
"""registry-counts - two files must not disagree about how many lanes there are.

The defect this exists for: "how many lanes are working" had two answers all night, because two files both called
themselves the lane registry and each carried its own count. `_shared/AGENT-TASKS.md` counted its 39 rows,
`_shared/NEXT.md` counted its own table, `_knowledge/LANES.md` counted 55 lane rows over 44 projects, and a reader
who asked the question got whichever file they opened first. The count now lives in one generated file,
`_shared/LANE-REGISTRY.md`, and this gate is what keeps it there.

It checks two things, mechanically, on a closed list of files that call themselves a registry:

  1. **The count.** Every `N lane` / `N lane(s)` / `N lane row(s)` claim in those files must be the registry's own
     number. A second number is the defect, whether it is older, smaller or a different word for the same thing.
  2. **The pointer.** Each of those files must name `_shared/LANE-REGISTRY.md`, and must not say of itself that it
     is the registry or the only lane map. A file that answers the question without pointing at the answer is the
     same defect one step earlier.

What it deliberately does not read: `STATE-NOW.md` and the gate records quote dated readings of named instruments
(`scripts/state-now-gate.py` reported 23 lanes at 2026-12-09T01:59). Those are measurements with a date and an
instrument on the line, not claims about how many lanes exist, and a gate that failed on a dated reading would be
switched off the first night it fired. A file that starts asserting the number as a fact belongs on `CLAIMANTS`.

    python3 scripts/registry-counts.py --repo .          # exit 1 on a disagreement
    python3 scripts/registry-counts.py --repo . --json
    python3 scripts/registry-counts.py --prove           # plant the cases, then judge: a gate that cannot fail is
                                                         # not a gate, so this one has to show its own red first

Exit: 0 every claimant agrees, 1 at least one disagrees or has lost its pointer, 2 cannot check (no registry file).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import tempfile

REGISTRY = os.path.join("_shared", "LANE-REGISTRY.md")

# The files that describe themselves as the lane registry, or answer its question. Adding one is a deliberate act:
# a file belongs here when a reader could take its number for the estate's number.
CLAIMANTS = [
    os.path.join("_shared", "AGENT-TASKS.md"),
    os.path.join("_knowledge", "LANES.md"),
    os.path.join("_shared", "NEXT.md"),
    "AGENTS.md",
    os.path.join("_knowledge", "CONTRACT.md"),
]

LANE_COUNT = re.compile(r"(?<![\w./-])(\d+)\s+lane(?:s|\(s\))?(?=$|[^A-Za-z0-9])", re.I)
TASK_COUNT = re.compile(r"(?<![\w./-])(\d+)\s+task(?:s|\(s\))?(?=$|[^A-Za-z0-9])", re.I)
SAYS_REGISTRY_IS = re.compile(r"the registry is `([^`]+)`", re.I)
SAYS_OF_ITSELF = re.compile(r"this file is the (?:estate's )?(?:lane )?(?:map|registry)", re.I)
POINTER = "_shared/LANE-REGISTRY.md"


def registry_counts(repo):
    """The one count, read out of the generated file itself."""
    path = os.path.join(repo, REGISTRY)
    if not os.path.isfile(path):
        return None
    lanes = tasks = None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            m = LANE_COUNT.search(line)
            if m and lanes is None and line.lstrip().startswith("- **"):
                lanes = int(m.group(1))
            m = TASK_COUNT.search(line)
            if m and tasks is None and line.lstrip().startswith("- **"):
                tasks = int(m.group(1))
            if lanes is not None and tasks is not None:
                break
    if lanes is None:
        return None
    return {"lanes": lanes, "tasks": tasks}


def check(repo):
    counts = registry_counts(repo)
    if counts is None:
        return None, ["%s is missing or carries no count; run `python3 scripts/registry.py --repo . --write`"
                      % REGISTRY]
    defects, read = [], []
    for rel in CLAIMANTS:
        path = os.path.join(repo, rel)
        if not os.path.isfile(path):
            defects.append("%s does not exist, and it is on the list of files that answer the lane question" % rel)
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        lines = text.splitlines()
        if POINTER not in text:
            defects.append("%s does not name %s, so a reader who opens it gets no route to the count"
                           % (rel, POINTER))
        for n, line in enumerate(lines, 1):
            m = SAYS_REGISTRY_IS.search(line)
            if m and m.group(1).strip() != POINTER:
                defects.append("%s line %d says the registry is `%s`; it is `%s`"
                               % (rel, n, m.group(1).strip(), POINTER))
            # A line that says "this file is the map" while naming the registry is a pointer, not a claim; the
            # defect is the claim with no pointer on it.
            if SAYS_OF_ITSELF.search(line) and POINTER not in line:
                defects.append("%s line %d says of itself that it is the registry or the lane map: %s"
                               % (rel, n, line.strip()[:120]))
            for kind, pattern, want in (("lane", LANE_COUNT, counts["lanes"]),
                                        ("task", TASK_COUNT, counts["tasks"])):
                for m in pattern.finditer(line):
                    got = int(m.group(1))
                    read.append({"file": rel, "line": n, "kind": kind, "states": got, "registry": want})
                    if got != want:
                        defects.append("%s line %d states %d %s(s); %s states %d - two answers to one question"
                                       % (rel, n, got, kind, REGISTRY, want))
    return {"counts": counts, "claims": read, "defects": defects}, []


def prove():
    """Plant each defect in a throwaway copy of the tree and check that the gate goes red, then judge for real.

    The four cases are the four ways this gate can stop working: a second number, a lost pointer, a file that
    calls itself the registry, and a claimant that has been quietly dropped from the list."""
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cases, failures = [], []

    def stage():
        tmp = tempfile.mkdtemp(prefix="registry-counts-")
        for rel in [REGISTRY] + CLAIMANTS:
            src = os.path.join(here, rel)
            dst = os.path.join(tmp, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copyfile(src, dst)
        return tmp

    def expect(name, mutate, want):
        tmp = stage()
        try:
            mutate(tmp)
            result, errors = check(tmp)
            got = 2 if result is None else (1 if result["defects"] else 0)
            cases.append({"case": name, "want": want, "got": got, "defects": result["defects"][:2] if result else errors})
            if got != want:
                failures.append(name)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    def plant_count(tmp):
        path = os.path.join(tmp, CLAIMANTS[0])
        text = open(path, encoding="utf-8").read()
        open(path, "w", encoding="utf-8").write(text + "\n- the estate has 17 lanes tonight\n")

    def drop_pointer(tmp):
        path = os.path.join(tmp, CLAIMANTS[1])
        text = open(path, encoding="utf-8").read().replace(POINTER, "the registry")
        open(path, "w", encoding="utf-8").write(text)

    def claim_it(tmp):
        path = os.path.join(tmp, CLAIMANTS[2])
        text = open(path, encoding="utf-8").read()
        open(path, "w", encoding="utf-8").write("**This file is the estate's lane map, and the only one.**\n" + text)

    def drop_a_claimant(tmp):
        os.remove(os.path.join(tmp, CLAIMANTS[3]))

    expect("clean tree", lambda tmp: None, 0)
    expect("a second number in a claimant", plant_count, 1)
    expect("a claimant with no pointer", drop_pointer, 1)
    expect("a file that calls itself the registry", claim_it, 1)
    expect("a claimant missing from the tree", drop_a_claimant, 1)
    return cases, failures


def main(argv=None):
    ap = argparse.ArgumentParser(description="fail when two files disagree about the number of lanes")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--prove", action="store_true")
    args = ap.parse_args(argv)

    if args.prove:
        cases, failures = prove()
        for c in cases:
            print("%s %-45s want %d, got %d" % ("PASS" if c["want"] == c["got"] else "FAIL",
                                                c["case"], c["want"], c["got"]))
        if failures:
            print("registry-counts: %d of %d planted case(s) did not fire" % (len(failures), len(cases)))
            return 1
        result, errors = check(args.repo)
        if result is None:
            for e in errors:
                print("registry-counts: %s" % e, file=sys.stderr)
            return 2
        if result["defects"]:
            for d in result["defects"]:
                print("registry-counts: %s" % d, file=sys.stderr)
            return 1
        print("registry-counts: PROVEN  %d of %d planted case(s) fire, and the tree is clean"
              % (len(cases), len(cases)))
        return 0

    result, errors = check(args.repo)
    if result is None:
        for e in errors:
            print("registry-counts: %s" % e, file=sys.stderr)
        return 2
    c = result["counts"]
    if args.json:
        print(json.dumps(result, indent=1, ensure_ascii=False))
        return 1 if result["defects"] else 0
    if result["defects"]:
        for d in result["defects"]:
            print("registry-counts: %s" % d, file=sys.stderr)
        print("registry-counts: FAIL  %d defect(s) against %d lane(s) in %s"
              % (len(result["defects"]), c["lanes"], REGISTRY), file=sys.stderr)
        return 1
    print("registry-counts: CLEAN  %d lane(s), %d task(s), agreed by %d file(s), %d count claim(s) read"
          % (c["lanes"], c["tasks"], len(CLAIMANTS), len(result["claims"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
