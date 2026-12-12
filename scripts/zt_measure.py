#!/usr/bin/env python3
"""zt_measure - the three numbers that decide whether any of this is worth doing.

He asked where the measure is. It is here, and it is written where the day's delta already
goes, so a bad number cannot hide behind a good story.

  1. Chains resolved per hour of lane time. Resolved is a verdict: holds, dead, or blocked
     with a named reason. A chain left open is not resolved and is counted as open.
  2. Conversion: resolved chains that produced a live lead, over resolved chains. A live lead
     changes a severity, opens a filing, or closes a class with evidence.
  3. Accepted over submitted. The only one that decides whether the work is worth doing.
     Baseline when this was written: 10 of 11 adverse.

Instrumented separately, because it is the honest test of the library: time from first contact
with a target to the first chain written against it. If the map and the library work, that
number falls on the next programme. If it does not fall, the library is overhead.

The input is the attempt record (see `scripts/zt_bind.py`), extended with four optional header
fields a lane fills as it works:

    verdict: holds | dead | blocked
    blocked_on: <what it waits for>      (required for blocked)
    lead: yes | no
    minutes: <lane minutes spent>

A field that is missing is reported as missing rather than assumed. A number invented here
would be worse than no number, because it would be read as a measurement. A field that is
present and unreadable is worse again, and that is what `--strict` refuses: `hold` for
`holds` is counted as an attempt still open, so the resolved count reads lower than the
lane's own record and nothing in the output says why.

    python3 scripts/zt_measure.py --repo . --write      # refresh _shared/MEASURE.md
    python3 scripts/zt_measure.py --repo . --json
    python3 scripts/zt_measure.py --repo . --strict     # exit 1 on a field it cannot read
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

VERDICTS = {"holds", "dead", "blocked"}
TARGET_DATE = "2026-12-14"
TARGET = {"resolved": 30, "leads": 3, "accepted": 1}


def read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def header(path):
    fields = {}
    for line in read(path).splitlines():
        if not line.strip():
            break
        m = re.match(r"^([a-z_]+)\s*:\s*(.*)$", line.strip())
        if m:
            fields[m.group(1)] = m.group(2).strip()
    return fields


def attempts(root):
    out = []
    for p in sorted(glob.glob(os.path.join(root, "programmes", "*", "attempts", "*.md"))):
        f = header(p)
        slug = p.split(os.sep)[-3]
        out.append({"file": os.path.relpath(p, root), "slug": slug, **f})
    return out


def first_commit(root, slug):
    try:
        out = subprocess.run(["git", "-C", root, "log", "--reverse", "--format=%ad", "--date=short",
                              "--diff-filter=A", "--", f"programmes/{slug}"],
                             capture_output=True, text=True, timeout=20).stdout.strip().splitlines()
        return out[0] if out else None
    except Exception:
        return None


def submitted_and_accepted(root):
    """Submitted rows from the register; accepted rows wherever the record says so."""
    sub = 0
    p = os.path.join(root, "submissions", "_SUBMITTED.md")
    if os.path.exists(p):
        sub = len([l for l in read(p).splitlines() if l.startswith("| S-")])
    accepted = 0
    for path in sorted(glob.glob(os.path.join(root, "submissions", "FILING-RECORD-*.md"))):
        for line in read(path).splitlines():
            low = line.lower()
            if line.startswith("|") and re.search(r"\b(accepted|triaged|valid)\b", low) \
                    and not re.search(r"\b(rejected|invalid|duplicate|adverse|n/a|not accepted)\b", low):
                accepted += 1
    return sub, accepted


def unreadable(rows):
    """Fields a lane wrote that this counter cannot read, one entry each.

    The vocabulary is the one `programmes/*/LANE-BRIEF.md` gives every lane: `verdict:` holds, dead, or blocked
    with `blocked_on:` naming what it waits for; `lead:` yes or no; `minutes:` spent. A field that is absent is
    not a finding - most attempts carry no verdict yet and the report says so. A field that is present and does
    not fit is: it is counted as an attempt still open, or dropped from the hours, and the number that comes out
    is lower than the record without anything saying why.
    """
    out = []
    for r in rows:
        verdict = (r.get("verdict") or "").strip().lower()
        if verdict and verdict not in VERDICTS:
            out.append((r["file"], f"verdict `{r['verdict']}` is not one of holds, dead, blocked"))
        elif verdict == "blocked" and not (r.get("blocked_on") or "").strip():
            out.append((r["file"], "verdict blocked with no `blocked_on:` naming what it waits for"))
        lead = (r.get("lead") or "").strip().lower()
        if lead and lead not in ("yes", "no"):
            out.append((r["file"], f"lead `{r['lead']}` is neither yes nor no"))
        minutes = (r.get("minutes") or "").strip()
        if minutes and not minutes.isdigit():
            out.append((r["file"], f"minutes `{r['minutes']}` is not a whole number of minutes"))
    return out


def measure(root):
    rows = attempts(root)
    resolved = [r for r in rows if (r.get("verdict") or "").lower() in VERDICTS
                and not ((r.get("verdict") or "").lower() == "blocked" and not r.get("blocked_on"))]
    open_ = [r for r in rows if r not in resolved]
    minutes = [int(r["minutes"]) for r in rows if (r.get("minutes") or "").isdigit()]
    hours = round(sum(minutes) / 60.0, 2) if minutes else 0.0
    leads = [r for r in resolved if (r.get("lead") or "").lower() == "yes"]
    sub, accepted = submitted_and_accepted(root)

    per_prog = {}
    for r in rows:
        per_prog.setdefault(r["slug"], []).append(r)
    ttfc = []
    for slug, rs in sorted(per_prog.items()):
        dates = sorted(r.get("date") for r in rs if r.get("date"))
        fc = first_commit(root, slug)
        if dates and fc:
            d = (dt.date.fromisoformat(dates[0]) - dt.date.fromisoformat(fc)).days
            ttfc.append((slug, fc, dates[0], d))

    return {
        "generated": dt.date.today().isoformat(),
        "attempts": len(rows),
        "resolved": len(resolved),
        "open": len(open_),
        "minutes_recorded": sum(minutes),
        "hours": hours,
        "chains_per_hour": round(len(resolved) / hours, 2) if hours else None,
        "leads": len(leads),
        "conversion": round(len(leads) / len(resolved), 3) if resolved else None,
        "submitted": sub,
        "accepted": accepted,
        "accepted_over_submitted": round(accepted / sub, 3) if sub else None,
        "time_to_first_chain": [{"programme": s, "first_commit": c, "first_chain": d, "days": n}
                                for s, c, d, n in ttfc],
        "target": TARGET,
        "target_date": TARGET_DATE,
    }


def render(m):
    def num(v, fmt="{:.2f}"):
        return fmt.format(v) if v is not None else "not measurable yet"

    lines = [
        "# MEASURE",
        "",
        "The three numbers, written where the day's delta goes so a bad number cannot hide behind a",
        "good story. Generated by `scripts/zt_measure.py --write`; never edited by hand.",
        "",
        f"**{m['generated']} - target by {m['target_date']}: {m['target']['resolved']} chains resolved, "
        f"{m['target']['leads']} live leads, {m['target']['accepted']} accepted.**",
        "",
        "| # | Measure | Now | Target | How it is counted |",
        "| --- | --- | --- | --- | --- |",
        f"| 1 | Chains resolved per hour of lane time | {num(m['chains_per_hour'])} | rises | "
        f"{m['resolved']} resolved over {m['hours']} recorded hour(s) |",
        f"| 2 | Conversion: live leads over resolved chains | {num(m['conversion'])} | {m['target']['leads']} of "
        f"{m['target']['resolved']} = {round(m['target']['leads'] / m['target']['resolved'], 2)} | "
        f"{m['leads']} lead(s) over {m['resolved']} resolved |",
        f"| 3 | Accepted over submitted | {num(m['accepted_over_submitted'])} | {m['target']['accepted']} accepted | "
        f"{m['accepted']} accepted over {m['submitted']} submitted row(s); the baseline was 10 of 11 adverse |",
        "",
        "## Resolved, open, and what a lane still has to record",
        "",
        f"- Attempts written: **{m['attempts']}**; resolved: **{m['resolved']}**; open: **{m['open']}**.",
        f"- Lane minutes recorded: **{m['minutes_recorded']}**. "
        + ("Measure 1 cannot be computed until a lane writes `minutes:` in its attempt header."
           if not m['minutes_recorded'] else "Measure 1 is computed from those minutes."),
        "",
        "## Time from first contact to the first chain, per programme",
        "",
        "The honest test of the map and the library: if they work, this falls on the next programme.",
        "",
    ]
    if m["time_to_first_chain"]:
        lines += ["| Programme | First commit | First chain | Days |", "| --- | --- | --- | --- |"]
        for r in m["time_to_first_chain"]:
            lines.append(f"| `{r['programme']}` | {r['first_commit']} | {r['first_chain']} | {r['days']} |")
    else:
        lines.append("No programme has a first chain yet, so there is nothing to compare. That is the "
                     "state, not a zero.")
    lines += ["", "## The sentence that has to be written when it is bad", "",
              "If accepted is zero at the end of the week, the line reads `accepted 0 of N submitted` and "
              "nothing softens it.", ""]
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 when an attempt header carries a field this counter cannot read")
    a = ap.parse_args(argv)
    m = measure(a.repo)
    bad = unreadable(attempts(a.repo))
    if a.json:
        print(json.dumps({**m, "unreadable": [{"file": f, "why": w} for f, w in bad]}, indent=1))
    if a.write:
        p = os.path.join(a.repo, "_shared", "MEASURE.md")
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(render(m))
        print(f"wrote {p}")
    if not a.json and not a.write:
        print(render(m))
    for rel, why in bad:
        print(f"  UNREADABLE  {rel}  {why}")
    if bad:
        print(f"zt_measure: {len(bad)} field(s) in the attempt record this counter cannot read; each one is counted "
              f"as an attempt still open or dropped from the hours, so the numbers above are lower than the record")
    return 1 if (a.strict and bad) else 0


if __name__ == "__main__":
    sys.exit(main())
