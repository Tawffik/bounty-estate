# TARGET-INVENTORY - how many target records this estate actually holds, counted on 2026-12-12

**Why this file.** He said the repository holds over a thousand targets and the board holds 37, and that is the gap
described correctly. This is the count behind that sentence: every place a target record lives, what kind of record it
is, and how many of them a submission can reach today. Every number below was counted from the tree with a command, and
the command is named beside it.

## Where the records live

| where | what it holds | count | how it was counted |
| --- | --- | --- | --- |
| `bounty-targets/radar/pool.csv` | WordPress.org plugins with zero CVEs in the pool the radar built | **3,097** | `wc -l` minus the header; 3,097 distinct slugs in column 1 |
| `bounty-targets/programmes/` | one directory per programme the estate has touched | **52** | `ls -d programmes/*/` |
| `bounty-targets/programmes/*/scope.json` | a programme whose own published scope page was read and written down - the only record of a read scope in the estate | **41** | `ls programmes/*/scope.json` |
| `bounty-targets/radar/programmes.json` | programme candidates the ranking reads | **74** | `jq length` |
| `bounty-targets/radar/PROGRAMMES.md` | rows on the ranking board a person reads | **44** | table rows |
| `bounty-targets/radar/holdings.csv` | programmes the estate holds material on | **12** | `wc -l` minus the header |
| `bounty-targets/_knowledge/targets/` | per-target method notes | **20** | `ls -d` |
| `radar-data/census/census.json` | platforms, not targets: payout, eligibility and feed per platform | **71** | `jq length` |
| `radar-data/census/selfhosted_scan.csv` | self-hosted programmes found by the scan | **42** | `wc -l` minus the header |
| `radar-data/census/next10.csv` | the ranked next ten | **10** | `wc -l` minus the header |
| `BugBountyCI/scope/authoritative_scope.yaml` | generated from the 41 records above; it holds no target list of its own and says so in its header: "records read: 40" | **0 of its own** | header line, `records_ref` |

The thousand he is describing is the **3,097-row WordPress pool** in `radar/pool.csv`. It is the only thousand-scale
list in the estate, and owner rule 55 refuses it as a target ("WordPress is not a target. No lane proposes it", his
message 2026-12-07 02:52 EET, Telegram `70991793`). So the thousand exists as data the radar built and as work the
estate is not allowed to do.

## The board, against those records

- Programmes **on the board**: 37 ranked, plus 3 listed "on their face" (refused by a rule) and 1 named and not
  ranked, and 9 programme directories with no scope page at all.
- Programmes with a **real scope file**: 41 (`scope.json`). 37 of them are ranked; the other 4 are refused or named.
- Programmes that **accept a submission today** with the account state in `_shared/ACCOUNTS.md`: **3** - Mattermost,
  Vinted and Cloudinary, all Bugcrowd. 17 are unknown (13 with no platform recorded, plus YesWeHack, Standoff 365 and
  Open Bug Bounty with no account row), and 17 are blocked (HackerOne 10, Intigriti 7).

## What it would take for the board to cover all of them

The board can only rank a programme whose published scope page has been read and written into `programmes/<slug>/scope.json`.
Everything else is unmeasured by construction, so covering the rest means reading that many scope pages.

**The rate this estate already runs at, measured rather than guessed:** 41 records were read between 2026-11-30 and
2026-12-11, and **27 of them were read on a single day** (2026-12-09) by the method lane. That is the throughput to
plan with: about 27 programme scope pages per lane-day.

- The **33 programme candidates** in `radar/programmes.json` that have no record: about **1.2 lane-days**.
- The **9 programme directories** with no scope page: well under one lane-day.
- The **42 self-hosted programmes** the scan found: about **1.5 lane-days**.
- The **3,097 WordPress plugins**: about **115 lane-days** at the same rate, and rule 55 refuses them, so the honest
  answer is not a schedule but a decision - he would have to reverse the rule before any lane spends a day on it.
- The **71 platforms** in the census are not targets and need no scope page; they are the map of where targets live.

So the whole board, minus WordPress, is roughly **3 lane-days** of reading scope pages with what already runs
(`scripts/scope_build.py` builds the gate's view from the records; `radar/radar_board.py --write` rebuilds the board;
`radar_board --check` fails when the board and the records disagree). No new tool is needed; the queue is the work.
