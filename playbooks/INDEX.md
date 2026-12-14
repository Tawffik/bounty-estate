# playbooks/INDEX.md - the class skill index, and the load path

**What this is.** One file per bug class, written as a procedure rather than a description, indexed here. A field
playbook in this directory (`security.md`, `recon.md`, ...) answers "what is the state of the art in this field"; a class
skill answers "what do I send next on this surface, and what would make me wrong".

**How the no-case rows read.** The marking is not uniform: five rows carry no verified case, and they say so in three ways - `no case found`, `none`, and `none (gate)` for the row that is a gate rather than a case. The authoritative figure is the count, five, not the phrase; a reader counting the words will get two.

**The load path, exact.** A lane reads `playbooks/INDEX.md` (this file), picks the class from the table below, and loads
`playbooks/<class>.md` before its first request on that class. Two loader lines point here and both are files a lane
already reads: rule 7 of `_shared/LANE-BRIEF.md` (read before the first step) and the pointer in
`_knowledge/classes/knowledge/INDEX.md` (the page loaded before the first request). A lane records what it loaded in its
attempt header, one line: `skill: playbooks/<class>.md`.

**A surface with no row here is an allowed answer.** Where nothing in this table covers the surface, the lane records
`skill: none - <what the library does not cover>` and stops, rather than opening the nearest row. `scripts/skill-load.py`
accepts that receipt with its reason and counts it separately, so the gap is recorded rather than closed by a guess: the
nearest-row habit is how a class gets invented and then measured.

## The row travels with the patch that adds the file

**Rule.** A patch that adds `playbooks/<class>.md` adds its numbered row here in the same patch. The counter reads this
table and nothing else, so a file without a row is a skill that can never carry a receipt, never be counted and never
appear on the never-cited list - invisible to the gate that enforces the receipt rule while sitting in the tree.

**Where the rule was broken, recorded so a replay does not reproduce it.** The r15 to r19 patches added nineteen class
files and touched this file in none of them; r20 and r21 added seven more the same way. Rows 42 to 60 were written by the
keeper at apply time, which left the tree correct and the patch series wrong: replaying the chain from the patches alone
lands a tree of sixty class files whose index reports forty-one, which is exactly the state an audit measured at
`900997eb` and reported as a defect. The tree is the fix; the series is the reason it needed fixing. From r22 onward the
row ships inside the patch, and a patch that adds a file without its row is refused rather than completed here.

## Why this directory has no lane row

`_knowledge/LANES.md` carries a row per project and per lane, and it has no row for `playbooks/`. That is a decision, not
an oversight, and it is recorded here so the next person does not rediscover it as a gap: the registry is generated from
`programmes/_INDEX.md` section 3, which lists the target programmes a lane works, and `playbooks/` is not a programme.
Giving it a row would change what the registry means in order to satisfy a checker.

A playbook's owner is its frontmatter. Each class skill carries `owner:` and the `used-by:` lanes that load it, which is
where ownership of this directory lives. Decided 2026-12-10.

## The format decision

I read the libraries that get used rather than the ones with the most stars: `anthropics/skills` (its `template/SKILL.md`
is five lines of encouragement and is the anti-model; `skills/skill-creator/SKILL.md` is 33 KB of procedure plus an eval
loop), `OpenHands/extensions` (`AGENTS.md` states the loading model - always-on repository rules versus a catalogue of
name, description and location with optional keyword `triggers:` frontmatter), `wyattowalsh/agents`
(`skills/pentest/SKILL.md` opens with a scope gate and a canonical vocabulary before any phase) and `stickman230/claude-pentest`
(numbered phases, a mandatory approval gate, and a named artifact per phase). What separates the skills that change
behaviour from the ones that do not is not length and not prose quality: the useful ones put the **trigger** in the
frontmatter so the agent knows when to open them, contain a **numbered procedure with literal commands**, name an
**artifact the run must produce**, and carry a **stop or refusal condition**. Everything else is a paragraph of
encouragement with a heading on it. So every skill here is: frontmatter (`name`, `description` written as a trigger,
`triggers`, `class`, `owner`, `used-by`, `feeds`, `fed_by`) and then exactly nine sections - WHEN TO USE, THE PRIMITIVE, THE REAL CASE,
THE TEST (numbered, literal requests), THE CONTROL, FALSE POSITIVES, WHAT IT PAYS, BENCHMARK, SOURCES. THE REAL CASE
names one published instance with its identifier and says how it actually worked, so the test below it is traceable to
something that happened to someone else's software; BENCHMARK is the two short lists that separate a report of this
class that gets accepted from one that gets rejected. No case is cited before it is registered in
`playbooks/CASE-LEDGER.md`, and a class with no verified case says so and records the queries it searched. The rule that makes it a
library and not a reading list: no section survives without a runnable step, and every skill names the artifact the
attempt must carry.

## The chain

Recon does not hand to a class; it hands to a classification, and the classification selects the skill. The chain is
walked in this order, and each hop names the file that owns it:

1. **Surface.** `playbooks/recon.md` and `playbooks/api-contract-first.md` produce the surface: hosts, operations, routes.
   Artifact: the operation inventory.
