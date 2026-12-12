---
name: cache-per-user
description: Use when a per-user response carries a cache directive - public, max-age, s-maxage, Age or X-Cache - and you are about to call it a finding. A public directive on a private object is a misconfiguration until the anonymous arm returns the body.
triggers: [cache-control, public, max-age, s-maxage, Age, X-Cache, cache deception, CDN, Vary]
class: [axis gap: server-side; C10, C63]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/idor-object-level.md, _shared/EVIDENCE-STANDARD.md, playbooks/edge-vs-app.md]
fed_by: [_knowledge/classes/knowledge/CACHE-DESYNC.md]
---

# cache-per-user

**Three cache skills, told apart by falsifier.** `cache-per-user` is a private object answered by a shared cache, and its
falsifier is a private response with no shared cache in front of it. `cache-deception` is the cache storing what the
application marked private, and its falsifier is the application not marking it private, or the cache honouring the
directive. `cache-poisoning` is an attacker causing a response that someone else receives, and its falsifier is that no
other user can be made to receive it. They are distinguished by what would prove them false, not by which header is
involved, and a lane that runs the wrong one gets a negative that looks like coverage.

## WHEN TO USE

- A response you own carries `cache-control: public` or `s-maxage`, and the object behind it is per-user.
- A host sits behind a CDN and you can see `Age`, `X-Cache`, `CF-Cache-Status` or `Akamai-GRN` on some responses.
- The same URL answered a different session's body once, and you are deciding whether that was the server or a cache.
- A route takes a path suffix, a `;` parameter or a file extension that the origin ignores and the cache might not.

## THE PRIMITIVE

Two layers disagree about what a URL means and one of them stores the answer. A shared cache may only store a response to
a request that carried `Authorization` if the response says it may: RFC 9111 requires that the response carry
`must-revalidate`, `public` or `s-maxage` for a shared cache to reuse it [S2]. So `public, max-age=3600` on an
authenticated response is the permission slip, written by the application, for a shared cache to hand that response to
someone else.

The second half is the key. A cache stores by URL, and the origin often routes on something the cache does not key on: a
static-looking suffix, a delimiter, a header. Cache deception is that discrepancy, and the attacker does not need to poison
anything - only to make the victim's authenticated response land under a URL the attacker can then request [S1].

The finding is neither of those alone. It is a stored copy of one principal's response served to another principal, and
that requires the arm nobody runs: the anonymous or second-account request for the same URL.

## THE REAL CASE

**HackerOne #4151790, Basecamp, reported by audion, submitted 2026-10-27.** Public board pages were served with
`Cache-Control: public, max-age=30` and nothing set `Vary: Cookie`, while `allow_unauthenticated_access` skipped only
`require_authentication` and left `resume_session` running. A signed-in visitor therefore received a response carrying
their own `current-user-id`, CSRF token, CSP nonce and timezone, and the edge stored it under the URL alone and served it
to every later requester for thirty seconds, cookies or not. The reporter's proof is the control this file asks for: two
unrelated cache keys, one only ever requested without cookies and one requested signed-in first and then twice without
cookies. Read at https://hackerone.com/reports/4151790

**CVE-2023-37486, SAP Commerce (OCC API), HY_COM 2105 and 2205, COM_CLOUD 2211, published 2023-08-08.** The CNA record:
"endpoints allow an attacker to access information which would otherwise be restricted", CWE-524, Use of Cache Containing
Sensitive Information, CVSS 5.9, high confidentiality and no integrity impact. Read at
https://cveawg.mitre.org/api/cve/CVE-2023-37486

The two belong together. The CNA record puts the class on this estate's own product and names the weakness precisely - a
cache holding sensitive information - without describing the mechanism, and the Basecamp report supplies the mechanism and
the control: a public directive on a per-user response, no `Vary: Cookie`, and a signed-in response handed to an anonymous
requester. A lane that only reads the CVE has the class and no test; a lane that only reads the report has the test and no
reason to believe it is a real weakness class. The file's test is built from the second and its severity argument from the
first.

## THE TEST

1. Survey the directives in one session, one token, one call shape, and put them in a table beside each other. On this
   estate the survey is the thing that found the one endpoint that differs: `/users/current`, `/addresses`,
   `/addresses/{id}` and `/paymentdetails` all answer `private`, `/orders` answers `no-cache`, and `/wishlist` answers
   `public, max-age=3600` [I].
2. Find the odd one out, and read what it holds: an object the caller owns, marked publicly cacheable, carrying the
   owner's name, code and saved products, is the candidate.
3. **The anonymous arm, before anything else.** Request the same URL with no cookie, no `Authorization`, no client token,
   three times, and record status, body, `Age`, `X-Cache` and `Vary`. On this estate it answers `401` three times with no
   `Age` and no `X-Cache` on either brand's host, which closes the case: no shared cache is holding that response, and the
   directive is a misconfiguration, not a leak [I].
4. The second-account arm: from account B, request account A's URL with A's identifier. A body belonging to A is the
   finding. A `400 Only owner has access to private wishlist` is the server doing its job, and it is the control.
5. The deception arm: append a static-looking suffix to the authenticated URL (`.css`, `.js`, `.json`, `;.css`), record the
   body and the directives, then re-request the same suffixed URL anonymously. The finding is the suffixed URL answering
   the authenticated body to a client with no credentials.
6. The delimiter arm, only if step 5 moves: try the delimiters the origin and the cache may disagree about (`%00`, `%23`,
   `?`, `;`, encoded slashes), one per request, each followed by the anonymous read.
