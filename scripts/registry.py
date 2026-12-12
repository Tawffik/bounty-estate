#!/usr/bin/env python3
"""registry - the one file that says what is a lane, what is a task, and who is on it.

Two files answered "how many lanes" before this one and they disagreed: `_shared/AGENT-TASKS.md` counted 39 rows,
`_shared/NEXT.md` counted its own table, and `_knowledge/LANES.md` counted 55 lane rows over 44 projects. A question
with three answers has none. The answer lives here now: one generated file, one rule, one count.

**The rule, and it is the whole rule.** A row is a LANE when something re-arms it: it names a wake, a subscription or
a standing condition that brings it back, or its agent is main, which is on every channel and is re-armed by the
owner's own messages - or when the estate registered it as a lane in `_knowledge/lanes-registered.json`. Every other
row is a TASK: work with one result, carried by a todo, finished when the result lands. `_shared/AGENT-ROSTER.md`
already states this rule for agents ("an agent with no wake and no subscription is a task rather than a lane"); this
applies it to every row in the estate instead of to agents alone.

Classification is mechanical. No row is decided by hand: the source cell is read, the rule is applied, and a row whose
shape fits neither kind is printed as a finding rather than guessed into one.

    python3 scripts/registry.py --repo . --write     # rebuild _shared/LANE-REGISTRY.md
    python3 scripts/registry.py --repo . --check     # exit 1 when the copy on disk is not what the sources produce
    python3 scripts/registry.py --repo . --json      # the model, for another script to read

Exit: 0 fine, 1 stale copy (--check) or a source that cannot be read, 2 no source found.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys

OUT = os.path.join("_shared", "LANE-REGISTRY.md")
TASKS = os.path.join("_shared", "AGENT-TASKS.md")
REGISTERED = os.path.join("_knowledge", "lanes-registered.json")
ROSTER = os.path.join("_shared", "AGENT-ROSTER.md")
NEXT = os.path.join("_shared", "NEXT.md")

MAIN = "agent-01M80KM63GD47E9MXKG17X0HB3"
REARM = ("wake:", "subscription:", "condition:")
KEY = re.compile(r"[^a-z0-9]+")
ATID = re.compile(r"\bAT-(\d{2})\b")
AGENTID = re.compile(r"agent-[A-Z0-9]{20,}")
# A cell's first clause: the lane's own purpose, before the dated history that every cell carries.
HISTORY = re.compile(r"\b(?:dormant since|parked|stopped \d|retired \d|withdrawn \d|reassigned|assigned \d|"
                     r"owned since|staffed \d|bound \d|flipped by|given its row|2026-\d\d-\d\d)\b")


def clean(text, limit=170):
    """One line, no pipes, and the purpose rather than the history every cell opens with."""
    text = " ".join((text or "").split()).replace("|", "/")
    if not text:
        return ""
    for _ in range(2):
        cut = HISTORY.search(text.lower())
        if cut and cut.start() < 40:
            colon = text.find(": ", cut.start())
            if colon == -1:
                break
            text = text[colon + 2:]
            continue
        break
    cut = HISTORY.search(text.lower())
    if cut and cut.start() > 40:
        text = text[:cut.start()].rstrip(" ,;-")
    if len(text) > limit:
        head = text[:limit]
        stop = max(head.rfind(". "), head.rfind("; "), head.rfind(" - "))
        text = head[:stop] if stop > 60 else head
        text = text.rstrip(" ,;-") + ("." if not text.endswith(".") else "")
    return text


def purpose(row):
    """What the row is for: the task's own first clause, or its result when the task cell opens with history."""
    text = clean(row.get("task", ""))
    if len(text) < 30:
        text = clean(row.get("result", "")) or text
    return text


def norm(name):
    return KEY.sub("-", (name or "").lower()).strip("-")


def split_row(line):
    """A markdown table row as cells, with a backslash-escaped pipe kept inside its cell."""
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    cells, buf, i = [], "", 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            buf += "|"
            i += 2
            continue
        if ch == "|":
            cells.append(buf.strip())
            buf = ""
            i += 1
            continue
        buf += ch
        i += 1
    cells.append(buf.strip())
    return cells