2. **Gate.** `playbooks/edge-vs-app.md` runs on every refusal before it is written down. No negative passes without it.
3. **Class.** This index maps the surface to a class skill. Id-bearing operations go to `playbooks/idor-object-level.md`;
   field selectors to `playbooks/occ-property-exposure.md`; tokens to `playbooks/jwt-session.md`; plugin routes to
   `playbooks/wordpress-authz.md`; per-user responses to `playbooks/cache-per-user.md`.
4. **Test.** The class skill's THE TEST, which is numbered requests, not a checklist.
5. **Evidence.** `_shared/EVIDENCE-STANDARD.md`: the pair that proves the instrument and the pair that proves the bug are
   different artifacts.
6. **Report.** The programme's `reports/` and the claim format in `_shared/CLAIM-FORMAT.md`.

Handoffs are declared twice, so the chain is machine-readable and not prose: in each skill's `feeds:` and `fed_by:`
frontmatter, and in the table below.

## The library

| # | Skill | Class | What it decides | Owner | Used by | Status |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | [api-contract-first.md](api-contract-first.md) | axis gap: API and mobile; C68 | read the app's own contract before probing; the decoy path and the uniform auth annotation | AT-06 | api | built 2026-12-10 |
| 2 | [edge-vs-app.md](edge-vs-app.md) | axis gap: infrastructure, cloud and recon; none (gate) | whether a refusal is the edge or the application, before any negative is written - a 403, 404 or 401 from Akamai, CloudFront, Cloudflare or the origin, when both look the same from outside | AT-06 | every lane | built 2026-12-10 |
| 3 | [idor-object-level.md](idor-object-level.md) | axis gap: auth and authz; C34, C41, C52 | which id-bearing route to run first, and the estate's control shape; routes to IDOR-ADMIN | AT-06 | api, savers-api, web-front | revised 2026-12-10 to nine sections; classification by refusal shape and the four-step method, cases GHSA-ffr5-g3qg-gp4f and CVE-2024-50633 |
| 4 | [jwt-session.md](jwt-session.md) | axis gap: auth and authz; C5, C36 | alg, kid, jku and revocation, and what a forged token must reach to count | AT-06 | closer, web-front | revised 2026-12-10 to nine sections, cases CVE-2020-26511 and two library records |
| 5 | [wordpress-authz.md](wordpress-authz.md) | axis gap: auth and authz; C62 nearest; stack rows 43-48, 53 | capability against nonce against logged-in, on a plugin route | AT-06 | web-front | revised 2026-12-10 to nine sections, case CVE-2025-13317 |
| 6 | [occ-property-exposure.md](occ-property-exposure.md) | axis gap: API and mobile; C65 | the `fields` projection diff, and the machine-readable twin of a public page | AT-06 | api | built 2026-12-10 |
| 7 | [cache-per-user.md](cache-per-user.md) | axis gap: server-side; C10, C63 | a public directive on a private object is not a finding until the anonymous arm returns the body | AT-06 | web-front | built 2026-12-10 |
| 8 | [ssrf-cloud-metadata.md](ssrf-cloud-metadata.md) | axis gap: server-side; C46, C61 | a fetcher you can point, and what the metadata service answers | AT-06 | api | revised 2026-12-10 to nine sections, cases CVE-2018-2463 and CVE-2020-26811 |
| 9 | [graphql.md](graphql.md) | axis gap: API and mobile; C52 nearest | introspection, batching, and per-field authorization on a resolver | AT-06 | api | built 2026-12-10 |
| 10 | [upload-parser.md](upload-parser.md) | axis gap: server-side; C67, C57 | the receiver's own validation order, and what the stored path does | AT-06 | web-front | built 2026-12-10 |
| 11 | [race-single-packet.md](race-single-packet.md) | axis gap: business logic and money; C33 | the single-packet primitive and the sequential control that must fail first | AT-06 | closer | revised 2026-12-10 to nine sections, case: Advanced Dynamic Pricing discount max_usage race |
| 12 | [recon-js-and-params.md](recon-js-and-params.md) | axis gap: infrastructure, cloud and recon; C68, C19 | the bundle as the app's own route and parameter list | AT-06 | web-front | built 2026-12-10 |
| 13 | [sqli.md](sqli.md) | axis gap: injection | the sort and filter parameters this estate already mapped, and the three-baseline discipline | AT-06 | api, savers-api, web-front | built 2026-12-10 |
| 14 | [sqli-blind.md](sqli-blind.md) | axis gap: injection | the smallest measurement that beats the noise floor, and the one-bit stop | AT-06 | api, savers-api | built 2026-12-10 |
| 15 | [nosqli.md](nosqli.md) | axis gap: injection | operator against syntax, on the one surface that could hold a document store | AT-06 | web-front, clinics-booking | built 2026-12-10 |
| 16 | [command-injection.md](command-injection.md) | axis gap: injection | the separator and OAST proof, and the id/whoami stop | AT-06 | api, web-front | built 2026-12-10 |
| 17 | [ldap-injection.md](ldap-injection.md) | axis gap: injection | filter-break on a directory login, and the wildcard control | AT-06 | web-front | built 2026-12-10 |
| 18 | [xpath-injection.md](xpath-injection.md) | axis gap: injection | node selection and the count oracle, on an XML-backed lookup | AT-06 | api, web-front | built 2026-12-10 |
| 19 | [ssti.md](ssti.md) | axis gap: injection | which delimiter evaluates, and why a SPA is the expected false positive here | AT-06 | web-front, clinics-booking | built 2026-12-10 |
| 20 | [ssi-injection.md](ssi-injection.md) | axis gap: injection; none | the enablement probe, on the rare host that still parses includes; no verified case exists | AT-06 | web-front | built 2026-12-10 |
| 21 | [xxe.md](xxe.md) | axis gap: injection | the benign entity before the file read, and two SAP cases on this estate's own product | AT-06 | api, web-front, clinics-booking | built 2026-12-10 |
| 22 | [expression-language-injection.md](expression-language-injection.md) | axis gap: injection | the Java expression position and the view-name arm; no verified case exists | AT-06 | api, web-front | built 2026-12-10 |
| 23 | [orm-injection.md](orm-injection.md) | axis gap: injection | the ORM renderer as the injection point, and the configuration that decides it | AT-06 | api, savers-api | built 2026-12-10 |
| 24 | [header-and-log-injection.md](header-and-log-injection.md) | axis gap: injection | header structure against log lookups, one primitive and one control | AT-06 | api, web-front | built 2026-12-10 |
| 25 | [path-traversal.md](path-traversal.md) | axis gap: injection; traversal | the two normalisations, and the version line that decides the class | AT-06 | web-front, clinics-booking | built 2026-12-10 |
| 26 | [deserialization-java.md](deserialization-java.md) | axis gap: injection; deserialization | parser proof and class proof before any chain, and the written-permission rule | AT-06 | api, closer | built 2026-12-10 |
| 27 | [cache-deception.md](cache-deception.md) | axis gap: server-side; C10 nearest; C9, C11 adjacent | a cache that stores what the application marked private, proved by an anonymous arm | AT-06 | web-front | built 2026-12-10 |
| 28 | [xss-reflected.md](xss-reflected.md) | axis gap: client-side | the context read before any payload, and the role the reflection reaches | AT-06 | web-front | built 2026-12-10 |
| 29 | [xss-stored.md](xss-stored.md) | axis gap: client-side | the sanitizer arm and the renderer arm as one pair, never one without the other | AT-06 | web-front | built 2026-12-10 |
| 30 | [dom-xss.md](dom-xss.md) | axis gap: client-side | source to sink in the bundle, and which origin check a message listener makes | AT-06 | web-front | built 2026-12-10 |
| 31 | [csrf.md](csrf.md) | axis gap: client-side | what the token is bound to, before whether a browser can send the request at all | AT-06 | web-front | built 2026-12-10 |
| 32 | [cors-misconfiguration.md](cors-misconfiguration.md) | axis gap: client-side | reflected origin, then credentials, then a per-user body, in that order | AT-06 | web-front, api | built 2026-12-10 |
| 33 | [open-redirect.md](open-redirect.md) | axis gap: server-side | what leaves through the redirect: a hop, a form action, a code, or a cookie domain | AT-06 | web-front, api | built 2026-12-10 |
| 34 | [host-header-injection.md](host-header-injection.md) | axis gap: server-side | the absolute URL built from the request, and the token the link carries | AT-06 | web-front, api | revised 2026-12-10: inbox, transport, pacing, CDN ordering and the three-outcome vocabulary from the Arm A gap list |
| 35 | [http-request-smuggling.md](http-request-smuggling.md) | axis gap: server-side | the chain's parsers, and a timing differential that touches nobody else's traffic | AT-06 | web-front | built 2026-12-10 |
| 36 | [web-cache-poisoning.md](web-cache-poisoning.md) | axis gap: server-side | an unkeyed input, and a second client receiving the attacker's value | AT-06 | web-front | built 2026-12-10 |
| 37 | [bfla-authz.md](bfla-authz.md) | axis gap: auth and authz | which function a principal may call at all, and the internal component that answers from outside | AT-06 | api, web-front | built 2026-12-10 |
| 38 | [password-reset-logic.md](password-reset-logic.md) | axis gap: auth and authz | the proof of mailbox control: missing, unbound, or weak, decided by the account's state | AT-06 | web-front, api | built 2026-12-10 |
| 39 | [price-and-quantity-tampering.md](price-and-quantity-tampering.md) | axis gap: business logic and money | whether the server recomputes the price and the sign of the quantity | AT-06 | closer, api | built 2026-12-10 |
| 40 | [wallet-and-store-credit.md](wallet-and-store-credit.md) | axis gap: business logic and money | the two sides of a balance, read before and after, reconciled with the provider | AT-06 | closer, api | built 2026-12-10 |
| 41 | [voucher-and-coupon-abuse.md](voucher-and-coupon-abuse.md) | axis gap: business logic and money | the scope a promotion limit is enforced against, and the arithmetic of stacking | AT-06 | closer, api | built 2026-12-10 |
| 42 | [refund-and-cancellation-logic.md](refund-and-cancellation-logic.md) | axis gap: business logic and money | who decided the amount, the destination and the owner, and what the provider's ledger says after | AT-06 | closer, api | built 2026-12-10 |
| 43 | [mass-assignment.md](mass-assignment.md) | axis gap: API and mobile | which fields the server chose, and whether the client supplied the column name instead | AT-06 | api, web-front | built 2026-12-10 |
| 44 | [api-versioning.md](api-versioning.md) | axis gap: API and mobile | whether the fix and the authorization reached every version that still serves the same object; deprecated routes live here rather than in a second file | AT-06 | api, web-front | built 2026-12-10 |
| 45 | [websocket.md](websocket.md) | axis gap: API and mobile | what authenticated the handshake and what authorized each frame, because a socket carries cookies across origins | AT-06 | api, web-front | built 2026-12-10 |
| 46 | [android-exported-components.md](android-exported-components.md) | axis gap: API and mobile | which components another app can start, and what each does with the intent it was handed | AT-06 | api | built 2026-12-10 |
| 47 | [ios-url-schemes.md](ios-url-schemes.md) | axis gap: API and mobile | who else can claim the scheme, and what the URL the app receives can make it do | AT-06 | api | built 2026-12-10 |
| 48 | [certificate-pinning.md](certificate-pinning.md) | axis gap: API and mobile | what the app actually trusts on the wire, and what crossed the connection that paid for the finding | AT-06 | api | built 2026-12-10 |
| 49 | [dependency-confusion.md](dependency-confusion.md) | axis gap: infrastructure, cloud and recon | which registry answers an internal package name, and the install callback that proves it | AT-06 | api, web-front | built 2026-12-10 |
| 50 | [subdomain-takeover.md](subdomain-takeover.md) | axis gap: infrastructure, cloud and recon | the provider's own not-found page at the target, and what the name carries | AT-06 | web-front, api | built 2026-12-10 |
| 51 | [cloud-storage.md](cloud-storage.md) | axis gap: infrastructure, cloud and recon | the bucket's own listing, and the owner classification that follows | AT-06 | api, web-front | built 2026-12-10 |
| 52 | [cicd-exposure.md](cicd-exposure.md) | axis gap: infrastructure, cloud and recon | the trigger-and-ref pair against the job's secret scope | AT-06 | api | built 2026-12-10 |
| 53 | [exposed-admin-panels.md](exposed-admin-panels.md) | axis gap: infrastructure, cloud and recon | whether the gate is identity or authorisation, with the fabricated-path control | AT-06 | web-front, api | built 2026-12-10 |
| 54 | [source-map-recovery.md](source-map-recovery.md) | axis gap: infrastructure, cloud and recon | the map that parses into a sources list, and the names it hands you | AT-06 | web-front | built 2026-12-10 |
| 55 | [secret-scanning.md](secret-scanning.md) | axis gap: infrastructure, cloud and recon | the path inside the artefact, and one read-only identity call | AT-06 | api, web-front | built 2026-12-10 |
| 56 | [dns-misconfig.md](dns-misconfig.md) | axis gap: infrastructure, cloud and recon | the parent's delegation against the provider's answer for the zone | AT-06 | web-front | built 2026-12-10 |
| 57 | [certificate-transparency.md](certificate-transparency.md) | axis gap: infrastructure, cloud and recon | the name list, its partiality, and the one name that answers | AT-06 | web-front | built 2026-12-10 |
| 58 | [http-parameter-pollution.md](http-parameter-pollution.md) | axis gap: bypass and chains | which component reads the gate parameter and which one acts, when it appears twice | AT-06 | web-front, api | built 2026-12-10 |
| 59 | [unicode-normalisation.md](unicode-normalisation.md) | axis gap: bypass and chains | the order of filtering and canonicalisation, proved at the sink | AT-06 | web-front, api | built 2026-12-10 |
| 60 | [second-order-exploitation.md](second-order-exploitation.md) | axis gap: bypass and chains | the write, the benign echo, and the read that executes it | AT-06 | api, web-front | built 2026-12-10 |
| 61 | [encoding-bypass.md](encoding-bypass.md) | axis gap: bypass and chains; CWE-177 nearest | how many times each component decodes, and which string the validator actually judged | AT-06 | web-front, api | built 2026-12-10 |
| 62 | [polyglot-payloads.md](polyglot-payloads.md) | axis gap: bypass and chains; CWE-434 nearest | which property was validated, and which one decides how the file is served | AT-06 | web-front, api | built 2026-12-10 |
| 63 | [waf-evasion.md](waf-evasion.md) | axis gap: bypass and chains; CWE-693 nearest | whether the block is the filter's decision or the application's, and where the two stop agreeing | AT-06 | web-front, api | built 2026-12-10 |
| 64 | [chain-building.md](chain-building.md) | axis gap: bypass and chains; composition, no single CWE | which hop carries a value into the next, and the end state it reaches | AT-06 | web-front, api | built 2026-12-10 |
| 65 | [chain-proof.md](chain-proof.md) | axis gap: bypass and chains; composition, no single CWE | how to reach the end state with identities you created, and which hops ran against the live target | AT-06 | web-front, api | built 2026-12-10 |
| 66 | [env-and-config-exposure.md](env-and-config-exposure.md) | axis gap: information disclosure; CWE-538 nearest | whether a config path hands back the file's own text, and what each key in it opens | AT-06 | web-front, api | built 2026-12-10 |
| 67 | [vcs-metadata-exposure.md](vcs-metadata-exposure.md) | axis gap: information disclosure; CWE-538 nearest | whether the repository reconstructs into source, and the credentials and unreachable routes inside it | AT-06 | web-front, api | built 2026-12-10 |
| 68 | [backup-archive-exposure.md](backup-archive-exposure.md) | axis gap: information disclosure; CWE-538 nearest | whether the archive downloads, what its file list holds, and the config inside it | AT-06 | web-front, api | built 2026-12-10 |
| 69 | [verbose-error-and-debug-page.md](verbose-error-and-debug-page.md) | axis gap: information disclosure; CWE-209 nearest | which values an error page prints, and the version that maps to a known CVE | AT-06 | web-front, api | built 2026-12-10 |
| 70 | [upload-metadata-exposure.md](upload-metadata-exposure.md) | axis gap: information disclosure; CWE-359 nearest | whether a marker you planted comes back out of the file the recipient downloads | AT-06 | web-front | built 2026-12-10 |