7. The cache-key control: repeat step 5 with `Cache-Control: no-cache` on the request, and with a cache-busting parameter
   (`&cb=<epoch>`). If the authenticated body disappears, you were reading your own cache, not the shared one.
8. Record the origin's own answer for the same URL from a client that bypasses the CDN if one exists. That is the answer
   the cache is supposed to be a copy of.

**Artifact the attempt carries.** The response headers that set the directive, the body field that identifies the user,
the anonymous read that returned it, the control key never requested with cookies, and the cache-busting arm's result.

**Stop condition.** One URL, one signed-in response, one anonymous read of the same URL that returns it, with the control
key cold. No second user's data captured, no cache flooded, and nothing done to make a cached copy persist.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The shared cache took it.** The anonymous arm returns the body that was served to the authenticated session, with an
  `Age` greater than zero or a cache-status header naming a hit. That is the finding, and it is the only arm that makes it.
- **The server refuses the same object without the suffix.** The unsuffixed URL answers `401` to the anonymous client in the
  same minute, so the suffix is the difference and not a public endpoint.
- **The owner's read is unchanged.** The authenticated session still gets its own body from the same URL, so the cache is
  serving copies rather than replacing the origin.

A refusal is not a control: a `401` for the whole namespace proves nothing about the cache, and a `public` directive proves
nothing at all.

## FALSE POSITIVES

- **The browser cache.** Measured on this estate: an attempt reported that `/wishlist/{code}` served a private list to a
  non-owner, and the next attempt reversed it - the 200 was the browser serving its own copy of the owner's earlier
  response, which `public, max-age=3600` permitted, while the server answered `400 Only owner has access` [I,
  `programmes/superdrug/attempts/2026-12-10-31-...`]. Same profile, minutes apart. Use a fresh container, `no-store`, and a
  cache-busting parameter.
- **A directive with no shared cache in front.** `public` on a host where nothing caches is a header bug. The anonymous arm
  is what separates the two.
- **`public` on an object that is genuinely public** (a catalogue, a store list, a currency table).
- **An `Age` header from a cache that keyed correctly.** `Vary: Cookie` or a per-user cache key makes the response safe even
  when it is cached.
- **An error body cached.** The wishlist's `400` carries the same `public, max-age=3600`; a cached error leaks a message, not
  another user's data.
- **A cache hit inside your own session.** A hit does not prove cross-user sharing. Only a second principal proves that.
- **A CDN that does not cache JSON by default.** The directive is the application's wish, not the edge's behaviour.
- **A 403 or 401 from the edge.** Run `playbooks/edge-vs-app.md` before reading any refusal as the application's.

## WHAT IT PAYS

Another customer's data at whatever scale the cache serves, without touching the victim and without an account: a wishlist,
an address book, an order list, a payment-detail reference. On a commerce estate the class is worth more than a single
object-level read because it is unauthenticated and repeatable, and it is worth nothing at all until the anonymous arm
returns a body.

## BENCHMARK

Accepted:

- The directive and the missing `Vary`, quoted from the response.
- The per-user field in the body, named, with the anonymous read that returned it.
- The control key that was never requested with cookies, and its cold result.
- The cache-busting arm, which shows the read came from the shared cache and not from your own client.

Rejected:

- A public directive on a page with no per-user content, filed as a cache finding.
- One read of your own response, with no anonymous arm.
- A response that came back because your browser reused its own cache.
- A cache deception finding (a path the cache is tricked into storing), which is `playbooks/cache-deception.md`.
- A CDN's `Age` header treated as proof that another user received the body.

## SOURCES

- [S1] https://portswigger.net/web-security/web-cache-deception - Web cache deception: a cache tricked into storing
  sensitive dynamic content because the cache and the origin disagree about what the request means, with the cache-key
  discrepancy at the centre. The deception arm and the delimiter arm.
- [S2] https://www.rfc-editor.org/rfc/rfc9111.html - RFC 9111 HTTP Caching, section 3.5: a shared cache must not use a
  cached response to a request with an `Authorization` header unless the response carries `must-revalidate`, `public` or
  `s-maxage`. The exact reason a `public` directive on an authenticated response is the permission slip.
- [S3] https://developers.cloudflare.com/cache/concepts/cache-behavior/ - Cloudflare cache behaviour for `HEAD` requests
  and `Set-Cookie`: the cache layer has its own rules and converts or refuses on its own terms. Why the directive is one
  input among several and the edge's actual behaviour is measured, not assumed.
- [S4] https://hackerone.com/reports/4151790 - the case this file is modelled on: Basecamp's public board pages served `Cache-Control: public, max-age=30` with no `Vary: Cookie`, a signed-in visitor's response carrying `current-user-id`, a CSRF token and a CSP nonce handed to anonymous requesters, and the cold control key in the reporter's own PoC.
- [S5] https://cveawg.mitre.org/api/cve/CVE-2023-37486 - the class on this estate's own product: SAP Commerce (OCC API) HY_COM 2105, 2205 and COM_CLOUD 2211, CWE-524 Use of Cache Containing Sensitive Information, CVSS 5.9, read at the CNA record.
- [I] Estate measurements, 2026-12-10: the header survey in one session (`/users/current`, `/addresses`,
  `/addresses/{id}`, `/paymentdetails` private; `/orders` no-cache; `/wishlist` and `/wishlist/{code}` including its `400`
  error body `public, max-age=3600`); the anonymous arm answering `401` three times with no `Age` and no `X-Cache` on
  either brand's host; and the browser-cache reversal recorded in
  `programmes/superdrug/attempts/2026-12-10-31-the-wishlist-cache-header-and-the-cache-hit-that-looked-like-an-idor.md`.
