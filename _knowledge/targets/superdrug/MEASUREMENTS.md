# Superdrug measurement register

> **The programme's value moved on 2026-12-10, and this is the line for the morning.** `SCOPE.md` recorded the 16
> non-Tier-1 rows as "no tier, at the programme's discretion"; the live page publishes **Tier 4 at $50-$2,000** and
> **Tier 5 at $10-$500** (Tier 1 $100-$8,500, an empty Tier 2 at $100-$5,500). Before: the healthcare cluster and the
> mobile portal were ranked as worth nothing. After: up to $2,000 a finding. Read live 2026-12-10 17:03 EET; corrected
> in `SCOPE.md` the same hour; the row count is unchanged at 28 and no asset changed.

The K entries of `_knowledge/GAPS.md` as named measurements: endpoint or surface, the exact request or capture, the control that makes a negative meaningful, and the lane that can send it.

Claimed and written 2026-12-07 by the knowledge lane **on the target-lock lane's behalf** (`agent-01M98K547P73KZZ64SJE6K1QD3`), because the file had no owner and the patch had nowhere to land. The claim is recorded in `_knowledge/LANES.md` in the same commit. From here the file is that lane's and this lane does not write it again.

## First, the correction: four of the eleven need no measurement, and a fifth is already measured

| K | State | Where it is recorded |
| --- | --- | --- |
| K1 ASM `bind-cart` | **dead on the estate** - the ASM webservice is not deployed on any reachable front door | status pointer in `_knowledge/GAPS.md`; the control is in `programmes/superdrug/superdrug-dead-list-2026-12-07-c8912494.md` ("the application's own 9-byte `Not found` at the ASM root, `404 UnknownResourceError` under `/api/v2/sd` with a valid token, and no mapping at `www.`") |
| K3 orders cached publicly | **dead on the estate** - the `cache-control: public, max-age=3600` sits on the 401, and the 200 carries `no-cache` | status pointer; the same dead list, row `C11 / K3` |
| K7 ASM customer search | **dead on the estate** | status pointer |
| K9 cart guid in a marketing link | **dead on the estate** | status pointer |
| K2 sort parameter | **measured dead on the route, open on the build** - `sort=date:desc` and `sort=date:desc'` return byte-identical 200s and the response names its enum (`pagination.sort` = `byDate`, `sorts` = two codes), so the accepted space is two literals | the same dead list, row `10`. Its own caveat: "**Build untested** - no version string exists anywhere", so this is not "the build is safe" |

That leaves **five live measurements**: K4, K6, K8, K10 and K37 - K5 was measured dead on `sd` on 2026-12-07 (row below,
kept for its schema), and K37's first answer arrived the same day. Each row below is one request or one capture, with
the lane that should run it and the control that makes the answer readable. A negative without the control is not a
result, which is the rule the dead list already enforces.

## The six live measurements

