#!/usr/bin/env python3
"""agents - the registry that makes "25 agents" a query instead of a claim.

He keeps asking for 25 agents and the estate could not answer: `_knowledge/LANES.md` counts lanes, `_shared/AGENT-TASKS.md`
counts items, and nothing counted the agents that actually exist. The live set is the scheduler's own answer, so this
takes that answer and writes one file from it.

    tools tasks list --with-cost --json > /tmp/tasks.json
    python3 scripts/agents.py --tasks /tmp/tasks.json --write    # write _shared/AGENTS.json
    python3 scripts/agents.py --tasks /tmp/tasks.json --check    # fail when the file no longer matches the scheduler

Every row names the agent id, the task it was created for, whether it is live, its wake schedules, its expiry and its
model mode. A row is a fact about the scheduler at `generated_at`, not about what the agent has achieved.
"""
import argparse
import json
import os
import sys
from datetime import datetime

OUT = os.path.join("_shared", "AGENTS.json")


def first_line(text):
    for line in (text or "").split("\n"):
        if line.strip():
            return line.strip()
    return ""


def build(tasks):
    rows = []
    for t in tasks.get("task_agents") or []:
        wakes = t.get("wake_schedules") or []
        rows.append({
            "agent_id": t.get("agent_id", ""),
            "name": t.get("name") or first_line(t.get("task"))[:80],
            "kind": "task",
            "live": True,
            "model_mode": t.get("model_mode", ""),
            "wakes": [{"next_fire_at": w.get("next_fire_at", ""), "summary": w.get("schedule_summary", ""),
                       "platform_owned": bool(w.get("platform_owned"))} for w in wakes],
            "expires_at": t.get("expires_at", ""),
            "last_active": t.get("last_active", ""),
            "cost_today_pct": t.get("cost_today_pct"),
            "linked_todos": t.get("linked_todos") or [],
        })
    rows.sort(key=lambda r: (r["name"] or "").lower())
    with_wake = sum(1 for r in rows if r["wakes"])
    return {
        "schema": "zt-agents/1",
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "source": "tools tasks list --with-cost --json: the scheduler's own answer, not a file read from memory",
        "counts": {"agents": len(rows), "live": len(rows), "with_wake": with_wake, "without_wake": len(rows) - with_wake},
        "agents": rows,
    }


def substance(doc):
    """The agent set and what each row says about it, without the clock.

    `last_active` and `cost_today_pct` move every run; committing them every half hour would bury the changes that matter.
    """
    return sorted((a.get("agent_id"), a.get("name"), len(a.get("wakes") or []), a.get("expires_at"))
                  for a in (doc.get("agents") or []))


def main(argv=None):
    ap = argparse.ArgumentParser(prog="agents")
    ap.add_argument("--tasks", required=True, help="the JSON that `tools tasks list --with-cost --json` printed")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    tasks = json.load(open(a.tasks, encoding="utf-8"))
    doc = build(tasks)
    path = os.path.join(a.repo, OUT)
    if a.write:
        if os.path.isfile(path):
            previous = json.load(open(path, encoding="utf-8"))
            if substance(previous) == substance(doc):
                print("agents: unchanged - %d agent(s), the scheduler's answer matches the file" % doc["counts"]["agents"])
                return 0
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(doc, ensure_ascii=False, indent=1) + "\n")
        print("agents: wrote %s - %d agent(s), %d with a wake, %d without"
              % (OUT, doc["counts"]["agents"], doc["counts"]["with_wake"], doc["counts"]["without_wake"]))
        return 0
    if not os.path.isfile(path):
        print("agents: FAIL - %s does not exist; run --write" % OUT)
        return 1
    on_disk = json.load(open(path, encoding="utf-8"))
    if [r["agent_id"] for r in on_disk.get("agents", [])] != [r["agent_id"] for r in doc["agents"]]:
        print("agents: FAIL - the agent set in %s is not the scheduler's set; run --write" % OUT)
        return 1
    print("agents: CLEAN - %s names %d agent(s), the scheduler's own count" % (OUT, doc["counts"]["agents"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
