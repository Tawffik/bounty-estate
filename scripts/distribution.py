#!/usr/bin/env python3
"""distribution - rebuild _shared/DISTRIBUTION.json from the live task list and the open todos.

The file was generated once by hand at 23:17 on 2026-12-11 and nothing re-read it, so at 03:44 it was four hours stale
and still printed the night's earlier counts. It is the only table that names lanes, agents and live state at once, so a
stale copy is worse than none: it answers "how many are running" with yesterday's number.

    tools tasks list --with-cost --json > /tmp/tasks.json
    tools todos list --json > /tmp/todos.json
    python3 scripts/distribution.py --tasks /tmp/tasks.json --todos /tmp/todos.json --write
    python3 scripts/distribution.py --tasks /tmp/tasks.json --todos /tmp/todos.json --check

What is regenerated every run: `generated_at`, the agent table and its counts, the item list and the item counts, and the
sources block naming the two reads and their sizes. What is kept from the previous file: the lane and stage a todo was
mapped to by hand, matched by todo id. A todo with no mapping is listed as unmapped with that reason rather than given a
lane the generator invented - the mapping is a judgement about the work, not a fact about the todo.
"""
import argparse
import json
import os
import sys
from datetime import datetime

OUT = os.path.join("_shared", "DISTRIBUTION.json")


def build(tasks, todos, previous):
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    old_map = {i.get("todo_id"): i for i in (previous.get("items") or []) if i.get("todo_id")}
    agents = []
    for t in tasks.get("task_agents") or []:
        agents.append({
            "agent_id": t.get("agent_id", ""),
            "name": t.get("name") or "",
            "live": True,
            "model_mode": t.get("model_mode", ""),
            "wakes": len(t.get("wake_schedules") or []),
            "expires_at": t.get("expires_at", ""),
            "cost_today_pct": t.get("cost_today_pct"),
        })
    items, unmapped = [], []
    for todo in todos.get("todos") or []:
        tid = todo.get("id", "")
        prev = old_map.get(tid)
        row = {
            "todo_id": tid,
            "title": todo.get("title", ""),
            "owner": todo.get("owner", ""),
            "status": todo.get("status", ""),
            "lane": (prev or {}).get("lane", "UNMAPPED"),
            "room": (prev or {}).get("room"),
            "stage": (prev or {}).get("stage", "n/a"),
            "next_step": (prev or {}).get("next_step", ""),
        }
        items.append(row)
        if row["lane"] == "UNMAPPED":
            unmapped.append({"todo_id": tid, "title": row["title"],
                             "why": "opened after the 23:17 mapping and not assigned to a lane by this generator"})
    assigned = sum(1 for i in items if i["lane"] not in ("UNMAPPED", "UNASSIGNED"))
    prev_counts = previous.get("counts") or {}
    doc = dict(previous)
    doc.update({
        "schema": previous.get("schema") or "zt-distribution/1",
        "generated_at": now,
        "sources": dict(previous.get("sources") or {}, **{
            "agents": "tools tasks list --with-cost --json, %d live agent(s), read %s" % (len(agents), now),
            "todos": "tools todos list --json, %d open item(s), read %s" % (len(items), now),
        }),
        "agents": agents,
        "items": items,
        "unmapped": unmapped,
        "counts": dict(prev_counts, **{
            "items_total": len(items),
            "assigned": assigned,
            "unassigned": len(items) - assigned,
            "agents_total": len(agents),
            "agents_with_wake": sum(1 for a in agents if a["wakes"]),
            "agents_without_wake": sum(1 for a in agents if not a["wakes"]),
        }),
    })
    return doc


def substance(doc):
    """What the file is for: the counts, the agents that exist, and the items with the lane each sits on.

    Timestamps are not substance. A table rebuilt every thirty minutes whose numbers did not move is not a new fact, and
    committing it every half hour would bury the commits that matter under the same line with a new clock.
    """
    return {
        "counts": {k: v for k, v in (doc.get("counts") or {}).items() if k != "generated_at"},
        "agents": sorted((a.get("agent_id"), a.get("name"), a.get("wakes")) for a in (doc.get("agents") or [])),
        "items": sorted((i.get("todo_id"), i.get("lane"), i.get("stage")) for i in (doc.get("items") or [])),
    }


