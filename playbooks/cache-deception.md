---
name: cache-deception
description: Use when a cache stores a response it should not - a private object, an authenticated page, a personal detail - and an unauthenticated request can be made to fetch that stored copy.
triggers: [cache deception, cache deception armor, private response cached, path confusion, extension confusion, no-store ignored]
class: [axis gap: server-side; C10 nearest; C9, C11 adjacent]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/cache-per-user.md, playbooks/cache-poisoning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-historical-urls.md]
---

# cache-deception

This file is deliberately separate from `playbooks/cache-per-user.md`, and the difference is the whole point: that file is
about a private object served to the wrong client because of a directive, this one is about making the cache store
something it should never store. Both end with somebody else's data, but the fix and the test are different, and a lane
that confuses them files the wrong one.

The estate has measured the failure mode this class produces: on 2026-12-10 a wishlist route answering
`public, max-age=3600` produced a 200 that looked like an IDOR and was the browser serving its own copy, and the finding
was filed and then reversed [I,
`programmes/superdrug/attempts/2026-12-10-31-the-wishlist-cache-header-and-the-cache-hit-that-looked-like-an-idor.md`].
That is why step 1 here is about which cache you are talking to.

**Three cache skills, told apart by falsifier.** `cache-per-user` is a private object answered by a shared cache, and its
falsifier is a private response with no shared cache in front of it. `cache-deception` is the cache storing what the
application marked private, and its falsifier is the application not marking it private, or the cache honouring the
directive. `cache-poisoning` is an attacker causing a response that someone else receives, and its falsifier is that no
other user can be made to receive it. They are distinguished by what would prove them false, not by which header is
involved, and a lane that runs the wrong one gets a negative that looks like coverage.

## WHEN TO USE

- A response marked `Cache-Control: private` or `no-store` is stored anyway, which is what the case below is.
- A static-extension cache rule exists (`*.css`, `*.js`, `*.avif`) and a dynamic route can be reached with such a suffix.
- The edge normalises paths differently from the origin: `/account/x.css`, `/account/x%00.css`, `/account/x/..%2fdetail`.
- A page that shows personal data answers with a cache header that is not `private`, and the CDN's `x-cache` says `HIT`.

## THE PRIMITIVE

Three layers decide where a response goes: the application's cache headers, the cache's own rule (path pattern, extension,
status), and the path normalisation each layer applies. Deception is the case where the cache's rule stores a response the
application marked private, because the two disagree about what the request was. The classic mechanisms are extension
confusion (the cache thinks `.css` is static, the origin thinks the path is a dynamic route) and path confusion (the two
normalise `..%2f` differently).

## THE REAL CASE

**CVE-2026-24472, Hono cache middleware before 4.11.7, CVSS 5.3, published 2026-01-27**: the middleware "does not respect
standard cache control headers such as `Cache-Control: private` or `Cache-Control: no-store`, which may result in private
or authenticated responses being cached and subsequently exposed to unauthorized users". The advisory notes that some
runtimes enforce the restriction at the platform level and others do not, so the middleware's behaviour decides.
Read at https://github.com/honojs/hono/security/advisories/ghsa-6wqw-2p9w-4vw4

That is the class in one paragraph: the application did the right thing and the cache did not honour it. THE TEST is built
to find the same disagreement on a CDN-shaped estate, where the application's headers and the edge's rule are configured
by different teams, and to prove it without the browser-cache confusion that already cost this programme a reversed
finding.

## THE TEST

1. Identify the caches in the path and separate them: browser, service worker, CDN, application-level cache. Record the
   `cache-control`, `age`, `x-cache` and `cf-cache-status` of the target response. That is the artifact's first line, and
   the estate's reversed finding is the reason it comes first.
2. Get a response that should never be shared: your own account page, your own order, your own address, in a session you
   control. Note its headers.
3. Extension arm: request the same object through the static-suffix shape the CDN's rule uses (`/account/x.css`,
   `/account/x.avif`, `/account/x.js`), and read `x-cache` on the second request.
4. Path arm: request it with a path the edge and the origin normalise differently (`/account/x/..%2fdetail`,
   `/account/x%00.css`, a duplicated separator), and compare the edge's answer with a direct origin request where the
   estate allows one.
5. Anonymous arm, which is the only one that proves it: a fresh client with no cookie, no browser profile, and a cache
   buster that does not change the path, requesting the URL that was stored. The body must be the personal data, not a
   login page and not your own browser's copy.
6. Repeat the anonymous arm once from a different network path, to rule out your own intermediary.
7. Stop at one field of personal data. The class pays on the fact of disclosure, not on the volume.

**Artifact the attempt carries.** The headers from step 1, the stored URL from step 3 or 4 with its `x-cache` state, and
the anonymous response containing the personal data, with timestamps and both clients named.

**Stop condition.** One field, one anonymous client, then stop. Do not enumerate other users' objects through the cache:
that turns a disclosure into a scraping operation, and the finding is complete without it.

## THE CONTROL

- **The same URL with a cache buster.** A request that cannot be served from cache returns the login page or a 401 to the
  anonymous client. That pair is the positive answer: the difference is the stored copy, not the endpoint.
- **A route that sets `private` and is honoured.** The same estate, a different route, the same extension trick, and the
  anonymous client gets a 401. That shows the CDN can honour the header, which is what makes the other route a finding.
- **The application's own view.** The owner's session sees the data with a `private` directive, so you know the
  application intended it to be private.

`playbooks/edge-vs-app.md` owns the edge-versus-application gate and is not restated here.

## FALSE POSITIVES

- **Your own browser cache.** The estate's 2026-12-10 reversal: a fresh lease, `cache: 'no-store'` and a cache buster on
  every arm. A 200 from your own profile is your own copy and proves nothing.
- **A CDN that stored the page but serves it only to a session.** Check `x-cache: HIT` on the anonymous arm, and read the
  body rather than the status.
- **A cached login page.** Storing a public page is not deception.
- **A cached response that contains no personal data.** Informational.
- **A shared cache serving your own data back to you.** That is `playbooks/cache-per-user.md`'s failure, not this one.

## WHAT IT PAYS

Personal data and session-adjacent values from other users' authenticated responses: addresses, order history, and in the
case's own words "personally identifiable information or session-related data". The Hono advisory scored it 5.3 because
the impact is confidentiality-only; on a programme that pays for PII disclosure the practical rank is higher.

## BENCHMARK

Accepted:

- The stored URL, the `x-cache` evidence that it was stored, and an anonymous client receiving personal data, all with
  timestamps.
- The layer named: which cache stored it, and which of the two normalisations or rules allowed it.
- The application's intent shown by its own header on the owner's response.
- One field of data, not a scrape.

Rejected:

- A 200 from the reporter's own browser profile.
- A cache HIT on a public page.
- A response that contains no personal data.
- An anonymous arm that returns a login page, described as "the cache returned the page".
- Bulk enumeration of other users through the cached URL.

## SOURCES

- [S1] https://github.com/honojs/hono/security/advisories/ghsa-6wqw-2p9w-4vw4 - CVE-2026-24472, the case: a cache that
  ignores `private` and `no-store`.
- [S2] https://portswigger.net/web-security/web-cache-deception - the path, delimiter and normalisation discrepancies that
  steps 3 and 4 test, and the cache-buster discipline in step 5.
- [I] The 2026-12-10 wishlist attempt on this estate, filed and reversed because the 200 was the browser's own copy of a
  `public, max-age=3600` response (`programmes/superdrug/attempts/`, read 2026-12-10).
