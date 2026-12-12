# Class playbooks: 16 fields, sourced comparisons

**Written 6 December 2026. Version 1.0. Replaces the class sections of `playbooks/security.md` for the work itself;
that file keeps the state of the art and the platform numbers.**

The rule this file is built to: *"test for IDOR" is worth nothing.* What is worth something is which of four
techniques produced findings on this class of target, what each one costs, which one wins in practice, what decides
between them, and the source behind each claim. Every class below therefore names a **winner** and a **discriminator**,
not a menu. Where I could not source a comparison, the field says **unsourced** instead of filling it with advice.

**The sixteen fields, the same sixteen for every class.**

| # | Field | What goes in it |
|---|---|---|
| 1 | Class | the name, in the platform's vocabulary |
| 2 | Invariant broken | the sentence the system promises and does not keep |
| 3 | Where it pays | which target types from `_shared/METHOD-LAYER.md`, and which programmes on our map |
| 4 | Prior | how often this class is found and paid, with a source |
| 5 | Four techniques | cost, evidence produced, false-positive rate, source |
| 6 | Order | which technique first, and what decides |
| 7 | Control case | the request that must behave differently |
| 8 | Oracle | what proves it, mechanically |
| 9 | Impact ladder | what a triager accepts, rung by rung |
| 10 | Money | observed payout band and where |
| 11 | Duplicate risk | and the screen that reduces it |
| 12 | Tools | the four that matter |
| 13 | Evidence to capture | the minimum set |
| 14 | Kill conditions | what makes it intended behaviour |
| 15 | Stop rule | when the branch is done |
| 16 | Sources | and which fields are unsourced |

---

## C1: Object-level authorization (BOLA / IDOR)

