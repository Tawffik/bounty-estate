#!/usr/bin/env python3
"""lane-brief - the five reads a lane does before it works, and the one line it writes when it stops.

The problem this closes. A lane's context resets, and what it needs to resume - what the programme is, what
the owner has ruled, what the last lanes decided - was spread across a 700-line rules file, a 300-line STATE,
and chat transcripts nobody can read twice. A lane that resets either re-derives all of it or invents it.

The protocol is fixed and has exactly five reads and one line:

  open    five reads, in this order, and nothing else: the programme's STATE, the owner's rule index, the last
          five lane decisions for that programme, the plan's section for the stage the lane is on, and the
timeline at its one path. If the
          STATE is missing the brief refuses; it does not fall back to a transcript, because a lane that resumes
          from a transcript has resumed from nothing. If the plan has no section for the stage, it refuses too:
          a lane that cannot say which stage it is on, and what that stage produces, has no brief.
  work    the lane works.
  close   one line: what was decided, with the evidence paths that prove it AND the knowledge file the lane read,
          appended to `_shared/LANE-DECISIONS.jsonl`. One line, no essay, no status update. A close that names no
          knowledge file is dropped: an answer that used no knowledge is not an answer, and recording it would make
          the estate's memory look better read than it is.
  check   every line in that log parses and names a programme that exists.

Why a JSONL log and not `_shared/DECISIONS.md`: that file is the register of the OWNER's decisions (D-nn),
keyed to project-brain. A lane decision is not his, is not numbered, and must never be mistaken for one.

Usage:
  python3 scripts/lane-brief.py open  --repo . --programme superdrug [--lane lane-name]
  python3 scripts/lane-brief.py close --repo . --programme superdrug --lane lane-name \
          --decision "one line" [--evidence path ...]
  python3 scripts/lane-brief.py check --repo .

Exit: 0 ok, 1 a bad line in the log (check) or a refused close, 2 the brief cannot be produced.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys

LOG = os.path.join("_shared", "LANE-DECISIONS.jsonl")
RULES = os.path.join("_shared", "OWNER-RULES.md")
PLAN = "BUG-BOUNTY-PLAN-2026-12-11.md"
# The one path to the timeline, for every lane, agent, model and room: _shared/TIMELINE.md.
# _shared/TIMELINE-PATH.json names it once and carries the Drive copy's id; scripts/timeline-path.py is the gate.
TIMELINE = os.path.join("_shared", "TIMELINE.md")
TIMELINE_RECORD = os.path.join("_shared", "TIMELINE-PATH.json")
PIPELINE = os.path.join("_knowledge", "targets", "%s", "PIPELINE.md")
STAGES = ("S0", "S1", "S2", "S3", "S4", "S5", "S6")
DECISION_KEYS = ("at", "lane", "programme", "decision", "evidence", "knowledge")
KNOWLEDGE_ROOTS = ("_knowledge/",)
STATE_NAMES = ("STATE.md", "STATE-NOW.md")
LAST_N = 5
MAX_DECISION = 400


def programme_dir(repo: str, slug: str) -> str:
    return os.path.join(repo, "programmes", slug)


def read_state(repo: str, slug: str) -> tuple[str, str]:
    """Return (path, text) of the programme's STATE, or raise SystemExit(2) explaining why not."""
    folder = programme_dir(repo, slug)
    if not os.path.isdir(folder):
        sys.exit("no such programme: programmes/%s does not exist under %s" % (slug, repo))
    for name in STATE_NAMES:
        path = os.path.join(folder, name)
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as fh:
                return path, fh.read()
    allow = os.path.join(repo, "scripts", "programme_records_allow.txt")
    reason = ""
    if os.path.isfile(allow):
        for line in open(allow, encoding="utf-8"):
            if line.startswith(slug + " ") or line.startswith(slug + "\t"):
                reason = line.split(None, 1)[1].strip()
    msg = ["programmes/%s holds no STATE.md, so there is nothing to resume from." % slug]
    if reason:
        msg.append("scripts/programme_records_allow.txt says why: %s" % reason)
    msg.append("A lane may not start work on a programme with no STATE. Write the STATE first.")
    sys.exit("\n".join(msg))


