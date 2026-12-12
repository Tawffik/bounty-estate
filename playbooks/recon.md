# Playbook: recon (surface building)

Before S5, read `_knowledge/classes/knowledge/INDEX.md` - one row per class, the falsifier that closes it - and take the rows for the classes this
host reaches. The cache row is the one S5 depends on: read `_knowledge/classes/knowledge/CACHE-DESYNC.md`. The cache question - what is in the key, and who can put something in the cache that another client will read - is asked before the S5 work, not at it.


**Written 6 December 2026. Version 1.0.** One of the two class playbooks in scope, written to the same sixteen fields as `playbooks/class-techniques.md`. The vector
catalogue with its worked examples lives in `_shared/RECON-OSINT.md` and is not restated here; this file is the decision
document, which is to say which technique wins, what decides between them, and on what source. Where the two disagree,
`_shared/RECON-OSINT.md` owns the vector detail and this file owns the order.

Grades: **[V]** read in the source that owns the fact, **[R]** one organisation's report, **[J]** my judgement, argued,
**[I]** our own record, path given. Every cost below was read on the date shown, not recalled.

---

**1. Class.** Recon, in the platform's vocabulary: surface discovery and enumeration. It is not a bug class and it pays
nothing on its own. It is the phase that decides whether anything else can be found, and the reason it needs its own
playbook is that its failure is silent: a missing asset is an asset nobody tests, and nothing in the pipeline reports the
absence.

**2. Invariant broken.** Two sentences, and both must hold. *Every in-scope asset appears in the surface list, dated.*
*Nothing out of scope is tested.* The first is broken by omission, the second by drift. Our own record has both: on
`superdrug`, `www.superdrugmobile.com` is a live white-label portal whose sales-portal API answers unauthenticated, and it
is not OCC, so nothing on it appears in the `api-docs` the crowd is working [I, `Tawffik/superdrug-bounty` README, read
6 Dec 2026]. That is an omission the spec could not have prevented, because the spec was never about that host. The drift
case is the same file's rule 1: an Akamai HTML 403 with an `errors.edgesuite.net` reference is the edge refusing the
request, not the application answering, and rows recorded as denials on the strength of that page needed re-reading.

**3. Where it pays.** Every type, in different phases. W1 P1 and P6, where host discovery feeds the code read. W3 P1 and
P2, where the surface is the spec's own hostnames plus the operations it omits. W4 P1, where the surface is a version and
an install band. W5 P1, which is the instance you already own. W6 P1, where the addresses come from the scope. The
phase that recon actually decides is P6 on W1 and P2 on W3, and a lane that finishes recon without producing a single
artefact for one of those two has built an inventory, not a surface [J].

**4. Prior.** No platform publishes what share of valid reports began in recon, and that absence is itself the honest
prior: there is no base rate to quote, only named cases. The three that carry weight here:

| Case | What recon produced | What it paid | Grade |
|---|---|---|---|
| Private-programme write-up, 9 Dec 2025 | a 2022 archived bundle carried API keys still active in production; the 2023 snapshot had them removed | $5,000 | [R], https://mokhansec.medium.com/how-i-made-5-000-4-49-lakh-in-just-1-hour-by-scanning-javascript-files-18428e9184d9 |
| CloudSEK investigation, 23 Dec 2024 | more than 30,000 public Postman workspaces disclosing credentials, including one brand's Okta IAM tokens | base rate, not a target | [R], https://www.cloudsek.com/blog/postman-data-leaks-the-hidden-risks-lurking-in-your-workspaces |
| Our own `superdrug` run | a wildcard host outside the spec that answers unauthenticated | open question, unfiled | [I], superdrug README |

Read together: the money in recon is in **what the estate published and forgot**, not in what it publishes now. The
counter-prior is real and belongs in the same breath: most archived material is stale by years, and an archived endpoint
that 404s costs one `curl` to kill [J].

**5. Four techniques.**