| 71 | [exposed-management-endpoint.md](exposed-management-endpoint.md) | axis gap: misconfiguration and exposed services; CWE-16 nearest | what a management endpoint returns to an anonymous caller, and which property names or dump contents open something | AT-06 | api, web-front | built 2026-12-10 |
| 72 | [exposed-orchestration-api.md](exposed-orchestration-api.md) | axis gap: misconfiguration and exposed services; CWE-306 nearest | which verbs the anonymous principal has on which resources, and whether a secret is readable by name | AT-06 | infra | built 2026-12-10 |
| 73 | [exposed-container-registry.md](exposed-container-registry.md) | axis gap: misconfiguration and exposed services; CWE-306 nearest | whether the catalogue lists, and what one image's config and layers carry | AT-06 | infra | built 2026-12-10 |
| 74 | [default-credentials.md](default-credentials.md) | axis gap: misconfiguration and exposed services; CWE-1392 nearest | whether the documented default still authenticates, established from the product before one request | AT-06 | web-front, api | built 2026-12-10 |
| 75 | [exposed-ci-dashboard.md](exposed-ci-dashboard.md) | axis gap: misconfiguration and exposed services; CWE-306 nearest | whether the identity in front of a build dashboard authenticates anyone or authorizes staff, and what a signed-in stranger sees | AT-06 | infra, web-front | built 2026-12-10 |
| 76 | [secret-in-url.md](secret-in-url.md) | axis gap: information disclosure; CWE-200 nearest | a token, session id or personal data in the query string, path or fragment, whether it reaches a party outside the application - address bar, browser history, access log, referer - and how long it lives | AT-06 | web-front, api | built 2026-12-10 |
| 77 | [user-enumeration.md](user-enumeration.md) | axis gap: information disclosure; CWE-204 and CWE-203 nearest | whether the two branches of a flow are distinguishable beyond the flow's own noise | AT-06 | web-front, api | built 2026-12-10 |
| 78 | [unauthenticated-asset-url.md](unauthenticated-asset-url.md) | axis gap: information disclosure; CWE-284 and CWE-639 nearest | whether the URL is the only credential, and what an answer to a caller with no session proves | AT-06 | web-front, api | built 2026-12-10 |
| 79 | [deleted-content-still-served.md](deleted-content-still-served.md) | axis gap: information disclosure; CWE-212 nearest | whether deletion reached the bytes or only the view | AT-06 | web-front, api | built 2026-12-10 |
| 80 | [api-over-serialization.md](api-over-serialization.md) | axis gap: information disclosure; CWE-213 and CWE-200 nearest | which named field reaches a caller who has no business with it, and the privilege differential that proves it | AT-06 | api, web-front | built 2026-12-10 |
| 81 | [archive-snapshot-exposure.md](archive-snapshot-exposure.md) | axis gap: dorking and OSINT; CWE-200 nearest | the archive holds a copy of what the live URL once served - the capture is that copy, dated, and it survives the fix; the live URL is then asked only for a value the estate owns | AT-06 | web-front, api | built 2026-12-10 |
| 82 | [search-index-exposure.md](search-index-exposure.md) | axis gap: dorking and OSINT; CWE-200 nearest | the search index holds a pointer to what the live URL serves now - the entry outlives the page and the copy is the index's, not the archive's | AT-06 | web-front | built 2026-12-10 |
| 83 | [asn-and-netblocks.md](asn-and-netblocks.md) | axis gap: dorking and OSINT; no case found, recorded 2026-12-10 | whether an in-scope address answers on a port no published name points at, and which class file takes over | AT-06 | web-front, api | built 2026-12-10 |
| 84 | [dork-file-discovery.md](dork-file-discovery.md) | axis gap: dorking and OSINT; no case found, recorded 2026-12-10 | which class file owns what the query found, and whether the programme permits search-based discovery | AT-06 | web-front, api | built 2026-12-10 |

