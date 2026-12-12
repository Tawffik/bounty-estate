#!/usr/bin/env python3
"""
Rank the programmes whose scope page has actually been read: which programme first, and why.

Input:  programmes/*/scope.json - one per programme whose own scope page was read and recorded
        (schema 1: slug, programme, platform, read_on, assets[].band, in_scope_hosts,
        authorisation_reference and its kind).
Output: radar/BOARD.md (the board a person reads) and radar/board.json (every row, machine copy).

Why the input changed on 2026-12-09. The board used to rank the 3,097-row WordPress zero-CVE pool. G0 of
`_shared/SELECTION-RULE.md` refuses that target - owner rule 55, "WordPress is not a target. No lane proposes it"
(his message 2026-12-07 02:52 EET, Telegram `70991793`) - so the pool was a ranked list of rows that may not be
proposed. It stays in the record as material (`radar/pool.csv`), and this board no longer covers it. What is
ranked here is the set a lane may actually open: the programmes whose own published scope page has been read and
written down.

Every placement is decided by a value in the input. The ordering rule is written out here and on the face of
BOARD.md so it can be argued with. Where a programme's own table states no money figure the row says so; nothing
is imputed, and no figure is converted between currencies.

Usage:
  python3 radar/radar_board.py --repo . --write     # regenerate both outputs
  python3 radar/radar_board.py --repo . --check     # fail if the committed outputs are stale

Exit codes: 0 clean, 1 stale or bad input, 2 usage error.
"""

from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import re
import sys

INPUT_GLOB = os.path.join("programmes", "*", "scope.json")
OUT_MD = os.path.join("radar", "BOARD.md")
OUT_JSON = os.path.join("radar", "board.json")
SCHEMA = 1

# Refusals and decisions, as the record states them. A row here is printed on its face and never ranked.
# Copied from `radar/programme_board.py`, which holds the same three rows for the same reasons.
REFUSED = {
    "gitlab": {
        "kind": "refused by rule 56",
        "rule": "_shared/OWNER-RULES.md rule 56: GitLab is a duplicate farm. It is not a target.",
        "his_words": "جيت لاب قولنا دوبليكت (Telegram 70994785, 2026-12-07 02:56 EET)",
        "what_it_would_need": "a new instruction from him that names GitLab; the one report we hold stays unfiled until then",
    },
    "wordpress-plugins": {
        "kind": "refused by rule 55",
        "rule": "_shared/OWNER-RULES.md rule 55: WordPress is not a target. No lane proposes it.",
        "his_words": "ورد بريس مش قولنا لا افتكر (Telegram 70991793, 2026-12-07 02:52 EET)",
        "what_it_would_need": "a new instruction from him that names WordPress; the 3,097-row pool stays material, not a target",
    },
    "aiven": {
        "kind": "held by his decision",
        "rule": "his decision on 2026-12-07: the Aiven filing is not to be filed",
        "his_words": "his reason, as the lane recorded it: it is not proven, it would be rejected like the others, and he is the one who files",
        "what_it_would_need": "nothing from a lane; only he can reverse a decision he took",
    },
}

# Named and not ranked, because one of his rules may reach it and the record does not say. This is not a refusal:
# it is a question the board will not answer on his behalf.
OPEN_QUESTION = {
    "automattic": {
        "kind": "named, not ranked: G0 may reach it",
        "rule": "_shared/OWNER-RULES.md rule 55: WordPress is not a target. No lane proposes it.",
        "facts": "the scope page read 2026-12-09 names `wordpress.com` and `wpscan.com` among its 19 hosts, so a lane "
                 "opened here would be working WordPress, and rule 56's stated ground for the same refusal is that the "
                 "surface is farmed - which is what a WordPress vulnerability database is",
        "settles": "his word on whether rule 55 reaches Automattic's own programme as well as the plugin pool; one "
                   "line from him puts this row back in the queue or keeps it here",
    },
}

# A band states money only when the programme's own text puts a currency beside a number, or writes a P-level
# range with figures in it (`P1 16500-23100`, which is how one programme publishes its table). A CVSS band is
# severity, not money, and is never read as money here.
CURRENCY = re.compile(r"(\$|€|£|\bUSD\b|\bEUR\b|\bGBP\b|\bRUB\b|\bINR\b|\bCHF\b|\bCAD\b|\bAUD\b|\bJPY\b)")
P_RANGE = re.compile(r"\bP\d\b[^|]{0,40}?\d[\d,]*\s*(?:-|–|to)\s*\$?\d")

