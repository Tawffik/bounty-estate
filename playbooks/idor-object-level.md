---
name: idor-object-level
description: Use when a route carries an identifier you can change - /users/{id}/..., /orders/{code}, /addresses/{14-digit} - and you need the object-level authorization test rather than a description of it. This file routes to the estate's runnable IDOR blocks and adds the ten routes this programme has already mapped.
triggers: [idor, bola, object id, userId, guid, cross-account, sequential id, address id, cart code]
class: [axis gap: auth and authz; C34, C41, C52]
owner: AT-06 class knowledge
used-by: api, savers-api, web-front
feeds: [_knowledge/classes/knowledge/IDOR-ADMIN.md, _shared/EVIDENCE-STANDARD.md, playbooks/edge-vs-app.md, playbooks/CASE-LEDGER.md]
fed_by: [_knowledge/classes/MAP-superdrug.md section 1, playbooks/api-contract-first.md]
---

# idor-object-level

**A write-shaped row is never probed with a JSON object body.** No object body goes to any path whose schema you have not read. Where a body is genuinely needed, the parse-error probe - the single byte `{` or `"` - is the only safe shape, because the parser rejects it before any handler sees a field, so a malformed body cannot create an object. A 2xx to a parse-error probe is a finding in itself: something other than the parser answered. And nothing that writes goes out without a named authorization, a read-back and a cleanup plan. The procedure is in `playbooks/anonymous-path-walk.md`, Step 6; this line is the rule, that file is the method, and only one of them carries the procedure so the two cannot drift.
**This is a routing line, not a rewrite.** The runnable blocks already exist in
`_knowledge/classes/knowledge/IDOR-ADMIN.md` section 7 - ten entries, every one carrying `TEST`, `INPUT`, `SIGNAL`,
`CONFIRMED BY` and `LINK`. This file does three things those blocks cannot do for themselves: it names which of the ten
mapped routes to run first and why, it puts the estate's measured control shape beside the test, and it names the false
positives that have actually cost this programme time.

## WHEN TO USE

- A path segment or body field is an identifier you can change: `/users/{id}/addresses`, `/users/{id}/paymentdetails`,
  `/carts/{guid}`, `/orders/{code}`, `/addresses/{30207104483351}`.
- A list route returns objects the caller owns, and a detail route returns one of them by id.
- The API contract you just inventoried has id-bearing operations (the contract is the fastest way to find them).
- The route uses `users/current` somewhere and a numeric id somewhere else in the same family. That alias is the thing to
  test: it hides whether the numeric id in the path is checked at all.

## THE PRIMITIVE

Object-level authorization means the check names the object's owner. The failure is a check that names something else:
that the caller is logged in, that the caller's own id matches the id in the path, or that the caller belongs to the
container the object is listed under. Those three checks all pass for a request that carries somebody else's object id
through a route the caller is allowed to call.

On an OCC-shaped API the distinction is sharper than on most estates, because the same object is reachable by several
identifiers: an address by a 14-digit numeric id, a cart by a `guid` and by a numeric `code`, an order by `code` and by
`guid`. A check on one identifier is not a check on the others, and the estate has measured both halves: a cross-user read
answers `403` with `AccessDeniedError`, and an unknown path answers `400` with `UnknownResourceError` naming the path
[I, `programmes/superdrug/SYSTEM-MAP.md` sections 1 and 3].

The class-axis rows this builds on are the ones that name an identifier class - `C34` (stored-value objects by an
incremental id), `C41` (a stored-value identifier treated as proof of ownership), `C52` (a conversation authorized by its
identifier). There is no generic object-level row in the axis; that is a gap in the library, not a decision, and it is
recorded as one rather than papered over with the nearest row.

## THE REAL CASE

**GHSA-ffr5-g3qg-gp4f, alf.io below 2.0-M4-2402, CWE-612, CVSS 8.8**: an organization owner can read another organization
owner's API key and user list through `GET /admin/api/users/<user_id>`, because the route exposes the details of whatever
user id is supplied. The API key is stored as the user's username, so the disclosure is the credential itself. The advisory
carries both requests and both responses, the owner's own and the other owner's, which is the shape THE TEST below asks
for. Published by the maintainer. Read at https://github.com/alfio-event/alf.io/security/advisories/GHSA-ffr5-g3qg-gp4f

