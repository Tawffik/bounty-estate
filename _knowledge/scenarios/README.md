# Scenarios - README

The corpus is [SCENARIOS.md](SCENARIOS.md) (live reports, grouped by domain), [CVES.md](CVES.md) (the CVE layer),
`IDEAS/` (one page per idea key with three or more entries), and [HYPOTHESES.md](HYPOTHESES.md) (combinations
nobody has published, marked as hypotheses).

**78 scenarios in 11 domains, plus 7 CVEs.** The count is what the filter allowed, not a target.

## The filter, stated mechanically

An item is admitted only if all of these hold:

1. **The original can be opened.** A finder's writeup, a maintainer advisory, or a programme disclosure that
   loads and contains the substance. Listicles, "top 10" posts, scanner output and marketing pages are refused
   even when they point at good material.
2. **It contains a request or an observable**, not a description of a category. A report that says "there was an
   IDOR in the orders API" is refused; one that shows the parameter and the response is admitted.
3. **The idea moves** to a target the report does not mention. If the only statement that survives is about that
   product's own data model, it is a finding, not a scenario.
4. **For a post or a thread (third pass), the idea must be stated in the item itself**, not only implied by the
   exploit. A screenshot of a payout with no mechanism is refused however large the number.

## Sources: the passes, and where this stopped

### Pass 1 - disclosure platforms and primary advisory sources (highest yield)

| Source | Worked | Yield | Note |
| --- | --- | --- | --- |
| HackerOne disclosed reports | yes, ~65 reports read | 54 admitted | the request and the programme's own summary are usually both on the page; the highest yield per fetch |
| GitHub Advisory Database (GHSA) | yes, for CVE version ranges | 1 admitted | versions and patched ranges are reliable; the idea usually is not there |
| cve.org / NVD | partly | 0 | NVD's page did not render its data to a text fetch, and the API response is larger than a fetch returns; versions were taken from vendor advisories instead |
| CISA advisories and the KEV catalog | yes, 2 advisories | 2 (as the exploitation source) | the KEV JSON and CSV both truncate on fetch, so per-CVE exploitation status came from the advisory pages |
| exploit-db | not worked this pass | - | would add exploit code, not ideas; the corpus wants the mechanism |
| Bugcrowd crowdstream, Intigriti writeups | partly | 0 admitted | the platform indexes are hard to fetch as documents; Intigriti's own challenge writeups that did load were challenge labs, which the filter refuses |

### Pass 2 - first-party research where the writeup is a document

| Source | Worked | Yield | Note |
| --- | --- | --- | --- |
| PortSwigger Research | yes, 2 papers | 1 admitted | the prototype-pollution gadget work; cache poisoning and desync are carried by the HackerOne reports that instantiate them |
| Project Zero | read, not admitted | 0 | the two posts read are exploit deep-dives on closed targets; the ideas are excellent but the request shape is not reproducible from the post |
| Wiz Research | yes, 1 | 1 | ChaosDB; the fullest public account of a managed-service tenant escape |
| GitHub Security Lab | yes, 1 | 1 | Actions untrusted input; the field list is the reusable part |
| Snyk | yes, 2 | 2 | Zip Slip and the event-stream post-mortem |
| Oversecured | yes, 2 | 2 | the Android class analyses; the only reliable public source of mobile component bugs with detail |
| Orange Tsai | yes, 2 | 2 | ProxyOracle (crypto) and the Exchange surface work |
| vendor advisories (Atlassian, Spring, Progress via CISA, Citrix attempted) | yes | 2 + 1 | Citrix's advisory and the ExifTool writeup did not load, so those two CVEs are not in the layer |

### Pass 3 - individual researchers