CLASS_FIGURE = "figure stated"
CLASS_NOFIGURE = "no figure stated"
CLASS_NONE = "no published band"
CLASS_ORDER = {CLASS_FIGURE: 0, CLASS_NOFIGURE: 1, CLASS_NONE: 2}


def band_class(text: str) -> str:
    if not text:
        return CLASS_NONE
    if CURRENCY.search(text) and re.search(r"\d", text):
        return CLASS_FIGURE
    if P_RANGE.search(text):
        return CLASS_FIGURE
    return CLASS_NOFIGURE


def one_band(assets):
    """The first band the programme's own table gives, skipping the `as above` repeats."""
    first = None
    for a in assets or []:
        b = (a.get("band") or "").strip()
        if not b:
            continue
        if first is None:
            first = b
        if b.lower() not in ("as above", "same", "same as above"):
            return b
    return first or ""


def load(repo: str):
    rows, gaps, digests = [], [], []
    for path in sorted(glob.glob(os.path.join(repo, INPUT_GLOB))):
        with open(path, "rb") as fh:
            raw = fh.read()
        digests.append((os.path.relpath(path, repo).replace(os.sep, "/"), hashlib.sha256(raw).hexdigest()))
        d = json.loads(raw.decode("utf-8"))
        if d.get("schema") != SCHEMA:
            raise ValueError("%s: schema %r, this board reads schema %d" % (path, d.get("schema"), SCHEMA))
        band = one_band(d.get("assets"))
        rows.append({
            "slug": d.get("slug") or os.path.basename(os.path.dirname(path)),
            "programme": d.get("programme") or "",
            "platform": d.get("platform") or "",
            "read_on": d.get("read_on") or "",
            "band": band,
            "band_class": band_class(band),
            "hosts": len(d.get("in_scope_hosts") or []),
            "host_coverage": d.get("host_coverage") or "",
            "authorisation": d.get("authorisation_reference") or "",
            "authorisation_kind": d.get("authorisation_reference_kind") or "",
            "input": os.path.relpath(path, repo).replace(os.sep, "/"),
            "state": (d.get("state") or "").strip().lower(),
            "repo_asset": ", ".join("%s/%s@%s" % (a.get("owner", ""), a.get("repo", ""), a.get("ref", ""))
                                     for a in (d.get("repo_assets") or []) if isinstance(a, dict)),
        })
    # A programme folder with no scope.json is a scope page nobody has read. It is named, not dropped.
    for d in sorted(glob.glob(os.path.join(repo, "programmes", "*"))):
        if not os.path.isdir(d) or os.path.basename(d).startswith("_"):
            continue
        if not os.path.exists(os.path.join(d, "scope.json")):
            gaps.append({
                "slug": os.path.basename(d),
                "why": "no `programmes/%s/scope.json`: no scope page has been read and recorded for it" % os.path.basename(d),
            })
    return rows, gaps, digests


# Whether a submission can reach this programme today, from the account state in `_shared/ACCOUNTS.md`.
# The radar itself needs no account: it reads public scope pages. Only submission needs one, so this map
# decides the ORDER and never what the radar may read, and a programme on a platform he cannot reach today
# is still ranked - lower, with the reason in its row.
#   state: yes = a submission can be made today; blocked = the platform refuses him today; unknown = no
#   account state is recorded, which is not the same as "no".
SUBMIT_STATE = {
    "Bugcrowd": ("yes", "verified, signed in, dashboard live (ACCOUNTS.md, Bugcrowd row)"),
    "HackerOne": ("blocked", "all three trial reports spent and support will not attach reports; blocked until 2027-02-18"),
    "Intigriti": ("blocked", "sign-in stops at an authenticator code and no TOTP secret is stored"),
    "Immunefi": ("blocked", "account exists, not signed in today"),
    "YesWeHack": ("unknown", "no account row in ACCOUNTS.md"),
    "Standoff 365": ("unknown", "no account row in ACCOUNTS.md"),
    "Open Bug Bounty": ("unknown", "no account row in ACCOUNTS.md"),
}
SUBMIT_ORDER = {"yes": 0, "unknown": 1, "blocked": 2}


