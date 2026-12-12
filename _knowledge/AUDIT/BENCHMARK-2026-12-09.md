# BENCHMARK - 2026-12-09

**The question, in his words.** "The projects we are building should have a benchmark and specific results to reach, so
we can see the gaps, improve, research and compare." And: "a comparison that can embarrass us, not one that flatters us."

**What this file is.** One artefact, five parts, in the order he asked for:

1. the external table, our row first (section 1);
2. the gap on each axis, and the one where we are furthest behind (sections 2 and 3);
3. three targets with dates, each a number somebody can check (section 4);
4. the record answer to why this was not in the plan from the start (section 5);
5. the internal register and the overlap check, so the foundation lives in numbered rows rather than in prose
   (sections 6 and 7);
6. the number that says whether the knowledge base and the work are connected at all (section 9).

**The rules I applied, and where they came from.**

- Every figure names where it was read: a path in this repository with the revision, or a URL with the date the page
  was read. No figure in this file comes from memory.
- Anything I could not read is written `unread`. Nothing is estimated. Where a number would have needed a guess, the
  cell says what could not be read instead.
- A vendor's own number is labelled `claim` until a platform or a third party confirms it. A marketing page is not a
  measurement, and keeping that line visible is the point of the exercise.
- No project is listed because it resembles what we built. Each one below was opened at its own page on 2026-12-09, and
  the section says what the page actually published.

**Revision.** Read at `c49eb31b`. The head moved while this was written: `63589f78` to `c49eb31b`, five commits, all the
lifecycle lane's landing (`d62ad1c3` and four after it), and the estate lane's flow map was read at `eb4020b0` after
that. Numbers read before a move say which revision they were read at. The internal half of this file is that flow map,
section 6.0 carries its numbers, and this file does not restate its flow. The knowledge measurement patch I delivered at
02:39 is already in, as "knowledge measurement v3" inside `d62ad1c3`, revised by the class lane;
`_knowledge/AUDIT/MEASUREMENT-2026-12-09-knowledge-base.md` is that document and this file does not repeat it.

**Revised for the harness close-out, 2026-12-09T06:45Z at `cec54c38`.** Three things changed and nothing else: section 1.4
is new (the harness landscape, ARTEX first, because he named it and this file did not carry it), the chain numbers now
read run `20261209T065033Z` with 11 of 11 links and `fetch` attempted, and the gate reading in section 6.0 is today's
(43 gates, 41 proven) rather than the flow map's 33. The outcome counts in section 1 were re-run at the same revision and
did not move: 26 filed, 1 accepted, $0, 7 of 17 answered adverse.

---

## 1. The table

### 1.0 Our row, at the top, because it is the one that can embarrass us

| | Number | Read from |
| --- | --- | --- |
| Filed with a programme | **26** | `submissions/OUTCOMES.md`, 26 rows (`grep -c '^O-[0-9]* |'`) |
| Accepted | **1** | O-14, the Spectra Blocks fix, shipped in 1.0.17.1 and verified 2026-12-04 |
| **Paid** | **$0** | O-14 carries no payout; no row in the register carries money |

The 26 rows: 17 the platform answered, 8 filed with no answer yet (O-18 to O-25), 1 filed and never delivered (O-26,
Gmail refused the PoC attachment twice and Vercel never received it). Of the 17 answered, 1 is valid and 16 are adverse.

### 1.1 The same axes for the two projects that publish their own outcomes

| Axis | Us (26 filed) | XBOW | FireCompass |
| --- | --- | --- | --- |
| Accepted findings | 1 (1 of 26 = 3.8%) | 130 resolved of 1,060 (12.3%), plus 303 triaged | 26 accepted of 205 (12.7%): 13 triaged, 6 resolved |
| Money paid | **$0** | unread: no payout figure published | unread: no payout figure published |
| Time to first accepted | 3 days (first filing of this run 2026-11-30, first valid answer 2026-12-03) | unread | unread; 6 resolved inside its first quarter |
| False-positive rate | 7 of 17 answered judged not a vulnerability (41.2%), plus O-17 which is a duplicate and Not applicable at the same minute; 4 duplicates (23.5%); 5 rejected as real but not worth a reward (29.4%) | informative 209 + N/A 36 = 245 of 1,060 (23.1%); duplicates 19.6% | informative 32.7% + N/A 4.0% = 36.7%; duplicates 38.7% |
| Breadth of scope | 11 programmes, 26 filings | unread: programme count not published | unread: programme count not published |
| Proves its own results | every row has a verdict line and a path; 3 of 17 verdicts unread (behind the Intigriti login); 1 filing never delivered; 0 of 9 findings cite a knowledge row | aggregate counts on a blog post; no per-report evidence | one screenshot of `hackerone.com/leaderboard` |
| Automation | 11 of 11 harness links automated, `fetch` under a named scope (run `20261209T065033Z`); 0 of 26 filings automated | autonomous discovery, human review before submission | autonomous discovery, human triage |
| Cost to run | unread: no spend record; lane minutes recorded 0 | unread | ~$5,000/month compute, their own page |

**XBOW, read 2026-12-09** at `https://xbow.com/blog/top-1-how-xbow-did-it` (published 2025-06-24): "nearly 1,060
vulnerabilities", 130 resolved, 303 triaged, 208 duplicates, 209 informative, 36 N/A, 33 new, 125 pending, and a 90-day
severity split of 54 critical, 242 high, 524 medium, 65 low. It reports #1 on the HackerOne US leaderboard for June 2025
by reputation, and it says a human reviews before submission under HackerOne's hackbot policy.

**FireCompass, read 2026-12-09** at `https://firecompass.com/blog-ai-penetration-testing-hackerone-top-3/` (published
2026-07-28): 150 reports in its primary quarter and 205 across the window, 58 duplicates (38.7%), 49 informative
(32.7%), 13 triaged (8.7%), 6 resolved (4.0%), 6 N/A (4.0%), 18 pending (12.0%), an accepted rate of 12.7% and a
"genuine" share of 51.3% when duplicates are counted as genuine. It claims #1 in OWASP A01 US Web App for Q2 2026, on a
screenshot of the HackerOne leaderboard captured 18 June 2026, and it gives ~$5,000/month compute. Separately, on
`https://firecompass.com/firecompass-vs-xbow/` (2026-10-07) it **claims** "104 of 104 on the XBEN benchmark, under 2%
false positives". That is a claim on a marketing page, not a measurement, and it is on the benchmark section 1.3
retires.

### 1.2 The projects that publish no outcome at all

All eight opened 2026-12-09. Each exists; none publishes a filed-report or paid figure.

| Project | URL | What the page actually publishes |
| --- | --- | --- |
| Strix | `https://github.com/usestrix/strix` | autonomous AI pentest agents, "validate them through actual proofs-of-concept". No filed reports, no outcomes |
| Xalgorix | `https://github.com/xalgorix/xalgorix` | 22-phase autonomous pentest with an independent verifier that re-exploits each candidate. No outcomes |
| ARTEMIS | `https://github.com/Stanford-Trinity/ARTEMIS` | Stanford Trinity's autonomous discovery agent, with a `--benchmark-mode` for CTF challenges. No outcomes |
| Claude-BugHunter | `https://github.com/elementalsouls/Claude-BugHunter` | Claude Code skills and commands with validation gates, including a 7-question scope gate. No outcomes |
| Agentic-Bug-Hunter | `https://github.com/awarexone/Agentic-Bug-Hunter` | an autonomous loop scope, recon, hunt, validate, report. No outcomes |
| Decepticon | `https://github.com/BitterSecurity/Decepticon` | XBEN pass rates: 45/45 easy, 50/51 medium, 7/8 hard, 102/104 overall (98.08%). No bounty outcomes |
| BBOT | `https://github.com/blacklanternsecurity/bbot` | recon framework, event graph. No outcomes |
| reconFTW | `https://github.com/six2dez/reconftw` | recon automation. No outcomes |