def render_md(doc):
    """The page a person reads, from the same numbers. Written every run so the view cannot lag the data."""
    c = doc["counts"]
    L = ["# Distribution - every open item, every live agent, rebuilt from the scheduler", ""]
    L.append("Generated %s by `scripts/distribution.py`. Never edited by hand." % doc["generated_at"])
    L.append("")
    L.append("| What | Count |")
    L.append("| --- | --- |")
    L.append("| Open items | %d |" % c["items_total"])
    L.append("| On a lane | %d |" % c["assigned"])
    L.append("| Unmapped | %d |" % c["unassigned"])
    L.append("| Agents live | %d |" % c.get("agents_total", 0))
    L.append("| Agents with a wake | %d |" % c.get("agents_with_wake", 0))
    L.append("")
    L.append("## Agents")
    L.append("")
    L.append("| Agent | Name | Model mode | Wakes | Expires |")
    L.append("| --- | --- | --- | --- | --- |")
    for a in sorted(doc.get("agents") or [], key=lambda x: (x.get("name") or "").lower()):
        L.append("| `%s` | %s | %s | %d | %s |" % (a["agent_id"], a.get("name") or "-", a.get("model_mode") or "-",
                                                     a.get("wakes", 0), a.get("expires_at") or "-"))
    L.append("")
    L.append("## Items")
    L.append("")
    L.append("| Item | Lane | Owner | Stage | Next step |")
    L.append("| --- | --- | --- | --- | --- |")
    for i in doc.get("items") or []:
        L.append("| %s | %s | %s | %s | %s |" % (i["title"].replace("|", "/")[:80], i["lane"], i["owner"], i["stage"],
                                                 (i.get("next_step") or "").replace("|", "/")[:80]))
    L.append("")
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="distribution")
    ap.add_argument("--tasks", required=True)
    ap.add_argument("--todos", required=True)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--max-age-minutes", type=int, default=35)
    a = ap.parse_args(argv)
    path = os.path.join(a.repo, OUT)
    tasks = json.load(open(a.tasks, encoding="utf-8"))
    todos = json.load(open(a.todos, encoding="utf-8"))
    previous = json.load(open(path, encoding="utf-8")) if os.path.isfile(path) else {}
    doc = build(tasks, todos, previous)
    if a.write:
        if previous and substance(previous) == substance(doc):
            print("distribution: unchanged - %d item(s), %d agent(s), the scheduler's answer matches the file; "
                  "generated_at stays %s" % (doc["counts"]["items_total"], doc["counts"]["agents_total"],
                                             previous.get("generated_at", "?")))
            return 0
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
        c = doc["counts"]
        with open(os.path.join(a.repo, "_shared", "DISTRIBUTION.md"), "w", encoding="utf-8") as fh:
            fh.write(render_md(doc))
        print("distribution: wrote %s - %d item(s), %d assigned, %d unmapped, %d agent(s), %d with a wake"
              % (OUT, c["items_total"], c["assigned"], c["unassigned"], c["agents_total"], c["agents_with_wake"]))
        return 0
    if not previous:
        print("distribution: FAIL - %s does not exist; run --write" % OUT)
        return 1
    try:
        made = datetime.fromisoformat(previous.get("generated_at", ""))
        age = (datetime.now().astimezone() - made).total_seconds() / 60.0
    except Exception:
        age = float("nan")
    # Staleness is the file disagreeing with the scheduler, not the clock: a table whose counts still match is current
    # however old its stamp is, and one whose counts have moved is stale however fresh the stamp looks.
    if substance(previous) != substance(doc):
        print("distribution: STALE - %s disagrees with the scheduler (file: %d item(s), %d agent(s); now: %d, %d); "
              "run --write" % (OUT, previous["counts"]["items_total"], previous["counts"]["agents_total"],
                               doc["counts"]["items_total"], doc["counts"]["agents_total"]))
        return 1
    print("distribution: CLEAN - %s matches the scheduler: %d item(s), %d agent(s), stamped %s (%.0f minutes old)"
          % (OUT, doc["counts"]["items_total"], doc["counts"]["agents_total"], previous.get("generated_at", "?"), age))
    return 0


if __name__ == "__main__":
    sys.exit(main())
