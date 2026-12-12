#!/usr/bin/env python3
"""
Rank the programmes the estate holds data on: which programme next, and why.

Input (copies kept in radar/sources/, so the board can be rebuilt even if the originals move):
  radar/sources/target-ranking-2026-12-06.md  - 65 candidates, one row each with an evidence note
  radar/sources/sentiment-2026-12-06.md       - 38 programmes with pay, sentiment, crowding and a source URL
  radar/holdings.csv                          - what the estate itself holds, per programme, hand-kept
                                                from _registry.md and _shared/MONEY-MAP.md, one source per row

Output: radar/PROGRAMMES.md (the board a person reads) and radar/programmes.json (every row).

No composite score: the order is a lexicographic rule over held facts, written out below and in the
board so it can be argued with. A fact the records do not hold is written `missing` and counted, never
filled from a neighbouring value. A programme refused by one of the owner's own rules, or by a decision
he took, is printed on its face and is not ranked.

Usage:
  python3 radar/programme_board.py --repo . --write
  python3 radar/programme_board.py --repo . --check

Exit codes: 0 clean, 1 stale or unparseable input, 2 usage error.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import re
import sys

RANKING = os.path.join("radar", "sources", "target-ranking-2026-12-06.md")
SENTIMENT = os.path.join("radar", "sources", "sentiment-2026-12-06.md")
HOLDINGS = os.path.join("radar", "holdings.csv")
OUT_MD = os.path.join("radar", "PROGRAMMES.md")
OUT_JSON = os.path.join("radar", "programmes.json")

EXPECTED_RANKING_ROWS = 65
EXPECTED_SENTIMENT_ROWS = 38

# Refusals and decisions, as the record states them. A row here is printed on its face and never ranked.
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

# Response time is held for almost nothing: these are the only three rows where a record states it.
RESPONSE_TIME = {
    "basecamp": ("23 h to first response", "_shared/TARGET-RANKING-2026-12-06.md row 49"),
    "sophos": ("45 days and three emails to reach them", "_shared/TARGET-RANKING-2026-12-06.md row 44"),
    "innogames": ("triaged next day (2021)", "_shared/SENTIMENT-2026-12-06.md, InnoGames row"),
}

# The sentiment table and the ranking table name the same programmes slightly differently.
ALIASES = {
    "bitunix web": "bitunix",
    "expressvpn": "expressvpn",
    "majid al futtaim retail": "majid al futtaim",
    "majid al futtaim retail (carrefour)": "majid al futtaim",
    "majid al futtaim (carrefour)": "majid al futtaim",
    "cronos web": "cronos",
    "cyberghost": "cyberghost",
    "cyberghost (kape)": "cyberghost",
    "harman international": "harman",
    "datadome bot bounty": "datadome",
    "bolt technology": "bolt",
    "basecamp (37signals)": "basecamp",
    "pdq.com": "pdq",
    "atlassian (main)": "atlassian",
    "atlassian-built apps": "atlassian-built apps",
    "automattic (wordpress.com, woocommerce)": "automattic",
    "coinbase": "coinbase",
    "bitunix": "bitunix",
    "zecible": "zecible",
    "vinted": "vinted",
    "bitpanda": "bitpanda",
    "aiven": "aiven",
    "ifood": "ifood",
    "new relic": "new relic",
    "vimeo": "vimeo",
    "yelp": "yelp",
    "uber": "uber",
    "sophos": "sophos",
    "watsons": "watsons",
    "maya": "maya",
    "telenor": "telenor",
    "vinci": "vinci",
    "louis vuitton": "louis vuitton",
    "blofin": "blofin",
    "simscale": "simscale",
    "innogames": "innogames",
    "kiteworks": "kiteworks",
    "boursobank": "boursobank",
    "cloudflare": "cloudflare",
    "coinw": "coinw",
    "shopify": "shopify",
    "google vrp": "google vrp",
    "microsoft msrc": "microsoft msrc",
}

POSITION_ORDER = {
    "report ready": 0,
    "draft held": 1,
    "candidate in hand": 2,
    "recon only": 3,
    "nothing held": 4,
    "missing": 5,
}
PAY_ORDER = {"documented": 0, "data gap": 1, "grid only": 2, "missing": 3}
CROWD_ORDER = {"quiet": 0, "moderate": 1, "missing": 2, "farmed": 3}
ACCESS_ORDER = {"open or account only": 0, "KYC or ID check": 1, "gated (invite or reputation)": 2, "missing": 3}


def norm(name: str) -> str:
    n = name.strip().lower()
    n = re.sub(r"\s+", " ", n)
    return ALIASES.get(n, n)


def sha(path: str) -> str:
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def parse_ranking(path: str):
    text = open(path, encoding="utf-8").read()
    rows, notes = {}, {}
    in_table = False
    for line in text.splitlines():
        if line.startswith("| # | Candidate"):
            in_table = True
            continue
        if in_table:
            if not line.startswith("|"):
                in_table = False
            else:
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 11 and cells[0].isdigit():
                    rows[int(cells[0])] = {
                        "rank": int(cells[0]),
                        "name": cells[1],
                        "platform": cells[2],
                        "kind": cells[3],
                        "access": cells[10],
                    }
        m = re.match(r"^(\d+)\. \*\*(.+?)\*\* \((.+?), (\d+)\) - (.+)$", line)
        if m and int(m.group(1)) <= EXPECTED_RANKING_ROWS:
            notes[int(m.group(1))] = m.group(5).strip()
    out = []
    for rank in sorted(rows):
        r = rows[rank]
        r["note"] = notes.get(rank, "")
        out.append(r)
    return out


def parse_sentiment(path: str):
    text = open(path, encoding="utf-8").read()
    rows = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 7 or cells[0] in ("Programme", "---") or set(cells[0]) <= {"-"}:
            continue
        name, platform, pays, senti, crowd, url, read = cells
        score = None
        m = re.match(r"^(\d+)", senti)
        if m:
            score = int(m.group(1))
        crowd_key = "missing"
        low = crowd.lower()
        if low.startswith("farmed"):
            crowd_key = "farmed"
        elif low.startswith("moderate"):
            crowd_key = "moderate"
        elif low.startswith("quiet"):
            crowd_key = "quiet"
        rows[norm(name)] = {
            "pays": pays, "sentiment": score, "crowding": crowd_key,
            "crowding_raw": crowd, "url": url, "read": read,
        }
    return rows


def classify_pay(note: str) -> str:
    if "NO PAYOUT EVIDENCE" in note:
        return "grid only"
    if "DATA GAP" in note:
        return "data gap"
    if not note:
        return "missing"
    return "documented"


def classify_access(access: str) -> str:
    a = access.lower()
    if not access.strip():
        return "missing"
    if any(k in a for k in ("kyc", "onfido", "id check", "id-verified", "passport")):
        return "KYC or ID check"
    if any(k in a for k in ("invitation", "invite", "reputation", "co-submitter", "private")):
        return "gated (invite or reputation)"
    return "open or account only"


def load_holdings(path: str):
    with open(path, encoding="utf-8", newline="") as fh:
        return {norm(r["key"]): r for r in csv.DictReader(fh)}


def build(repo: str):
    ranking = parse_ranking(os.path.join(repo, RANKING))
    if len(ranking) != EXPECTED_RANKING_ROWS:
        raise ValueError(f"parsed {len(ranking)} ranking rows, expected {EXPECTED_RANKING_ROWS}")
    sentiment = parse_sentiment(os.path.join(repo, SENTIMENT))
    if len(sentiment) != EXPECTED_SENTIMENT_ROWS:
        raise ValueError(f"parsed {len(sentiment)} sentiment rows, expected {EXPECTED_SENTIMENT_ROWS}")
    holdings = load_holdings(os.path.join(repo, HOLDINGS))

    progs = []
    seen = set()
    for r in ranking:
        key = norm(r["name"])
        if key not in holdings:
            for hk in holdings:
                if hk and (hk in key or key in hk) and len(hk) > 4:
                    key = hk
                    break
        seen.add(key)
        s = sentiment.get(key)
        h = holdings.get(key)
        progs.append({
            "key": key,
            "name": r["name"],
            "platform": r["platform"],
            "kind": r["kind"],
            "origin": "ranking file, row %d" % r["rank"],
            "pay_evidence": classify_pay(r["note"]),
            "pay_note": r["note"],
            "sentiment": s["sentiment"] if s else None,
            "crowding": s["crowding"] if s else "missing",
            "crowding_raw": s["crowding_raw"] if s else "no row in the sentiment sweep",
            "sentiment_source": s["url"] if s else "missing",
            "access": classify_access(r["access"]),
            "access_note": r["access"],
            "position": h["position"] if h else "nothing held",
            "position_note": h["position_note"] if h else "no file in programmes/, no candidate, no recon sheet",
            "position_source": h["source"] if h else "_registry.md (not listed)",
            "response_time": RESPONSE_TIME.get(key, (None, None))[0],
            "response_source": RESPONSE_TIME.get(key, (None, None))[1],
        })

    # Programmes the estate works that the ranking file does not carry at all.
    for key, h in holdings.items():
        if key in seen:
            continue
        progs.append({
            "key": key,
            "name": h["name"],
            "platform": h["platform"] or "missing",
            "kind": "estate programme",
            "origin": "_registry.md (not in the ranking file)",
            "pay_evidence": "missing",
            "pay_note": "no pay evidence read for this programme in any record we hold",
            "sentiment": None,
            "crowding": "missing",
            "crowding_raw": "no row in the sentiment sweep",
            "sentiment_source": "missing",
            "access": "missing",
            "access_note": "not recorded",
            "position": h["position"],
            "position_note": h["position_note"],
            "position_source": h["source"],
            "response_time": RESPONSE_TIME.get(key, (None, None))[0],
            "response_source": RESPONSE_TIME.get(key, (None, None))[1],
        })

    for p in progs:
        ref = REFUSED.get(p["key"])
        p["refused"] = ref
        p["rank"] = None

    ranked = [p for p in progs if not p["refused"]]
    ranked.sort(key=lambda p: (
        POSITION_ORDER[p["position"]],
        PAY_ORDER[p["pay_evidence"]],
        CROWD_ORDER[p["crowding"]],
        ACCESS_ORDER[p["access"]],
        p["name"].lower(),
    ))
    for i, p in enumerate(ranked, start=1):
        p["rank"] = i

    counts = {
        "programmes": len(progs),
        "ranked": len(ranked),
        "refused": sum(1 for p in progs if p["refused"]),
        "from_ranking_file": sum(1 for p in progs if p["origin"].startswith("ranking")),
        "estate_only": sum(1 for p in progs if p["origin"].startswith("_registry")),
    }
    held = {}
    for field in ("pay_evidence", "position", "crowding", "access", "response_time", "sentiment"):
        held[field] = {}
        for p in progs:
            v = p[field]
            label = "missing" if v in (None, "missing") else ("held" if field in ("response_time", "sentiment") else v)
            held[field][label] = held[field].get(label, 0) + 1

    doc = {
        "board": "programmes, ranked by what the estate holds",
        "generated_by": "radar/programme_board.py",
        "inputs": [
            {"path": RANKING, "sha256": sha(os.path.join(repo, RANKING)), "rows": len(ranking)},
            {"path": SENTIMENT, "sha256": sha(os.path.join(repo, SENTIMENT)), "rows": len(sentiment)},
            {"path": HOLDINGS, "sha256": sha(os.path.join(repo, HOLDINGS)), "rows": len(holdings)},
        ],
        "ordering_rule": [
            "a programme refused by one of his rules, or held by a decision he took, is printed on its face and not ranked",
            "our position: report ready, then draft held, then candidate in hand, then recon only, then nothing held "
            "(rule 18: a lane finishes and evaluates what it started; abandoning a half-finished one is the failure)",
            "pay evidence: documented payment, then a data gap (evidenced totals, no per-report average), "
            "then a grid with nobody documented as paid, then missing",
            "crowding: quiet, then moderate, then missing, then farmed",
            "access: open or account only, then KYC or ID check, then invite or reputation gate, then missing",
            "ties: programme name, alphabetically",
        ],
        "counts": counts,
        "held": held,
        "programmes": [
            {k: p[k] for k in ("rank", "key", "name", "platform", "kind", "origin", "position", "position_note",
                               "position_source", "pay_evidence", "pay_note", "sentiment", "crowding",
                               "crowding_raw", "sentiment_source", "access", "access_note", "response_time",
                               "response_source")}
            | {"refused": p["refused"]}
            for p in sorted(progs, key=lambda p: (p["rank"] is None, p["rank"] or 0, p["name"].lower()))
        ],
    }
    return render_md(doc), json.dumps(doc, ensure_ascii=False, separators=(",", ":")) + "\n", doc


def render_md(doc) -> str:
    c = doc["counts"]
    h = doc["held"]
    progs = doc["programmes"]
    ranked = [p for p in progs if p["rank"]]
    refused = [p for p in progs if p["refused"]]
    estate_only = [p for p in progs if p["origin"].startswith("_registry")]
    top = ranked[:15]

    def short(text, n=150):
        text = (text or "").strip()
        return text if len(text) <= n else text[: n - 1].rstrip() + "…"

    L = []
    L.append("# PROGRAMMES - the board of programmes, ranked by what the estate holds")
    L.append("")
    L.append("Generated by `radar/programme_board.py` from the three inputs below. Never edit this file by hand: change the")
    L.append("inputs or the script and regenerate (`python3 radar/programme_board.py --repo . --write`). `--check` fails when")
    L.append("the committed board and the inputs disagree.")
    L.append("")
    L.append(f"**What this is.** {c['programmes']} programmes: the {c['from_ranking_file']} the 2026-12-06 ranking file carries, plus")
    L.append(f"the {c['estate_only']} the estate works that the ranking file does not carry. It answers one question - which programme next,")
    L.append("and why - and every placement is decided by a fact in a named record.")
    L.append("")
    L.append("**What it is not.** Not a score. The 2026-12-06 ranking file weighs five axes into a total out of 100; this board")
    L.append("does not, because a weight is a judgement and this board only sorts on facts that are already written down.")
    L.append("Where a fact is not held the row says `missing`, and the section below counts how often.")
    L.append("")
    L.append(f"**{c['refused']} programmes are on this board and not ranked.** Two are refused by his own rules and one is held by a")
    L.append("decision he took tonight. They are printed below the ranked rows, with the rule and his words, rather than")
    L.append("quietly dropped or quietly ranked.")
    L.append("")
    L.append("## The inputs")
    L.append("")
    L.append("| What | File | sha256 | Rows |")
    L.append("| --- | --- | --- | --- |")
    for i in doc["inputs"]:
        L.append(f"| {'ranking file' if 'ranking' in i['path'] else ('sentiment sweep' if 'sentiment' in i['path'] else 'our holdings')} "
                 f"| `{i['path']}` | `{i['sha256'][:16]}…` | {i['rows']} |")
    L.append("")
    L.append("## The ordering rule, stated so it can be argued with")
    L.append("")
    for i, line in enumerate(doc["ordering_rule"], start=1):
        L.append(f"{i}. {line}")
    L.append("")
    L.append("## What the board holds, and what it does not")
    L.append("")
    L.append("Counted over all rows, refused ones included, because a gap on a refused programme is still a gap.")
    L.append("")
    L.append("| Criterion | Held | Missing or absent | What would supply the gap |")
    L.append("| --- | --- | --- | --- |")
    pay = h["pay_evidence"]
    L.append(f"| Pay evidence | {pay.get('documented', 0)} documented, {pay.get('data gap', 0)} data gap, "
             f"{pay.get('grid only', 0)} grid only | {pay.get('missing', 0)} with no pay evidence read | "
             "a payout record with an amount and a date per programme; the sentiment sweep has it for 38 programmes and nobody has read it for the rest |")
    pos = h["position"]
    L.append(f"| Our position | {sum(v for k, v in pos.items() if k != 'nothing held' and k != 'missing')} with something in hand "
             f"| {pos.get('nothing held', 0)} with nothing | a file in `programmes/`, a candidate or a recon sheet |")
    cr = h["crowding"]
    L.append(f"| Crowding | {cr.get('quiet', 0)} quiet, {cr.get('moderate', 0)} moderate, {cr.get('farmed', 0)} farmed "
             f"| {cr.get('missing', 0)} with no crowding read | a crowding read per programme, or the platform's report counts; the sweep refuses to use dashboard counts |")
    rt = h["response_time"]
    L.append(f"| Response time | {rt.get('held', 0)} programmes | {rt.get('missing', 0)} with nothing | a first-response and a time-to-decision figure per programme; nobody has measured it, the two held values are anecdotes in a row note |")
    se = h["sentiment"]
    L.append(f"| Researcher sentiment | {se.get('held', 0)} programmes | {se.get('missing', 0)} with no sentiment row | public researcher evidence per programme; the sweep read 38 programmes and the rest have no row at all, which is not a clean record and not a zero |")
    L.append("")
    L.append("Two fields the watch lane reads live are not on this board, because they exist in that lane's API reads and in no")
    L.append("committed file, so there is nothing here to cite: HackerOne's `quick_to_bounty` and `quick_to_first_response` (flags,")
    L.append("not durations) with `resolved_report_count` (a count, not crowding), and Mattermost's reward ranges by scope group and")
    L.append("severity with its participation status. They stay `missing` until they land in a file the board can read; no capture")
    L.append("project is started for them. No row's pay evidence rests on mirror-rendered text today - the estate rows carry no pay")
    L.append("evidence at all - and a row that ever does has to carry the mirror's unmeasured lag with it.")
    L.append("")
    L.append("## The top of the board")
    L.append("")
    L.append("Every placement follows from the ordering rule above. `radar/programmes.json` carries the source row and the full")
    L.append("evidence note for every row.")
    L.append("")
    L.append("| # | programme | platform | our position | pay evidence | crowding | access | why this row is here |")
    L.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    for p in top:
        why = f"{p['position']}: {short(p['position_note'], 90)}"
        if p["pay_evidence"] == "documented":
            why += f"; pays: {short(p['pay_note'], 90)}"
        else:
            why += f"; pay: {p['pay_evidence']}"
        L.append(f"| {p['rank']} | **{p['name']}** | {p['platform']} | {p['position']} | {p['pay_evidence']} | "
                 f"{p['crowding']} | {p['access']} | {why} |")
    L.append("")
    L.append(f"The other {len(ranked) - len(top)} ranked rows are in `radar/programmes.json`, in the same order. The distribution is the")
    L.append("finding: most of them are programmes the estate holds nothing on, ranked on their pay evidence alone.")
    L.append("")
    L.append("## Not ranked, on their face")
    L.append("")
    L.append("| Programme | Why | The rule, and his words | What it would need |")
    L.append("| --- | --- | --- | --- |")
    for p in refused:
        r = p["refused"]
        L.append(f"| **{p['name']}** | {r['kind']} | {r['rule']} His words: {r['his_words']} | {r['what_it_would_need']} |")
    L.append("")
    L.append("## The estate's own programmes the ranking file does not carry")
    L.append("")
    L.append("These are the programmes the estate actually works. They place on position alone: none of them has a pay-evidence")
    L.append("row or a crowding row in the records this board reads, so where they stand rests on what we hold, not on what they pay.")
    L.append("")
    L.append("| Programme | Platform | Our position | Pay evidence | Crowding |")
    L.append("| --- | --- | --- | --- | --- |")
    for p in sorted(estate_only, key=lambda p: (POSITION_ORDER[p["position"]], p["name"].lower())):
        L.append(f"| **{p['name']}** | {p['platform']} | {p['position']} | {p['pay_evidence']} | {p['crowding']} |")
    L.append("")
    L.append("## What the board cannot tell him")
    L.append("")
    L.append("- **Response time, for all but three programmes.** This is the biggest gap: \"which programme answers\" is the")
    L.append("  question a hunter asks first and the one no record here answers.")
    L.append("- **Crowding for our own programmes.** The estate's 11 working programmes have no crowding read at all, and")
    L.append("  crowding is the ground on which he refused WordPress and GitLab.")
    L.append("- **Pay for our own programmes.** Wordfence, Intigriti, Bugcrowd and HackerOne grids are held as scope text, not as")
    L.append("  evidenced payment, so the programmes we work sit at `missing` on the axis that decides money.")
    L.append("- **Whether any of this survives his rules.** Three rows are held by a rule or a decision tonight; the rest carry no")
    L.append("  rule check beyond the two refusals recorded in `_shared/SELECTION-RULE.md` G0.")
    L.append("")
    return "\n".join(L)


def main(argv):
    ap = argparse.ArgumentParser(prog="programme_board")
    ap.add_argument("--repo", default=".")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)

    try:
        md, js, doc = build(a.repo)
    except (OSError, KeyError, ValueError) as exc:
        print(f"::error::cannot build the programme board: {exc}", file=sys.stderr)
        return 1

    targets = [(os.path.join(a.repo, OUT_MD), md), (os.path.join(a.repo, OUT_JSON), js)]
    if a.write:
        for path, text in targets:
            old = open(path, encoding="utf-8").read() if os.path.isfile(path) else ""
            if old != text:
                open(path, "w", encoding="utf-8").write(text)
                print(f"wrote {os.path.relpath(path, a.repo)}")
            else:
                print(f"{os.path.relpath(path, a.repo)} already current")
        c = doc["counts"]
        print(f"{c['programmes']} programmes, {c['ranked']} ranked, {c['refused']} refused or held")
        return 0

    stale = [p for p, text in targets
             if (open(p, encoding="utf-8").read() if os.path.isfile(p) else "") != text]
    if stale:
        print("::error::the board is stale against its inputs: " + ", ".join(os.path.relpath(p, a.repo) for p in stale)
              + ". Run `python3 radar/programme_board.py --repo . --write` and commit the result.")
        return 1
    print(f"CLEAN - the board matches its inputs: {doc['counts']['programmes']} programmes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
