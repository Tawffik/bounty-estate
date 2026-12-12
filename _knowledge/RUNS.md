# RUNS.md - has this already been run, and where is its row

**Read this before the first request of a run.** Two lanes were dispatched on 2026-12-07 to run what another lane had
finished five minutes earlier, and one of them only found out at push time, because the dispatch lived in a chat message
and nothing in the repo said "already run". This file is that answer, and it is generated from the files that own it: an
attempt file's header, the map row it binds to, and its own title.

**Where a row lives, and what this file is not.** The attempt file is the row. `programmes/<slug>/attempts/<date>-<name>.md`
carries the map row, the primitive, the probes, the control and the verdict; the queue row in `submissions/_QUEUE.md` and
the lifecycle row in `programmes/<slug>/LIFECYCLE.md` carry its state. This register restates none of those three: it lists
them so a lane can find them without reading the tree, and every line below names the file to open.

**Two programmes on this estate do not have the same tree.** `aswatson` is a second brand on the same estate with its own
evidence root, `programmes/aswatson/03-evidence/`, and the money lane's gift-card and edge-window runs live there - the
56-minute quiet-window run is `SAV-34 attempt 3` in `business-logic-money-2026-12-07.md`, not anything under
`programmes/superdrug/attempts/`. Search both trees before deciding a run does not exist, and do not move a file a citation
points at.

**How to use it.** Search this file for the asset, the class or the map row you are about to attack. A hit means the
shape has been requested already: open the attempt file before spending a request, because the answer is either there
(closed, refused, measured dead) or the attempt names the one thing that would close it. A miss means no bound attempt
exists for that shape - which is not proof nobody probed it, since an unbound probe is invisible here and that is the
defect rule 61 exists to stop.

Regenerate with `python3 scripts/run_register.py --repo . --write`; `--check` fails when the block is stale.

**Two files, one attempt, and the renumbering of 2026-12-10.** `programmes/superdrug/attempts/2026-12-10-36-separating-the-three-causes-of-the-address-book-asymmetry.md`
and `programmes/superdrug/attempts/2026-12-10-49-separating-the-three-causes-of-the-address-book-asymmetry.md` are two versions of one
attempt, not two attempts - they carry different text, so neither was deleted, and nobody should read the pair as two runs.
Three numbers also moved that day to clear a collision, under one rule: the file whose number was claimed first in git history keeps it,
and the later one takes the next free number above the current maximum. So host-header-injection moved 36 to **46**, the cart delivery
write moved 37 to **47**, and the wishlist third-principal arm moved 38 to **48**. A citation written before 2026-12-10 that still names
36, 37 or 38 for those three is stale; the files themselves are the register's rows.

<!-- run-register:begin -->

