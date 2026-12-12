# Playbook: OSINT (the organisation's own published and leaked information)

**Written 6 December 2026. Version 1.0.** The second of the two class playbooks in scope, written to the same sixteen fields as `playbooks/class-techniques.md`. The
vector catalogue is `_shared/RECON-OSINT.md`; this file is the decision document. The line between the two classes, since
both touch the same sources: **recon asks what the estate is, OSINT asks what the organisation has said or shipped about
itself somewhere else.** Recon reads the target. OSINT reads the world reading the target.

Grades: **[V]** read in the source that owns the fact, **[R]** one organisation's report, **[J]** my judgement, **[I]**
our own record, path given.

---

**1. Class.** OSINT: corporate and technical open-source intelligence about the organisation, its suppliers, its
subsidiaries and its engineers' public work. **Not people.** This playbook covers organisational and technical material
only, and the exclusion is a rule rather than a preference: `WORKING-STANDARD.md` rule 6 forbids personal data in this
repo, and `superdrug` rule 4 goes further, stating that a hash of a low-entropy identifier is obfuscation and not
redaction [I, `Tawffik/superdrug-bounty` README]. An employee is a route to a repository, never a data subject.

**2. Invariant broken.** *The organisation's published and leaked material is a lead about an in-scope asset, and never a
target in itself.* Two ways to break it, and both are common. Testing a host found through OSINT that the scope does not
name: the scope is the asset list, not the brand, so an engineer's personal GitHub, a public Postman workspace and a
leaked archive are sources of leads about in-scope assets, and testing happens on the in-scope asset or not at all [I,
`_shared/RECON-OSINT.md` §1 rule 1]. And using what was found: a credential found is never a credential used, in a public
repo, an archived bundle or a dump, because using it is acting as somebody else, which no programme authorises [I, same
file, rule 2].

**3. Where it pays.** W1 P1, where corporate structure and acquisition history grow the asset list beyond the scope page's
own wording. W2 and W5 P6, where an engineer's public fork or a CI log shows the code path a customer cannot see. W3 P2,
where a public Postman or Swagger workspace is the undocumented half of an API. W4 P6, where a maintainer's other
packages are the sibling search. W6 P2, where the audit that was never published is the invariant list. The phase OSINT
actually decides is P2 on W3 and P6 on W4 and W5, and its most valuable single output is not a host: it is a document that
states what the product is supposed to do, which is the thing every later phase measures against.

**4. Prior.** The only base rate we have is a vendor's own investigation, and it is large enough to be a strategy: more
than 30,000 publicly accessible Postman workspaces were found disclosing sensitive information, including an
athletic-apparel brand's Okta IAM credentials and access tokens, with invoices, shipment and commercial data reachable
through them, and a healthcare firm's active Zendesk administrator credentials [R,
https://www.cloudsek.com/blog/postman-data-leaks-the-hidden-risks-lurking-in-your-workspaces, 23 Dec 2024]. The brand
names are withheld in the source, which is exactly why this is a base rate and not a target. Against it sits the honest
counter-prior: most public-record material is stale by years, and a subsidiary list from a 2019 filing describes an
estate that has since been consolidated. OSINT's yield is a function of the target's size and its engineers' habits, and
we hold no measurement of either [J].

**5. Four techniques.**

