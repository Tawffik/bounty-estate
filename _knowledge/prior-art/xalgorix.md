# Xalgorix

**Repo:** https://github.com/xalgorix/xalgorix
**Read at:** commit `6f6f334`, committed 2026-12-04, read 2026-12-07.
**Language:** Go (1,109 files, ~178k lines). 1,569 stars.
**What it is:** an autonomous pentest agent whose reporting layer is a set of guards: a hypothesis ledger per scan, deterministic duplicate keys, and checks that refuse a finding whose claim does not match its proof.

**How this was read:** `internal/tools/reporting/reporting.go` (4,352 lines: the whole function list plus the bodies of `checkFabricatedFinding`, `findDuplicateVulnerability*`, `isTargetWideVulnClass`), `internal/scanctx/ledger.go` (the `Hypothesis` struct), the `internal/scanctx/` file list (`coverage_checkpoint.go`, `token_tracker.go`, `vulnstore.go`), `internal/tools/reporting/` test filenames, and `docs/ARCHITECTURE.md`. `internal/agent/agent.go` was read by function list only; the 22-phase prompt was not read.

## 1. What it does well

- **A hypothesis ledger with the fields that decide a test.** `scanctx/ledger.go:115` defines `Hypothesis` with `DedupKey`, `VulnClass`, `Target`, `Endpoint`, `Parameter`, `Role` (the auth context: anonymous, user, admin, named), `DataFlow`, `Preconditions`, `RequiredPrivilege`, `Baseline`, `Status` and `Confidence`. Two fields carry the weight: `Role` makes authorization work expressible, because the same endpoint under two identities is two hypotheses, and `Baseline` stores the control result that separates a real bug from intended behaviour, in the hypothesis instead of in a tester's head.
- **Duplicate detection is a key, not an opinion.** `findDuplicateVulnerability` normalises endpoints to a templated form so `/orders/1042` and `/orders/2087` collapse to one path, and `isTargetWideVulnClass` declares `debug_disclosure`, `missing_header`, `version_disclosure`, `cors` and `clickjacking` to be one finding per target while per-endpoint classes stay separate. Both are tested in `dedup_targetwide_test.go`.
- **The claim must match the proof, mechanically.** `reconcileCVSS` recomputes the score from the vector and compares it to the claim; `checkClaimConsistency` cross-checks title, CWE, method, vector, severity, description and proof; `validateSSRFOOBProof` requires the exact OOB token plus an explicit no-redirect control; `positiveImpactEvidence` and `hasHighIntegrityProof` refuse an integrity or availability severity the proof does not show.
- **Findings link back to the hypothesis that produced them.** `linkFindingToLedger` and `autoLinkFindingToLedgerHypotheses` write the edge, so the ledger knows which hypothesis closed as a finding and which closed empty.
- **Its false-positive tests are named after the ways it went wrong:** `fabricated_fp_test.go`, `oauth_fp_test.go`, `smuggling_fp_test.go`, `salvage_test.go`.
- **`docs/ARCHITECTURE.md` describes the code as it is**, layer by layer with the file that owns each responsibility.

## 2. What we take

1. **`role` and `baseline` as required fields of a ledger cell.** Every authorization cell names the identity it is tested under, and every cell records the control response that separates a bug from intended behaviour. Lands in the `programmes/<slug>/LEDGER.json` cell schema and `scripts/zt_harness.py`.
2. **A computed dedup key with templated endpoints and a target-wide class list.** Lands in `scripts/zt_dupe.py`, written into `findings/<candidate>/DUPECHECK.md`.
3. **Claim-versus-proof checks: recompute CVSS, and refuse a severity the proof does not support.** Lands in `scripts/zt_validate.py`, which today reads a claimed severity.
4. **OOB proof requires the exact token and a no-redirect control.** Lands in `scripts/zt_prove.py` as a per-class rule beside the existing control-run requirement.
5. **A link from every finding to its hypothesis, and from every closed cell to the hypothesis that closed it.** Lands as a `hypothesis` field in `LEDGER.json` cells and `findings/<candidate>/README.md`.

## 3. What we reject, and why

- **The 22-phase pipeline.** A fixed phase order cannot express "this target's classes are all in the authorization family", and it assumes a network perimeter the storefront estate does not have. Our order comes from the ledger and the scope.
- **Regex detection of fabricated findings as a gate.** `checkFabricatedFinding` matches English phrases ("simulated", "unreachable", "placeholder"), and its own comment concedes the false positive it had to work around: a bare "placeholder" once suppressed a proven credential leak. The durable half is structural, that the proof must reference a recorded exchange. We take the structure and leave the lexicon.
- **The web dashboard, scheduler, notification fan-out and browser page-agent.** Orchestration and presentation for one operator, plus a second browser stack to keep current.
- **A per-scan in-memory store as the only record** (`vulnstore.go`, `ResetVulnerabilitiesForContext`). Our record has to outlive the run and be readable by the next lane.
