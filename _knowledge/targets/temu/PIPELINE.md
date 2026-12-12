# PIPELINE.md - temu

**Stage: S1 - the duplicate floor, blocked on his decision.** Set by the S0 lane on 2026-12-10, checked against
`_knowledge/METHOD.md`. S0 is done; S1 is not, and it cannot start while the open question at the head of
`programmes/temu/scope.md` is unanswered.
**Programme folder:** `programmes/temu/`. **Type:** W2 (seller, partner and advertising portals behind a login, with
objects that belong to somebody), with a W4 sub-lane for the two mobile apps. The page gives no description for any asset,
so the type is a judgement written down in `programmes/temu/scope.md` section 5, not a quote.
**Ledger source:** `programmes/temu/LEDGER.json`. Its `compiled_at` is a content hash (`sha256:921dfdf7acb0f6e5`), not a
compile time.

**What holds it at S1 and not further.** One of his undecided questions is whether a HackerOne page read in his signed-in
session counts as a read, and it decides whether this target is worked at all. It is recorded on the S0 row in
`programmes/temu/scope.md` and is not resolved here. Nothing past S1 is authorised by this file, and S1 itself is not
started.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done, 2026-12-10** | two quotes with dates: 2 (the in-scope table read 2026-12-10, the exclusion list read 2026-12-09 and not re-readable anonymously today); in-scope assets: 6, none of which the page gives an authorising sentence, each recorded as "none" with the row's own cells; wildcard or named list: `named list`; type: W2 with the six answers; abandon numbers copied: 2 rows for W2 | `programmes/temu/scope.md`, section "S0 - the record, read 2026-12-10" |
| S1 Duplicate floor | **not done, blocked** | candidates with a DUPECHECK: 0 of 0, and the asset-and-class screen has not been run. Blocked on whether the target may be worked at all | his answer, then the screen record in this file or `findings/<candidate>/DUPECHECK.md` |
| S2 Estate recon | **not done against this scope** | 4 raw recon sheets under `recon/` (`AUTH_SURFACE.md`, `EXPOSURE_NEGATIVE.md`, `SECRETS_NEGATIVE.md`, `UPLOAD_SIGNATURE_LEAD.md`), moved from `Tawffik/bug-hunter-targets` at `a039131`; 0 of 6 assets has a dated host list with a source per name | `recon/`, `STATE.md` section 1 |
| S3 Endpoint inventory | **not done** | 0 of 6 assets has an `ENDPOINTS.md` row set | to be written |
| S4 Identity map | **not done** | identities held: 0 recorded. `STATE.md` section 3 says whatever accounts the sheets assume are not in this repo | to be written |
| S5 Sweep | **not measurable** | the ledger's grid is `read` over 52 cells across 4 asset rows, 0 terminal, 52 open, 0 leads; the grid was compiled from the 2026-12-09 scope file, which carries 6 rows | `LEDGER.json` `.coverage` |
| S6 Chains | **not done** | candidates with a chain file: 0. Filed: 0 | `findings/` does not exist |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope rows | 6 | `scope.md`, S0 section, read 2026-12-10 |
| of which domains, mobile apps | 4, 2 | same |
| excluded categories quoted | 3 lists (web, mobile, platform) | `scope.md` section 2, read 2026-12-09 |
| asset rows in the compiled ledger | 4 | `LEDGER.json` `.assets`, compiled from the 2026-12-09 scope file |
| scenario cells, and how many are terminal | 52, 0 | `LEDGER.json` `.coverage` |
| recon sheets held, and how many are mapped to an asset | 4, 0 | `recon/`, `STATE.md` section 1 |
| identities held | 0 | `STATE.md` section 3 |
| endpoints recorded, per domain | 0 | not started |
| leads, candidates | 0, 0 | `LEDGER.json` |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| whether the target may be worked | his open question about the signed-in HackerOne session decides it | his answer | his decision |
| the exclusion list's current text | the policy page returned navigation only in an anonymous fetch on 2026-12-10, so the list stands at its 2026-12-09 read | one read of the policy page in a client that renders it | a browser |
| the four recon sheets | they are raw, and none is mapped to one of the six assets or dated against this scope; the sheets also name findings that were never opened as candidates | one row per sheet naming the asset, the technique and the date | the lane's first pass |
| 6 in-scope rows against 4 ledger asset rows | the ledger was compiled from the 2026-12-09 scope file and has not been recompiled; which two rows the compiler drops is written nowhere | a recompile with the compiler's count printed beside the 6 | `scripts/` ledger compiler |
| the identity question for a report | no KYC is published on the page, and no account is recorded for this target | his answer, then one account owned by him with the hacker alias | his decision |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/IDOR-ADMIN.md`: IDOR-5 is a subresource hanging off another
account's user object, read by that user's identifier, and IDOR-6 is a check that names a container the caller belongs to
rather than the object - both are what a seller portal's object reads look like when the portal's own session is the
only thing being checked. `_knowledge/classes/knowledge/UPLOAD.md` carries the held lead: `recon/UPLOAD_SIGNATURE_LEAD.md`
is a signature question, and UPL-3 is the row where the handler takes the destination and the type from the client's own
fields.

Nothing on the target. Get his answer to the signed-in-session question first; if it is yes, run the S1 screen for
`seller.temu.com` (the portal with the most objects that belong to somebody) naming sources a to g of
`programmes/DUP-PLAN.md` with the date searched and the result. If it is no, this row is the whole record until he decides.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-10, with the distance from them today.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 6h P4, no object-level difference between two identities | park | the product ships a new object type or sharing feature | 0h spent; no identity exists |
| 48h, no candidate with a control case | park | a new release, or a new role/permission in the docs | 0 candidates; the clock has not started |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | `seller.temu.com`, the seller portal, named because it is the in-scope asset with the most objects that belong to somebody and `www.temu.com` carries 22 resolved reports against its 8 |
| Weak items kept | 4, the recon sheets, each weak because none names one of the six assets, none is dated against this scope, and `UPLOAD_SIGNATURE_LEAD.md` calls a lead a finding that was never opened as a candidate |

## 7. Change log

- 2026-12-10 - S0 set **done** by the S0 lane and this file opened, so the stage moves from "no ledger" to S1, blocked.
  Numbers: 6 in-scope rows, 3 exclusion lists quoted at their 2026-12-09 date, `named list`, W2, 2 abandon rows copied.
  Source: `https://hackerone.com/temu/policy_scopes` read 2026-12-10.
