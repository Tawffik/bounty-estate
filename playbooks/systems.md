# Playbook: systems

**Researched 2026-12-06.** Stale when the CNCF maturity model is revised, or when agent-run infrastructure changes the deploy path.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Developer time consumed by flaky tests | about 2.5% of total productive time | [R] | https://katalon.com/resources-center/blog/flaky-tests-in-test-automation (ICST 2024 industrial case study) |
| Dedicated platform teams | 28% of organisations | [R] | https://www.cncf.io/announcements/2026/03/24/cncf-and-slashdata-report-finds-platform-engineering-tools-maturing-as-organizations-prepare-for-ai-driven-infrastructure/ |


**What moved: platform engineering absorbed AI workloads, and the golden path is now the unit of delivery.**

- **Platform Engineering 2.0 (2026)**: Platform as Product, golden paths, shift-left security and self-service IDPs are
  the substrate everything new is built on, now extended to AI workflows.
  https://platformengineering.org/blog/introducing-platform-engineering-2-0-an-evolution-for-the-ai-era
- **CNCF and SlashData, March 2026:** tooling is maturing, and platform decisions now shape how organisations run AI
  workflows; 28% report a dedicated platform team. https://www.cncf.io/announcements/2026/03/24/cncf-and-slashdata-report-finds-platform-engineering-tools-maturing-as-organizations-prepare-for-ai-driven-infrastructure/
- **The CNCF Platform Engineering Maturity Model** (Investment, Adoption, Interfaces, Operations, Measurement) is the
  scoring frame practitioners actually use. https://platformengineering.org/blog/platform-engineering-maturity-in-2026

**The trade-off.** A golden path removes decisions and hides failure modes; hand-built infrastructure teaches the system and does not scale past a few services. At our size, a golden path for the Workers we actually run.

**Now outdated.** A wiki page of setup instructions. Deploys that exist only as someone's shell history. "It works on my
machine" as an accepted state.

**What this means for us.** Two Workers were deployed before their source existed in a repo. A golden path for "worker in
this account" would have prevented both.

## 2. What excellent looks like

- **Reproducible from a clean machine.** One documented sequence, no undocumented local state, no "it works on mine".
- **Least privilege by construction.** The process runs as the smallest identity that works; no root, no wildcard token.
- **Idempotent automation.** Running a script twice is safe; running it after a failure resumes rather than duplicates.
- **Logs that answer questions.** Structured, timestamped, one line per event, with a request or job ID to join on.
- **Backups that were restored.** A backup nobody restored is a hope.
- **A runbook per service.** How to start it, stop it, check it, and what to do at 3am.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| ShellCheck | free, GPL-3.0 | the shell bugs that only appear on the bad path, before the script runs | https://github.com/koalaman/shellcheck | shell only |
| bats-core | free, MIT | tests for shell scripts, so a guard can be proven rather than assumed | https://github.com/bats-core/bats-core | nobody writes them until a script breaks something |
| restic | free, BSD-2 | encrypted, deduplicated backups to almost any backend | https://github.com/restic/restic | restore is the part that must be tested, and rarely is |
| Ghidra | free, Apache-2.0 | decompilation with a real analysis engine, headless and scriptable | https://github.com/NationalSecurityAgency/ghidra | slow on 1 vCPU, and the UI needs a desktop |
| radare2 / rizin | free, LGPL-3.0 | scriptable disassembly and binary patching from a shell, which Ghidra is not good at | https://github.com/rizinorg/rizin | steep command language |
| IDA | IDA Free $0 (x86/x64 only); IDA Home $299, non-commercial only; IDA Pro priced per year in four figures on Hex-Rays' own page | the decompiler quality that the free tools still do not match, and the largest body of existing scripts and plugins | https://hex-rays.com/pricing, read 2026-12-06 [V] | cost and licence terms: Home is non-commercial, and Pro is an annual commitment |
| Binary Ninja | paid, per seat; price not read today | an API-first reversing platform, which is why tooling people prefer it | https://binary.ninja/ | unverified price, and a second paid option is not a decision to make twice |

**The winner, by job.** The free set for the estate's plumbing (ShellCheck, bats-core, restic), because that is the work we actually do. Ghidra if binary analysis is ever needed, and IDA Pro only when a specific job cannot be done in Ghidra, which is a decision to make with a target in hand, not in advance.

**The discriminator.** Are we building and protecting our own systems (free set) or reversing someone else's binary (Ghidra first, paid only on a demonstrated block)? The second is not our work today: no programme on our map pays us for it.

**Held, not named.** Nothing installed except Docker and Actions on the repos. The whole free set is a single afternoon.

**Unsourced.** Binary Ninja's price and IDA Pro's exact annual figure, both behind pages we could not read cleanly today.

## 4. References to read before working

- Google SRE Book: https://sre.google/sre-book/table-of-contents/
- 12-Factor App: https://12factor.net/
- Cloudflare Workers limits and runtime APIs: https://developers.cloudflare.com/workers/runtime-apis/
- The Linux man-pages project: https://www.kernel.org/doc/man-pages/
- Google's shell style guide: https://google.github.io/styleguide/shellguide.html

## 5. Checklist before delivering

1. One documented setup path, run from scratch, and the output kept.
2. Scripts pass ShellCheck; anything destructive has a dry-run.
3. Runs as a non-root identity with the smallest permissions that work.
4. Logs structured and one failure deliberately triggered to see them.
5. Backup taken, and a restore actually performed.
6. Runbook written: start, stop, check, common failures.
7. Idempotency checked by running the deploy twice.
8. Nothing in the repo that is a secret or a machine-specific path.

## 6. Where our own work has fallen short

- **asas-bot:** the worker was live in Cloudflare and the source was recovered into a repo afterwards, with no
  `wrangler.toml` and no tests. The deployment path did not exist in the repo.
- **cyberos-download:** the same recovery, then a `wrangler.toml` and tests were added, and it still has not been
  deployed from the repo, so source and live may differ.
- **Repos without a README or a runbook** (security-samples, radar-data) make the systems field unauditable.

