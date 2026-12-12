# Scope reconciliation register

Coverage: full estate set of 36 programme folders, ordered by confirmed discrepancies first, then the live/shortlist set, then remaining folders. Source files were compared at commit `ca06e70a6bc1f304f57e60ce1d42aa18ee7d9536`; this register records the nine confirmed scope.md-vs-scope.json disagreements. Where a disagreement is semantic or unresolved in scope.md, it stays explicitly unresolved rather than being silently “fixed.”

| Programme | Field | What `scope.md` says | What `scope.json` said | Boundary payout / handling |
|---|---|---|---|---|
| shopify | Asset row eligibility / scope boundary | Current scope.md says supplier-portal.shopifycloud.com and its described six invoice hosts are out of scope, Bounty None/Ineligible; it also records certain class/wildcard caveats. | scope.json included supplier portal (and invoice hosts) as in scope/eligible, including a stale eligible supplier-portal asset row. | Fresh live table read 2026-12-10: five eligible zero-resolved assets by current table, only four are in scope; Sidekick, shop.com, Shop Minis, help.shop.app = zero-resolved eligible; supplier portal = 0 but out-of-scope/ineligible. Policy/table source: https://hackerone.com/shopify/policy_scopes. Boundary payout: supplier portal/invoice class is out of scope and ineligible; other class-edge amounts vary, unknown here. |
| doit | Scope host parser | scope.md says help.doit.com and trust.doit.com are cited URLs within three authorized wildcard patterns, not separate grants. | scope.json listed help.doit.com and trust.doit.com as discrete in-scope hosts (5 host entries vs 3 patterns). | No practical scope expansion because both are inside *.doit.com; parser defect, not target risk. Boundary payout: unknown. |
| swisscom | In-scope host list | scope.md says the programme removed its GitHub organisation/host from scope on 2026-12-08; its in-scope table carries 133 entries. | scope.json still listed github.com as in_scope_hosts (134 entries). | Boundary is out of scope, no authorization/reward implied. Currentness not freshly re-fetched from official programme source in this sweep; the scope.md record dates it to 2026-12-09. |
| vinted | Wildcard classification | scope.md describes conflict between wildcard row and blanket exclusion; conservative reading is to treat *.integrations.vintedgo.com as out of scope except individually listed host(s). | scope.json places *.integrations.vintedgo.com in both in_scope_hosts and out_of_scope_hosts. | Unresolved programme-side ambiguity must remain logged. Do not treat as in-scope beyond named hosts. Boundary payout unknown. |
| aiven | Host / asset coverage | scope.md’s 2026-12-09 read says aiven.io, console.aiven.io and api.aiven.io are the current rows; it documents help.aiven.io absent from live in-scope rows and names multiple out-of-scope hosts, plus aivencloud.com only for researcher-created service. | scope.json includes help.aiven.io and lists several out-of-scope hostnames in in_scope_hosts as well as out_of_scope_hosts. | Scope record includes unresolved programme-side contradictions and a separate two-read asset-class discrepancy; keep the logged conservative host limits. Boundary payout unknown for contested classes. |
| automattic | In/out host classification | scope.md conservatively treats Pressable properties and *.crowdsignal.net as out of scope pending resolution, while noting the live grouped Critical row mentions some Pressable properties. | scope.json lists *.crowdsignal.net, my.pressable.com, pressable.com and try.pressable.com in both in_scope_hosts and out_of_scope_hosts. | The four current positive hosts cited as missing from the grouped asset table are actually present in JSON host list, so that alleged omission is withdrawn. Currentness not freshly re-fetched in sweep. Boundary payout for contested Pressable assets unresolved; excluded pending resolution. |
| tiktok | Eligibility, exclusions and app coverage | scope.md’s live export says USDS JV/SoundOn, tiktokcdn-us.com and tiktokv.us targets are excluded; current export has 11 mobile app assets and SoundOn global rows. Apex pipopay.com is distinct from *.pipopay.com. | scope.json’s in-scope host list includes removed/excluded targets and exact-host entries from excluded rows, while its machine list did not represent the full mobile eligible asset set; in/out overlap exists. | Mixed direction, both over- and under-inclusion. Boundary eligibility is not equivalent to payout; no per-class payout terms verified here. Freshness of scope.md source itself is 2026-12-09, not re-fetched today. |
| vercel | Platform class / host scope | scope.md says current scope table contains five Source code rows and no Platform row; platform hosts/classes are listed as out of scope in its current page read. | scope.json carries Platform class and hosts vercel.com, *.vercel.com, v0.dev, v0.app, vercel.app, *.vercel.app; overlap between in/out lists. | Open-source rows remain unaffected. Platform boundary: out of scope for this page read. scope.md read dated 2026-12-09; not re-fetched today. |
| doctolib | Out-of-scope host list | scope.md authorizes *.doctolib.fr as one of its wildcard sets and separately names explicit out-of-scope subdomains/classes. | scope.json lists *.doctolib.fr in both in_scope_hosts and out_of_scope_hosts; scope.md does not declare the whole wildcard excluded. | This would falsely block valid in-scope wildcard coverage. Keep only individually named exclusions. Boundary payout unknown. |