| 85 | [postmessage-handler.md](postmessage-handler.md) | axis gap: client-side; CWE-346 and CWE-79 nearest | what the origin comparison actually compares, and which sink a message from an origin you control reaches | AT-06 | web-front | built 2026-12-10 |
| 86 | [prototype-pollution.md](prototype-pollution.md) | axis gap: client-side; CWE-1321 nearest | whether a user-supplied key reaches the prototype, and which sink the inherited value changes | AT-06 | web-front, api | built 2026-12-10 |
| 87 | [dom-clobbering.md](dom-clobbering.md) | axis gap: client-side; CWE-693 and CWE-79 nearest | whether markup you control can shadow a property the code or the sanitizer reads, and what that makes it skip | AT-06 | web-front | built 2026-12-10 |
| 88 | [recon.md](recon.md) | field playbook: surface building; feeds family 7 (infrastructure, cloud and recon) | which recon technique wins when the surface has to be built before a class can be chosen, and that the cache question is asked before the S5 work rather than at it - the vector detail stays in `_shared/RECON-OSINT.md`, which owns it | AT-06 | every lane | field playbook, written 2026-12-06; row added 2026-12-10 |
| 89 | [security.md](security.md) | field playbook: web and API as a discipline; no class of its own | how a programme's AI-report policy and its duplicate detection change what is worth sending, with the published figures it rests on | AT-06 | every lane | field playbook, written 2026-12-06; row added 2026-12-10 |
| 90 | [content-production.md](content-production.md) | field playbook: content production; no hunting class | what the publishing surface should carry, and the file's own statement that no verifiable measurement of credibility exists | AT-06 | every lane | field playbook, written 2026-12-06; row added 2026-12-10 |
| 91 | [dba.md](dba.md) | field playbook: DBA and data; feeds family 1 (injection) at the schema and locking layer | which migration and locking behaviour decides what a timing or locking measurement on the estate means | AT-06 | api | field playbook, written 2026-12-06; row added 2026-12-10 |
| 92 | [cloud.md](cloud.md) | field playbook: cloud; feeds family 7, and the frame for row 8 `ssrf-cloud-metadata.md` and row 51 `cloud-storage.md` | that identity rather than network position is the dominant cloud attack path, and what that makes worth testing | AT-06 | every lane | field playbook, written 2026-12-06; row added 2026-12-10 |
| 93 | [information-disclosure-plan.md](information-disclosure-plan.md) | field playbook: information disclosure family; no class of its own; feeds rows 51, 54, 55, 66-70, 76-82 | a target-agnostic method in twenty-one sections: thirty-one chain entries in four blocks (six observed chains mapped step by step against the library, one of ours that the reviews kept, twelve built by recombination, twelve that start from an artefact the world publishes), eight entries demoted with the condition that would bring each back, six angles outside the ten classes that may mean the class selection itself is wrong, a second lane of twenty-four people-and-process scenarios with execution classes A, B and C in every row (section 1b), and a third lane of thirty-four sourcing places worked from the data back to the target (section 1c), whose arithmetic - four of the register's ten paid rows, $1,900, against D9's $63,000 all on the target's own application - is why it sits early in the run-sheet; and, after the run-sheet, the three sections that make it a system rather than a document: the attempt record that gives the plan a memory (section 14a, eleven fields, an append-only file per target, a dedupe read in phase 0), the selection and abandon rule that decides where to point the method and when to leave (section 14b, five columns per programme and an explicit three-hour abandon), and the authenticated position without which every two-position class is unmeasurable (section 14c, the test-account clause with its read date and an identity register); beneath them a judgement layer (invariant, control, oracle, impact ladder) and an evidence layer (ten classes, a money-by-class table that sets the order a night is spent in, marked narrowings, a 55-row register - 37 PROVEN, 13 CLAIMED, 5 WRONG, 10 with a platform-shown dollar figure - 35 tools, and the WRONG list); the impact sentence goes into the attempt header before any traffic, a per-target checklist of seventeen fields is filled at run time so the method names no programme, and the run-sheet is ordered by the money table rather than by class number; every artefact of the build sits in research/2026-12-11/INDEX.md, indexed with what each one decided and whether its content reached the plan | AT-06 | web-front, api | built 2026-12-11 |
| 94 | [clickjacking.md](clickjacking.md) | axis gap: client-side | whether a frame reaches a control whose click has a consequence, and the header read per response rather than per site - the twin that lacks the header, the overlay geometry, the state change read back from the victim identity, and the JavaScript-defence arm (double-click) for a page protected only by a dialog; the class pays only where the framed action is a privilege or credential change | AT-06 | web-front | built 2026-12-14, case GHSA-j66v-hvqx-5vh3 |
| 95 | [saml.md](saml.md) | axis gap: auth and authz; C6, C7, C36 | the binding between the node that was signed and the node that was read: metadata signing requirements, the decoded Response's nine fields, node confusion (XSW), parser differential, audience/recipient/InResponseTo/NotOnOrAfter arms, and signature-presence arms; a session as an identity you created is the evidence | AT-06 | web-front, api | built 2026-12-14, cases CVE-2024-45409 and CVE-2025-25291 |
| 96 | [anonymous-path-walk.md](anonymous-path-walk.md) | method file: unauthenticated surface walk; feeds family 7 (infrastructure, cloud and recon) | the walk a lane runs before S3: transport proof before any row is written, the twin control at both ends, one GET per path at the programme's rate, the substitution convention (400 proves the route exists, 405 is a fact about your list), the four dismissal groups, and the body rule that keeps a probe from writing | AT-06 | web-front, api | method, written 2026-12-10 off a 238-path Superdrug walk; row added 2026-12-14 |