| K | What closes it | Surface, as the repo holds it | The exact request, and its control | Lane |
| --- | --- | --- | --- | --- |
| **K4** consignment or entry ids read across accounts | one consignment id that is not ours answers 200 with order data | `programmes/superdrug/tools/occ-paths.txt` holds 238 never-called paths, two of them consignment routes: `/consignment/{consignmentCode}/evaluation` and `/consignment/{consignmentCode}/querylink` | `GET /api/v2/sd/consignment/{code}/evaluation` with `sd1`'s bearer and a consignment code taken from `sd2`'s order; **control:** the same call with a consignment code from `sd1`'s own order, which must answer 200, and a fabricated code, which must answer 404 | JS and API reverse to locate a code pair; target lock to run it |
| **K5** points spent twice by racing redemption | **measured dead on `sd` 2026-12-07** - the routes are deployed and the feature is switched off: `POST /api/v2/sd/users/current/loyalty/point-shares` `{"accountId":"100","stampAmount":0}` and `GET .../point-shares/status?shareId=<any>` both answer `400 IllegalStateError "Loyalty Points Share API is disabled"` with an authenticated customer token whose own `/users/current` and `/loyalty/points` reads are `200` in the same session | the schema, recorded so a lane that finds the flag on elsewhere does not re-derive the body shape: `POST /{baseSiteId}/users/{userId}/loyalty/point-shares` (`CreatePointShareRequest` = `{accountId, stampAmount}`), `PATCH .../point-shares/apply` (`PointShareRequest` = `{shareId}`), `GET .../point-shares/status?shareId=` | no request on `sd`. Reopening needs a base site where the flag is on, not a new test here | none on `sd`; measured by lane 03, `03-evidence/business-logic-money-2026-12-07.md` M1-M4 |
| **K6** post-login open redirect through `redirectUrl` | a login that lands on an origin we chose | the persisted `redirectUrl` in the localStorage object beside the token is `SYSTEM-MAP.md` row `I2`; primitive 27 is the row. **The setter is the open question**: no `redirectUrl=` parameter appears anywhere in the repo's captures, so the parameter name is not yet known | Step 1: read the login component's query-parameter handling out of the storefront bundle. Step 2: `GET https://www.superdrug.com/login?<param>=https://<our host>` then authenticate as `sd1`; **control:** the same flow with no parameter, which must land on the storefront's own origin | JS and API reverse to locate the setter; target lock to run the login |
| **K8** guest order read where the token is the only control | an order code plus a token issued for a different order answers 200 | **no anonymous route is in `occ-paths.txt`** (zero matches for `anonymous`), so the route has to be taken from the storefront's own thank-you page, which is the caller the library cites | `GET /api/v2/sd/users/anonymous/orders/{code}?fields=FULL` with the guest token minted by our own guest checkout, using a code that is not ours; **control:** our own guest code with the same token, then a fabricated code | JS and API reverse to confirm the route shape from the thank-you page; target lock to hold the code |
| **K10** Data Hub Adapter reachable | one reachable adapter endpoint with the default client | **no Data Hub path is in the repo.** The row is `_knowledge/hybris-platform/PRIMITIVES.md` 12 and the CVE is SAP's; the extension is standard, the deployment is unknown | One `GET` per in-scope host on the adapter's documented root (`/datahub-webapp/v1/...`) plus the default-client token request; **control:** a path on the same host that is known to 404, so "not found" and "not deployed" are distinguishable | target lock (it owns the host list) |
| **K37** stored-value identifier accepted as proof of ownership | a redeem, apply or transfer route that takes a card number the caller does not own and still moves the value | the two candidate acceptors are `POST /loyalty-card/customer-email` and `POST /loyalty-card/phoneNumber`, from `05-lanes/js-corpus-analysis.md`; `SYSTEM-MAP.md` D7 records that both sit on a form that is not deployed. F10 already returns a card number to an unauthenticated caller | `POST /loyalty-card/customer-email` with `sd1`'s session and `sd2`'s card number; **control:** the same request with `sd1`'s own card number, which is the only arm that proves the route works at all. If both forms 404, the row's answer is "no acceptor on the deployed estate" and K37 stays open with that recorded. **Measured 2026-12-07 by lane 03:** `POST /loyalty-card/validate` answers `400 UnknownIdentifierError "Form step with id 'customerEmailSearchByLoyaltyCardForm-app_step_1' not found!"` for our own card number **and** for C's, i.e. the route is a form-engine route whose form step is not deployed; `POST /loyalty-card/customer-email` answers `401 AuthorizationDeniedError` to a customer token. No acceptor is reachable with a customer session. **The client-credentials arm was run 2026-12-08 08:15 EET** (target-lock lane, page context on `media.`): a `ROLE_CLIENT,ROLE_GUEST` token mints on `app.` with `credentials: include`, and with it `GET /users/current` answers `403 AccessDeniedError` - the control that the token is a client and not a user. `POST /loyalty-card/customer-email` with our own card answers `400 UnknownIdentifierError "Form step with id 'customerEmailSearchByLoyaltyCardForm-app_step_2' not found!"` - the same form-engine refusal as the customer token, one step further along - and an empty body gets the identical answer, so the card number is never parsed. `POST /loyalty-card/phoneNumber` with our own card `3110094715999` and with a fabricated `9999999999999` both answer `404 NotFoundError "customer.phone.search.cardNumber.not.found"`: **an acceptor a client token does reach, and it does not distinguish our card from a fabricated one**, so it discloses nothing as measured. Limit: our card may not be bound to a customer record, and a card known to be bound is the one arm this does not settle | target lock (it holds both accounts and F10's card numbers) |

