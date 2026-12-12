# PIPELINE.md - wordpress-plugins

> **Closed 2026-12-07 by rule 55: WordPress is not a target and no lane proposes it.** `_shared/OWNER-RULES.md` rule 55,
> his message of 02:52 today (Telegram `70991793`). The stage below is where the work stopped, not where it continues. The
> counts are kept because they are facts about where the volume was: 29 of the 34 assets have no inventory and 430 of 442
> cells were never measured, and both are closed by the rule rather than by coverage. `programmes/_INDEX.md` records the
> programme `blocked` rather than `dead` for that reason. Nothing in this file is an instruction to resume.

**Stage: S3 - endpoint inventory.** Set by the method lane on 2026-12-07, checked against `_knowledge/METHOD.md`.
**Updated 2026-12-07 by the s3-inventory lane:** five of the 34 assets now have an inventory. The target stays in S3,
because S3's done-criterion is per domain and 29 assets are still dark.
**Programme folder:** `programmes/wordpress-plugins/`. **Type:** W4, distributed code (`_shared/METHOD-LAYER.md` section 2).
**Ledger source:** `programmes/wordpress-plugins/LEDGER.json`, `zt-ledger/1`, compiled 2026-12-07T13:24:23Z; state from
`programmes/wordpress-plugins/STATE.md` as read 2026-12-03.

Why S3 and not S5, when 12 cells already carry a verdict: the ledger reports **0 of 34 assets with a surface inventory**
(`.assets[].surfaces` is empty on every asset). The 12 tested cells were entered wherever a plugin looked reachable, which
is the shape `_knowledge/METHOD.md` was written to stop. The work is real and it is kept in the S5 row below. It just
cannot be called a sweep of a surface that was never enumerated. A target is never promoted past a stage that is not done.

## 1. Stage state

| Stage | State | The number that proves it | Where it is written |
| --- | --- | --- | --- |
| S0 Authorisation | partial | scope read 2026-12-03, marked partial in the state file; freshness 4 days against a 30-day limit; the exclusion list is quoted in `PAYOUT.md` (2026-12-05) and its Contributor clause conflicts with the money filter | `programmes/wordpress-plugins/scope.md`, `PAYOUT.md` |
| S1 Duplicate floor | done for the 3 candidates | 3 candidates on disk, 0 without a `DUPECHECK.md`; `wc-vendors` check 2026-12-05, `unlimited-elements` sweep 2026-12-03, `spectra-blocks` check on disk | `findings/*/DUPECHECK.md`, `DUPLICATE-SWEEP.md` |
| S2 Estate recon | done for W4 | the band is the "estate": 81,283 plugins joined with CVE.org, 3,097 zero-CVE above 1k installs; 34 assets carried into the grid | `notes/` (census), `STATE.md` section 1 |
| S3 Endpoint inventory | **partial: 5 of 34 assets** | **90 rows** across five packages, covering 93 of 466 enumeration items, with 373 exclusions and `recorded / seen = 1` in each file; **29 of 34** assets still have no inventory | `endpoints/<asset>/ENDPOINTS.md`, section 7 below |
| S4 Identity map | partial for the same 5 | ways-in table, object model and the check in front of every row written for five assets; **1 test state and 2 identities held**: redis-cache row 1 was run on a throwaway install on 2026-12-07 and closed (section 7); every other row reads `source-read 2026-12-07` | `endpoints/<asset>/ENDPOINTS.md` section 3 or 5 |
| S5 Sweep | partial | **12 of 442** cells carry a verdict (2.7%); **430** never touched; **2 of 34** assets terminal; 2 leads | `LEDGER.json` `.coverage`, `.leads` |
| S6 Chains | 2 reached | `wc-vendors` closed on the queue (WF-EX-10/11) and on rule 55, never filed - gate R2 2026-12-02, reproduced 2026-12-05 (**corrected 2026-12-09**: this cell read "`wc-vendors` ready-to-file"); `unlimited-elements` closed 2026-12-05; **0 filed** | `findings/` |

## 2. What is enumerated, with counts