**CVE-2024-50633, Indico 3.2.9 to before 3.3.3, CVSS 6.9**: a broken object level authorization vulnerability lets an
attacker access sensitive information by sending a crafted POST to `/api/principals`. Read at
https://github.com/advisories/GHSA-3wg7-r7q5-r2jf

Both cases are decided by the same two facts, and they are the two facts this file's method records: which identifier the
route takes (a user id, a principal id), and whether the response body, not the status, came back carrying another
principal's data. The alf.io case is the better model because the record shows the owner's own request beside the
attacker's, which is the control the method below puts in step 1.

## THE TEST

**Part 1, classify the route before you test it.** Two questions, asked of a request that should be refused, before any
identifier of yours goes near the route.

1. Which mechanism is in front of it? Send a request that must be refused and read the body, not the status. A bespoke
   sentence (`400 Only owner has access to private wishlist`) means a controller with a hand-written check. An identical
   generic body means a platform filter, and the same body across five families is one filter rather than five findings:
   the 37-row object-level pass measured five families answering an identical 70-byte 403 [I, `programmes/superdrug/attempts/2026-12-10-object-level-uid-arms-sd3-sd4.md`], and the ranking by
   refusal shape is [I, `programmes/superdrug/attempts/2026-12-10-33-rank-the-object-keyed-routes-by-refusal-shape.md`].
2. Then ask the question that decides where the slot goes: does the refusal happen before the object is resolved, or after
   it? A hand-written check is not by itself the bug signal. The consent write path was ordered correctly, with the
   refusal at user resolution before the object is looked up, and a user key that never existed answered the identical 70
   bytes [I, `programmes/superdrug/attempts/2026-12-10-34-the-consent-write-path-and-the-three-front-doors.md`]. The routes worth the slot are the ones whose refusal comes after the object has been resolved, because
   that is the ordering in which the object can be the wrong one.

**Part 1a, which gate refused.** The ordering question answers one thing only: whether the object had been resolved when the refusal arrived. It does not separate the permission gate from the tenant check, and a reader who takes "refused before resolution" as proof that the permission gate fired will file a duplicate. Four sources, four signatures, and in every row the arm is the part that settles anything. The signature tells you which row you are in; only the arm proves it.

| Source | What the refusal leaves in the response | The arm that separates it |
| --- | --- | --- |
| **Route not served.** The route is not offered to this principal at all. | The client's own not-found ("there's no page at this address"), or a 404 where a sibling route on the same host answers a permission page to the same principal. Nothing names a permission, because no check ran. | **Vary the caller on a route you know exists.** One identity that is served the route and returns 200 proves the route is there; the not-found from the other identity is then about the route being hidden, not about the object. `playbooks/api-contract-first.md` owns the reading and `programmes/shopify/ANOMALIES.md` A3 is the measured pair: `/settings/users` answers "no page" where `/settings/general` answers "you need permission", same identity, same session, 2026-12-08. |
| **Permission gate.** The caller's role does not include the operation. | The application's own wording naming a permission or a role, in the page or in the error message. The same body for an object that exists and for one that does not, because no object was looked up. | **Vary the caller, hold the object.** Two identities in the same organisation differing only in permission, same operation, same object, same minute. One passes and one is refused: that is the permission gate and nothing else. On the Shopify admin this pair is recorded and unrun (below). |
| **Tenant or object check.** The caller may perform the operation but not on this object. | A refusal that arrives after the object was resolved: a named refusal (`400 Only owner has access to private wishlist`), a 403 carrying the application's own body, or a 200 whose payload omits the object. | **Vary the object, hold the caller.** Your own identifier as the control and the foreign identifier in the same position, same headers, same body shape, same minute. Part 2 below is the procedure. |
| **Field resolver.** One field of one document refuses while the rest of the document answers. | HTTP 200 with `errors[]`, `path` naming the field, `extensions.code: UNAUTHORIZED`, that field null, and the sibling fields populated. | **Same document, own-tenant value.** A clean 200 with no `errors` entry. Null without an `errors` entry is an absence, not a refusal; `playbooks/graphql.md` owns the reading. |

