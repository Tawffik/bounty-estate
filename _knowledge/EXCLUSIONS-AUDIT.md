# EXCLUSIONS-AUDIT - does each register hold what its programme publishes

Written 2026-12-07 by the lifecycle lane at main's request, after the OKX lane found its own register
claiming "read in full" while carrying four clauses against 53 on the page. The question this file
answers is the same one for every programme: **how many refusals does the programme publish, and how
many of them does our `EXCLUSIONS.md` name.**

It is a measurement, not a verdict. A short register is not automatically wrong: a single clause can
sweep a whole list by reference (WordPress's `WF-EX-01` does exactly that for its 56-item
false-positive list). What a short register does mean is that no lane can answer "is this class dead"
from the register alone, and every row gated on that register is gated on an unread remainder.

## Method

For each programme: fetch the published policy page, count the refusals it states (explicit
out-of-scope items, plus false-positive and known-issue lists where they refuse a report), and count
the named clauses in the programme's `EXCLUSIONS.md`. Both counts are of clauses as published, not of
distinct classes: a page that lists 25 items and a register that lists 30 can still agree, and a
register that lists 6 against a page of 35 does not.

Pages were read on 2026-12-07. **A count here dates to that read.** A programme that republishes its
policy invalidates the row, and the row is then unknown rather than measured.

## The table

| Programme | Register clauses | Page refusals | Reading |
| --- | --- | --- | --- |
| okx | 53 | 53 | **Matches.** The lane rebuilt the register against the page today; this is the one register that can be trusted on its own |
| wordpress-plugins | 31 | 25 explicit + 56 false-positive = 81 | **Faithful but unread.** The 30 named clauses cover the 25 explicit items, and `WF-EX-01` sweeps the 56 false-positive items by reference. The 56 have never been read item by item, so any claim that a class survives rests on the 30 |
| mattermost | 6 | 25 + 10 known issues = 35 | Short. 6 named clauses against 35 published refusals |
| aiven | 8 | 5 + 24 VRT exclusions = 29 | Short |
| gitlab | 10 | 65 | Short |
| temu | 2 | 31 + 19 = 50 | Short. Two clauses against fifty |
| tiktok | 3 | 16 | Short |
| cloudinary | 1 | 30 | Short. One clause against thirty |
| capital | 1 | 2 + 5 + 5 + 5 = 17 | Short |
| doctolib | 3 | 25 | Short |
| ably | 5 | 22 | Short |
| volkis | 6 | 10 | Short |

## Unread, not clean

These were not counted. Each one is a gap in the register audit, and none of them may be cited as
"register complete" or as "no exclusions apply".

| Programme | What happened | State |
| --- | --- | --- |
| vercel | Policy page returned a login wall (58 lines of navigation, no policy text) | unread |
| shopify | Policy page returned a login wall | unread |
| litellm | Page returned a single line | unread |
| rowi | Page returned 234 lines with no policy text | unread |
| google-vrp | Index page only; the VRP rules live on a linked page that was not read | unread |
| make-com | The page read carries no exclusion list | unread; possibly no list exists, which is itself unverified |
| superdrug | Page read in full (342 lines), 75 bullet lines, no exclusion heading and no occurrence of "exclud" | not separable into a count. The 22 register clauses are the only statement of its exclusions we hold, and nothing checks them against the page |
| automattic | "Non-Qualifying Vulnerabilities (Out of Scope)" heading present; the exclusions are prose paragraphs, not a list, so there is no clause count to compare | not counted. Register holds 0 named clauses |
| ankr | Exclusions stated by reference to published audit reports rather than as a list | cannot compare |
| ssv | "Known Issues" heading present with no bulleted items; exclusions by reference to audit reports | cannot compare |
| mcp-use | GitHub security policy, no bounty and no exclusion list | not a programme |

## What this changes

1. **A gate that reads the register is reading a fraction.** `scripts/ahead.py` and every lane that
   says "the clause kills it" work from `EXCLUSIONS.md`. Of the twelve programmes whose pages
   could be counted, eleven hold between 3% and 60% of the published refusals as named clauses;
   the twelfth is OKX, which matches only because its lane rebuilt it today. The two
   verdicts of 2026-12-07 that rested on a clause (F9 and F12 on Superdrug, `wc-vendors` on
   `WF-EX-10` and `WF-EX-11`) were reached on registers nobody had checked against their pages.
2. **A kill is only as good as the clause it names.** Where a register is short, a class we call
   alive may be refused by a clause we never wrote down, and a class we call dead may be dead on a
   reading of the page rather than on the register. Both directions cost money: the first wastes a
   lane, the second drops a payable target.
3. **WordPress is the exception and it is not a free pass.** Its register covers the page, but the
   56 false-positive items are covered by reference and have never been read item by item. A lane
   working WordPress classes should read all 56 before it trusts the class list in the register.
4. **Superdrug is the worst case, not the best.** It is the programme with work in flight and the
   least verified register: 22 clauses, no page count, and two verdicts already resting on it.

## What closes this

One file per programme, and the same shape each time: the page fetched, the refusals counted, the
register amended to name each one or to sweep it with a clause that says what it sweeps, and the
fetch date recorded in the register's own header. The programmes in the second table come first,
because they are the ones where we cannot even say how far short the register is.

**The register's owner lane applies the fix.** This file measures and names; it does not edit another
lane's register, and a row here is a request to that lane, not a correction of it.