**2. Invariant.** A principal may read or change an object only if that object belongs to them, and the check lives on
the object, not on the route.
**3. Pays at.** W2 above all, W3 second, W5 third. On our map: GitLab (authorization and access control named as a
focus), Shopify (access control across shops and staff), Capital.com (IDOR after the Tier 1 classes) [I,
`_shared/TARGET-SPINE.md`].
**4. Prior.** Valid IDOR reports rose 29% year on year and 116% over five years on HackerOne, while XSS flatlined [R,
https://www.hackerone.com/blog/ai-security-trends-2025, read 6 Dec 2026]. It is the largest single class in the modern
mix.

**5. Four techniques.**

| Technique | Cost | Evidence produced | FP rate | Source |
|---|---|---|---|---|
| **T-a Two-account, one object, swap the identifier** | 1–2h once two accounts exist | a request pair with only the token or the id changed, plus a read-back of the victim's state | very low | our invoice case: same object id, 200 as PDF for the non-owner, 403 as JSON for the owner's own route [I, `tawffik.github.io/reports/cross-tenant-invoice/`] |
| **T-b Sibling representation** (same object, second renderer: PDF/CSV/export/print) | 30 min per object type | two responses for one object, one gated and one not | low | same case: the ownership check existed on one representation and not the other [I, same] |
| **T-c Identifier enumeration and response-shape diffing** (numeric ids, UUIDv1, sequential references) | 2h, higher on large estates | a sampled distribution of 200/403 by id, with a boundary | medium: private objects can return 403 for reasons unrelated to ownership | OWASP API Security Top 10, API1:2023 [R, https://owasp.org/API-Security/editions/2023/en/0x11-t10/] |
| **T-d Source-assisted**: read the handler and find which routes call the ownership check | 3–4h, needs readable code | file:line of the check and of the route that skips it | low | GitLab source-read lane produced leads this way on the outbound/files path [I, `programmes/gitlab/notes/source-read/`] |

**The winner: T-a, the two-account id swap.** It wins because it is the only technique whose output a triager cannot
translate away: one object, two sessions, one identifier, and the victim's own read-back. T-b is the winner the moment
the first representation is clean, because a product that checks one renderer usually forgets the second. The
discriminator between them is one question: does the object have a second representation (export, PDF, print, mobile)?
If yes, T-b is a 30-minute test that T-a cannot replace.

**6. Order.** T-a first, always: it is the cheapest and it produces the only evidence a triager cannot argue with. T-b
second, because the same object through a second door is where our own record found its cleanest case. T-c only when
T-a and T-b are clean and the identifier space is guessable. T-d on W4/W5 where code is readable, and never as the first
move on a live SaaS.

**7. Control case.** The owner's own session requests the same object and gets 200. Without it, a 200 for the other
principal is a permissions question, not a finding.
**8. Oracle.** The victim's state read back through the victim's own session after the attacker's request changed it, or
a byte-identical private document returned to a non-owner. Not the status code.
**9. Impact ladder.** (i) another user's object readable → low; (ii) another tenant's object readable → high; (iii) write
or delete across tenants → critical; (iv) admin-level object writable by a low role → critical. State the rung, not the
class.
**10. Money.** GitLab average bounty $1,000–$1,370, Shopify $500–$900 with criticals far above [I,
`_shared/MONEY-MAP.md`].
**11. Duplicate risk.** High on large programmes. Screen: the programme's disclosed list, Hacktivity, the public tracker,
and the object type's own changelog. A generic "IDOR on /api/v1/users/{id}" is a coin flip; a named object plus a named
representation is not.
**12. Tools.** Two sessions in one proxy, an authorization-diff extension, `ffuf` for identifier sampling, and a script that replays the pair. Cost: Caido Basic is free and covers two projects and HTTPQL; `ffuf` is free, MIT; Burp Pro's price could not be verified from PortSwigger's own page (`playbooks/security.md` section 3).
**13. Evidence.** Two sessions, one object, the request pair, the read-back, and the exact ownership check that should
have run.
**14. Kill conditions.** The object is public by design; the second principal is a member of the same tenant by design;
the programme excludes the class at that privilege level (Wordfence excludes IDOR by name [I, `_shared/MONEY-MAP.md`]).
**15. Stop rule.** Every object type in the API inventory has had T-a and T-b run once, and every 200 is explained.
**16. Unsourced.** The per-technique false-positive rates are [J]; no published measurement exists that separates them.

---

## C2: Function-level authorization and auth bypass (BFLA, admin routes, forced browsing)

**2. Invariant.** A function is reachable only by the roles the product says may call it, and the check is on the
function, not only on the menu that hides it.
**3. Pays at.** W2, W3, W1 (forgotten admin panels on a wide estate).
**4. Prior.** Valid improper access control reports rose 18% year on year [R, HackerOne blog, same URL as C1].

**5. Four techniques.**

| Technique | Cost | Evidence produced | FP rate | Source |
|---|---|---|---|---|
| **T-a Role matrix from docs, then forced call as the lowest role** | 2h | the documented permission, the call, the response, and the effect | low | our BFLA write-up: a 200 on an admin route "is only the start, because a 200 says the server answered, not that it did anything" [I, `tawffik.github.io/reports/bfla-readback/`] |
| **T-b UI-to-API parity**: every action the UI hides, called directly | 1–2h | a request the UI never sends, answered | low | same |
| **T-c Verb and method tampering** (GET for POST, `X-HTTP-Method-Override`, trailing slash, case) | 1h | a method that bypasses the check the canonical method enforces | medium: framework routing differences are usually intended | OWASP WSTG, authorization testing [R, https://owasp.org/www-project-web-security-testing-guide/] |
| **T-d Token claim manipulation** (role claim, scope, `aud`, tenant claim) | 2–3h | a token the server accepts with a claim it should not honour | low, but only if the token is not signed with a key you cannot forge | OWASP API Security Top 10, API5:2023 [R, same] |

**The winner: T-a, documented role against forced call, with the effect read back.** It wins because the documented
permission is a written claim the programme itself made, so the report needs no interpretation: the docs say this role
may not, the request says it did. T-b is the same test with the UI removed as a witness, and it is where the misses
are. The discriminator: does the product publish a role model or a scope list? If it does, T-a; if it does not, T-b plus
the UI's own network log.

**6. Order.** T-a, then T-b, then T-d if the product uses scopes or claims. T-c last: it produces the most noise and the
most "works as intended" verdicts.
**7. Control case.** The same call from a role that should be allowed, succeeding with the same body.
**8. Oracle.** A state change observed from the other side, or data returned that the lowest role cannot obtain through
any legitimate route.
**9. Impact ladder.** Read of admin data → medium/high; state change by a low role → high; privilege escalation to
admin → critical.
**10. Money.** Same bands as C1; BFLA on admin routes tends to price above object reads because the blast radius is
larger [J].
**11. Duplicate risk.** Medium. Screen the product's own permission docs: if the docs say the role may do it, it is not a
finding.
**12. Tools.** Two sessions, a proxy with request replay, the product's own OpenAPI if it exists, and a permission matrix in a text file. Cost: Caido Basic free; Schemathesis free, MIT, and it is the tool that turns the schema into a coverage grid.
**13. Evidence.** The documented permission, the call, the response, the effect, and the identity used.
**14. Kill conditions.** The role genuinely holds the permission; the route is intentionally public (health, status,
docs); the programme excludes privilege escalation from a role it considers trusted. A handler registered only for logged-in users is not evidence that a low role cannot call it (`_shared/METHOD-LAYER.md` §3, rule 7).
**15. Stop rule.** Every function in the inventory has been called once at the lowest role, and every success is
explained.
**16. Unsourced.** Payout differential between BFLA and BOLA: **unsourced**, stated as judgement.

---

## C3: Tenant isolation

**2. Invariant.** Data belonging to organisation A is never readable or writable from organisation B, on any route,
including the ones that exist for support, migration, export and analytics.
**3. Pays at.** W2 (the highest-value class on our map), W5.
**4. Prior.** Cross-tenant reads are the class that produces the largest single payouts on SaaS programmes; our own map
records Shopify's critical average at $134,797 [I, `_shared/MONEY-MAP.md` §3]. That is one programme's number, not an
industry rate [R].

**5. Four techniques.**

| Technique | Cost | Evidence produced | FP rate | Source |
|---|---|---|---|---|
| **T-a Two tenants, every object type, the id swap** | 4h, the most expensive of the four | a pair per object type | very low | the same discipline as C1 T-a, with a second organisation instead of a second user [I] |
| **T-b Cross-tenant search, filter and sort**: inject the other tenant's identifier into a query parameter | 2h | a result set containing another tenant's rows | medium: some products aggregate public data by design | OWASP API1:2023, object-level authorization [R] |
| **T-c Export, report and analytics routes** | 2h | a file or a chart with another tenant's data | low | our record's aggregate/export check [I, `hunt-method-layer-v1.2.md` §2.D check 5] |
| **T-d Support and impersonation paths** | 1–3h, needs a support role | a session or a view that crosses the boundary with a support credential | low | unsourced; described here as a hypothesis from the shape of SaaS products [J] |

**The winner: T-a, two tenants and every object type.** It costs four hours against the others' two, and it is still
the winner, because a cross-tenant read is the only class on this type that reaches the critical rung, and T-a is the
only technique that produces it without an argument about whether the data was public. T-c is the second winner and the
cheapest of the four to miss: export routes are where the boundary is thinnest in our own record. The discriminator:
does the product have an export, report or analytics route? If yes, T-c runs in the same hour as T-a.

**6. Order.** T-a, then T-c, then T-b, then T-d if a support role is obtainable. Export routes are where the boundary is
thinnest in our own record.
**7. Control case.** The same request inside the tenant returns the data; the same request from the other tenant returns
nothing.
**8. Oracle.** A row, a file or a field that the other tenant can prove ownership of, read back from the attacker's
session.
**9. Impact ladder.** Metadata only → low; business data → high; credentials or personal data at scale → critical, and
this is the rung that pays.
**10. Money.** The top of the SaaS band; Shopify critical average $134,797 [I, `_shared/MONEY-MAP.md`].
**11. Duplicate risk.** Low for a specific object type, high for "tenant isolation on the search endpoint". Name the
route and the field.
**12. Tools.** Two organisations, two browsers or one proxy with two session profiles, a diff tool, and the export routes from the UI's own network log. Cost: Caido Basic free; `diff` free; nothing here needs a licence.
**13. Evidence.** Both organisations' identifiers, the request, the response, and a proof that the data belongs to the
other tenant (their own view of it).
**14. Kill conditions.** The data is public by design; the product's sharing model makes the cross-tenant read a feature
(the docs say so); the second organisation is one you created inside the same account hierarchy.
**15. Stop rule.** Every object type and every export route has had T-a run, and the sharing model is written down.
**16. Unsourced.** T-d's prevalence: no source; it is a hypothesis.

---

## C4: Business logic and state machine

**2. Invariant.** The state machine moves forward only through the transitions the product defines, and value is
computed server-side from server-side facts.
**3. Pays at.** W1 (checkout and coupons on commerce estates), W2, W6 (economic invariants).
**4. Prior.** Logic classes are the ones our own record keeps finding on commerce estates: Superdrug's cart and checkout
rows R1–R9 are a worked example [I, `programmes/superdrug/`]. Wordfence excludes business logic by name, which is itself
evidence the class is common enough to need an exclusion [I, `_shared/MONEY-MAP.md`].

**5. Four techniques.**

| Technique | Cost | Evidence produced | FP rate | Source |
|---|---|---|---|---|
| **T-a State-machine walk**: skip a step, repeat a step, reorder steps | 2h | a transition that should be impossible, with the resulting state | low | our checkout row set [I, `programmes/superdrug/`] |
| **T-b Value substitution**: price, quantity, currency, coupon, tax, shipping | 2h | an order whose total differs from the server's own arithmetic | low | PortSwigger business logic material [R, https://portswigger.net/research] |
| **T-c Concurrency on the same transition** (double spend, double claim, double refund) | 3h, needs a race harness | two states from one action | medium: some products reconcile asynchronously and the second write is lost harmlessly | single-packet attack and race work [R, PortSwigger] |
| **T-d Negative and boundary values** (negative quantity, zero price, overflow, rounding) | 1h | a computed value outside the intended range | medium: many products reject these correctly and the result is noise | OWASP WSTG business logic [R] |

**The winner: T-a, the state-machine walk.** It wins because the product's own rules are the finding, and a skipped or
repeated transition needs no payload, no tool and no unusual request, which is why it survives triage. T-b is the
second winner on commerce estates, where the total is arithmetic the server must own. The discriminator: is there a
state machine (invite, approve, refund, transfer)? If yes, T-a. If the flow is a single form with a price, T-b.

**6. Order.** T-a, then T-b, then T-d, then T-c. The state machine is where the product's own rules are, and the rules
are the finding.
**7. Control case.** The same flow performed correctly, producing the intended state.
**8. Oracle.** The actor's own account state before and after, and the server's own total.
**9. Impact ladder.** Cosmetic inconsistency → informational; a discount obtained once → low; repeatable or scalable
value → high; inventory or funds at risk → critical.
**10. Money.** Small on commerce programmes unless the value is scalable; the largest logic payouts come from
multi-tenant billing [J, unsourced].
**11. Duplicate risk.** High on big commerce brands, low on mid-size. Screen the programme's changelog for the flow.
**12. Tools.** Proxy, a scripted flow runner, a race harness, and a calculator you trust more than the page's. Cost: Caido Basic free; `ffuf` free; Burp's race features sit behind the per-user annual licence we could not verify.
**13. Evidence.** The intended flow, the abused flow, the resulting state, and the value difference.
**14. Kill conditions.** The product documents the behaviour; the "loss" is a rounding artefact with no scale; the
programme excludes logic classes.
**15. Stop rule.** Every transition in the flow has been walked, and every deviation is explained.
**16. Unsourced.** The per-technique hit rates; the payout band for logic classes generally.

---

## C5: SSRF and server-side fetchers

**2. Invariant.** A user-supplied URL is fetched only from the allowlisted destinations, and the response is never
returned to the user in a form that reveals internal state.
**3. Pays at.** W1 (webhooks, image resizers, PDF generators), W3, W2 (integrations).
**4. Prior.** SSRF is a named focus on Capital.com's Tier 1 assets in our own map [I, `_shared/TARGET-SPINE.md`], and
acquired infrastructure is where a practitioner guide reports finding it repeatedly [R, bugbounty.info, 24 Apr 2026].

**5. Four techniques.**

| Technique | Cost | Evidence produced | FP rate | Source |
|---|---|---|---|---|
| **T-a OAST callback** (interactsh or Collaborator) to a URL you control | 1h | a DNS or HTTP hit from the target's egress | very low | interactsh [R, https://github.com/projectdiscovery/interactsh] |
| **T-b Internal-target probe** (metadata endpoint, localhost, RFC1918) with a discriminating response | 2h | a response body or a timing difference only reachable internally | medium: many fetchers strip or block these, and a block looks like a filter rather than a finding | Orange Tsai's URL-parser work, the class's foundational talk [R, https://blog.orange.tw/] |
| **T-c Redirect chain and DNS rebinding** to defeat a validated-then-fetched gap | 3h | a fetch that passes validation and lands internally | low | unsourced for the rebinding half; the redirect half is standard practice [J] |
| **T-d Parser differential**: the validator's URL parser and the fetcher's disagree | 3h | a URL that validates as external and resolves internally | low when it works | Orange Tsai, same source; and our own desync work shows the general shape of parser disagreement [I, `_shared/METHOD-ADDITIONS-2026-12-06.md`] |

**The winner: T-a, the OAST callback.** It wins because it is unambiguous, costs an hour, and cannot be explained away
as a filter: either the target's egress reached your host or it did not. Everything after T-a is about turning a blind
callback into a read, and the discriminator is whether the fetcher returns the body. If it does, T-b; if it validates
first, T-d, because that is the only configuration where a parser gap exists.

**6. Order.** T-a first: an OAST hit is unambiguous and cheap. Then T-b with a target that produces a *discriminating*
response. T-d only on a fetcher that validates, because that is the only place a parser gap exists.
**7. Control case.** The same fetcher against an external URL you control, returning its content.
**8. Oracle.** The out-of-band interaction log, or a response whose content could only come from inside.
**9. Impact ladder.** Blind callback only → low; internal service metadata → high; internal service with data returned
→ critical.
**10. Money.** Mid-band on platform programmes; the biggest SSRF payouts come from cloud metadata access [J].
**11. Duplicate risk.** Medium: blind SSRF on a known fetcher is often already filed. The differentiator is the internal
target and the data returned.
**12. Tools.** interactsh, a controlled domain, a proxy, and a timing baseline. Cost: interactsh free, MIT; a domain is the only spend and a cheap one; the hosted interactsh endpoint is free to use.
**13. Evidence.** The request, the callback log with timestamps, the internal response, and the egress path.
**14. Kill conditions.** The fetcher is documented as fetching user URLs by design and the programme excludes blind
SSRF; the callback is from the researcher's own infrastructure in a way that could be self-triggered.
**15. Stop rule.** Every fetcher in the surface has had T-a run, and every fetcher that validates has had T-d run.
**16. Unsourced.** The rebinding technique's current success rate; the payout split between blind and full-read SSRF.

---

## C6: Information disclosure through shipped code

**2. Invariant.** What the product ships to a browser or a store does not contain what the product's own security model
says is server-side: keys, internal hostnames, admin paths, other users' data.
**3. Pays at.** W1 and W4, and it is the cheapest first hour on W1 by a wide margin.
**4. Prior.** Two independent 2025–2026 write-ups report paid results from archived bundles and source maps, at $5,000
and at "full source plus a hardcoded credential" respectively [R, sources in `RECON-OSINT.md` R1].

**5. Four techniques.**

| Technique | Cost | Evidence produced | FP rate | Source |
|---|---|---|---|---|
| **T-a Current bundle and source-map read** | 30 min | the file, the string, and the request that uses it | low | dkryptsecurity, three production apps [R, excerpt only] |
| **T-b Archive diff** (snapshot per year, diff against live) | 1–2h | a key or endpoint present in an old snapshot and still live | low | mokhansec, $5,000 [R, fetched] |
| **T-c Mobile bundle read** (APK/IPA strings, resources, native libs) | 2h | endpoints the web app never calls | low | sreverse.simpalabs [R, excerpt only] |
| **T-d Third-party repo search** for the target's hostnames | 1h | a config or `.env` in someone else's repo | low | GitGuardian 2025: 4.61% of 69.6M public repos carry a secret [R, fetched] |

**The winner: T-b, the archive diff.** It wins because the failure it finds is the most common one in the sources: a
secret removed from the live bundle and never revoked, which is a live credential with a written trail. T-a is the
cheapest first move and the one every lane does, which is why it pays least. The discriminator: does the current bundle
carry a third-party key? If yes, T-b has something to compare against, and it runs the same day.

**6. Order.** T-a, then T-b, then T-c, then T-d. T-b is the highest-yield because removed secrets are usually not
revoked, which is the exact failure the $5,000 write-up describes.
**7. Control case.** The same path on a host where the artefact should not exist returns 404.
**8. Oracle.** A request that proves the disclosed value is live *without authenticating with it*: for a key, the
provider's own "key info" or a request that returns an authorization error rather than an authentication error; for a
hostname, a DNS resolution and a `Host`-header fetch inside scope.
**9. Impact ladder.** Internal hostname → informational; live third-party key with a scoped permission → high; key with
write access to production → critical.
**10. Money.** $500–$5,000 observed in the write-ups above; highly programme-dependent.
**11. Duplicate risk.** Medium. Screen: the key's provider, the hostname's CT history, the programme's prior reports.
**12. Tools.** `waybackurls`/`gau`, `subjs`, a diff script, `jadx`/`apktool`, a code-search index. Cost: all free; the only paid pivot that helps here is Shodan's $49 one-time membership (`playbooks/network.md` section 3).
**13. Evidence.** The file and its URL, the extracted string with surrounding context, the liveness proof, and a note of
what was not tested.
**14. Kill conditions.** The value is a public identifier by design (Stripe publishable key, reCAPTCHA site key, Sentry
DSN with no write scope); the hostname is already public in the docs.
**15. Stop rule.** Current bundles, one archive pass, and the mobile bundle have each been read once, and every hit is
classified as live, dead or public-by-design.
**16. Unsourced.** The share of disclosed keys that are still live; the $5,000 figure is one author's claim.

---

## C7: The compact set

Six more classes, the same sixteen fields compressed to the rows that carry a decision. Where a row is thin, it says so.

**The winner per class, and what decides it.**

- **Injection:** error-based and boolean probes on the parameters the spec marks as filters. Decides: does the parameter
  reach a query the app builds from strings? The response to a malformed value answers that in one request.
- **Upload and traversal:** upload through the handler the UI uses, then fetch the stored path directly. Decides: does
  the handler re-encode and store outside the webroot? If it does, the class is dead on that product.
- **Subdomain takeover:** the CNAME inventory against provider unclaimed pages. Decides: is the CNAME target still a live
  claim? One page fetch per host.
- **Race:** the single-packet or last-byte-sync attack on a one-per-user action. Decides: does the action have a
  uniqueness constraint the database enforces, or only a check in application code?
- **Desync:** the class-agnostic pair test at each front-end to back-end boundary. Decides: does the front end normalise
  framing? The protocol ruler answers it before any payload is written.
- **AI surfaces:** prompt injection through every input the agent ingests, with a tool call as the observable. Decides:
  is the refusal enforced by a policy layer, or only by the prompt?

| Class | Where it pays | Best first technique (cost) | Control case | Oracle | Kill condition | Prior / source |
|---|---|---|---|---|---|---|
| **Injection (SQL, command, template, deserialisation)** | W4, W5, W3 filters | Error-based and boolean probes on the parameters the spec marks as filters (2h) | the same payload against a parameter the app treats as an enum | data returned that the query shape cannot produce, or a timing baseline beaten reproducibly | the input is escaped by a layer you can name and prove; on WordPress a string-quoted interpolation is not a candidate until the path that unslashes it is named (`playbooks/security.md` §3b) | OWASP WSTG [R]; our Mattermost plugin sweep produced five negatives, which is the honest base rate for reading-first [I] |
| **File upload and path traversal** | W4, W5, W2 | Upload to the handler the UI uses, then request the stored path directly (1–2h) | a legitimate upload of the same type | the file executed or read from a path outside the upload root | the handler re-encodes and stores outside the webroot | unsourced comparison; class is common in WordPress plugins [I, `playbooks/security.md` §6] |
| **Subdomain takeover** | W1 | CNAME inventory → provider unclaimed-page check (1h) | a CNAME to a provider that is still claimed | the provider's own "this resource does not exist" page on the brand's hostname | the hostname is already decommissioned and returns the brand's own 404 | KuCoin and Fastly write-ups, 2025 [R] |
| **Race conditions / TOCTOU** | W2, W4, W6 | Single-packet or last-byte-sync attack on a one-per-user action (3h) | the same action run serially, succeeding once | two successes where one is allowed, read back from the account state | the product reconciles asynchronously and the second write is discarded | PortSwigger single-packet attack [R]; a 2026 piece argues race conditions are now the dominant shape [R, https://blog.himanshuanand.com/2026/09/all-vulnerabilities-are-now-race-conditions/, excerpt only] |
| **HTTP desync / request smuggling** | W1, W3 at the edge | The pair test at each front-end/back-end boundary, class-agnostic (4h) | a request whose response is stable and known | a third, distinct response produced by a candidate trigger on a separate connection | the front end normalises framing before the back end sees it, proven by the protocol ruler | Kettle, "Can AI do novel security research? Meet the HTTP Terminator", Black Hat USA 2026 / DEF CON 34 [R, https://portswigger.net/research/can-ai-do-novel-security-research] |
| **AI and agent surfaces** | W2, W3, W4 products shipping agents | Prompt injection through every input the agent ingests, with a tool call as the observable (2–4h) | the same input to a non-agent surface | the agent performs a tool call it should not, with the call logged | the model refuses and the refusal is enforced by a policy layer, not by the prompt | HackerOne 9th HPSR: 1,121 programmes with AI in scope or a valid AI report (+270%), valid AI reports +210%, rewards for valid AI reports +339% [R, PDF, read 6 Dec 2026] |

---

## What this file does not do

- It does not replace `playbooks/security.md`, which carries the platform numbers and the state of the art. This file
  is the class-level decision table; that one is the field-level context.
- It does not score targets. Scoring is `_shared/RESEARCH-SKILL.md` §2, on the harness scale, and it is not repeated
  here.
- It does not claim a technique works because it is famous. Every technique above either has a source in its row or is
  marked as judgement, and the ones with no source are the ones to test first with a cheap experiment.

## Fields that are unsourced across the whole file

- Per-technique false-positive rates. No published measurement separates the techniques inside a class; the values are
  judgement from the shape of the evidence each produces.
- Payout bands per technique. Programmes publish per-severity amounts, not per-technique.
- The hit rate of any technique on our own targets. Nothing in this repo has measured techniques against each other;
  the first target worked under `METHOD-LAYER` should record technique, hours and outcome, and this file gets the
  numbers it is missing.

