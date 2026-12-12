# Cache poisoning and cache deception - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on a target behind a CDN, and before any claim that a response "is cached" from a
header alone. Two classes share this file because they share one question: what is in the cache key, and who can put
something in the cache that another client will read. The technique rows are `C9`, `C10` and `C11` on the class axis. The forwarded-host shape lives in `CACHE-5` here, and a
class-axis row for it is requested in `_shared/patches/2026-12-08-forwarded-host-cache.md` (`C63`), which the class axis
lane accepts or declines. This file is the request, the key test and the verdict either way.

**Ids here are local to this file** (`CACHE-1` onwards) and do not consume the class-axis `C` space. Nothing here was sent
to a target: every Shape cell is quoted from a stored capture, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes cache poisoning and deception

1. **Something is actually cached.** Two identical requests, and the second shows the cache's own evidence: an `age`, a
   `hit`, or a stored copy that survives a change at the origin. No storage means nothing to poison, and the class closes
   on that path whatever the headers say.
2. **The thing you change is not in the key.** Send the same path twice with the header or fragment that differs, then
   fetch it as a second client with the header removed. If the second client gets the first client's answer, the value is
   unkeyed and the class is open; if it gets its own answer, the value is keyed and this path closes.
3. **The stored copy reaches someone else.** For deception the test is the opposite direction: the authenticated response
   is stored under a public key and served to a client that sends no cookie.

**What closes it:** a second client receiving its own answer for the changed value, or a path that never stores. A
`Cache-Control: private` header in a response is a claim by the application, not a measurement of the edge: the estate's
contract already says a 403 without its history is not a measurement, and the same is true of a cache header without a
HIT (`_knowledge/CONTRACT.md` section 8).

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CACHE-1 | The cache builds its key by concatenating fragments, so two different paths share one key | cache / edge | An edge whose key normalises a path it then forwards raw, or the reverse. Nginx with a wildcard location is the published case | Two paths that the edge treats as one key: [A: X13 "GET /* HTTP/1.1" captures/x13-yeswehack-cache-key.md] against `GET /`. The published outcomes run from access-control bypass to cache deception with no user interaction; the control is the same pair with the fragment removed | F | X13 O 2026-09-17 | aswatson `media.superdrug.com` `/api/v2/sd/stores?fields=FULL`, 2026-12-07: measured negative - four arms differing only by `Accept-Language` or `X-Anonymous-Consents` answered identical bodies (75,349 bytes, hash 3016162843), each carrying `Vary: Accept-Encoding` and no other key, and no arm carried `Age`, `X-Cache` or `Server-Timing` | The key names neither header that was changed, so the change was keyed and this row closes on that route. The caveat travels with the closure: the edge on this host emits no cache-state header at all, so it rests on body equality plus `Vary` and not on an observed HIT/MISS pair, and the file names its own falsifier - a cache-state header appearing, or a body that differs between arms while `Vary` does not name the header that differed. Six anonymous `GET`s, no credential, no write. The file's title says `C14`; its header binds stack row 39 and its content tests the cache key, so the measurement belongs to this row (2026-12-07-c14-vary-key-2026-12-07.md) |
| CACHE-2 | A delimiter the origin reads as the end of the path and the cache does not | cache / deception | An origin that routes on a prefix while the cache keys the whole path, and one delimiter the two read differently | [A: X14 "GET /account/settings;x.css" captures/x14-cache-deception-path-confusion.md] returns the authenticated page, and the cache stores it under a public key that a client without a session then reads. The control is the same path without the delimiter, which is not stored | F | X14 O 2026-08-18, X95 O 2026-12-10 | - | - |
| CACHE-3 | A request header mirrored into a response the edge will store | cache / injection | An application that copies a request header into a response header on a path the edge caches | The writeup's request carries the payload in the query, which the application reflects into a header: [A: X15 "GET /targeted-path?pwn=" captures/x15-recache-nextjs.md] The control is the same request with the query removed, which is stored without the reflected header | F | X15 O 2026-06-03 | - | - |
| CACHE-4 | A per-user API response marked public, so one customer's data is served to the next | cache / authz | A controller that sets a public cache header on a per-user response, and an edge willing to cache the path | [A: S6 "GET https://<sap-commerce-server>/occ/v2/<some-base-site>/users/current/orders" captures/cve-2023-37486-devto.md] answered with `cache-control: public, max-age=120`. The control is the same route with the header the platform sets after the fix, which the edge does not store | F | S6 O 2023-12-05, S5 V 2023-08-08 | mattermost, 2026-12-10 | `closed-negative` for the class on this target. No user-scoped route carries a public cache directive, and the edge does not store any of them; the static positive control shows the edge would have stored them if the directive had allowed it. (2026-12-10-cache-directives-on-user-scoped-routes.md) |
| CACHE-5 | A request header the edge does not key on, read by the origin to build the page | cache / injection | A path the edge stores without a session, and an origin that reads `X-Forwarded-Host`, `X-Forwarded-Scheme` or `X-Forwarded-Server` for an absolute URL, a `Location`, a cookie domain or a meta tag | Canary, then payload, then a second client. `GET /en?cb=1 HTTP/1.1` with `Host: www.redhat.com` and `X-Forwarded-Host: canary` returns a page whose Open Graph meta tag carries the canary; `X-Forwarded-Host: a."> alert(1)` is the breakout; the shared copy is shown by `Age: 32707` and `X-Cache: Hit from cloudfront` on a second host. The tip states the same header set with `X-Original-URL: /evil` as a routing variant, and it is cited in the Source cell rather than anchored because it carries no URL a reader can open [A: X78 "GET /en?cb=1 HTTP/1.1" captures/x78-portswigger-practical-web-cache-poisoning.md] [A: X78 "X-Forwarded-Host: canary" captures/x78-portswigger-practical-web-cache-poisoning.md] [A: X78 "X-Cache: Hit from cloudfront" captures/x78-portswigger-practical-web-cache-poisoning.md] | F | X78 O 2018-08-09, X79 O fetched 2026-12-08, X94 O 2026-12-10 | hubstaff.com, 2026-12-10 | `unmeasured` at the origin, `closed-negative` for the redirect-shell half. The three forwarded headers produce no canary and no byte change on either host, and the `age`/`x-cache` pair proves the answers came from a stored copy rather than from the origin. (2026-12-10-edge-stored-copy-and-forwarded-headers.md) The apex host is named on the programme's page; the `www` 301 rows ran on a hostname the page does not name. |

