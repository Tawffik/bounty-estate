# PIPELINE.md - superdrug

**Stage: S3 - endpoint inventory.** Set by the method lane on 2026-12-07, checked against `_knowledge/METHOD.md`.
**Programme folder:** `programmes/superdrug/`. **Type:** W2, authenticated product with organisations and objects, with a
W1 feeder (the host estate) and a W4 sub (two mobile apps), `_shared/METHOD-LAYER.md` section 2.
**Ledger source:** `programmes/superdrug/LEDGER.json`, `zt-ledger/1`. The stamp is `compiled_at` in that file: read it there, never copy it here (it is a content hash, so the
file carries no compile timestamp). Freshness as it records it: the programme's scope page read 2026-12-06, 1 day against a 30-day limit;
the programme's state read 2026-12-05, 2 days against 14.

The stage is S3 because S0, S1 and S2 each carry the number that proves them and S3 does not: one domain of the estate has
a complete spec inventory and more than twenty have none. The S5 and S6 work below is real and is kept in its own rows. A
target is never promoted past a stage that cannot be marked done.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done** | scope page read 2026-12-06; 26 asset rows (12 Tier 1, 14 no tier) plus the `*.superdrug.com` and `*.savers.co.uk` wildcard rows; exclusion list quoted as clauses SD-EX-01 to SD-EX-16, with SD-EX-04, -06, -09 and -16 named in `programmes/_INDEX.md`; type W2 | `programmes/superdrug/SCOPE.md` (5,298 bytes) |
| S1 Duplicate floor | **done** for the 3 candidates on disk | 3 candidates, 0 without a `DUPECHECK.md`. The ledger's drift row says all 3 are absent from the state file's findings index: `F9-configuration-disclosure`, `S04-loyalty-search`, `healthera-session-outlives-signout` | `findings/*/DUPECHECK.md`, `LEDGER.json` `.drift` |
| S2 Estate recon | **done** | 617 certificate-transparency names, 95 resolving, each scope-marked against the live programme page; 35 ledger assets (26 scope rows, 3 candidates, 6 from notes); bundle counts per host: 68 JS bundles on the `www` home route, 30/20/1 across the WordPress estate; 4 bundles read line by line with byte counts | `01-recon/passive-assets-estate-inventory.md` (2026-12-05), `ASSET-MAP.md` (12,308 bytes) |
| S3 Endpoint inventory | **partial: 1 domain of 26** | api.superdrug.com: 351 paths and 413 operations live, 342 paths and 385 operations byte-identical in the March 2026 archive, 238 paths the storefront never calls, each named as unproven; `recorded / seen = 1` on that domain. The other assets have bundle-derived path lists (98 paths in the storefront bundles, 23 routes in the MVNO selfcare bundle, 93 path templates in the Android dex) and no row set | `01-recon/js-endpoints-2026-12-06.md` (12,530 bytes), `05-lanes/family-spec-and-inventory.md` |
| S4 Identity map | **partial** | 2 identities held (A and B, in the vault); 4 ways in: password login, OAuth2 `authorization_code`, `client_credentials` with `ovolab_android:secret` on `app.superdrug.com`, Entra External ID on the MVNO selfcare; object types mapped: user, cart, order, address, paymentdetails, wishlist, loyalty, subscriber | `05-lanes/family-occ-identity-and-objects.md`, `05-lanes/family-accounts-and-sessions.md` |
| S5 Sweep | **partial** | 9 of 455 cells carry a verdict (2.0%); 10 of 35 assets terminal; 10 leads. Request-level coverage is larger than the grid and is the number to trust: 379 anonymous requests (167 answered, 197 refused, 9 mapped but 501), 74 GET routes carrying a `{userId}` (55 owner-200, 19 owner-4xx for want of a populated object, 0 foreign 2xx), 81 requests across the 238 never-called paths with both controls satisfied and 0 edge blocks | `LEDGER.json` `.coverage`, `03-evidence/tier-1-occ-owner-matrix-2026-12-05.tsv`, `05-lanes/family-238-walk.md` |
| S6 Chains | **reached** | 13 findings. F10 filed by him from his own connection 2026-12-06, awaiting triage. Three drafts unsubmitted (F9, F11, F12), all three dead by clause (SD-EX-04, SD-EX-09, SD-EX-16). F1 parked on one customer field. F2, F3, F4, F6, F13 dead. F5, F7, F8 parked with no fixture | `02-findings/` in `Tawffik/superdrug-bounty` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope domains | 26 named rows plus 2 wildcard rows | `SCOPE.md`, `LEDGER.json` `.assets` |
| certificate-transparency names, resolving | 617, 95 | `01-recon/passive-assets-estate-inventory.md` |
| assets carried into the ledger | 35 (26 scope, 3 candidates, 6 from notes) | `LEDGER.json` `.coverage.assets` |
| assets with a surface inventory | 1 of 26 scope rows | `01-recon/js-endpoints-2026-12-06.md` |
| endpoints recorded, per domain | api.superdrug.com 413 operations over 351 paths; 0 recorded for every other domain | same |
| endpoints never called by the storefront | 238, named | `05-lanes/family-238-walk.md` |
| identities held | 2 (A, B) | `_shared/ACCOUNTS.md` |
| object types | 8 | `05-lanes/family-occ-identity-and-objects.md` |
| bundles read, with hash | 4, byte counts recorded; storefront build `main-ZELQIUYU.js` | `ASSET-MAP.md`, row 6 of `programmes/CAPABILITY-GAPS.md` |
| scenario cells | 455, 9 terminal, 446 open | `LEDGER.json` `.coverage` |
| assets with a terminal verdict | 10 of 35 | same |
| leads | 10 | `LEDGER.json` `.leads` |

