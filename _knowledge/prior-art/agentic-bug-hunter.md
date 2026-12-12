# Agentic-Bug-Hunter

**Repo:** https://github.com/awarexone/Agentic-Bug-Hunter
**Read at:** commit `82f4512`, committed 2026-11-12, read 2026-12-07.
**Language:** Python (179 files). 6,211 stars.
**What it is:** a bug bounty toolkit with per-class verifiers, a schema-validated memory and a hard gate between "scanner hit" and "validated finding".

**How this was read:** `bughunter/tools/validate_core.py`, `bughunter/tools/verifiers/xss.py` (header and verify path), `bughunter/memory/schemas.py` (validators and constants), the `memory/` file list, `bughunter/brain.py` and `bughunter/engine.py` function lists, `docs/phase*.md` titles, and the counts of `skills/` (25) and `commands/` (43). The 25 skills and 43 commands were counted, not read.

## 1. What it does well

- **Two states, and only an oracle moves a finding between them.** `memory/schemas.py` defines `VALID_VALIDATION_STATUSES = {"validated_finding", "scanner_hit"}`. `tools/validate_core.py` is the only thing that stamps `validated_finding`, and it does so only when a deterministic verifier for the finding's class fired **and** a reproducible evidence record is linked. Everything else stays `scanner_hit`. That is a two-value vocabulary with a mechanical gate, which is what our ledger cells need.
- **Verification is a per-class oracle, not a prompt.** `tools/verifiers/` holds one module per class (`xss`, `sqli`, `redirect`, `auth_bypass`, `sensitive_file`). `verifiers/xss.py` says it plainly: reflection is not execution, CSP and framework escaping neuter a payload, so it drives a headless Chromium harness with a uniquely tagged canary and confirms only when the canary fires through an execution channel (dialog, hooked sink, console). Missing Playwright skips rather than fails, so the suite stays runnable without a browser.
- **Kill signals are code, not advice.** `validate_core.py` enforces the triage skill's never-submit list, kill-signal table and chain-required table as predicates over the finding dict: CORS without `Access-Control-Allow-Credentials: true` and without proven PII exfiltration is killed, by name, with the reason returned. A rule that lives only in prose is a rule that gets skipped on the night it matters.
- **Records are schema-checked, and unknown fields are refused.** `schemas.py` validates required fields, timestamps, a schema version and, via `_check_unknown_fields`, rejects fields it does not know. A record that drifts fails loudly instead of accumulating.
- **Memory keeps the target that surfaced a pattern.** `memory/pattern_db.py` records the technique together with where it surfaced, and `memory/hunt_journal.py`, `research_case.py`, `audit_log.py`, `redaction.py` and `rotation.py` split the concerns: what was learned, what was asked, who did what, what must be redacted, and when the store is trimmed.

## 2. What we take

1. **A two-value cell vocabulary with a mechanical gate between them.** `scanner_hit` and `validated_finding` replace free-text verdicts in `LEDGER.json`; only `scripts/zt_prove.py` success plus a linked evidence record promotes a cell. Lands in `programmes/<slug>/LEDGER.json` and `scripts/zt_harness.py`.
2. **Kill signals per class, as predicates in code.** Each class in `_knowledge/` gains its kill signals, and `scripts/zt_validate.py` refuses a candidate that trips one. Lands in `_knowledge/` rows and `scripts/zt_validate.py`.
3. **`schema_version` and unknown-field rejection for every JSON record we keep.** Lands in the `LEDGER.json` and `PROOF.json` validators inside `scripts/zt_gate.py`.
4. **Pattern rows that name the target that surfaced them.** The `_knowledge/` library already has `Tested against` and `Result` columns; the pattern store adds the rule that a technique without a target and a date cannot be promoted. Lands in `_knowledge/README.md` row rules.

## 3. What we reject, and why

- **The swarm.** `tools/swarm.py` and the parallel-hunter model are built for volume. Our bottleneck is not the number of simultaneous requests, it is that nothing has been filed and half the grid has no verdict.
- **43 commands and 25 skills.** The same objection as the skill bundle next door: a large prose surface that must stay true, with no measurement that it improves outcomes.
- **"Compounding memory" as a ranking input.** A memory that reshapes what gets tested next, built from what was tested before, is how a target's dead classes become a permanent blind spot. We keep the record; we do not let it silently reorder the queue. (The estate has already paid for the neighbouring failure once: a fork of this repo exists here under `Agentic-Bug-Hunter-claim-grounding`.)
- **The dashboard and the MCP surface.** Presentation, not mechanism; both add a second place where the record can disagree with the repo.