The library stands at **96 rows**. **89 are class skills across eleven families** (injection; client-side; server-side; auth and authz; business
logic and money; API and mobile; infrastructure, cloud and recon; bypass and chains; information disclosure;
misconfiguration and exposed services; dorking and OSINT), of which **84 carry a case read at the primary record and 5 are
documented no-case**; **6 are field playbooks** - `recon.md`, `security.md`, `content-production.md`, `dba.md`,
`cloud.md` and `information-disclosure-plan.md` - which answer what the state of the art is in a field, carry no class falsifier, and are not counted as
class coverage. The ninety-sixth row, `anonymous-path-walk.md`, is a method file rather than a field playbook: it carries the
unauthenticated walk a lane runs before S3, and it sits in this table because a file with no row can never carry a receipt,
which is the rule the r15 to r21 paragraph above records. The first five were written on 2026-12-06, before the row-travels-with-the-patch rule below, and carried no
row until 2026-12-10; the sixth, `information-disclosure-plan.md`, shipped with its row in one patch on
2026-12-11; the effect was that `scripts/skill-load.py` refused any receipt naming one of them, so a lane that
read the honest source was told it had invented it. The figure of about 120 that stood here was a ceiling nobody measured - eleven families times about
eleven files - and it is retired as of 2026-12-10. So is the 89 that replaced it: retired rather than padded, because the
two rows that would have reached it had no readable case. A family ships the files that carry a real test and a verified
case, and says which ones it left thin. A class that is not in this table has no skill yet, and the honest place to
record that is the gap list below, not a stub file that reads like coverage.

