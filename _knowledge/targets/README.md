# _knowledge/targets - where each target actually is

One file per target, at `_knowledge/targets/<target>/PIPELINE.md`, holding the stages of `_knowledge/METHOD.md`, the state
of each, the counts that prove it, and what is still dark. It is the answer to "where did we stop", and it is what a fresh
agent reads after a chat reset instead of walking the domain again.

This directory does not hold target data. The scope, the assets, the endpoints, the evidence and the findings stay in
`programmes/<target>/`, which is where `_shared/OWNER-RULES.md` rule 471 puts them. A ledger row that needs a number
points at the file that holds it; it never copies the number into prose where it will drift.

Programme-by-class facts are not here either. `programmes/<target>/KNOWLEDGE.md` holds them, claimed by the lifecycle
lane on 2026-12-07 for exactly that reason: one place for what the programme has shown class by class, so a ledger does
not start carrying it one target at a time. A ledger row that needs one points at that file.

**How a stage is set.** The stage is the lowest stage in `_knowledge/METHOD.md` that is not done. Whoever sets it has read
the programme's `STATE.md` and its `LEDGER.json`, and writes the number that proves the stage is done, with the date it
was counted. A stage with no number is not done, and a target is never promoted past one.

**No file, no stage.** A programme without a ledger has not entered the pipeline. Its row below says so, and the row is
the whole record until someone opens the file.

## The estate, as read on 2026-12-07

States are as recorded in `programmes/_INDEX.md` and each programme's `LEDGER.json` on that date.

**Two rows were corrected on 2026-12-11** because a row and a file disagreed, and the file wins: `cloudinary` was listed at S0 with "the scope page was never read" while its own pipeline table records the scope read on 2026-12-07 and S2 as the first stage not done; `vercel` was listed at S3 with 8 of 247 cells while `LEDGER.json` says 8 of 312, and it had no `PIPELINE.md` at all, so `scripts/lane-brief.py` was telling a vercel lane it was on S0. The vercel pipeline file is written from the programme's own files and names the row it replaces. Where the index says the
scope page was never read, the target is in S0 no matter how much recon it holds: that is the pipeline inverted, S2 work
with S0 undone, and it is the pattern this directory exists to make visible.

