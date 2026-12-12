#!/usr/bin/env python3
"""assign-loop - the queue of project-level tasks, who holds each one, and the run that proves it.

Why this exists. `_shared/AGENT-TASKS.md` binds every lane to an agent and measures whether the lane's result landed, but
every row in it already names its agent: there was nothing to hand out, so "an agent finished and took the next task" was
a sentence in a header and not a thing the tree could do. On 2026-12-10 at 00:02 main ruled the four gaps in: no
unassigned queue, no sizer, no assignment record, no refusal when a lane sits idle with work queued.

`_shared/TASK-QUEUE.md` is that queue and this is its only writer. Each row is one project-level task, sized by a
benchmark in the same three shapes the table uses, so the task's own measurement decides whether it is done. Nothing here
takes an agent's word for anything: a task closes when `measure()` says the artifact is at target, and the row records the
run id that measured it.

Three modes:
  --check    exits 1 when a lane is idle with a queued task waiting, when a task is done without its artifact, when a task
             cannot be measured, or when a task's benchmark would pass on an empty tree (a dead repo could pass it, which
             is worse than no task at all)
  --assign   closes the tasks whose measurement is met, then gives the oldest unassigned task to an idle lane, writing the
             lane and the run id on both halves
  --prove    the planted cases in both directions, on a fixture tree, then nothing

Exit: 0 clean (or the assignment written), 1 a refusal, 2 nothing to read.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import re
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
QUEUE = os.path.join("_shared", "TASK-QUEUE.md")
TABLE = os.path.join("_shared", "AGENT-TASKS.md")
QUEUE_COLUMNS = ["id", "task", "size", "parent", "lane", "assigned_run", "done_run"]
AGENT_ID = re.compile(r"agent-[0-9A-Z]{26}")


def load_table_module():
    spec = importlib.util.spec_from_file_location("agent_table", os.path.join(HERE, "agent-table.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def read_md_table(path, columns):
    """Read the first markdown table whose first column is `id`, and refuse one that is missing a column."""
    if not os.path.isfile(path):
        return None, "%s does not exist" % path
    with open(path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    header, rows, inside = None, [], False
    for line in lines:
        if not line.strip().startswith("|"):
            if inside:
                break
            continue
        row = cells(line)
        if header is None:
            if row and row[0].lower() == "id":
                header = [c.lower() for c in row]
                inside = True
            continue
        if set("".join(row)) <= set("-: "):
            continue
        rows.append(dict(zip(header, row)))
    if header is None:
        return None, "%s holds no table whose first column is `id`" % path
    missing = [c for c in columns if c not in header]
    if missing:
        return None, "%s is missing column(s): %s" % (path, ", ".join(missing))
    return rows, None


def write_md_table(path, rows, columns):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.strip().startswith("|") and cells(line) and cells(line)[0].lower() == "id":
            start = i
            break
    if start is None:
        raise SystemExit("assign-loop/1  NO TABLE  %s holds no table to write" % path)
    end = start
    while end < len(lines) and lines[end].strip().startswith("|"):
        end += 1
    out = lines[: start + 2]  # header and the dash row
    for r in rows:
        out.append("| " + " | ".join(r.get(c, "") for c in columns) + " |")
    out.extend(lines[end:])
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


def size_problem(agent_table, spec):
    """(problem, why) for a task's size, or (None, None) when the benchmark can carry a task.

    Two refusals beyond a malformed benchmark, and they are the point of the sizer:
      * a benchmark that cannot be measured here is a task nobody can close;
      * a benchmark that a measurement of zero would satisfy passes on an empty tree, so a dead repository could mark
        the task done. That is worse than no task: it is a green light wired to nothing.
    """
    spec = (spec or "").strip()
    if not spec:
        return "unsized", "the task names no benchmark, so nothing can close it"
    m = agent_table.BENCH.match(spec)
    if not m:
        return "unmeasurable", "`%s` is not `<metric>(<args>) target=<n>`" % spec
    metric, _args, target, op = m.group(1), m.group(2), int(m.group(3)), m.group(4) or ">="
    if metric in agent_table.ACTIVITY:
        return "activity", "`%s` counts activity, not a result" % metric
    if metric not in agent_table.METRICS:
        return "unknown-metric", "`%s` is not one of %s" % (metric, ", ".join(agent_table.METRICS))
    empty = {"<=": 0 <= target, "==": 0 == target}.get(op, 0 >= target)
    if empty:
        return ("vacuous",
                "`%s` is satisfied by a measurement of zero, so an empty tree would close it; set a target that "
                "only a real deliverable reaches" % spec)
    return None, None


def normalise(rows):
    """A cell that holds `-` holds nothing. The table writes a dash for "no value", and a dash read as a value made
    every unassigned task look assigned to a lane called `-`."""
    for r in rows:
        for c in ("parent", "lane", "assigned_run", "done_run"):
            if (r.get(c) or "").strip() in ("-", "\u2014", ""):
                r[c] = ""
    return rows


def read_queue(repo):
    rows, why = read_md_table(os.path.join(repo, QUEUE), QUEUE_COLUMNS)
    return (normalise(rows) if rows is not None else None), why


def read_lanes(agent_table, repo):
    try:
        return agent_table.read_table(repo), None
    except (OSError, ValueError) as exc:
        return None, str(exc)


def measured(agent_table, repo, spec):
    """The measurement for a task's size, or a dict saying why there is none."""
    problem, why = size_problem(agent_table, spec)
    if problem:
        return {"ok": False, "why": why}
    try:
        got = agent_table.measure(repo, spec)
    except ValueError as exc:
        return {"ok": False, "why": str(exc)}
    if got.get("not_measured"):
        return {"ok": False, "why": got.get("how") or "the tree cannot measure it"}
    return {"ok": True, "met": bool(got["met"]), "how": got["how"], "value": got["value"], "target": got["target"]}


