# Playbook: security (web and API)

**Researched 2026-12-06.** Stale when a platform changes its AI-report policy or duplicate detection, or when the harness pattern in the top three sources below is superseded.

## 1. State of the art, December 2026

Evidence grades used in this file: **[V]** verified in a primary source that publishes the figure, **[R]** one
organisation's own report, not independently checked, **[J]** our judgement from the sources, stated as judgement.

### The numbers that decide how we work

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Coinbase: share of H1 2026 reports that were valid, paid bugs | 4% | [R] | https://www.gncrypto.news/news/coinbase-ai-bug-reports-may-triple-valid-bugs-4-percent/ |
| Elastic: reports received in H1 2026 vs all prior years combined | 1,390, more than all previous years | [R] | https://www.elastic.co/security-labs/blog/ai-vulnerability-triage-bug-bounty-hackerone |
| Bugcrowd: triage queue growth in a three-week stretch, March 2026 | +334% | [R] | https://www.bugcrowd.com/blog/sloptimism-is-breaking-any-system-built-on-human-validation/ |
| XBOW: reports submitted vs duplicates | 1,060 / 208 (19.6% duplicates) | [R] | https://blog.himanshuanand.com/2026/09/all-vulnerabilities-are-now-race-conditions/ |
| HackerOne payouts, Jul 2025 - Jun 2026 | $89.1M, average bounty about $1,090 | [R] | https://kzk.kr/bug-bounty-hunting/ |
| Disclosed-report averages (3,000 reports) | Critical $7,924, Low $225, 9.6% paid nothing | [R] | https://www.edgepedia.org/bug-bounty-program |
| Median programme ceiling, HackerOne vs Cantina competition pool | $6,500 vs $250,000 | [R] | https://bountyhunte.rs/blog/how-much-bug-bounty-programs-pay-2026 |
| Submission-weighted duplicate rate across all platforms | no established figure exists | [V] | https://dialectica.xyz/isr/172c4d7a-73ed-45ce-9f2f-bd47050261ed |

Read those together and the strategy writes itself: a 4% validity rate means volume is worthless, and a $1,090 average
against a $6,500 median ceiling means the money is in a small number of clean, non-duplicate reports rather than in
throughput. [J]

### The approaches, compared

| Approach | Throughput | Duplicate exposure | Cost | Where it wins | Where it loses |
| --- | --- | --- | --- | --- | --- |
| Manual, one researcher on one target | low | low | time | novel logic bugs, chained issues | cannot cover 21 programmes |
| Scanner-led (nuclei and templates) | high | very high | near zero | known-CVE sweeps, first-pass mapping | most output is already filed or out of scope |
| Agentic harness with a validation gate | high | medium, if dedup runs before submission | model spend | per-class sweeps across many similar targets, re-testing after fixes | duplicate generation at scale, hallucinated success |
| Agentic without a validation gate | very high | very high | model spend | nothing durable | exactly the slop the platforms are now filtering |

Sources for the harness column: Cloudflare's stage design (recon agents writing `architecture.md`, per-class hunting,
validation before claim) https://blog.cloudflare.com/build-your-own-vulnerability-harness/ ; Shopify's Dispatch, built so
the harness outlasts the model https://shopify.engineering/building-an-agentic-harness-that-outlasts-the-model ; the
validation bot rewarded for killing findings https://josephthacker.com/hacking/2026/07/01/we-built-a-hackbot.html ;
feedback sensors because agents misread HTTP responses as success
https://medium.com/@default_Ox/harness-engineering-for-bug-bounty-6f3d40c283b0

### What moved

The platform side changed the rules, not the researchers. Bugcrowd rewrote its submission policy in March 2026 in
response to AI volume https://www.bugcrowd.com/blog/bugcrowd-policy-changes-to-address-ai-slop-submissions/ ; HackerOne
shipped agentic duplicate detection in February 2026
https://docs.hackerone.com/en/articles/13703106-agentic-duplicate-detection and published a volume update in November
2026 https://www.hackerone.com/blog/ai-driven-report-volume-insights-and-actions ; Elastic now triages at roughly $2 per
report with models. The result [J]: a report that is not obviously reproducible and not obviously new is now worth less
than nothing, because it costs the programme money to reject.