def read_agent_tasks(repo, findings):
    """The task table: one row per task or lane, bound to the agent that works it."""
    path = os.path.join(repo, TASKS)
    if not os.path.isfile(path):
        return None
    rows, header = [], None
    with open(path, encoding="utf-8") as fh:
        for n, line in enumerate(fh, 1):
            if not line.lstrip().startswith("|"):
                if header is not None and rows:
                    break
                continue
            cells = split_row(line)
            if header is None:
                if "lane" in [c.lower() for c in cells] and "task" in [c.lower() for c in cells]:
                    header = [c.lower() for c in cells]
                continue
            if all(set(c) <= set("-: ") for c in cells):
                continue
            if len(cells) != len(header):
                findings.append("%s line %d carries %d cells where the header has %d; it is not read as a row"
                                % (TASKS, n, len(cells), len(header)))
                continue
            row = dict(zip(header, cells))
            if row.get("id", "").upper().startswith("AT-"):
                rows.append(row)
    return rows


def kind_and_live(row):
    """The rule, applied to one task-table row. No judgement: the cells decide."""
    brings = row.get("brings-back", "").strip()
    agent = row.get("agent", "").strip().strip("`")
    state = row.get("state", "").strip()
    rearm = next((w for w in REARM if brings.lower().startswith(w)), None)
    if rearm or agent == MAIN:
        why = ("its agent is main, on every channel" if agent == MAIN else
               "re-armed by %s" % rearm.rstrip(":"))
        kind = "lane"
    else:
        why = "nothing re-arms it and no registration names it"
        kind = "task"
    live = "live" if state.lower().startswith("open") else "not live"
    return kind, live, why, state


def read_registered(repo, findings):
    path = os.path.join(repo, REGISTERED)
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    out = []
    for entry in data.get("lanes", []):
        name = entry.get("lane") or ""
        if not name:
            findings.append("%s carries an entry with no lane name" % REGISTERED)
            continue
        out.append({
            "name": name,
            "key": norm(name),
            "agent": entry.get("agent") or "",
            "why": clean(entry.get("why") or ""),
            "not_in_use": entry.get("not_in_use") or None,
        })
    return out


def read_roster(repo):
    """Who the scheduler holds, from the roster the scheduler's own answer wrote."""
    path = os.path.join(repo, ROSTER)
    if not os.path.isfile(path):
        return set()
    with open(path, encoding="utf-8") as fh:
        return set(AGENTID.findall(fh.read()))


def read_next(repo):
    """The next-action table: one row per lane's next move. It is a view, so each row is joined to the row it is
    about by the task-table id it names, and a row that names none is reported rather than counted as a lane."""
    path = os.path.join(repo, NEXT)
    if not os.path.isfile(path):
        return []
    out, header = [], None
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if not line.lstrip().startswith("|"):
                continue
            cells = split_row(line)
            if header is None:
                header = cells
                continue
            if all(set(c) <= set("-: ") for c in cells):
                continue
            first = cells[0] if cells else ""
            out.append({"name": clean(first, 80), "ids": {"AT-%s" % m for m in ATID.findall(first)}})
    return out


