# Strix

**Repo:** https://github.com/usestrix/strix
**Read at:** commit `a515620`, committed 2026-12-06, read 2026-12-07.
**Language:** Python (143 files, ~48k lines). 79,451 stars.
**What it is:** an agentic pentest harness: one root agent, spawned sub-agents, a Caido proxy, a coverage ledger and a reporting tool with hard gates.

**How this was read:** `strix/tools/reporting/tool.py` (2,620 lines, the whole function list plus the guards and the create/update paths), `strix/report/state.py`, `strix/report/dedupe.py`, `strix/tools/coverage/tools.py`, `strix/tools/threat_model/tools.py`, `strix/tools/agents_graph/tools.py` (signatures only), `strix/agents/factory.py` (signatures only), `skills/*/SKILL.md` (titles). Not read: the interface, cloud and viewer packages.

## 1. What it does well

- **A finding cannot cite evidence that does not exist.** `create_vulnerability_report` takes `http_exchange_ids`, and `_verify_http_exchange_ids` resolves every id against the live Caido project. An id the project does not know rejects the report. When the proxy cannot be reached the ids are kept with an explicit "unverified" warning rather than silently dropped, and the reason is written into the result. That is the shape a proof gate should have: the default is refusal, the exception is labelled.
- **The report forces the author to argue against themselves.** Required fields include `assumptions`, `counterevidence`, `confidence` with `confidence_rationale`, and `severity_change_conditions`. Severity is not a claim, it is computed: `_calculate_cvss` takes a `cvss_breakdown` of eight metrics and returns the score, so an author cannot type 9.8 without choosing the vector that produces it.
- **A revision cannot change what the finding is.** `_finding_class_of`, `_reject_cross_class_revision` and `_fit_revision_to_class` refuse an update that would turn a dynamic finding into a dependency one or slide a finding into another class. The class is part of the record's identity, not a label an author can edit.
- **Coverage has a closed vocabulary and a provenance label.** `VALID_OUTCOMES` is exactly `reported, no_issue_found, ruled_out, not_applicable, needs_follow_up`; `_OUTCOMES_REQUIRING_EVIDENCE` makes the three negative outcomes carry evidence. Entries are agent-reported and are paired at report time with machine-observed facts (which agents ran, which skills they carried, how the run ended), each labelled by provenance, so a reader can tell a self-report from an observation.
- **A run-scoped threat model is written once and read by everyone.** `threat_model` is one document per run (who the attacker is, where the trust boundaries are, what counts as critical), keyed by a normalised target identity so several spellings of the same target converge on one document, mirrored to the state directory for resume, and deliberately not carried into a new scan.
- **Dedup is re-checked against reports filed while the check ran.** `_check_duplicate_of_filed` loops until every filed report has been compared, and the comment names the race it closes: two agents filing the same finding at the same time could both pass.

## 2. What we take

1. **Evidence ids are verified against the recording store, and an unknown id rejects the candidate.** Lands in `scripts/zt_prove.py`: `PROOF.json` must carry request ids from the evidence store, and a missing id fails the candidate instead of producing a warning.
2. **`assumptions`, `counterevidence` and `severity_change_conditions` become required fields of a candidate.** Lands in the candidate template behind `findings/<candidate>/README.md`, enforced by `scripts/zt_validate.py`.
3. **CVSS is computed from a breakdown, never typed.** Lands in `scripts/zt_validate.py`, which currently accepts a claimed score; the breakdown becomes the stored value and the score is derived.
4. **The coverage vocabulary and the agent-reported vs observed label go into `LEDGER.json`.** Lands in `programmes/<slug>/LEDGER.json` and `scripts/zt_harness.py`.
5. **A run-scoped threat model per target, keyed by a normalised target identity.** Lands in `programmes/<slug>/THREAT-MODEL.md`, written once per engagement and read by every lane before it opens a class.

## 3. What we reject, and why

- **LLM-judge deduplication** (`report/dedupe.py`, `DEDUPE_SYSTEM_PROMPT`). It answers "is this the same vulnerability as one we already filed", which is the cheap half of our problem. Our duplicates are mostly against reports we do not hold: the programme's known issues, its hall of fame, published writeups and advisories. A model judging our own reports cannot see any of that, and a non-deterministic verdict on a load-bearing decision is worse than a key plus a written record of what was read.
- **The spawned-agent graph** (`tools/agents_graph`). Its value is throughput across many targets and long scans. With two accounts and no paid finding, more agents produce more unverified claims, which is the failure we are already fixing.
- **The report generators** (SARIF, PDF, cloud viewer, `report/sarif.py`, `interface/cloud/*`). They are built for a client deliverable. We file into programme templates by hand and the owner sends.
- **The Caido dependency.** Our evidence comes from recorded HTTP we already keep; adding a proxy product to the loop to obtain ids is a dependency the estate does not need to buy the property.