| Source | Worked | Yield | Note |
| --- | --- | --- | --- |
| Sam Curry (personal blog) | yes, 2 posts | 2 | Kia and Subaru; both are full accounts with requests |
| PromptArmor | yes, 1 | 1 | Slack AI; the exfiltration step is documented, which is what makes it usable |
| Invariant Labs | yes, 1 | 1 | MCP tool poisoning |
| kuldeep.io | yes, 1 | 1 | the NoSQL writeup; a full request and the operator substitution |
| Alex Birsan (Medium) | yes, 1 | 1 | dependency confusion |
| vnhacker.blogspot.com (Thai Duong) | yes, 1 | 1 | Flickr length extension, 2009 |
| security.lauritz-holtmann.de | yes, 1 | 1 | Flickr Cognito takeover |
| zofrex.com | yes, 1 | 1 | NHS alg=none |
| auth0.com (guest post by Tim McLean) | yes, 1 | 1 | JWT algorithm confusion |
| Medium / Substack / X threads in general | sampled, ~20 posts | 1 admitted of 20 read | the yield is the reason not to work this pass first: most posts are a story about a payout with the request redacted, or a re-telling of a public technique |

**Where this stopped.** The passes ran in the order above and stopped when each domain had either four or more
entries or had visibly run out. Mobile and crypto are thin because the public sources are thin, not because the
pass stopped early. The two CVE writeups that would have filled crypto further (ExifTool, Citrix Bleed) did not
load in that pass; both loaded on 2026-12-07 and are admitted in `CVES.md` as CVE-2021-22204 and CVE-2023-4966,
with their captures under `sources/captures/`.

## CONNECTIONS

### Ideas that recur

| Idea key | Entries | Where it appears |
| --- | --- | --- |
| `object-id-trusted-from-client` | 7 | WEB-01, WEB-02, WEB-05, WEB-06, WEB-07, WEB-08, MOB-05 |
| `a-later-layer-interprets-the-value` | 6 | INJ-06, INJ-07, INJ-09, CI-02, CVE-2021-44228, CVE-2022-26134 |
| `server-fetches-a-url-the-caller-chose` | 6 | SSRF-01, SSRF-03, SSRF-04, CLOUD-03, CLOUD-05, CLOUD-06 |
| `build-trusts-what-it-does-not-verify` | 5 | CI-01, CI-03, CI-04, CI-05, CVE-2024-3094 |
| `verification-completes-without-the-secret` | 3 | WEB-10, AUTH-06, AUTH-07 |
| `permission-model-does-not-cover-the-surface` | 3 | WEB-11, WEB-12, WEB-13 |
| `text-lands-in-an-html-context` | 3 | INJ-12, INJ-13, INJ-14 |
| `redirect-validation-loses-to-a-parser` | 3 | AUTH-02, AUTH-03, AUTH-09 |
| `edge-and-origin-disagree-about-framing` | 3 | UNU-06, UNU-07, UNU-08 |
| `check-then-act-race` | 2 | WEB-14, AUTH-05 |
| `request-value-reaches-a-query` | 2 | INJ-01, CVE-2023-34362 |
| `third-party-parser-decides-what-the-file-is` | 2 | INJ-10, INJ-11 |
| `control-plane-reachable-from-the-workload` | 2 | CLOUD-01, CLOUD-02 |
| `unverified-claim-trusted-by-relying-parties` | 2 | AUTH-01, AUTH-08 |
| `verifier-trusts-attacker-chosen-algorithm` | 2 | CRY-02, CRY-03 |
| `public-data-is-the-identity-proof` | 2 | UNU-04, UNU-05 |
| `instructions-arrive-in-data` | 3 | AI-01, AI-02, AI-03 |
| `quantity-or-amount-trusted` | 2 | BIZ-03, BIZ-04 |

### Scenarios that chain

Each line is one giving the foothold and the other giving the impact. They are different reports on different
targets; the chain is the shape a reader would run on one target, not a claim that anyone ran it.

