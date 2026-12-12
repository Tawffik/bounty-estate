# MAP-superdrug.md - which class rows reach what we actually hold

The class axis is only worth having if a lane can look up the surface in front of it and see which of the class rows
could apply. This file is that lookup for the Superdrug / A.S. Watson estate, written 2026-12-07 against
`07-dossier/endpoints/`, `STATE.md` and `KNOWLEDGE.md` at the commit that added it. The axis has grown since: this file
names 30 of the 66 rows it now holds, and a row it does not name is unmapped here, not judged.

Three rules for reading it:

1. **"Applies" means the precondition could hold here, not that anything was measured.** No request was sent to produce
   this file. A row that lands on a surface is a lead with a reason; the result column stays in the class file.
2. **Nothing is stretched.** Where the honest answer is that none of the rows reaches a surface, the cell says none and
   gives the reason. A forced match would hide which rows are dead weight on this estate, which is the main thing this
   pass is for.
3. **A `none` is a finding about us, not about the row.** Several rows reach nothing here because the estate has no MCP
   server, no CI we can touch and no cross-chain messaging. That is worth knowing so nobody plans a day around them.

The stack axis already carries the product-level reading of most of these surfaces. Where a class row and a stack row are
the same technique on the same route, this file names the stack row and does not repeat its measurement.

## 1. Ten routes that return objects the customer owns

**This is one set of ten, answering one question: which routes hand back a list of objects the customer owns, so a
class row about object lists can reach them.** There is a second set of ten in section 1b, answering a different
question. They are not alternatives and neither is wrong.

The sweep in `07-dossier/endpoints/` shows sixteen collection GETs under `/users/{userId}/`. Ten of them return a
paginated list of objects the customer owns: `addresses`, `paymentdetails`, `orders`, `carts`, `productinterests`,
`notificationpreferences`, `agreements`, `giftcards`, `offers`, `purchasedproducts`. The other six - `beautyinfo`,
`consentgroups`, `consenttemplates`, `customergroups`, `potentialPoints`, `digital-savings` - are singletons or
configuration, and the one row that reaches them is named in the note under the table.

| List route | C rows that could apply | Why, in one line |
| --- | --- | --- |
| `GET /users/{u}/addresses` | C10, C21 | An authenticated collection the edge may cache (the estate already caches public API answers for an hour, stack row 39), and the create/update binds a body where `ageVerified` proved the binder drops some fields but not all |
| `GET /users/{u}/paymentdetails` | C10, C21, C28 | Same cache exposure, plus a card-shaped body on the write and the stored-method re-read that C28's swap depends on |
| `GET /users/{u}/orders` | C10 | This is the exact path family of CVE-2023-37486 (stack row 3) and the cheapest cache-deception run on the estate; nothing else in the forty reaches an order list we cannot populate |
| `GET /users/{u}/carts` | C9, C11, C28 | The cart is the one authenticated object we can fully populate, so it is where the edge's key handling (C9) and header handling (C11) can actually be measured, and where the checkout method swap (C28) lands |
| `GET /users/{u}/productinterests` | C21, C10 | The POST takes `productCode` and `notificationType` as query parameters, so the binder is already reaching into the request for fields; the list itself is authenticated and cacheable |
| `GET /users/{u}/notificationpreferences` | C21 | A bag of booleans where a body that binds every field is a marketing consent change with no interface behind it |
| `GET /users/{u}/agreements` | C21 | The same consent shape, and an agreement flag is exactly the field a mass assignment turns into a false record |
| `GET /users/{u}/giftcards` | C33, C34, C22, C23 | Stored value is the one place all four arithmetic rows meet: a redeemed-once code (C33), an incremental id (C34), a signed amount (C22), a validity check with no redemption record (C23). We hold no card, so the precondition is a card, not a bug |
| `GET /users/{u}/offers` | C23, C24, C27 | `offers/apply` and `offers/{code}/activate` take a code; C23 and C24 are the reuse and stacking classes, C27 is the offer-as-token class if the code carries its own amount |
| `GET /users/{u}/purchasedproducts` | C10 only | A read-only collection with nothing to write and nothing to price; the cache class is the only one that reaches it |

