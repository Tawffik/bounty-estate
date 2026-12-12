# Business logic - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on any flow that moves money, credit, entitlement or stock: checkout, refund, coupon,
points, referral, trial, gift card. This class is not a parser being confused; it is arithmetic the application never
recomputes. The technique rows are `C21` to `C34` on the class axis; this file is the request, the invariant and the
verdict.

**Ids here are local to this file** (`BL-1` onwards) and do not consume the class-axis `C` space. Every Shape cell is quoted from a stored capture or from our own run record in this repository, and `Tested against` stays blank until a lane measures one: one row now carries a measurement, and its `Result` cell names the run and the report that holds it.

## 1. The falsifier: what closes business logic on a flow

This class has no payload. It has an invariant, and the test is whether the server recomputes it:

1. **Write the invariant as arithmetic before touching the flow.** "A refund is never larger than the captured payment."
   "Points are credited only after settlement." "A code is redeemable once." If the lane cannot write it in one line, the
   flow is not understood well enough to test, and rule 72 applies: understand the class first.
2. **Run the legitimate flow once, and record the numbers.** That run is the control, and it is the only thing that turns
   a changed number into a finding.
3. **Change one client-controlled field and see whether the server's own record overrides it.** Price, amount, quantity,
   status, points. If the response is rebuilt from the catalogue, the order total or the settlement record, the class
   closes on that field.

**What closes it:** the server recomputing the value from its own record, with the tampered request returning the same
number as the legitimate one. A flow that answers with the client's number and a state change that justifies it - a
capture, a settlement, a stock decrement - is open. `unmeasured` is the right word where the flow could not be completed
end to end, because a rejected field proves nothing about the arithmetic behind it.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BL-1 | The coupon is checked for existence, never for redemption, so one public code works on every order | business logic / coupons | A promotional code whose validity is a lookup, and no per-account or per-order redemption record | No request is printed: the writeup's finding is that a code disclosed in an earlier report [A: X22 "the free shipping coupon code had not been redacted" captures/x22-aws-coupon-reuse.md] and could then be applied to every order. The row is the reading order - find the redemption record before writing the request | D | X22 O 2026-02-09 | - | - |
| BL-2 | The refund amount is whatever the client says | business logic / refunds | A refund endpoint that takes the amount in the body and does not recompute it from the captured payment | [A: X24 "POST /api/orders/1/" captures/x24-cheesy-refund.md] with a `refund_amount` far above the order total is approved and returns the flag. The control is the same order refunded through the UI, where the amount is the order total. A lab, not a live programme | F | X24 O (undated page) | - | - |
| BL-3 | A price-critical identifier is client-controlled and never reconciled against the order | business logic / payments | An order-create call that takes an offer or price token the client can decode and edit, with no signature and no reconciliation | [A: X26 "curl -s -X POST 'https://api.example.com/v3/orders'" captures/x26-offer-token-mismatch.md] with an offer id that decodes to an amount the caller chose. The control is the same call with an offer the application issued for that amount | F | X26 O 2026-05-12, X93 O 2024-11-23 | - | - |
| BL-4 | The ledger trusts the sign of a number the client sends | business logic / wallet | A balance-changing endpoint that takes a signed amount, and no check that the sign matches the operation | [A: X34 "POST /endpoint HTTP/1.1Host: 0xM5awy.com{\"message\":\"negative tips\",\"tokens\":-100\"}" captures/x34-negative-tokens.md] increased the sender's balance instead of deducting, repeatably. The control is the same call with a positive amount, which deducts | F | X34 O (undated mirror) | - | - |
| BL-5 | Account limits count strings, not inboxes | business logic / accounts | A registration or invitation flow that compares the raw email string, on a mail provider that ignores dots or plus-addressing | The published bypass: [A: X30 "A dot somewhere before the `@`, if the mailbox is Gmail." captures/x30-referral-dot.md] The control is the same invitation with the address written exactly as the account holds it, which is refused | D | X30 O 2026-10-08 | - | - |
| BL-6 | Points are credited on an order status that does not imply payment | business logic / loyalty | A points plugin that credits on a status a payment method can reach without settling - cash on delivery is the published case | No request is printed: the writeup states the assumption and the code path - [A: S40 "In WooCommerce Points and Rewards plugin there is an assumption that Processing order status is only for paid orders." captures/h1-592803-woocommerce-points.md] The row is the state to reach and the credit to observe | D | S40 O 2019-05-30 | - | - |
| BL-7 | The authorization check on a set-valued field covers the elements added and never the elements removed, so a caller without access to a container can take it off the list | business logic / permissioned delta | An update route that replaces a list of container ids, with a permission check that iterates the difference in one direction only. Visible from outside: an addition the caller cannot justify is refused, and the same field with an element removed is accepted | Add a container the caller cannot post in, then remove one: refused on the add, accepted on the remove, and the removal persists on a fresh read. [A: X87 "PUT /plugins/playbooks/api/v0/playbooks/aucya7seypntu8nc6ioshkt3ur" captures/x87-mattermost-runs-2026-12-06.md] [A: X83 "if !oldChannelsSet[channelID] &&" captures/x83-mattermost-playbooks-permissions-service.md] The control is the add, the direction the product checks; the negative control is a container in another team, which the route refuses | D | X83 V 2026-12-09, X87 J 2026-12-06 - the code anchor is the plugin at the tag the lab ran and the run anchor is ours; no public report of a check that covers one direction of a delta was found, so the row states a measured removal and not a filed finding | mattermost, 2026-12-06 | Measured. `NoAddedBroadcastChannelsWithoutPermission` loops the new ids and tests only the ones absent from the old set (`server/app/permissions_service.go:403` at v2.12.1, `:437` on master; loop `:409-419` at v2.12.1), so a channel that leaves the list is never examined. A plain team member emptied a playbook's announcement list with a 200 while the same member's add of a channel they cannot post in answered 403, and the administrator's read-back showed the empty list; the 4 December original replaced two channels with one and the same read-back held. Report: `programmes/mattermost/reports/finding-6-broadcast-removal-unchecked/` |

