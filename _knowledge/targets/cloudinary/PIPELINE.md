# cloudinary - where the target actually is

Stages are those of `_knowledge/METHOD.md`. A stage is set only with the number that proves it is done, and a target is
never promoted past one. Counted 2026-12-10.

| stage | state | the number that proves it |
|---|---|---|
| S0 - scope read | done | `programmes/cloudinary/scope.md`, read live 2026-12-07 02:46 EET; five hosts, two named exclusions |
| S1 - exclusions | done | `programmes/cloudinary/EXCLUSIONS.md`, 1 clause, 0 bars |
| S2 - recon | partial | 85 files under `programmes/cloudinary/recon/`; `_shared/TARGET-STRUCTURE.md` reads 5 of 6 parts |
| S3 - endpoints | partial | `programmes/cloudinary/endpoints.txt` plus `recon/extracted/js/endpoints.txt`; no join against a published contract yet |
| S4 - model | not started | no SYSTEM-MAP for the delivery or admin split |
| S5 - flows | partial | `programmes/cloudinary/FLOW-PAIRS.md`; no flow inventory |
| S6 - attempts | partial | one attempt under `programmes/cloudinary/attempts/`, `2026-12-09-first-anonymous-boundary.md` (map row S7, primitive C37); it carries no `verdict:`, `lead:` or `minutes:` line, so it is an open attempt and not a closed one |

## What is dark

- **No JS read.** `_shared/TARGET-STRUCTURE.md` records the `js` part as missing: no JS-MAP, no bundle corpus. Classes 5
  and 8 both live in the console client, so they are dark until this exists.
- **One attempt, and no verdict on it.** `programmes/cloudinary/attempts/` holds one file, `2026-12-09-first-anonymous-boundary.md`, and it carries no `verdict:`, `lead:` or `minutes:` line. The gates that judge an attempt have one open file and no verdict to read.
- **No programme-by-class knowledge.** `programmes/cloudinary/KNOWLEDGE.md` does not exist.
- **The only Cloudinary request in the estate outside the programme** is `_shared/recon-board/WEB2_CLOUDINARY_SSRF.txt`
  (2026-11-20), which carries no run id and no primitive id.

## Next action

Work the map: `programmes/cloudinary/ATTACK-MAP-2026-12-10.md`. Class 1, then 3, then 2.