**The six the table leaves out.** `potentialPoints` and `digital-savings` are loyalty sub-objects: C22 and C33 reach them
for the same reason they reach gift cards, and nothing else does. `consentgroups`, `consenttemplates` and `customergroups`
are configuration reads where C21 (a write that binds every field) is the only row with a precondition, and the sweep
answers 401 anonymously, so the write surface is unmeasured. `beautyinfo` is a profile singleton and takes C21 only.

## 1b. Ten routes that accept a caller-controlled sort parameter

**The second set, answering a different question: which routes take a `sort` the caller chooses, so the sort-injection
class (stack row 10, CVE-2026-89113) has somewhere to land.** The chain runner derived this set from the same spec on
2026-12-07, an hour before this file was written, and main relayed it here: `orders`, `carts`, `productinterests`,
`purchasedproducts`, `notifications/sitemessages`, `cms/components`, `cms/sitepages`, and the three cart pickup routes
`locations`, `stores` and `suggestedstores`.

Where those routes live: the pickup three and `carts` in `07-dossier/endpoints/carts.md`; `notifications/sitemessages`
and the `cms/*` twins in `07-dossier/endpoints/users.md`; `orders` in `orders.md`; `productinterests` and
`purchasedproducts` in `users.md`. `SYSTEM-MAP.md` §8.5 already records that no row in that map covers sort parameters
at all (G24, K2), which is why this set is worth keeping next to the class axis rather than inside the map.

**The overlap is the finding, and it deserves to be said once:** `orders`, `carts`, `productinterests` and
`purchasedproducts` are on both lists. They are per-account object lists whose sort is also caller-controlled, which
means the same four routes carry the object-list classes (C10, C11 - cache deception and header mirroring on an
authenticated collection) and the sort-injection class (stack row 10) at the same time. Nothing in the repo says so
today. If a lane is choosing where to spend a session on this estate, these four are the strongest candidates it has,
and they are the only four where two independent readings of the spec agree.

Do not merge the two sets into one list of twenty. The eight routes that appear on only one list are the ones where the
question you are asking decides whether the route is interesting at all.

## 2. The surfaces the map already records

| Surface | C rows that could apply | Why, in one line |
| --- | --- | --- |
| The form validator, `/forms/external-validator/validate` | **none** | It is caller-chosen code evaluation on a product route. That is stack row 11, measured and published; the class axis refused the injection family because every scanner covers it, so there is no class row to apply and none was invented |
| The loyalty route, `/customers/loyalty/search` and `/users/{u}/loyalty/*` | C21, C22, C33 | The balance sits on the customer record (C21), points are a signed ledger (C22), and redemption is a read-then-write (C33). The enumeration shape on the search route is F10, filed 2026-12-06; it is a finding, not a class row |
| The coupon route, `/promotions`, `/users/{u}/offers/apply`, `voucherId` | C23, C24, C27 | Existence-only validation (C23), dedup against the last code (C24), and a code that carries its own amount (C27). The estate has no voucher to test with, which is why stack row 33 is unmeasured rather than closed |
| The clinical app: the Video GP SPA, meddbase, zava (Cognito), healthera, healthhero | C36, C5, C30, C31, C35 | C36 if any product links an OIDC identity to a local account (zava and healthera both have two account populations); C5 only if a device-flow client exists, which nothing in the record shows; C30 and C31 where enrolment is by code or invite and the limit counts strings; C35 if a patient account has 2FA in front of a route the app also reaches by API. **C6 does not apply**: zava is Cognito and meddbase is an ASP.NET session, neither is SAML |

## 2b. Ten adaptation lines - request, observable, second step

A class row says what a technique is. A lane needs three things it can act on, and this section writes them per route:
the literal request in this estate's vocabulary, the observable that says the bug is real rather than a WAF, and the
second step that turns it into a chain. Where one of the three cannot be written honestly from what the repo holds, the
line says which and stops there. A marked gap is worth more to a lane than a complete-looking line with a hole in it.

Baseline facts these lines lean on, all measured on 2026-12-05 and recorded in `04-reports/catalogue-run-1.md` and
`04-reports/catalogue-run-3.md`: the base path is `/api/v2/sd/`; `users/current` answers as an alias for our own id;
the orders list returns `"pagination":{"currentPage":0,"pageSize":20,"sort":"byDate",...}` beside a `sorts[]` array of
valid codes; an address id is a 14-digit integer (`"id":"30207104483351"`); a cross-user read answers 403 with
`AccessDeniedError`; an unknown path answers `UnknownResourceError` naming the path; `fields=FULL,bogusField` answers a
clean 400, so `fields` is validated; and a malformed `sort` on product search is ignored byte-identically.