**The arm most lanes never run, and ours did not.** A permission refusal from a full-permission session and a tenant refusal from a foreign object are identical in the body, and the ordering test cannot separate them, because a permission gate can sit after resolution. Only the caller arm rules the permission gate in or out, and it needs two identities in the same organisation differing only in permission. Where that pair does not exist, write the arm down as unavailable on this surface, in the row itself, rather than leaving the next reader to assume it was run. The honest line is "object arm run, resolver arm run, permission arm unavailable: no second identity in this organisation", and every row that rests on the other two carries that gap in the same sentence.

**On the Shopify admin the pair exists, is buildable, and has not been run.** The staff identity the record called zero-permission is not zero-permission: its admin permission arrays are empty, but its role is a limited Point of Sale role carrying an ordinary permission set, scoped per channel rather than absent. So the pair in that organisation is a full store administrator and a POS-limited staff member, which is the caller arm, and it is buildable rather than blocked. What the first call establishes, before any object arm, is whether a POS-scoped role reaches the admin surface at all. A role that never reaches it makes the arm unavailable, not negative, and that distinction belongs in the row rather than in the lane's memory. [I, `programmes/shopify/SYSTEM-MAP.md` I1 and the store's own user list, read 2026-12-10]

**The worked example, and the error it caught.** `SellerHealthOverview` at `GET /api/operations/2797f1c6.../SellerHealthOverview/organizations/0xtefa-h1-test/102756155674`, tenant carried in the variable `shopifyShopId`. The probe replaced that variable with `gid://organization/ShopifyShop/999999999999` and got HTTP 200 carrying `Access denied for Query.sellerHealth` with `path:["sellerHealth"]` and `UNAUTHORIZED`. The control restored the real GID on the identical path and got `{"data":{"sellerHealth":null}}` with no error. That pair measures the resolver arm and only the resolver arm: the identifier it varied was never issued, so what it exercised was existence, and a resolver refuses an entity it cannot resolve for the same reason it refuses another tenant's. The same probe shape was then repeated across five rows of the same operation family and each was recorded as closed. It closed existence five times. The object arm on that row is the same request with a second shop we own in the variable; the permission arm is the identity above. [I, `programmes/shopify/notes/2026-12-09-admin-persisted-operations.md`, 2026-12-09]

**Before the table applies at all.** A refusal that is not the application's is not one of the four: an edge or CDN page, or a generic filter body identical across unrelated routes, is settled by `playbooks/edge-vs-app.md` first.


**Part 2, the method.** Four steps per route. It is the one reusable procedure that came out of the 2026-12-10 pass, and
it produced five own-200/foreign-403 pairs on one host and a closed row on a host that had no control [I, `programmes/superdrug/attempts/2026-12-10-32-push-the-method-at-the-user-key-family.md`].

1. Your own identifier as the control, in the position the route takes, in the same minute. A 200 on your own object proves
   the route works and gives you the body to compare against.
2. The foreign identifier in exactly the same position, same headers, same body shape. One thing changes, and it is the
   identifier.
3. Record the body, not the status. A refusal that names the object, a 200 with a redacted body, and a 200 with a full body
   are three different readings, and only the third is a finding.
4. Re-read the target afterwards from a route that lists your own objects. The object you asked for must not appear in it.

**Part 3, the route order and the cache.** The rest of this file's procedure, run on the routes that survived Part 1.

1. Load `_knowledge/classes/knowledge/IDOR-ADMIN.md` and read section 7. Run its blocks. This file does not restate them.
2. Pick the route from `_knowledge/classes/MAP-superdrug.md` section 1 in this order, and do not shop around:
   `addresses`, `paymentdetails`, `orders`, `carts`, `giftcards`, `offers`, `agreements`, `productinterests`,
   `purchasedproducts`, `notificationpreferences`. The order is id shape first, then sensitivity, then whether the caller
   can populate the object without a fixture.
