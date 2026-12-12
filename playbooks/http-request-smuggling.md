---
name: http-request-smuggling
description: Use when more than one HTTP parser sits in the chain - a CDN, a load balancer, a proxy, an application server - and the question is whether they disagree about where one request ends. The proof is a timing differential from paired probes, never another user's request.
triggers: [request smuggling, desync, transfer-encoding, content-length, cl.te, te.cl, front end, mod_proxy, keep-alive]
class: [axis gap: server-side; CWE-444]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/cache-deception.md, playbooks/edge-vs-app.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon.md]
---

# http-request-smuggling

This is the most dangerous class in this family and the one with the narrowest permitted test. The estate sits behind a CDN
and answers through a Java application server [I, `programmes/superdrug/SYSTEM-MAP.md` section 1], which is two parsers
minimum. A desync between them bypasses the front end's access controls, and the way lanes get this wrong is by proving it
with someone else's request. The test below is written so the proof is a timing differential you generated, on your own
connection, with no request that mutates another user's state.

## WHEN TO USE

- The response headers name more than one server, or the CDN's own headers sit alongside an origin's.
- The chain includes a reverse proxy that rewrites paths, a load balancer that reuses back-end connections, or an HTTP/2
  front end in front of an HTTP/1.1 origin.
- The stack matches a published configuration, which is the cheapest way in: a proxy rewriting a non-specific pattern into
  the proxied target, as in the case below.
- Two requests to the same endpoint answer inconsistently in a way that looks like a queue: a response that belongs to a
  different request, or a delay that appears only on the second of a pair.

## THE PRIMITIVE

Two parsers must agree about the boundaries of a message, and the specification gives them room to disagree. A request
carrying both `Content-Length` and `Transfer-Encoding` is the classic: one parser uses the length, the other honours the
chunked encoding, so bytes the front end considers the body of request one are read by the origin as the start of request
two. `Transfer-Encoding` with an obfuscation the front end does not recognise, a `Content-Length` with a duplicated or
negative value, and a header block terminated differently are the other shapes.

The class also arrives from the other direction, which is what the case below shows: the proxy itself splits the message
when it rewrites a user-supplied target into a new one. Then the disagreement is inside a single component, and the version
and configuration line decide it.

## THE REAL CASE

**CVE-2023-25690, Apache HTTP Server 2.4.0 through 2.4.55, CWE-444, CVSS 9.8 per the CISA enrichment**: "Some mod_proxy
configurations on Apache HTTP Server versions 2.4.0 through 2.4.55 allow a HTTP Request Smuggling attack. Configurations are
affected when mod_proxy is enabled along with some form of RewriteRule or ProxyPassMatch in which a non-specific pattern
matches some portion of the user-supplied request-target (URL) data and is then re-inserted into the proxied request-target
using variable substitution", with the advisory's own example rule `RewriteRule "^/here/(.*)" "http://example.com:8080/elsewhere?$1"; [P]`.
"Request splitting/smuggling could result in bypass of access controls in the proxy server, proxying unintended URLs to
existing origin servers, and cache poisoning." Finder: Lars Krapf of Adobe. Fixed in 2.4.56. Read at
https://cveawg.mitre.org/api/cve/CVE-2023-25690

That case is in this file rather than a CL.TE writeup because it makes the point a lane needs: the defect is a
configuration, the version range is exact, and the impact list is access-control bypass, unintended proxying and cache
poisoning. So the test starts with the version and the rewrite rule, and only then goes to probes.

## THE TEST

1. Map the chain before probing: response headers per hop, the CDN's own headers, the origin's `Server`, error pages from
   both layers, and whether `Via`, `X-Cache`, `Age` or a proxy-specific header appears. Record each hop with its product and
   version in the artifact. This is the only step that is safe on any host.
2. Configuration arm, the case's shape: whether a proxy in the chain rewrites a user-controlled target into the proxied
   request. The tell is a path prefix that maps to a different path upstream, and a `ProxyPassReverse`-style header. Where
   the version is in the affected range and the rule exists, the finding is written from the version and the rule, and the
   probes below are confirmatory.