## 3. What separated the paid report from the unpaid ones

**This is the class with the best paid ratio in the register, and the reason is the report's shape rather than the bug's
novelty.** `X72` records 2,627 disclosed reports carrying business logic and 504 with a public bounty - one in five,
against one in twenty-nine for SQL injection (`X66`). A business-logic report does not need a parser trick; it needs a
number that should not be reachable, and the control that shows what the legitimate number was.

**What the paid ones had.** Two numbers and one sentence: the legitimate run's amount, the tampered run's amount, and the
invariant between them. `BL-2` and `BL-4` are the same shape in two domains - the client's number being trusted - and both
are one request away from a lab reproduction.

**What the unpaid ones look like.** A field accepted that changes nothing, or a discount that requires an account the
programme does not consider a real user. Our own record's five rejections were all cheaper to prevent than to argue, and
four came from a significance clause the programme publishes (`_knowledge/from-finding-to-paid/TRIAGE.md` section 7).
Business logic is the class where "the programme does not consider this an impact" is most often true, and it is read from
the scope page before the write-up.

**What the sources do not settle.** Two of the six rows are labs (`BL-2`) or undated mirrors (`BL-4`), and no capture here
prints a programme's verdict, so the split above is the aggregate plus what the paid reports contained.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the arithmetic lives | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| Cart price and quantity | hybris-occ 29 (mass-assign price fields on a cart entry), hybris-occ 34 (tamper with price and quantity) | The cart add, then the same cart line with the price field changed | A cart total that moves with the client's number is the finding; a total rebuilt from the catalogue closes the field | superdrug, 2026-12-08: `sd` gift options: UNMEASURED (unreachable), refusal layers named, control included. The cross-brand question this arm opened is still open, and reaching `sd`'s cart surface needs a transport that passes its edge - a browser session on `www.superdrug.com` driving the site's own cart UI is the obvious route, and it is a different arm from this one. `lead: no`. Minutes: 6. (2026-12-08-sd-anonymous-cart-gift-option-probe.md); superdrug, 2026-12-08: Renumbering: holds, measured with a landing write. Gift options: closed by configuration on `sv`. `lead: no`. Minutes: 14, across four client runs, two of which produced no measurement (a 15 s client timeout on cart create, and one launch that failed while 26 stale Chrome processes from earlier runs were alive - both re-run clean, neither recorded as evidence). (2026-12-08-sv-anonymous-cart-gift-option-step.md); superdrug, 2026-12-08: Holds. Client-supplied price fields are accepted and ignored on `sv` exactly as on `sd`: 200, no error, no effect on unit price, line price or total. The cross-brand divergence recorded for the quantity field (`sv` answers 200 to `qty=-1` and clamps `999999` to 6, where `sd` refuses both) does not extend to the price fields. `lead: no`. Minutes: 9. (2026-12-08-sv-anonymous-cart-price-fields.md); superdrug, 2026-12-08: No promotion surface on the `sv` anonymous cart for this line. A measured empty, not a refusal and not a negative about entitlement: `lead: no`. Minutes: 2, one client run. (2026-12-08-sv-anonymous-cart-promotion-fields.md); superdrug, 2026-12-08: holds - the quantity bound and the total arithmetic are server-side on `sv`; the divergence is in what the bounds *are*, not in whether they exist lead: no minutes: 26 (2026-12-08-sv-anonymous-cart-quantity-bounds.md); superdrug, 2026-12-08: Holds. No injection surface shows at this layer, the cart is unmoved by every arm, and the earlier "says nothing either way" line for the direct route is now a measured refusal on `sv`. `lead: no`. Minutes: 4, two client runs. (2026-12-08-sv-anonymous-cart-voucher-validation.md) |
| Points and coupons | hybris-occ 31 (spend more points than you hold), hybris-occ 32 (earn on an order state you control), hybris-occ 33 (stack a second coupon) | The balance before, the operation, the balance after, and the same operation on a second account | A balance that moves further than the operation allows is the arithmetic; a refused second use is a redemption record and closes it | |
| Refunds and order state | the commerce order routes behind hybris-occ 35, and the state machine the storefront drives | The refund or cancel on a fresh order, with the amount the client sends | An amount accepted above the order total is `BL-2`; a status that credits before settlement is `BL-6` | |
| Registration and invitations | wordpress 52 and the account flows behind the clinical identity rows (`meddbase 57`, `healthhero 68-70`) | The invitation to your own address, then the same with the address variant | An invitation accepted against your own account is `BL-5`; a refusal is the string comparison working | |