| Programme | Attempt | Date | Asset | Class | Bound to | Primitive | What it ran |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `aiven` | `programmes/aiven/attempts/2026-12-07-valkey-migration-host.md` | 2026-12-07 | `api.aiven.io` | ssrf | map missing | C61 | Attempt: Aiven for Valkey `user_config.migration.host`, 2026-12-07 |
| `ankr` | `programmes/ankr/attempts/2026-12-09-web-app-parameter-first-pass.md` | 2026-12-09 | `https://www.ankr.com/staking/* (Immunefi Web & App, the row the scope tab titles "Main Web App")` | web-app / client-side trust | map missing | C19 | Attempt: Ankr Staking web app - does a URL parameter reach what the wallet is asked to sign |
| `cloudinary` | `programmes/cloudinary/attempts/2026-12-09-first-anonymous-boundary.md` | 2026-12-09 | `the five named hosts - cloudinary.com/console, api.cloudinary.com, res.cloudinary.com, mediaflows.cloudinary.com, dimensions.cloudinary.com` | recon | S7 | C37 | Attempt: Cloudinary - what the five named hosts answer without a session |
| `cloudinary` | `programmes/cloudinary/attempts/2026-12-10-ca1-cross-tenant-admin-api.md` | 2026-12-10 | `?` | AUTHZ-OBJECT (cross-tenant Admin API read), measured | S2 | C52 | Attempt CA-1: two provisioned clouds, A's credentials against B's Admin API |
| `doit` | `programmes/doit/attempts/2026-12-09-estate-map.md` | 2026-12-09 | `"*.doit.com, *.doit-intl.com, *.perfectscale.io"` | recon | map missing | C37 | Attempt: DoiT - the three wildcard domains, enumerated from certificate transparency |
| `doit` | `programmes/doit/attempts/2026-12-09-perfectscale-boundary.md` | 2026-12-09 | `app.perfectscale.io, docs.perfectscale.io, api.app.perfectscale.io` | recon | map missing | C52 | Attempt: PerfectScale - where the org, cluster, namespace and team boundary is enforced |
| `doit` | `programmes/doit/attempts/2026-12-09-tenant-manager-surface.md` | 2026-12-09 | `app.perfectscale.io` | recon | map missing | C52 | Attempt: PerfectScale - does tenant identity come from the session or from a parameter |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-08-account-host-classes.md` | 2026-12-08 | `account.hubstaff.com` | ? | map missing | C21 | Hubstaff — account.hubstaff.com, class pass |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-09-anonymous-surface-pass.md` | 2026-12-09 | `hubstaff.com, hubstafftalent.net (two of the four products the programme page names)` | recon | map missing | C68 | Attempt: Hubstaff — the anonymous surface, and the sourcemap gap closed |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-09-job-object-depth.md` | ? | `?` | ? | map missing | C41 | Hubstaff Talent: the job object and its state machine, two accounts, 2026-12-09 |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-09-login-flow-shape.md` | 2026-12-09 | `app.hubstaff.com, account.hubstaff.com, tasks.hubstaff.com` | recon | map missing | C37 | Attempt: Hubstaff — the login flow's shape, and whether its redirect target is constrained |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-09-talent-public-map.md` | 2026-12-09 | `hubstafftalent.net (public map: robots, sitemap, category landings, admin gate)` | recon | map missing | C68 | Attempt: Hubstaff Talent — the public map, and what the admin path is actually behind |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-09-talent-public-surface.md` | 2026-12-09 | `hubstafftalent.net (public job and profile surface)` | recon | map missing | C37 | Attempt: Hubstaff Talent — the public job surface, and two closed questions on it |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-10-api-anonymous-auth-boundary.md` | 2026-12-10 | `api.hubstaff.com` | authn / identity - an authenticated route that answers without a session, against siblings that refuse | map missing | C64 | Hubstaff API v2: the anonymous auth boundary, measured with a router oracle |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-10-edge-stored-copy-and-forwarded-headers.md` | 2026-12-10 | `hubstaff.com, www.hubstaff.com` | cache / injection - a request header the edge does not key on, read by the origin | map missing | CACHE-5 | Hubstaff marketing site: the stored copy, and three forwarded headers it ignores |
| `hubstaff` | `programmes/hubstaff/attempts/2026-12-10-talent-job-page-twin.md` | 2026-12-10 | `hubstafftalent.net` | authz / object properties - the machine-readable twin of a public page serialising the whole record | map missing | C65 | Hubstaff Talent: the job page has no machine-readable twin |
| `hubstaff` | `programmes/hubstaff/attempts/map-2026-12-09.md` | 2026-12-09 | `hubstaff.com, app.hubstaff.com, tasks.hubstaff.com, hubstafftalent.net` | recon | map missing | C37 | Attempt: Hubstaff — the certificate's SAN set against the policy's four products |
| `iciparisxl` | `programmes/iciparisxl/attempts/2026-12-10-row-1-precondition-api-host-and-base-site.md` | ? | `?` | ? | map missing | C52 | 2026-12-10 - row 1 precondition: the API host answers, and the base-site id is not yet named |
| `make-com` | `programmes/make-com/attempts/2026-12-09-two-account-object-read.md` | ? | `?` | ? | map missing | C52 | 2026-12-09 - two accounts, one object: scenario 8891659 |
| `make-com` | `programmes/make-com/attempts/2026-12-10-cross-organisation-object-arm.md` | ? | `?` | ? | map missing | C52 | 2026-12-10 - cross-organisation object arm: the two checks, and the object that is now waiting |
| `mattermost` | `programmes/mattermost/attempts/2026-12-09-lab-four-families.md` | ? | `?` | ? | map missing | IDOR-5 | Mattermost lab: the four user-scoped route families Cloudflare hid, 2026-12-09 |
| `mattermost` | `programmes/mattermost/attempts/2026-12-09-object-reads.md` | ? | `?` | ? | map missing | C52 | Mattermost tenant: cross-account object reads, 2026-12-09 |
| `mattermost` | `programmes/mattermost/attempts/2026-12-09-writes.md` | ? | `?` | ? | map missing | C21 | Mattermost tenant: mass assignment and unauthorized writes, 2026-12-09 |
| `mattermost` | `programmes/mattermost/attempts/2026-12-10-cache-directives-on-user-scoped-routes.md` | ? | `?` | ? | map missing | CACHE-4 | Attempt: cache directives on user-scoped routes, and whether the edge stores them |
| `ovhcloud` | `programmes/ovhcloud/attempts/2026-12-09-anonymous-value-routes.md` | 2026-12-09 | `eu.api.soyoustart.com (in scope via the page's *.soyoustart.com row)` | recon | S3 | C68 | Attempt: OVHcloud - the two anonymous routes that needed a real value, now measured |
| `ovhcloud` | `programmes/ovhcloud/attempts/2026-12-09-api-namespace-sort.md` | 2026-12-09 | `api.ovh.com (in scope per the YesWeHack page, read 2026-12-09 09:58 EET)` | recon | S1 | C68 | Attempt: OVHcloud api.ovh.com - which namespaces answer without a session |
| `ovhcloud` | `programmes/ovhcloud/attempts/2026-12-09-redirect-shell-shape.md` | 2026-12-09 | `www.ovh.com (in scope, High) and the soyoustart locale redirects (in scope via *.soyoustart.com, Low)` | recon | S5 | C7 | Attempt: OVHcloud - whether the redirect shells build their target from the path |
| `ovhcloud` | `programmes/ovhcloud/attempts/2026-12-09-soyoustart-api-sort.md` | 2026-12-09 | `eu.api.soyoustart.com (in scope per the YesWeHack page's *.soyoustart.com row, re-read live 2026-12-09 10:35 EET)` | recon | S3 | C68 | Attempt: OVHcloud *.soyoustart.com - the brand API is a second, smaller OVH API |
| `perlego` | `programmes/perlego/attempts/2026-12-09-book-id-space-and-reader-route.md` | 2026-12-09 | `www.perlego.com, sitemap.perlego.com` | recon | map missing | C68 | Attempt: Perlego — the book id space, the reader route, and the hosts the client names |
| `perlego` | `programmes/perlego/attempts/2026-12-09-html-sitemaps.md` | 2026-12-09 | `www.perlego.com/sitemaps/* (HTML sitemaps) and the 14 URLs in sitemap-static.xml` | recon | map missing | C68 | Attempt: Perlego — the HTML sitemaps, and one dead link in their own index |
| `perlego` | `programmes/perlego/attempts/2026-12-09-keyterm-passages.md` | 2026-12-09 | `www.perlego.com/index/<topic>/<keyterm>` | recon | map missing | C68 | Attempt: Perlego — the keyterm surface ships book passages to anonymous callers |
| `perlego` | `programmes/perlego/attempts/2026-12-09-locale-consistency.md` | 2026-12-09 | `www.perlego.com/{de,es,fr,it}/… (the five locales the build manifest names)` | recon | map missing | C68 | Attempt: Perlego — do the failure codes follow the route or the locale? |
| `perlego` | `programmes/perlego/attempts/2026-12-09-publisher-surface.md` | 2026-12-09 | `www.perlego.com/publisher/<id>/<slug>, sitemap.perlego.com` | recon | map missing | C68 | Attempt: Perlego — the publisher surface, closed as a negative |
| `perlego` | `programmes/perlego/attempts/2026-12-09-reader-preview-anonymous.md` | 2026-12-09 | `www.perlego.com/ereader/4` | recon | map missing | C37 | Attempt: Perlego — what the anonymous reader actually serves, and where the text is not |
| `perlego` | `programmes/perlego/attempts/2026-12-09-route-inventory.md` | 2026-12-09 | `www.perlego.com, api.perlego.com, ereader-frontend-dev.perlego.com` | recon | map missing | C68 | Attempt: Perlego — the route inventory the folder was missing, from the build manifest |
| `perlego` | `programmes/perlego/attempts/2026-12-09-topic-subtopic-surface.md` | 2026-12-09 | `www.perlego.com/discover/topic/<id>/<slug>, www.perlego.com/discover/subtopic/<id>/<slug>` | recon | map missing | C68 | Attempt: Perlego — the topic and subtopic routes, and a correction of my own earlier negative |
| `perlego` | `programmes/perlego/attempts/2026-12-10-cache-class-perlego-not-run.md` | ? | `?` | ? | map_missing: `programmes/perlego/` holds SYSTEM-MAP.md, but its rows are hosts, endpoints, parameters, identity, roles, objects and trust boundaries; none of them is a cache row, and this attempt never reached a row it could bind to. | C10 (cache deception by the delimiter set a scanner does not enumerate), with C63 read and deliberately not used | Attempt: the cache class on Perlego - closed as not run |
| `perlego` | `programmes/perlego/attempts/2026-12-10-extract-and-entitlement.md` | ? | `?` | ? | unbound | ? | Perlego - extract endpoint, session enforcement, and search extraction rate |
| `perlego` | `programmes/perlego/attempts/2026-12-10-extract-structure-and-the-reader-refusal.md` | ? | `?` | ? | unbound | ? | Perlego - book 4's freemium extract: the two chunks, the control book, and the documentation that decides it |
| `perlego` | `programmes/perlego/attempts/2026-12-10-family1-authorization.md` | ? | `?` | ? | unbound | ? | Perlego - family 1 (authorization) attempt record, 2026-12-10 |
| `perlego` | `programmes/perlego/attempts/2026-12-10-family2-auth.md` | ? | `?` | ? | unbound | ? | Perlego - family 2 (authentication/session) attempt record, 2026-12-10 |
| `perlego` | `programmes/perlego/attempts/2026-12-10-family4-logic.md` | ? | `?` | ? | unbound | ? | Perlego - family 4 (business logic) attempt record, 2026-12-10 |
| `perlego` | `programmes/perlego/attempts/2026-12-10-family6-client.md` | ? | `?` | ? | unbound | ? | Perlego - family 6 (client-side) attempt record, 2026-12-10 |
| `perlego` | `programmes/perlego/attempts/2026-12-11-prompt-injection.md` | ? | `?` | ? | unbound | ? | Perlego — Research Assistant — ATTEMPTS (LLM prompt-injection / insecure output handling) |
| `perlego` | `programmes/perlego/attempts/map-2026-12-09.md` | 2026-12-09 | `perlego.com, api.perlego.com, perlego.ai` | recon | map missing | C37 | Attempt: Perlego — the certificate's SAN set, and one host header that names an internal machine |
| `perlego` | `programmes/perlego/attempts/perlego-anon-read-attempt-2026-12-10.md` | ? | `?` | ? | unbound | ? | Perlego - anonymous read class: objects and content with no credential |
| `shopify` | `programmes/shopify/attempts/2026-12-08-admin-authz-and-sidekick.md` | ? | `?` | ? | S5 | C62 | 2026-12-08 - admin authorization and Sidekick as a zero-permission staff member, and store-level cross-tenant |
| `shopify` | `programmes/shopify/attempts/2026-12-10-cross-tenant-tenant-axis.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - The cross-tenant arm on the tenant axis, with a negative control that was missing |
| `shopify` | `programmes/shopify/attempts/2026-12-10-customer-boundary-and-id-shape.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - Customer boundary and id shape on the dev store |
| `shopify` | `programmes/shopify/attempts/2026-12-10-preflight-and-shopifysvc-sweep.md` | ? | `?` | ? | unbound | ? | attempts/2026-12-10 - pre-flight and the *.shopifysvc.com sweep |
| `shopify` | `programmes/shopify/attempts/2026-12-10-record-reconciliation.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - Record reconciliation: what is landed, what is only a file, and what the 275-operation sweep produced |
| `shopify` | `programmes/shopify/attempts/2026-12-10-reviewcreate-unmeasured.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - ReviewCreate, cross-tenant: UNMEASURED (fixture, not a defence) |
| `shopify` | `programmes/shopify/attempts/2026-12-10-tenant-in-body-reads.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - Tenant-in-body reads, three operations: the field is per-resolver, not per-surface |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-anonymous-get-sweep.md` | 2026-12-07 | `api.superdrug.com` | authz | I1 | 13 | Attempt: the 88 documented GETs that are new to this repo's list, asked without a token, 2026-12-07 night |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-base-site-tenant-crossing.md` | 2026-12-07 | `api.superdrug.com` | authz | G28 | 1 | Attempt: does a token minted for one base site reach another base site's path, 2026-12-07 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-cart-stores-email-userid.md` | 2026-12-07 | `api.superdrug.com` | authz | G17 | 1 | Attempt: cart-scoped store lookup under the email-shaped userId, 2026-12-07 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-chain7-cart-cross-principal.md` | 2026-12-07 | `media.superdrug.com/api/v2/sd` | authz | D4 | 1 | Attempt: cross-principal cart reach on `sd`, 2026-12-07 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-customer-session-cross-account-reads.md` | 2026-12-07 | `api.superdrug.com` | authz | G17 | 1 | Attempt: own-object reads as account C, then the same reads with account D's identifiers, 2026-12-07 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-lane04-hosts.md` | ? | `?` | ? | I11 | 40 | also bound to I1 (guest, storefront) and primitive 39 (cache under a public header); zt_bind takes one bare |
| `superdrug` | `programmes/superdrug/attempts/2026-12-07-point-share-validation-reads.md` | 2026-12-07 | `api.superdrug.com` | business logic | G29 | 1 | Attempt: the point-share transfer's own validation, read half, 2026-12-07 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-sd-anonymous-cart-gift-option-probe.md` | ? | `?` | ? | D5 | 34 | sd anonymous cart: the gift-option probe, and why it did not measure, 2026-12-08 16:28 EET |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-gift-option-step.md` | ? | `?` | ? | D5 | 34 | sv anonymous cart: the gift-option step and entry renumbering, 2026-12-08 16:25 EET |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-price-fields.md` | ? | `?` | ? | D5 | 29 | sv anonymous cart: client-supplied price fields, 2026-12-08 14:36 EET |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-promotion-fields.md` | ? | `?` | ? | D3 | 34 | sv anonymous cart: promotion fields on an anonymous cart, 2026-12-08 16:36 EET |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-quantity-bounds.md` | ? | `?` | ? | D5 | 34 | sv anonymous cart: quantity bounds, 2026-12-08 14:29 EET |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-voucher-validation.md` | ? | `?` | ? | D3 | 34 | sv anonymous cart: voucher validation, 2026-12-08 16:29 EET |
| `superdrug` | `programmes/superdrug/attempts/2026-12-08-unmeasured-list-g5-g28-g24.md` | 2026-12-08, 17:33-17:35 EET | `?` | ? | G5 | 14 | The unmeasured list, first three arms |
| `superdrug` | `programmes/superdrug/attempts/2026-12-09-8-race-the-anonymous-basket-quantity-cap.md` | ? | `?` | ? | unbound | ? | 2026-12-09-8 - Race the anonymous basket quantity cap (run 2026-12-10 04:17-04:18 EET) |
| `superdrug` | `programmes/superdrug/attempts/2026-12-09-9-read-the-media-cache-evidence-twice.md` | ? | `?` | ? | unbound | ? | 2026-12-09-9 - Read the media cache evidence twice (run 2026-12-10 04:15-04:16 EET) |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-25-test-the-address-object-across-identities.md` | ? | `?` | ? | unbound | ? | Attempt: does the address object check ownership, or does the id alone open it |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-26-the-address-book-lists-one-thing-and-serves-another.md` | ? | `?` | ? | unbound | ? | Attempt: the address book lists one thing and serves another |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-27-is-the-brand-boundary-an-audience-check-or-the-browsers-wall.md` | ? | `?` | ? | unbound | ? | Attempt: is the brand boundary an audience check or the browser's own wall |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-28-where-does-the-wishlist-actually-live.md` | ? | `?` | ? | unbound | ? | Attempt: where does the wishlist actually live |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-29-the-wishlist-route-refuses-the-identity-it-just-served.md` | ? | `?` | ? | unbound | ? | Attempt: the wishlist route takes a code, and it refuses the identity that was just served it |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-30-the-wishlist-by-code-route-serves-a-private-list-to-a-non-owner.md` | ? | `?` | ? | unbound | ? | Attempt: the wishlist by-code route serves a private list to a non-owner |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-31-the-wishlist-cache-header-and-the-cache-hit-that-looked-like-an-idor.md` | ? | `?` | ? | unbound | ? | Attempt: the wishlist cache header, and the cache hit that looked like an IDOR |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-32-push-the-method-at-the-user-key-family.md` | ? | `?` | ? | unbound | ? | Attempt: pushing the control-verified method at the user-key family it did not cover |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-33-rank-the-object-keyed-routes-by-refusal-shape.md` | ? | `?` | ? | unbound | ? | Attempt: rank the object-keyed routes by refusal shape |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-34-the-consent-write-path-and-the-three-front-doors.md` | ? | `?` | ? | unbound | ? | Attempt: the consent write path, and the same objects through all three front doors |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-35-the-prefixed-and-unprefixed-dispatch-shapes.md` | ? | `?` | ? | unbound | ? | Attempt: the prefixed and unprefixed dispatch shapes, with the object control in each |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-36-separating-the-three-causes-of-the-address-book-asymmetry.md` | ? | `?` | ? | unbound | ? | Attempt: separating the three causes of the address-book asymmetry |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-37-the-clinic-front-route-map-and-the-data-plane-off-domain.md` | ? | `?` | ? | unbound | ? | Attempt: the clinic front's route map, its data plane, and the shell rule that was wrong |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-38-the-maps-key-and-whether-its-restriction-is-a-boundary.md` | ? | `?` | ? | unbound | ? | Attempt: the Maps key in the clinic front, and whether its restriction is a boundary |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-39-the-google-keys-and-the-probe-that-does-not-discriminate.md` | ? | `?` | ? | unbound | ? | Attempt: the Google keys on the Superdrug estate, and the probe that does not discriminate |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-40-one-etag-for-every-document-on-the-clinic-front.md` | ? | `?` | ? | unbound | ? | Attempt: one ETag for every document on the clinic front |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-42-review-dto-owner-identifier.md` | ? | `api.superdrug.com` | authorization - unauthenticated content read carrying another party's account identifier | D20 | 13 | Attempt 42: the public review DTO, and whether it carries the reviewer's account identifier |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-43-cms-component-index-29899-of-48902.md` | ? | `api.superdrug.com` | authorization - anonymous read of the whole CMS content catalog, and what the catalog holds | D15 | 13 | Attempt 43: the CMS component index - 29,899 of the 48,902 components it claims |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-44-object-level-nine-remaining.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - the nine remaining object-level GET rows, sd3 against sd4 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-45-cors-preflight-allowlist.md` | 2026-12-10, 04:12 EET | `api.superdrug.com` | transport reach, not an application behaviour | E14 | C70 | Attempt 45 - the CORS preflight allow-list on api.superdrug.com |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-46-host-header-injection-the-reset-link-and-the-transport-that-cannot-carry-the-header.md` | ? | `?` | ? | unbound | ? | Attempt: host header injection, the reset link, and the transport that cannot carry the header |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-49-separating-the-three-causes-of-the-address-book-asymmetry.md` | ? | `?` | ? | unbound | ? | Attempt: separating the three causes of the address-book asymmetry |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-50-the-cart-delivery-write-is-a-dto-echo-not-a-resolved-object.md` | ? | `?` | ? | unbound | ? | Attempt: the cart delivery write is a DTO echo, not a resolved object |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-51-the-wishlist-arm-third-principal-and-the-paired-cache-test.md` | ? | `?` | ? | unbound | ? | Attempt: the wishlist arm - third principal, own-by-code control, and the paired cache test |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-52-the-wishlist-cache-answers-a-request-with-no-credentials.md` | ? | `?` | ? | unbound | ? | Attempt: the wishlist cache answers a request that carries no credentials |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-F10-loyalty-search-remeasure.md` | ? | `?` | ? | unbound | ? | F10 - `POST /customers/loyalty/search`, re-measured 2026-12-10 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-accept-header-and-238-walk.md` | ? | `?` | ? | unbound | ? | The 238 walked from a shell: 234 closed, 4 unmeasured |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-authenticated-object-authz-matrix-users.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - Object-level authorization on `/users/{userId}/**`, three principals |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-egiftcards-unreachable-closeout.md` | ? | `?` | ? | unbound | ? | E-gift card amount binding on `sd` - unreachable on this transport, with the contract read |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-f1-reverification-and-the-dead-unpark-condition.md` | ? | `?` | ? | unbound | ? | Attempt: re-verify F1 on the 1263 tenant, and why its unpark condition cannot be reached |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-link-and-header-flows.md` | ? | `?` | ? | unbound | ? | Attempt: link-generating and header-handling flows on www/api/app.superdrug.com |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-object-level-uid-arms-sd3-sd4.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - object-level uid arms on the OCC, sd3 against sd4 |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-object-level-write-ghost-six.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - ghost-uid probe on the six held-back write routes |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-object-level-write-ordering-probe.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - malformed-body ordering probe on the object-level write rows |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-object-level-write-wellformed-pass.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - well-formed-body pass on the object-level write rows: 28 closed, 1 unmeasured |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-object-row-invalid-body-sweep.md` | ? | `?` | ? | unbound | ? | 2026-12-10 - object rows, invalid-body probe: 28 attempted, 0 pass the control checklist |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-reset-token-lifecycle.md` | ? | `?` | ? | unbound | ? | Attempt: the password-reset token lifecycle on www/api.superdrug.com |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-savers-app-build-identity.md` | ? | `?` | ? | unbound | ? | Attempt: is app.savers.co.uk the same build as app.superdrug.com, or an older one |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-savers-edge-matrix-and-cache-per-door.md` | ? | `?` | ? | I1 (guest/anonymous principal), G10 (two brands, one identity plane), E12 (an undocumented second front door to the same application) | 13 (read sensitive data from OCC endpoints that need no authentication) - _knowledge/hybris-occ/PRIMITIVES.md row 13 | Attempt: the front-door edge matrix, and the cache directive of every anonymous response per door |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-savers-front-door-to-base-site-sd.md` | ? | `?` | ? | I1 (guest/anonymous principal), G10 (two brands, one identity plane) | 13 (read sensitive data from OCC endpoints that need no authentication) - _knowledge/hybris-occ/PRIMITIVES.md row 13 | Attempt: is api.savers.co.uk a front door to base site `sd`, and does its edge differ |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-savers-guest-cart-object-scope.md` | ? | `?` | ? | I1 (guest/anonymous principal), G5 (the anonymous cart GUID is a bearer capability), G10 (two brands, one identity plane) | 13 (read sensitive data from OCC endpoints that need no authentication) - _knowledge/hybris-occ/PRIMITIVES.md row 13 | Attempt: is a guest cart scoped by base site, by front door, or by neither |
| `superdrug` | `programmes/superdrug/attempts/2026-12-10-savers-required-parameter-retest.md` | ? | `?` | ? | I1 (guest/anonymous principal), G10 (two brands, one identity plane) | 13 (read sensitive data from OCC endpoints that need no authentication) - _knowledge/hybris-occ/PRIMITIVES.md row 13 | Attempt: the required-parameter retest of the declared GET surface, on three front doors |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-PATCH-AS-01-open-question.md` | ? | `?` | ? | unbound | ? | Patch - SW-M-AS-01's open question, from a real application |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-SW-M-AS-07.md` | ? | `?` | ? | SW-M-AS-07 | C7 | SW-M-AS-07 - twin drift on the identity layer |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-SW-M-AZ-05.md` | ? | `?` | ? | SW-M-AZ-05 | C8 | SW-M-AZ-05 - id-space batch read on the mycommerce tenant route |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-SW-M-UD-02.md` | ? | `?` | ? | SW-M-UD-02 | C8 | SW-M-UD-02 - the mcp namespace's discovery document on digitalone.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-SW-M-UD-05.md` | ? | `?` | ? | SW-M-UD-05 | C8 | SW-M-UD-05 - error bodies on the four own-code servers |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-SW-M-XS-03-client-credential-model.md` | ? | `?` | ? | unbound | ? | SW-M-XS-03 - Cross-site request forgery, a tenant-scoped write with `X-XSRF-TOKEN` removed |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-SW-M-XS-06-cors-rerun.md` | ? | `?` | ? | unbound | ? | SW-M-XS-06 - Cross-origin policy, advanced: CORS with credentials |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-az10-ownerid.md` | ? | `?` | ? | unbound | ? | Swisscom - SW-M-AZ-10: the panel app's session and `ownerid` |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-bookingwidget-api.md` | ? | `?` | ? | E19 | C19 | bookingwidget.local.ch - the widget's API, named from the client |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-cache-key-and-unkeyed-inputs-on-bluewin.md` | ? | `?` | ? | map_missing: `programmes/swisscom/SYSTEM-MAP.md` exists but declares its scope bound as the Localsearch estate (Swisscom Directories AG, 29 wildcards) plus `mycommerce.shop`, and places the rest outside "by decision, not by omission". `www.bluewin.ch` is not inside that bound, so the map holds no row for it. It is inside the programme's own in-scope list as `*.bluewin.ch` (Swisscom (Schweiz) AG), and it is not among the 79 out-of-scope entries. | C63 (a header the cache does not key on is consumed by the origin), with C9 (the cache key itself is the injection point) and C10 (delimiter and path confusion) as the shapes the key tests below were built from | Attempt: the cache key and the unkeyed inputs on www.bluewin.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-cc-localsearch-ch-salesforce-experience-cloud.md` | ? | `?` | ? | unbound | ? | cc.localsearch.ch is a Salesforce Experience Cloud customer portal, not an unmapped application |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-first-attempt.md` | ? | `?` | ? | map_missing: SYSTEM-MAP.md absent - `programmes/swisscom/` holds STATE, SCOPE, PLAN, CLASS-FIT, TARGET-MODEL, EXCLUSIONS, FLOW-PAIRS, LANE-BRIEF, EXHAUSTION, LIFECYCLE and scope.json, and there is no map row to cite | C8 | First attempt, Swisscom: the tenant boundary, stopped at the gate |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-flow-a-consumer-login.md` | ? | `?` | ? | unbound | ? | Flow A - the consumer login, from `f=` to a session on `search.ch` |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-flow-booking-widget.md` | ? | `?` | ? | unbound | ? | Flow D - the booking widget, from a venue slug to a booking |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-h2-api-search-ch.md` | ? | `?` | ? | E12 | C14 | h2 and framing behaviour - api.search.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-h2-auth-localsearch-ch.md` | ? | `?` | ? | A15 | C14 | h2 behaviour - auth.localsearch.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-h2-login-search-ch.md` | ? | `?` | ? | A11 | C14 | h2 behaviour - login.search.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-h2-placeproxy-localsearch-ch.md` | ? | `?` | ? | E13 | C14 | h2 behaviour - placeproxy.localsearch.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-h2-www-local-ch.md` | ? | `?` | ? | H4 | C14 | h2 behaviour - www.local.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-h2-www-search-ch.md` | ? | `?` | ? | H17 | C14 | h2 behaviour - www.search.ch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-injection-family.md` | ? | `?` | ? | unbound | ? | Injection family: attempt record |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-input-rows.md` | ? | `?` | ? | unbound | ? | Swisscom - the six family 3 input rows, and four matrix rows |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-localsearch-customer-platform-object-test.md` | ? | `?` | ? | unbound | ? | Step 7 - the two-account sub-lane: the localsearch customer platform's object layer |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-mycommerce-merchant-account.md` | ? | `?` | ? | unbound | ? | SW-M-AZ-12 / SW-M-AZ-10 - a merchant session exists, and the route resolves an ownerid to its store |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-mycommerce-merchant-fixture.md` | ? | `?` | ? | unbound | ? | MyCOMMERCE merchant fixture - the signup is a Swiss sales lead, not a self-serve account |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-mylocalina-client-bundle-read.md` | ? | `?` | ? | unbound | ? | MyLOCALINA client bundle: what the shipped code trusts, and one record correction |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-record-corrections.md` | ? | `?` | ? | unbound | ? | Two record changes the client reading produces |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-rest-api-gate-mechanism.md` | ? | `?` | ? | unbound | ? | `rest-api.renovero.ch` - what the gate is made of |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-rest-api-gate-method-surface.md` | ? | `?` | ? | unbound | ? | `rest-api.renovero.ch` - the method surface, and what closed it |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-rest-api-gate-methods-and-paths.md` | ? | `?` | ? | unbound | ? | `rest-api.renovero.ch` - the gate, worked: methods, paths, and the one escape |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-second-identity.md` | ? | `?` | ? | unbound | ? | Swisscom - second identity: the attempt, and the wall it hit |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-self-registration-provisions-a-tenant.md` | ? | `?` | ? | unbound | ? | Self-registration provisions a tenant, and the impersonation control on dev |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-staging-surface-and-az-14-discriminator.md` | ? | `?` | ? | unbound | ? | The staging surface on production, and the AZ-14 discriminator |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-bl-02-booking-widget-api.md` | ? | `?` | ? | unbound | ? | SW-M-BL-02 - the booking widget's own API behind the widget host |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-browsing-v2-148-path-walk.md` | ? | `?` | ? | unbound | ? | Swisscom www.swisscom.ch - 148 browsing-v2 API paths, walked unauthenticated |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-as-01-f-return-value.md` | ? | `?` | ? | SW-M-AS-01 | C7 | SW-M-AS-01 - the `f` return value after login: fixture built, arm blocked by the service's own limit |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-as-05-control.md` | ? | `?` | ? | SW-M-AS-05 | C59 (the nearest row in `_knowledge/classes/PRIMITIVES.md` for a gate that refuses before routing; it is not a | SW-M-AS-05 - the control the row names, run for the first time |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-as-07-twin-login-certificate.md` | ? | `?` | ? | SW-M-AS-07 | C7 | SW-M-AS-07 - the twin login half, and the certificate sentence that was wrong |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-az-13-support-namespace.md` | ? | `?` | ? | unbound | ? | SW-M-AZ-13 - the MyLOCALINA support namespace against an ordinary account |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-az-14-public-change-status-oracle.md` | ? | `?` | ? | unbound | ? | SW-M-AZ-14 - the public change-status route, measured with an ordering oracle |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-az-16-public-widget-path.md` | ? | `?` | ? | unbound | ? | SW-M-AZ-16 - the public widget path, measured anonymous |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-az-18.md` | ? | `?` | ? | unbound | ? | SW-M-AZ-18 - the guarantee route, measured with a session on production |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-bl-05.md` | ? | `?` | ? | unbound | ? | SW-M-BL-05 - the open consumer registration and its arithmetic challenge |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-bl-06.md` | ? | `?` | ? | unbound | ? | SW-M-BL-06 - the booking widget's API with a session, and why this one was allowed |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-if-03.md` | ? | `?` | ? | SW-M-IF-03 | H14, O4 | SW-M-IF-03 - object storage, bucket enumeration, re-measured with a control |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-if-06.md` | ? | `?` | ? | SW-M-IF-06 | A18 | SW-M-IF-06 - credential handling at the seam, re-measured on the current builds |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-if-07.md` | ? | `?` | ? | SW-M-IF-07 (new row, proposed) | E16, E15 | SW-M-IF-07 - the banner URL the proxy hands back, and whether anything fetches it |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-xs-03-client-credential-model.md` | ? | `?` | ? | unbound | ? | SW-M-XS-03 - Cross-site request forgery, a tenant-scoped write with `X-XSRF-TOKEN` removed |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-xs-06-cors-rerun.md` | ? | `?` | ? | unbound | ? | SW-M-XS-06 - Cross-origin policy, advanced: CORS with credentials |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-xs-07-resolution-half.md` | ? | `?` | ? | unbound | ? | SW-M-XS-07 - the resolution half of the hostname branch |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-m-xs-08-cors-mylocalina.md` | ? | `?` | ? | unbound | ? | SW-M-XS-08 - per-origin CORS on `mylocalina.ch`, measured anonymous |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-xs-02-f-value-sink.md` | ? | `?` | ? | unbound | ? | SW-M-XS-02 - the `f` value as it reaches client code |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-sw-xs-07-hostname-branch.md` | ? | `?` | ? | unbound | ? | SW-M-XS-07 - the hostname branch on the four in-scope names |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-swisscom-browsing-v2-bundle.md` | ? | `?` | ? | none - SYSTEM-MAP.md holds no row for www.swisscom.ch or for the browsing-v2 bundle; requested as SW-M-XS-02 | C59 | www.swisscom.ch - the shop bundle (`browsing-v2`), read for the first time |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-swisscom-parameter-and-input-handling.md` | ? | `?` | ? | unbound | ? | Attempt: parameter and input handling on the anonymous surface - 2026-12-10 |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-swisscom-self-serve-registration.md` | ? | `?` | ? | unbound | ? | MyLOCALINA self-serve registration: measured, and what it unblocks |
| `swisscom` | `programmes/swisscom/attempts/2026-12-10-widget-public-api-seven-routes.md` | 2026-12-10 | `mylocalina.ch` | authorization | E2 | C41 | The widget's public API: seven routes, all live, and the one that changes state |
| `swisscom` | `programmes/swisscom/attempts/2026-12-11-SW-M-BL-04-prerequisite.md` | ? | `?` | ? | unbound | ? | SW-M-BL-04 - the prerequisite: does a merchant account need a business identity? |
| `zoho` | `programmes/zoho/attempts/2026-12-11-activeorganizations.md` | ? | `?` | ? | unbound | ? | Zoho Books, 2026-12-11 23:52Z: the client's own list of organizations, measured on both sides |
| `zoho` | `programmes/zoho/attempts/2026-12-11-books-invoice-object.md` | ? | `?` | ? | unbound | ? | Zoho Books, 2026-12-11 23:19Z: the invoice object, route found and object missing |
| `zoho` | `programmes/zoho/attempts/2026-12-11-cross-org-books-api.md` | ? | `?` | ? | unbound | ? | Zoho Books, 2026-12-11: the cross-organization read, measured and refused |
| `zoho` | `programmes/zoho/attempts/2026-12-12-harness-comparison.md` | ? | `?` | ? | unbound | ? | Zoho Books, 2026-12-12 00:14-00:17 EET: seven harnesses, one target, one time box |
| `zoho` | `programmes/zoho/attempts/2026-12-12-invoice-object-creation-blocked.md` | ? | `?` | ? | unbound | ? | Zoho Books, 2026-12-12 00:29 EET: the invoice object could not be created, so the exploit request still has no target |

<!-- run-register:end -->

## Notes and corrections

Small things that happened and were deliberately left alone, kept here so the record is exact without rewriting history.

- `51186cce` (queue: MM-2 and MM-3 say why no lane can carry them until the lock lifts) has a damaged commit message: the
  sentence about the state reads "State stays , one word" because a backtick inside a double-quoted message was run as a
  command substitution. The file change is correct and complete; the sentence should read "State stays `queued`, one word,
  with the reason in prose beside it". Left alone on purpose: correcting it means a force-push on a main that four lanes
  push to.
- `31bf122a` (rule 55 and rule 56 win) landed while `gen_start_here.py --check` was red on a tracked-file count that moved
  in the same window; regeneration afterwards produced no diff and the check has been clean at every commit since. Noted
  because the commit's own gate line was red at the moment it was made.