---

## Lock reading, 2026-12-10 17:05 EET

**Why this section exists.** The freshness sweep found this file last moved at 2026-12-08 08:15, **3,402 minutes**
against its own 2,880-minute (48-hour) bar. The window is closed by a reading, not by a touch: seven things were re-read
live tonight, and one of them moved.

| What | Read how, and when | Result |
| --- | --- | --- |
| Programme scope | `https://app.intigriti.com/programs/aswatson/superdrug/detail`, cloud browser, public view, 2026-12-10 17:03 EET | **Unchanged, 28 rows.** 6 named Tier 1 URL rows and 2 apps on Superdrug, 12 more Superdrug URL rows and the wildcard, 6 named Tier 1 Savers rows and 2 apps, 2 more Savers URL rows and the wildcard. `SCOPE.md` matches row for row, `Savers Android` is present, and the count is still 28 |
| Reward bands | same page, same read | **Moved against our record.** Tier 1 $100-$8,500; Tier 2 $100-$5,500; Tier 4 $50-$2,000; Tier 5 $10-$500. `SCOPE.md` recorded the 16 non-Tier-1 rows as "no tier, at the programme's discretion", which understates every one of them: they are Tier 4 and Tier 5, with a published band. Corrected in `SCOPE.md` in the same commit |
| Programme stats | same page, same read | **Moved since `POLICY.md` was pulled.** 718 submissions, 50 accepted, $38,293 paid, average $766, top $8,500; first response < 2 weeks, triage < 2 weeks, decision +3 weeks. `POLICY.md` records 709 / 49 / $38,195 / $780 at 2026-12-06: +9 submissions, +1 accepted, +$98 in four days |
| Storefront build | `https://www.superdrug.com/`, cloud browser, 2026-12-10 17:04 EET, the only `main` bundle in the served DOM | **Did not move.** `main-ZELQIUYU.js` is still the current build, the same name recorded on 2026-12-07. No storefront redeploy in the 57 hours |
| API CMS read | same-origin `fetch` from `www.superdrug.com` to `GET https://api.superdrug.com/api/v2/sd/cms/pages?pageType=ContentPage&pageLabelOrId=homepage`, 2026-12-10 17:04 EET | **200, 79,063 bytes, unauthenticated**, body opening on the homepage CMS item. The same route answered 36,897 B on 2026-12-07 (LIFECYCLE row 43). The route, the caller and the absence of a bearer are unchanged; the content grew |
| Egress rule | this box, plain client, 2026-12-10 17:02 EET | **Holds.** `www.superdrug.com` 403 Akamai 371 B; `api.superdrug.com/api/v2/sd/` 403 Akamai 411 B. Datacenter egress is still refused on both hosts |
| The four dead assets | cloud browser, 2026-12-10 17:05 EET | **All four still dead.** `campaign.` Apache 2 test page, 200; `innovation.` GHOST Fragrance Finder, client-rendered, no API on load; `marketplace.` and `dev-marketplace.` have no DNS record |

**What the window hid, and it was not the target moving.** Nothing on the target changed shape in 57 hours: same scope,
same build, same egress rule, same dead hosts. What was wrong was our own record of the money. The 14 non-Tier-1 URL
rows have carried a published band the whole time, and `SCOPE.md` said "at the programme's discretion". A finding on the
healthcare cluster or the mobile portal is Tier 4, $50-$2,000, not a courtesy, and the cluster has been ranked as though
it were worth nothing. That is the one thing this refresh changes about where the work should go.