def build(repo):
    findings, notes = [], []
    at_rows = read_agent_tasks(repo, findings)
    if at_rows is None:
        return None, ["%s not found: the task table is the source every row comes from" % TASKS]
    registered = read_registered(repo, findings)
    roster = read_roster(repo)
    next_rows = read_next(repo)

    by_key, rows = {}, []
    for row in at_rows:
        name = row.get("lane", "").strip()
        kind, live, why, state = kind_and_live(row)
        agent = row.get("agent", "").strip().strip("`")
        if agent == "none":
            agent = ""
        if live == "live" and agent and agent != "none" and roster and agent not in roster:
            live = "not live"
        entry = {
            "key": norm(name), "name": name, "agent": agent,
            "kind": kind, "live": live, "why": why, "state": state,
            "for": purpose(row), "sources": ["AGENT-TASKS.md %s" % row.get("id", "")],
            "benchmark": row.get("benchmark", "").strip(), "brings": row.get("brings-back", "").strip(),
        }
        by_key[entry["key"]] = entry
        rows.append(entry)

    for reg in registered:
        hit = by_key.get(reg["key"])
        if hit:
            hit["sources"].append("lanes-registered.json")
            if reg["not_in_use"]:
                hit["live"] = "not live"
                hit["why"] = "registered, then taken off the board: %s" % clean(
                    reg["not_in_use"].get("reason", ""), 120)
            if not hit["agent"]:
                hit["agent"] = reg["agent"]
            if not hit["for"]:
                hit["for"] = reg["why"]
            if hit["kind"] == "task":
                # A registration is one of the two ways a row is a lane; this one has it.
                hit["kind"] = "lane"
                hit["why"] = "registered as a lane"
            continue
        live = "live" if (reg["agent"] and reg["agent"] in roster and not reg["not_in_use"]) else "not live"
        why = ("registered as a lane, and taken off the board: %s" % clean(reg["not_in_use"].get("reason", ""), 120)
               if reg["not_in_use"] else
               "registered as a lane" + ("" if reg["agent"] else ", and nobody carries it"))
        entry = {
            "key": reg["key"], "name": reg["name"], "agent": reg["agent"], "kind": "lane",
            "live": live, "why": why, "state": "", "for": reg["why"],
            "sources": ["lanes-registered.json"], "benchmark": "", "brings": "",
        }
        by_key[reg["key"]] = entry
        rows.append(entry)

    # A NEXT.md row belongs to the task-table row it names, and to nothing else. A row that names none is a next
    # action with no lane behind it, which is a finding, not a row of this registry.
    by_at = {row["sources"][0].split()[-1]: row for row in rows if row["sources"]}
    loose = []
    for nrow in next_rows:
        hit = next((by_at[i] for i in sorted(nrow["ids"]) if i in by_at), None)
        if hit:
            hit["sources"].append("NEXT.md")
        else:
            loose.append(nrow["name"])
    if loose:
        findings.append("`_shared/NEXT.md` carries a next action that names no task-table row, so no lane behind it"
                        " is on record: %s" % "; ".join(loose))

    order = {"lane": 0, "task": 1}
    rows.sort(key=lambda r: (order[r["kind"]], 0 if r["live"] == "live" else 1, r["name"].lower()))
    c = {
        "rows": len(rows),
        "lanes": sum(1 for r in rows if r["kind"] == "lane"),
        "lanes_live": sum(1 for r in rows if r["kind"] == "lane" and r["live"] == "live"),
        "tasks": sum(1 for r in rows if r["kind"] == "task"),
        "tasks_live": sum(1 for r in rows if r["kind"] == "task" and r["live"] == "live"),
        "agents": len({r["agent"] for r in rows if r["agent"] and r["agent"] != "none"}),
    }
    c["lanes_not_live"] = c["lanes"] - c["lanes_live"]
    c["tasks_not_live"] = c["tasks"] - c["tasks_live"]
    notes.append("`_shared/AGENT-TASKS.md` %d row(s)" % len(at_rows))
    notes.append("`_knowledge/lanes-registered.json` %d registered lane(s)" % len(registered))
    notes.append("`_shared/NEXT.md` %d next action(s), each joined to the row it names" % len(next_rows))
    notes.append("`_shared/AGENT-ROSTER.md` %d agent(s), which is what `live` is read against" % len(roster))
    return {"rows": rows, "counts": c, "notes": notes, "findings": findings}, []