**Now outdated.** Mass scanner output as a report. An agent's "found it" with no reproducible request pair. Any finding
whose only evidence is the tool that produced it. A harness that cannot be re-run against the same target after a fix.

**What this means for us.** The `_INDEX.md` duplicate-check column is the same bottleneck the industry hit. Our edge is
not more findings, it is findings that survive validation and are not already filed, on programmes where the payout
ceiling is real.


## Duplicate screen before the first hour

No finding gets more than its first hour of work before the duplicate screen is written down as a `DUPECHECK` file.

**The gate, the five sources and the four verdicts live in `programmes/DUP-PLAN.md`.** That file is authoritative; this
one points at it rather than repeating it, because two copies of a rule drift apart.

The two consequences that change how we hunt, and that a lane must not get wrong:

- `UNKNOWN-CLOSED` is not a pass. It means the programme publishes nothing, so the finding must be specific enough to
  survive a duplicate: a named asset, a chain, or a precondition we measured. A generic endpoint class in a closed
  programme is a coin flip.
- `KNOWN-FIXED` or `KNOWN-OPEN` kills the finding. Stop it and say so, and do not argue why ours is different.

## Route screen before any reproduction work (packages and repos)

On a package or a repo, the first call is not the first probe. It is the disclosure route: private vulnerability
reporting enabled on the repo, a `SECURITY.md` naming a contact, or a published security address. No route means no
conversion. The report cannot become an advisory, and a maintainer who has not pushed in a year will not open one.

**The screen changes the answer.** Two censuses measured this on 2026-12-06, and neither denominator transfers to the
other.

- **The MCP census: 27 repos, re-counted to 28.** 16 of the 28 have a working report route and 12 of the 28 have no
  usable route at all [I, internal record, CVE lane]. Nearly two in five, so this is a filter and not a formality. The 28
  is a re-count of the shortlist after the lane's own re-check, not a parser fix, and the lane confirmed that none of the
  twelve absences came from a 404.
- **The package parser board: 43 packages, 41 distinct repos.** Three packages are published as `github:owner/repo` or a
  bare `owner/repo` and one is hosted on GitLab, so a parser that accepts only `github.com` URLs drops them. That is the
  correction that moved 43 to 41, and it never moved the MCP count. Of the 41: 23 carry the report button, 2 are mailbox
  only, 1 goes to a third-party CNA, and 15 have no route [I, internal record].

**Route availability and project activity move together.** Measured on 27 repos on 2026-12-06: every repo with private
vulnerability reporting enabled had had a push in the last five days [I, internal record, CVE lane]. That measurement
predates the re-count to 28 and has not been re-run on the 28, so treat it as a strong pattern rather than a law. It is
why this screen belongs at candidate time: one pass tells us whether the report has somewhere to go and whether anyone is
there to act on it.

**What follows for the order of a candidate list.**

- **Sort by last push, not by downloads.** Downloads measure who is exposed; the last push measures who is still shipping.
  A dormant package with 200,000 weekly downloads converts worse than an active one with 2,000. [J]
- **The popular tier is hardened, the dormant tier cannot convert.** The target is the active middle: enough adoption for
  an advisory to matter, recent enough activity for someone to publish it. [J]
- **Each candidate line carries its route.** Button, mailbox only, or third-party CNA only, so the list can be read
  without reopening the repos.

**A route has three states, not two: present and usable, absent, and present and dead.** A report button establishes that
a route exists. It does not establish that a human is on the other end of it. parse5 shows the private-reporting button,
and its `SECURITY.md` says the maintainers do not have access to GitHub's private reporting for that repository and
routes reporters to Tidelift instead [I, internal record, CVE lane, 2026-12-06]. The button is on and dead. The only way
to tell "on and usable" from "on and dead" is to read the policy, and that is what the second read below is for.

**The button establishes that a route exists; the policy decides which CNA publishes.** Where the two disagree the
policy usually wins, so a repo with the button is never skipped on the strength of its `SECURITY.md`. What the policy
changes is the publisher, not the route.