| Target | Stage | What is dark | Next action | Ledger |
| --- | --- | --- | --- | --- |
| `wordpress-plugins` (Wordfence) | **S3**, with S5 partial | 0 of 34 assets has an endpoint inventory; 12 of 442 cells carry a verdict (2.7%); the ledger names 2 unclassified surfaces | [PIPELINE.md](wordpress-plugins/PIPELINE.md) | yes |
| `superdrug` (Intigriti) | **S3**, with S5 partial | [PIPELINE.md](superdrug/PIPELINE.md): 9 of 455 cells carry a verdict (2.0%); 10 of 35 assets terminal; 446 cells unmeasured, which is not the same as 446 tested and clean; 25 of 26 scope assets have no endpoint inventory | write the `ENDPOINTS.md` row set for api.superdrug.com from the 238 never-called paths | yes |
| `aiven` (Bugcrowd) | **S2**, with one candidate at S6 | [PIPELINE.md](aiven/PIPELINE.md): 0 of 16 assets has a dated host snapshot; the 139 recon sheets are raw and unmapped; the ledger's grid is `unknown`, so S5 has no denominator; the $25,000 CTF is not started | map `recon/` to the 16 assets, one host row per name with technique and date | yes |
| `gitlab` (HackerOne) | **S6**, held on his decision | the Maven candidate's design question is unanswered and his Signal is 1.0 | decide: file as a design question, re-scope, or close | yes |
| `mattermost` (Bugcrowd) | **S2**, with S6 reached | [PIPELINE.md](mattermost/PIPELINE.md): 6 of 17 components reviewed, 0 with the four answers; 0 of 273 cells; three Agents items parked on a licence; 14 stills named in MM1 and MM2 exist nowhere | add the eleven unreviewed components to `assets.md`, starting with Playbooks | yes |
| `vercel` (HackerOne) | **S2**, with S3 and S5 partial | [PIPELINE.md](vercel/PIPELINE.md), written 2026-12-11 from `LEDGER.json` (`sha256:af2460c0f2fd784e`): 8 of **312** scenario cells carry a verdict (2.6%), 304 never touched, 0 asset verdicts across 24 assets, 0 candidates on disk; S2's gate is unmet because 173 host names carry no technique or dated response | close the S2 gate first: a dated host snapshot with technique and response per row, then the S3 `recorded / seen` measurement; the cell grid resumes after that | yes |
| `mcp-use` (GHSA) | **S6**, held on his decision | the only return is an advisory, $0 | decide whether to file at all | yes |
| `cloudinary` | **S2** | [PIPELINE.md](cloudinary/PIPELINE.md) table: S0 done (`scope.md`, read live 2026-12-07 02:46 EET, five hosts, two named exclusions), S1 done (`EXCLUSIONS.md`, 1 clause, 0 bars), **S2 recon partial** (85 files under `recon/`; `_shared/TARGET-STRUCTURE.md` reads 5 of 6 parts), S3 endpoints partial (no join against a published contract), S4 not started | close the S2 gate: the sixth structure part, then a dated host row per name with technique and response | yes, with no cell count |
| `shopify` (HackerOne) | **dropped 2026-12-10** | [PIPELINE.md](shopify/PIPELINE.md): S0 done 2026-12-10, 24 in-scope rows, 10 excluded rows, `wildcard`, W2, from `programmes/shopify/scope.md`; the admin-operations class is screened and **KNOWN-OPEN** (a duplicate of HackerOne #409973 and four more), every other class unscreened, 0 of 24 assets has a dated host list, 1 of 234 cells is terminal | screen the next class against sources a to g of `programmes/DUP-PLAN.md`; the next cell, M1, is with another lane | yes |
| `automattic` (HackerOne) | **S0** | desk notes only; section 8 of the state file decides eligibility and there is no safe-harbour clause | read section 8 before any request | yes |
| `litellm` (HackerOne VDP) | **S0** | the VDP page was never read; 0 of 364 cells | settle whether the source asset pays at all | yes |
| `make-com` (self-run) | **closed 2026-12-10** | desk notes only; no account | sign in, then the safe-harbour question to `bounty@make.com` | yes |
| `temu` (HackerOne) | **S1**, blocked on his decision | [PIPELINE.md](temu/PIPELINE.md): S0 done 2026-12-10, 6 in-scope rows, `named list`, W2, and the page gives no authorising sentence for any of the six; S1 is blocked on whether his signed-in HackerOne session counts as a read | his answer, then the S1 screen for `seller.temu.com` | yes |
| `ably`, `doctolib`, `capital`, `rowi`, `ssv`, `tiktok`, `volkis` | **S0** | recon sheets exist and the scope page was never read | read the scope page, write `scope.md` | yes |
| `swisscom` (self-hosted, portal) | **S0 done**, S1 partial | [PIPELINE.md](swisscom/PIPELINE.md): 133 in-scope entries and 79 out-of-scope, 6 brands in both lists so out-of-scope wins on those, 19 entities; 0 of 1,729 cells; no account and nothing run | his word on registration (ID with a machine-readable zone plus bank details) and on how a second tenant or role is obtained | yes |
| `perlego` (email route) | **S0 done** | [PIPELINE.md](perlego/PIPELINE.md): policy read in full 2026-12-10, `*.perlego.com` and `*.perlego.ai`, no safe harbour and an explicit legal-action clause, ceiling $1,000 short of a critical; 0 of 39 cells; no account and nothing run | his word on a dedicated testing account and a paired second one | yes |
| `okx` (HackerOne/OKG) | **S1**, S0 done 2026-12-07, **closed NO-GO** 2026-12-07 15:45 | [PIPELINE.md](okx/PIPELINE.md): 1 of 2 candidates carries a DUPECHECK; the module census is unwritten; the closure is the lane's own exhaustion verdict in `programmes/okx/STATE.md` section 0, not measured cells | none: the target is exhausted, and the sheets and the duplicate-floor work stay as material | yes |
| `ankr` | **S0** | audit material with no programme | decide whether an audit is a target at all | yes |
| `apify-mcp-server`, `open-webui`, `mobile-mcp` (GHSA) | **S0** | intake only, $0 | decide which one gets a lane first | no |

**Four rows moved on 2026-12-10, and the rest of this table is still the 2026-12-07 read.** `shopify` was dropped and
`make-com` closed, both on main's word of 2026-12-10; neither is a live target and no lane should pick either up. `temu`
was taken through S0 by the S0 lane on 2026-12-10. `swisscom` and `perlego` were added the same day, each with a
`PIPELINE.md` and a `STATE.md` written from the programme's own documents. Every other row is as it was read on
2026-12-07 and has not been re-checked, so a reader must not take this table as a statement about the tree on any later
date.

## Adding a target

1. Copy `_TEMPLATE.md` to `<target>/PIPELINE.md`, fill S0 only, and set the stage to S0.
2. Claim `_knowledge/targets/<target>/PIPELINE.md` in `_knowledge/LANES.md` if the row does not exist yet.
3. Add the row above, with the date you read the programme's `STATE.md` and `LEDGER.json`.
4. Move the stage only when the number that proves it is written in the file.

**A profile is written on demand, not as inventory.** `_knowledge/targets/<target>/PROFILE.json` exists for a target
that has entered a day's work and for no other reason. On 2026-12-10 the tree held ten profiles against thirty-six
programme directories, and the rest carry a `scope.md`, a `scope.json` and a `LEDGER.json`, which is enough to start the
day one of them is picked. A profile written for a target nobody is working is inventory, not leverage: nobody re-reads
the programme's page to check it, so it is a claim with no reader, and the lane that does pick the target re-derives it
anyway. A lane that picks a target writes its profile in the same commit as its first attempt, from the sources it has
just read. The shape a profile takes is `scripts/target-methodology.py` - its docstring and its emitters are the
specification, and this file does not restate them.

## The pool this estate was selected from, and the selection data behind it

Neither is a target, so neither is in `programmes/`, and both are the reason a lane that resets can conclude the pool
was never built. They are read here, once.

| What | Where | State, read 2026-12-07 | What is unfinished |
| --- | --- | --- | --- |
| The WordPress zero-CVE pool, classified and ranked | `Tawffik/bounty-research`: `census/zero_cve_1k_plus.csv` (the pool, 3,097 rows), `census/pool.csv` (the ledger, 26 columns), `census/TARGETS.md` (the index generated from it), `census/RULES.md` (the rule behind every value) | 3,097 plugins with 1k+ installs and no CVE matched, built 2026-12-02 from the WordPress.org plugin API (81,283 open plugins) joined with CVE.org `cvelistV5` (435,993 CVEs). Of the 3,097: 1,881 live, 1,216 dead (no upstream release in the 12 months before 2026-12-06), 199 in the band where Wordfence pays full bounties (25k+ installs), 1,682 class-dependent | **3,097 of 3,097 rows are `dup_status = unchecked` and `untouched`.** The pool's own README calls "no CVE matched" an upper bound, so no row may be promoted without the duplicate gate in `programmes/DUP-PLAN.md` |
| The radar board and the selection data | `Tawffik/radar-data`: `board.json`, `census/next10.csv`, `census/market.md`, `census/census.json`, `queue_intake.md` | `board.json` last generated 2026-12-05 21:14 EET: 54 sources, 0 failed, 5 queue, 5 queue_b, 5 wp_candidates, 23 silent patterns, 4 payouts, 4 bench. `next10.csv` ranks ten targets with payout band, duplicate risk and Egypt eligibility per row. `market.md` is the platform and Wordfence crowding snapshot of 2026-12-02 | The board's own funnel is `sent 1388, opened 0, acted 0, triaged 0, submitted 0`, so the feed has never produced a submission. Both repos stop at a ranked list: neither records which target was chosen and why |
| The platform work: which platforms pay an Egypt resident, how big each one is, and what is already ingested | `_shared/MONEY-RAIL.md` (six platforms, rails and tax forms, read 2026-12-06), `Tawffik/radar-data`: `census/market.md` (open and paying counts with median top reward, read 2026-12-02), `_ingest/` (HackerOne, Bugcrowd, Intigriti, YesWeHack scopes as hashed JSONL, 24h cadence), `_knowledge/economics/PROGRAMMES.md` (money per submission, read 2026-12-07), `radar/sources/platform-sources-2026-12-11.md` (the sources not yet in the tree, and the index of all of the above) | A lane that resets asks "which platform should I be on, and can I be paid" and cannot answer it from the radar alone. These files answer it: four platforms are ingested daily, eight have a proven Egypt payout route, and the payout rails are read from the platforms' own pages rather than assumed | Egypt eligibility and payout rails for every platform outside those eight, signup friction as a comparable number, and scope size for Cantina (its payout route and HackenProof's were read on 2026-12-12 and are now MONEY-RAIL rows). `platform-sources-2026-12-11.md` lists exactly what is unread |

**The targets that were actually chosen are the ones with a `PIPELINE.md` above**, and the reason for each is in its
programme's `STATE.md`. Nothing in the pool, the board or this repo marks three pool rows as selected, so a selection is
re-derived by the next lane unless it is written in the table above with its reason.

**A lane that picks the next target adds its row above in the same commit**, naming the pool row or the board row it
came from and the reason. A selection that exists only in a message is the defect this section closes.