def idle_lanes(agent_table, repo, lanes, queue):
    """A lane with nothing to do, decided by measurement where the table allows it.

    `idle` in the table is one way to say it. The other is the lane's own benchmark measuring at target while no queued
    task is assigned to it: the lane's result has landed, so an agent on it has nothing in hand. A lane that is parked
    with a named condition is not idle - it is waiting, and the queue is not what it is waiting for.
    """
    held = {r["lane"] for r in queue if r.get("lane") and not r.get("done_run")}
    out = []
    for row in lanes:
        # The state cell carries its date and reason after the word - "dormant; checked against the roster
        # 2026-12-10", "retired 2026-12-11: the target is closed" - so the state itself is the first word.
        lid = row["id"]
        parts = (row.get("state") or "").strip().lower().split()
        state = parts[0].strip(";:,") if parts else ""
        if not AGENT_ID.search(row.get("agent") or ""):
            continue
        if lid in held:
            continue
        if state == "idle":
            out.append((lid, "the table says idle"))
            continue
        if state in ("dormant", "unmanned", "blocked", "parked", "stopped", "retired"):
            continue
        got = measured(agent_table, repo, row.get("benchmark", ""))
        if got["ok"] and got["met"]:
            out.append((lid, "its own benchmark measures at target: %s" % got["how"]))
    return out


def check(agent_table, repo, run_id=None):
    queue, why = read_queue(repo)
    if queue is None:
        return 2, ["assign-loop/1  NOT MEASURED  %s" % why]
    lanes, why = read_lanes(agent_table, repo)
    if lanes is None:
        return 2, ["assign-loop/1  NOT MEASURED  %s" % why]

    fails, notes = [], []
    for r in queue:
        problem, why = size_problem(agent_table, r.get("size", ""))
        if problem:
            fails.append("%s (%s): %s" % (r["id"], problem, why))
            continue
        got = measured(agent_table, repo, r.get("size", ""))
        if not got["ok"]:
            fails.append("%s: the tree cannot measure it: %s" % (r["id"], got["why"]))
            continue
        if r.get("done_run"):
            if got["met"]:
                notes.append("%s done at %s, measured %s" % (r["id"], r["done_run"], got["how"]))
            else:
                fails.append("%s is marked done at %s and its own measurement disagrees: %s - a task closes on its "
                             "artifact, not on a row saying so" % (r["id"], r["done_run"], got["how"]))
        if r.get("lane") and r["lane"] not in {x["id"] for x in lanes}:
            fails.append("%s is assigned to %s, which is not a row in %s" % (r["id"], r["lane"], TABLE))

    idle = idle_lanes(agent_table, repo, lanes, queue)
    waiting = [r for r in queue if not r.get("lane") and not r.get("done_run")]
    if waiting and idle:
        fails.append("%d lane(s) idle with %d queued task(s) waiting: %s - an agent with nothing in hand while the "
                     "queue is not empty is the night ending the way it always has"
                     % (len(idle), len(waiting), ", ".join("%s (%s)" % (l, w) for l, w in idle[:6])))
    line = ("assign-loop/1  %s  %d queued, %d assigned, %d done, %d idle lane(s), %d waiting"
            % ("CLEAN" if not fails else "REFUSED", len(queue),
               sum(1 for r in queue if r.get("lane") and not r.get("done_run")),
               sum(1 for r in queue if r.get("done_run")), len(idle), len(waiting)))
    return (0 if not fails else 1), [line] + ["  red: " + f for f in fails] + ["  ok: " + n for n in notes]