- **WEB-08 -> WEB-07** - Enumerate first, act second: a tenant id taken from the request gives a listing, and a mutation that resolves an object id globally gives the write.
- **SSRF-02 -> CLOUD-04** - The validator resolves the name and the client resolves it again; the second resolution is what reaches the metadata service.
- **CLOUD-05 -> CLOUD-03** - Any render path that fetches is one hop from instance credentials; the second entry is the same hop with a PDF generator instead of a screenshot service.
- **UNU-06 -> UNU-08** - A transform that decodes CRLF is the injection; the desync is what turns one request into a position inside other users' requests.
- **UNU-08 -> UNU-07** - Smuggling gives the foothold and the shared cache gives the delivery, so the same primitive ends in mass account takeover or in a poisoned sign-in page.
- **INJ-02 -> INJ-01** - Same query, two entry points: an array parameter that defeats the WAF, and a header that reaches the query because nobody classified it as input.
- **AUTH-02 -> AUTH-09** - Redirect validation gaps hand over a code or a token; an unexpected response mode decides where the provider puts it.
- **AUTH-03 -> AUTH-02** - Path traversal and homographs are the same failure to compare the origin after resolution.
- **WEB-11 -> WEB-02** - An undocumented mutation is how the surface is found; a resolver that fetches by id without a tenant check is what it does once found.
- **CI-01 -> CI-04** - Two ways to own a name in the build: a registry fallback the attacker can register into, and a maintainer account the attacker can take over.
- **AI-01 -> AI-02** - An instruction channel the user never reads, plus a capability the agent already has; the first is content, the second is metadata.
- **BIZ-04 -> BIZ-05** - Arithmetic the client controls, and a check-then-act window on the same value: the first sets the amount, the second lets it be applied twice.
- **CLOUD-01 -> CLOUD-02** - Both are a control plane reachable from where the workload runs; one is inside a managed service, the other is a cluster that answered publicly.
- **WEB-10 -> AUTH-06** - Two ways the proof of control is not bound to the thing being controlled: the code is issued for one object and used for another, or the field is omitted and the check is skipped.

## FILTER - the five queries a lane actually asks

Each answer is computed from the tags, so it can be recomputed after an entry is added. The rule is stated so
the answer is not a matter of taste.

### "I have an authenticated list endpoint with a sort parameter"

*Rule: surface is a list endpoint or a GraphQL query/mutation reached with a caller account. **10 entries.***

- `WEB-02` Shopify: staff of any shop could read other merchants' billing documents through two GraphQL operations - idea `object-id-trusted-from-client`
- `WEB-07` HackerOne: delete any campaign by campaign_id through a GraphQL mutation - idea `object-id-trusted-from-client`
- `WEB-08` HackerOne: /bugs.json returned private report details for any organization_id - idea `object-id-trusted-from-client`
- `WEB-09` TikTok Shop: the 'live' flag in Search Product returned suspended and inactive products - idea `feature-flag-parameter-flips-visibility`
- `WEB-11` Shopify: an undocumented fileCopy mutation let a no-permission staff account copy another store's files - idea `permission-model-does-not-cover-the-surface`
- `WEB-12` HackerOne: the GraphQL 'nodes' field bypassed the defenses that 'edges' had - idea `permission-model-does-not-cover-the-surface`
- `WEB-13` GitHub: an app's scoped user-to-server token reached every Project V2 resource in the organization - idea `permission-model-does-not-cover-the-surface`
- `INJ-02` Valve: blind SQL injection in an array parameter, past the WAF - idea `request-value-reaches-a-query`
- `INJ-03` A SaaS customer list: the OData $filter parameter let the caller choose the Mongo operator - idea `filter-language-is-a-query-language`
- `INJ-07` Mozilla Taskcluster: a GraphQL filter argument compiled into JavaScript in the server process - idea `a-later-layer-interprets-the-value`

### "I have an upload"

*Rule: surface is a file upload or an archive extraction. **5 entries.***

- `INJ-09` GitLab: a wiki page chose the markdown renderer's options and got code execution - idea `a-later-layer-interprets-the-value`
- `INJ-10` Shopify Kit: a bulk customer update accepted a PostScript file as an image and executed it - idea `third-party-parser-decides-what-the-file-is`
- `INJ-11` Semrush: logo upload reached Ghostscript and returned a reverse shell - idea `third-party-parser-decides-what-the-file-is`
- `INJ-12` CS Money: the filename of an image sent to support chat became stored XSS for every user - idea `text-lands-in-an-html-context`
- `UNU-02` Zip Slip: archive entry names escaped the extraction directory in thousands of projects - idea `archive-entry-name-escapes-the-root`