**Names from the earlier class list that are already here.** That list is a list of class names, not of files, and seven of its
names are rows above under another label. They are revised in place rather than written again as near-duplicates, and
the mapping is recorded here so the table stays true: `ssrf-cloud-metadata.md` (row 8) is the SSRF entry for family 3;
`race-single-packet.md` (row 11) the race entry for family 5; `upload-parser.md` (row 10) the file-upload entry for
family 3; `idor-object-level.md` (row 3) the IDOR/BOLA entry for family 4; `jwt-session.md` (row 4) the JWT entry for
family 4; `graphql.md` (row 9) the GraphQL entry for family 6; `wordpress-authz.md` (row 5) the WordPress plugin entry
for family 4. Cache is two classes and not one: `cache-per-user.md` (row 7) is a private object answering a shared
cache, and `cache-deception.md` (row 27) is a cache storing what the application itself marked private. The second was
written because the first's falsifier does not reach it, not because the name was free. A family that reaches one of
these names extends the file it already has and says so in the patch; it does not add a row.

The cases behind these files, the ones that were rejected and why, and the classes with no verified case at all
live in [CASE-LEDGER.md](CASE-LEDGER.md). It is part of the library rather than an appendix: a case is cited only after it
is registered there.

## What already existed, measured 2026-12-10