**1. `orders` - the four-way overlap route, and the cheapest test in this file.**
- Request: `GET /api/v2/sd/users/current/orders?fields=BASIC&sort=zzz` beside the control `sort=byDate`.
- Observable: `pagination.sort` in the body. The baseline echoes `"sort":"byDate"`. If `zzz` comes back as `"sort":"zzz"`
  the caller's string reached the query layer and was echoed; if it snaps back to `byDate`, the enum held and stack row
  10 is closed here; a 400 is also a hold. That single pair of requests decides whether the highest-value stack row in
  the programme is live on its best route.
- Second step: `sort=byDate'` against `sort=byDate''` on the same route; if both answer 200 byte-identically, a
  time-based pair with a delay on one side and a control on the other. Impact is a read of the tables the order query
  reaches - customer and order data (SYSTEM-MAP G24).
- Gap: none of the three is missing. What is missing is a token class; the route answers 401 anonymously and the
  authenticated read we hold is our own account only.

**2. `carts` - the overlap route with the biggest body.**
- Request: `GET /api/v2/sd/users/current/carts/{cartId}/nonexistent.css` beside the control without the suffix.
- Observable: the suffix path returns the cart body (`code`, `deliveryOrderGroups[].entries[]`, `appliedPromotions`) where
  the control returns the same body at 44,401 bytes; the tell is the anonymous refetch of the same URL returning the same
  body rather than 401.
- Second step: cart codes are `10267048524`-style sequences, so a cart cached under a public key is a cart you can walk
  to by incrementing. Impact: another customer's basket, prices and applied promotions.
- Gap: no `X-Cache`, `Age` or `ETag` has been recorded on this estate and the cache layer in front of `/api/v2/sd/` is
  unknown. Without that header the anonymous refetch is the only observable, and it cannot tell a cache hit from an
  origin that forgot its auth check.

**3. `productinterests` - overlap route, weakest payload.**
- Request: `GET /api/v2/sd/users/current/productinterests/nonexistent.css` beside the control.
- Observable: 200 with a list of product codes on the suffix path; a 404 `UnknownResourceError` naming the path means the
  router did not treat the suffix as the collection.
- Second step: none that pays. The object is a preference list, so the chain stops at a privacy leak of "who is
  interested in what". Applies: C10 only. C21's precondition fails - the POST is a list add and there is no evidence it
  binds a free-form entity body.

**4. `purchasedproducts` - overlap route, sensitive rather than money.**
- Request: `GET /api/v2/sd/users/current/purchasedproducts/nonexistent.css` beside the control.
- Observable: as above; the body names products.
- Second step: a purchase history at a health and beauty retailer is sensitive personal data, so the chain ends at
  disclosure rather than at payout. Worth a session only if the programme pays privacy findings; say so before spending
  one.

**5. `addresses` - C34, and the best id-shaped candidate in the estate.**
- Request: `GET /api/v2/sd/users/current/addresses/30207104483351` where that id is not in
  `GET /api/v2/sd/users/current/addresses`.
- Observable: 200 with an address body whose `id` is outside your own set. The control is the 403 `AccessDeniedError`
  measured on a cross-user cart read; any 200 here is the finding.
- Second step: the id is a 14-digit integer, so the chain is enumerating neighbours of your own id, each 200 being
  another customer's name, street and postcode. No fixture needed - it runs on the account we already hold.

**6. `paymentdetails` - C34, and the only line here that reaches money.**
- Request: `GET /api/v2/sd/users/current/paymentdetails/{paymentDetailId}` with an id outside
  `GET /api/v2/sd/users/current/paymentdetails`, then the `getPaymentInfosIframeURL` sibling on the same id.
- Observable: 200 with a payment-detail body where the control set does not contain that id.
- Second step: whether the object carries a masked PAN or a reusable token decides the impact, and the next hop is
  `carts/{cartId}/paymentmodes` (measured 200, `sdWorldpaySavedCard`) - if another customer's card reference resolves as
  a payment mode on a cart we own, the chain reaches checkout.
- Gap: the payment-detail id shape is not recorded in the repo, and neither is whether the object holds a chargeable
  token. Both are readable from our own account in one request each.

