# reconftw

**Repo:** https://github.com/six2dez/reconftw
**Read at:** commit `3925211`, committed `2026-10-29`, read 2026-12-07.
**Language:** Bash (`reconftw.sh`, 881 lines, plus `modules/*.sh` and `lib/*.sh`). 100+ external tools.
**What it is:** the classic recon pipeline: a shell driver that runs phase by phase into a per-target directory, appending new results at every stage.

**How this was read:** `reconftw.sh` (modes, DIFF handling), `modules/subdomains.sh` (the `anew` dedup pattern at every stage), `modules/modes.sh` (function list: `passive`, `all`, `osint`, `vulns`, `recon`, `monitor_mode`, `report_only_mode`), `modules/core.sh` (`incremental_should_skip`), and the directory listing of `modules/`, `lib/`, `config/`, `Docker/`, `Terraform/`. The individual module bodies beyond the dedup pattern were not read.

## 1. What it does well

- **New-since-last-run is the unit of work.** Every stage appends through `anew` (lines 220, 232, 473, 540, 606, 641, 679, 698, 782 of `modules/subdomains.sh`), so a stage's output file is a set that only grows with genuinely new entries, and the count of new lines is the progress signal.
- **Incrementality keyed on that count.** `incremental_should_skip` in `modules/core.sh` skips the heavy scans when a run produced no new assets ("No new assets found, skipping heavy scans"). That is a cheap, honest answer to "should this run do anything at all", which our loop currently answers by running everything.
- **An explicit re-run switch.** `DIFF=true` forces every web function to re-run and the shared output directory is treated as the comparison base, so a deliberate re-test is a flag rather than an edit to a script.
- **The output layout is the state.** One directory per target with `subdomains/`, `webs/` and `.tmp/`, one file per stage. Nothing is stored in a database, so the record is readable with `ls` and `cat` and survives any tool being uninstalled.

## 2. What we take

1. **Per-source append-only sets with a computed delta, so "what is new" is a number and not a feeling.** Lands in `_shared/FETCH-STATE.json` and the fetch loop, which today records counts without the names behind them.
2. **Skip the heavy pass when a run adds nothing new, and say so in the log.** Lands in `scripts/zt_fetch.py` and the run row in `_shared/FETCH-LOG.md`.
3. **An explicit re-run switch that records itself.** A re-test of a closed cell is a flag with a reason in the record, not an edit to a ledger. Lands in `scripts/ahead.py` and the `LEDGER.json` cell note.

## 3. What we reject, and why

- **A bash driver over 100+ external tools.** The estate cannot reproduce a result from a repo that depends on whatever version of forty tools is on the box, and `HARNESS-FINDINGS` H-001 already records what pasted tool output is worth as evidence.
- **No scope enforcement beyond a domain list.** There is no object a request is checked against, so "in scope" is a string comparison in whichever module remembers to make it. Decepticon's RoE and bbot's scope distance both do this better, and we are taking that instead.
- **No per-item verdicts.** The pipeline ends with files of discovered things. It cannot say which class was tried on which host and how it closed, which is the one thing our record most needs.
- **The cloud burst path** (`modules/axiom.sh`, `Terraform/`). Distributing recon across rented hosts moves target data off the machine for a problem we do not have at this scale.
