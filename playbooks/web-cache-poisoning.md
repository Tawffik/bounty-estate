---
name: web-cache-poisoning
description: Use when a response the cache stores varies on something the cache does not key on, and an attacker's value can be made to appear in a response someone else receives. The proof is a second client receiving your value.
triggers: [cache poisoning, unkeyed header, x-forwarded-host, cache key, cdn, age, x-cache, reflected header, poison]
class: [axis gap: server-side; CWE-349 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/cache-deception.md, playbooks/host-header-injection.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/edge-vs-app.md, playbooks/recon.md]
---

# web-cache-poisoning

**Three cache skills, told apart by falsifier.** `cache-per-user` is a private object answered by a shared cache, and its
falsifier is a private response with no shared cache in front of it. `cache-deception` is the cache storing what the
application marked private, and its falsifier is the application not marking it private, or the cache honouring the
directive. `cache-poisoning` is an attacker causing a response that someone else receives, and its falsifier is that no
other user can be made to receive it. They are distinguished by what would prove them false, not by which header is
involved, and a lane that runs the wrong one gets a negative that looks like coverage.

The storefront answers through a CDN [I, `programmes/superdrug/SYSTEM-MAP.md` section 1], so the cache is a given and the
only question is which inputs it ignores. That is a different question from the one `cache-per-user` asks, and the reason
this file exists beside it: one is a leak out of a shared cache, the other is an injection into it.

## WHEN TO USE

- A response carries `Age`, `X-Cache`, `CF-Cache-Status`, `X-Cache-Hits`, `Akamai-GRN` or `X-Served-By`, which names the
  cache and shows it hit.
- The application reflects a request header into the response body, a `Location`, a `Set-Cookie`, or a script.
- The application reads a parameter the cache's key does not include: a query parameter the CDN strips, a header, a cookie
  the CDN ignores, a path segment the origin treats as a parameter.
- A framework in the chain decides its own cacheability, as in the case below, where a crafted request coerces a route that
  is meant not to be cached into being cached.

## THE PRIMITIVE

A cache stores a response under a key, and everything the response depends on that is not in the key is an unkeyed input.
An attacker controls some of those inputs. If a value from an unkeyed input reaches the stored response, the next client
that asks for the same key receives the attacker's value, and the attacker never has to touch that client's session.

The important half is the delivery: a poisoned entry pays only if a real user requests the same key. That is why step 4
below names a URL a victim actually loads, and why a poisoned response on a URL nobody visits is a misconfiguration rather
than a finding.

## THE REAL CASE

**GHSA-gp8f-8m3g-qvj9, Next.js 13.5.1 to 14.2.9, High 7.5**: "By sending a crafted HTTP request, it is possible to poison
the cache of a non-dynamic server-side rendered route in the pages router... it could coerce Next.js to cache a route that
is meant to not be cached and send a `Cache-Control: s-maxage=1, stale-while-revalidate` header which some upstream CDNs may
cache as well." The advisory states the preconditions exactly (pages router, non-dynamic SSR route, not on Vercel), which is
what makes it usable as a case: a lane can check all three. Fixed in 13.5.7 and 14.2.10. Credits: Allam Rachid (zhero_) and
Henry Chen. Read at https://github.com/vercel/next.js/security/advisories/GHSA-gp8f-8m3g-qvj9

The supporting record is the anonymous-visitor shape: **GHSA-58vv-9j8h-hw2v, Discourse stable below 3.3.2, High 8.2**: an
attacker can make several XHR requests until the cache is poisoned with a response without any preloaded data, affecting
anonymous visitors only, with the workaround being to disable the anonymous cache. Reported by Zere0. Read at
https://github.com/discourse/discourse/security/advisories/GHSA-58vv-9j8h-hw2v

Both cases are framework-level, and both say the same thing about the test: the cacheability decision is made by code you
can read or version-check, so the version and configuration arm comes before any probe.

## THE TEST

1. Name the cache and prove it hits: request the same URL twice and record `Age`, `X-Cache` and the CDN's status header
   both times. The artifact's first line is the cache's name and the two responses.
2. Cache-buster discipline, for every probe below: append a unique query value (`?zqx7=<random>`) so each probe starts from
   an empty entry, and confirm the miss in the response headers. A probe that hits an entry you poisoned earlier proves
   nothing.
3. For each candidate unkeyed input, poison then read with a second client: send the request with the input set to a canary
   (`X-Forwarded-Host: zqx7.example`, `X-Forwarded-Scheme: nothttps`, a `Forwarded` value, a header the bundle reads), then
   request the same URL with the header absent, from a fresh client with no cookies. The canary in the second response is
   the finding. The pair of responses is the artifact.