**7. `notificationpreferences` - applies to one row, and that row does not pay.**
- Request: `GET /api/v2/sd/users/current/notificationpreferences/nonexistent.css` beside the control.
- Observable: as the other cache lines.
- Second step: none. Applies: C10 only; C21's precondition fails because the PATCH takes channel flags rather than an
  entity. A lane should not spend a session here.

**8. `agreements` - C21, a consent record written from a body.**
- Request: `POST /api/v2/sd/users/current/agreements` with the intended fields plus one the DTO does not expect, in the
  C21 shape.
- Observable: `GET /api/v2/sd/users/current/agreements` after the POST shows a record, an `accepted` flag or a version
  you did not set. The control is the same GET before the POST.
- Second step: consent state is an account lever and a compliance finding, not money - unless the same bind reaches
  `ageVerificationDetails` on `/users/current` (measured `"ageVerified":false`), which would be a different and worse
  matter. That field is the second step worth trying.
- Gap: the POST body shape is not recorded in the repo.

**9. `giftcards` - C33, the one route here that pays directly.**
- Request: two concurrent `POST /api/v2/sd/users/current/giftcards` on the same code, or two concurrent redeems if the
  route turns out to redeem rather than activate.
- Observable: the balance after the pair exceeds the balance after one, read from `GET /api/v2/sd/users/current/giftcards`
  on either side; a 409 or 400 on the second means the write is serialised and the class is closed here.
- Second step: the credited balance is spendable at checkout or transferable, which is the money. This line needs no
  voucher fixture - a gift card is bought, not issued.
- Gap: the code shape and whether the POST activates or redeems are not recorded. Both are visible in one request from
  our own account.

**10. `offers` - C23 and C24, on the two real offer routes.**
- Request: `PATCH /api/v2/sd/users/current/offers/apply` with one code, then the same code again on a second cart, then
  the C24 order (A, then B, then A) to test dedup against the last code rather than the set.
- Observable: the cart's `appliedPromotions[].amount.value` and the order total recalculating on the second application.
  The measured cart body carries `appliedPromotions` with `amount:{currencyIso:"GBP","value":1.0}`, so the field to diff
  exists. The control is a single application.
- Second step: stacking to a floor price, or a shipping discount repeating to zero, and the chain ends at a checkout
  total. The repeat test needs no fixture; a fresh single-use code does, and that is the owner's decision.

Every line above names a route from the two tens in sections 1 and 1b, and four of the ten are on both lists. Where a
line says "applies: C10 only", that is the honest answer and not a thin one: it is the whole of what the rows have to
say about that surface.

## 3. Rows that reach nothing on this estate

Eleven rows have no surface here, and saying so is the point of the pass:

| C rows | Why they are dead weight here |
| --- | --- |
| C1, C2, C3, C4, C16, C17, C18, C39 | Every one needs an MCP server, an agent runtime or an LLM gateway in front of the estate. None exists in the record: the surfaces are a storefront, an OCC API, an ASM namespace, a CMS and a clinical estate |
| C12, C13 | CI/CD. The build we could reach is not in scope, and neither row has a precondition on a runtime surface |
| C40 | Cross-chain messaging. There is no chain, and the row's value is the invariant-fuzzing method rather than the target |

Three more are **not dead, just unstarted**, and the difference matters when a lane picks work: C37 and C38 (cloud and
certificate recon) have no recorded attempt on the estate, and C5 and C6 need a flow that may or may not exist. Treat
them as open questions, not as exclusions.

## 4. What would change this map

- **A fixture.** A voucher code, a gift card, a placed order or a loyalty balance turns four routes from unmeasured into
  testable, and it is the same fixture that closes stack rows 2, 15, 31 and 33. Nothing else in this file is blocked on
  as much. **It is a decision, not a plan:** the voucher question went to the owner on 2026-12-07 and no lane should
  build a session around it until he answers.
- **A CI or agent surface appearing in scope.** That is what would move eight rows out of section 3, and it should be
  re-run then rather than guessed at now.
- **A row landing a result anywhere.** When a class row takes a result on any target, its `Result` cell changes and this
  map's "could apply" becomes "applied elsewhere, here is what it did", which is a different and better sentence.

This file does not carry measurements and does not belong to the programme's lifecycle record. `LIFECYCLE.md` owns the
state of an attempt, `KNOWLEDGE.md` owns the stack-axis mapping, and this owns the question "which technique reaches this
surface".
