# X128 - app.savers.co.uk against the Superdrug inventory: one build or two
run 2026-12-10 by the savers-app lane, our own measurement, not a public source

The row this capture serves is `C71`, recon / build identity: whether a result measured on one host of a
product transfers to a second host of the same product. The record below is the attempt's own text, copied
verbatim from `programmes/superdrug/attempts/2026-12-10-savers-app-build-identity.md`; nothing here was
retyped or summarised.

## The measurement

Anonymous, no token, no cookies. `X-Intigriti-Username: 0xtefasoliman` on every request. One request at a time,
17-20 s apart.

| # | request | status | bytes | cache-control | body |
|---|---|---|---|---|---|
| 1 | `GET /api/v2/api-docs` | 200 | 1,186,239 | - | `openapi 3.0.1`, `info.version "2.0"`, **351 paths / 413 operations**, 108 tags |
| 2 | same, second fetch | 200 | 1,186,239 | - | identical md5 (`f6635c14...`) - the document is deterministic, so a byte count is a comparable value |
| 3 | `GET /api/v3/basesites` | 404 | 134 | - | `UnknownResourceError` "There is no resource for path /api/v3/basesites" - the **application** answering, not Tomcat |
| 4 | `GET /api/v2/basesites` | 200 | 210 | - | both base sites, `sd` and `sv` |
| 5 | `GET /api/v2/sd/users/current` | 401 | 123 | - | `InsufficientAuthenticationError` - **the Savers host serves the `sd` base site too** |
| 6 | `GET /api/v2/sd/products/868791` | 400 | 95 | - | `UnknownIdentifierError` "No product with code [868791] found" - the sd catalogue is a separate product set |
| 7 | `GET /api/v2/sv/products/868791` | 200 | 7,778 | `private, max-age=120` | product DTO |
| 8 | `GET /api/v2/sv/users/current` | 401 | 123 | `public, max-age=3600` | `InsufficientAuthenticationError` |
| 9 | `GET /api/v2/sv/users/current/orders` | 401 | 123 | `public, max-age=3600` | same envelope |
| 10 | `GET /api/v2/sv/users/999999/orders` | 401 | 123 | `public, max-age=3600` | same envelope, byte-identical to row 9 |
| 11 | `GET /api/v2/sv/users/0xtefasoliman%40intigriti.me/orders` | 401 | 123 | `public, max-age=3600` | same envelope, byte-identical |
| 12 | `GET /api/v2/sv/users/anonymous/orders` | 401 | 74 | **`no-cache`** | `AuthorizationDeniedError` "Access Denied" - the `anonymous` literal is the only `{userId}` alias that reaches a different filter |

Rows 9-11 are the discriminator this attempt was built to take, and they are flat: `current`, a numeric id and an
email-shaped id are **byte-identical** at 123 bytes with the same header. The path variable is not read before
authentication on this host, which is what "personal reads take no variables" looks like from outside. Row 12
differs only because `anonymous` is a mapping the security chain handles separately, and that difference is a
filter selection, not an identity decision - the same instability `05-lanes/savers-negative-ledger.md` #4 records.

## Verdict

**Same build at the API layer. The "Savers is an older build" premise is not supported.**

- Route inventory: the live `app.savers.co.uk` spec is **413 operations on 351 paths**; the record's Superdrug
  inventory (`occ-api-inventory-2026-12-07.tsv`) is **413 operations on 351 paths**; the set difference is **zero in
  both directions**.
- `/api/v3` answers the same application-level `UnknownResourceError` on this host as the Superdrug app lane
  established on theirs.
- The three renderers match: 9-byte `Not found` catch-all, the OCC JSON envelope on `/api/*`, Tomcat's own HTML 404.
- The one behaviour the record already holds for Superdrug - `users/current/orders` answering `401` with
  `cache-control: public, max-age=3600` (row 3's Result cell) - is reproduced here byte for byte (row 9).

## Differences found, each its own cell

| # | Difference | Status |
|---|---|---|
| D1 | `api-docs` `servers[0].url` names **`sv-app-cdn.cmb8j9fjhz-emea5aswa1-p1-public.model-t.cc.commerce.ondemand.com`**. The Superdrug token's `iss` names its sibling `app-cdn.cmb8j9fjhz-...` (`SYSTEM-MAP.md` I7). So the two brands are two CDN front doors on one CCv2 subscription, and the Savers one is published by the application itself | **not a finding, and not requestable without a scope decision**: the host is not under `*.savers.co.uk` or `*.superdrug.com`, so it is outside the 28 published rows. This is the hostname dimension `SESSIONS/2026-12-07/OCC-ATTACK-PLAN` E1 wanted; it needs the owner's scope call before anyone requests it |
| D2 | The programme's attribution UA is edge-refused (T1) | transport fact, recorded; it constrains every lane working this host from a shell |
| D3 | Protected paths are volume-throttled (T2) | transport fact, recorded |
| D4 | `app.savers.co.uk` serves **both** base sites (`/api/v2/sd/...` 401, `/api/v2/sv/...` 401) on one host | matches the "same application, second name" shape already recorded for `media.superdrug.com`; no new defect, and the baseSite cart class is closed |
| D5 | The record contradicts itself on whether `api-docs` answers on `app.superdrug.com`: `07-dossier/hosts.md` says "no ... api-docs route answers", `04-reports/loyalty-card-lane-2026-12-05.md` says it was read there at 1,186,212 B | record defect for the host-list owner; not resolved by guess |