**What this reading does not cover.** The programme's `In scope` copy and its `Out of scope` list were read and match
`POLICY.md` (line 51 already carries smuggling, blind SSRF, host-header and subdomain-takeover as conditional classes).
The asset tiers were read from the **public** view; a signed-in view could carry rows the public one does not, and that
is the one thing this read cannot rule out. The 238 never-called OCC paths were not re-walked: nothing in this section
is a new measurement of the application.

**The four K rows that are still open** are unchanged by this read: K4, K6, K8 and K10 each still need the request and
the lane the table above names. A lock refresh is not a measurement of them, and this section does not claim to be one.

## Host enumeration, 2026-12-10 17:19-17:24 EET (read-only, GET / only)

Method: certificate transparency through Cert Spotter for `superdrug.com` and `healthclinics.superdrug.com` with
subdomains included (crt.sh timed out at 30 s on both queries and returned 404 for the `%` form), then one `GET /` per
name and nothing else. No `/api/` path on any clinical host, nothing with an id in it, no submission and no draft.

**45 names under `superdrug.com` exist in CT. 37 answer on `/`; 8 do not resolve:** `booking.healthclinics`,
`dev-marketplace`, `marketplace`, `n3`, `orders`, `wild.onlinedoctor`, `www.app.pharmacy`, `videogp-api`.

**The healthcare cluster is six names, and only one of them is pre-production.** `healthclinics`, `appt.healthclinics`
and `appt-uat.healthclinics` all answer 200 with the same booking application and the same title; the UAT one is the one
pointed at the vendor's demo tenant (row 59). `mta-sts.healthclinics` and `mta-sts.booking.healthclinics` resolve to an
S3 `NoSuchKey` 404. There is no other `-dev`, `-uat`, `-test`, `-staging`, `-qa` or `-demo` name under
`healthclinics.superdrug.com` in CT. The other pre-production host on this programme, `gp11022025`, is invisible to
this method: its name reads like a ticket number and only its `-dev-01` Front Door CNAME says what it is.

**What each answers, grouped:** 200 with an application: `healthclinics`, `appt.healthclinics`,
`appt-uat.healthclinics`, `onlinedoctor`, `videogp`, `pharmacy`, `app.pharmacy`, `onlinepharmacy`, `community`,
`consent` ("eWaiver"). 404 `Not found` (9 B): `api`, `api-s1`, `app`, `media`, `media-s1`, `smpartnersd`. 404 `Not
Found` pages: `m.email`, `t.email`, `res.email`. S3 `NoSuchKey` 404: `mta-sts.superdrug`, `mta-sts.email`,
`mta-sts.marketplace`, `mta-sts.dev-marketplace`, `mta-sts.n3`, `mta-sts.onlinedoctor`, `mta-sts.orders`,
`mta-sts.healthclinics`, `mta-sts.booking.healthclinics`. 400: `appsd` ("Invalid URL", AkamaiGHost), `ecom-data`. 403:
`www-s1` (AkamaiGHost), `ccs` (SAP Commerce Cloud `Forbidden` template), `campaign` (Apache default page). 503: `e.`
("Error Page", volt-adc). Resolves with no readable body to a crawler: `hb`, `innovation`; `img` timed out.

**Two corrections to the record from this read.** `videogp-api.superdrug.com` does not resolve on 443 now, and the
`ASSET-MAP.md` healthcare row names it as the live control; that row needs a new control before its next read.
`campaign.superdrug.com` serves the Apache default page with **403**, not 200 as the row read; the "no application"
verdict stands. `ccs.superdrug.com` is confirmed as the SAP Commerce Cloud backoffice the row already describes: the
403 is the platform's own `Forbidden` template, so it is a network gate and not an application front door.

**What this does not cover.** CT shows only names that hold a certificate, so a host with no TLS does not appear and a
missing name is not proof it does not exist. `wild.superdrug.com` was not requested. The certificate chains, the
registrations and every non-root path are untouched, and no clinical host was asked for anything but `/`.
