# PIPELINE.md - shopify

**Stage: S1 - the duplicate floor.** Set by the S0 lane on 2026-12-10, checked against `_knowledge/METHOD.md`.
**Programme folder:** `programmes/shopify/`. **Type:** W2, an authenticated product (staff roles and permissions on
`admin.shopify.com`, organisations on `partners.shopify.com`, stores and the objects inside them), with a W4 sub-lane (the
mobile apps, the apps installed from `apps.shopify.com`, Shop Minis and `github.com/Shopify/*`), per
`_shared/METHOD-LAYER.md` section 2 and the six answers written in `programmes/shopify/scope.md` section 5.
**Ledger source:** `programmes/shopify/LEDGER.json`. Its `compiled_at` is a content hash (`sha256:e10a7dd685456e93`), not a
compile time, so the dates are read from `.freshness`: the programme's scope page `read_at` 2026-12-09 against a 30-day
limit, the programme's state 2026-12-08 against 14. The scope was re-read 2026-12-10 and that read is not yet in the
ledger's freshness block.

S0 is done and S1 is not, so the target sits in S1. No request to a Shopify host is authorised by this file. S1 is the
screen that runs before the first hour of testing: one class has been screened and came back a duplicate, the rest
have not been screened at all.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done, 2026-12-10** | two quotes with dates: 2, both read 2026-12-10; in-scope assets: 24 rows (10 domains, 7 wildcards, 6 non-host rows, 1 source-code row), each with the page's sentence or an explicit "none"; excluded rows: 10; wildcard or named list: `wildcard`; type: W2 with the six answers; abandon numbers copied: 2 rows for W2 | `programmes/shopify/scope.md`, section "S0 - the record, read 2026-12-10" |
| S1 Duplicate floor | **partial: 1 class screened** | classes screened: 1, the admin-operations class, screened 2026-12-10 01:10-01:20, verdict **KNOWN-OPEN** (section 1a below quotes it). That class is closed as a duplicate, not as a negative. The other classes and the other 23 rows have no screen and no date | `programmes/shopify/DUPECHECK-admin-operations-2026-12-10.md` (10,113 bytes, landed byte-identical); section 1a below |
| S2 Estate recon | **partial: 0 of 24 assets** | 0 of 24 in-scope rows has a dated host list with a source per name. The folder holds `subdomains.txt`, `sitemap.txt` and `endpoints.txt` from earlier passes; none is a host snapshot with per-technique counts and none is dated against the 2026-12-10 scope | `programmes/shopify/recon/`, `SYSTEM-MAP.md` |
| S3 Endpoint inventory | **not done** | 0 of 24 assets has an `ENDPOINTS.md` row set. `endpoints.txt` is a path list, not an inventory with what each row takes and returns, so `recorded / seen` cannot be computed for any domain | to be written |
| S4 Identity map | **partial** | 4 identities named, 2 with a session (`+guest` with zero permissions and `admin:false`, `+org2` as owner of a second organisation), 1 without a session (the store owner, walled by hCaptcha on `accounts.shopify.com`); 10 surfaces `S1`-`S10` mapped with 1 disagreement `X1` and 4 gaps `G1`-`G4`; object types mapped with their owner field and the endpoint that returns them: 0 | `STATE.md` section 3, `SYSTEM-MAP.md`, `KNOWLEDGE.md` |
| S5 Sweep | **partial: 1 of 234 cells terminal (0.4%)** | the ledger's grid is `read`: 234 cells, 1 terminal, 233 open, 18 asset rows, 0 leads. `STATE.md` section 2 records three cells measured dead from both sides on 2026-12-08, which is a different number and is not reconciled here | `LEDGER.json` `.coverage`, `STATE.md` section 2 |
| S6 Chains | **not done** | candidates with a chain file: 0. Filed: 0. `attempts/2026-12-08-admin-authz-and-sidekick.md` is a measured dead day with a `dead` verdict, not a chain | `attempts/`, `findings/` |

### 1a. The admin-operations screen, as the DUPECHECK states it

`programmes/shopify/DUPECHECK-admin-operations-2026-12-10.md`, written 2026-12-10 01:10-01:20 EET by the lane that
ran it, before any request went out. Its verdict, quoted:

