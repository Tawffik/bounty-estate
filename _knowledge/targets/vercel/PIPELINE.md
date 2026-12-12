# PIPELINE.md - vercel

Written 2026-12-11 from the programme's own files, because the index row carried a stage and numbers that no file in
this directory backed: `programmes/vercel/LEDGER.json` (`compiled_at` `sha256:af2460c0f2fd784e`), `STATE.md`,
`SCOPE.md`, `EXCLUSIONS.md`, `endpoints.txt` (312 lines), `subdomains.txt` (173), `sitemap.txt` (44). Every number
below is read from one of those on that date; nothing is carried over from the index.

Stages are those of `_knowledge/METHOD.md`. A stage is set only with the number that proves it is done, and a target is
never promoted past one.

| stage | state | the number that proves it |
|---|---|---|
| S0 - scope read | done | `programmes/vercel/SCOPE.md`, read live 2026-12-06; the programme is on HackerOne |
| S1 - exclusions | done | `programmes/vercel/EXCLUSIONS.md`, the machine-readable register `scripts/ahead.py` reads to refuse a class a `kills` cell names |
| S2 - recon | partial | `subdomains.txt` 173 lines, `sitemap.txt` 44, `endpoints.txt` 312; no dated host snapshot with a technique and a TLS response per row, which is the S2 gate |
| S3 - endpoints | partial | the 312-line `endpoints.txt` exists; `recorded / seen = 1` per domain is not measured, so the stage is not done |
| S4 - model | not started | no identity or permission map in the directory; `_knowledge/IDENTITY-AND-PERMISSIONS.md` is the method it would follow |
| S5 - the sweep | partial | `LEDGER.json` coverage: **8 of 312 scenario cells terminal (2.6%)**, 304 never touched; 0 asset verdicts |
| S6 - the chain | not started | `candidates_on_disk: 0`; nothing to chain |

**The stage is S2**, the lowest stage that is not done: S0 and S1 carry the number that proves them, and S2 has host
files but no dated host snapshot with a technique per row. S3 is also partial (an endpoint list with no
`recorded / seen` measurement) and S5 is real and kept in its own row, but a target is never promoted past the stage
below it.

## What is dark

- **304 of 312 scenario cells have never been touched** (`LEDGER.json` `exhaustion`: "8 of 312 scenario cells carry a
  verdict (2.6%)"). That is not 304 tested and clean; it is 304 unmeasured.
- **0 asset verdicts** across 24 assets: no asset has been classified by a lane.
- **No candidate on disk**, so nothing has reached a gate, a duplicate check or a report.
- **S2's gate is the next real block of work**, not more endpoint lines: 173 host names with no technique, no
  first-seen date and no response recorded is a name list, and a name list is not a surface map.

## The index row this replaces

`_knowledge/targets/README.md` said "8 of 247 cells carry a verdict (3.2%)". The ledger says 8 of **312** (2.6%). The
denominator in that row was stale, and it was the only number in the row a reader could check against a file.
