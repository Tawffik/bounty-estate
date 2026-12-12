run 2026-12-09 by the web lane, our own measurement, not a public source

The run record committed at `programmes/superdrug/03-evidence/XSS-BLOCKA-2026-12-09.md`, copied verbatim below
including its own provenance block, so the map row and the primitive statement the lane wrote travel with the
evidence. Transport was T1 throughout: a tab on `https://www.superdrug.com/`, then a same-origin fetch with
`credentials:"include"`; the User-Agent could not be set and every row carries that gap.

```
# XSS Block A, run 2026-12-09 02:14-02:16 EET

Transport on every row: **T1** - a tab on `https://www.superdrug.com/`, then a same-origin `fetch(credentials:"include")`
from that page. `X-Intigriti-Username` is not needed on the storefront routes and was not sent. **User-Agent not set:
no page context can set it.** Attribution is by origin and account, and every row carries that gap.
Pacing: standing rate from `LIFECYCLE.md` section 0, 4 seconds between requests. Session: the config-c browser, signed in
as the Superdrug test account. Sign-in was at 01:5x EET, so these rows are inside the ~30 minute window the record says
to distrust for identity rows; the identity control below is what makes them usable, not the timing.

Method: one background page job per batch. Each URL is fetched, the response is parsed with `DOMParser`, and the readings
are taken on the parsed document, not on a regex over the bytes: `doc.title`, `link[rel=canonical]` and its full
attribute list, whether `#spartacus-app-state` contains the marker, whether `#json-ld` contains the marker.

## Control (fires)

`/search?query=zqx9ctl` - 200, 1,849,717 bytes, title `zqx9ctl | Superdrug`, marker in `#json-ld` **and** in
`#spartacus-app-state`. The search term reaches both carriers on this route.

## X6 - the other search parameters

| request | status | bytes | title | marker in state | marker in json-ld | reading |
|---|---|---|---|---|---|---|
| `/search?query=zqx9ctl&sort=zqx9ctl` | 200 | 1,849,717 | `zqx9ctl \| Superdrug` | yes | yes | **dead**: byte-identical to the control, the parameter is ignored |
| `/search?query=zqx9ctl&text=zqx9ctl` | 200 | 1,849,717 | `zqx9ctl \| Superdrug` | yes | yes | **dead**: byte-identical to the control |
| `/search?query=zqx9ctl&searchTerm=zqx9ctl` | 200 | 1,849,717 | `zqx9ctl \| Superdrug` | yes | yes | **dead**: byte-identical to the control |
| `/search?query=zqx9ctl&currentPage=zqx9ctl` | 200 | 1,396,794 | `Superdrug` | no | yes | **accepted and acted on**: the page changes, the title loses the term, the state loses it; only json-ld keeps it |
| `/search?query=zqx9ctl&pageSize=zqx9ctl` | 200 | 1,396,793 | `Superdrug` | no | yes | **accepted and acted on**: same shape as currentPage |

Closed set, so this is a finished answer: `sort`, `text` and `searchTerm` are dead on this route with the control above.
`currentPage` and `pageSize` are read by the server and change the render. Neither carries the term into the state
object, so neither earns a payload row in the X1 shape; what they do earn is an inventory line: the search route takes
`query`, `currentPage` and `pageSize`, and ignores `sort`, `text` and `searchTerm`.

## X5 - the category route

| request | status | bytes | canonical href | canonical attrs | marker in state | marker in json-ld |
|---|---|---|---|---|---|---|
| `/fragrance/c/fragrance?query=zqx9ctl` | 200 | 1,876,548 | `https://www.superdrug.com/fragrance/c/fragrance` | `rel, href` | no | yes |
| `/fragrance/c/fragrance?query=zqx9%3Cimg%20src%3Dx%20onerror%3Dzqx9%3E` | 403 | 403 | - | - | - | - |

The category route shares the json-ld carrier and does **not** put the term into the state object, so the sibling sweep
is one carrier narrower than `/search`. The canonical on this route drops the query entirely, which means the attribute
breakout in X4 has no query-derived input here. The payload row is `UNMEASURED(edge)`: 403 Akamai "Access Denied", 403
bytes, the same edge refusal the X1 payload drew on the search route.

## X4 - the 404 path into the canonical link

| request | status | bytes | canonical href | canonical attrs | marker in state |
|---|---|---|---|---|---|
| `/zqx9ctl404` (control) | 404 | 1,406,281 | `https://www.superdrug.com/zqx9ctl404` | `rel, href` | yes |
| `/zqx9&#34;%20onmouseover%3Dzqx9a%20x%3D&#34;` | 404 | 1,406,273 | `https://www.superdrug.com/zqx9&` | `rel, href` | no |
| `/zqx9%26%2334%3B%20onmouseover%3Dzqx9a%20x%3D%26%2334%3B` | 403 | 464 | - | - | - |