### "I have a token endpoint that mints for a caller-supplied user id"

*Rule: surface is a token endpoint or an OAuth callback. **10 entries.***

- `SSRF-05` GitLab: the Host header chose where the Jira OAuth token request went - idea `host-header-becomes-destination`
- `AUTH-01` GitLab: the OAuth flow let an unverified email through, and third parties signed in as that address - idea `unverified-claim-trusted-by-relying-parties`
- `AUTH-02` Semrush: an IDN homograph passed redirect_uri validation and leaked access tokens - idea `redirect-validation-loses-to-a-parser`
- `AUTH-03` pixiv: path traversal in redirect_uri sent the authorization code to another host - idea `redirect-validation-loses-to-a-parser`
- `AUTH-04` Shopify Stocky: access was granted at the start of the OAuth flow instead of the end - idea `session-issued-before-the-flow-completes`
- `AUTH-08` Flickr: the login flow authenticated on an identity claim that was never meant for authentication - idea `unverified-claim-trusted-by-relying-parties`
- `AUTH-09` Reddit: switching the Apple sign-in response mode put tokens in the URL fragment, where a sibling origin read them - idea `redirect-validation-loses-to-a-parser`
- `CRY-01` Flickr: MD5 signatures could be extended, so an API call could be made as another user - idea `secret-prefix-hash-is-extendable`
- `CRY-02` JWT libraries: an RS256 token verified as HS256 using the public key as the secret - idea `verifier-trusts-attacker-chosen-algorithm`
- `CRY-03` NHS COVID-19 app: a token with alg none was accepted - idea `verifier-trusts-attacker-chosen-algorithm`

### "I have a webhook"

*Rule: surface is a stored callback, or any endpoint that fetches a URL the caller supplies. **8 entries.***

- `INJ-04` Semrush: XXE in the Site Audit sitemap parser read files and listed directories - idea `parser-resolves-entities-in-untrusted-document`
- `SSRF-01` GitLab: a Note's remote_attachment_url during project import fetched any URL - idea `server-fetches-a-url-the-caller-chose`
- `SSRF-02` GitLab: the SSRF blocker resolved the name once and the request resolved it again - idea `validator-resolves-then-client-resolves-again`
- `SSRF-03` Reddit's Matrix homeserver: preview_url reached internal services - idea `server-fetches-a-url-the-caller-chose`
- `SSRF-04` HackerOne: the webhook URL was fetched without an egress boundary - idea `server-fetches-a-url-the-caller-chose`
- `CLOUD-03` Shopify Exchange: the screenshot service reached the metadata service and root on a whole subset - idea `server-fetches-a-url-the-caller-chose`
- `CLOUD-04` Snapchat Ads: DNS rebinding from a researcher page reached the Google metadata service and minted tokens - idea `headless-browser-inside-the-trust-boundary`
- `CLOUD-06` Evernote: a base64 path parameter became both a full-read SSRF and a file:// read - idea `server-fetches-a-url-the-caller-chose`

### "I have nothing but a login page"

*Rule: precondition type is 'nothing': the report needed no account and no object. **18 entries.***

