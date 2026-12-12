---
name: edge-vs-app
description: Use when a request comes back refused and you are about to write that the route is closed - the edge and the origin refuse with the same status code, and only a controlled pair separates them.
triggers: [403, 401, access denied, reference number, akamai, cloudflare, waf, blocked, throttled, bot manager, akamai 403, cloudfront 403, cloudflare 403, origin 403, vendor error page, status code from the edge]
class: [axis gap: infrastructure, cloud and recon]
owner: AT-06 class knowledge
used-by: every lane, before any negative is written
feeds: [_shared/EVIDENCE-STANDARD.md, every class skill in this directory]
fed_by: [playbooks/api-contract-first.md]
---

# edge-vs-app

## WHEN TO USE

- A request came back 403, 401 or 404 and you are about to write "closed", "refused", "throttled", "blocked" or
  "not published" into an attempt file, a lane note or a report.
- The refusal carries an edge fingerprint: a `Reference #18.` number (Akamai), a Cloudflare 1xxx error page, an
  `Akamai-GRN` or `cf-ray` header, or an HTML body of a few hundred bytes where the application answers JSON.
- The same path answered 200 earlier in the same session, or answers 200 to a different client.
- The host sits behind a CDN and your client is not a browser.

## THE PRIMITIVE

A CDN or WAF decides before the origin sees the request, and it decides on things the origin never sees: IP reputation,
TLS and HTTP/2 fingerprint, header order, and the `User-Agent` string. A refusal from that layer and a refusal from the
application arrive as the same status code, so the status code cannot tell you which one refused. The refusal is a fact
about your client, not about the route.

Measured on this estate, twice, and both times the first reading was wrong. A 403 carrying an Akamai reference number was
read as adaptive throttling on protected paths and written into two lanes' files; the variable was the user-agent, and the
correction had to be issued to both lanes [I, 2026-12-10]. On the Savers host the pair was then run properly: the UA
`intigriti` drew `403` Akamai, 398 bytes, while curl's own default UA drew `200` with the basesites JSON, one request each,
five seconds apart, volume held constant [I, 2026-12-10].

The second half is what makes this teach instead of warn. The rule is **not** "the edge refuses `intigriti`". An explicit
Chrome UA also drew a 403 from one lane's egress while a different lane's Chrome UA received application JSON at 380-400 ms
[I, 2026-12-10]. So the edge refuses *some* explicit user-agents, and no reading of the header tells you which. Only the
pair does.

And the trap that makes this urgent rather than pedantic: this programme's rules of engagement require a UA containing
`intigriti`. The identifying string an agent must send is also a string the edge may refuse. An agent that reports that
refusal as a closed route is reporting its own request header as a property of the target.

## THE REAL CASE

**No verified case found, 2026-12-10.** Queries run: "WAF 403 bypass X-Forwarded-For internal endpoint reachable advisory";
"edge refusal versus origin refusal measurement advisory"; "CDN 403 same status origin application refusal writeup". Every
result was either methodology or a different class: Acunetix's X-Forwarded-For page and TrustedSec's Azure Front Door
IP-restriction bypass are about a header the edge trusts, which is access control, not tier separation; the naxsi advisory
GHSA-7qjc-q4j9-pc8x is a WAF that trusts a forged header, the edge's decision defeated rather than measured; the 403-bypass
writeups are about defeating a refusal, not about attributing one. None of them is a record of an attempt that separated an
edge refusal from an application refusal on the same request, so this file stands on its own falsifier and benchmark, and
the ledger carries it as a no-case row with the same queries.

What it does have is this estate's own measurement, which is a different kind of evidence and is labelled as such: two
refusals were written as results on the Superdrug host before the meaningless-header control showed both were the
transport, not the application [I, `programmes/superdrug/attempts/2026-12-10-link-and-header-flows.md`, 2026-12-10]. That
is the failure this file exists to prevent, measured once, and it is why the control comes before the finding.

## THE TEST

1. Fingerprint the refusal before interpreting it. Record status, byte count, the first 200 bytes of the body, and every
   one of `Server`, `Akamai-GRN`, `cf-ray`, `X-Cache`, `Age`, `Content-Type`:
   `curl -sS -D headers.txt -o body.html https://HOST/PATH; wc -c body.html; head -c 200 body.html; cat headers.txt`
2. Change one variable: the user-agent. Everything else stays byte-identical, five seconds apart:
   `for ua in "curl/8.5.0" "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36"; do printf '%s -> ' "$ua"; curl -sS -o /dev/null -w '%{http_code} %{size_download}\n' -A "$ua" https://HOST/PATH; sleep 5; done`
3. If the UA flips the answer, the refusal was the edge's. Re-run the same request from the browser context the programme
   permits, because that is the client the application is built to serve: `scripts/zt_cdp.py` asserts the UA from the wire
   (`navigator.userAgent`, character for character) before it prints a result, so the UA in the record is read back and not
   assumed.
4. If the UA does not flip it, change the path and keep the client: request a known-public path on the same host (a static
   asset, `/robots.txt`, a configuration endpoint the storefront itself calls). A public path that also refuses means the
   client is blocked, not the route.