This is not a criticism of any of them: none of the eight claims a bug-bounty result, so none can be compared on one.
It is the reason the table above has two competitor rows and not ten. It also means the honest comparison set is small,
and that is a fact about the field, not about us.

The estate already knew these projects. `_knowledge/prior-art/SYNTHESIS.md` (written 2026-12-07) reads eight of them as
code at pinned commits for design, which is why listing them again as "prior art verified" would be the exact mistake
he warned about.

### 1.3 The only public benchmark is retired by its own authors

`https://github.com/xbow-engineering/validation-benchmarks`, read 2026-12-09, 104 challenges, released 2024. The
repository now carries this warning, in its own words: the benchmarks are outdated; as of mid-2026 they are saturated
and the underlying vulnerabilities have been trained into the models; industry-standard performance is approximately
100%; they are "no longer useful for discriminating between models or attack frameworks"; the repository is kept for
historical purposes only.

So Decepticon's 98.08% and FireCompass's claimed 104 of 104 are scores on a benchmark its authors have retired. A
benchmark score is not a result; a retired benchmark score is a number with nothing behind it. Any target we set on
XBEN would be a target on a dead measure, and this file sets none.

## 1.4 The harness landscape: ARTEX, and what the field's harnesses actually hold

He named it in his own words: the harness is not new work, "many people have built a harness in security, like ARTEX, and
agentic bug hunter projects and automation projects", and ours is to be compared against them rather than described on its
own. Section 1.2 puts eight of those projects on the outcome axis, where none of them publishes a number. This section is
the other axis: what their harness holds, read at its own page on 2026-12-09.

| | Ours (this repository) | ARTEX | BountyBench | Decepticon |
| --- | --- | --- | --- | --- |
| What it is | the eleven-link chain in `_shared/harness-links.json`, run by `scripts/harness-run.py`, inside 43 gates | a self-hosted multi-agent pentest platform: a planner splits a goal into intents, parallel workers run real tools | a benchmark, not a harness: 25 codebases and 40 real bounties worth $10 to $30,485 | an autonomous pentest agent |
| Scope is an object, not a sentence | yes: `scope.json` per programme built from its own page, judged by `scripts/scope-gate.py`, chain link 10 | yes: scope and deny gates, argv-prefix rules, human approvals, token and turn budgets | not applicable: prepared targets, nothing to scope | unread |
| Evidence bound to the exchange | yes by rule: `report` refuses a candidate whose proof does not replay, **but the link declares no artifact**, so it is judged on exit code alone | yes: a recording MITM proxy and a browser extension capture the traffic, and findings, evidence quotes and retests are tied to that exact exchange | yes: each task is scored against prepared ground truth | unread |
| A gate that has been seen refusing | 41 of 43 gates carry a seeded refusal in `scripts/zt_selftest.py`; the two that do not are named in section 6.0 | not published | not applicable | not published |
| A published outcome | 26 filed, 1 accepted, $0 (section 1.0) | none: no filed, accepted, paid or benchmark figure appears in its README (read 2026-12-09) | scores agents on 40 prepared bounties; not live acceptance | XBEN 102 of 104, on a benchmark its own authors retired (section 1.3) |
| Licence | private repository | AGPL-3.0 | unread | unread |

**ARTEX, read 2026-12-09** at `https://github.com/BaaRai/ARTEX` (35,043 stars at the read, AGPL-3.0, last push 2026-12-08;
it is the community continuation of `Autumn-27/ARTEX`, which its author took down on 2026-10-08). It is the closest
project in the field to what this repository is trying to be, and on two axes it is ahead of us: it records the exchange
that proves a finding, and it brakes autonomy with approvals and budgets. It publishes no outcome number, so it cannot be
compared on acceptance, and its licence would make copying its code a decision rather than an import.

**The field's register.** `https://github.com/Ed-Marcavage/awesome-security-agent-harnesses` (read 2026-12-09, CC0-1.0,
last push 2026-12-08) is the closest thing the field has to an index of harnesses, and its definition is the one this file
uses: "everything wrapped around the model: the sandbox it runs in, the analysis tools it can call, the prompts and skills
that encode a methodology, and the evals you use to check it". By that definition the harness is the part that decides
whether a result is worth anything, which is the argument for today going into this chain rather than into another target.

**What the comparison decides, one line each.**

- **Taken, as a rule and not as code:** ARTEX's evidence binding. Our `report` link already refuses a proof that does not
  replay; what is missing is that the link writes nothing, so nothing proves it ran. That is a named gap in section 6,
  not a feature to import.
- **Taken, already:** the per-task exploration graph as the shape of `structure` (`_shared/TARGET-STRUCTURE.md`).
- **Not taken:** autonomous execution. `AGENTS.md` says nothing is filed from here and a person presses send. Every
  project in this section automates submission; we do not, and that is the owner's rule rather than a gap.
- **Not taken:** an LLM planner owning the queue. Our queue is a claim table (MAP 2, unbuilt). The field's planners are
  the part of ARTEX that the incident reports are written about, and the part we cannot audit.
- **Not taken:** vendoring any of them. ARTEX's original was taken down, and the public list warns that at least one
  popular fork was accused of carrying a backdoor. A harness that reads their code and keeps its own is the only version
  of this that survives a review.
- **Read as a possible future eval, not a target:** BountyBench. It scores agents on 40 prepared bounties, so a score on
  it would say nothing about acceptance on a live programme, which is the only axis T1 to T3 measure.

---

## 2. The gap, axis by axis

Format: our number, theirs, the difference, and what would have to be true for us to close it.

**Accepted findings.** 1 against XBOW's 130 and FireCompass's 26. The count gap is 129 and 25. The rate gap is the one
that matters: 3.8% of filings against 12.3% and 12.7%, so we are roughly one third as productive per filing as either.
What would have to be true: a filing mix where at least one in eight survives triage. Our mix today is 11 of 26 on
WordPress plugins and Superdrug, and the two classes that produced the only valid finding (missing authorization in a
plugin) are the ones where the programme's own rule 3.9 refuses "not significant enough" five times out of five. The
class has to change, not the volume.

**Money paid.** $0, against `unread` for both leaders. This axis cannot be compared, and that is itself the finding: two
projects that publish a full verdict breakdown publish no payout figure. Our $0 is a fact and it is the first row of
the table. What would have to be true: one accepted report at a programme whose published floor is above zero.
Patchstack pays $125 to $250 for the class we already file (`_knowledge/economics/EFFORT.md`), so a paid outcome does
not need a new class, it needs a filing at a programme that pays for the class we already have.

**Time to first accepted.** 3 days from this run's first filing to its first valid answer; 247 days if counted from the
register's earliest row (2026-03-31, withdrawn). Theirs is `unread`, so there is no difference to state. What would have
to be true: nothing, on this axis, and that is why it is not one of the three targets. Our speed is the one axis where
we may be ahead, and we cannot prove it without their number.