The index row in `programmes/_INDEX.md` says 9 of 442 cells and 10 of 34 assets. The ledger says 455 cells and 35 assets.
The ledger wins; the index row is one recompile behind.

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| 25 of 26 scope assets have no `ENDPOINTS.md` row set | S3 is counted per domain and only api.superdrug.com has a specification read | one dated inventory per domain with `recorded / seen = 1` | the cloud browser and hand work; `katana` and `Schemathesis` are named in `_shared/CAPABILITIES.md` and not installed |
| 446 of 455 cells have no verdict | the grid counts classes per asset, and most assets have no inventory to sweep | an inventory per asset, then the sweep | same |
| both iOS apps and the Savers Android build | the Superdrug Android APK was read (93 path templates, the shipped order fixture); neither iOS package was opened, and the Savers build was not compared | a static read of each package | an iOS toolchain we do not have, named as a gap rather than worked around |
| the Savers brand (`sv`) | the base site is recorded dead in the ledger, and the 351-path spec is byte-identical across both brands, so the map exists and the surface was not walked | one anonymous walk as `sv` | a decision, then the browser |
| the healthcare cluster keyed by identifier | `videogp-api` returned 522 appointment records with no patient data; whether any record resolves by a caller-supplied id is untested | one record-shaped query with a foreign id | the browser; no tool gap |
| the MVNO order price path | `/order/create` pricing and the Braintree 3DS amount were never compared | one capture with a swapped `chosenPackageCode` and a foreign `promoCode` | the browser, and his decision, because it touches money |
| the grid and the request log disagree on coverage | 9 of 455 cells against 379 anonymous requests, 81 walk requests and 74 matrix routes, none of which are cells | reconcile the cell definition with the lane files | a ledger recompile |
| the W2 abandon numbers | not verified in this pass: S0 requires the six type answers and the two stop numbers copied into the ledger | a reader counts them in `SCOPE.md` and the ledger's S0 row | a recompile |
| the programme's required request headers are on no capture | `00-brief/PROGRAMME.md` lines 68 and 70 require a User-Agent containing `intigriti` and `X-intigriti-Username: 0xtefasoliman` on every request. Measured 2026-12-12: the harness's one request path sends `User-Agent: zero-track-harness/1 (authorised; in-scope host only)` and no such header (`zero-track-harness/bin/crawl.py` line 27), and `03-evidence/f9-configuration-disclosure-2026-12-05/F9-session-20-37-EET.json` contains 0 occurrences of `intigriti` and no User-Agent field. The transport itself can carry both: a local echo server received the UA and the header in a test run that night. So 2 of 2 required elements are missing from code and evidence, and 0 of 2 are missing from capability | add both headers to the single request path, then re-capture the F9 and F10 proof so the evidence is in the shape the programme requires | one change in `zero-track-harness/bin/` and one re-capture; his `@intigriti.me` session is needed for registration, not for the header |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/CACHE-DESYNC.md` (CACHE-1 to CACHE-4, and the two-path test that shows a stored copy rather than a header), `_knowledge/classes/knowledge/IDOR-ADMIN.md` for the two-account same-minute control the 238 paths need, `_knowledge/classes/knowledge/BUSINESS-LOGIC.md` (BL-1 coupon reuse, BL-2 a refund amount the client names), which is what an OCC cart route exposes, and `_knowledge/classes/knowledge/SQLI.md` for the sort and pagination parameters on the 238 list routes: CVE-2026-89113 is a SQL injection in out-of-the-box SAP Commerce code with the sort parameter as the entry (`S17`, `S18`, `S19` in the register), `_knowledge/GAPS.md` `K2` holds the open request for it on `hybris-occ` row 10, and no other file in this programme names the class.

Open `05-lanes/family-238-walk.md`, take the highest-value path among the 238 that the 81-request walk did not reach, and
write its `ENDPOINTS.md` row set for api.superdrug.com with method, path, what it takes to call it, what it returns, and
the last test with its date and status.

## 5. Stop numbers for this type

W2, copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-07.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 6h P4, no object-level difference between two identities | park | the product ships a new object type or sharing feature | the 74-route owner matrix found 0 foreign 2xx, so no object-level difference has appeared on those routes |
| 48h, no candidate with a control case | park | a new release, or a new role or permission in the docs | not met: 3 candidates on disk with duplicate checks, and F10 filed |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | `POST /authorizationserver/oauth/token` from the `app.superdrug.com` page context with `ovolab_android:secret` and `grant_type=client_credentials`: 200, `ROLE_CLIENT` and `ROLE_GUEST`, which is what made the 238 paths reachable |
| Weak items kept | 3. `F9-configuration-disclosure` dead on SD-EX-04 (verbose listing without sensitive information). `S04-loyalty-search` on disk and absent from the state file's findings index. `healthera-session-outlives-signout` on disk and absent from the same index |

## 7. Change log

- 2026-12-07: first file written by the method lane. Stage S3 set from `LEDGER.json` and `STATE.md` as read that day. The
  index row (9 of 442 cells, 10 of 34 assets) is one recompile behind the ledger (9 of 455, 10 of 35).
- 2026-12-12 04:25: the transport row added to section 3, measured rather than assumed: the required `intigriti` User-Agent and `X-intigriti-Username` header are absent from the harness's only request path and from the F9 session capture (0 of 2 in each), and a local echo test shows the transport can carry both, so the gap is one code change rather than a missing capability. `programmes/superdrug/00-brief/PROGRAMME.md` lines 68 and 70 are the requirement; `zero-track-harness/bin/crawl.py` line 27 is the UA that does not contain it.