def assign(agent_table, repo, run_id):
    queue, why = read_queue(repo)
    if queue is None:
        return 2, ["assign-loop/1  NOT MEASURED  %s" % why]
    lanes, why = read_lanes(agent_table, repo)
    if lanes is None:
        return 2, ["assign-loop/1  NOT MEASURED  %s" % why]
    out, changed = [], False

    # 1. Close what its own measurement closes, and free the lane.
    for r in queue:
        if not r.get("lane") or r.get("done_run"):
            continue
        got = measured(agent_table, repo, r.get("size", ""))
        if got["ok"] and got["met"]:
            r["done_run"] = run_id
            changed = True
            out.append("%s done, measured %s, at run %s" % (r["id"], got["how"], run_id))
        elif got["ok"]:
            out.append("%s held by %s: measured %s, target not reached" % (r["id"], r["lane"], got["how"]))
        else:
            out.append("%s held by %s: %s" % (r["id"], r["lane"], got["why"]))

    # 2. Give the oldest unassigned task to an idle lane, and record the run that proves the assignment.
    idle = idle_lanes(agent_table, repo, lanes, queue)
    for lid, why_idle in idle:
        waiting = [r for r in queue if not r.get("lane") and not r.get("done_run")]
        if not waiting:
            break
        nxt = waiting[0]
        problem, why = size_problem(agent_table, nxt.get("size", ""))
        if problem:
            out.append("%s not assigned: %s (%s)" % (nxt["id"], problem, why))
            continue
        nxt["lane"], nxt["assigned_run"] = lid, run_id
        changed = True
        out.append("%s assigned to %s at run %s (%s; the lane was idle because %s)"
                   % (nxt["id"], lid, run_id, nxt.get("size", ""), why_idle))

    if changed:
        write_md_table(os.path.join(repo, QUEUE), queue, QUEUE_COLUMNS)
    still = [r["id"] for r in queue if not r.get("lane") and not r.get("done_run")]
    line = ("assign-loop/1  %s  run %s, %d event(s), %d task(s) still waiting"
            % ("WROTE" if changed else "NOTHING TO DO", run_id, len(out), len(still)))
    return (0 if not still else 1), [line] + ["  " + o for o in out]


# ------------------------------------------------------------------ the planted cases

FIXTURE_TABLE = """# AGENT-TASKS

| id | lane | agent | task | result | benchmark | alarm | last | state | return | brings-back |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AT-01 | A lane that delivered | `agent-01M80KM63GD47E9MXKG17X0HB3` | something that landed | the file | landed(glob=landed.txt) target=1 | 48h | 2026-12-10T00:00+02:00 | open | - | - |
| AT-02 | A parked lane | none | waiting on a condition | - | landed(glob=never.txt) target=1 | 48h | 2026-12-10T00:00+02:00 | dormant | when X | - |
"""

FIXTURE_QUEUE = """# TASK-QUEUE

| id | task | size | parent | lane | assigned_run | done_run |
| --- | --- | --- | --- | --- | --- | --- |
| Q-01 | a task whose artifact is already on disk | landed(glob=landed.txt) target=1 | - | AT-01 | 20261210T000000Z | - |
| Q-02 | the next project-level task | landed(glob=next.txt) target=1 | - | - | - | - |
"""


def fixture(root, queue=None, landed=True):
    os.makedirs(os.path.join(root, "_shared"), exist_ok=True)
    with open(os.path.join(root, TABLE), "w", encoding="utf-8") as f:
        f.write(FIXTURE_TABLE)
    with open(os.path.join(root, QUEUE), "w", encoding="utf-8") as f:
        f.write(queue if queue is not None else FIXTURE_QUEUE)
    if landed:
        open(os.path.join(root, "landed.txt"), "w").write("the deliverable\n")