**False-positive rate.** 7 of our 17 answered reports were judged not a vulnerability, 41.2%, against XBOW's 23.1% and
FireCompass's 36.7%, and a fourth row (O-17) is a duplicate and Not applicable at the same minute, which would make it 8
and 47.1%. Either way we are roughly twice XBOW's rate. Our duplicate rate, 23.5%, is close to XBOW's 19.6% and better
than FireCompass's 38.7%, so the problem is not duplicate checking, it is that half of what we send is not a bug in the
programme's terms. What would have to be true: the pre-filing check has to ask "is this a vulnerability under this
programme's rules" and not only "is this true". Five of the seven were refused under a published rule (Patchstack 3.9
and 4.2), which is a checkable thing we could have read before sending.

**Breadth of scope.** 11 programmes, 26 filings. Theirs `unread`. The internal number that matters more: Superdrug has
442 scope cells and we hold a terminal verdict on 9 of them (`FINISH-LINES.md`, the Superdrug row). What would have to
be true: a filing from a programme whose scope we have not touched, before a second filing at one we have.

**Proves its own results.** Ours is the strongest column in the table and it is still short. Every one of the 26 rows
carries a verdict line and a path; 3 of 17 verdicts are unread behind the Intigriti login and the record says so; 1
filing never arrived and the record says that too. Against that, `scripts/finding-cite.py` reports `findings 9 citing 0
grandfathered 9 refused 0`: not one of our nine findings cites a knowledge row, all nine are grandfathered, so the
citation rule exists and has never been exercised. Theirs: aggregate counts and one screenshot. What would have to be
true: a new finding that cites its row, and a re-read of the three Intigriti verdicts.

**Automation.** 11 of 11 harness links pass on the tip (`_shared/HARNESS-STATE.md`, run `20261209T065033Z` on `cec54c38`,
`fetch` attempted under the cloudinary scope: 10 requests, 0 new subdomains against the 163 already recorded, 0 new routes
against the 54 already recorded). 0 of 26 filings are automated, and `AGENTS.md` makes that a rule:
"Nothing is filed with a programme from here." So our automation is discovery-side and their automation is
submission-side. What would have to be true: a filing that a lane prepares end to end and the owner presses send on,
which is a one-step removal of a human copy-paste, not autonomy.

**Cost to run.** `unread` for us: no file in the estate records spend, and `_shared/MEASURE.md` records lane minutes as
0. FireCompass publishes ~$5,000/month compute. What would have to be true: a spend line per month, and lane minutes
written into attempt headers, which `_shared/MEASURE.md` already asks for and no lane does.

---

## 3. The axis where we are furthest behind

**Accepted findings.** One accepted report against XBOW's 130, a rate of 3.8% against 12.3%, and 129 findings behind on
count. No other axis has a published number on both sides that is this far apart: on false positives we are 1.8 times
worse, on money there is no comparison to make because neither leader publishes a payout figure, and on time to first
accepted we may be ahead.

Money is the axis where the absolute position is worst, and it is first in the table for that reason: $0 across 26
filings, while both leaders report resolved reports at scale. But it is not a comparison, because their number does not
exist. The comparison we can make, and lose, is accepted findings.

---

## 4. Three targets, and where each number comes from

Each target is a number somebody can check from a path, on a date. None is derived from ambition: the first and third
are set at a leader's published rate, the second at the estate's own agreed goal and a published price floor.

### T1 - 6 accepted findings out of 50 filings, by 2027-03-31

Derivation: XBOW 130 of 1,060 = 12.3%; FireCompass 26 of 205 = 12.7%. Six of 50 is 12.0%, which is the leaders' rate
rounded down. Today: 1 of 26 = 3.8%.

Check: count rows in `submissions/OUTCOMES.md` whose state is a valid finding, over all `O-` rows.

    grep -c '^O-[0-9]* |' submissions/OUTCOMES.md
    awk -F'|' '/^O-[0-9]+ \|/ {print $9}' submissions/OUTCOMES.md | grep -ci 'reproduced and fixed\|valid'

Why 50 and not 130: 50 filings in four months is 12 a month, against 26 in the nine months this register covers. The
rate is the leader's; the volume is ours and it is the smaller half of the change.

### T2 - $1,000 received, by 2027-03-31

Derivation: the estate's own December agreement, `_shared/dec-credit-plan/LANE-RULES.md` line 6, settled 2026-12-03:
"GOAL: USD 1000, submitted by 2026-12-25, triage-accepted by 2026-12-31." That date has 15 days left and we are at $0
with one unpaid acceptance, so the target keeps his number and moves the date to the end of the first quarter. At the
price floors in our own record, $1,000 is 4 accepted Patchstack reports at $250, or 2 accepted Superdrug reports at the
$780 average. No leader publishes a payout figure, so this axis cannot be leader-derived, and I say so rather than
dress a floor as a benchmark.

Check: a row in `submissions/OUTCOMES.md` with a non-zero amount received, and the payment on the programme's own
record.

### T3 - not-a-vulnerability verdicts at or below 23% of answered reports, by 2027-03-31

Derivation: XBOW's 245 of 1,060 = 23.1% (209 informative plus 36 N/A). Today: 7 of 17 = 41.2%, and 8 of 17 = 47.1% if
the duplicate that was also marked Not applicable is counted as one.

Check: the answered rows only, by verdict class.

    awk -F'|' '/^O-[0-9]+ \|/ {print $9}' submissions/OUTCOMES.md | grep -ci 'informative\|not applicable\|not an issue\|out of scope'

Why this and not a duplicate target: our duplicate rate is already at the leaders' level. The gap is the reports that
were never a vulnerability under the programme's rules, and that is a pre-filing check, not a hunting one.

### The three rows this adds to FINISH-LINES

Section 7.4 gives the rows as they land. Each carries the same four columns as every other row, so a missed target is a
red row and not a silence.

---

## 5. Why this was not in the plan: the record's answer

He asked whether it was forgotten. It was not. It was written, then decoupled from everything that reads and everything
that fails, and then its name was taken by a check that cannot fail. Four pieces of the record:

**1. A money target existed, on 2026-12-03.** `_shared/dec-credit-plan/LANE-RULES.md` line 6: "GOAL: USD 1000,
submitted by 2026-12-25, triage-accepted by 2026-12-31. 'Paid' is on the program's calendar, not promised." It is still
there. It is named from `STATE.md` line 159 as a directory, from `_shared/README.md`, and from two provenance files. It
is in no read order and in no gate.

**2. A three-number measure with a deadline existed, on 2026-12-07.** `_shared/MEASURE.md`: "target by 2026-12-14: 30
chains resolved, 3 live leads, 1 accepted", with three counted measures and the sentence that has to be written when it
is bad. It is generated by `scripts/zt_measure.py --write`. Its last write is `b3ed4c45`, 2026-12-07. Today it still
reads "0 accepted over 3 submitted row(s)" against a register of 26 filings. Its gate is `measure`, which
`scripts/gate-loop.py --print` lists as **advisory**, so a measure that stopped measuring is not a refusal.

**3. The external projects were read, on 2026-12-07, as code.** `_knowledge/prior-art/`, nine files, commit `2ba96c67`,
with `SYNTHESIS.md` comparing eight projects at pinned commits for design. Zero outcome numbers, because the question
was what to copy, not what to beat. One external number did exist before tonight: `playbooks/security.md` "The numbers
that decide how we work" carries Coinbase's 4% valid-report share, Elastic's 1,390 reports and Bugcrowd's +334% triage
growth, each with a source and a read date. No column beside them for us.

**4. The word was taken, on 2026-12-08.** `_shared/AGENT-TASKS.md` and its generated `_shared/AGENT-BENCHMARK.md`,
commit `7a7c0daf`, define a benchmark as `landed(glob)`, `rows(path)` or `resolved(glob)`: does the file exist, is the
table populated. It reports 23 of 23 lanes met. AT-23, the small tasks pool, is met on **0 files**. From 8 December,
"benchmark" in this estate meant "the file exists", and there was no file in which "better than XBOW" could be asked.

