# PIPELINE.md - doctolib

**Stage: S1 - Duplicate floor.** Set by the selection lane `agent-01M9ET6041JASAHD04SNP4KZFH` on 2026-12-10, checked
against `_knowledge/METHOD.md`. S0 is done, from `programmes/doctolib/scope.md` (read 2026-12-09) and the programme page
(re-read 2026-12-10).
**Programme folder:** `programmes/doctolib/`. **Type:** W2 (`_shared/METHOD-LAYER.md` section 2).
**Ledger source:** none. `programmes/doctolib/` holds no `LEDGER.json`; the only compiled grid is `EXHAUSTION.md`
(10 assets by 13 classes, 130 cells, 0 with a verdict).

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | done | quotes with dates: 2 (programme page 2026-12-10, `scope.md` 2026-12-09); in-scope assets: 9 scope rows (www x3, pro x3, wildcard over 5 domains, `*.siilo.com`, 4 mobile app entries); wildcard or named list: `wildcard`; type named: W2; abandon numbers copied 2026-12-10 | `programmes/doctolib/scope.md`, `programmes/doctolib/FIRST-ATTEMPT-2026-12-10.md` |
| S1 Duplicate floor | not done | candidates with a DUPECHECK: 0 of 0; the screen has not been run on any class | `findings/*/DUPECHECK.md` (does not exist yet) |
| S2 Estate recon | partial | 73 recon sheets held and unmapped to any asset; hosts with a dated snapshot: 0 | `recon/` |
| S3 Endpoint inventory | not done | assets with an inventory: 0 of 10 | `ENDPOINTS.md` (absent) |
| S4 Identity map | not done | ways in: 0 recorded; identities held: 0; object types mapped: 0 of 5 | `IDENTITY.md` (absent) |
| S5 Sweep | not done | cells terminal: 0 of 130 (0.0%) | `EXHAUSTION.md` |
| S6 Chains | not done | candidates with a chain file: 0; filed: 0 | `findings/` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope domains | 5 wildcard domains (`doctolib.fr`, `.de`, `.it`, `.com`, `.net`) plus the named `www` and `pro` hosts and `siilo.com` | `programmes/doctolib/scope.md` |
| hosts, by technique | 0 dated; 73 raw recon files, never mapped to an asset | `recon/`, `STATE.md` |
| assets with a surface inventory | 0 of 10 | `EXHAUSTION.md` |
| endpoints recorded, per domain | 0 | none |
| identities held | 0 (no Doctolib test account exists yet; the page tells hunters to create one) | `_shared/ACCOUNTS.md`, page 2026-12-10 |
| object types | 0 of 5 mapped (appointment, patient messaging thread, attached document, patient profile identity fields, relative/caregiver link) | plan, `FIRST-ATTEMPT-2026-12-10.md` section 4.3 |
| bundles read, with hash | 0 | none |
| third-party services named | 0 | none |
| internal endpoint strings found in client code | 0 | none |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| whether a test patient account can be created from Egypt | the signup form's phone field has not been tried; the page requires fake data and a phone number is part of it | one signup attempt, recorded with the result | a browser session, no account needed to start |
| whether booking the named fake doctor needs a French insurance number | the booking screen's fields have not been read | the booking screen's own field list | same |
| class-level prior art | the Hacktivity tab publishes no attributable report rows; 1,868 reports are visible as a count only | the five-source screen in `programmes/DUP-PLAN.md` | the S1 screen |
| the 73 recon sheets | never mapped to an asset or a cell; one file is named `REDACTED.md` and holds a live-looking credential that is never to be copied | map sheets to assets, one row per name with technique and date | S2 work |
| whether the sync flow's binding can be redirected | described by the page in prose only; no request has been made | the third row of the first attempt | two test identities |
| a YesWeHack account | none exists in the estate, so neither the `@yeswehack.ninja` alias the page offers nor any filing is available | he creates it, or authorises a lane to | his decision |
| the payout rail | MangoPay lists Egypt as unrestricted, and no receiving account exists behind it | KYC, SCA, billing mandate, bank account in his name | his setup |

## 4. The next action if this file is the only thing a new agent reads

Run the duplicate screen in `programmes/DUP-PLAN.md` section 2, five sources, on one class: cross-account access to an
appointment or patient-messaging object. Write the result to
`programmes/doctolib/findings/<candidate>/DUPECHECK.md` before any request leaves. Then start at section 4.2 of
`programmes/doctolib/FIRST-ATTEMPT-2026-12-10.md`.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-10. Distance today: the clock has not started, because P4 has
not begun.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 6h of P4 with no object-level difference between two identities | park | the product ships a new object type or a sharing feature | 0h of P4 |
| 48h with no candidate carrying a control case | park | a new release, or a new role or permission in the docs | 0 candidates |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | the appointment detail endpoint that `www.doctolib.fr`'s own patient home page calls, on the appointment created by booking the programme's named fake doctor with code 42 |
| Weak items kept | 0 |

## 7. Change log

Newest first. One line per change: date, stage, the number that moved, and who moved it.

- 2026-12-10, S1, file created: S0 recorded done (9 scope rows, `wildcard`, W2), S1 opened with 0 of 0 candidates
  screened; stop numbers copied. Selection lane `agent-01M9ET6041JASAHD04SNP4KZFH`, from `radar/BOARD.md` row 1 and
  `_shared/COMPOSITE-RANKING-2026-12-09.md` row 1.