> **KNOWN-OPEN.** The mechanism is publicly reported on this programme (#409973, fixed 2020) and a subset of the same fields
> is still served to a zero-permission staff member in 2026 through a different operation on the same GraphQL backend.
> Dead per `DUP-PLAN.md` section 5: no paragraph arguing why ours is different.

Sources a to g of `programmes/DUP-PLAN.md`, each with the result the file records, all read 2026-12-10:

| Source | What it returned |
| --- | --- |
| a. the vendor's own fix trail | no public commit, closed SaaS; the disclosed summaries record #409973 as fixed in 22 months, so the fix trail says this operation class was fixed in 2020 |
| b. CVE and NVD | no CVE and no NVD entry for this class on Shopify; recorded as not applicable |
| c. public write-ups | class-level material only (persisted-query bypass write-ups, a Meta precedent); the persisted-operation path itself is not written up anywhere the screen could reach |
| d. the programme's disclosed reports | report pages do not render without a session, so read through public mirrors: 476 disclosed reports, and six precedents tabled, #409973 being the same mechanism on the same asset type returning a superset of the fields our capture returned, paid, and four more paid or disclosed of the same shape |
| e. the vendor's public issue tracker | nothing on a Shopify repository, and the admin SPA is not public; recorded as not applicable |
| f. our own record | `submissions/_SUBMITTED.md` carries no Shopify row and `programmes/shopify/` has no finding beyond its README; no self-duplicate and no prior submission |
| g. sister programmes | not applicable: one programme on Shopify's own platform |

Two things in that file a reader must not lose. **Its stated gap:** "The signed-in disclosed list was **not** read: this
screen was run without a browser, and HackerOne serves report bodies only to a session." The file argues the verdict does
not rest on that set being complete, because it rests on #409973 being public on the same asset with a superset of the
fields, plus two programme rules that close the shape independently. **What would change the verdict:** "a persisted
operation returning data about a shop the session is **not** a member of, with the owner's own fetch of the same object as
the control". That is the M1 cell another lane holds as of 2026-12-10, and it is the only thing on this target that is
open.

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope rows | 24 | `scope.md`, S0 section, read 2026-12-10 |
| of which domains, wildcards, non-host rows, source code | 10, 7, 6, 1 | same |
| out-of-scope rows | 10 | same |
| asset rows in the compiled ledger | 18 | `LEDGER.json` `.assets`, compiled from the 2026-12-09 scope file |
| scenario cells, and how many are terminal | 234, 1 | `LEDGER.json` `.coverage` |
| identities named, and how many have a session | 4, 2 | `STATE.md` section 3 |
| surfaces mapped | 10 | `SYSTEM-MAP.md` |
| object types mapped | 0 | not started |
| hosts, by technique | not counted: no snapshot exists | `recon/` |
| endpoints recorded, per domain | 0 | `endpoints.txt` is a path list only |
| leads, candidates | 0, 0 | `LEDGER.json` |
| classes screened for duplicates, and the verdict | 1 (admin operations), KNOWN-OPEN | `DUPECHECK-admin-operations-2026-12-10.md`, section 1a |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| the duplicate floor, for every class but one | the admin-operations class is screened and is a duplicate (KNOWN-OPEN), so that route is closed on evidence. No other class and no other asset has a screen or a date, so nothing else on this target may be tested yet | sources a to g of `programmes/DUP-PLAN.md` named with the date searched and the result, per asset and class | the platforms' own search and the programme's disclosed list |
| the signed-in disclosed list for Shopify | the admin-operations screen read the disclosed reports through public mirrors, and the file records that the signed-in list was not read; a report visible only to a session would not appear in those mirrors | one signed-in read of the disclosed reports, which is also the question he has not answered about his session | his decision, then a browser |
| 24 in-scope rows against 18 ledger asset rows | the ledger was compiled from the 2026-12-09 scope file and has not been recompiled against today's read; which wildcard and non-host rows the compiler drops is written nowhere | a recompile, with the compiler's own count printed beside the 24 | `scripts/` ledger compiler |
| the owner session (`G1`) | nothing that pays can move without it: the programme pays for a staff member escalating to a Sensitive Permission or reaching buyer PII, and the identity we hold has no permissions at all | a browser path where `accounts.shopify.com` does not challenge, then the `Customers` and `Orders` operations captured as the owner and replayed from `+guest` | the owner's go-ahead and a browser path |
| the object model | 0 object types carry an owner field and the endpoint that returns it, so S4's done-criterion cannot be met and a P4 hour has nothing to compare between two identities | one row per object type, from the bundle and the admin's own calls | a session with a permission |
| developer test apps inside four wildcards | `*.shopifycloud.com`, `*.shopifysvc.com`, `*.shopify.io` and `*.shopifykloud.com` are in scope as wildcards and out of scope where the host is a test or third party app, decided per host by email | one email to `bugbounty@shopify.com` naming the hosts we intend to touch, or a per-host record of why it is not a test app | `bugbounty@shopify.com` |
| the payout disagreement | the policy's calculator table and the HackerOne rewards summary publish different ranges for Medium, High and Critical, both read 2026-12-10 | nothing in S0 or S1 depends on it; the calculator is the authority the policy names | none yet |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/IDOR-ADMIN.md`: IDOR-7 is a permission rule that names the
object's creator as an alternative to container membership, which is the shape a staff role on `admin.shopify.com` takes
when it reaches the objects inside a store; IDOR-6 is a check that names a container the caller belongs to rather than
the object, which is what an organisation-wide permission on `partners.shopify.com` would be; and ADMIN-3 is one write
route that reads the object's protection lock while its twin on the same path does not, which is the twin-route
comparison this file's 234 cells ask for. `_knowledge/classes/knowledge/MASS-ASSIGNMENT.md` carries MA-2, a role field
bound by an unfiltered merge on the same route as the profile, which is the mutation to look for once a store session
exists.

Nothing new on this target. The admin-operations class is closed as a duplicate on evidence, and the next cell, M1, is held
by another lane as of 2026-12-10, so a second lane opening a cell on this surface is how a target gets worked twice. The
work this file owes is not a cell: put the next unscreened class through sources a to g of `programmes/DUP-PLAN.md` with
the date each was searched and the result, and read the signed-in disclosed list when he answers the session question. No
request to a Shopify host before that record exists.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-10, with the distance from them today.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 6h P4, no object-level difference between two identities | park | the product ships a new object type or sharing feature | 0h of P4 spent under this file; the 2026-12-08 attempt is 35 minutes and predates it |
| 48h, no candidate with a control case | park | a new release, or a new role/permission in the docs | 0 candidates; the 48h clock starts at the first hour of testing, which S1 has not authorised |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | the staff-permission surface on `admin.shopify.com` reached as the `+guest` identity, measured against the programme's own paying sentence: escalation to Manage Settings, Manage Payment Settings or Themes |
| Weak items kept | 3, all from 2026-12-08: `SYSTEM-MAP` `S2`, `S5`/`S6` and `S7` were measured dead from both sides while the only identity held had zero permissions, so each is weak for the same reason, a refusal to a permissionless staff member is not a refusal to a staff member holding the permission. They are kept in `attempts/2026-12-08-admin-authz-and-sidekick.md` and become testable again once `G1` or `G2` exists |

## 7. Change log

- 2026-12-10 - S0 set **done** by the S0 lane and this file opened, so the stage moves from "no ledger" to S1. Numbers: 24
  in-scope rows, 10 excluded rows, `wildcard`, W2, 2 abandon rows copied. Sources: `https://hackerone.com/shopify/policy_scopes`
  and `https://bugbounty.shopify.com/policy.md`, both read 2026-12-10.
- 2026-12-10 - S1 corrected from "not done, 0 of 0" to **partial, 1 class screened**: the admin-operations class was
  screened at 01:13 and returned KNOWN-OPEN against HackerOne #409973 plus four more paid reports of the same mechanism, so
  it is closed as a duplicate rather than as an untested class. The number this row now carries is one class screened and a
  verdict, not zero.
- 2026-12-10 - the DUPECHECK landed at `DUPECHECK-admin-operations-2026-12-10.md`, byte-identical to the file the
  screen's lane wrote, and section 1a quotes its verdict and its sources a to g. Why: the row pointed at a report held
  outside the tree, and a duplicate check nobody can re-read is a memory.
