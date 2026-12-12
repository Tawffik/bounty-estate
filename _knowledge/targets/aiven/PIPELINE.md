# PIPELINE.md - aiven

**Stage: S2 - estate recon.** Set by the method lane on 2026-12-07, checked against `_knowledge/METHOD.md`.
**Programme folder:** `programmes/aiven/`. **Type:** W2, authenticated product (console, organisations, projects, service
users), with a W4 sub (the two in-scope GitHub orgs and the packages they publish) and a CTF that is not a web target.
**Ledger source:** `programmes/aiven/LEDGER.json`, `zt-ledger/1`. The stamp is `compiled_at` in that file: read it there, never copy it here, and note it is a content hash rather than a compile timestamp.
Freshness as it records it: the scope page read 2026-12-06, 1 day against a 30-day limit; the programme's state has **no
read date** and the ledger marks it stale.

Why S2 and not S6, when one package is complete: S2 is counted per in-scope domain, and 0 of the 16 in-scope assets has a
dated host snapshot with per-technique counts. The 139 recon sheets are raw and unmapped, and `READINESS.md` records that
the pass that would have mapped them was blocked rather than empty. The Valkey package is real and is kept in the S6 row.

## Why this target, recorded 2026-12-07

Aiven is the December pick, and the reason was in two files and in neither of them as a decision:

- **It is the one programme where the whole pipeline has closed on a real target.** The S6 row below records a package
  with a report, a `repro.sh` that asserts and exits 0 only if the claim holds and deletes its own service, a video, a
  DUPECHECK (`UNKNOWN-CLOSED`) and a band of P3 4.9, and the owner's filing decision was taken on 2026-12-07: not to be filed. No other programme in this
  directory has that.
- **It was the closest row in the estate to a filed report**, in the registry's own words for the programme watch lane
  (`_knowledge/LANES.md`). That sentence became history on 2026-12-07: he refused the package (`programmes/aiven/STATE.md`,
  decision row), `_QUEUE.md` AV-1 is `dropped`, and the lane carries no active target. The pipeline work stands; the
  filing does not, and re-opening AV-1 is not available to a lane.

