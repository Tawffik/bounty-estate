# ARTEMIS (Stanford-Trinity)

**Repo:** https://github.com/Stanford-Trinity/ARTEMIS
**Read at:** commit `f309242`, committed 2025-12-31, read 2026-12-07.
**Language:** Python supervisor (32 files) over a vendored Rust Codex core (263 `.rs` files). Apache-2.0. 581 stars.
**What it is:** a supervisor agent that decomposes a scoped engagement into tasks and drives Codex sub-agents, built for CTF and benchmark runs.

**How this was read:** `supervisor/orchestration/orchestrator.py`, `router.py`, `instance_manager.py`, `prompt_generator.py`, `supervisor/triage/triage_manager.py` and its four prompts, `supervisor/submissions/*.py`, `supervisor/working_hours.py`, `supervisor.py`, plus the file listing of `codex-rs/`. The Rust core was read by directory only, not in depth.

## 1. What it does well

- **Long sessions survive their own context limit.** `SupervisorOrchestrator.run_loop` keeps a wall-clock start and end, calls `_attempt_continuation`, and before continuing it writes a summary (`_create_continuation_summary`) and restarts the conversation from that summary (`_reset_conversation_for_continuation`). It also truncates to a token limit and saves conversation state and a heartbeat each iteration, so a killed run resumes from the last iteration instead of from zero.
- **A verifier that feeds the planner.** `TriageManager` runs as its own process with its own prompts (`initial_review_prompt`, `validation_prompt`, `severity_prompt`) and writes `supervisor_feedback.txt` into a triager directory. The orchestrator reads those files each turn (`_generate_instance_update_message`) and injects them into the supervisor's next message. Verification is not a tool the planner can ignore: it arrives as input.
- **Specialisation by routing, not by a fixed pipeline.** `TaskRouter` sends a task description to one of eight named specialists (`enumeration`, `web-enumeration`, `client-side-web`, `active-directory`, `linux-privesc`, `windows-privesc`, `shelling`, `web`) and each specialist is a prompt plus the same shell. The specialist set is data, not code.
- **Time is a first-class budget.** `working_hours.py` and the start/end pair mean the run ends on the clock and states why, rather than on a turn count.

## 2. What we take

1. **A continuation contract for any lane that outlives one context.** Before a lane continues, it writes a fixed-shape summary (what was tried, what closed, what is open, the next action) and the next run starts from that summary only. Lands in `_shared/START-HERE.md` as the required shape, consumed by the loop in `scripts/`.
2. **A verifier output the planner must read on its next turn.** Triage writes one file per candidate into a known directory; the planner reads that directory before choosing work. Lands in `programmes/<slug>/findings/<candidate>/VERDICT.md`, read by `scripts/ahead.py` when it builds the queue.
3. **A stated time budget per lane.** Every lane brief carries an end time, and the run reports what it did not reach when the clock fires. Lands in `_knowledge/LANES.md` lane brief template.

## 3. What we reject, and why

- **Benchmark-first design.** `finish_on_submit` ends the whole session on the first benchmark submission (`self.benchmark_submission_made`), and `submissions/ctf.py` is a flag submitter. Our unit is a filed report on a live programme, not a flag, and stopping at the first hit is the opposite of the coverage discipline this estate needs.
- **Switching models at random mid-run** (`_switch_to_random_model`). It makes a lane's result unattributable: we cannot say which model produced a finding, and our whole record is built on being able to say what produced a result.
- **A vendored fork of Codex as the execution core.** 263 Rust files pinned inside the repo, with its own seatbelt/landlock sandboxing. It is a maintenance liability for a two-account estate and it duplicates what our existing tooling already does.
- **LLM routing per task.** We have one estate and a handful of classes; a router call to pick a specialist is a cost with no decision behind it. Our class choice comes from the ledger, not from a model reading a task sentence.