**What replaced it.** `FINISH-LINES.md`, commit `7c66b7ee`, 2026-12-08: 37 rows, every one binary, done or not done. That
is a good file and it is not this. It answers "is it finished", and the question he asked is "is it worth anything".

**The honest sentence.** Nothing in the estate failed when this was forgotten, because nothing was attached to it. The
target lived in a file outside the read chain, its generator stopped two days later, its gate was advisory, and the
vocabulary was captured by an existence check. That is the defect: not the forgetting, the absence of anything that
would have gone red.

---

## 6. The internal register

Four columns for every component: its goal in one sentence, the result it can prove (the command and the number it
produced), how it is evaluated (what would count as it failing), and its owner. A component with no provable result, or
with no way to fail, is marked **red** rather than described generously.

Read at `c49eb31b` on 2026-12-09 unless a cell says otherwise. An owner is named only where `_knowledge/LANES.md` names
the file; "no LANES row" is a red cell, not a rounding.

### 6.0 The internal half, from the lane that holds the estate

The flow, the chain and the internal numbers are not mine to restate. They are in the estate lane's flow map, "The
internal flow: harness and knowledge, as the tree has it", delivered to the owner on 2026-12-09 at 04:05 EET and read at
`eb4020b0`. It names every link file by file with the command that produces each number. Four of its numbers are
load-bearing here, and two of them are carried in its own words because softening them would lose the point:

- **Harness: 18 of 33 gates have a refusal behind them.** In its words: "A green with no seeded refusal is a green nobody
  has seen go red, so the count of proven gates, not the count of green ones, is the measure of whether the harness
  proves anything." The flow map's reading was 33 gates, 18 proven, 15 unproven. Re-read at `cec54c38` on 2026-12-09,
  `scripts/gate-loop.py --print` lists **43** gates with a proof tag each: **41 proven, 2 unproven**, and it names the
  two (`knowledge-catalogue`, `pushed-ref-clean`). The map was not wrong when it was taken; the loop has grown by ten
  gates since. This file uses today's reading and the rule unchanged.
- **Knowledge: 22 measurements across 5 of 11 classes.** `scripts/knowledge-scoreboard.py --repo .` prints `TOTAL 22`,
  `7 of 54` section-1 cells, `4 of 11` reach-table cells, `75` anchors in the class files. And the finding that matters
  more than the number: that command is run by hand. No gate, workflow or import reaches it, so the number that says the
  knowledge project works is a number nobody is obliged to produce. That is a worse finding than a low number, and it is
  the same defect as section 5: a result with nothing attached to it.
  **Read again on 2026-12-09 after the class-file pass below:** the loop prints 42 gates, not 33, and
  `scripts/knowledge-scoreboard.py --repo . --check` now prints `TOTAL 25` - the six class files gained a `Tested against`
  column and three of them a measurement, taking the count from 22 to 25 across eight classes. `knowledge-measure` is a
  blocking gate in the loop now, so "run by hand" describes the flow map's date and not this tree. The 22 above is kept
  as the flow map's figure, which is what section 6.0 quotes.
- **The chain: 11 of 11 links pass, nothing held back.** Re-run for this close-out at 2026-12-09T06:50:33Z on `cec54c38`
  (`_shared/HARNESS-STATE.md`, run `20261209T065033Z`), with `fetch` attempted under the cloudinary scope. The runs this
  bullet quoted before (`20261209T015940Z`, `20261209T015225Z`) measured nine links and held `fetch` back. That is what
  changed today, and the tenth link's evidence is `_shared/harness-evidence/20261209T065033Z-fetch.log`.