| What | Count | Read from |
| --- | --- | --- |
| packages in the census | 81,283 | `notes/`, joined with CVE.org |
| zero-CVE packages above 1k installs | 3,097 | same; all duplicate-unchecked |
| assets carried into the grid | 34 | `LEDGER.json` `.assets` |
| assets with a surface inventory | **5** (was 0) | `endpoints/*/ENDPOINTS.md` |
| entry-point rows written | **90** | same |
| enumeration items seen in the five packages | **466** | same; 93 covered by rows, 373 excluded with a reason |
| scenario cells | 442 (34 assets x 13 classes) | `LEDGER.json` `.coverage.cells` |
| cells with a verdict | 12 (2.7%) | `.coverage.terminal` |
| cells never touched | 430 | `.coverage.open` |
| assets with a terminal verdict | 2 | `.coverage.assets_terminal` |
| candidates on disk | 3 | `.candidates_on_disk` |
| leads | 2 | `.leads` |
| claims | 0 | `.claims` |
| paying classes | authz, injection, upload, xss | `.paying_classes` |

## 3. What is dark

| What is dark | Why it is dark | What would close it | Tool or decision it needs |
| --- | --- | --- | --- |
| **29 of 34 assets with no endpoint inventory** | the five ranked highest are done; the rest are unread | one `ENDPOINTS.md` per asset, in ranked order after the first five: `ga-google-analytics` (1.95), `cyr2lat` (1.86), `woocommerce-legacy-rest-api` (1.488), `wp-consent-api` (1.24), `autodescription` (1.15) | the same hand read, or the parser in the row below |
| ~~the source reader is not in the repo~~ **closed 2026-12-07** | `scripts/wp-entrypoints.py` is committed: a balanced-paren parser for `add_action`/`add_filter`/`register_rest_route`/`add_shortcode` plus a `$_GET`/`$_POST` sweep. It prints items seen, entry-point registrations, exclusions, the per-family table, the registrations built from a variable, the commented-out registrations, and the functions that read request data. Each of the five `ENDPOINTS.md` files carries a **Reproduce** block naming it, with the numbers it prints and the step from registrations to rows. | naming it in `programmes/wordpress-plugins/KNOWLEDGE.md` is the lifecycle lane's edit; this lane sends the patch and does not write that file | none |
| **S4 test states for the other four assets** | one install was built on 2026-12-07 for redis-cache row 1 and that row now carries a test state; the other 88 rows still read `source-read`, because that install held one plugin, not five | a local WordPress install with the other four plugins and two identities (Subscriber, admin), then one row per way in with a date and a status | an install per asset; the recipe for the redis-cache one is written in its section 4 and takes about ten minutes |
| 430 of 442 cells | they were never touched, and a cell with no verdict is not a class nobody has answered | run the ranked open cells in `LEDGER.json` `.ranked_open`, highest score first: `wp-mail-smtp` xss (9), `post-types-order` authz (4.17), `disable-gutenberg` routing (4.05), `redis-cache` injection (2.7). The first three now have a surface to test against | hand work, plus the install above |
| `disable-gutenberg` is in the wrong class | the ledger ranks it under *routing*, and the package registers no route of its own: the only `register_rest_route`-shaped string is a `remove_action('rest_api_init', 'gutenberg_register_rest_routes')` | reclassify the cell before it is worked, or the S5 row tests WordPress core | a patch to the programme owner |
| 2 unclassified surfaces | the ledger names them and no class holds them: `woocommerce-services` with 38 REST routes, and `statify` with a public `statify/v1/track` route | classify each into the grid, then test the row | a patch to the programme owner, then the sweep |
| the `spectra-blocks-search-posts-by-block` candidate | on disk and not in `STATE.md`'s findings index | add the row to `STATE.md` in the same commit as its next evidence | a patch to the programme owner |
| the Contributor conflict | `PAYOUT.md` reads Wordfence's out-of-scope list as naming Contributor as mid-level authentication, while the money filter set 2026-12-05 counts only unauthenticated and Subscriber reach as money | his decision on the route; the repo records the conflict rather than picking a side | his |
| the 3,097-target pool | no duplicate check has been run at band level, so a candidate from it can be a duplicate before it is read | the `DUP-PLAN` screen at band level before any filing from that pool | ours |

## 4. The next action if this file is the only thing a new agent reads

Before the first request, load `_knowledge/classes/knowledge/INJECTION-FAMILY.md` (INJ-1 is the unserialize row, the one the plugin surface keeps producing), `_knowledge/classes/knowledge/MASS-ASSIGNMENT.md` (a body bound whole, which is what an unguarded option or user update handler is) and `_knowledge/classes/knowledge/IDOR-ADMIN.md` for the one-object two-account control behind an AJAX action that checks a nonce and not a capability.