3. Exclude the browser cache before you read any 200. A fresh lease, `cache: 'no-store'` on the fetch, and a
   cache-busting parameter on every arm. This estate has already filed and then reversed an IDOR because a 200 was the
   browser serving its own copy of an earlier response from the same profile, which it was entitled to do: the route
   answered `public, max-age=3600` [I, `programmes/superdrug/attempts/2026-12-10-31-the-wishlist-cache-header-and-the-cache-hit-that-looked-like-an-idor.md`].
4. Run the three-request shape inside one minute, from one session: the caller's own id, a neighbouring id (own id +/- 1
   where the id is numeric), and a nonexistent id. Record status, byte count, body shape and `cache-control` for all three.
5. Read back the caller's own list route and confirm the neighbouring id is not in it. Without that, a 200 on the
   neighbour is not yet evidence of anything.
6. If the neighbour answers 200 with an object whose own `id` field is outside the caller's list, re-run it once from a
   different client that has never held the owner's response (a second profile or a fresh container). A 200 that survives
   that is the finding; a 200 that becomes a refusal was your cache. Then stop incrementing: one object is the proof, and
   a hundred is a data dump larger than the finding needs.
7. If the neighbour answers 403 or 400 with the application's own refusal, capture that body verbatim as the control,
   write the route down as a negative with its control, and move to the next route. A route that refuses is a result worth
   having.
8. Repeat the same request on the second brand's host with the same identifier. The estate has measured that the object
   layer separates the two base sites while the front doors do not, so the twin is a real second reading and not a repeat.
9. Before writing anything as a negative, run `playbooks/edge-vs-app.md` on the refusal. An edge 403 is not a control.

**Artifact the attempt carries.** The classification (mechanism and ordering), the own-identifier control with its body, the
foreign-identifier request with its body, the re-read showing the object absent from your own list, and the identifier
class named.

**Stop condition.** One object, read once, on an account you own, with the re-read done. Then stop incrementing: a hundred
objects is a data dump larger than the finding needs, and on this estate it is also the difference between a filed report
and an incident.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The application refuses, in its own voice.** The cross-user read answers `403` with `AccessDeniedError`, or `400` with
  `UnknownResourceError` naming the path - the application's own error shape, measured on this estate - while the caller's
  own id answers `200` in the same minute. That pair is the control for the whole class.
- **The list agrees with the detail.** The object's `id` returned for a neighbouring id does not appear in the caller's own
  list route. That is the read-back that makes the 200 a finding rather than an aliasing artefact.
- **A privileged session reaches it.** Where a staff or admin role exists, the same object answers 200 to that role. That
  proves the object exists and that the refusal you saw is about the caller, not about the object.

A refusal is not a control: an edge 403, a 401 for the whole namespace, or a 404 from a route that never existed prove
nothing about object ownership.

## FALSE POSITIVES

- **An edge 403 read as an authorization control.** The estate's own error, twice in one night. Run the pair.
- **An id that aliases to your own object.** Some routes resolve `0`, `current`, or a missing id to the caller's own
  record. The read-back in step 4 is what catches it.
- **A 200 with a redacted body.** A body carrying the object's shape with empty or masked values is not a disclosure;
  record which fields were real before ranking it.
- **An identifier that is public by design.** Product codes, store ids and base-site codes are published. A route that
  takes one is not an object route.
- **A guest cart reachable by `guid`.** That is the documented design of the platform, not a finding, and it is already
  a row in the library (`_knowledge/hybris-occ/PRIMITIVES.md` row 4). Do not re-file it.
- **A cached answer from your own session.** Measured here, not hypothesised: an attempt reported that `/wishlist/{code}`
  served a private list to a non-owner, and the next attempt reversed it - the 200 was the browser serving its own cached
  copy of the owner's earlier response, which the response's `public, max-age=3600` permitted, while the server answered
  `400 Only owner has access to private wishlist` [I, `programmes/superdrug/attempts/2026-12-10-31-the-wishlist-cache-header-and-the-cache-hit-that-looked-like-an-idor.md`]. The class was
  cache, not authorization. See `playbooks/cache-per-user.md`.