def prove(agent_table):
    cases = []
    tmp = tempfile.mkdtemp(prefix="assign-loop-prove-")
    try:
        # 1. an idle lane with a queued task waiting is a refusal
        root = os.path.join(tmp, "idle-with-queue")
        fixture(root, queue="""# TASK-QUEUE

| id | task | size | parent | lane | assigned_run | done_run |
| --- | --- | --- | --- | --- | --- | --- |
| Q-01 | a task nobody holds | landed(glob=next.txt) target=1 | - | - | - | - |
""")
        rc, lines = check(agent_table, root)
        cases.append(("an idle lane with queued work", rc == 1 and any("idle" in l for l in lines)))

        # 2. the control: the same lane idle with an empty queue is clean
        root = os.path.join(tmp, "idle-empty")
        fixture(root, queue="""# TASK-QUEUE

| id | task | size | parent | lane | assigned_run | done_run |
| --- | --- | --- | --- | --- | --- | --- |
""")
        rc, lines = check(agent_table, root)
        cases.append(("the control: an idle lane and an empty queue", rc == 0))

        # 3. a benchmark an empty tree satisfies is refused, not queued
        root = os.path.join(tmp, "vacuous")
        fixture(root, queue="""# TASK-QUEUE

| id | task | size | parent | lane | assigned_run | done_run |
| --- | --- | --- | --- | --- | --- | --- |
| Q-01 | a task a dead repo could pass | landed(glob=nothing.txt) target=0 | - | - | - | - |
""", landed=False)
        rc, lines = check(agent_table, root)
        cases.append(("a benchmark that passes on an empty tree", rc == 1 and any("vacuous" in l for l in lines)))

        # 4. done claimed with no artifact behind it
        root = os.path.join(tmp, "claimed")
        fixture(root, queue="""# TASK-QUEUE

| id | task | size | parent | lane | assigned_run | done_run |
| --- | --- | --- | --- | --- | --- | --- |
| Q-01 | a task somebody says is finished | landed(glob=next.txt) target=1 | - | AT-01 | 20261210T000000Z | 20261210T000100Z |
""")
        rc, lines = check(agent_table, root)
        cases.append(("done claimed without the artifact", rc == 1 and any("disagrees" in l for l in lines)))

        # 5. a task that cannot be measured here
        root = os.path.join(tmp, "unmeasurable")
        fixture(root, queue="""# TASK-QUEUE

| id | task | size | parent | lane | assigned_run | done_run |
| --- | --- | --- | --- | --- | --- | --- |
| Q-01 | a task with no benchmark |  | - | - | - | - |
""")
        rc, lines = check(agent_table, root)
        cases.append(("a task with no benchmark", rc == 1 and any("unsized" in l for l in lines)))

        # 6. the demonstration: one run closes the delivered task and hands out the next
        root = os.path.join(tmp, "handover")
        fixture(root)
        rc, lines = assign(agent_table, root, "20261210T000200Z")
        closed = any("Q-01 done" in l and "landed" in l and "20261210T000200Z" in l for l in lines)
        handed = any("Q-02 assigned to AT-01" in l and "20261210T000200Z" in l for l in lines)
        reread, _ = read_queue(root)
        recorded = (reread[0]["done_run"] == "20261210T000200Z" and reread[1]["lane"] == "AT-01"
                    and reread[1]["assigned_run"] == "20261210T000200Z")
        cases.append(("one run closes a task and assigns the next, and the row carries both run ids",
                      closed and handed and recorded))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    ok = sum(1 for _n, good in cases if good)
    for name, good in cases:
        print("%s  %s" % ("ok  " if good else "FAIL", name))
    print("assign-loop/1  prove  %d/%d cases hold" % (ok, len(cases)))
    return 0 if ok == len(cases) else 1


def main(argv=None):
    ap = argparse.ArgumentParser(prog="assign-loop")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--run", default=None, help="the run id to record against an assignment or a completion")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--assign", action="store_true")
    g.add_argument("--prove", action="store_true")
    a = ap.parse_args(argv)

    agent_table = load_table_module()
    if a.prove:
        return prove(agent_table)
    run_id = a.run or time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    if a.assign:
        rc, lines = assign(agent_table, a.repo, run_id)
    else:
        rc, lines = check(agent_table, a.repo)
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main())
