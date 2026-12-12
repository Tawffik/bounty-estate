# PIPELINE.md - mattermost

**Stage: S2 - estate recon.** Set by the method lane on 2026-12-07, checked against `_knowledge/METHOD.md`.
**Programme folder:** `programmes/mattermost/`. **Type:** W5, self-hosted server product, with a W4 sub because 13 of the
17 in-scope components are bundled plugins, which are distributed code. Mattermost is the worked W5 case in
`_shared/METHOD-LAYER.md` section 2.
**Ledger source:** `programmes/mattermost/LEDGER.json`, `zt-ledger/1`. The stamp is `compiled_at` in that file: read it there, never copy it here, and note it is a content
hash rather than a compile timestamp. Freshness as it records it: the scope page read 2026-11-30, 7 days against 30; the programme's state read
2026-12-06, 1 day against 14.

Why S2 and not S5, when a finding has already been filed: S2 is counted per in-scope domain, and on this type the domain is
the component. Six of 17 components have a review with file:line notes, and none has a component row carrying the four
answers (auth model, what it talks to, render split, bundle hash and date). `STATE.md` section 1 says it plainly: "No recon
sheets: this programme was never enumerated from outside." The six packages are real and are kept in the S6 row.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | **done** | scope page read 2026-11-30, live re-read 2026-12-06 and quoted in each package; 17 scope rows (4 core components, 13 bundled plugins); bands P1 $2,000 / P2 $750 / P3 $300 / P4 $150; type W5 | `programmes/mattermost/scope.md` (3,269 bytes) |
| S1 Duplicate floor | **done** | 6 packages, each carrying a duplicate search and the programme's published words with a read date. `boards-addmember-guest-schemeadmin` carries no `DUPECHECK.md` and is below the bar by the lane's own verdict, so it is not a filing candidate | `reports/`, `findings/README.md` |
| S2 Estate recon | **partial: 6 of 17 components** | 6 components reviewed at pinned versions (Mattermost Server 12.1.1, Playbooks 2.12.1); 7 note files with file:line evidence; 13 plugins swept in a local lab; 0 components with a row carrying the four answers. Host count does not apply: one cloud instance, `bugcrowd-tawfik-2026.cloud.mattermost.com` | `assets.md` (1,355 bytes), `notes/` |
| S3 Endpoint inventory | **not done** | no `ENDPOINTS.md`; the Playbooks routes are recorded inside the six reports, not as an inventory | to be written |
| S4 Identity map | **partial** | 2 identities (`tawfiksoliman`, system_admin; `zzmember3`, system_user); 8 object types named across the packages: team, channel, post, playbook, run, file, webhook, broadcast | `reports/`, `STATE.md` section 3 |
| S5 Sweep | **partial** | 0 of 273 cells carry a verdict (0%); 4 of 21 assets terminal; 1 lead. The record names no class for those four verdicts, so no cell can hold them without inventing one | `LEDGER.json` `.coverage` |
| S6 Chains | **reached** | MM1 filed 2026-12-06 by his friend on `saeedo201` and answered Not Applicable 2026-12-07 11:19; MM2 to MM6 packages ready with queue rows `gated` for no proof file; 0 chain files, because each package is one finding rather than a chain | `reports/`, `findings/MM-1-webhook-url-from-public-playbook/SUBMITTED.md` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| components in scope | 17 (4 core, 13 bundled plugins) | `scope.md`, `LEDGER.json` `.assets` |
| components reviewed at a pinned version | 6 | `assets.md`, `notes/` |
| plugins swept in a local lab | 13 | `notes/2026-11-30-plugin-sweep-results.md` |
| assets with a surface inventory | 0 of 21 | no `ENDPOINTS.md` |
| endpoints recorded, per domain | 0 as an inventory; Playbooks routes only inside the reports | `reports/` |
| identities held | 2 | `STATE.md` section 3 |
| object types | 8 | `reports/` |
| scenario cells | 273, 0 terminal | `LEDGER.json` `.coverage` |
| assets with a terminal verdict | 4 of 21 | same |
| packages prepared | 6, of which 1 filed and answered | `reports/` |

The index row in `programmes/_INDEX.md` says 0 of 260 cells and 5 of 20 assets. The ledger says 273 cells and 21 assets,
with 4 terminal at asset level. The ledger wins; the index row is one recompile behind.

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| 11 of 17 components have no review | the 2026-11-30 pass covered six; the rest are named in scope and untouched | one component row each, with the four answers | the browser, and a licensed instance for the gated ones |
| three Agents items | license-gated: ambient auto-reply, semantic search, HTML artifact rendering need Enterprise Advanced. Untested, not clean | a licence | his decision; this is W5 stop trigger 2 |
| whether the cloud instance still exists | if it does not, none of the unfiled packages can be re-run | one request to the instance root | the browser, then a decision to recreate |
| 14 stills named in MM1 and MM2 | the figure lists name `f1-step1..7` and `f2-step1..7`, and they exist nowhere: not in the repo, not in the Drive folder | produce them from the videos, or correct the figure lists | `ffmpeg`, which we hold |
| the cell grid | 0 of 273 cells, and the four asset verdicts name no class | a recompile with the asset verdicts mapped to classes | the ledger's compiler |
| `boards-addmember-guest-schemeadmin` | no duplicate check; below the bar, so not a filing candidate | one duplicate search if it is ever promoted | ten minutes against `programmes/DUP-PLAN.md` |
| proof for MM2 to MM6 | the queue rows read `gated` for no machine-runnable proof | a replay per package, or filing with the evidence already held | his decision to file |
| the 13 plugins as component rows | swept in a local lab at pinned versions, with no per-plugin row and no version refresh since 2026-11-30 | one component row per plugin | the lab we already have |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/INJECTION-FAMILY.md`: INJ-1 and INJ-2 are the template rows, which is what a Go handler that renders a caller's value, and a filter that inspects raw text, both look like. `_knowledge/classes/knowledge/MASS-ASSIGNMENT.md` carries the same shape as MA-1 - a body bound whole - which is what the reserved post properties are, and `_knowledge/classes/knowledge/IDOR-ADMIN.md` holds the one-object two-account control the API v4 permission model needs.

Open `assets.md`, add the eleven components that have no review as rows, and fill the four answers for each from the live
instance. Start with Playbooks, whose routes are already recorded across the six packages.

## 5. Stop numbers for this type

W5, copied from `_shared/METHOD-LAYER.md` section 4 on 2026-12-07.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 4h, no reachable privilege boundary | park | a new plugin or integration ships | not met: privilege boundaries were reached on the guest boundary, on `handleAddMember` giving a guest `SchemeAdmin`, and on a webhook URL readable from a public playbook |
| paying surface behind an unobtainable licence | park | the payer accepts a licence-free path | met by Agents: the three gated items are parked on a licence, not on work |

## 6. Entry-point item and weak items kept

| Field | Value |
| --- | --- |
| Entry-point item this pass | the Playbooks playbook editor's webhook URL field on `bugcrowd-tawfik-2026.cloud.mattermost.com`, which a public playbook exposes to anyone who can read it |
| Weak items kept | 3. MM5's band is argued rather than inherited (the VRT row is BAC, privilege escalation, and the caller is already a team member). MM6's band is arguable (removal may be intended). `boards-addmember-guest-schemeadmin` is below the bar and has no duplicate check |

## 7. Change log

- 2026-12-07: first file written by the method lane. Stage S2 set from `LEDGER.json` and `STATE.md` as read that day. The
  estate table in `_knowledge/targets/README.md` said S5 for this target; it is corrected to S2, because no component has
  the four answers and the programme was never enumerated from outside.