def state_summary(text: str, limit_sections: int = 14) -> str:
    """The lines of a STATE a resuming lane needs: the header block and the section headings."""
    out: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("#") or (stripped.startswith("`") and ":" in stripped) or stripped.startswith("**"):
            out.append(line.rstrip())
        if len(out) >= limit_sections:
            break
    return "\n".join(out)


def rule_index(repo: str) -> list[str]:
    path = os.path.join(repo, RULES)
    if not os.path.isfile(path):
        sys.exit("no %s: the owner's rules are the second read and the brief will not run without them" % RULES)
    rules: list[str] = []
    for line in open(path, encoding="utf-8"):
        m = re.match(r"^- \*\*(\d+)\*\* (.+)$", line.rstrip())
        if m:
            rules.append("- %s. %s" % (m.group(1), m.group(2)))
    return rules


def decisions(repo: str, slug: str, n: int = LAST_N) -> list[dict]:
    path = os.path.join(repo, LOG)
    if not os.path.isfile(path):
        return []
    rows: list[dict] = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("programme") in (slug, "estate"):
            rows.append(row)
    return rows[-n:]



def stage_of(repo: str, slug: str, override: str | None = None) -> tuple[str, str, str | None]:
    """Return (stage, why, closure note).

    Three shapes exist in `_knowledge/targets/<slug>/PIPELINE.md` and all three are real, so all three are read:
    a prose `**Stage: S3 - ...**` line, a stage table whose first row not marked `done` is the stage, and a file
    that says nothing about a stage at all. No file means S0, by the method's own rule: no file, no stage.
    A programme closed by an owner rule carries a `> **Closed ...**` banner, and that is returned as well, because
    a lane handed a stage on a closed programme would work a target its owner has refused.
    """
    if override:
        if override.upper() not in STAGES:
            sys.exit("--stage must be one of %s" % ", ".join(STAGES))
        return override.upper(), "given on the command line", None
    rel = PIPELINE % slug
    path = os.path.join(repo, rel)
    if not os.path.isfile(path):
        return "S0", ("no %s, and the method's rule is no file, no stage: a programme that has not entered the "
                      "pipeline is on S0" % rel), None
    text = open(path, encoding="utf-8").read()
    closed = None
    m = re.search(r"^>\s*\*\*Closed([^*\n]*)", text, re.M)
    if m:
        closed = " ".join(m.group(1).split()).strip(" :.-") or "closed, with no reason given in the banner"

    m = re.search(r"\*\*Stage:\s*(S[0-6])", text)
    if m:
        return m.group(1), "from %s" % rel, closed

    rows = re.findall(r"^\|\s*(S[0-6])\s*-\s*([^|]*)\|\s*([^|]*)\|", text, re.M)
    if rows:
        for stage, name, state in rows:
            if state.strip().lower() not in ("done", "complete", "closed"):
                return stage, ("from %s: %s - %s reads %r, which is the first stage not done"
                               % (rel, stage, name.strip(), state.strip())), closed
        return rows[-1][0], "from %s: every stage reads done" % rel, closed

    return "S0", ("from %s, which states no stage in prose or in a table, so the lowest stage not proven is S0" % rel), closed