5. Only when both controls pass, record an application refusal, and record its shape: the application's own error body
   (`AccessDeniedError`, `UnknownResourceError`, a JSON error object), not an HTML page.
6. Write the pair, not the single answer: same request, same minute, one variable apart, both statuses, both bodies, both
   byte counts. A single answer cannot separate "the route is closed" from "my client was closed".
7. If the answer moves over time rather than by client, hold the client constant and vary only the interval. A 200 at
   400 ms and a 403 at 1600 ms on the same client is a rate rule. The same path answering 200 to one UA and 403 to another
   at the same interval is a UA rule. Those are different findings and they are written differently.

**Artifact the attempt carries.** The request, both statuses and both bodies for the pair that separates the tiers, the
edge's own refusal page with its tell (a reference number, a vendor header, an HTML body the application does not emit),
and the meaningless-value control's response.

**Stop condition.** One request pair that moves one variable, with both bodies kept. No attempt to defeat a refusal that the
pair has already attributed to the edge, and no negative written from a single answer.

## THE CONTROL

What a positive answer looks like through the sanctioned path, and a refusal is not one:

- **The client is admitted.** A known-public path on the same host answers 200 to the same client, in the same minute, with
  the same headers. That is the control for every refusal you are about to interpret.
- **The origin answered.** The body carries the application's own error shape, and `Content-Type` matches what that
  application serves. An HTML page of 398 bytes with an edge reference number is the edge answering, not the application.
- **A real authorization control exists.** The same route answers 403 with the application's JSON to a low-privilege
  session and 200 to a privileged one. That is what an application-level refusal looks like, and it is the shape to compare
  against.
- **The pair reproduces.** Run the pair again in a fresh connection. If the answer flips without the variable changing, the
  refusal is unstable and nothing may be written from it.

## FALSE POSITIVES

- **An edge 403 read as an application refusal.** The estate's own error, twice, in two lanes' files.
- **A rate limit read as a WAF rule.** Same client, constant volume, only the interval changed.
- **A WAF rule read as a rate limit.** The mirror image, and it produces a wrong "adaptive throttle" claim.
- **A 9-byte "Not found" read as "not published".** `/api-docs` answers 9 bytes on this estate while `/api/v2/api-docs`
  serves the whole contract. A short body is a decoy or a shell, not an absence.
- **A 401 for the whole namespace read as "the API is closed"**, when the storefront's own bundle calls the same namespace
  with a token.
- **A 403 that appears only on POST** read as "the write is protected". Method-level edge rules are common; run the GET pair.
- **A CORS preflight failing** read as a route refusal. Add and remove the `Origin` header and watch whether the refusal
  moves.
- **Your own header being the finding.** The single most likely cause on this programme: the UA the rules of engagement
  require is the UA that may be refused.

## WHAT IT PAYS

Nothing directly, and it protects everything else. Every negative in the record is downstream of this distinction: a route
written off on an edge refusal is a cell that was never tested, and a rate claim written off on a UA refusal makes the next
lane pace itself for no reason. On this estate it has already produced two wrong claims, one correction issued to two
lanes, and a night of cells recorded as unreachable while the surface was open. Rank it as a gate: no negative is written
until this pair exists.

## BENCHMARK

Accepted:

- The pair: same request, one variable apart, both statuses, both bodies, both sizes.
- The edge's tell named: the vendor's page, the reference number, the header only the edge sets.
- The meaningless-value control, where the refusal did not move.
- The attribution: which tier refused, and the evidence for it.

Rejected:

- "403, so the route is closed" from a single request.
- A refusal attributed to the application with no application-shaped body.
- A WAF block written as a vulnerability.
- A bypass of the edge reported as an application finding, without the origin's own answer.
- Two requests minutes apart, presented as a pair.

## SOURCES

- [S1] https://developers.cloudflare.com/waf/tools/user-agent-blocking/ - Cloudflare WAF User Agent Blocking: rules that
  block specific `User-Agent` request headers for the whole domain. The mechanism behind a refusal that depends on nothing
  but the UA string, which is the variable step 2 tests.
- [S2] https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1020/ -
  Cloudflare Error 1020, "Access denied": a 403 returned by a security feature configured by the site owner, before the
  origin handles the request. The evidence that a 403 can be produced by a layer the application never sees.
- [S3] https://developers.cloudflare.com/waf/managed-rules/troubleshooting/ - Cloudflare WAF managed-rules troubleshooting:
  false positives are an expected property of managed rulesets, and the docs exist because rules block legitimate traffic.
  Why "blocked" is never self-evidently about the route.
- [I] Estate measurement, 2026-12-10, two lanes: the 403-with-reference-number read as throttling and corrected to a UA
  rule; the Savers pair (`intigriti` UA 403 / 398 bytes against curl default UA 200 / basesites JSON, five seconds apart,
  volume constant); and the counter-case where an explicit Chrome UA also drew 403 from one egress while another lane's
  Chrome UA received application JSON at 380-400 ms. The Akamai specifics are the estate's own measurement rather than a
  vendor document, because Akamai does not publish its rule sets.