- `INJ-01` data.gov: SQL injection through the User-Agent header of a CSV conversion endpoint - idea `request-value-reaches-a-query`
- `INJ-05` Rockstar Games: PHP unserialize on user input reached arbitrary function invocation - idea `deserialization-gives-the-attacker-the-object-graph`
- `INJ-07` Mozilla Taskcluster: a GraphQL filter argument compiled into JavaScript in the server process - idea `a-later-layer-interprets-the-value`
- `INJ-14` CS:GO: a kick message rendered raw HTML in the game UI and reached code execution - idea `text-lands-in-an-html-context`
- `SSRF-05` GitLab: the Host header chose where the Jira OAuth token request went - idea `host-header-becomes-destination`
- `CLOUD-02` Snapchat: an unauthenticated Kubernetes API on the internet ran jobs as cluster-admin - idea `control-plane-reachable-from-the-workload`
- `CLOUD-06` Evernote: a base64 path parameter became both a full-read SSRF and a file:// read - idea `server-fetches-a-url-the-caller-chose`
- `AUTH-06` hover.com: leaving the code parameter out of the signup request completed registration - idea `verification-completes-without-the-secret`
- `AUTH-07` GitLab: an array in the password reset email field sent the reset link to the attacker - idea `verification-completes-without-the-secret`
- `AUTH-09` Reddit: switching the Apple sign-in response mode put tokens in the URL fragment, where a sibling origin read them - idea `redirect-validation-loses-to-a-parser`
- `MOB-01` Android: an exported activity handed out URI permissions to a provider the app could read - idea `grant-travels-with-a-receivable-object`
- `MOB-02` Android: intent:// URLs inside a WebView launched non-exported activities, and deep-link callbacks carried the tokens - idea `deep-link-is-an-unauthenticated-entry-point`
- `UNU-01` DataStax: a DNS record pointed at a Zendesk instance that anyone could claim - idea `dangling-dns-record-is-claimable`
- `UNU-03` Prototype pollution: a polluted Object.prototype reached a library gadget and became script execution - idea `polluted-property-reaches-a-gadget`
- `UNU-04` Kia: a license plate number was enough to reach the owner's account and send commands to the car - idea `public-data-is-the-identity-proof`
- `UNU-05` Subaru STARLINK: a last name and ZIP code reached an admin panel with access to every vehicle - idea `public-data-is-the-identity-proof`
- `UNU-07` PayPal: request smuggling turned a page request into a cached redirect on the sign-in page - idea `edge-and-origin-disagree-about-framing`
- `UNU-08` Slack: CL.TE smuggling on slackb.com hijacked neighbouring requests and stole session cookies - idea `edge-and-origin-disagree-about-framing`

## Gaps, stated rather than padded

- **Business logic: 5 scenarios.** The domain was inside the web section until 2026-12-07 (WEB-04, WEB-14) and is
  now its own section with three more reports. Money reports are plentiful; reports with the request visible are
  not, which is why this is five and not fifteen.
- **Cryptography misuse: 4 scenarios.** The public writeups with a full mechanism are few; most crypto reports
  are a scanner finding a weak cipher suite. Four good ones beat ten that say "RC4 enabled".
- **Agent/LLM: 4 scenarios.** Most published material is a demonstration on a lab, which the filter refuses. The
  four here name a real product, a real injection channel and, in three of them, the step that leaves the tenant.
- **CI/CD: 5 scenarios.** Well covered at the idea level (registry fallback, maintainer trust, build-time
  download, template injection, workflow trust) but the reports cluster on the same three mechanisms.
- **Mobile: 5 scenarios**, of which three are mobile-native (exported components, deep links, the WebView bridge)
  and two are API-side. The best sources are one vendor's blog and one platform's disclosed reports; iOS has almost
  nothing public with a request in it.
- **No hardware or firmware report made it in.** The published ones with a mechanism are conference papers, and
  the filter's second test fails on them: a paper describes a class, not a request.

## How to add an entry

Append to the domain section, keep the four fields, assign five tags, and reuse an existing idea key if the
mechanism is the same. Add `IDEAS/<key>.md` only when a key reaches three entries, or when a lane's measurement cites it. The key is otherwise a tag: 28 of the 30 keys on one or two entries are distinct mechanisms, so a page per key would be 28 pages describing one mechanism each, and the scenario already carries it. If an entry is admitted from a
summary rather than a full report, say `programme summary only` on the source line.

**Refused in this pass, with the reason.** Two business-logic reports that looked admissible did not survive the
filter and are recorded here rather than padded into the corpus. HackerOne #682344 (WordPress, `amount_1` and
`shipping_1` in the checkout request) shows the request, but the maintainer's reply is that the price cannot
actually be changed: IPN validation runs after the order and marks it invalid. HackerOne #512968 (Zomato order
amount) would not render for a text fetch, so the original could not be opened. Neither is in the corpus.
