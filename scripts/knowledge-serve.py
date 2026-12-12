#!/usr/bin/env python3
"""knowledge-serve - the harness link that reads the library and records what it read.

Why this file exists. Two facts, both measured on 2026-12-09:

  * the return edge was built and nothing invoked it. `scripts/knowledge-return.py` resolves every
    attempt's `primitive:` to the class row it came from and writes the verdict into that row's
    `Tested against` cell. At 7a957ec8 no gate, no workflow and no harness link called it, so the
    class files kept reading as built and unused.
  * the chain that is supposed to run on the library read no part of it. `_shared/harness-links.json`
    is the chain as data and held ten links, none of which opened `_knowledge/`. `knowledge-lint` and
    `knowledge-wiring` ran in `harness.yml`, which has had no runner since 2026-12-07 16:38Z, and in
    `gate-loop.py`, which runs on a push rather than as part of the chain.

So this is the chain's reading link. It runs the return edge in --write mode, then the two gates that
say the tree holds - every anchor resolves, and every entry point a lane reads names the index - and
writes `_shared/KNOWLEDGE-SERVE.md` with the numbers it read and the moment it read them. The artifact
is the proof: rows, anchors, entry points, attempts landed and the use count are all readable without
re-running anything, and the harness evidence log beside it carries the commands' own output.

What it refuses, and what it counts as debt:

  * `knowledge-lint --gate` non-zero    -> FAIL. A row whose anchor does not resolve is a claim with no source.
  * `knowledge-wiring --gate` non-zero  -> FAIL. A pointer a lane reads before work has gone missing.
  * a return-edge refusal for no verdict -> DEBT, counted and printed, never a failure. An attempt that
                                           carries no verdict has not been written up yet, which is the
                                           attempt lane's work and not this tree failing to hold what it
                                           says.
  * a return-edge refusal for a citation that resolves to nothing -> FAIL. `primitive: C999` names a row
                                           nobody wrote, and until 2026-12-09 that counted as one more
                                           refusal in the debt column: a seeded attempt citing C999 left
                                           the chain reading READ, so a lane could cite a row that does
                                           not exist and nothing in the chain would say so. A citation to
                                           nothing is a defect in the tree, not work outstanding.

The use count is stated as two numbers and never as one: attempts, and findings plus reports. Both are
counted from the files, the denominator is every file of that kind, and the number the wiring can move
today is only the attempt side - a finding or a report that cites a row has to be written, and the 127
files that predate the rule are grandfathered rather than retro-cited.

`--json` prints one object instead of the line, carrying the line itself under `line` plus every number in it
typed as a number, so a consumer gets the same content in a form it can parse.

Exit: 0 read and recorded, 1 the lint or the wiring refused, 2 not a tree with _knowledge/.
"""
from __future__ import annotations

import argparse
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

ARTIFACT = os.path.join("_shared", "KNOWLEDGE-SERVE.md")
RETURN = re.compile(r"knowledge-return/1\s+attempts (\d+)\s+landed (\d+)\s+already (\d+)\s+refused (\d+)\s+skipped (\d+)(?:\s+debt (\d+))?")
LINT = re.compile(r"knowledge-lint/1\s+rows:(\d+)\s+anchors:(\d+)\s+resolving:(\d+)")
WIRING = re.compile(r"knowledge-wiring/1\s+entry points:(\d+)\s+pipelines:(\d+)\s+class files:(\d+)\s+failures:(\d+)")
CITE = re.compile(r"finding-cite/1\s+findings (\d+)\s+citing (\d+)\s+no-row (\d+)\s+examined (\d+)\s+exempt (\d+)\s+refused (\d+)")
PRIMITIVE = re.compile(r"^primitive:\s*(\S.*)$", re.M)
MAP = re.compile(r"^map_(?:row|missing):", re.M)


def run(argv, root):
    p = subprocess.run(argv, cwd=root, capture_output=True, text=True)
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def rev(root):
    rc, out = run(["git", "rev-parse", "HEAD"], root)
    return out.strip() if rc == 0 else "unknown"


def count(v):
    """A gate number as a number, or the `?` it prints when the gate it read did not run.

    The JSON mode types what the text mode prints: an int where a count was read, the string `?` where it was
    not, so a consumer cannot read a gate that never ran as a gate that read zero.
    """
    s = str(v)
    return int(s) if s.isdigit() else s