- cheerio and fast-xml-parser have the button, and a `SECURITY.md` that sends reporters to Tidelift. A report filed
  through the button reaches the maintainer as a repo advisory. The risk is that the maintainer answers through Tidelift,
  which is its own CNA, so the advisory publishes under Tidelift's CNA and not GitHub's [I, same record].
- parse-url is the different case and the only one of the three: no button, and a `SECURITY.md` that points at huntr, so
  GitHub's CNA is not reachable at all [I, same record].
- A target whose policy names a third-party CNA cannot be counted on to produce a GitHub advisory even when the bug is
  real and gets fixed. Say so on the candidate line.

**A stated preference is not an enforced route.** dompurify's `SECURITY.md` asks for mail to a named address with a PGP
key, and qs offers the button, a mailbox or Tidelift. Both have the button. Use the button and name the mailbox they
asked for in the report, so the route is not lost to a preference nobody enforced [I, same record].

**How to read the route, in cost order.**

1. **The repo's own `/security` page, read as raw HTML.** The cheapest read, and the one to start with, because it shows
   the report button without an API call. It must run on the raw HTML: a page renderer strips the button, so a route check
   run through a renderer returns "no button" for repos that have one. A rendered read is not a read of the route [I,
   internal record, CVE lane, 2026-12-06]. The control set that tested the method: mongodb-mcp-server, dbhub and serena
   show the button, airtable does not, and all twelve no-route repos agreed with the page, so there were no false
   negatives on the 28.
2. **The `SECURITY.md` in the tree.** One fetch. It gives the contact as well as the route, and it is the read that
   separates a usable button from a dead one and names the CNA.
