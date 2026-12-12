# SYNTHESIS: what eight harnesses agree on, where they disagree, and the five changes we make

**Written 2026-12-07.** Eight projects read at the commits named in each file, all cloned and read as code, not from their READMEs. This file is the deliverable; the eight files beside it are the evidence.

| Project | Repo | Commit | Read for |
| --- | --- | --- | --- |
| ARTEMIS | https://github.com/Stanford-Trinity/ARTEMIS | `f309242` | long-session management, verifier to planner feedback |
| Strix | https://github.com/usestrix/strix | `a515620` | evidence ids, coverage vocabulary, revision discipline |
| Claude-BugHunter | https://github.com/elementalsouls/Claude-BugHunter | `82f1306` | closure gate, FP suite, leak-proof metrics |
| Agentic-Bug-Hunter | https://github.com/awarexone/Agentic-Bug-Hunter | `82f4512` | per-class oracles, two-state findings, schema checks |
| BBOT | https://github.com/blacklanternsecurity/bbot | `806554d` | event graph, scope distance, per-source dedup |
| reconftw | https://github.com/six2dez/reconftw | `3925211` | new-since-last-run sets, incremental skip |
| Xalgorix | https://github.com/xalgorix/xalgorix | `6f6f334` | hypothesis ledger, dedup key, claim-versus-proof |
| Decepticon | https://github.com/BitterSecurity/Decepticon | `69fd2b0` | rules of engagement as an enforced object |

Two projects earned a place that he did not name. **Xalgorix** because it is the only one of the eight that computes a duplicate key and checks a severity claim against the proof, which are the two places where our record still relies on a tester remembering. **Decepticon** because it is the only one that turns scope into an object with an authorisation reference and one writer, which is the hole `TRIAGE.md` describes (2,431 assets fetched, 223 in scope, no asset record to join against).

## 1. Where they agree

1. **A candidate and a confirmed finding are different records.** Strix keeps a report state with revisions and a class it cannot change; Xalgorix keeps a hypothesis with a status and a confidence; Agentic-Bug-Hunter has exactly two states, `scanner_hit` and `validated_finding`, and only an oracle moves a record between them; Claude-BugHunter separates `add_candidate` from `confirm`. Five of the eight do this. We do not: our findings carry a status word in a table.
2. **Verification has to be mechanical, and specific to the class.** Agentic-Bug-Hunter writes one verifier per class and will not call an XSS confirmed unless a canary fires in a real browser; Xalgorix refuses a severity the proof does not support; Strix rejects evidence ids the proxy does not know. The one project whose verifier is a prompt rather than a check, Decepticon, is the exception that shows the rule.
3. **The negative space is an artifact, not an absence.** Strix's coverage ledger, Claude-BugHunter's `closure.py` and Xalgorix's coverage checkpoint all answer "what was looked at and how it closed". This is the same object as our `LEDGER.json`, and all three treat it as a gate rather than a report.
4. **Duplicates are keys, not judgement calls.** Xalgorix templates the endpoint and declares which classes are target-wide; BBOT hashes per emitting module so two tools can legitimately report one host; Claude-BugHunter's worklist key is `(url, parameter, class)`. The only LLM-judge dedup in the set, Strix, is judging a much easier question than ours (its own reports against its own reports).
5. **Scope has to be checked where the request is made.** Decepticon materialises a validated RoE and enforces it from both entry points; BBOT carries `scope_distance` on every event and runs `abort_if` in one egress module. The two that treat scope as a prompt or a string list, Strix (`scope.jinja`) and reconftw (a domain file), are the two where an out-of-scope request is a matter of discipline.

## 2. Where they disagree