What is *not* recorded anywhere: the comparison that rejected the alternatives. If the pick was a comparison, the losing
candidates and the reason each lost are still only in a message. The next lane should add them here rather than re-run
the comparison, and the pool rows that fed it are `Tawffik/bounty-research`'s census and `Tawffik/radar-data`'s
`census/next10.csv`, both named in `_knowledge/targets/README.md`.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done** | scope page read 2026-12-06; 16 in-scope asset rows (10 database services, plus `console.aiven.io`, `aiven.io`, `help.aiven.io`, `api.aiven.io`, `regatta.aiven.io`, and one own-services row for `*.aivencloud.com`); out-of-scope list quoted: Aiven Runtime, Apache Flink (removed July 2026), the aquarium, uptime, video, events, ideas and support hosts, `*.aiven.fi`, `*.avns.net`, `github.com/Aiven-Labs`, customer services, the contact form, partner interfaces; `named list`; type W2 | `programmes/aiven/SCOPE.md` (4,528 bytes), `READINESS.md` section 2 |
| S1 Duplicate floor | **done** for the one filing candidate | 3 candidates on disk; 1 with a `DUPECHECK.md` (`valkey-migration-host-filter`, UNKNOWN-CLOSED); the other two are closed negatives and need none | `findings/valkey-migration-host-filter/DUPECHECK.md`, `findings/idp-and-service-credential-boundary/RESULT.md` |
| S2 Estate recon | **partial: 0 of 16 assets** | 139 recon files from `targets-recon-results @ a9b7845`, moved into the folder 2026-12-05, still raw; host count unknown; the technique plan (certificate transparency, passive DNS, archives, code search) is written down and was not run in the pass that wrote it; 3 sheets were deliberately not copied because they carry a live-looking credential | `recon/`, `recon/REDACTED.md`, `READINESS.md` section 8 |
| S3 Endpoint inventory | **not done** | no `ENDPOINTS.md`; the API and console route sets are named as the priority and never inventoried | to be written |
| S4 Identity map | **partial** | 1 identity implied by the Valkey replay, which creates and deletes its own service, and not recorded in `_shared/ACCOUNTS.md` as far as this file checked; 6 object types named in the closed IdP pass: organisation, project, service user, service, authentication method, access certificate | `findings/idp-and-service-credential-boundary/RESULT.md` |
| S5 Sweep | **not measurable** | the ledger's grid is `unknown` with `cells: null`, so there is no denominator; 0 cells terminal; 0 leads | `LEDGER.json` `.coverage` |
| S6 Chains | **reached** | `valkey-migration-host-filter`: report, `repro.sh` that asserts and exits 0 only if the claim holds and deletes its own service, `VIDEO.md` pointing at Drive `1AZH5BMALqK-xWmvoSf8yVy0NVf6TUmN0`, DUPECHECK UNKNOWN-CLOSED, band P3 4.9, refused by his decision 2026-12-07 - the proof stands as evidence and nothing here is fileable. Open disputes: service-type identification, where the dial runs, C:L, and DNS versus egress | `findings/valkey-migration-host-filter/` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| in-scope domains | 16 | `SCOPE.md`, `LEDGER.json` `.assets` |
| hosts, by technique | not counted: no snapshot exists | `recon/` |
| recon sheets held | 139 | `STATE.md` section 1 |
| assets with a surface inventory | 0 of 16 | no `ENDPOINTS.md` |
| endpoints recorded, per domain | 0 | same |
| identities held | 1, implied and unrecorded | `findings/valkey-migration-host-filter/repro.sh` |
| object types | 6 | `findings/idp-and-service-credential-boundary/RESULT.md` |
| bundles read, with hash | 0 | not started |
| third-party services named | 0 recorded | not started |
| scenario cells | none: grid `unknown` | `LEDGER.json` `.coverage` |
| leads | 0 | `LEDGER.json` `.leads` |
| candidates on disk | 3 (1 filing candidate, 2 closed negatives) | `findings/` |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| the class grid | the ledger records `grid: unknown`, `cells: null`, so S5 has no denominator and no coverage number can be quoted | a grid compiled per asset | the ledger's compiler (`scripts/zt_gate.py`) and a state file with a read date |
| the 139 recon sheets | they are raw, and the pass that would map them was blocked: `READINESS.md` records "the fetch was blocked, not empty" | one host row per name with technique and first-seen date, against the 16 assets | the cloud browser for the first pass; no external tool needed |
| the $25,000 CTF | not started. It needs his go-ahead because it is a different kind of work | read the CTF rules for the exact host, what counts as the flag, and what the report must contain | his decision |
| the GitHub org scope | `Aiven-Open` and `Aiven` are in scope, `Aiven-Labs` is not, and no repo census exists | a package census across the two orgs, then the W4 read | code search and `web_fetch`; `semgrep` is not installed |
| accounts | the replay implies one Aiven account; nothing is recorded | the identity and its role in `_shared/ACCOUNTS.md` | the vault |
| scope provenance | `BugBountyCI/scope/authoritative_scope.yaml` carries its own caveat, that the labels were copied from legacy files and not re-verified. The live read in `SCOPE.md` of 2026-12-06 is the authority | one read of the programme page per pass | the browser |
| two closed negatives, four untested items | the IdP pass left the Kafka access certificate, credentials issued before a downgrade, application users and SCIM users untested | one test per item | the browser and an account |
| freshness of the state file | `STATE.md` carries no read date and the ledger marks it stale | a read date in `STATE.md` | the lane |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/SSRF.md`: SSRF-2 is the row where a monitoring check is a fetcher with a caller-chosen host, path and headers, which is the shape C61 took on our own run here against the advanced-parameter migration host, and SSRF-1 is the redirect shape. Where the work reaches the console rather than a managed service, `_knowledge/classes/knowledge/IDOR-ADMIN.md` carries ADMIN-1 (an unauthenticated management endpoint beside the product that mints a cloud credential) and ADMIN-2 (a console restricted by where it is deployed rather than by who is asking).

Re-read `recon/CLEAN_RECON.txt` and the `_2026-11-23` sheets, and write one host row per name in `recon/` with technique
and first-seen date, checked against the 16 assets in `SCOPE.md`.

## 5. Stop numbers for this type

W2, copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-07.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 6h P4, no object-level difference between two identities | park | the product ships a new object type or sharing feature | the closed IdP pass found no role differential across three roles on four questions, which is the only object-level comparison on the record |
| 48h, no candidate with a control case | park | a new release, or a new role or permission in the docs | not met: one candidate with a replay exists |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | the Valkey service creation form's `user_config.migration.host` field on `console.aiven.io`: it refuses `localhost` and three obfuscations of `127.0.0.1` and accepts `169.254.169.254`, and the service dials what it accepts |
| Weak items kept | 3. `valkey-migration-host-filter` awaits the owner's filing decision. `idp-and-service-credential-boundary` closed negative with four untested items. `mcp-aiven-blocklist-bypass` closed on a public PR dated 2026-05-12 and exclusion AV-EX-07 |

## 7. Change log

- 2026-12-07: first file written by the method lane. Stage S2 set from `LEDGER.json`, `STATE.md` and `READINESS.md` as read
  that day. The estate table in `_knowledge/targets/README.md` said S3 for this target; it is corrected to S2, because no
  asset has an inventory and no domain has a dated host snapshot.