4. Delivery arm, which is the difference between this file and a misconfiguration note: name a URL a real user loads (a
   storefront page, a redirect, a script path, an error page), and record whether a request to that URL can be made to
   return the poisoned body. Where the only poisonable URL is one no user requests, the finding is downgraded and says so.
5. Framework and version arm, the case's shape: check the version of the framework that decides cacheability, and whether a
   crafted request can coerce a non-cacheable route into a cached one with a `s-maxage` or `stale-while-revalidate`
   directive. Where the version is affected and the route shape matches, write the finding from the version and one
   coerced response.
6. Cookie and parameter arms only where the cache demonstrably ignores them: a cookie the CDN strips, a query parameter the
   CDN's key omits, a path segment the origin reads as a parameter. One probe each, with the miss confirmed.
7. Stop at one poisoned entry, on a cache-busted URL, read by a second client you control.

**Artifact the attempt carries.** The cache's identity and a hit, the canary request, the second client's response
containing the canary, the delivery URL a real user loads, and the framework version where the defect is version-shaped.

**Stop condition.** One entry, on a URL you busted yourself, read by your own second client. Never poison a URL that real
users are on, never leave a poisoned entry behind (re-request it until it expires, or use the buster), and do not poison a
redirect that would send real users to your host.

## THE CONTROL

- **The same URL with a benign value.** The canary replaced by a harmless string, in the same position, produces a stored
  response with that string, which shows the mechanism without the finding.
- **The same URL with the header absent on the first request.** It returns the normal body, so the difference is the
  unkeyed input and not the URL.
- **A route that cannot be cached.** A `no-store` route answers without `Age`, which is the positive answer that the
  directive is being honoured and that the poisoned route is the exception.
- **Your own earlier cache hit.** A response that looks poisoned because you are reading your own entry is the estate's own
  2026-12-10 failure; the buster in step 2 is the control for it.

## FALSE POSITIVES

- **Reading your own cached response.** The commonest error in this class, and the reason step 2 exists.
- **A reflected header on a response that is not cached.** `Age` absent, no stored copy: that is header reflection, and it
  is a different finding.
- **A `Vary` that includes the header you are varying on.** The cache keys on it and there is nothing to poison.
- **A CDN that strips the header before the origin sees it**, so the value never reaches the body.
- **A response that differs only because of a cookie you sent**, which is per-user caching and belongs to
  `playbooks/cache-per-user.md`.
- **A poisoned entry that no user can reach**, filed as high because the body contained a canary.
- **A framework version in the affected range on a route shape the advisory excludes**, which is the Next.js app router or
  a Vercel deployment in the case above.

## WHAT IT PAYS

An attacker's script or redirect served to every visitor of a page, which is mass exploitation with no interaction; a
`Set-Cookie` or a `Location` that sends users to the attacker's host; and a stored XSS delivery path that needs no
reflection. Where the poisoned page is a login, it is credential capture. The Discourse case scores 8.2 on anonymous
visitors alone.

## BENCHMARK

Accepted:

- The cache named, a hit shown, the canary request, and the second client's response containing it.
- The delivery URL a real user loads, and whether it is reachable in the poisoned state.
- The version and configuration check where the defect is framework-shaped, as in both cases above.
- The cache-buster and the cleanup, stated.

Rejected:

- A canary in a response that carried no `Age` and no stored copy.
- A poisoned URL that no user requests, filed as high.
- A reflected header on a `no-store` response.
- A finding on a `Vary`-keyed header.
- A poisoned entry left behind, or a poisoned redirect pointing at a live user path.
- A version in the affected range with the excluded route shape or deployment, reported as vulnerable.

## SOURCES

- [S1] https://github.com/vercel/next.js/security/advisories/GHSA-gp8f-8m3g-qvj9 - the case this file is modelled on: a
  crafted request coercing a non-cacheable SSR route into `s-maxage` caching, with the preconditions stated.
- [S2] https://github.com/discourse/discourse/security/advisories/GHSA-58vv-9j8h-hw2v - the anonymous-visitor variant, and
  the "disable the anonymous cache" workaround that names the mechanism.
- [S3] https://portswigger.net/web-security/web-cache-poisoning - the unkeyed-input method, the cache-buster discipline, and
  the header families in step 3.
- [I] Candidate surfaces: the CDN in front of the storefront (`programmes/superdrug/SYSTEM-MAP.md` section 1, read
  2026-12-10), and the estate's own 2026-12-10 attempt where a `public, max-age=3600` response was read as a finding
  before the cache was ruled out.