def submit_state(platform):
    """(state, why) for a programme's platform. Standalone programmes submit through their own channel."""
    p = (platform or "").strip()
    if not p or p.lower() == "none":
        return "unknown", "no platform recorded in scope.json, so the channel is unknown"
    if p.lower() == "standalone":
        return "yes", "the programme's own channel, no platform account needed (his word still gates the send)"
    return SUBMIT_STATE.get(p, ("unknown", "platform %r has no account row in ACCOUNTS.md" % p))


def order(rows):
    # A record can say it is a candidate: a scope page that has been read so the shape could be proven, with no lane
    # opened on it. It is printed and never ranked, for the same reason a refused programme is: a ranked row is read as
    # work a lane may open, and a candidate is not.
    cand = [r for r in rows if r.get("state") == "candidate"]
    rest = [r for r in rows if r.get("state") != "candidate"]
    ranked = [r for r in rest if r["slug"] not in REFUSED and r["slug"] not in OPEN_QUESTION]
    held = [r for r in rest if r["slug"] in REFUSED]
    asked = [r for r in rest if r["slug"] in OPEN_QUESTION]
    for r in ranked:
        r["submit"], r["submit_why"] = submit_state(r.get("platform"))
    ranked.sort(key=lambda r: (SUBMIT_ORDER[r["submit"]], CLASS_ORDER[r["band_class"]],
                                -r["hosts"], r["slug"]))
    held.sort(key=lambda r: r["slug"])
    asked.sort(key=lambda r: r["slug"])
    cand.sort(key=lambda r: r["slug"])
    return ranked, held, asked, cand


def digest_of(digests) -> str:
    h = hashlib.sha256()
    for path, sha in digests:
        h.update(("%s:%s\n" % (path, sha)).encode("utf-8"))
    return h.hexdigest()


def build(repo: str):
    rows, gaps, digests = load(repo)
    ranked, held, asked, cand = order(rows)
    return {"rows": ranked, "held": held, "asked": asked, "candidates": cand, "gaps": gaps, "digests": digests}