3. Timing probe, paired: send a CL.TE probe (both headers, chunked body whose declared length is shorter) and a TE.CL probe
   (chunked declared, length larger) each twice on the same connection, and record the response time of each. A front end
   that waits for a body the origin already consumed shows a delay on the second request of the pair. The artifact is the
   four timings and the paired shape, not a single slow request.
4. The differential confirm: a smuggled prefix that changes only the length of the *next* response, chosen so that the next
   response is your own second request on the same connection. A response whose body is longer or shorter by exactly your
   prefix, on your own connection, is the proof. Never a prefix that would land in a shared queue where another user's
   request follows.
5. Header obfuscation arm, one per request, only if step 3 was inconclusive: `Transfer-Encoding: chunked` with
   `Content-Length`, `Transfer-Encoding: xchunked`, a space before the colon, an obs-fold continuation, and a
   `Transfer-Encoding` on a request the front end treats as HTTP/1.0.
6. Stop at the differential. Do not attempt to capture another user's request, do not send a smuggled request that mutates
   state, and do not poison a cache entry that a real user could receive.

**Artifact the attempt carries.** The chain with each hop's product and version, the configuration tell where one exists,
and the paired timings plus the length differential on your own connection.

**Stop condition.** One differential, on your own connection, with no effect on any other user's traffic. The moment a probe
could reach a shared queue, the test stops and the finding is written from the version, the configuration and the timing
pair. A smuggling test that captures a real user's request has caused the harm it was meant to demonstrate.

## THE CONTROL

- **The same probe with a single framing.** The same endpoint, the same body, no `Transfer-Encoding`, sent twice on the same
  connection: the timings are flat. That pair is what makes the differential a differential.
- **A direct-to-origin request where the estate allows one.** The origin's own parse of the same probe shows which layer
  disagreed.
- **A hop that normalises the headers.** A CDN that strips or rewrites `Transfer-Encoding` answers identically for both
  probes, which is a negative for that hop and worth recording as one.

## FALSE POSITIVES

- **One slow response.** Latency is not a differential; the paired shape with four timings is.
- **A 400 or a 501 from the front end** on a malformed request. That is the front end rejecting it, not a desync.
- **A WAF block page** for the probe, which is the edge deciding before either parser.
- **A keep-alive timeout** that looks like a hang on the second request. Repeat with the connection warm and with it cold.
- **A length difference caused by your own second request's content**, where the body you sent is what changed.
- **An HTTP/2 front end that converts to HTTP/1.1** and normalises the framing, reported without that normalisation stated.

## WHAT IT PAYS

Bypass of the front end's access controls, which on this estate is the CDN's rules and the WAF; capture of other users'
requests, which is credential theft at scale; cache poisoning through the back-end connection; and access to internal paths
the proxy was never meant to expose. The case's CVSS 9.8 is the ceiling for a reason, and it is also why the stop condition
above is written the way it is.

## BENCHMARK

Accepted:

- The chain with each hop's product and version, and the configuration tell where the defect is configuration-shaped.
- The paired timings, four numbers, with the probe shapes named.
- The length differential on your own connection, with the prefix and the expected delta.
- A statement that no other user's traffic was affected, and how that was ensured.

Rejected:

- A single slow response, or a single 400, described as smuggling.
- A finding proved by capturing another user's request, whatever the programme's rules say.
- A version in the affected range with no configuration check, where the defect requires the configuration.
- A probe against a shared endpoint that could leave a poisoned queue behind, with no cleanup stated.
- An HTTP/2-to-HTTP/1.1 conversion normalisation ignored.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2023-25690 - Apache httpd 2.4.0 to 2.4.55, mod_proxy with a non-specific
  RewriteRule or ProxyPassMatch, CWE-444, the case this file is modelled on.
- [S2] https://portswigger.net/web-security/request-smuggling - the CL.TE and TE.CL probes, the timing technique in step 3,
  and the header-obfuscation family in step 5.
- [S3] https://httpd.apache.org/security/vulnerabilities_24.html - the vendor advisory for the affected and fixed versions
  in step 2.
- [I] Candidate surfaces: the CDN in front of the storefront and the Java application server behind it
  (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