def plan_section(repo: str, stage: str) -> tuple[str, list[str]]:
    """Return (heading, the lines of the plan's section for this stage). Refuses when the plan cannot answer."""
    path = os.path.join(repo, PLAN)
    if not os.path.isfile(path):
        sys.exit("%s is missing. It is the fourth read: a lane that does not know what its stage produces cannot "
                 "work, and the brief will not hand out three reads and call it a brief." % PLAN)
    lines = open(path, encoding="utf-8").read().splitlines()
    start = None
    for i, line in enumerate(lines):
        if re.match(r"^#{2,4}\s+%s\b" % re.escape(stage), line.strip()):
            start = i
            break
    if start is None:
        sys.exit("%s has no section for stage %s. The stage is the plan's, so a stage the plan does not describe "
                 "is a gap to close in the plan, not something to guess at." % (PLAN, stage))
    body: list[str] = [lines[start].strip()]
    for line in lines[start + 1:]:
        if line.startswith("###") or line.startswith("## "):
            break
        body.append(line)
    return lines[start].strip(), [l for l in body if l.strip()]



def stage_knowledge(repo: str, stage: str) -> list[str]:
    """The knowledge coverage for one stage, measured now, so a lane sees a gap before it works the stage."""
    import subprocess
    script = os.path.join(repo, "scripts", "stage-knowledge.py")
    if not os.path.isfile(script):
        return ["(scripts/stage-knowledge.py is missing, so the stage's knowledge coverage cannot be measured)"]
    p = subprocess.run([sys.executable, script, "--repo", repo, "--stage", stage, "--json"],
                       capture_output=True, text=True)
    if p.returncode != 0:
        return ["(the stage-knowledge audit failed: %s)" % (p.stderr.strip() or p.stdout.strip())[:200]]
    try:
        data = json.loads(p.stdout)
    except json.JSONDecodeError:
        return ["(the stage-knowledge audit returned something that is not JSON)"]
    rows = data.get("rows") or []
    out = ["%d of %d requirements present." % (len([r for r in rows if r["present"]]), len(rows))]
    for r in rows:
        if not r["present"]:
            out.append("MISSING: %s - expected at %s" % (r["need"], " or ".join(r["paths"])))
    if len(out) == 1:
        out.append("Nothing missing for this stage: the reading it requires exists in the tree.")
    return out