Open `endpoints/wp-mail-smtp/ENDPOINTS.md`. It holds the surface the `wp-mail-smtp` xss cell (score 9) was always missing:
67 rows, 12 REST routes behind one signed-request gate, 45 AJAX actions, and the five hook handlers that read request
data. Then run the cell against those rows on an install, and record the verdict and the date in `LEDGER.json`'s source,
not in a message. Do not open a sixth asset before the first five have a test state: rule 60 says one target at a time,
and S4 is where the five are stuck.

## 5. Stop numbers for this type

Copied from `_shared/METHOD-LAYER.md` section 4, W4 rows. These are the triggers; the numbers that fire them belong to the
band, not to a plugin.

| Trigger | Meaning | Reopen if | Where we are |
| --- | --- | --- | --- |
| 3 packages in band, no candidate | change band | the payer changes tiers, or a new package ships | 2 candidates from 34 assets, so not at the trigger |
| class excluded by the payer by name | kill | the payer's rules change | `wc-vendors` was killed this way (WF-EX-10, WF-EX-11) and stays killed |

## 6. Change log

| Date | Stage | The number that moved | Who |
| --- | --- | --- | --- |
| 2026-12-07 | S3 | file created; 0 of 34 assets with an inventory, 12 of 442 cells, 2 leads, 0 filed | method lane |
| 2026-12-07 | S3, S4 | 5 of 34 assets now have an inventory: 89 rows over 462 enumeration items, 372 exclusions, `recorded / seen = 1` in each; S4 ways-in and object model written for the same 5, 0 test states. Cells unchanged at 12 of 442; nothing filed; the stage does not close, so the target stays in S3 | s3-inventory lane |
| 2026-12-07 | S3, S4 | parser committed as `scripts/wp-entrypoints.py` and named in all five files, with the reproduction numbers; two inventory corrections it forced (post-types-order's enumeration was 2 short, cookieadmin was missing the `admin_menu` save dispatch, now row 6). Counts move to 90 rows over 466 items, 373 exclusions. Redis-cache row 1 run and closed: a Subscriber is refused (`Invalid Nonce.`), an administrator flushes (`Object cache flushed.`), so 1 test state and 2 identities. Still 12 of 442 cells, nothing filed, target stays in S3 | s3-inventory lane |

## 7. The five inventories, with what each one holds

| Asset | Version | Rows | Items seen | Exclusions | The row that matters most for the next stage |
| --- | --- | --- | --- | --- | --- |
| `wp-mail-smtp` | 4.10.5 | 67 | 343 | 275 | `wp_ajax_nopriv_wp_mail_smtp_init_migrations`, a salt-secret `hash_equals` and no identity; and the setup-wizard REST namespace, 12 routes behind one signed, user-bound request |
| `post-types-order` | 2.6.2 | 8 | 34 | 24 | the settings form writes the plugin's own `capability` option behind a nonce and the page capability, and that option is what gates the two AJAX handlers |
| `redis-cache` | 3.0.2 | 6 | 36 | 30 | `wp_ajax_roc_flush_cache` verifies a nonce with no action argument and checks no capability; run 2026-12-07, it closes at administrator because the only action-less nonce the plugin mints is printed by the admin-bar script behind `manage_options` |
| `cookieadmin` | 1.2.7 | 6 | 20 | 14 | the `nopriv` branch of one dispatcher reaches `categorize_cookies` on a nonce the plugin prints to the public page |
| `disable-gutenberg` | 3.4 | 3 | 33 | 30 | no route of its own; its two request-reading handlers are nonce plus `manage_options` |

**Method, so the next lane can check the number.** Each file states the package it was read from, the sha256 of the
zip, the version, the enumeration lists, the arithmetic that reconciles them, and a **Reproduce** block naming
`scripts/wp-entrypoints.py` with the counts it prints. Four of the five are source only. The exception is redis-cache row 1,
which was run on 2026-12-07 against a throwaway local install and carries a test state; its file records the seven requests
and their responses. A run is not a finding: S3 and S4 are silent stages, and a closed row is a row, not a report.
- 2026-12-07: closed by rule 55. The stage stays S3 as the record of where the work stopped; the 29 assets and 430 cells
  are closed by the rule, not by coverage. No further stage runs on this target.
