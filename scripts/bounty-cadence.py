#!/usr/bin/env python3
"""Does every programme that says it is live show bounty work today?

Rule 66 (`_shared/OWNER-RULES.md`, his words 2026-12-07 16:05 EET): the bounty never stops, including
on a day spent fixing the estate. A day spent on the system is not a day off the bounty.

The check reads `programmes/_INDEX.md` by column name - never by position, because a column inserted
before a cell is what broke an earlier gate - and for every row whose `State` is `live` it asks git
for the newest commit that touched that programme's own folder. A `live` row with no such commit
since the start of the working day is a finding against the lane that carries it.

What it deliberately does not do:

- It does not read `quiet` rows as findings. `quiet` already means "nothing is running and nobody
  closed it", which the index itself counts as a defect of the one-target rule, not of this one.
- It does not treat a commit as proof of an attempt. A commit is the only dated, mechanical trace the
  estate keeps per programme; the lane's answer is what turns it into an attempt, and the check says
  so rather than claiming more.
- It does not fail the build by default. `--strict` makes it exit 1, which is what a lane should run
  before it reports a day done; `gate-loop.py` runs it advisory, so the finding is visible in the
  gate state without a red build standing between a target's file and a report.

    python3 scripts/bounty-cadence.py --repo .            # report, exit 0
    python3 scripts/bounty-cadence.py --repo . --strict    # exit 1 when a live row is stale
    python3 scripts/bounty-cadence.py --repo . --json
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

INDEX = os.path.join("programmes", "_INDEX.md")
WORKED = {"live"}
NOT_WORKED = {"blocked", "parked", "quiet", "dead", "refused", "no-go", "no go"}
SLUG = re.compile(r"`([a-z0-9][a-z0-9-]{1,40})`")


def table_rows(text):
    """Every markdown table row that sits under a header naming both Entry and State."""
    out, header = [], None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            if any(c.lower() == "entry" for c in cells) and any(c.lower() == "state" for c in cells):
                header = {c.lower(): i for i, c in enumerate(cells)}
            continue
        if all(set(c) <= set("-: ") for c in cells):        # the |---| separator
            continue
        if len(cells) != len(header):
            continue
        out.append((cells, header))
    return out


def last_touch(root, slug):
    p = subprocess.run(["git", "log", "-1", "--format=%ct %h", "--", os.path.join("programmes", slug)],
                       cwd=root, capture_output=True, text=True)
    line = (p.stdout or "").strip()
    if not line:
        return None, None
    ts, sha = line.split(" ", 1)
    return datetime.datetime.fromtimestamp(int(ts)).astimezone(), sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--strict", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    root = os.path.abspath(args.repo)

    path = os.path.join(root, INDEX)
    if not os.path.exists(path):
        print(f"bounty-cadence: no {INDEX} - nothing to read, and that is not a pass")
        return 0

    now = datetime.datetime.now().astimezone()
    boundary = now.replace(hour=0, minute=0, second=0, microsecond=0)

    live, excluded, unknown_state = [], {}, []
    for cells, header in table_rows(open(path, encoding="utf-8").read()):
        entry, state = cells[header["entry"]], cells[header["state"]].lower().strip("*` ")
        if not state:
            continue
        slug = next((s for s in SLUG.findall(entry) if os.path.isdir(os.path.join(root, "programmes", s))), None)
        if slug is None:
            continue
        if state in WORKED:
            when, sha = last_touch(root, slug)
            live.append({"programme": slug, "state": state,
                         "last_touch": when.isoformat() if when else None,
                         "commit": sha,
                         "stale": (when is None or when < boundary)})
        elif state in NOT_WORKED:
            excluded[state] = excluded.get(state, 0) + 1
        else:
            unknown_state.append((slug, state))

    findings = [r for r in live if r["stale"]]
    for slug, state in unknown_state:
        print(f"bounty-cadence: `{slug}` carries state `{state}`, which is not one of the index's own six "
              f"- read it rather than trusting this check")

    if args.json:
        print(json.dumps({"boundary": boundary.isoformat(), "live": live, "findings": findings,
                          "excluded": excluded, "unknown_state": unknown_state}, indent=2))
        return 1 if (args.strict and findings) else 0

    print(f"bounty-cadence: {len(live)} live row(s), working day from {boundary:%Y-%m-%d %H:%M} local "
          f"(rule 66, his message of 2026-12-07 16:05 EET)")
    for r in sorted(live, key=lambda r: (not r["stale"], r["programme"])):
        when = r["last_touch"][:16].replace("T", " ") if r["last_touch"] else "never"
        if r["stale"]:
            print(f"  FINDING  {r['programme']:<22} last bounty work {when} ({r['commit'] or 'no commit'}) "
                  f"- a full working day with no attempt, and the lane that carries it answers this")
        else:
            print(f"  ok       {r['programme']:<22} last bounty work {when} ({r['commit']})")
    if excluded:
        print("  excluded, not being worked by anyone's choice: "
              + ", ".join(f"{k} {v}" for k, v in sorted(excluded.items())))
    print(f"bounty-cadence: {len(findings)} finding(s) against {len(live)} live row(s)")
    return 1 if (args.strict and findings) else 0


if __name__ == "__main__":
    sys.exit(main())
