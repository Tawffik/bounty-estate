# PIPELINE.md - ably

**Stage: S1 - Duplicate floor.** Set by the selection lane `agent-01M9ET6041JASAHD04SNP4KZFH` on 2026-12-10, checked
against `_knowledge/METHOD.md`. S0 is done from `programmes/ably/scope.md` (page read 2026-12-09).
**Programme folder:** `programmes/ably/`. **Type:** W2, with the Control API as a bounded W3 sub-lane.
**Ledger source:** none. `programmes/ably/` holds no `LEDGER.json`, so there is no cell count to quote and S5 has no
denominator yet.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | done | quotes with dates: 1 (policy read 2026-12-09, applying to reports on or after 2026-11-17); in-scope assets: 6 scope rows; wildcard or named list: `wildcard`; type named: W2; abandon numbers copied 2026-12-10 | `programmes/ably/scope.md`, `programmes/ably/FIRST-ATTEMPT-2026-12-10.md` |
| S1 Duplicate floor | not done | candidates with a DUPECHECK: 0 of 0; the screen has not been run on any class | `findings/*/DUPECHECK.md` (does not exist yet) |
| S2 Estate recon | partial | 81 recon sheets held and unmapped to any asset; hosts with a dated snapshot: 0 | `recon/` |
| S3 Endpoint inventory | not done | assets with an inventory: 0 of 6 | `ENDPOINTS.md` (absent) |
| S4 Identity map | partial | ways in: 2 (ably.com sign-in, Control API token); identities held: 2, both signed in 2026-12-10; object types mapped: 2 of 5 (app, API key - both measured 2026-12-10, both negative across accounts) | `programmes/ably/FIRST-ATTEMPT-2026-12-10.md` section 5.2, `programmes/ably/ATTEMPT-2026-12-10.md` |
| S5 Sweep | not done | no ledger, so no cells terminal | none |
| S6 Chains | not done | candidates with a chain file: 0; filed: 0 | `findings/` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope domains | ably.com, `*.ably.com`, control.ably.net, main.realtime.ably.net, realtime.ably.io, rest.ably.io, plus the functionally equivalent wildcards and customer CNAMEs | `programmes/ably/scope.md` |
| hosts, by technique | 0 dated; 81 raw recon files | `recon/` |
| assets with a surface inventory | 0 of 6 | none |
| endpoints recorded, per domain | 0 | none |
| identities held | 2 (account 111304 with app `eHHPPg`; account 111305 with app `jBRQWg`), both signed in 2026-12-10 07:35-07:37 EET | `_shared/ACCOUNTS.md`, today's sign-in |
| object types | 0 of 5 mapped (app, API key, channel and messages, account member and role, usage and metrics) | plan, section 5.2 |
| bundles read, with hash | 0 | none |
| third-party services named | 0 | none |
| internal endpoint strings found in client code | 0 | none |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| ~~account-level API keys~~ | **closed 2026-12-10**: scoped `read:app`+`read:key` tokens were created on both accounts, used, and revoked. No key exists on either account now | - | done |
| whether TOTP is enforced on token creation | measured 2026-12-10: no TOTP step on the token form; sign-in itself is TOTP-gated | - | done |
| class-level prior art | Ably publishes no report list and will not discuss other reports | the five-source screen in `programmes/DUP-PLAN.md` | the S1 screen |
| the 81 recon sheets | never mapped to an asset | map sheets to assets, one row per name with technique and date | S2 work |
| the service endpoints under a real key | no publish or subscribe has been attempted, so channel scoping is unmeasured. The plan's step 5 ("B's key against A's app") has no request form: a REST call carries no app identifier, the credential is the app | a REST and a realtime test each app can address only its own channels | the two identities, re-minted keys |
| a USD receiving rail | the programme pays; no account to receive exists in the estate | his setup | his decision |

## 4. The next action if this file is the only thing a new agent reads

The first pass is done and negative (`programmes/ably/ATTEMPT-2026-12-10.md`): two `read:app`+`read:key` tokens from two
accounts do not cross on the Control API. Do not re-run it. The next move is the **second pass** in section 5.3 of
`programmes/ably/FIRST-ATTEMPT-2026-12-10.md`: whether a token request signed by one app's key can mint a token for
another app, which is the shape that turns a key leak into message access. Before that, run the duplicate screen in
`programmes/DUP-PLAN.md` section 2 on that class and write it to `programmes/ably/findings/<candidate>/DUPECHECK.md`.

## 4.1 The next entry, written down and not run

**The question.** Can a token request signed by one app's API key mint a token for a *different* app? Concretely: does a
token request authenticated with `jBRQWg`'s key, naming `eHHPPg` as the target app or carrying `eHHPPg`'s key id in the
`keyName`, return a usable token for `eHHPPg`.

**What it would prove.** A `200` with a token that then reads `eHHPPg`'s channels or publishes into them is the Critical
shape: one tenant's key becoming another tenant's message access. The Control API negative above does not answer it,
because token issuance is a different surface with a different credential check, and it is the surface where a leaked
key actually converts into data.

**What it needs before it can run.** An app key on each identity, minted fresh: the scoped tokens from 2026-12-10 are
revoked and neither account holds a key now. That means creating and revoking credentials on his account a third time in
one morning, which is why it is not running tonight. When it does run, the same discipline applies: keys created for the
test, values held in page memory only, both revoked in the same session, and the revocation recorded in the attempt file.

**What a negative would look like.** `401` or `403` on the token request, or a token returned that then fails on
`eHHPPg`'s channels. Anything short of a token that reaches the other app's data is a negative and is recorded with the
controls that fired.

**Before the request goes out:** the duplicate screen on this class, written to
`programmes/ably/findings/<candidate>/DUPECHECK.md`. A verdict of UNKNOWN-CLOSED is not a pass.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-10. Distance today: P4 ran one class for about ten minutes
and produced a clean negative, so the 6h budget is not spent; 0 candidates carry a control case.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 6h of P4 with no object-level difference between two identities | park | Ably ships a new object type or a sharing feature | 0h of P4 |
| 48h with no candidate carrying a control case | park | a new release, or a new role or permission in the docs | 0 candidates |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | `GET https://control.ably.net/v1/accounts/erGMqA/apps` with account 111305's token (`404`, code `40400`), against the same request with account 111304's token (`200`, app `eHHPPg`) as the control. The planned path `GET /v1/apps/{id}` does not exist: it 404s for every caller |
| Weak items kept | 0 |

## 7. Change log

Newest first. One line per change: date, stage, the number that moved, and who moved it.

- 2026-12-10, S4, `bugbountyably-A-full` revoked on instruction (it had been rotated during the attempt and its new value
  was never captured, so it was orphaned). Account 111304 now holds zero access tokens. Searched `/memory`, the mirror,
  the repo and the vault for a stored value: none exists, so nothing is stale. Change log entry 4.1 written for the
  token-minting question, not run.
- 2026-12-10, S4, attempt run: object types mapped 0 -> 2 of 5 (app, API key), both negative across accounts; both
  scoped tokens revoked the same hour. Entry-point item corrected to the real path shape. Lane
  `agent-01M9ET6041JASAHD04SNP4KZFH`, record `programmes/ably/ATTEMPT-2026-12-10.md`.
- 2026-12-10, S1, file created: S0 recorded done (6 scope rows, `wildcard`, W2), access proven with two signed-in
  identities and one app each, S1 opened with 0 of 0 candidates screened, stop numbers copied. Selection lane
  `agent-01M9ET6041JASAHD04SNP4KZFH`, from `radar/BOARD.md` row 18, after Doctolib failed the technical filter.