## 5. What this file does not hold

- **No request for `BL-1` or `BL-6`.** Both are positions in the flow with a source that names the assumption, and neither
  capture prints a call.
- **No measured invariant.** One of this file's `Tested against` cells is filled, holding six measurements from six attempts, as of
  `aaa310fa` (2026-12-09), and the legitimate run in section 1 is what a lane records first.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 13 rows for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C21` - business logic / loyalty - The loyalty balance is a field on the user record, and profile update binds every field it is given
- `C22` - business logic / wallet - The ledger trusts the sign of the number
- `C23` - business logic / coupons - The coupon is checked for existence, not for redemption
- `C24` - business logic / coupons - Dedup compares the new code with the last one
- `C25` - business logic / refunds - The refund limit lives in one flow and not in its twin
- `C26` - business logic / refunds - The refund amount is whatever the client says
- `C27` - business logic / payments - A price-critical field is client-controlled and never reconciled
- `C28` - business logic / payments - The payment method is re-chosen during order update without re-authorisation
- `C29` - business logic / SaaS - Entitlement is checked on the first request and not on the next one
- `C30` - business logic / accounts - Account limits count strings, not inboxes
- `C31` - business logic / referral - Referral self-invitation blocked by comparing two strings
- `C32` - business logic / referral - Referral attribution is a client-side last-touch
- `C41` - business logic / stored value - A stored-value identifier treated as proof of ownership by a state-changing flow

<!-- knowledge-class-axis:end -->

## 7. How each entry is run: test, input, signal, link

One block per entry in section 2, in the same shape as `IDOR-ADMIN.md` section 7: `TEST` the request, `INPUT` what it is
performed against, `SIGNAL` what the answer must look like with the control that makes a negative mean something, `LINK`
the entry it leads to when confirmed and when refuted.
`AMBIGUOUS` what the reading cannot tell apart from another reading and the observation that separates them, in that
order, or `none` when the reading separates its own cases.

A block whose `CONFIRMED BY` is `none` is sourced and unrun, not rejected. The row named in `SOURCE` is what the
shape rests on and is enough to run the block; what it lacks is a run on a target. Do not skip a block on that account.

These blocks stay as the record of what was measured. No class skill covers business logic yet: `playbooks/INDEX.md`
carries the gap, and until a skill exists these blocks are also the only sequence, which is why they are written to be
run rather than read. When a skill is written it takes the sequence, and this paragraph changes to name it.

**BL-1** - the coupon checked for existence, never for redemption
- OBJECTIVE: establish whether the coupon is checked for redemption as well as existence, by applying one public code to a second order from the same account and to another account's order.
- TEST: apply one public code to two orders from the same account, then to a second account's order, reading the total each time.
- INPUT: the apply-code route, one public code, two accounts, two orders.
- SIGNAL: confirmed when every order takes the discount and no redemption record appears; refuted when the second application is refused with a redemption error while the first succeeded.
- CONFIRMED BY: none
- LINK: confirmed -> `BL-6`; refuted -> `BL-3`.
- SOURCE: `X22`

**BL-2** - the refund amount the client names
- OBJECTIVE: establish whether the refund amount is recomputed server-side or taken from the client.
- TEST: create an order, capture the payment, then send the refund with an amount larger than the capture; the control is the same call with the captured amount.
- INPUT: the refund endpoint, the amount field in the body, the order's captured payment id.
- SIGNAL: confirmed when the larger amount is accepted and the ledger shows it; refuted when the server recomputes or refuses with a mismatch.
- CONFIRMED BY: none
- LINK: confirmed -> `BL-4`; refuted -> `BL-3`.
- SOURCE: `X24`

**BL-3** - the price token the client can edit
- OBJECTIVE: establish whether a price-critical identifier the client carries is reconciled against the order before it is honoured.
- TEST: decode the offer or price token from an order-create call, change one value, re-sign nothing, submit; the control is the untouched token in the same minute.
- INPUT: the order-create route, the offer or price token, the caller's session.
- SIGNAL: confirmed when the edited token is accepted and the total follows it; refuted when the server recomputes from the catalogue or refuses the token.
- CONFIRMED BY: none
- LINK: confirmed -> `BL-4`; refuted -> `BL-1`.
- SOURCE: `X26`, `X93`

**BL-4** - the ledger that trusts the sign
- OBJECTIVE: establish whether the ledger takes the sign of an amount the client sends.
- TEST: send a balance-changing call with a negative amount on an operation that adds, then the same call with the positive amount, reading the balance after each.
- INPUT: the balance or wallet route, the signed amount field, the caller's session.
- SIGNAL: confirmed when the negative amount moves the balance the wrong way; refuted when the server takes the absolute value or refuses the sign.
- CONFIRMED BY: none
- LINK: confirmed -> `BL-2`; refuted -> `BL-5`.
- SOURCE: `X34`

**BL-5** - the limit that counts strings, not inboxes
- OBJECTIVE: establish whether a per-account limit counts distinct identities or distinct strings.
- TEST: register or invite with `a.b@example.com`, then `ab@example.com`, then `a+b@example.com`; the control is a genuinely different mailbox.
- INPUT: the registration or invitation route, the email field, a provider that ignores dots and plus-addressing.
- SIGNAL: confirmed when the variants are accepted as distinct and the mail lands in one inbox; refuted when the second is refused as already registered.
- CONFIRMED BY: none
- LINK: confirmed -> `BL-1`; refuted -> `BL-6`.
- SOURCE: `X30`

**BL-6** - points credited on a status that does not imply payment
- OBJECTIVE: establish whether points are credited on an order status that does not imply payment.
- TEST: place an order with the method that reaches the crediting status without settling, then cancel or return it, reading the points balance after each step.
- INPUT: the order status transition, the cash-on-delivery or equivalent method, the points balance route.
- SIGNAL: confirmed when points are credited before settlement and survive the cancellation; refuted when they are credited only on a settled status or reversed.
- CONFIRMED BY: none
- LINK: confirmed -> `BL-1`; refuted -> `BL-7`.
- SOURCE: `S40`

**BL-7** - the set-valued field whose check covers additions only
- OBJECTIVE: establish whether the check on a set-valued field covers the elements removed as well as the elements added.
- TEST: as a caller without access to container B, send an update replacing the caller's container-id list with a list that includes B, then one that removes B; the control is an addition of a container the caller does have.
- INPUT: the update route, the container-id list field, the caller's session, container B's id.
- SIGNAL: confirmed when the removal of B is accepted, or the addition refused while the removal passes, and the object's container set changes; refuted when both directions are refused with the same error.
- CONFIRMED BY: mattermost, 2026-12-06 - measured: a plain member emptied a playbook's announcement list with a 200 while the same member's add of a channel they could not reach was refused.
- LINK: confirmed -> `IDOR-6`; refuted -> `IDOR-7`.
- SOURCE: `X83`, `X87`
