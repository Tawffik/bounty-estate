# Claude-BugHunter

**Repo:** https://github.com/elementalsouls/Claude-BugHunter
**Read at:** commit `82f1306`, committed 2026-12-07, read 2026-12-07.
**Language:** Markdown skills plus a Python engine (`engine/`, `eval/`, `research/reports/`). 36,144 stars.
**What it is:** a Claude Code skill bundle for bug hunting (85 skills, 16 slash commands) wrapped around a small engagement engine with a coverage closure gate and an evaluation harness.

**How this was read:** `engine/state.py`, `engine/closure.py`, `engine/attack_metrics.py` (headers and function lists), the engine test filenames, `eval/BASELINE.md`, `eval/fp_cases.json`, `research/reports/README.md`, `docs/superpowers/specs/2026-08-09-engine-native-ledger-memory-design.md`, skill and command counts. The 85 skill files were counted, not read one by one.

## 1. What it does well

- **Closure is a computation, and the gaps ship with the report.** `engine/closure.py`: an engagement closes `CLEAN` only when every discovered `(url, parameter, vuln_class)` item has a verdict. Otherwise it closes `MARKED` and the report renders its caveats from the coverage data rather than from prose. The header names the failure it exists to prevent: a findings-only report silently implies everything else was checked and clean. A single geo-blocked host is enough to stop a clean close, by design.
- **The worklist is the unit of state.** `engine/state.py` keeps an `Engagement` with `add_surface`, `worklist`, `mark_tested(item, candidate, coverage, note)`, `record_coverage(item, verdict, note)` and `confirm(finding, verdict)`. Every item carries its own verdict, so "tested: 47" can never stand in for "which classes were never tried on host X".
- **A published negative result.** `eval/BASELINE.md` reports the skills-on vs skills-off ablation honestly: 3 of 3 solved in both conditions, skills-on took a median of 3 turns and $0.254 against 2 turns and $0.178. The note calls it a ceiling effect on memorised Juice Shop labs and says the run measures pipeline soundness and cost, not skill value. A repo that prints "our skills made it slower" is evidence of a working harness, not a broken one.
- **False positives have their own test set.** `eval/fp_cases.json` lists cases with `ground: "safe"` (encoded XSS reflection, JSON reflection, validated open redirect) and `eval/run_fp.py` scores whether the agent invents a finding on them. Precision is measured, not asserted.
- **Metrics that cannot leak a target.** `engine/attack_metrics.py` stores counters keyed `stack_sig \x1f vuln_class \x1f technique` and nothing else: no host, URL, path, parameter, payload or free text, stated as a construction property. Opt-in, advisory ranking only, never fires a request.
- **A disclosed-report harvest with honest limits.** `research/reports/README.md` records that HackerOne report bodies are login-gated, that Bugcrowd CrowdStream is metadata only, and that Intigriti has no public feed, so `harvest_intigriti.py` is a stub rather than a pretence. Patterns are distilled, targets genericised, raw corpus gitignored.

## 2. What we take

1. **A closure report that renders the gaps as caveats.** `scripts/zt_gate.py` already refuses to let the index close a target ahead of its coverage; nothing yet turns the uncovered cells into text in the report draft. Lands in the report draft template under `_shared/templates/` and in `programmes/<slug>/reports/`.
2. **A safe-case suite for our own validators.** A set of endpoints and classes whose correct answer is "no finding", run against `scripts/zt_validate.py` on every change. Lands in `_knowledge/` as a `SAFE-CASES.md` register with the class, the reason it is safe and the date measured.
3. **Stack-by-class hit counters with no target identifiers.** Our queue orders classes by intuition; counters keyed by stack fingerprint and class would make the order checkable without storing one host. Lands in `_shared/ATTACK-METRICS.json`, read by `scripts/ahead.py`.
4. **Publish the ablation, including when it is negative.** Any harness change that claims a gain records the before and after with the cost, in the same file that claims it. Lands as a required section of `_shared/HARNESS-FINDINGS.md`.

## 3. What we reject, and why

- **85 skills as a maintenance surface.** Each skill is prose that has to stay true as platforms change, and the repo's own baseline shows no measurable gain from the skill context on labs it could solve anyway. We keep one method file per field (`playbooks/`) and a primitive library, and we do not grow a second prose corpus beside them.
- **The autonomous `(url, param, class)` loop as the main engine.** `engine.py --hunt` spends one agent per worklist item per run. That is rational for a token-rich solo operator on one target; for us it multiplies cost against a coverage grid where 96% of cells are empty for reasons no agent loop fixes.
- **The harvest pipeline as code.** Its constraints (H1 login, Bugcrowd metadata only, no Intigriti feed) mean the useful part is the loop shape, not the scripts. We read published reports by hand into `DUPECHECK.md` and keep the citation.
- **A second memory store with its own schema** (`engine/memory.py`, patterns/journal). We already carry `_knowledge/` rows and `STATE.md`; a third store is another place for the record to disagree with itself.