| Technique | Cost | Evidence it produces | FP rate | Source |
|---|---|---|---|---|
| **T-a Corporate structure**: SEC filings and full-text search, subsidiary registers, trademark records | 1h per group | a filing naming a legal entity, a jurisdiction and a brand, with a date | medium: a legal entity is not a domain, and a brand in a filing is not necessarily in scope | EDGAR full-text search covers the full text of electronic filings **since 2001** [V, https://www.sec.gov/edgar/search/] |
| **T-b DNS and certificate history as corporate archaeology**: old A records, SAN entries, acquisition-era certificates | 1h | an A record or a certificate that names a host nobody has used since | low: the record either exists or does not | SecurityTrails sells host history from 1 month (Professional) to 12 months (Enterprise) at $500 and $1,500 per month [V, https://securitytrails.com/corp/pricing]; certificate transparency is free and needs no account [I, `_shared/RECON-OSINT.md` R2] |
| **T-c Third-party mention mining**: code search inside other people's repositories, public API workspaces, CI logs, package registries | 1h per target name | a config file, a workflow log or a workspace export that names the target's hosts, keys or internal paths | low: the string is either in the file or not | GitHub code search covers the default branch only, caps at 100 results, and excludes vendored and generated code [V, https://docs.github.com/en/search-github/github-code-search/about-github-code-search] |
| **T-d Archive of the organisation's own published surface**: docs, status pages, careers pages, changelogs, help centres, as archived | 1h | a page that existed, with the archive timestamp and the sentence that was later removed | low on existence, medium on meaning: a removed sentence is often a rewrite, not a concealment | the Wayback Machine is queryable per URL; `gau` and `waybackurls` both read it, and `gau` adds Common Crawl, OTX and URLScan [V, https://github.com/lc/gau] |

**The winner: T-c, third-party mention mining.** It wins because it is the only technique in this table whose output is
already inside somebody's file, which means the evidence is a string you can cite and the false-positive rate is
near zero. T-a wins on reach when the target is a group: a filing is the only reliable route to a subsidiary whose domain
shares nothing with the parent's name. **The discriminator is one question: is the target a group with subsidiaries, or a
single product company?** A group makes T-a the first hour, because the asset list is the deliverable. A single product
company makes T-a almost empty and T-c the first hour, because there is nothing to discover structurally and everything to
find in other people's repositories.

**6. Order.** T-a first only on a group. T-c first always otherwise, because it is the cheapest hour and its output is
the most citable. T-b second, aimed at whatever T-a and T-c produced: an old certificate for a subsidiary domain is a
host, and a host is testable if the scope allows. T-d last, and only to date a claim: what the product said it did in
March is the baseline for what it does now, which is a P2 artefact and not a finding. Everything in this order is passive.
Nothing in it contacts the target, which is why it can run before the scope question is fully settled [J].

**7. Control case.** Two known answers before a source is trusted. **A string you know the organisation publishes must
come back** from the source you are querying (its own marketing domain, its own product name). **A name you know is not
in scope must not reach the tested list**, even when it appears in a filing or a repository. If the first fails, the query
is wrong and the correct reading is "no data", not "nothing published". This is the same control as the recon playbook's,
and it matters more here: an OSINT query that silently returns nothing is indistinguishable from a clean organisation,
and the failure mode is a lane that reports "no public exposure found" from a source it never queried correctly.

**8. Oracle.** For a document: the page itself, with its URL, its date and the exact sentence. For an exposure: the file,
its URL, the date it was read and a hash, plus the vendor's own identification of what the credential type is. **Never a
request made with the credential**, even to prove it works: the archived-bundle case that paid $5,000 proved liveness
with `curl` against production, and that is the one step of it we do not copy [I, `_shared/RECON-OSINT.md` §1 rule 2,
against R1's example]. What replaces it is the vendor's confirmation that the key format belongs to their product, which
establishes the exposure without authenticating anything.

**9. Impact ladder.** (i) a mention, which is a lead and worth one line; (ii) an internal hostname or path in a public
file, which is a candidate if the host is in scope; (iii) a config file with a live secret, which is an exposure finding;
(iv) a full internal API catalogue or a workspace export with working tokens, which is a finding at the top of its class;
(v) an exposure that reaches a third party's data, which is the only rung that touches the programme's own liability rules
and needs the owner before it is written down anywhere. State the rung, and state which asset in scope it lands on,
because rungs ii to v are worth nothing if the asset is out of scope.

**10. Money.** OSINT has no band of its own and inherits the type's. What it changes is reachability: on W3, a public
workspace export is the operation inventory that P2 would otherwise spend two hours building, and P2's hours are where the
declared-versus-enforced findings come from. On W4 the sibling search is what turns one package read into three, and the
band there is $125 to $600 per finding on the WordPress install bands [I, `_shared/MONEY-MAP.md` §3, via METHOD-LAYER
§5]. The one published figure for the technique ranked first here is the 30,000-workspace base rate, which is a
population count and not a payout [R].

**11. Duplicate risk.** High, and for a reason specific to this class: a public workspace or a leaked config is found by
whoever queries the same index, and the vendor's fix trail is public in the same breath. The screen is
`programmes/DUP-PLAN.md` and it has a step written for exactly this: restate the candidate the way a vendor would, with
the product and component name and no asset name, and search that phrasing alone [I, `programmes/DUP-PLAN.md` §2 Step
0c]. On this class the product-phrased query is not a nicety, it is the difference between finding the advisory and
reporting an exposure the vendor has already documented as intended.

**12. Tools.**

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
|---|---|---|---|---|
| GitHub code search | free with an account | the target's hostnames and key formats inside third-party repositories: integration scripts, `.env` examples, Terraform, mobile configs | https://docs.github.com/en/search-github/github-code-search/about-github-code-search, read 6 Dec 2026 [V] | default branch only, 100-result cap, vendored and generated code excluded, so a secret in a tag, a release asset or a fork is invisible |
| EDGAR full-text search | free, no account | the full text of electronic filings since 2001, which is the only authoritative route from a brand to its legal entities and subsidiaries | https://www.sec.gov/edgar/search/, read 6 Dec 2026 [V] | US registrants only, and a filing describes a structure at its filing date, not today |
| SecurityTrails | Professional $500/mo, Business $1,500/mo | host history and historical DNS, which is how an acquisition-era host or an origin behind a CDN is recovered | https://securitytrails.com/corp/pricing, read 6 Dec 2026 [V] | price, and history measured in months |
| VirusTotal | free public API: 500 requests per day, 4 per minute, no commercial use | domain and URL relationships at internet scale, including files that reference the target | https://docs.virustotal.com/reference/public-vs-premium-api, read 6 Dec 2026 [V] | the free tier's rate is low enough that a sweep of any size hits it, and the licence forbids business workflows that do not contribute new files |
| Shodan | $49 one-time, $69 and $359 monthly tiers | favicon-hash and header pivots that find a sibling host by what it serves rather than by name | vendor pages, read 6 Dec 2026, recorded in `playbooks/security.md` §3 [I] | it indexes the internet, not a document set: it answers "what is this host", never "what did this company say" |
| Censys | credit-based, starter plans begin at 500 credits | certificate and host search across the whole internet, so a SAN or a TLS fingerprint finds infrastructure the brand never named | https://censys.com/pricing/, read 6 Dec 2026 [V] | credits are spent per action |
| Wayback Machine, via `gau` | free, MIT | the organisation's own published surface as it was, plus Common Crawl, OTX and URLScan in the same pass | https://github.com/lc/gau, read 6 Dec 2026 [V] | it returns URLs, not content: the page still has to be fetched and read |

**The winner, by job.** A brand-to-entity question: EDGAR full-text search, because it is free, authoritative and the only
source in this table that is a legal record. A code or config leak: GitHub code search, because it is the index the leak
is actually in. An acquisition-era host: SecurityTrails, and there is no free substitute worth naming for historical DNS.
What the product used to say: the Wayback Machine through `gau`.

**The discriminator between them.** One question: **is the fact a record or a rumour?** A record (a filing, a
certificate, a file in a repository, an archived page) comes from the source that owns it and is cited with a date. A
rumour (a mention, a screenshot, a forum post) is a lead about where to look and is never evidence. The tools split along
that line, and a lane that cites a screenshot where a filing exists has done the work twice and sourced it once.

**Held, not named.** Nothing in this table is installed except the harness. EDGAR, GitHub code search and the Wayback
Machine need no installation and no payment, which is why this playbook can run today on the box we have [I,
`_shared/CAPABILITIES.md` §1].

**13. Evidence to capture.** The URL, the date read, and the exact sentence or line, quoted. A hash and a description for
anything that must not be stored, and a description that says what the artefact contains without reproducing it. The
scope sentence that makes the host or asset in scope. The control answers from field 7. And the negative: which sources
were queried and returned nothing, because "we searched and found nothing" is a result a later lane can rely on only if it
knows what was searched.

**14. Kill conditions.** The material identifies a private person, which is out of scope by rule and not by judgement. The
credential belongs to someone's personal account rather than the organisation's. The "leak" is a documented public
integration: a Postman collection published as developer documentation is a product feature, and filing it is the
exposure-with-nothing-behind-it shape. The host found is out of scope even though the document that named it is the
target's own. The archived page differs only by a rewrite. And the one that kills most of this class: the vendor's own
advisory already describes it, which is a duplicate and not an exposure.

**15. Stop rule.** One hour per technique per target, and then a written line: what the technique produced, or that it
produced nothing and which sources were queried. Three techniques with nothing that names an in-scope asset: stop the
OSINT lane on that target and write the drop line, because a fourth hour of public-record searching on an organisation
with no public footprint is the most comfortable way to spend a day. On W3, OSINT that produces no operation list is a
signal about the target's maturity, not a reason to keep searching [J].

**16. Sources, and what is unsourced.**

| Claim | Source | Date read | Grade |
|---|---|---|---|
| EDGAR full-text search covers electronic filings since 2001 | sec.gov/edgar/search | 6 Dec 2026 | [V] |
| SecurityTrails: Professional $500/mo, Business $1,500/mo; host history 1 to 12+ months | securitytrails.com/corp/pricing | 6 Dec 2026 | [V] |
| GitHub code search: default branch only, 100-result cap, vendored and generated excluded | docs.github.com, about-github-code-search | 6 Dec 2026 | [V] |
| VirusTotal public API: 500 requests/day, 4/minute, no commercial use | docs.virustotal.com, public-vs-premium-api | 6 Dec 2026 | [V] |
| Censys: credit-based, starter plans from 500 credits | censys.com/pricing | 6 Dec 2026 | [V] |
| 30,000+ public Postman workspaces disclosing credentials | cloudsek.com | 6 Dec 2026 | [R] |
| Scope is the asset list, not the brand; a credential found is never used; no personal data | `_shared/RECON-OSINT.md` §1 rules 1-4; `WORKING-STANDARD.md` rule 6 | 6 Dec 2026 | [I] |
| Hash of a low-entropy identifier is obfuscation, not redaction | `Tawffik/superdrug-bounty` README, rule 4 | 6 Dec 2026 | [I] |
| Product-phrased duplicate query, from the F9 failure | `programmes/DUP-PLAN.md` §2 Step 0c | 6 Dec 2026 | [I] |
| Shodan tiers $49 one-time, $69, $359 monthly | `playbooks/security.md` §3 | 6 Dec 2026 | [I] |

**Unsourced, and stated as such rather than filled in.** No measurement of OSINT yield on our own targets: no count of
hosts that came from a filing rather than a scope page, and no hours-to-first-candidate figure. The ranking that puts T-c
first is [J] from one vendor investigation and the shape of the technique, not from a sample. **Named and not read
today, so not relied on**: subsidiary registers such as OpenCorporates, trademark registers such as USPTO and EUIPO, and
package-registry maintainer graphs. Each of those is a real source and each needs its own pricing and API read before a
lane spends an hour in it. The claim that a subsidiary's domain often shares nothing with the parent's name is [J] from
general practice, and the first target where T-a runs should record it.
