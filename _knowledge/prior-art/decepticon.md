# Decepticon

**Repo:** https://github.com/BitterSecurity/Decepticon
**Read at:** commit `69fd2b0`, committed 2026-12-07, read 2026-12-07.
**Language:** Python on LangGraph, plus a sandbox package and an SDK. 8,232 stars.
**What it is:** an autonomous red-team estate: 21 named agents, a rules-of-engagement object that is validated and materialised before work starts, and benchmark adapters.

**How this was read:** `decepticon/authorization.py` (whole), `decepticon/roe_materialization.py` (header and imports), `decepticon/graph_registry.py`, the 21 agent modules in `agents/standard/`, `agents/standard/finding_verifier.py` (33 lines, whole), the `agents/prompts/` listing, and `benchmark/EXPLOITBENCH-GAINS.md` (head). The agent prompts and the LangGraph wiring were not read.

## 1. What it does well

- **The rules of engagement are an object, not a document.** `authorization.py:17` validates an `RoE` carrying `engagement_name`, `authorization_reference` and a non-empty `in_scope` list, refuses anything over 1 MiB, and states that it validates "without granting execution", so a client cannot turn a review into permission.
- **One materialisation path, so the guard cannot depend on how work started.** `roe_materialization.py` writes the enforced `plan/roe.json` from both the MCP `start_engagement` path and the `decepticon-cli scan` path, and names the reason: otherwise "the guardrail depends on how the engagement was started (audit-only drift)". That is exactly the failure shape of an estate where one lane starts from the loop and another from a chat.
- **Verification is a separate role from filing.** `agents/standard/` puts `finding_verifier` beside `finding_reporter`, `analyst`, `recon` and `exploit`. Caveat, plainly: `finding_verifier.py` is 33 lines, a factory around a prompt, so the separation is organisational and prompt-level rather than a code gate.
- **The benchmark write-up says what the benchmark cannot measure.** `benchmark/EXPLOITBENCH-GAINS.md` records that a CTF-style oracle gives one bit per run ("a run that landed `addrof` but missed `ace` looks identical to one that never reached the patched line") and that every target sits at the web-app layer. That sentence is what makes the numbers beside it worth reading.

## 2. What we take

1. **Scope becomes a validated object with an authorisation reference, written by one script.** `programmes/<slug>/scope.json` is generated from `scope.md`, must carry the programme, platform, authorisation reference, read date and a non-empty in-scope list, and is the only thing a request is checked against. Lands in `scripts/zt_scope.py`, consumed by `scripts/zt_gate.py` and the fetch loop.
2. **The same guard applies whichever door the work came through.** A check the loop enforces is enforced by the same script when a lane runs by hand, and it lives in one place. Lands as a rule in `_knowledge/CONTRACT.md` with the check in `scripts/zt_gate.py`.
3. **Every measurement states what it cannot see.** Lands as a required field in `_shared/HARNESS-FINDINGS.md` and in the header of any table we publish.

## 3. What we reject, and why

- **Twenty-one agents on a LangGraph estate.** The coordination is the product's whole architecture, and our estate has two accounts, a handful of live programmes and one human deciding. Most of those agents would idle or duplicate each other.
- **A plugin and SDK surface** (`decepticon-sdk`, `graph_registry.py` merging entry-point plugins). Extensibility for a community we do not have.
- **Prompt-level verification.** The separation between verifier and reporter is right; making it a prompt instead of a check is not. Our verifier has to return a verdict the gate can read.
- **The benchmark adapters** (cybench, cybergym, MHBench, ExploitBench). They measure capability on synthetic targets, and nothing in our record improves because we can score ourselves against them.