## Full 36-folder status pass

“Currentness” means whether the underlying programme page was re-read live during this sweep, not merely whether a stored scope file carries a recent read date. “Boundary payout” means payout terms at the scope edge relevant to a class/host crossing. Unknown is deliberate where a current page or exact class boundary was not verified.

| Programme | Scope current? | Boundary payout? |
|---|---|---|
| shopify | Yes, scope table re-fetched 2026-12-10 | Known for excluded supplier/invoice assets: no bounty, ineligible; other edge classes not re-evaluated |
| doit | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; parser-only citation entries inside wildcard do not establish a separate payout class |
| swisscom | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; scope boundary correction does not establish payout terms |
| vinted | Unknown; stored scope read 2026-12-06, no current-page re-fetch | Unknown; wildcard boundary unresolved by programme, conservative excluded treatment |
| aiven | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| automattic | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unresolved for Pressable class; other boundary rates unknown |
| tiktok | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| vercel | Unknown; stored scope read 2026-12-06, no current-page re-fetch | Platform rows excluded on scope record; no reward at that excluded boundary; OSS rates are separate and not rechecked |
| doctolib | Unknown; stored scope read 2026-11-16, no current-page re-fetch | Unknown; no current boundary-rate check |
| mattermost | Unknown; stored scope read 2026-11-26, no current-page re-fetch | Unknown; no current boundary-rate check |
| superdrug | Unknown; stored scope read 2026-12-06, no current-page re-fetch | Unknown; no current boundary-rate check |
| litellm | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| make-com | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| mcp-use | Unknown; stored scope read 2026-12-03, no current-page re-fetch | Unknown; no current boundary-rate check |
| bitwarden | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| ovhcloud | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| ably | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| ankr | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| aswatson | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| capital | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| cloudinary | Unknown; stored scope read 2026-12-07, no current-page re-fetch | Unknown; no current boundary-rate check |
| gitlab | Unknown; stored scope read 2026-12-01, no current-page re-fetch | Unknown; no current boundary-rate check |
| google-vrp | Unknown; stored scope read 2026-12-06, no current-page re-fetch | Unknown; no current boundary-rate check |
| hookdeck | Unknown; stored scope read 2026-11-18, no current-page re-fetch | Unknown; no current boundary-rate check |
| hubstaff | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| iciparisxl | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| intigriti | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| marionnaud | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| okx | Unknown; stored scope read 2026-12-07, no current-page re-fetch | Unknown; no current boundary-rate check |
| perlego | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| rowi | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| ssv | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| temu | Yes, scope table re-fetched 2026-12-10 | Unknown for class boundary; the two zero-resolved rows are eligible assets, not evidence of a payout guarantee |
| theperfumeshop | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| volkis | Unknown; stored scope read 2026-12-09, no current-page re-fetch | Unknown; no current boundary-rate check |
| wordpress-plugins | Unknown; stored scope read 2026-12-03, no current-page re-fetch | Unknown; no current boundary-rate check |


## Fresh live asset evidence (2026-12-10)

- Shopify official scope table, https://hackerone.com/shopify/policy_scopes, fetched/read 2026-12-10. The live table shows 34 rows, 24 in scope and 10 out of scope. In-scope and zero resolved: Sidekick (updated Nov 10, 2026), shop.com (Nov 10, 2026), Shop Minis (Nov 10, 2026), help.shop.app (Nov 10, 2026). supplier-portal.shopifycloud.com also shows 0 but is explicitly out of scope, Bounty None/Ineligible, so excluded from the selection signal.
- Temu official scope table, https://hackerone.com/temu/policy_scopes, fetched/read 2026-12-10. Six assets; partner.temu.com is in scope and eligible, 0 resolved, last update Sep 28, 2026. ads.temu.com is also in scope and eligible, 0 resolved, last update Jul 9, 2026. The same fresh table dates both mobile app rows Nov 21, 2023, rather than Nov 22 in the previous record; previous report attributes that one-day difference to timezone rendering, but the new register uses the exact current page date.

These are primary-source snapshots for those asset rows only. Do not infer that a whole programme scope was revalidated merely because these rows were freshly read.

## Audit method and limits

- Count: 9 programmes with concrete disagreements, {", ".join(slugs)}. The disagreement set is not a claim that the other 27 records are error-free; they have no confirmed discrepancy in this pass.
- A general parser audit is still warranted: evidence is mixed-direction (TikTok has both excluded items included and eligible apps underrepresented; Automattic has the Pressable/crowdsignal overlap; Doctolib has an unauthorized blanket out-wildcard). This does not support a simple “scope.json always over-permissive” theory.
- One status row per every registry folder is included. Currentness and boundary payout remain unknown unless directly reverified; no table was populated from scope.json alone.

Record follows `scope.md` / `SCOPE.md`; `scope.json` is a lead only.