def attempt_counts(root):
    """Every file under `attempts/`, and the ones that carry what the binder requires.

    The `map-*.md` files are counted in the denominator and never in the numerator: they are maps a lane
    wrote, not attempts, so a reader sees 21 of 23 rather than a 21 of 21 that hides the two files the
    return edge skips.
    """
    files = sorted(glob.glob(os.path.join(root, "programmes", "*", "attempts", "*.md")))
    citing = 0
    for f in files:
        if os.path.basename(f).startswith("map-"):
            continue
        text = open(f, encoding="utf-8", errors="ignore").read()
        if PRIMITIVE.search(text) and MAP.search(text):
            citing += 1
    return citing, len(files)


def main(argv):
    ap = argparse.ArgumentParser(prog="knowledge-serve")
    ap.add_argument("--repo", default=".")
    ap.add_argument("--no-write", action="store_true", help="report what the return edge would land, and write no row")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    root = os.path.abspath(a.repo)
    if not os.path.isdir(os.path.join(root, "_knowledge")):
        print("knowledge-serve/1  NOT A TREE  no _knowledge/ under %s" % root)
        return 2

    ret_argv = [sys.executable, "scripts/knowledge-return.py", "--repo", "."]
    if not a.no_write:
        ret_argv.append("--write")
    ret_rc, ret_out = run(ret_argv, root)
    lint_rc, lint_out = run([sys.executable, "scripts/knowledge-lint.py", "--repo", ".", "--gate"], root)
    wir_rc, wir_out = run([sys.executable, "scripts/knowledge-wiring.py", "--repo", ".", "--gate"], root)
    cit_rc, cit_out = run([sys.executable, "scripts/finding-cite.py", "--repo", "."], root)

    m = RETURN.search(ret_out)
    attempts, landed, already, refused, skipped, debt = (m.groups() if m else ("?",) * 6)
    m = LINT.search(lint_out)
    rows, anchors, resolving = (m.groups() if m else ("?",) * 3)
    m = WIRING.search(wir_out)
    points, pipelines, classfiles, wfails = (m.groups() if m else ("?",) * 4)
    m = CITE.search(cit_out)
    f_total, f_citing, f_norow, f_examined, f_exempt, f_refused = (m.groups() if m else ("?",) * 6)

    a_citing, a_total = attempt_counts(root)

    ret_refusals = [ln for ln in ret_out.splitlines() if ln.startswith(("REFUSED", "DEBT-BAD"))]
    ret_landed = [ln for ln in ret_out.splitlines() if ln.startswith("LANDED")]
    ret_debt = [ln for ln in ret_out.splitlines() if ln.startswith("DEBT ")]
    # A refusal is debt when the attempt has no verdict, and a defect when the primitive it cites resolves to no
    # row: the first is work not yet written up, the second is a citation to something nobody wrote. knowledge-return
    # says which in the reason it prints, and that is the only thing this link reads to tell them apart.
    dangling = [ln for ln in ret_refusals if 'is not a row' in ln]
    failed = lint_rc != 0 or wir_rc != 0 or bool(dangling)
    verdict = "REFUSED" if failed else "READ"
    now = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    head = rev(root)

    line = ("knowledge-serve/1  %s  rows:%s anchors:%s resolving:%s entry points:%s pipelines:%s "
            "class files:%s attempts:%s landed:%s already:%s refused:%s debt:%s read:%s of %s"
            % (verdict, rows, anchors, resolving, points, pipelines, classfiles, attempts, landed,
               already, refused, debt, f_examined, f_total))
    # The two modes print the same content. The text mode prints this line; the JSON mode prints one object that
    # carries the line itself and every number in it as a number. Until 2026-12-09 the object's tail named two
    # variables that did not exist, so `--json` died with a NameError and the line a consumer asked for never
    # arrived - a gate that crashes when asked for structured output reads as a gate that is not measuring.
    summary = {
        "line": line,
        "verdict": verdict,
        "rows": count(rows),
        "anchors": count(anchors),
        "resolving": count(resolving),
        "entry_points": count(points),
        "pipelines": count(pipelines),
        "class_files": count(classfiles),
        "wiring_failures": count(wfails),
        "attempts": count(attempts),
        "landed": count(landed),
        "already": count(already),
        "refused": count(refused),
        "skipped": count(skipped),
        "debt": count(debt),
        "use_files": count(f_examined),
        "use_total": count(f_total),
        "dangling_citations": len(dangling),
        "head": head,
        "read": now,
        "artifact": ARTIFACT,
    }
    if not a.json:
        print(line)

    body = []
    body.append("# What the harness read out of the library")
    body.append("")
    body.append("Written by `scripts/knowledge-serve.py`, the chain's reading link (`knowledge` in")
    body.append("`_shared/harness-links.json`). Every number below was read from this tree on the moment in")
    body.append("the next line, by the commands named beside it. Nothing here is typed by hand and nothing here")
    body.append("is a claim about a tree that was not read.")
    body.append("")
    body.append("- read: %s" % now)
    body.append("- head: `%s`" % head)
    if dangling:
        why = "REFUSED - %d attempt(s) cite a primitive that resolves to no row; the first is named below" % len(dangling)
    elif failed:
        why = "REFUSED - the lint or the wiring refused; see the evidence log"
    else:
        why = "READ"
    body.append("- verdict: %s" % why)
    body.append("")
    body.append("## The tree, as the gates read it")
    body.append("")
    body.append("| What | Count | Read by |")
    body.append("| --- | --- | --- |")
    body.append("| Rows on the axes | %s | `scripts/knowledge-lint.py --gate` |" % rows)
    body.append("| Anchored fragments | %s | the same |" % anchors)
    body.append("| Anchors resolving verbatim | %s | the same |" % resolving)
    body.append("| Entry points a lane reads, each naming the index | %s | `scripts/knowledge-wiring.py --gate` |" % points)
    body.append("| Target pipelines naming a class file | %s | the same |" % pipelines)
    body.append("| Class files in the index | %s | the same |" % classfiles)
    body.append("| Wiring failures | %s | the same |" % wfails)
    body.append("")
    body.append("## The return edge, run in this link")
    body.append("")
    body.append("`scripts/knowledge-return.py` reads every `programmes/*/attempts/*.md`, resolves its")
    body.append("`primitive:` to the class row it came from, and writes the verdict into that row's")
    body.append("`Tested against` cell. This run: %s attempt file(s), %s landed, %s already landed, %s refused," % (attempts, landed, already, refused))
    body.append("%s skipped (a map file is not an attempt), %s counted debt." % (skipped, debt))
    body.append("")
    if ret_landed:
        body.append("Landed in this run:")
        body.append("")
        for ln in ret_landed:
            body.append("- %s" % ln[len("LANDED"):].strip())
        body.append("")
    if ret_refusals:
        body.append("Refused, and each one is debt this link does not clear:")
        body.append("")
        for ln in ret_refusals:
            body.append("- %s" % ln.split(None, 1)[1].strip())
        body.append("")
    if ret_debt:
        body.append("Counted debt, from `_shared/KNOWLEDGE-REACH-DEBT.md` - stack rows no class file reaches,")
        body.append("named with their reason instead of refused on every run. The list is closed to new entries and")
        body.append("its header count is checked against it, so this number can only fall:")
        body.append("")
        for ln in ret_debt:
            body.append("- %s" % ln.split(None, 1)[1].strip())
        body.append("")
    body.append("## Use: is the library serving the hunt")
    body.append("")
    body.append("Two counts, never one, because the layers refuse differently.")
    body.append("")
    body.append("| Layer | Read against the library | Files | Why the difference |")
    body.append("| --- | --- | --- | --- |")
    body.append("| Attempts | %d cite a row | %d | `scripts/zt_bind.py` refuses an attempt with no primitive and no map row, so this layer cites; the two `map-*.md` files are maps and count in the denominator only |" % (a_citing, a_total))
    body.append("| Findings and reports | %s read: %s cite a row, %s record that no row applies | %s | `scripts/finding-cite.py --strict` refuses a file with neither; %s are still exempt and unread, and the exemption is a path in `scripts/finding_cite_allow.txt`, not a check |" % (f_examined, f_citing, f_norow, f_total, f_exempt))
    body.append("")
    body.append("**Use: %s of %s finding and report files have been read against the library - %s name a row and %s record that no row applies - and %s are exempt and unread. Attempts: %d of %d cite a row.** The wiring moves the attempt side by running the" % (f_examined, f_total, f_citing, f_norow, f_exempt, a_citing, a_total))
    body.append("return edge, which is what this link does. The finding and report side moves only by reading: a")
    body.append("row named, or a no-row line that names the gap. That is new work and not a re-count.")
    body.append("")
    body.append("## What this does not say")
    body.append("")
    body.append("- It does not say the rows are right. `knowledge-lint` says an anchor resolves; whether the claim")
    body.append("  above the anchor holds is a reading task (`_knowledge/AUDIT/MEASUREMENT-2026-12-09-knowledge-base.md`,")
    body.append("  section 7, names what was not read).")
    body.append("- It does not say a lane read a class file. The tree records no reads; the closest evidence is an")
    body.append("  attempt or a finding that cites the row.")
    body.append("- It does not measure the mirror. `scripts/knowledge-sync-check.py` is the gate that does, and it")
    body.append("  says NOT MEASURED when there is no checkout to compare against.")
    body.append("")
    with open(os.path.join(root, ARTIFACT), "w", encoding="utf-8") as fh:
        fh.write("\n".join(body) + "\n")

    if a.json:
        print(json.dumps(summary, sort_keys=True))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