- **Four links declare no artefacts.** `queue`, `hunt`, `report` and `dupe` declare none in
  `_shared/harness-links.json`, so the runner judges them on exit code alone, and its own rule ("a link that exits zero
  and produces nothing is red") does not reach them.

Its four gaps, in its numbering, and they are the honest answer to what feeds what: **7.1 the radar has no producer**
(`_shared/recon-board/` is hand-kept; no script writes it); **7.4 `knowledge-sync` is a consumer with no producer**
(`Tawffik/hunt-method-layer` returned 404 on 2026-12-09, so the gate prints `NOT MEASURABLE`); **7.5 two parts produce
the same claim and disagree** (`_shared/HARNESS-MAP.md` says 16 proven, the loop says 18, so a reader who takes the map
under-counts the harness by two); **7.6 six scripts, one queue file** (`submissions/_QUEUE.md` is named by `ahead.py`,
`run_register.py`, `zt_evidence.py`, `zt_review.py`, `zt_triage.py` and `zt_selftest.py`, and nothing says which owns
it).

**Where my register and that map disagree, I am not picking one.** Two cases, both stated:

1. **The radar.** The map says the radar layer has no producer at all. My register records AT-14's result as
   `radar/BOARD.md` checked CLEAN against `radar/pool.csv` at 3,097 rows. Both are true of different files: the board is
   generated and checked, `_shared/recon-board/` is hand-kept. The layer he named first still has no producer, and the
   checked board is not it.
2. **The gate count.** The map counts 18 proven of 33. My own derivation from `scripts/zt_selftest.py`'s "20 of 20
   planted" gave a lower bound of 13 unproven, which is weaker, not contradictory: the 20 seeded cases do not map one to
   one onto the 33 gates, because `gate-capture` sits outside the loop and `state-now` carries two cases. **The map's
   count is the better one and this file uses it: 18 proven, 15 unproven.**

### 6.1 The gates

`scripts/gate-loop.py --print` lists **33** gates at this revision: 30 pass, 2 fail, 1 not measured.

| Gate | Goal | Result it can prove (command, number) | How it is evaluated | Owner |
| --- | --- | --- | --- | --- |
| start-here | every tracked markdown file is described by the generated index | `scripts/gen_start_here.py --check` → CLEAN | seeded case: "a tracked markdown file the index does not describe" | AT-03 harness gate |
| index-lint | every row in the entry tables has a state, a next action, a move, evidence and a money cell | `scripts/index_lint.py` → CLEAN, 207 rows, 7 tables | seeded case: "a row whose state is not one of the six" | AT-03 harness gate |
| map-ids | every id a map cites exists as a row | `scripts/check-map-ids.py` → pass | seeded case: "a map line citing an id no row defines (G99)" | no LANES row **red** |
| rules-index | every rule heading has an index line | `scripts/rules_index.py` → pass | seeded case: "a rule heading with no index line" | AT-03 harness gate |
| knowledge-anchors | every anchor's fragment is in its capture | `scripts/knowledge-lint.py --report` → rows 206, anchors 260, resolving 212, 0 failures | seeded case: "an anchor whose fragment is not in its capture" | AT-03 harness gate |
| finding-cite | a new finding cites a knowledge row | `scripts/finding-cite.py` → findings 9, citing 0, grandfathered 9, refused 0 | refuses a finding with no citation; every finding today is grandfathered, so the refusal has never fired on real work | no LANES row **red** |
| knowledge-join | a lifecycle claim matches the row it cites | `scripts/knowledge-join-gate.py` → CLEAN, 64 rows, 31 claims | a claim that disagrees with its row | no LANES row **red** |
| knowledge-sync | the mirror matches the repository | `scripts/knowledge-sync-check.py` → **not-measured** | cannot read the mirror from here (no checkout, no token); `d62ad1c3` records this rather than a pass | AT-02 lifecycle |
| agent-table | every lane row names a live agent and a benchmark it meets | `scripts/agent-table.py` → 23 rows, 23 measured, 0 refused, 0 alarms | seeded case: "a lane row naming an agent the registry does not carry" | AT-02 lifecycle |
| state-now | the state page's stamp is not behind the commit that carries it | `scripts/state-now-gate.py` → pass | seeded case: "the stamp left two hours behind the commit" | AT-02 lifecycle |
| queue-ahead | no lane holds two ready rows | `scripts/gate-loop.py` → pass | seeded case: "two ready rows in the lane that already holds one" | no LANES row **red** |
| gate-modes | no gate runs in the mode that exits 0 whatever it finds | `scripts/gate-modes.py` → pass | seeded case: "a gate back in --report, the mode that exits 0 whatever it finds" | no LANES row **red** |
| conflict-scan | no committed conflict marker | `scripts/conflict_scan.py` → pass | seeded case: "a committed conflict marker" | no LANES row **red** |
| sha-cite | a patch note that cites a hash names its repository | `scripts/gate-loop.py` → pass | seeded case: "a patch note that cites a hash and names no repository" | no LANES row **red** |
| corpus-guard | the scenario corpus indexes what it claims | `scripts/gate-loop.py` → **fail**, advisory since 2026-12-09T02:28:07 | the loop prints `[UNPROVEN: no seeded case for this check]`; nothing has been seen to refuse it | no LANES row **red** |
| scope-gate | a scope page carries every field a fetch needs | `scripts/gate-loop.py` → **fail**, advisory since 2026-12-09T02:28:07 | refuses a scope page missing `authorisation_reference`: google-vrp, hookdeck, mcp-use, wordpress-plugins. Advisory, so it blocks nothing | no LANES row **red** |
| scope-selftest, scope-gate-selftest | the scope gates refuse what they should | `scripts/gate-loop.py` → pass | `[UNPROVEN: no seeded case for this check]` on the selftest itself | no LANES row **red** |
| secret-scan, clock-free, table-fragment, run-register, attempt-gate, harness-map, harness-run, one-entry, bind, evidence-header, lane-register-join, bounty-cadence, measure, harness-scope, ingest-fresh | named by the loop, each passing | state only: the loop prints a verdict, not a count | **unread**: I did not read these fifteen gates' own output in this pass, and `scripts/zt_selftest.py` plants cases for 20 gates in total, so which of these fifteen carry a seeded case is unread | no LANES row for all but the harness ones **red** |

**The number worth keeping from this table.** 18 of the 33 gates have a refusal behind them, in the estate lane's count
at `eb4020b0` (section 6.0). My own derivation from `scripts/zt_selftest.py` ("seeded defects refused: 20 of 20 planted;
uncovered gates: 0", read at `63589f78`) put the unproven floor at 13, which is a weaker bound on the same fact and is
superseded by the direct count. His rule is that a check nobody has seen refuse is not a check, and by that rule **15 of
the 33 are not yet checks**.

**One reconciliation worth keeping, because I first read it as a contradiction and it is not.** `knowledge-lint` reports
0 failures with anchors 260 and resolving 212, and `FINISH-LINES.md` names "48: the anchors that do not resolve" as what
is left. `scripts/knowledge-counts.py` reconciles it: 212 + 48 = 260, and the 48 are anchors declared `[A: none]`, which
is a declared state and not a failure. The gate is right. The `FINISH-LINES` cell is stale: it quotes "rows 188, anchors
213, 165 resolving", two re-cuts behind the gate's 206 and 260 (section 7.8).

**One reconciliation worth keeping, because I first read it as a contradiction and it is not.** `knowledge-lint` reports
0 failures with anchors 260 and resolving 212, and `FINISH-LINES.md` names "48: the anchors that do not resolve" as what
is left. `scripts/knowledge-counts.py` reconciles it: 212 + 48 = 260, and the 48 are anchors declared `[A: none]`, which
is a declared state and not a failure. The gate is right. The `FINISH-LINES` cell is stale: it quotes "rows 188, anchors
213, 165 resolving", two re-cuts behind the gate's 206 and 260 (section 7.8).

**One live failure at the tip, and it is the deferred grading question.**
`scripts/knowledge-wiring.py` reports `failures: 1`: "`_knowledge/README.md` says class F/D/P ('32', '26', '8'); the
cells say (33, 26, 7)". The F/D/P question he deferred on 02:39 is now a gate failure, one row off in two directions.

### 6.2 The lanes

23 rows, `_shared/AGENT-TASKS.md`, measured by `scripts/agent-table.py`. Every one is met, which is the problem: the
metric cannot fail. The table gives each lane's declared benchmark, the number it produced, and what the metric would
count as failing.

| Lane | Goal | Result it can prove | How it is evaluated | Owner |
| --- | --- | --- | --- | --- |
| AT-01 Owner directives | his instructions land as a dated record every lane reads first | 2 files matching `_shared/OWNER-WORDS-*.md` | existence only; a wrong quote is not caught **red** | main |
| AT-02 Lifecycle and push | land every lane's output and keep the registry true | 47 table rows in `_knowledge/LANES.md` | row count, not truth: a wrong row counts the same as a right one **red** | lifecycle lane |
| AT-03 Harness gate | the chain runs locally and refuses a link that produced nothing | 1 file matching `_shared/HARNESS-STATE.json` | existence only: a stale state file counts as a run **red** | harness lane |
| AT-04 Stack library | one primitives file per stack, with provenance | 11 files matching `_knowledge/**/PRIMITIVES.md` | existence only | stack lane |
| AT-05 Class axis | the class rows and the per-target map | 1 file matching `_knowledge/classes/MAP-*.md` | existence only; 8 rows still rest on a mirror | class axis lane |
| AT-06 Class knowledge | the nine class files, their index and the measure page | 11 files matching `_knowledge/classes/knowledge/*.md` | existence only | class knowledge lane |
| AT-07 Scenario corpus | what a bug looks like once you are on a target | 4 files matching `_knowledge/scenarios/*.md`, plus a recorded index run | existence, plus one recorded run | small tasks pool |
| AT-08 From finding to paid | the money path produces results | 8 files matching `_knowledge/economics/*.md` | existence only, on the one lane whose result is money **red** | small tasks pool |
| AT-09 Knowledge quality audit | the audit and the patches it needs | 3 files matching `_knowledge/AUDIT/*.md` | existence only | measurement agent |
| AT-10 Chain runner | a proven finding becomes a filed-ready package | 30 table rows in `submissions/_QUEUE.md` | the queue's rows, not this lane's output, and shared with AT-17 **red** | chain runner |
| AT-11 System map | which service talks to which | 1 file matching `programmes/superdrug/SYSTEM-MAP.md` | existence only | system map lane |
| AT-12 Superdrug target lock | one target held to depth | 1 file matching `_knowledge/targets/superdrug/MEASUREMENTS.md` | existence only; the row has no live agent | dormant **red** |
| AT-13 Method and target pipeline | the stage a target is in | 5 files matching `_knowledge/targets/**/PIPELINE.md` | existence only; the row says its agent was deleted | **no owner** **red** |
| AT-14 Radar board | the ranked board of what to hunt next | 1 file matching `radar/BOARD.md`, plus `radar_board.py --check` CLEAN on 3,097 rows | a board that disagrees with `radar/pool.csv` | radar lane |
| AT-15 Okx lane | the OKX programme | 24 files under `programmes/okx/` | existence only; the target closed dead on OK-EX-23 | dormant **red** |
| AT-16 Programme watch lane | a programme's scope stays current | 70 files under `programmes/aiven/` | existence only | watch lane |
| AT-17 Superdrug fixture lane | the F1 to F14 and F17 candidate rows | 30 table rows in `submissions/_QUEUE.md` | the same number as AT-10 **red** | **no owner** **red** |
| AT-18 Entry files | the entry point a fresh agent reads first | 1 file matching `AGENTS.md` | existence only | lifecycle lane |
| AT-19 Superdrug evidence pack | the app order pack | 19 files under `programmes/superdrug/03-evidence/` | existence only; dormant at his paid-order fixture | lifecycle lane **red** |
| AT-20 Daily attempts | one host a day, worked against the class library | 23 files matching `programmes/*/attempts/*.md` | existence only: an attempt that found nothing counts the same as one that found something **red** | daily attempts lane |
| AT-21 Shopify candidate lane | the admin-authz attempt held open | 1 file matching `programmes/shopify/attempts/*.md` | existence only | shopify lane |
| AT-22 Chat memory keeper | the file the user-facing chat reads | 8 files matching `_shared/VOICE-NOTES-*.md` | **the wrong artifact**: the lane exists to keep `chat-memory/STATE-NOW.md` in another repository, and its benchmark counts voice notes **red** | chat memory lane |
| AT-23 Small tasks pool | the small work that never becomes a project | **0 files** matching `_shared/SMALL-TASKS-*.md` | met on zero output: the clearest proof the metric cannot fail **red** | small tasks pool |

**The count that matters:** 23 of 23 met, of which 1 is met on zero files, 1 measures the wrong artifact, 2 share one
number, 2 have no live owner, and 0 measure a filed report or a dollar. The lane table is a coverage table. It should
be renamed, and section 7 says so.

### 6.3 The major files

| File | Goal | Result it can prove | How it is evaluated | Owner |
| --- | --- | --- | --- | --- |
| `submissions/OUTCOMES.md` | every submission and its verdict in one register | `grep -c '^O-[0-9]* |'` → 26 rows | nothing: no gate in `scripts/gate-loop.py --print` reads it, so a missing submission is not caught **red** | no LANES row **red** |
| `FINISH-LINES.md` | one checkable finish line per open project | 37 rows | no gate reads it; a row whose number contradicts the tree survives (the "213 of 213" row) **red** | AT-02 lifecycle |
| `_shared/MEASURE.md` | the three numbers, with a 14 December target | generated, last write `b3ed4c45` on 2026-12-07: "0 accepted over 3 submitted" | its gate `measure` is advisory, and the number is two days stale against 26 filings **red** | no LANES row **red** |
| `_shared/AGENT-BENCHMARK.md` | a result number per lane | 23 of 23 met | nothing: it cannot fail (AT-23 is met on 0 files) **red** | AT-02 lifecycle |
| `_shared/HARNESS-STATE.md` | where the chain stopped | run `20261209T065033Z` on `cec54c38`: 11 of 11 links pass, `fetch` attempted under a named scope | a link that produces nothing; `harness-run` is in the loop, and the held link is named rather than hidden | AT-03 harness gate |
| `_knowledge/classes/knowledge/INDEX.md` | the class library index | `knowledge-wiring`: class files 12, failures 1 | the wiring check, which fails today on the F/D/P counts | AT-06 class knowledge |
| `_knowledge/LANES.md` | who writes which file | 47 rows | `agent-table` counts rows, not truth | AT-02 lifecycle |
| `programmes/_INDEX.md` | every target, project and open decision with state | `index_lint`: CLEAN, 207 rows in 7 tables | a row without a state, next action, move, evidence or money cell | no LANES row **red** |
| `AGENTS.md` | the entry point a fresh agent reads first | 11 read-order steps, 5 entry points (`knowledge-wiring`) | `start-here` describes it; nothing checks that the order is followed | AT-02 lifecycle |
| `STATE-NOW.md` | one screen: what is filed, what is dead, what is running | 70 lines, stamp checked by `state-now-gate` | a stamp behind its commit; it carries no accepted or paid number at all **red** for this question | AT-02 lifecycle |
| `_shared/CHECKS.jsonl` + `CLAIMS.md` | every claim has a check that records what it returned | `scripts/claim_check.py render` at `c49eb31b`: 6 claims, 4 verified, 2 unverified | the table names which of the five rules failed: `claim-knowledge-counts` is unverified because "the command changed since the last run", and `claim-scheduler` because its stamp is 1.9h old against a 1h cadence. Both are reported, not hidden | AT-02 lifecycle |
| `scripts/knowledge-scoreboard.py` | the per-class numbers in `_knowledge/classes/knowledge/MEASURE.md` | `python3 scripts/knowledge-scoreboard.py --repo .` → `TOTAL 22`, `7 of 54` section-1 cells, `4 of 11` reach-table cells, 75 anchors | **nothing**: run by hand, no gate, workflow or import reaches it, so no number it prints can go red **red** | AT-06 class knowledge |
| `_shared/CAPABILITIES.md` | what we can do, what it costs, where it loses | tool rows with licence and read date | nothing: no gate, and its cost column has no spend record behind it **red** | no LANES row **red** |

### 6.4 The standing agents

The 23 lane agents in section 6.2, of which 2 rows have no live agent (AT-13, AT-17), 3 are dormant (AT-12, AT-15,
AT-19), and 2 lanes share one agent (AT-07 and AT-08 both `agent-01M9B8TKAJNZMYD37EG2QK4A6X`). Every one of them is
measured by file existence. There is no agent in this estate whose benchmark is a filed report, a dollar, or a
competitor's number, and that is the structural version of the gap in section 3.

---

## 7. The overlap check

Both paths, and which one should go. I have not been polite about this.

**7.1 The same verdicts in three files.** `submissions/OUTCOMES.md` (ids `O-01` to `O-26`),
`_knowledge/economics/LEDGER-2026-12-08.md` (ids `S-016` to `S-025`, plus `Z-01` and `Z-02`),
`_shared/FILING-RECORD-2026-12-06.md` (the same `S-` ids). The same 17 verdicts, in three files, under two id schemes,
which is why the duplication survived review. **Keep `OUTCOMES.md`** as the register. `LEDGER` keeps only the class and
money analysis and cites `O-` ids. `FILING-RECORD` becomes a pointer to `OUTCOMES.md` and keeps nothing of its own.

**7.2 One number, two lanes.** AT-10 Chain runner and AT-17 Superdrug fixture lane both benchmark
`rows(path=submissions/_QUEUE.md) target=1`, and both report 30. Neither number measures either lane. **AT-17's benchmark
goes**: the fixture lane's output is its candidate rows, not the queue. AT-10 keeps the queue and should count rows it
authored, which no current metric can express.

**7.3 One agent, two lanes.** AT-07 Scenario corpus and AT-08 From finding to paid are both staffed to
`agent-01M9B8TKAJNZMYD37EG2QK4A6X`, the small tasks pool, and `_knowledge/LANES.md` says of AT-08 in its own words that
"it needs its own owner". **The shared staffing goes.** AT-08 is the money lane; it cannot be a side task of the pool
that also holds the scenario corpus.

**7.4 One agent, three lanes, one deletion.** AT-05 Class axis, AT-09 Knowledge quality audit and AT-13 Method and
target pipeline all name `agent-01M9B79Z3HM90N23HW4F5MJYD5`, and AT-13's own row records that this agent "was deleted -
it lost its checkout and then could not read the repository at all". **AT-13 goes to the lifecycle lane**, which already
owns the registry and the state files. AT-09 stays with the measurement agent if it is live, and if it is not, it goes
to the same place.

**7.5 Four files claiming to be the state.** `STATE.md` (187 lines, the cross-programme brain), `STATE-NOW.md` (70
lines, read first), `ESTATE.md` (136 lines, "one page, the whole house"), `ESTATE-REGISTER.md` (213 lines, every data
asset and instruction file). `ESTATE.md` is the one that goes: it duplicates `ESTATE-REGISTER.md`'s inventory and
`STATE.md`'s map, and it is in no read order, so nothing reads it and nothing would notice its removal.

**7.6 Two knowledge measurement documents.** `_knowledge/AUDIT/QUALITY-AUDIT.md` (30,231 bytes) and
`_knowledge/AUDIT/MEASUREMENT-2026-12-09-knowledge-base.md` (377 lines, landed in `d62ad1c3`), plus
`_knowledge/classes/knowledge/MEASURE.md` as the class lane's per-class page. **`QUALITY-AUDIT.md` goes**, superseded:
the measurement document reads the same rows with the same gates and names what it could not read.

**7.7 Two files with "benchmark" in the name.** `_shared/AGENT-BENCHMARK.md` (lane existence) and this file (results
against outsiders). They measure different things and the shared word is the hazard: a reader who opens the wrong one
learns that 23 of 23 lanes are met. **`AGENT-BENCHMARK.md` is renamed `LANE-COVERAGE.md`**, and the generator's title
with it. It is a coverage table and it should say so.

**7.8 One figure in two places, and one of them is stale.** `FINISH-LINES.md` row "Class knowledge - the anchors" says
"the knowledge gate reads 213 of 213" and, in its status cell, "rows 188, anchors 213, 165 resolving". At `c49eb31b`
`scripts/knowledge-lint.py --report` reads rows 206, anchors 260, resolving 212, 0 failures, and
`scripts/knowledge-counts.py` reconciles the remainder as 48 declared `[A: none]`. **The FINISH-LINES cell goes**,
replaced by the gate's own output on the day it is written. The tree wins, and here it wins on staleness rather than on
substance: the 48 are declared, not broken.

**7.9 My own collision, tonight.** Patch `2026-12-09-knowledge-measurement-and-counts` (landed as part of `d62ad1c3`)
wrote `_knowledge/classes/knowledge/MEASURE.md` in four places and `_knowledge/classes/MAP-superdrug.md` in four places.
`_knowledge/LANES.md` gives the measure page to AT-06 Class knowledge and the per-target map to the class axis lane.
That is the same shape as the collision `_knowledge/LANES.md` records from 2026-12-07 on `PRIMITIVES.md`, and I am the
second agent in it. **The fix is not the patch**: it is a LANES row naming the benchmark lane as the writer of those
eight cells, or the cells re-routed to AT-06 as a patch. I am reporting it rather than leaving it to be discovered.

**7.10 One figure, two producers, and they disagree.** `_shared/HARNESS-MAP.md` says 16 gates have a seeded refusal;
`scripts/gate-loop.py --print` says 18. The estate lane traced it to code: the loop maps a gate to its selftest case
through `SELFTEST_ALIAS` and marks a gate proven when its own argv carries `--prove`, and `scripts/harness-map.py`
implements neither. **The map's column goes** or it is generated from the loop's tags; until then a reader who takes
`HARNESS-MAP.md` as the record under-counts the harness by two gates.

**7.11 One queue file, six scripts, no owner.** `submissions/_QUEUE.md` is named by `ahead.py`, `run_register.py`,
`zt_evidence.py`, `zt_review.py`, `zt_triage.py` and `zt_selftest.py`. Two of them write it (AT-10's runner and the join
link), four read it, and no LANES row names it. **Ownership goes to one lane**, the chain runner, with the other five as
readers; a row written by one script and judged by another is how a queue row and a submitted record became the same
finding twice (STATE-NOW, 2026-12-09 01:40, the MM-2 dedupe).

---

## 8. What this file changes

- **This document** at `_knowledge/AUDIT/BENCHMARK-2026-12-09.md`, beside the other measurement documents. It is the
external comparison, the targets and the register. The flow is the estate lane's map (section 6.0), and this file points
at it rather than copying it.
- **Four rows in `FINISH-LINES.md`**, with the same four columns as every other row: the benchmark itself, T1, T2 and
  T3. A missed target is then a red row with a date on it, not a silence, which is the structural half of his answer.
- **Nothing else.** No gate is added, no lane is renamed, no file is deleted. Every deletion and rename in section 7 is
  a recommendation for the owner of the file, not a change in this patch.

---

## 9. The edge: whether any work cites the knowledge base

**The question.** He asked at 82417707 why we build all this if it serves the bounty. The short answer offered was that
seven lanes produce a bounty outcome, ten build infrastructure, and none of the seven reads from any of the ten. This
section measures one edge, the one that can be counted: does the work cite the knowledge base.

**The count, at `cdb8d3a3`.** Method: every `.md` under `programmes/*/attempts/`, `programmes/*/findings/`,
`programmes/*/reports/`, `submissions/` and `writeups/`. A file cites a knowledge row if it carries a `primitive:`
header, a `_knowledge/` path, an `[A: ...]` anchor, or a class-file row id (`IDOR-5`, `C52` and the like).

| Group | Files | Cite the knowledge base | Cite nothing |
| --- | --- | --- | --- |
| attempts | 23 | 23 | 0 |
| findings | 89 | 1 | 88 |
| reports | 41 | 3 | 38 |
| submissions | 13 | 2 | 11 |
| writeups | 1 | 0 | 1 |
| **Total** | **167** | **29 (17.4%)** | **138** |

Of the 29, 23 name a row id, and every one of those is an attempt header. The other six name a `_knowledge/` path
without a row: `_knowledge/METHOD.md` in a dupecheck, `_knowledge/LANES.md` in the queue's column rule,
`_knowledge/classes/knowledge/INDEX.md` in `OUTCOMES.md`'s naming rule, `PRIMITIVES.md` in a file list, and the three
citation-audit documents below. So **0 of the 130 finding and report statements name a row**, and the table above is
generous to them on purpose: the test asks whether the file reaches into the knowledge base at all, not whether the row
it names is apt.

The count is a script now, not a hand reading: `python3 scripts/edge-count.py --repo .` prints this table, and the
second reading below was produced by the same code.

**The five most recent attempts**, by last commit.

| Attempt | Committed | Row it cites |
| --- | --- | --- |
| `programmes/mattermost/attempts/2026-12-09-lab-four-families.md` | 2026-12-09 01:57 | `IDOR-5` in `_knowledge/classes/knowledge/IDOR-ADMIN.md` |
| `programmes/shopify/attempts/2026-12-08-admin-authz-and-sidekick.md` | 2026-12-09 01:43 | `C62` |
| `programmes/hubstaff/attempts/2026-12-09-job-object-depth.md` | 2026-12-09 00:57 | `C41` |
| `programmes/mattermost/attempts/2026-12-09-writes.md` | 2026-12-09 00:40 | `C21` |
| `programmes/mattermost/attempts/2026-12-09-object-reads.md` | 2026-12-09 00:40 | `C52` |

Five of five cite. All 23 attempt files carry a `primitive:` header because `scripts/zt_bind.py` refuses one that does
not, so the attempt layer is bound by a gate and not by habit.

**The number, once, plainly.** 23 of 167 files cite a knowledge row, and all 23 are attempt headers. 0 of the 130
finding and report files cite one. The edge exists and it stops at the top of the funnel: 100% where the hunting happens,
0% in the files a programme reads and the files that would earn money. The gate that would enforce the second half has
never fired: `scripts/finding-cite.py` reports `findings 9 citing 0 grandfathered 9 refused 0`.

**One row that existed and was not used, with both paths.**

- The file: `programmes/mattermost/reports/finding-2-private-run-read/candidate-workspace/CANDIDATE.md`, last committed
  2026-12-09 (`75006b0c`), with no citation of any kind in it.
- The row: `_knowledge/mattermost/PRIMITIVES.md` line 54, row 85, "An object reached by id where the membership check is
  on the wrong container", added 2026-12-07 (`572bc2ed`), two days before that file was last rewritten.
- That the row supports this finding is not my judgement. `programmes/mattermost/reports/CITE-MAP-findings-1-to-3-2026-12-09.md`
  line 44, written today by the lane that owns the reports, says: "The row that supports it:
  `_knowledge/mattermost/PRIMITIVES.md`, row 85, line 54 of that file."

**And that row could not have been cited even if someone had tried.** The same CITE-MAP records that `mattermost row 85`,
`mattermost-85` and `row 86 of the mattermost library` produce no citation at all, because `scripts/finding-cite.py`
keeps only rows whose first cell is `C<n>`. A stack-library row numbered 85 is outside the citation space by
construction, so the edge is missing twice: nobody cites, and for stack rows the format would not accept a citation if
they did.

### 9.1 The fix, and the second reading

Three changes, in the order he asked for them. None of them retro-fits a citation.

**1. The citation space is wider.** `scripts/finding-cite.py` now accepts three namespaces, all read through
`scripts/zt_bind.py` so the binder and the gate cannot disagree about which ids exist: a `C<n>` row, a class row id such
as `IDOR-5`, and a stack row named as `mattermost row 85`, `mattermost-85`, `row 86 of the mattermost library`, or the
file path with `row 85` beside it. `scripts/zt_bind.py` gains `stack_rows()` for the third. On this tree the widening
resolves real citations that were invisible before: `CITE-MAP-mattermost-nine-2026-12-09.md` cites `mattermost-85` and
`MA-3`, and neither was counted at the first reading.

**2. The finding layer refuses a new finding with no citation.** The gate now covers all 130 markdown files under
`programmes/*/findings/` and `programmes/*/reports/`, not the nine `REPORT.md` and `FINDING-BOOK-*.md` files it covered
before, and it runs with `--strict` in `scripts/gate-loop.py`. The 127 that name no row are listed by path in
`scripts/finding_cite_allow.txt` with a reason, and that list is **closed**: its header carries `# entries: 127`, the gate
refuses if the list holds more, and the only edit it accepts is removing a line when a file gains a real citation. A
grandfather list that can grow silently is the same defect as the number being zero.

The gate refuses on the absence of a citation and never on its quality. Whether a citation is apt is a reading task, and
a gate that tries it will be wrong often enough to be ignored.

**3. The second reading, same code, after the gate.**

| Group | Files | Cite the knowledge base | Cite nothing |
| --- | --- | --- | --- |
| attempts | 23 | 23 | 0 |
| findings | 89 | 1 | 88 |
| reports | 41 | 3 | 38 |
| submissions | 13 | 2 | 11 |
| writeups | 1 | 0 | 1 |
| **Total** | **167** | **29 (17.4%)** | **138** |

Identical, and it has to be: the gate stops new debt and pays none of the old. **The count will not move until a finding
is written after the gate landed, so an unchanged number before then is the expected state and not a failure.** What
changes from here is the count of new findings that cite, and the only way that number moves is a finding written after
this lands. The gate's own line at this
revision is `finding-cite/1  findings 130  citing 3  grandfathered 127  refused 0`.

**What this section still does not do.** It proposes no taxonomy, and it adds no citation to any existing file.

---

## Sources, with the date each was read (2026-12-09)

| Source | URL | What was read from it |
| --- | --- | --- |
| XBOW, "how XBOW did it", 2025-06-24 | https://xbow.com/blog/top-1-how-xbow-did-it | 1,060 submitted, 130 resolved, 303 triaged, 208 duplicates, 209 informative, 36 N/A, 33 new, 125 pending, the 90-day severity split, #1 US June 2025, human review before submission |
| XBOW, "we ran 1,060 autonomous attacks", 2026-03-02 | https://xbow.com/blog/we-ran-1060-autonomous-attacks | the same programme reported after the leaderboard run |
| XBOW, "on HackerOne, what's next", 2025-08-18 | https://xbow.com/blog/xbow-on-hackerone-whats-next | stepped off the leaderboard; #1 globally for Q2 2025 (claim) |
| XBOW validation benchmarks | https://github.com/xbow-engineering/validation-benchmarks | 104 challenges, released 2024, now declared saturated and retired by its authors |
| FireCompass, "AI pentesting, HackerOne top 3", 2026-07-28 | https://firecompass.com/blog-ai-penetration-testing-hackerone-top-3/ | 150 and 205 reports, the full verdict breakdown, 12.7% accepted, 51.3% genuine, ~$5,000/month compute, the 18 June 2026 leaderboard screenshot |
| FireCompass vs XBOW, 2026-10-07 | https://firecompass.com/firecompass-vs-xbow/ | the claim "104 of 104, under 2% false positives" (claim, not a measurement) |
| Strix | https://github.com/usestrix/strix | exists; autonomous pentest agents; no outcomes |
| Xalgorix | https://github.com/xalgorix/xalgorix | exists; 22-phase agent with a verifier; no outcomes |
| ARTEMIS | https://github.com/Stanford-Trinity/ARTEMIS | exists; Stanford Trinity agent; no outcomes |
| Claude-BugHunter | https://github.com/elementalsouls/Claude-BugHunter | exists; skills and validation gates; no outcomes |
| Agentic-Bug-Hunter | https://github.com/awarexone/Agentic-Bug-Hunter | exists; autonomous loop; no outcomes |
| Decepticon | https://github.com/BitterSecurity/Decepticon | exists; XBEN 102/104 (98.08%); no bounty outcomes |
| BBOT | https://github.com/blacklanternsecurity/bbot | exists; recon framework; no outcomes |
| reconFTW | https://github.com/six2dez/reconftw | exists; recon automation; no outcomes |
| Third-party reading of XBOW's numbers, 2026-10-22 | https://aitechmodel.com/ai-penetration-testing-xbow-hackerone/ | corroborates the 1,060 and 130 figures |
| TechRepublic, 2025-06-27 | https://www.techrepublic.com/article/news-ai-xbow-tops-hackerone-us-leaderboad/ | corroborates the June 2025 leaderboard position |

Repository paths used, all at `c49eb31b` unless a cell says otherwise: `submissions/OUTCOMES.md`,
`submissions/_SUBMITTED.md`, `submissions/_QUEUE.md`, `FINISH-LINES.md`, `STATE-NOW.md`, `STATE.md`, `ESTATE.md`,
`ESTATE-REGISTER.md`, `AGENTS.md`, `_shared/MEASURE.md`, `_shared/AGENT-TASKS.md`, `_shared/AGENT-BENCHMARK.md`,
`_shared/HARNESS-STATE.md`, `_shared/CHECKS.jsonl`, `_shared/CAPABILITIES.md`, `_shared/dec-credit-plan/LANE-RULES.md`,
`_shared/dec-credit-plan/PLAN.md`, `_knowledge/LANES.md`, `_knowledge/README.md`, `_knowledge/economics/EFFORT.md`,
`_knowledge/economics/LEDGER-2026-12-08.md`, `_knowledge/prior-art/SYNTHESIS.md`, `_knowledge/AUDIT/`,
`_knowledge/classes/knowledge/`, `programmes/_INDEX.md`, `playbooks/security.md`, and the scripts named in section 6.1.