def render(model):
    c = model["counts"]
    out = []
    add = out.append
    add("# LANE-REGISTRY")
    add("")
    add("**The registry.** One generated file, one rule, one count. \"How many lanes are there, and how many are"
        " working\" has one answer and it is in the counts below. Every other file that describes itself as the lane"
        " registry points here and carries no count of its own: `_shared/AGENT-TASKS.md` is the task table,"
        " `_knowledge/LANES.md` is the per-project map, `_shared/NEXT.md` is the next-action table, and `AGENTS.md`"
        " and `_knowledge/CONTRACT.md` name this file and no other.")
    add("")
    add("**The rule, and it is the whole rule.** A row is a **lane** when something re-arms it: it names a wake, a"
        " subscription or a standing condition that brings it back, or its agent is main, which is on every channel"
        " and is re-armed by the owner's own messages - or when the estate registered it as a lane in"
        " `_knowledge/lanes-registered.json`. Every other row is a **task**: work with one result, carried by a todo,"
        " finished when the result lands. `_shared/AGENT-ROSTER.md` already states this rule for agents (\"an agent"
        " with no wake and no subscription is a task rather than a lane\"); this applies it to every row instead of"
        " to agents alone. No row is classified by hand: `scripts/registry.py` reads the cell and applies the rule.")
    add("")
    add("**Live** means two things at once: the row's own state cell says `open` in `_shared/AGENT-TASKS.md` (or its"
        " registration carries no `not_in_use`), and the agent the row names is on `_shared/AGENT-ROSTER.md`, which is"
        " the scheduler's own answer. `not live` is the estate's own word for a row that is dormant, stopped, retired,"
        " withdrawn or parked, and it is not a count of failures: a lane parked with a written condition is doing what"
        " it was told. A row whose agent the roster no longer holds is `not live` even when its cell still says"
        " `open`, which is the dead-id case the roster exists to catch.")
    add("")
    add("**Run it, do not edit it.** `python3 scripts/registry.py --repo . --write` rebuilds this file from"
        " `_shared/AGENT-TASKS.md`, `_knowledge/lanes-registered.json` and `_shared/NEXT.md`;"
        " `python3 scripts/registry.py --repo . --check` exits 0 only when the copy on disk is what those sources"
        " produce. `python3 scripts/registry-counts.py --repo .` fails when any file that calls itself a registry"
        " states a lane count that is not this file's.")
    add("")
    add("## The counts")
    add("")
    add("- **%d lane(s)**, %d live, %d not live." % (c["lanes"], c["lanes_live"], c["lanes_not_live"]))
    add("- **%d task(s)**, %d live, %d not live." % (c["tasks"], c["tasks_live"], c["tasks_not_live"]))
    add("- **%d row(s)** in all, on **%d agent(s)**." % (c["rows"], c["agents"]))
    add("")
    add("Read from: " + "; ".join(model["notes"]) + ".")
    add("")
    add("## The lanes")
    add("")
    add("| lane | agent | live | what it is for | sources |")
    add("| --- | --- | --- | --- | --- |")
    for row in [r for r in model["rows"] if r["kind"] == "lane"]:
        add("| %s | %s | %s | %s | %s |" % (row["name"], row["agent"] or "-", row["live"],
                                            row["for"] or "-", ", ".join(sorted(set(row["sources"])))))
    add("")
    add("## The tasks")
    add("")
    add("| task | agent | live | what it is for | sources |")
    add("| --- | --- | --- | --- | --- |")
    for row in [r for r in model["rows"] if r["kind"] == "task"]:
        add("| %s | %s | %s | %s | %s |" % (row["name"], row["agent"] or "-", row["live"],
                                            row["for"] or "-", ", ".join(sorted(set(row["sources"])))))
    add("")
    add("## Findings")
    add("")
    if model["findings"]:
        for f in model["findings"]:
            add("- %s" % f)
    else:
        add("- none: every row of every source is classified, and every row `_shared/NEXT.md` carries is joined to a"
            " row above.")
    add("")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="one registry: what is a lane, what is a task, and who is on it")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    model, errors = build(args.repo)
    if model is None:
        for e in errors:
            print("registry: %s" % e, file=sys.stderr)
        return 2
    text = render(model)
    path = os.path.join(args.repo, OUT)
    c = model["counts"]
    if args.json:
        print(json.dumps(model, indent=1, ensure_ascii=False))
        return 0
    if args.write:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        print("registry: wrote %s: %d lane(s) (%d live), %d task(s) (%d live), %d row(s)"
              % (OUT, c["lanes"], c["lanes_live"], c["tasks"], c["tasks_live"], c["rows"]))
        return 0
    if args.check:
        if not os.path.isfile(path):
            print("registry: %s does not exist; run --write" % OUT, file=sys.stderr)
            return 1
        with open(path, encoding="utf-8") as fh:
            on_disk = fh.read()
        # Trailing blank lines are the editor's, not the file's: the web editor that lands this tree writes one more
        # newline than it was given, and a check that reds on that is a check that gets switched off.
        if on_disk.rstrip("\n") != text.rstrip("\n"):
            import difflib
            diff = list(difflib.unified_diff(on_disk.splitlines(), text.splitlines(),
                                             "on disk", "from sources", lineterm="", n=1))
            print("registry: %s is not what its sources produce (%d diff line(s))" % (OUT, len(diff)),
                  file=sys.stderr)
            for line in diff[:40]:
                print(line, file=sys.stderr)
            return 1
        print("registry: CLEAN  %d lane(s) (%d live), %d task(s) (%d live), %d row(s)"
              % (c["lanes"], c["lanes_live"], c["tasks"], c["tasks_live"], c["rows"]))
        return 0
    print("registry: %d lane(s) (%d live), %d task(s) (%d live), %d row(s)"
          % (c["lanes"], c["lanes_live"], c["tasks"], c["tasks_live"], c["rows"]))
    for f in model["findings"]:
        print("registry: finding: %s" % f)
    return 0


if __name__ == "__main__":
    sys.exit(main())