- **How the next test is chosen.** Xalgorix runs a fixed 22-phase pipeline; Decepticon runs named agents on a LangGraph; ARTEMIS routes each task to a specialist by an LLM call; Claude-BugHunter enumerates a `(url, param, class)` worklist and marks each item. The first three choose by structure, the fourth chooses by enumeration. For us the worklist wins, because our problem is not knowing where to start: it is that the grid is 96% to 100% empty on every programme that has one.
- **How many agents.** Strix, ARTEMIS and Decepticon all answer "many, coordinated". Claude-BugHunter answers "one, with a worklist". With two accounts, no paid finding and one human deciding, more agents add unverified claims, which is the exact failure the estate has been correcting.
- **Dedup by model or by key.** Strix asks an LLM whether two reports share a root cause. Xalgorix computes a key. A model can see wording a key cannot, and it cannot see the programme's known-issues page, its hall of fame, or a published writeup, which is where our duplicates actually live.
- **Whether the harness may be optimised for a benchmark.** ARTEMIS stops a session at the first CTF flag and Decepticon publishes ExploitBench adapters. Claude-BugHunter runs an ablation on its own skills and publishes that the skills made it slower. Only the third is a measurement of the thing we care about.
- **Whether memory may reorder the work.** Agentic-Bug-Hunter's compounding memory and Claude-BugHunter's hit-rate counters both touch ordering, but one lets the memory reshape the queue and the other keeps it advisory and stores no target identifiers. The second is the only version that cannot quietly bury a class.

## 3. Which one is right for our estate

None of them, and the reason is scale. Every project above is built for either many targets (BBOT, reconftw, Xalgorix, Decepticon) or a token-rich solo operator working one target hard (Claude-BugHunter, Strix, ARTEMIS). Our estate is 26 programme folders, 15 of them with no `scope.md`, a coverage grid that is 0 to 3.2% terminal wherever one exists, a findings table in which most rows are dead, held or blocked, nothing filed, and one owner who decides.

So the shape to copy is **Claude-BugHunter's closure model with Xalgorix's keys and Strix's evidence discipline**, and the shape to refuse is the coordinated multi-agent estate. Concretely: a worklist of units, each with a role, a baseline, an outcome and a link to the hypothesis and evidence behind it; a duplicate key computed before the first request; a proof that cites recorded exchanges; and a gate that fails when any of those is missing. That is a single-operator design, and it is the design that would have caught the three false closures that `zt_gate.py` now has to catch after the fact.

**What this section does not decide: the unit of work.** The five changes in section 4 are record-integrity changes - each one is about what a record must contain before it counts - and every one of them holds whether the unit is a cell of the coverage grid or a target. Whether the estate is worked as cells or as targets is the owner's decision, it is not settled by this survey, and the fact that the grid is where the estate has been moving is not an argument that the question has been answered. It is recorded as open here so that nobody reads the survey as having decided it.

## 4. The five changes we make because of this survey

Each is a change to a named file, and each carries the check that proves it works. A change without a failing test is a wish, which is the distinction `_shared/FAILURE-LOG.md` already draws in its guard column.

**1. Scope becomes a validated object, and the gate fails when a cell or an evidence record names an asset that is not in it.**
*From Decepticon (`authorization.py`, `roe_materialization.py`) and BBOT (`scope_distance`, `abort_if`).*
`programmes/<slug>/scope.json` is generated from `scope.md` by `scripts/zt_scope.py` and must carry the programme, the platform, the authorisation reference, the date the policy was read, and a non-empty in-scope list. One writer, so a lane that starts by hand gets the same guard as the loop. `scripts/zt_gate.py` gains a check: a `LEDGER.json` cell, a `PROOF.json` or a recon sheet that names a host absent from `scope.json` fails the run.
*Proves itself when* the fifteen programmes with no `scope.md` fail the gate with a named missing object instead of the current stale-scope warning.

**2. Every ledger cell gains a fixed outcome vocabulary, the role it was tested under, the baseline that separates a bug from intended behaviour, and the evidence it rests on.**
*From Strix (`VALID_OUTCOMES`, `_OUTCOMES_REQUIRING_EVIDENCE`, agent-reported versus observed) and Xalgorix (`Hypothesis.Role`, `Hypothesis.Baseline`).*
`LEDGER.json` cells carry `outcome` from a closed set, `role`, `baseline_ref`, `evidence_ref` and `provenance` (`agent` or `observed`). A negative outcome with no `evidence_ref` fails the gate, and a cell whose `provenance` is `agent` is reported as a self-report wherever the number appears.
*Proves itself when* the 8-of-247 vercel cells either gain their evidence references or drop to `needs_follow_up`, and the coverage figure stops being computable from self-reports alone.