The library was not empty, and saying what it holds changes what is worth writing.

- **`_knowledge/classes/knowledge/` holds 14 class files.** Two carry runnable blocks: `IDOR-ADMIN.md` with 10
  `CONFIRMED BY` blocks, all ten carrying `TEST`, and `BUSINESS-LOGIC.md` with 7, all
  seven carrying `TEST`. Recounted 2026-12-10 with `grep -c '^- CONFIRMED BY:'` on each file; the counts that stood here
  included the table header row, which is not a block. The other twelve carry a falsifier, a
  shape table with sources, "what separated the paid report", reach on our stacks and the class-axis rows - which tells a
  lane what closes a class, not what to send.
- **`playbooks/class-techniques.md`** covers C1-C7 as a 16-field decision table with a winner and a discriminator per class,
  and no numbered request sequence. It is the best file in the tree for choosing a technique and the wrong file for
  executing one.
- **`_knowledge/classes/PRIMITIVES.md`** holds 68 technique rows; `MAP-superdrug.md` maps 30 of them to this estate's
  surfaces, including the ten id-bearing routes and the ten sort-parameter routes.
- **The field playbooks** (`security.md`, `recon.md`, `spec-vs-behaviour.md`, `osint.md`) carry the platform numbers, the
  method and the failure modes. They are read once per field; a class skill is read once per class.