3. **The endpoint, to confirm a positive in machine-readable form.** `GET /repos/{owner}/{repo}/private-vulnerability-reporting`
   returns `{"enabled": true|false}` (documented at https://docs.github.com/en/rest/repos/repos, read 2026-12-06) [V].
   It reports the setting, which a rendered page may not. Use it last, to confirm what the first two reads suggest, and
   to put a fact rather than an impression into a candidate line.

**The ambiguity rule.** A status other than a clean `{"enabled": false}` is never an absence. Two non-answers were seen on
the 28: a 422 from the archived metamcp repository, and a 404 from supergateway under the wrong owner, where
supercorp-ai/supergateway is the real repo and does have the route. A 404 is ambiguous between "no route" and "no
permission to see it", so an absence is recorded only when two reads agree. The anonymous read itself is sound: 15 of the
28 returned a clean `true` anonymously, so permission is not what separates the two answers [I, same record].

Activity comes from the same shortlist pass: `GET /repos/{owner}/{repo}` returns `pushed_at`.

**Where this screen does not apply.** [J] A programme-run target carries its route by construction, because the platform
is the route; the duplicate screen is the gate there. This one is for the packages and repos we reach directly, where the
route has to be found before the work is worth doing. A lane that ran this screen against a HackerOne target would be
doing something meaningless, and would learn to distrust the file.

## 2. What excellent looks like

- **One root cause, proven end to end.** A finding is a request an unauthorised party can send and a result they should
  not get, reproduced twice, from a clean session, with the exact requests and responses kept.
- **The lowest privilege that works.** Demonstrated from unauthenticated or from the lowest role the programme accepts.
  "As admin" is not a finding.
- **Impact in the programme's own words.** The report answers what an attacker gains, who is affected, and how many,
  using the programme's severity vocabulary, not ours.
- **The duplicate check came first.** Published advisories, disclosed reports, the tracker, the changelog, our own
  record: written down before the first request went out.
- **Evidence that survives review.** Timestamps, request IDs, a video or a scripted reproduction, and a stated list of
  what was not tested. Honest gaps beat confident prose.
- **No collateral.** No data of real users, no DoS, no scanning outside scope, no third-party tenant touched.

The gap between acceptable and excellent is almost always the same three things: the control case (does it fail when it
should?), the second reproduction, and the sentence that says what was not verified.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Caido | Basic free forever (2 projects, 7 workflows, 3 plugins); Individual $200/yr | HTTPQL over very large histories, and a client light enough for a 1 vCPU box; the free tier is a working proxy, not a trial | https://www.caido.io/pricing/ and https://www.caido.io/compare/burpsuite/, read 2026-12-06 [V] | smaller extension ecosystem than Burp [J]; its own comparison page is the only head-to-head we could read |
| Burp Suite Professional | sold through PortSwigger's quote form; the only figure we could read today is $499/user/yr, quoted on Caido's comparison page | the scanner and the BApp ecosystem that PortSwigger's own research lands in first, so new classes appear there before anywhere else | PortSwigger's buy page rendered no price for us on 2026-12-06; the $499 figure is a competitor's claim [R] | price, and a Java client on a 1 GB box |
| Schemathesis | free, MIT (tip 2026-12-04) | turns a published OpenAPI or GraphQL schema into property-based and stateful test sequences; nothing else in the estate reads a schema and generates a coverage grid from it | project README; `_shared/CAPABILITIES.md` section 1 names it the highest-yield addition in this domain | needs a schema, so it is blind on the undocumented half of an API; memory-heavy on 1 GB |
| RESTler | free, MIT (tip 2026-02-12) | stateful sequences, so it finds the producer-consumer bugs a single request cannot | project README; `_shared/CAPABILITIES.md` section 1 | slower to set up than Schemathesis, and research-grade tooling |
| nuclei | free, MIT | template-driven checks that a machine re-runs identically, which is what makes a retest honest | https://github.com/projectdiscovery/nuclei | finds only what a template already knows, which is the duplicate problem by construction |

**The winner, by job.** Interception on this box: Caido Basic, free, because it runs today and Burp's price is unverified. API assets with a schema: Schemathesis before any hand-written probe, because it turns the schema into coverage we can count. Retest after a fix: nuclei, for the identical re-run.

**The discriminator.** Does the asset publish a machine-readable schema? Yes means Schemathesis first, proxy second. No means the proxy first, and the absence of a schema is itself worth a line in the target sheet.

**Held, not named.** Nothing in this table is installed. `_shared/CAPABILITIES.md` section 1 records the harness as the only machinery in the estate and names Schemathesis, RESTler, semgrep and mitmproxy as the additions that fit this box.

**Unsourced.** No independent measurement of Caido against Burp on detection rate exists that we could read. Our claim that Schemathesis out-covers hand probes on the same schema is [J] until one asset is run both ways and the counts recorded.

## 3b. WordPress: what does not count as a finding

**The rule.** A string-quoted SQL interpolation of a `$_GET`, `$_POST`, `$_COOKIE` or `$_SERVER` value is not a candidate on WordPress by itself. `wp_magic_quotes()` runs on every request and passes those four superglobals through `add_magic_quotes()`, so a quote arrives as `\'` and stays escaped through `sanitize_text_field()`, which strips tags and collapses whitespace but neither escapes SQL nor removes a backslash. The literal cannot be closed unless something takes the backslash off first. Read in core on 2026-12-06: `wp-includes/load.php:1292` for the four superglobals, `wp-settings.php:664` for the call on every request [V].

**Where the rule does not hold. These are the candidates worth ranking, in order.**

- **An unquoted context.** A bare numeric comparison, `ORDER BY`, `LIMIT`, an `IN (...)` list, a table or column name, or a `LIKE` built by concatenation. Nothing escapes a value that never needed quotes, so the slashing does not apply.
- **A path that unslashes.** `wp_unslash()`, `stripslashes()`, a filter that unslashes `$_REQUEST`, or a plugin that reads `php://input` itself.
- **A REST route with a JSON body.** `WP_REST_Request::parse_json_params()` json_decodes the raw body (`wp-includes/rest-api/class-wp-rest-request.php:758-775`, read 2026-12-06), so JSON params are never slashed [V]. `admin-ajax` is not an exception: it loads `wp-settings.php` and is slashed like any page.
- **Headers are not an exception either.** `$_SERVER` is in the slashed list, so a value taken from a header arrives escaped like any other.
- **Second order.** A value unslashed on write and re-queried later from an option or a table.
- **A non-web entry point.** Cron, WP-CLI or a queue worker building a query from stored data.

**The measurement behind the rule.** A sweep of 3,088 plugins produced six public entry points with a string-quoted interpolation; two of them died on exactly this mechanism when the request value was replayed, which is what turned the mechanism from a reading of core into a rule (pool lane `agent-01M94DTVX048W82ZBS27EB8JD4`, 2026-12-06) [I, internal record].

**What to rank instead.** Unquoted contexts first, then unslash paths, then REST and JSON bodies, then second order. A quoted interpolation stays in the pool only when the path that removes the backslash is named in the same line. Ranking it higher costs a day per target and returns a candidate that cannot be exploited, which is the same defect as filing a finding that does not replay.

**The same rule for the other door.** A handler registered only under `wp_ajax_{$action}` is not reached by an anonymous
request, and that is all it proves. The hook fires for every logged-in user whatever their role [V,
https://developer.wordpress.org/reference/hooks/wp_ajax_action/ and
https://developer.wordpress.org/reference/hooks/wp_ajax_nopriv_action/, read 2026-12-06]. The absence of a `nopriv`
registration is therefore not proof that authenticated low-privilege access is safe. Whether a Subscriber or Contributor
can call the handler depends on the capability check inside it, which has to be read and then exercised from the lowest
role the plugin has. Do not downgrade a handler to "not reachable" on the registration alone.

## 4. References to read before working

- OWASP Web Security Testing Guide: https://owasp.org/www-project-web-security-testing-guide/
- OWASP API Security Top 10: https://owasp.org/API-Security/editions/2023/en/0x11-t10/
- PortSwigger research index (the source of most modern web bug classes): https://portswigger.net/research
- James Kettle's request-smuggling and desync work: https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn
- HackerOne Hacktivity, the prior-art surface for any HackerOne target: https://hackerone.com/hacktivity
- Bugcrowd Vulnerability Rating Taxonomy: https://bugcrowd.com/vulnerability-rating-taxonomy
- CWE list, to name the class precisely: https://cwe.mitre.org/
- CVSS v4.0 calculator and spec: https://www.first.org/cvss/v4-0/
- Practitioners worth following: PortSwigger's team, Sam Curry (https://samcurry.net/), Justin Gardner, Orange Tsai
  (https://blog.orange.tw/), and the Project Discovery blog (https://projectdiscovery.io/blog).

## 5. Checklist before delivering

1. Reproduced from a clean session, twice, with the exact requests saved.
2. The control case: the same request against an account or object that should be allowed, and it behaves differently.
3. Duplicate check written, with the sources and the date, before the request went out.
4. Scope read from the programme's own page today, not from a note; the asset named in the report is in that scope.
5. Impact stated in one paragraph a non-specialist triager can act on.
6. Severity justified against the programme's own scale, not only CVSS.
7. What was not tested, listed.
8. No real user data in evidence; no screenshots of other people's records.
9. Nothing filed from the repo: the owner sends.
10. Repro script or video attached, and it runs from a clean checkout.
11. On a package or repo target, the disclosure route was confirmed before any reproduction work began, and the record
    says which reads were used (the `/security` page on raw HTML, the `SECURITY.md` in the tree, the
    `private-vulnerability-reporting` endpoint) and what each returned. A report button alone does not close this item:
    the `SECURITY.md` was read, so a dead button and a third-party CNA are known before the work starts.

## 6. Where our own work has fallen short

- **shopify:** the readiness dossier's duplicate-check section states the Hacktivity tab and disclosed-report lists were
  not read. A dossier that says "gap, not done" is honest but it is not a duplicate check.
- **wordpress-plugins / unlimited-elements:** called ready, then closed on 2026-12-05 because Elementor's save-time
  kses strips the payload. The lesson is the control case: the sink was real, the path was not reachable.
- **mattermost:** five areas reviewed, five negative verdicts, one informational. Correct outcome, but the review was
  pinned to one release and never re-run after new features shipped.
- **superdrug:** 238 never-called paths were open for weeks; once measured, the gate turned out not to be
  authorisation. Coverage gaps hide until someone counts them.
- **okx:** 37 recon sheets and a drafted submission for a domain our own scope record marks blocked. Material existed
  before authorisation was settled.