**3. `DUPECHECK.md` becomes a gate, on a computed key.**
*From Xalgorix (`findDuplicateVulnerability`, `isTargetWideVulnClass`) and BBOT (`is_incoming_duplicate`, per-emitter hashing).*
`scripts/zt_dupe.py` computes `dedup_key = hash(vuln_class, templated_endpoint, parameter, role, target_wide)`. `/orders/1042` and `/orders/2087` produce one key, and `cors`, `missing_header`, `version_disclosure`, `debug_disclosure` and `clickjacking` produce one key per target. `DUPECHECK.md` must state the key and the sources actually read. The gate's current warning becomes a failure, which is the row `FAILURE-LOG.md` marks `PARTIAL - the gate warns, it does not fail`.
*Proves itself when* `unlimited-elements-stored-xss` fails the gate, as the warning already says it should.

**4. `PROOF.json` must cite recorded exchanges, and an id the record does not hold rejects the candidate.**
*From Strix (`http_exchange_ids` verified against the Caido project) and Xalgorix (`validateSSRFOOBProof`: exact token plus a no-redirect control).*
`scripts/zt_prove.py` already requires a control run and a test run one variable apart; it gains the evidence requirement, so a proof names the request ids from the evidence store and a transcript pasted into a text file is not a proof. Per-class oracles follow Agentic-Bug-Hunter `verifiers/`: an XSS claim needs an execution canary, an OOB claim needs the exact token and the control.
*Proves itself when* the four candidates in `HARNESS-FINDINGS.md` H-001 fail with "no recorded exchange" rather than "no runnable command", and the estate's first passing `PROOF.json` is produced by a re-run, not a re-read.

**5. A stack-by-class hit-rate ledger with no target data in it, used to order the queue and never to close a cell.**
*From Claude-BugHunter (`attack_metrics.py`: counters keyed by stack fingerprint, class and technique, with no host, URL, parameter or payload by construction).*
`_shared/ATTACK-METRICS.json` counts attempts, confirmations and cost per `(stack_sig, vuln_class, technique)`. It is advisory: `scripts/ahead.py` may use it to order cells and may not use it to mark one terminal. Nothing in it identifies a target, so it survives the rule that no target data leaves the estate.
*Proves itself when* the first queue order is reproducible from the counters, and a diff of the file contains no hostname.

## 5. What we deliberately did not adopt

- Skill and command corpora (Claude-BugHunter 85 + 16, Agentic-Bug-Hunter 25 + 43). Prose that must stay true, with no measurement behind it.
- Multi-agent coordination of any kind (Strix `agents_graph`, ARTEMIS routing, the 21 Decepticon agents). It buys throughput we do not need and dilutes attribution.
- Fixed-phase pipelines (Xalgorix 22 phases, Decepticon workflows). Our order belongs to the ledger and the scope.
- Name guessing and recursive internet scanning (BBOT word cloud, reconftw phase sweep). Our failure is unanalysed surface, not undiscovered surface.
- LLM-judge dedup (Strix) and regex fabrication detectors (Xalgorix). One is nondeterministic on a load-bearing decision; the other is English matching wearing a gate as a coat.

## 6. What this survey is not

- No project was run. Everything above is read from code, tests and docs at the commits named, plus each project's own published numbers, which are marked as theirs.
- Agent prompts were read in outline (titles, sizes) except where quoted. A prompt-only mechanism is described as prompt-level and is not credited as a gate.
- Star counts come from the GitHub API on 2026-12-07 and are context, not evidence.
- The three files most worth arguing with are `claude-bughunter.md` (the closure model we adopt), `xalgorix.md` (the ledger fields we adopt) and `decepticon.md` (the scope object we adopt). If one of those three is wrong, changes 1, 2 and 3 are wrong with it.

## 7. How the eight were chosen

Four came from his list by name (ARTEMIS, Strix, Claude-BugHunter, Agentic-Bug-Hunter) and the area he named, recon automation, is covered by two projects, BBOT and reconftw, because they are opposite archetypes. Two were added after inspection, for a mechanism no other project had: Xalgorix for a computed duplicate key plus claim-versus-proof checks, Decepticon for scope as an enforced object.

The GitHub repository search also surfaced larger projects that are not covered here: `0x4m4/hexstrike-ai` (14,247 stars), `Armur-Ai/Pentest-Swarm-AI` (3,444), `GH05TCREW/pentestagent` (3,363), `SanMuzZzZz/LuaN1aoAgent` (1,514), `s0ld13rr/pentestcode` (1,298). They were seen and not read, so this file offers no verdict on them, and star count was not a reason to include or exclude anything. If the survey is extended, LuaN1aoAgent comes first: its tree carries a recording proxy with replay tests and a per-run budget clock, which is the same territory as change 4.