So the defect this library had was never missing class names. It was missing procedure, and the two files that have
procedure are the two classes where this estate has actually landed results.

## The gap list, ranked by the decision it would have changed

These eight were the ranking the first wave was built against, kept as the record of why each file exists. They are
history. One home per kind: a missing primitive row goes to `_knowledge/classes/PRIMITIVE-GAPS.md`, and a missing class
skill is recorded here, appended to this section. Neither list restates the other's items, so a gap is written in one
place and found in one place.

1. **Read the contract before the surface** (`api-contract-first`, built). `/api-docs` answers a 9-byte "Not found"; every
   lane read it as "the docs are closed" and 433 cells sat unmeasured until `/api/v2/api-docs` was found from a tab. The
   same root cause burned two POSTs on a body missing a field the contract names.
2. **Edge refusal versus application refusal** (`edge-vs-app`, built). A 403 with an Akamai reference number was read as
   adaptive throttling and written into two lanes' files; the variable was the user-agent. Every negative in the record is
   downstream of this distinction.
3. **Object-level authorization** (`idor-object-level`, built as a router). The library already has the best blocks in the
   tree for this class; what it lacked was the order to run the ten mapped routes in, the measured control shape, and the
   false positives that have cost time. A rewrite would have thrown away the blocks.
4. **JWT and session verification** (`jwt-session`, built). `ACCOUNT-TOKEN-LIFECYCLE.md` covers lifecycle with 2 blocks
   and no alg/kid/jku procedure. Live in three places: the storefront token in `localStorage` (spartacus row 26), the
   reset-token reuse claim that did not reproduce, and the clinical Next.js session.
5. **WordPress capability versus nonce** (`wordpress-authz`, built). The pharmacy host, twelve stack rows (43-48, 53),
   and zero runnable blocks anywhere in the tree.
6. **Property-level exposure through `fields`** (`occ-property-exposure`, built). Every OCC route takes the selector.
   `C65` exists, but `ANON-READ.md` is about anonymous routes and has no projection diff.
7. **Per-user cache** (`cache-per-user`, built). `CACHE-DESYNC.md` has a falsifier and a first test, no blocks; and the
   estate's worked example is negative - a private object with `cache-control: public` whose anonymous arm answers 401.
8. The remaining five, all built on 2026-12-10: `ssrf-cloud-metadata`, `graphql`, `upload-parser`, `race-single-packet`, `recon-js-and-params`. With those, all twelve in the table above are written, and the next batch is whatever a lane reaches that has no file.

Deliberately not written for this estate: the agent/MCP family (`C1`-`C4`, `C16`-`C18`, `C39`, `C42`-`C45`,
`C49`-`C51`), because this estate has no MCP server, agent runtime or LLM gateway. That is a snapshot and not a judgement:
the trigger to write it is an asset of that shape appearing in scope. Deserialization, closed 2026-12-09; web3 and mobile,
out of scope.

## The receipt: how a run proves it read the skill

Presence on disk is not use. The attempt header carries the file, beside the row and the primitive it already carries:

```
map_row: D5
primitive: 29
skill: playbooks/idor-object-level.md
```

`python3 scripts/skill-load.py --repo .` prints, per skill, how many attempts cite it and which skills nothing has ever
cited. `--check` refuses an attempt dated 2026-12-11 or later that names no skill, or names one that does not exist, and
counts the older attempts as debt rather than failing the tree for work done before the rule. `--prove` runs the refusal
cases on a temporary tree, so the check's green has been seen to turn red.

## Rules for writing a skill here

- One class per file, in the nine sections, in this directory, listed in the table above in the same commit.
- Every claim carries its source. An external claim cites the exact URL that was fetched, with what it contributed; an
  estate claim is marked `[I]` with the path or the lane and the date. A skill with no source is a guess and does not ship.
- Commands are run before they are written. If a one-liner has not been executed against a fixture of the right shape, it
  does not go in THE TEST.
- THE TEST is numbered requests or actions. "Test for X" is not a step.
- FALSE POSITIVES earns its keep: it is the section that stops a lane filing an inference, and on this estate the cells
  that died did so there.
- Name the owner and the used-by lanes in the frontmatter. A skill with no owner is nobody's to keep true.

## What this index does not do

- It does not replace `_knowledge/classes/knowledge/INDEX.md`, which is the class page a lane loads before the first
  request and which carries the estate's own results per class. This index is the procedure layer; that one is the record.
- It does not decide the target, the stage or the lane's order - `_knowledge/METHOD.md` and the programme's `PIPELINE.md`
  do that.
- It does not score findings. `_shared/COMPOSITE-RANKING-2026-12-09.md` does.
- Two open items for whoever owns the registry: `_knowledge/LANES.md` has no row for `playbooks/`, so these files have an
  owner in frontmatter and no row in the registry; and the class axis has no generic object-level authorization row, which
  is why `idor-object-level.md` names `C34`, `C41` and `C52` as the nearest rows rather than the row it exercises.
