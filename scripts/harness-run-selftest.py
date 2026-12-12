#!/usr/bin/env python3
"""harness-run-selftest - prove the runner can say no.

A runner nobody has seen refuse is a runner that prints a green line and means nothing. This
seeds the four defects the runner exists to catch and asserts the exit code and the recorded
state for each:

    A  every link produces its result                     -> exit 0, verdict PASS
    B  a link exits 0 and writes nothing it declared      -> EMPTY, the chain stops, later links not-run, exit 1
    C  a link exits 2 (the "answered nothing usable" code) -> FAIL, the chain stops, exit 1
    D  a link's script is not in the tree                  -> MISSING, exit 3, nothing ran

Case B is the one that matters: exit 0 with no artifact is what a broken fetch looks like on a
quiet day, and it is the failure the estate has paid for more than once.

    python3 scripts/harness-run-selftest.py        # exit 0 only when every case behaves
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
RUNNER = os.path.join(HERE, "harness-run.py")

WRITES = """import sys, os
open(os.path.join('_shared', 'out.md'), 'a').write('row\\n')
print('wrote a row')
sys.exit(0)
"""
SILENT = """import sys
print('nothing to do')
sys.exit(0)
"""
FAILS = """import sys
print('every source failed')
sys.exit(2)
"""
BLOCKED_CREDENTIAL = """import sys
print('::blocked::credential absent: no credential helper is available')
sys.exit(4)
"""


def fixture(tmp, links, scripts):
    repo = os.path.join(tmp, "repo")
    os.makedirs(os.path.join(repo, "_shared"), exist_ok=True)
    os.makedirs(os.path.join(repo, "scripts"), exist_ok=True)
    for name, body in scripts.items():
        with open(os.path.join(repo, "scripts", name), "w", encoding="utf-8") as f:
            f.write(body)
    path = os.path.join(repo, "_shared", "harness-links.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"links": links}, f, indent=2)
    return repo


def link(id, script, artifacts):
    return {"id": id, "why": "selftest", "argv": ["python3", "scripts/" + script],
            "artifacts": artifacts, "timeout": 60}


def run(repo, *extra):
    proc = subprocess.run([sys.executable, RUNNER, "--repo", repo] + list(extra),
                          capture_output=True, text=True)
    state = {}
    path = os.path.join(repo, "_shared", "HARNESS-STATE.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            state = json.load(f)
    return proc, state


def verdicts(state):
    return {row["id"]: row["verdict"] for row in state.get("links", [])}


CASES = []


def case(name, want_rc, want_verdict, want_links):
    def wrap(fn):
        CASES.append((name, want_rc, want_verdict, want_links, fn))
        return fn
    return wrap


@case("A every link produces its result", 0, "PASS", {"write": "PASS", "gate": "PASS"})
def _(tmp):
    repo = fixture(tmp, [link("write", "w.py", ["_shared/out.md"]), link("gate", "g.py", [])],
                   {"w.py": WRITES, "g.py": SILENT})
    return run(repo)


@case("B exit 0 and nothing written is EMPTY, not a pass", 1, "FAIL",
      {"write": "EMPTY", "gate": "not-run"})
def _(tmp):
    repo = fixture(tmp, [link("write", "s.py", ["_shared/out.md"]), link("gate", "g.py", [])],
                   {"s.py": SILENT, "g.py": WRITES})
    return run(repo)


@case("C a link that exits 2 stops the chain", 1, "FAIL", {"write": "FAIL", "gate": "not-run"})
def _(tmp):
    repo = fixture(tmp, [link("write", "f.py", ["_shared/out.md"]), link("gate", "g.py", [])],
                   {"f.py": FAILS, "g.py": WRITES})
    return run(repo)


@case("D a link whose script is absent is MISSING and nothing runs", 3, "FAIL",
      {"write": "MISSING", "gate": "not-run"})
def _(tmp):
    repo = fixture(tmp, [link("write", "absent.py", ["_shared/out.md"]), link("gate", "g.py", [])],
                   {"g.py": WRITES})
    return run(repo)


@case("E a missing credential is BLOCKED and later links still run", 0, "BLOCKED",
      {"cve": "BLOCKED-CREDENTIAL", "gate": "PASS"})
def _(tmp):
    repo = fixture(tmp, [link("cve", "blocked.py", []), link("gate", "w.py", ["_shared/out.md"])],
                   {"blocked.py": BLOCKED_CREDENTIAL, "w.py": WRITES})
    # Only this cve fixture accepts the exact credential marker and code.
    links = json.load(open(os.path.join(repo, "_shared", "harness-links.json"), encoding="utf-8"))
    links["links"][0]["accepts"] = [{"exit": 4, "says": "::blocked::credential absent"}]
    json.dump(links, open(os.path.join(repo, "_shared", "harness-links.json"), "w"))
    return run(repo)


def main():
    failures = 0
    for name, want_rc, want_verdict, want_links, fn in CASES:
        tmp = tempfile.mkdtemp(prefix="harness-selftest-")
        try:
            proc, state = fn(tmp)
            got_links = verdicts(state)
            problems = []
            if proc.returncode != want_rc:
                problems.append("exit %s, wanted %s" % (proc.returncode, want_rc))
            if state.get("verdict") != want_verdict:
                problems.append("verdict %r, wanted %r" % (state.get("verdict"), want_verdict))
            for key, want in want_links.items():
                if got_links.get(key) != want:
                    problems.append("%s is %r, wanted %r" % (key, got_links.get(key), want))
            if problems:
                failures += 1
                print("FAIL  %s\n      %s" % (name, "; ".join(problems)))
                print("      runner said: %s" % (proc.stdout.strip().splitlines()[-1:] or ["(nothing)"]))
            else:
                print("ok    %s" % name)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)

    # The state has to survive the process, because that is what a fresh agent reads after a reset.
    tmp = tempfile.mkdtemp(prefix="harness-selftest-")
    try:
        repo = fixture(tmp, [link("write", "w.py", ["_shared/out.md"])], {"w.py": WRITES})
        run(repo)
        proc = subprocess.run([sys.executable, RUNNER, "--repo", repo, "--print"],
                              capture_output=True, text=True)
        if "HARNESS-STATE" in proc.stdout and "PASS" in proc.stdout:
            print("ok    E --print reads the state back after the run")
        else:
            failures += 1
            print("FAIL  E --print did not read the state back")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("\n%d case(s) failed" % failures if failures else "\nall cases behaved")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