def timeline_head(repo: str) -> tuple:
    """The one path, its row count and its newest dated row. A brief that cannot name these has not read it."""
    p = os.path.join(repo, TIMELINE)
    if not os.path.exists(p):
        return (TIMELINE, 0, "missing - the timeline does not exist at that path")
    with open(p, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    rows = [ln for ln in text.splitlines() if ln.lstrip().startswith("|")]
    dates = re.findall(r"\b(2026-\d\d-\d\d)\b", text)
    return (TIMELINE, len(rows), max(dates) if dates else "no dated row")


def cmd_open(args) -> int:
    path, text = read_state(args.repo, args.programme)
    rules = rule_index(args.repo)
    last = decisions(args.repo, args.programme)

    print("LANE BRIEF - %s%s" % (args.programme, (" / " + args.lane) if args.lane else ""))
    print("=" * 72)
    print()
    print("READ 1 OF 5 - STATE: %s" % os.path.relpath(path, args.repo))
    print("-" * 72)
    print(state_summary(text))
    print()
    print("READ 2 OF 5 - THE OWNER'S RULES: %s (%d rules, titles only)" % (RULES, len(rules)))
    print("-" * 72)
    print("\n".join(rules))
    print()
    print("READ 3 OF 5 - LAST %d LANE DECISIONS: %s" % (LAST_N, LOG))
    print("-" * 72)
    if not last:
        print("(none recorded for %s or for the estate - you are the first lane to decide here)" % args.programme)
    for row in last:
        ev = row.get("evidence") or []
        print("- %s [%s] %s" % (row.get("at", "?"), row.get("lane", "?"), row.get("decision", "")))
        if ev:
            print("    evidence: %s" % ", ".join(ev))
    print()
    stage, why, closed = stage_of(args.repo, args.programme, args.stage)
    heading, body = plan_section(args.repo, stage)
    print("READ 4 OF 5 - THE PLAN FOR STAGE %s: %s" % (stage, PLAN))
    print("-" * 72)
    print("Stage %s, %s." % (stage, why))
    if closed:
        print()
        print("THIS PROGRAMME IS CLOSED: %s" % closed)
        print("The stage below is where the work stopped, not where it continues. Do not work a target its owner "
              "has refused; only he reverses the rule that closed it.")
    print()
    print("\n".join(body))
    print()
    print("READ 5 OF 5 - THE TIMELINE: %s (%d rows, newest %s)" % timeline_head(args.repo))
    print("-" * 72)
    print("One path for every lane, agent, model and room; the file is the authority and the Drive copy is")
    print("uploaded from it, not read back. Read the rows for your programme before you decide anything new:")
    print("    python3 scripts/timeline-path.py --repo . --show")
    print()
    print("KNOWLEDGE FOR %s, from _knowledge/STAGE-KNOWLEDGE.md:" % stage)
    print("-" * 72)
    for line in stage_knowledge(args.repo, stage):
        print(line)
    print()
    print("=" * 72)
    print("WHAT A LANE REPORTS (rule 90): the path, what it reached, and whether the bug is real and not a")
    print("duplicate. Whether the programme pays is part of the path; payout rails, KYC steps, review times and")
    print("report format are not lane work. A lane that leads with submission mechanics is off-rule.")
    print()
    print("Now say, in one line, which stage you are on, what the plan says that stage produces, and why.")
    print("When you stop: python3 scripts/lane-brief.py close --programme %s --lane <you> \\" % args.programme)
    print("             --decision \"<one line>\" --evidence <path> [--evidence <path> ...]")
    return 0


def cmd_close(args) -> int:
    if not os.path.isdir(programme_dir(args.repo, args.programme)):
        sys.exit("refused: programmes/%s does not exist" % args.programme)
    line = " ".join((args.decision or "").split())
    if not line:
        sys.exit("refused: a decision of nothing is not a decision")
    if len(line) > MAX_DECISION:
        sys.exit("refused: %d characters; a decision is one line, keep it under %d" % (len(line), MAX_DECISION))
    if not args.evidence:
        sys.exit("refused: a decision with no evidence path cannot be checked by the next lane")
    for p in args.evidence:
        if not os.path.exists(os.path.join(args.repo, p)):
            sys.exit("refused: evidence path does not exist: %s" % p)
    if not args.knowledge:
        sys.exit("dropped: this close names no knowledge file, so it counts as an empty answer. Pass --knowledge "
                 "with the file under _knowledge/ that the lane actually read, or the decision is not recorded.")
    for k in args.knowledge:
        if not any(k.startswith(root) for root in KNOWLEDGE_ROOTS):
            sys.exit("dropped: %s is not under %s. The knowledge a lane read is what makes its answer reviewable; "
                     "anything else is a note." % (k, " or ".join(KNOWLEDGE_ROOTS)))
        if not os.path.exists(os.path.join(args.repo, k)):
            sys.exit("dropped: knowledge file does not exist: %s" % k)
    row = {
        "at": dt.datetime.now().astimezone().replace(microsecond=0).isoformat(),
        "lane": args.lane or "unnamed",
        "programme": args.programme,
        "decision": line,
        "evidence": list(args.evidence),
        "knowledge": list(args.knowledge),
    }
    path = os.path.join(args.repo, LOG)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    print("recorded: %s" % json.dumps(row, ensure_ascii=False, sort_keys=True))
    return 0


def cmd_check(args) -> int:
    path = os.path.join(args.repo, LOG)
    if not os.path.isfile(path):
        print("lane-brief/1  CLEAN  0 decisions recorded yet")
        return 0
    bad = 0
    count = 0
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        count += 1
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            print("lane-brief/1  BAD  line %d is not JSON: %s" % (n, exc))
            bad += 1
            continue
        for key in DECISION_KEYS:
            if key not in row:
                print("lane-brief/1  BAD  line %d has no %s" % (n, key))
                bad += 1
                break
        else:
            if not os.path.isdir(programme_dir(args.repo, row["programme"])) and row["programme"] != "estate":
                print("lane-brief/1  BAD  line %d names programmes/%s, which does not exist"
                      % (n, row["programme"]))
                bad += 1
            elif not row["evidence"]:
                print("lane-brief/1  BAD  line %d carries no evidence" % n)
                bad += 1
            elif not row.get("knowledge"):
                print("lane-brief/1  BAD  line %d names no knowledge file, so the answer counts as empty" % n)
                bad += 1
    print("lane-brief/1  %s  %d decision(s) recorded, %d bad" % ("CLEAN" if not bad else "RED", count, bad))
    return 1 if bad else 0



def prove() -> int:
    """Planted cases in a throwaway repo: the three reads, one close, and the two refusals."""
    import tempfile
    import shutil
    cases = []

    def case(name, ok, detail=""):
        cases.append((name, ok, detail))

    tmp = tempfile.mkdtemp(prefix="lane-brief-prove-")
    try:
        os.makedirs(os.path.join(tmp, "programmes", "demo"))
        os.makedirs(os.path.join(tmp, "programmes", "parked"))
        os.makedirs(os.path.join(tmp, "_shared"))
        os.makedirs(os.path.join(tmp, "scripts"))
        with open(os.path.join(tmp, "programmes", "demo", "STATE.md"), "w", encoding="utf-8") as fh:
            fh.write("# demo STATE\n`tier: recon-only`\n## 1. Scope\n## 2. Open questions\n")
        os.makedirs(os.path.join(tmp, "_knowledge", "targets", "demo"))
        with open(os.path.join(tmp, "_knowledge", "targets", "demo", "PIPELINE.md"), "w", encoding="utf-8") as fh:
            fh.write("# PIPELINE.md - demo\n\n**Stage: S3 - endpoint inventory.** Set by the method lane.\n")
        for slug, pipe in (
            ("tabled", "# P\n\n| stage | state | proof |\n|---|---|---|\n| S0 - scope | done | x |\n"
                       "| S1 - dupes | partial | y |\n| S2 - recon | not started | z |\n"),
            ("closedone", "# P\n\n> **Closed 2026-12-07 by rule 55: not a target.**\n\n**Stage: S2 - recon.**\n"),
        ):
            os.makedirs(os.path.join(tmp, "programmes", slug))
            with open(os.path.join(tmp, "programmes", slug, "STATE.md"), "w", encoding="utf-8") as fh:
                fh.write("# %s STATE\n## 1. Scope\n" % slug)
            os.makedirs(os.path.join(tmp, "_knowledge", "targets", slug))
            with open(os.path.join(tmp, "_knowledge", "targets", slug, "PIPELINE.md"), "w", encoding="utf-8") as fh:
                fh.write(pipe)
        os.makedirs(os.path.join(tmp, "programmes", "nostage"))
        with open(os.path.join(tmp, "programmes", "nostage", "STATE.md"), "w", encoding="utf-8") as fh:
            fh.write("# nostage STATE\n## 1. Scope\n")
        os.makedirs(os.path.join(tmp, "_knowledge", "targets", "nostage"))
        with open(os.path.join(tmp, "_knowledge", "targets", "nostage", "PIPELINE.md"), "w", encoding="utf-8") as fh:
            fh.write("# PIPELINE.md - nostage\n\nNo stage line in this one.\n")
        plan = ["# the plan"]
        for st in ("S0", "S1", "S2", "S3", "S4", "S5", "S6"):
            plan += ["", "### %s - stage %s" % (st, st),
                     "**The question:** what %s asks." % st,
                     "**Produced:** the artefact of %s." % st,
                     "**The gate - done when:** %s is proven." % st]
        with open(os.path.join(tmp, "BUG-BOUNTY-PLAN-2026-12-11.md"), "w", encoding="utf-8") as fh:
            fh.write("\n".join(plan) + "\n")
        with open(os.path.join(tmp, "_shared", "OWNER-RULES.md"), "w", encoding="utf-8") as fh:
            fh.write("# rules\n- **1** Never send anything on his behalf.\n- **2** Money is the only measure.\n")
        with open(os.path.join(tmp, "scripts", "programme_records_allow.txt"), "w", encoding="utf-8") as fh:
            fh.write("parked  no STATE yet, and this is why\n")

        import io
        from contextlib import redirect_stdout
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["open", "--repo", tmp, "--programme", "demo", "--lane", "prove"])
        out = buf.getvalue()
        case("open exits 0", rc == 0, "rc=%d" % rc)
        case("open carries all five reads", out.count("READ ") == 5 and all(
            ("READ %d OF 5" % i) in out for i in (1, 2, 3, 4, 5)))
        case("open names the stage and where it came from",
             "Stage S3, from _knowledge/targets/demo/PIPELINE.md" in out)
        case("open prints what that stage produces", "**Produced:** the artefact of S3." in out)
        case("open prints the gate that stage has to pass", "**The gate - done when:** S3 is proven." in out)
        case("open shows the STATE's sections", "## 1. Scope" in out)
        case("open prints what a lane reports, rule 90", "WHAT A LANE REPORTS (rule 90)" in out)
        case("open shows the rule titles", "- 1. Never send anything on his behalf." in out)
        case("open says there are no decisions yet", "none recorded" in out)

        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["open", "--repo", tmp, "--programme", "demo", "--stage", "S5"])
        case("--stage overrides the pipeline file", "Stage S5, given on the command line" in buf.getvalue()
             and "the artefact of S5." in buf.getvalue())

        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["open", "--repo", tmp, "--programme", "tabled"])
        case("a stage table sets the first stage not done",
             "Stage S1, from _knowledge/targets/tabled/PIPELINE.md" in buf.getvalue()
             and "the first stage not done" in buf.getvalue())

        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["open", "--repo", tmp, "--programme", "closedone"])
        case("a closed programme says so before the stage", "THIS PROGRAMME IS CLOSED" in buf.getvalue()
             and "rule 55" in buf.getvalue())

        buf = io.StringIO()
        with redirect_stdout(buf):
            main(["open", "--repo", tmp, "--programme", "nostage"])
        case("a pipeline file with no stage line falls to S0", "Stage S0" in buf.getvalue()
             and "no stage" in buf.getvalue())

        try:
            with redirect_stdout(io.StringIO()):
                main(["open", "--repo", tmp, "--programme", "demo", "--stage", "S9"])
            case("--stage refuses a stage that does not exist", False, "it did not refuse")
        except SystemExit as exc:
            case("--stage refuses a stage that does not exist", "must be one of" in str(exc), str(exc)[:60])

        plan_path = os.path.join(tmp, "BUG-BOUNTY-PLAN-2026-12-11.md")
        kept = open(plan_path, encoding="utf-8").read()
        open(plan_path, "w", encoding="utf-8").write("# the plan\n\n### S0 - only S0\n**Produced:** x.\n")
        try:
            with redirect_stdout(io.StringIO()):
                main(["open", "--repo", tmp, "--programme", "demo"])
            case("open refuses a stage the plan does not describe", False, "it did not refuse")
        except SystemExit as exc:
            case("open refuses a stage the plan does not describe", "has no section for stage S3" in str(exc),
                 str(exc)[:70])
        os.remove(plan_path)
        try:
            with redirect_stdout(io.StringIO()):
                main(["open", "--repo", tmp, "--programme", "demo"])
            case("open refuses when the plan is missing", False, "it did not refuse")
        except SystemExit as exc:
            case("open refuses when the plan is missing", "is missing" in str(exc), str(exc)[:70])
        open(plan_path, "w", encoding="utf-8").write(kept)

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["close", "--repo", tmp, "--programme", "demo", "--lane", "prove",
                       "--decision", "demo decision", "--evidence", "programmes/demo/STATE.md",
                       "--knowledge", "_knowledge/targets/demo/PIPELINE.md"])
        case("close exits 0", rc == 0, "rc=%d" % rc)
        log = os.path.join(tmp, "_shared", "LANE-DECISIONS.jsonl")
        lines = [l for l in open(log, encoding="utf-8") if l.strip()] if os.path.isfile(log) else []
        case("close writes exactly one line", len(lines) == 1, "%d line(s)" % len(lines))

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["open", "--repo", tmp, "--programme", "demo"])
        case("the next open reads that decision back", "demo decision" in buf.getvalue())

        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["check", "--repo", tmp])
        case("check is CLEAN on a good log", rc == 0 and "CLEAN" in buf.getvalue())

        with open(log, "a", encoding="utf-8") as fh:
            fh.write('{"at": "2026-12-11T00:00:00+02:00", "lane": "x"}\n')
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = main(["check", "--repo", tmp])
        case("check is RED on a line with no evidence", rc == 1 and "RED" in buf.getvalue())

        for args, want in (
            (["close", "--repo", tmp, "--programme", "demo", "--decision", "x",
              "--evidence", "programmes/demo/STATE.md"], "dropped: this close names no knowledge file"),
            (["close", "--repo", tmp, "--programme", "demo", "--decision", "x",
              "--evidence", "programmes/demo/STATE.md", "--knowledge", "programmes/demo/STATE.md"],
             "not under _knowledge/"),
            (["close", "--repo", tmp, "--programme", "demo", "--decision", "x",
              "--evidence", "programmes/demo/STATE.md", "--knowledge", "_knowledge/NOPE.md"],
             "knowledge file does not exist"),
            (["close", "--repo", tmp, "--programme", "demo", "--decision", "   ",
              "--evidence", "programmes/demo/STATE.md"], "a decision of nothing"),
            (["close", "--repo", tmp, "--programme", "demo", "--decision", "x"], "evidence"),
            (["close", "--repo", tmp, "--programme", "demo", "--decision", "x",
              "--evidence", "programmes/demo/NOT-THERE.md"], "does not exist"),
        ):
            try:
                with redirect_stdout(io.StringIO()):
                    main(args)
                case("close refuses: %s" % want, False, "it did not refuse")
            except SystemExit as exc:
                case("close refuses: %s" % want, want in str(exc), str(exc)[:60])

        try:
            main(["open", "--repo", tmp, "--programme", "parked"])
            case("open refuses a programme with no STATE", False, "it did not refuse")
        except SystemExit as exc:
            case("open refuses a programme with no STATE", "no STATE.md" in str(exc), str(exc)[:60])
            case("the refusal quotes the allow-file reason", "this is why" in str(exc))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    bad = [c for c in cases if not c[1]]
    for name, ok, detail in cases:
        print("  %-4s %s%s" % ("PASS" if ok else "FAIL", name, ("  (%s)" % detail) if detail and not ok else ""))
    print("lane-brief prove: %d case(s), %d failed" % (len(cases), len(bad)))
    return 1 if bad else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)

    o = sub.add_parser("open", help="print the three reads")
    o.add_argument("--repo", default=".")
    o.add_argument("--programme", required=True)
    o.add_argument("--lane", default=None)
    o.add_argument("--stage", default=None, help="override the stage the pipeline file records")
    o.set_defaults(fn=cmd_open)

    c = sub.add_parser("close", help="append one decision line")
    c.add_argument("--repo", default=".")
    c.add_argument("--programme", required=True)
    c.add_argument("--lane", default=None)
    c.add_argument("--decision", required=True)
    c.add_argument("--evidence", action="append", default=[])
    c.add_argument("--knowledge", action="append", default=[],
                   help="the file under _knowledge/ the lane read; a close without one is dropped")
    c.set_defaults(fn=cmd_close)

    k = sub.add_parser("check", help="validate the decision log")
    k.add_argument("--repo", default=".")
    k.set_defaults(fn=cmd_check)

    pr = sub.add_parser("prove", help="run the planted cases, then nothing else")
    pr.set_defaults(fn=lambda a: prove())

    args = ap.parse_args(argv)
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