Control fires: the arbitrary path is reflected into the canonical `href` and into the state JSON, and the canonical
element carries only the two attributes the template writes.

Row 2 is **a wrong request, not a negative**. The literal `&` in the path acted as a query separator at the edge, so the
server saw `/zqx9` plus a query string and the canonical came back as `https://www.superdrug.com/zqx9&`. The entity was
never in the path, so nothing about entity handling was measured.

Row 3 is the shape that would measure it, fully encoded, and the edge refused it: 403, 464 bytes, `Access Denied`.
`UNMEASURED(edge)`.

## What this block establishes, and what it does not

- Established: the search route's accepted parameter set, the category route's carrier set, and the 404 template's
  canonical reflection with a clean control. Those are S3 rows on `www`, three routes with their inputs and outputs.
- Established: the edge refuses the fully-encoded entity and angle-bracket payloads on both routes that were tried, and
  it does not refuse the same parameter carrying plain text. The refusal is payload-shaped, not parameter-shaped.
- Not established: whether any carrier is exploitable. Every payload row in this block is `UNMEASURED(edge)`.
- The strip behaviour (`<`/`>`) is X3 and was not run in this batch.

## Binding

`map_row: D20`; `primitive: NONE` - no XSS row exists on the class axis, so these rows are inventory, and the binder
refuses them as findings. Stated plainly so nobody reads this file as a report candidate.

## X3 - the strip variants (run 02:17 EET, same transport, 4 seconds apart)

Control first: `query=zqx9ctl` gives `"freeTextSearch":"zqx9ctl"` and **zero `<b>` elements on the site's own markup**,
so `bCount` is not a usable signal on this route and the state value is the read-back that counts.

| # | `query` sent | status | bytes | `freeTextSearch` in state | reading |
|---|---|---|---|---|---|
| ctl | `zqx9ctl` | 200 | 1,849,717 | `zqx9ctl` | control fires |
| 3a | `zqx9&#60;b&#62;m4&#60;/b&#62;` | 200 | 1,407,508 | `zqx9` | **wrong request**: the literal `&` split the query at the edge, the server saw `query=zqx9` only. Nothing about entity handling was measured |
| 3b | `zqx9%253Cb%253Em4` | 200 | 1,553,544 | `zqx9%3Cb%3Em4` | **dead**: one decode happened (`%253C` -> `%3C`) and the value stayed percent-encoded text; no `<` reached the sink |
| 3c | `zqx9%EF%BC%9Cb%EF%BC%9Em4` | 200 | 1,484,165 | `zqx9＜b＞m4` | **dead**: fullwidth brackets preserved as fullwidth, no normalisation downstream |
| 3d | `zqx9%00%3Cb%3Em4` | 200 | 1,466,762 | `zqx9m4` | **dead**: null byte and both brackets removed - the strip works and the null does not defeat it |
| 3e | `zqx9%0a%3Cb%3Em4` | 200 | 1,453,084 | `zqx9\nm4` | **dead**: the newline survived, both brackets removed - the strip is not line-anchored and does not need to be |
| 3f | `zqx9%3Cimg%20src%3Dx%20onerror%3Dzqx9x%3E` | 403 | 380 | - | `UNMEASURED(edge)`, payload-shaped refusal |

Four variants are closed negatives with the control above them: double-encoding, fullwidth, null byte and newline all
fail to get a bracket to the sink. 3a is a wrong request and is recorded as one. 3f is the edge refusing the shape.

The strip is character-level removal, and it holds under all four evasions tried. What that does **not** say is that the
output is encoded anywhere else; it says this route removes `<` and `>` before the value reaches `freeTextSearch`.

## U1, the upload row - blocked before the request, and why

The host answers: a tab on `https://app.pharmacy.superdrug.com/account` loads the application, title `Superdrug Pharmacy
| NHS Prescriptions & Pharmacy Services`, no Cloudflare interstitial, so the dossier's interstitial note does not
reproduce from this browser config tonight.
The session is the blocker. `localStorage` on that host holds exactly one key, `deviceId`, and no `access_token`, so the
browser is **not signed in to the pharmacy application** - the storefront account used for the www and api rows is a
different product and does not carry across. U1's control request needs `Token: <jwt>`, so firing it now would measure a
401 and tell us nothing about the file receiver. No upload request was made.
```