| Technique | Cost | Evidence it produces | FP rate | Source |
|---|---|---|---|---|
| **T-a Passive aggregation**: certificate transparency, passive DNS, certificate-stream datasets | 0.5h to instrument, then free and continuous | a dated host list with a first-seen date per row | medium: wildcard issuance produces noise, and a name in a certificate is not a live service | subfinder is passive-only by design, with curated sources and wildcard elimination [V, https://docs.projectdiscovery.io/opensource/subfinder/overview]; Chaos publishes a DNS dataset built from live certificate streams plus PTR, TLS and header collection [V, https://chaos.projectdiscovery.io/] |
| **T-b Archive and bundle mining**: Wayback, Common Crawl, OTX, URLScan, then source maps | 1-2h per estate | a string in a file you can open, and the URL that served it | low: a hit is a string in a file; the false positive is treating an old endpoint as live | `gau` fetches from four providers (Wayback, Common Crawl, OTX, URLScan) and lets you pick with `--providers` [V, https://github.com/lc/gau]; `waybackurls` reads the Wayback Machine only [V, https://github.com/tomnomnom/waybackurls] |
| **T-c Active enumeration**: crawl, resolve, brute force, virtual-host test | 2-4h, and it costs the target requests | an A record that answers, a page that renders | low on truth, high on noise: every CDN edge name answers | `katana` is a crawler with JavaScript parsing and headless mode for SPA routes [V, https://docs.projectdiscovery.io/opensource/katana/overview]; `amass` maps attack surface with active and passive modules and a graph, 15,597 stars, 269 open issues [V, https://github.com/owasp-amass/amass] |
| **T-d Third-party mention mining**: code search, public API workspaces, CI logs, package registries | 1h per target name | a config file or a workflow log in someone else's repository | low: the string is either in the file or not | GitHub code search covers the default branch only, caps at 100 results, and excludes vendored and generated code [V, https://docs.github.com/en/search-github/github-code-search/about-github-code-search] |

**The winner: T-b, archive and bundle mining.** It wins on value per hour, not on breadth: a key removed from today's
bundle and never revoked is a finding, and a host list is a list. **The discriminator is the scope's own wording**, and
it is one question: does the programme scope a wildcard over a brand, or a named list of assets? A wildcard makes T-a
first, because there is something to enumerate and the list is the input to everything else. A named list makes T-a
almost worthless, because the assets are already named, and T-b and T-d become the first hour. That single question is
the same one METHOD-LAYER §1 asks as its Q1, applied to recon.

**6. Order.** T-a to the dated snapshot (30 minutes, and the snapshot's date goes in the sheet, because "new since the
snapshot" is the only liveness test our box can run). Then T-b on the ten highest-value hosts. Then T-d on the target
name, the product name and the API hostname. Then T-c last, only where the programme's rate limits permit it, because it
is the only technique that touches the target and the only one that can break a rule. This order is METHOD-LAYER W1's
first day, with the reason stated: the bundle read comes before the host list is finished, because it changes which hosts
matter.

**7. Control case.** Two known answers before any list is trusted. **A host you already know exists must appear** (the
brand's own marketing host is in every CT log that matters). **A host you know is out of scope must not reach the tested
list.** If the first fails, the source is broken or the query is wrong, and the correct reading is "no data", never "no
hosts". This is the same discipline as METHOD-LAYER §3's baseline-then-mutation, applied to a data source instead of a
request, and it exists because an empty result from a broken query looks exactly like a clean estate.

**8. Oracle.** For a host: an HTTP response over TLS whose certificate matches the name. Not a DNS record alone, because
a CNAME can point anywhere and a dangling one is the takeover case, not a live host. For a bundle: the string in a file
you can open, at a URL you can cite, with the archive timestamp. For a credential: the file, plus the vendor's own
identification of what the credential is for. **Never a request made with it**, which is `WORKING-STANDARD.md` rule 6 and
is also the only way to report an exposure without acting as somebody else [I, `_shared/RECON-OSINT.md` §1 rule 2].

**9. Impact ladder.** (i) a new host on the list, which is a lead and nothing more; (ii) a new host answering a non-public
path, which is a candidate; (iii) an archived bundle with an endpoint that still answers, which is a candidate with a
provenance; (iv) an archived bundle with a live key, or a CNAME that can be claimed, which is a finding; (v) an
unauthenticated data endpoint on a host the spec does not describe, which is a finding at the top of its class. State the
rung. A lane that reports "found 4,312 subdomains" has reported rung zero.

**10. Money.** Recon has no price of its own; the finding built on it inherits the type's band. What recon changes is
which band is reachable: on W1 a takeover or a live key in an archived bundle is $200 to $2,000 typically and at the top
of that range for takeover and SSRF [I, `_shared/MONEY-MAP.md`, via `_shared/METHOD-LAYER.md` §5]. The one number worth
carrying into a lane briefing is the $5,000 archived-bundle case above, because it is the only published figure we have
for the technique this playbook ranks first [R].

**11. Duplicate risk.** A host list is not a duplicate and cannot be. The finding built on it is, and the risk is
concentrated in one place: a public host list is the same list everyone else has, because Chaos, crt.sh and the certificate
streams are public and free. **The difference is never which host, it is which host and which path.** So the screen runs
at the candidate, in `programmes/DUP-PLAN.md` order, and the recon sheet carries the two facts the screen needs: the
host's first-seen date, and the archive timestamp of the bundle the candidate came from.

**12. Tools.**

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
|---|---|---|---|---|
| subfinder | free, open source, some sources need their own API keys | speed on passive sources with wildcard elimination built in, and a modular source list so a dead source is one flag | https://docs.projectdiscovery.io/opensource/subfinder/overview, read 6 Dec 2026 [V] | passive only: no brute force, no crawl, so it cannot find a host that was never published anywhere |
| amass | free, open source | active and passive in one tool, with an asset graph that keeps the relationship between names | https://github.com/owasp-amass/amass, read 6 Dec 2026 [V] | slower, configuration-heavy, and its active modules touch the target, so it is a scope-rules decision and not only a technical one |
| Chaos | free dataset, API key | a pre-built DNS dataset from live certificate streams plus PTR, TLS grabs and IPv4 scanning on non-default ports, which finds hosts that never appeared in a CT log for the name you are querying | https://chaos.projectdiscovery.io/, read 6 Dec 2026 [V] | it is a dataset, so its freshness is the vendor's promise and not your snapshot; the date you read it is the only guard |
| SecurityTrails | Professional $500/mo (20,000 queries), Business $1,500/mo (65,000) | historical DNS, which is the only way to reach an origin behind a CDN, plus host history from 1 month (Professional) to 12 months (Enterprise) | https://securitytrails.com/corp/pricing, read 6 Dec 2026 [V] | the price. At $500 a month it is not a default tool, and the free route to the same fact is crt.sh plus a public passive-DNS source, with less history |
| Censys | credit-based; starter plans begin at 500 credits | certificate and host search across the whole internet, so a favicon hash or a TLS fingerprint finds sibling infrastructure the brand never named | https://censys.com/pricing/, read 6 Dec 2026 [V] | credits are consumed per action, so a broad search costs real money per question |
| gau | free, MIT | four providers in one pass (Wayback, Common Crawl, OTX, URLScan), with date and MIME filters | https://github.com/lc/gau, read 6 Dec 2026 [V] | it returns URLs, not live ones; every row still needs a status check |
| waybackurls | free, MIT | nothing gau does not, and one provider instead of four | https://github.com/tomnomnom/waybackurls, read 6 Dec 2026 [V] | single source, so it misses everything OTX and URLScan have |
| katana | free, MIT | JavaScript parsing and headless crawling, which is how an SPA's routes become URLs at all | https://docs.projectdiscovery.io/opensource/katana/overview, read 6 Dec 2026 [V] | it is an active crawler: it touches the target, and it produces the same routes a browser would |
| GitHub code search | free with an account | the target's hostnames inside other people's repositories, which is where integration scripts and `.env` examples live | https://docs.github.com/en/search-github/github-code-search/about-github-code-search, read 6 Dec 2026 [V] | default branch only, 100 results maximum, vendored and generated code excluded, so a secret in a tag or a fork is invisible |
| Shodan | $49 one-time, $69 and $359 per month tiers | favicon-hash and header pivots across the internet, which find sibling hosts by what they serve rather than by name | vendor pages, read 6 Dec 2026, recorded in `playbooks/security.md` §3 [I] | the free tier is a search box, not an API budget |

**The winner, by job.** Breadth on a wildcard: subfinder into Chaos, because both are free and neither touches the
target. Value on any estate: gau over the archive, because four providers for free beats one. Origin behind a CDN: there
is no free substitute for historical DNS, and SecurityTrails at $500 a month is the honest answer, with crt.sh and a
public passive-DNS source as the degraded one. Sibling infrastructure: a favicon hash on Shodan, which is the only
pivot in this table that finds a host the brand never named.

**The discriminator between them.** One question: **does the asset have a name you can query?** A wildcard scope has
names, so T-a works and the tool choice is about coverage. A single named API has one name, so enumeration has nothing to
enumerate and the work moves to the bundle and the archive, where the unnamed things are. That is why the tool question is
the second question and not the first.

**Held, not named.** None of the paid tools in this table is installed. `_shared/CAPABILITIES.md` §1 records the harness
as the only machinery in the estate; subfinder, amass, gau, katana and waybackurls are named as additions that fit the
box, and the three paid indexes are not installed at all [I, `_shared/CAPABILITIES.md`].

**13. Evidence to capture.** The dated host list, one row per host, with the source that produced it and its first-seen
date. The scope sentence that authorises each host, quoted, because the asset list is not the brand. Every archived
bundle URL with its archive timestamp and a hash of the file. Every `.map` beside a bundle, with the same. The control
answers from field 7, written down, because a list with no control is a list nobody can audit. And the count: hosts found
by each technique separately, so the next lane can tell which one earned its hour.

**14. Kill conditions.** The host is out of scope by the programme's wording, whatever its name suggests. The "new" host
resolves to a shared edge and returns an identical denial on every path: `superdrug` F9 produced four internal hostnames
that resolved to real Azure IPs and returned a byte-identical 25,708-byte platform denial on every path, static media
included, and nothing was reachable or disclosed [I, `programmes/DUP-PLAN.md` §2 Step 0b]. That is the single most
important kill in this playbook, because an exposure with nothing behind it is the shape that looks most like a finding.
An archived endpoint that 404s on the live host. A CNAME that is dangling but whose claim requires registering a third
party's service, which is never done without the owner's go-ahead [I, `_shared/RECON-OSINT.md` R16].

**15. Stop rule.** From METHOD-LAYER's ledger, copied and not invented: **W1, four hours of P1 with no host that answers
a non-public path and no host that appeared since the dated snapshot taken at the start of the target: rotate.** Twelve
hours with no candidate that has a control case: rotate and write the drop line. On W3, P1 is a floor: confirming the
spec's own hostnames is the whole of it, and an hour beyond that is a budget breach. The stop is a number plus a reopen
condition, never a mood [I, `_shared/METHOD-LAYER.md` §4].

**16. Sources, and what is unsourced.**

| Claim | Source | Date read | Grade |
|---|---|---|---|
| subfinder is passive-only, curated sources, wildcard elimination | docs.projectdiscovery.io/opensource/subfinder/overview | 6 Dec 2026 | [V] |
| amass does active and passive with an asset graph; 15,597 stars, 269 open issues | github.com/owasp-amass/amass | 6 Dec 2026 | [V] |
| Chaos is a DNS dataset from live certificate streams plus PTR, TLS and IPv4 scanning | chaos.projectdiscovery.io | 6 Dec 2026 | [V] |
| SecurityTrails: Professional $500/mo, 20,000 queries; Business $1,500/mo, 65,000 | securitytrails.com/corp/pricing | 6 Dec 2026 | [V] |
| Censys: credit-based, starter plans begin at 500 credits | censys.com/pricing | 6 Dec 2026 | [V] |
| gau: Wayback, Common Crawl, OTX, URLScan, selectable by `--providers` | github.com/lc/gau | 6 Dec 2026 | [V] |
| waybackurls: Wayback Machine only | github.com/tomnomnom/waybackurls | 6 Dec 2026 | [V] |
| katana: JavaScript parsing and headless crawling | docs.projectdiscovery.io/opensource/katana/overview | 6 Dec 2026 | [V] |
| GitHub code search: default branch only, 100-result cap, vendored and generated excluded | docs.github.com, about-github-code-search | 6 Dec 2026 | [V] |
| $5,000 from archived bundles with keys still live | mokhansec.medium.com, private programme | 6 Dec 2026 | [R] |
| 30,000+ public Postman workspaces with credentials | cloudsek.com | 6 Dec 2026 | [R] |
| superdrug MVNO portal unauthenticated and outside the spec; 238 uncalled OCC paths | `Tawffik/superdrug-bounty` README | 6 Dec 2026 | [I] |
| F9: four hostnames, identical 25,708-byte denial, nothing behind it | `programmes/DUP-PLAN.md` §2 Step 0b | 6 Dec 2026 | [I] |
| Shodan tiers $49 one-time, $69, $359 monthly | `playbooks/security.md` §3, from vendor pages | 6 Dec 2026 | [I] |

**Unsourced, and stated as such rather than filled in.** No measurement on our own targets: no subfinder-versus-amass
name count on a real scope, no count of hosts that Chaos produced and crt.sh missed, and no hours-to-first-candidate
figure, which is the number METHOD-LAYER W1's abandon rule needs. The ranking that puts T-b above T-a is [J] from one
published case and our own wildcard finding, not from a sample. The claim that the crowd works the spec and not the
archive is [J] from what the `superdrug` record shows about which hosts appear in `api-docs`. Until one target records
hosts-per-technique and findings-per-technique, every number in field 5's cost column is an estimate.