- **404 versus 403 as an existence oracle.** A different status for "exists but not yours" than for "does not exist" is a
  finding of its own, and it is not the same finding.
- **The id belonging to the other base site but the same brand.** Measured: the object layer separates `sd` from `sv`. An
  id from the twin answering 200 is a tenant-crossing finding, not an object-level one.

## WHAT IT PAYS

Direct personal data: name, street, postcode, phone, email, order history, payment-detail references, stored balances.
It is the class with the most runnable blocks in the library and the most mapped routes on this estate, and it is the one
where a single 200 pair is enough to file. Rank it first on any id-bearing surface, and rank `paymentdetails` above
`addresses` because a chargeable reference is money and a postcode is not.

## BENCHMARK

Accepted:

- The classification first: which mechanism refused, and whether the refusal preceded or followed object resolution.
- The own-identifier control and the foreign-identifier request, side by side, with bodies rather than statuses.
- The re-read from the caller's own list showing the object absent, and a second client where the first read was a 200.
- The identifier class named (numeric, guid, code, opaque object id) and whether it is sequential or enumerable.
- One object, with the count of what else was reachable stated but not harvested.

Rejected:

- A 403 or a 404 on a foreign identifier reported as a finding.
- A 200 with a redacted or empty body.
- A cross-user 200 that disappears when the browser cache is excluded.
- A finding on a route that resolves `0`, `current` or a missing id to the caller's own record.
- A hundred objects harvested to show that one was reachable.
- An edge refusal read as the application's authorization control.

## SOURCES

- [S1] https://wstg.owasp.org/latest/16-API_Testing/02-API_Broken_Object_Level_Authorization/ - WSTG-APIT-02, API Broken
  Object Level Authorization: the test is per-object authorization on every request that carries an identifier, and the
  guide's own method is the two-user swap. The authority for the three-request shape.
- [S2] https://owasp.org/API-Security/editions/2023/en/0x11-t10/ - OWASP API Security Top 10 2023, API1:2023 Broken Object
  Level Authorization: object-level checks belong in every function that accesses a data source using an id from the user.
  Why the class outranks the others in frequency.
- [S3] https://hackerone.com/reports/196655 - HackerOne disclosed report #196655, "Disclose any user's private email through
  API": a public example of an id-bearing API route returning another user's private attribute, and of what a triager
  accepted as proof.
- [S4] https://hackerone.com/reports/2788557 - HackerOne disclosed report #2788557 (Mars): an API response carrying sensitive
  user information including hashed passwords, with sequential numeric ids making accounts enumerable. The pairing of a
  sequential id with a sensitive field, which is the shape to look for in step 2.
- [I] Estate measurements: `403 AccessDeniedError` on a cross-user cart read and `400 UnknownResourceError` naming the path
  for an unknown route (`programmes/superdrug/SYSTEM-MAP.md` sections 1 and 3); the ten id-bearing routes and their id
  shapes (`_knowledge/classes/MAP-superdrug.md` section 1); the address id as a 14-digit integer and the cart reachable by
  `guid` and by numeric `code`. The 2026-12-10 object-level pass and its daily-lane companions are this estate's own
  observations, not published cases: `programmes/superdrug/attempts/2026-12-10-object-level-uid-arms-sd3-sd4.md`, `programmes/superdrug/attempts/2026-12-10-31-the-wishlist-cache-header-and-the-cache-hit-that-looked-like-an-idor.md`, `programmes/superdrug/attempts/2026-12-10-32-push-the-method-at-the-user-key-family.md`, `programmes/superdrug/attempts/2026-12-10-33-rank-the-object-keyed-routes-by-refusal-shape.md`, `programmes/superdrug/attempts/2026-12-10-34-the-consent-write-path-and-the-three-front-doors.md`.