def render_md(doc) -> str:
    rows, held, gaps = doc["rows"], doc["held"], doc["gaps"]
    asked = doc.get("asked", [])
    cand = doc.get("candidates", [])
    read_dates = sorted({r["read_on"] for r in rows if r["read_on"]})
    counts = {c: sum(1 for r in rows if r["band_class"] == c) for c in CLASS_ORDER}
    pub = sum(1 for r in rows if r["authorisation_kind"] == "published")
    L = []
    A = L.append
    A("# BOARD - the programmes with a scope page read, ranked")
    A("")
    A("> **Re-ranked 2026-12-12 on one question: can he submit to this programme today with the account state he")
    A("> has.** The platform is a column, not the sort key. A programme on a platform he cannot reach today is still")
    A("> ranked, lower, with the reason in its row - the radar reads public scope pages and needs no account; only a")
    A("> submission does. Nothing is weighted by platform: a standalone programme and a platform programme are ranked")
    A("> by the same rule.")
    A("")
    A("Generated by `radar/radar_board.py` from `programmes/*/scope.json`. Never edit this file by hand: change the")
    A("input or the script and regenerate (`python3 radar/radar_board.py --repo . --write`). `--check` fails when")
    A("the committed file and the input disagree.")
    A("")
    A("**What this is.** %d programmes whose own published scope page has been read and written down, one row each,"
      % len(rows))
    A("ordered so the top of the list is the programme a lane could open first and say why. Every placement is")
    A("decided by a value in that programme's own `scope.json`, and the rule below is the whole of it.")
    A("")
    A("**What it is not.** Not a score, not a finding and not an authorisation. A row says the programme's scope")
    A("page was read on a date and what it published. It does not widen a scope, and the programme's own policy")
    A("page still decides what may be touched.")
    A("")
    A("**What this board replaced, and why.** Until 2026-12-09 it ranked the 3,097-row WordPress zero-CVE pool.")
    A("G0 of `_shared/SELECTION-RULE.md` refuses that target: owner rule 55, \"WordPress is not a target. No lane")
    A("proposes it\" (his message 2026-12-07 02:52 EET, Telegram `70991793`). A ranked list of rows that may not be")
    A("proposed is not a ranking, it is a queue nobody may work, so the pool is no longer on this board. It stays in")
    A("the record as material - `radar/pool.csv`, its census and its exclusion register - and material is not a")
    A("target. The WordPress scope page that *was* read is printed below the queue with the rule, not ranked.")
    A("")
    A("## The input")
    A("")
    A("| What | Value |")
    A("| --- | --- |")
    A("| Files | `programmes/*/scope.json`, schema %d, %d rows |" % (SCHEMA, len(rows)))
    A("| sha256 over `path:sha256` of every input, in path order | `%s` |" % digest_of(doc["digests"]))
    A("| Scope pages read between | %s |" % (("%s and %s" % (read_dates[0], read_dates[-1])) if read_dates else "not recorded"))
    A("| Authorisation stated as published | %d of %d |" % (pub, len(rows)))
    A("")
    A("## The ordering rule, stated so it can be argued with")
    A("")
    A("1. **A programme refused by one of his rules, or held by a decision he took, is printed on its face and not")
    A("   ranked** (G0 of `_shared/SELECTION-RULE.md`; the three rows are named below). A programme one of his rules")
    A("   may reach, where the record does not say, is printed with the question instead of being ranked on a guess.")
    A("2. **Band evidence:** a band whose own words put a figure beside a currency, then a band that states")
    A("   eligibility, severity or a pointer and no figure, then no published band.")
    A("3. **In-scope hosts named:** more first, because a scope page that names more surface gives a reading more to")
    A("   reach.")
    A("4. **Ties:** the slug, alphabetically.")
    A("")
    A("The board does not rank by the *size* of a figure. The bands are quoted in the programme's own words and its")
    A("own currency, and converting a RUB or EUR band into dollars to order them would be a number this board")
    A("invented. So rule 2 asks only whether the programme published a figure at all, and the figure itself is")
    A("quoted for a person to weigh.")
    A("")
    A("## The queue")
    A("")
    A("| # | can he submit today | programme | platform | scope read | the band, in its own words | band | in-scope hosts | authorisation |")
    A("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for i, r in enumerate(rows, 1):
        band = r["band"].replace("|", "\\|") if r["band"] else "-"
        auth = r["authorisation"] or "-"
        kind = (" (%s)" % r["authorisation_kind"]) if r["authorisation_kind"] else ""
        A("| %d | %s | %s | %s | %s | %s | %s | %d | %s%s |"
          % (i, r["submit"], r["programme"] or r["slug"], r["platform"] or "-",
             r["read_on"] or "not recorded", band, r["band_class"], r["hosts"], auth, kind))
    A("")
    if held:
        A("## Not ranked, on their face")
        A("")
        A("| programme | why | the rule, and his words | what it would need |")
        A("| --- | --- | --- | --- |")
        for r in held:
            x = REFUSED[r["slug"]]
            A("| %s | %s | %s His words: %s | %s |"
              % (r["programme"] or r["slug"], x["kind"], x["rule"], x["his_words"], x["what_it_would_need"]))
        A("")
    if cand:
        A("## Candidates whose scope has been read, not ranked")
        A("")
        A("A record marked `candidate` in its own `scope.json`. The scope page was read so a shape could be proven, and no")
        A("lane is open on it. It is here so it cannot be mistaken for a ranked programme, and it moves up into the queue")
        A("only when the record stops saying candidate.")
        A("")
        A("| Programme | Asset | Read on | Why it is a candidate |")
        A("| --- | --- | --- | --- |")
        for r in cand:
            asset = r.get("repo_asset") or ""
            A("| %s | %s | %s | `%s` says candidate |" % (r["programme"] or r["slug"], asset, r["read_on"], r["input"]))
        A("")
    if asked:
        A("## Named, not ranked: a rule may reach it")
        A("")
        A("| programme | why | the facts | what settles it |")
        A("| --- | --- | --- | --- |")
        for r in asked:
            x = OPEN_QUESTION[r["slug"]]
            A("| %s | %s. %s | %s | %s |"
              % (r["programme"] or r["slug"], x["kind"], x["rule"], x["facts"], x["settles"]))
        A("")
    A("## What the board holds, and what it does not")
    A("")
    A("| Criterion | Held | What would supply the gap |")
    A("| --- | --- | --- |")
    A("| Rows | %d | - |" % len(rows))
    A("| A band with a figure in it | %d | a read of the programme's payout table, dated, per programme |" % counts[CLASS_FIGURE])
    A("| A band with no figure (eligibility, severity or a pointer) | %d | the payout table itself, quoted |" % counts[CLASS_NOFIGURE])
    A("| No published band | %d | the programme's payout page, or the statement that it pays nothing |" % counts[CLASS_NONE])
    A("| Scope-read date | %d of %d | a dated read of the page; `not recorded` is never estimated from a commit |"
      % (sum(1 for r in rows if r["read_on"]), len(rows)))
    A("| Crowding, response time, our own position | 0 | this board reads the scope page and nothing else; those are")
    A("  `radar/PROGRAMMES.md`, `_shared/TARGET-RANKING-2026-12-06.md` and `_shared/FILING-RECORD-*.md` |")
    A("")
    if gaps:
        A("## Programmes with no scope page read")
        A("")
        A("| programme | why |")
        A("| --- | --- |")
        for g in gaps:
            A("| %s | %s |" % (g["slug"], g["why"]))
        A("")
    A("## What a row does not say")
    A("")
    A("A row says the page was read on a date and what it published. It does not say the programme pays what the")
    A("page claims, that a class is in scope on its exclusions (G2), or that a reading can reach the surface (G3).")
    A("Those are the gates a lane still has to pass, and the board names the gate it did not answer rather than")
    A("pretending to have answered it.")
    A("")
    return "\n".join(L)


def render_json(doc) -> str:
    out = {
        "schema": SCHEMA,
        "generated_by": "radar/radar_board.py",
        "input": {
            "glob": INPUT_GLOB.replace(os.sep, "/"),
            "rows": len(doc["rows"]) + len(doc["held"]),
            "sha256": digest_of(doc["digests"]),
            "files": [{"path": p, "sha256": s} for p, s in doc["digests"]],
        },
        "ordering_rule": [
            "a programme refused by one of his rules, or held by a decision he took, is printed on its face and not ranked",
            "band evidence: a figure beside a currency, then no figure, then no published band",
            "in-scope hosts named: more first",
            "ties: the slug, alphabetically",
        ],
        "rows": doc["rows"],
        "held": [dict(r, **REFUSED[r["slug"]]) for r in doc["held"]],
        "named_not_ranked": [dict(r, **OPEN_QUESTION[r["slug"]]) for r in doc.get("asked", [])],
        "gaps": doc["gaps"],
    }
    return json.dumps(out, indent=2, ensure_ascii=False) + "\n"


def main(argv) -> int:
    ap = argparse.ArgumentParser(description="Rank the programmes whose scope page has been read.")
    ap.add_argument("--repo", default=".")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)

    try:
        doc = build(a.repo)
    except (ValueError, OSError) as e:
        print("radar_board: %s" % e, file=sys.stderr)
        return 1

    md, js = render_md(doc), render_json(doc)
    targets = [(os.path.join(a.repo, OUT_MD), md), (os.path.join(a.repo, OUT_JSON), js)]

    if a.write:
        for path, text in targets:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
        print("wrote %s: %d ranked, %d on their face, %d named and not ranked, %d with no scope page"
              % (OUT_MD, len(doc["rows"]), len(doc["held"]), len(doc.get("asked", [])), len(doc["gaps"])))
        return 0

    stale = []
    for path, text in targets:
        try:
            with open(path, encoding="utf-8") as fh:
                have = fh.read()
        except OSError:
            stale.append("%s is missing" % os.path.relpath(path, a.repo))
            continue
        if have != text:
            stale.append("%s does not match the input" % os.path.relpath(path, a.repo))
    if stale:
        for s in stale:
            print("radar_board: %s" % s, file=sys.stderr)
        print("radar_board: the board is stale. Run `python3 radar/radar_board.py --repo . --write` and commit it.",
              file=sys.stderr)
        return 1
    print("radar_board: CLEAN - %d ranked row(s), %d on their face, %d named and not ranked, %d with no scope page, "
          "input %s"
          % (len(doc["rows"]), len(doc["held"]), len(doc.get("asked", [])), len(doc["gaps"]),
             digest_of(doc["digests"])[:12]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