**The estate's own copy.** The same technique sits in `bug-bounty-tips-skills/skills/cache-poisoning-via-unkeyed-headers-x-forwarded-host-x-forwarded-scheme.md`, a Notion export of 333 claimed tips that `ESTATE-REGISTER.md` lists under Archive (row 23) and that nothing in the estate loads. It is cited above as `X79` and deliberately not anchored: it states the header set (`X-Forwarded-Host`, `X-Forwarded-Scheme: http`, `X-Original-URL: /evil`) without a request line, and it has no public URL a reader can open, so the shape rests on `X78`. Read it for the header set, not for the request.

## 3. What separated the paid report from the unpaid ones

**Cache findings pay at a middling rate and the impact decides.** `X69` records 313 disclosed reports carrying the class
and 24 with a public bounty. The four rows above split exactly along that line: `CACHE-4` is an authorization failure
reached through a cache - one customer's orders served to another - while `CACHE-1` to `CACHE-3` are mechanisms that need
a victim and an effect before they are worth anything.

**What the paid ones had.** A second client, named, receiving something that was not theirs. In `CACHE-4` that is an
order list; in `CACHE-3` the published impact needed a browser to execute what was stored, which is why the same
mechanism is a medium on one path and a high on another.

**What the unpaid ones look like.** A response with `cache-control: public` reported as a cache poisoning, with no
evidence that anything was stored. That is a header reading, and it is the shape our record shows being closed on
significance (`_knowledge/from-finding-to-paid/TRIAGE.md` section 7). The falsifier's first test exists to stop it.

**What the sources do not settle.** The captures state the mechanisms and the outcomes; none of them prints a programme's
verdict, so the paid/unpaid split here is the aggregate plus what the paid reports contained, not triage evidence.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the cache sits | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| A per-user API response on a commerce edge | hybris-occ 39 (cache an authenticated response under a public header), hybris-occ 3 (read other users' orders through the shared cache) | The user-scoped list route twice, then once from a second session with no cookie | A second session reading the first's data is the finding; `age` on a user-scoped response is the signal to test it | superdrug www.superdrug.com, 2026-12-07: measured negative on the HIT and positive on the header - a signed-in customer's own points route answered 200 with a 384-byte per-user body carrying `cache-control: public, max-age=3600`, and the same URL with no credentials and no token answered 401 `InsufficientAuthenticationError` with no `Age` and no `HIT`, so the edge served the origin's refusal and no stored copy reached a second client. The header is recorded as a misconfiguration and not as a finding (2026-12-07-customer-session-cross-account-reads.md) |
| A storefront path with a file extension | hybris-occ 39 and the delimiter set in `CACHE-2` | The authenticated page with `;x.css` appended, then the same URL with no cookie | A 200 with the page body and no cookie is deception; a redirect to login closes it | - |
| Any host behind a CDN | the estate's own static hosts, and `CACHE-1` | The path and its wildcard variant, then a second client on each | One key for two paths opens the class; two keys closes it | - |
| A host behind a CDN whose origin builds absolute URLs | `CACHE-5`; a class-axis row for it is requested (`C63`) and this row does not depend on it | One canary on `X-Forwarded-Host`, then the same path from a second client with the header absent | The canary inside the second client's stored copy opens the class; its absence, or a response the edge marks `private`, closes it | - |

## 5. What this file does not hold

- **Two of four rows measured, both negatives.** superdrug, 2026-12-07: a signed-in customer's
  own points route answered 200 with a per-user body carrying `cache-control: public, max-age=3600`, and the same URL with no
  credentials answered 401 with no `Age` and no `HIT`, so no stored copy reached a second client. The header is a
  misconfiguration on record, not a finding. aswatson, 2026-12-07: the cache-key arm on `media.superdrug.com` answered four
  byte-identical bodies when only `Accept-Language` or `X-Anonymous-Consents` changed, with `Vary: Accept-Encoding` and no other
  key and no cache-state header on any arm, so the change was keyed and that route closes; it rests on body equality plus
  `Vary` and not on an observed HIT. The other two rows are unmeasured: the delimiter row needs the authenticated page
  with `;x.css` appended, and the forward-host row depends on a class-axis row that is requested and not yet written.
- **No web-cache-deception aggregate for the delimiter variants.** The register has one class page (`X69`) and no page
  broken out by delimiter, so this file does not claim one.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 4 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C9` - cache / edge - The cache key itself is the injection point
- `C10` - cache / edge - Cache deception by the delimiter set a scanner does not enumerate
- `C11` - cache / injection - A request header mirrored into a cacheable response
- `C63` - cache / edge - A header the cache does not key on is consumed by the origin to build the page

<!-- knowledge-class-axis:end -->
