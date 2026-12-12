---
name: refund-and-cancellation-logic
description: Use when a flow gives money back or releases an obligation - a refund, a partial refund, a return, a void, a cancellation of an order or a booking - and the question is who decided the amount, the destination and the owner, and what the payment provider's own ledger says afterwards.
triggers: [refund, partial refund, refund amount, cancel order, cancel booking, cancellation, return, void, credit note, reverse payment, refund iban]
class: [axis gap: business logic and money; CWE-284 and CWE-862 nearest]
owner: AT-06 class knowledge
used-by: closer, api
feeds: [playbooks/price-and-quantity-tampering.md, playbooks/wallet-and-store-credit.md, playbooks/idor-object-level.md, playbooks/bfla-authz.md, playbooks/race-single-packet.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md, playbooks/wordpress-authz.md]
---

# refund-and-cancellation-logic

A refund is two facts the server should own: how much goes back, and to whom. A cancellation is the same question about an
obligation instead of a payment. The class is every way either fact is decided by something the client sent: an amount, a
payout destination, an order or payment identifier, or a principal with no title to the order at all. It is the mirror of
`playbooks/price-and-quantity-tampering.md`: there the client rewrites the price going in, here it rewrites the money coming
back, and the only read-out that counts in either case is the ledger rather than the response.

## WHEN TO USE

- An order, booking or subscription carries an action named refund, cancel, return, void, reverse or credit.
- The request body carries an amount, a quantity to return, a reason, or a payout destination (IBAN, account, card, wallet).
- The action is registered in a WordPress-style `admin-ajax.php` handler, a REST route, or an OCC action on the order.
- The product is multi-channel, multi-vendor or multi-tenant, and an administrator is scoped to one channel.
- A booking or appointment can be cancelled, and the cancellation reverses or releases a payment.

## THE PRIMITIVE

The server receives a request to move money back and it has three things to decide before it moves anything: **the amount**,
**the destination**, and **whether the caller may act on this object at all**. Each one has a shape that decides the class:

- the amount is taken from the request and never recomputed from the order's own lines;
- the destination is taken from the request rather than from the instrument the money originally arrived on;
- the object is taken from the request as an identifier and the identifier is treated as the credential;
- the caller is anonymous, or holds a nonce, and the nonce is treated as a capability.

The fourth is the one that gets filed as closed. A nonce proves the request came from a page the site served; it proves
nothing about who is asking, and on a WordPress site it is printed in the page for anyone to harvest. A refusal when the
nonce is absent is a control that the nonce is required, not a control that the action is protected.

## THE REAL CASE

**CVE-2026-7862, Eupago Gateway for WooCommerce before 4.7.2**: the plugin "does not properly restrict access to its refund
request handler, allowing unauthenticated attackers to initiate refunds against any WooCommerce order using the merchant's
payment gateway credentials, and for applicable payment methods, to redirect refunded funds to an attacker-controlled bank
account." The published proof of concept is one unauthenticated POST to `admin-ajax.php` with `action=refund`,
`refund_order`, `refund_amount`, `refund_iban`, `refund_bic`, `refund_name`. Every one of the three facts above is in the
request, and the server signs the refund with the merchant's own stored credentials. CVSS 8.6, CWE-284, found by Pedro
Pinho. Read at https://cveawg.mitre.org/api/cve/CVE-2026-7862 and at
https://wpscan.com/vulnerability/b4ce2a06-b435-4b77-851f-4406f2a91ca6/

**CVE-2026-74991, WPForms Lite 1.8.8.2 to 2.0.1.1** is the same class with the identifier as the whole credential, and it is
the better case to design a test around because the record carries its own controls. A logged-out visitor submits the
public form with `wpforms[payment_intent_id]` set to a Stripe PaymentIntent that belongs to a different application on the
same merchant account, at a different amount ($42.00 against a $1.00 form). The site refunds the external PaymentIntent in
full with the merchant's secret key, and cancels the subscription it belongs to. The record's controls: an intent whose
amount matches the form price is retrieved and not refunded; an identifier already recorded as a WPForms payment is
declined before any Stripe call; a nonexistent identifier changes nothing. Read at
https://wpscan.com/vulnerability/e539d37e-91bb-4d79-b812-ac3c6c1a0f70/

**GHSA-7qvr-c5vf-xxfh, Vendure before 3.7.3** is the multi-tenant shape and the reason step 6 exists. An administrator
scoped to channel B, holding only `UpdateOrder` on B, issues a real refund against an order in channel A, moving money out of
another tenant's gateway: `refundOrder` with an empty `lines` array skips the `PaymentOrderMismatchError` guard, the
`Payment` is loaded by raw id and is not channel-aware, and `createRefund` reloads the order without the channel id. CVSS
9.0. Read at https://github.com/vendurehq/vendure/security/advisories/GHSA-7qvr-c5vf-xxfh

**CVE-2026-11868, WP Travel before 11.7.1** is the cancellation half, and it is the cleanest demonstration of the nonce
point. The record: "does not perform capability or ownership checks on its booking cancellation action, which is also
exposed to unauthenticated users". Its proof of concept harvests the nonce from the site's own front page, then cancels an
administrator's booking with `action=wp_travel_cancel_booking` and `booking_id`, unauthenticated, and the record's own
negative control is the same request with a bad nonce, which leaves the booking `pending`. The nonce is required and public.
Read at https://cveawg.mitre.org/api/cve/CVE-2026-11868 and at
https://wpscan.com/vulnerability/a82da13b-ee86-495b-a684-324c1541d7ab/

## THE TEST

1. Read the transitions before sending anything: list every route that refunds, cancels, returns or voids, and for each one
   write down where the amount comes from, where the destination comes from, and what the route checks the caller against.
   A route whose contract names none of the three is the first to send.
2. Baseline on an order you own, in a sandbox or test-mode gateway where one exists: refund the smallest amount the flow
   allows, then read the payment provider's own view, not the site's response. Record the order's before and after state,
   the provider's refunded amount, and the destination the money went to. That triple is the control for every arm below.
3. Amount arm: send the same refund with an amount larger than the line total, with zero, with a negative amount, and twice
   for the same line. The read-out is the provider's refunded total after each, never the response body. An accepted
   over-refund, a negative that credits the account, or a second refund on a line already refunded is the class.
4. Destination arm, only where the flow takes a payout destination: change it to an account you control in the sandbox and
   read where the provider says the money went. Where the only gateway is live, do not run this arm; the request shape and
   the contract are the finding, and the stop condition below says why.
5. Object arm: send another order's identifier, and a payment or intent identifier that this site never created, with your
   own order as the control. The WPForms shape is the target: an identifier the server looks up globally and acts on without
   asking whether it belongs to this application or this caller.
6. Principal arm: replay the request with no session at all, and with a nonce harvested from a public page if the framework
   uses one. The control is the same request with the nonce absent: if it is refused only for the missing nonce, the action
   is unauthenticated and the nonce is not a capability.
7. Tenant arm, only on a multi-channel or multi-vendor product: as an administrator scoped to one channel, send the other
   channel's order identifier, with an order in your own channel as the control. Read the provider, because the failure
   mode is a real refund rather than a status code.
8. State arm: cancel an order that is already paid, and read whether the cancellation reverses the payment or leaves the
   money taken. The reverse question is worth the same request: a refund that leaves the order fulfilable.
9. Stop at one refund or cancellation whose amount, destination or owner the server should have decided, with the
   provider-side read-out in hand.

**Artifact the attempt carries.** The transition's own record: the order's before and after state, the provider's refunded
amount and the destination it reports, the request that moved it, and the control pair that shows the same flow behaving on
an order you own.

**Stop condition.** One refund on an order you own, in a sandbox gateway where the product has one. Never refund a real
customer's order, never send money to an account you control on a live gateway, and never cancel a booking that is not
yours. Where the only gateway is live, the finding is written from steps 1, 5 and 6 with the request shape and the contract,
and the amount and destination arms are recorded as unmeasured with the blocker named.

## THE CONTROL

- **The same flow on an order you own, read at the provider.** Refunded once, the ledger moves once, the destination is the
  original instrument. Everything else is compared against it.
- **A second refund of the same line.** The provider refusing it is the positive answer; if it is not refused, that is a
  second finding, not a false positive.
- **The absent-value control.** Send the refund with the amount absent, and with the order's own total. If the foreign
  amount, the order's own total and the absent amount all behave identically, the amount is not being read and nothing about
  it has been measured.
- **The nonce-absent control.** The action refusing a request with no nonce proves the nonce is required. It does not prove
  the action is authorised; the WP Travel record's own bad-nonce control is that distinction, and the public harvest is the
  other half of it.
- **The owner's own cancellation.** On a booking flow, the owner cancelling changes the state, which is what makes a
  stranger's success a finding rather than a broken fixture.
- **The administrator's own channel.** On a multi-tenant product, the same operation succeeding inside the administrator's
  own scope proves the operation works and the difference is the scope.

## FALSE POSITIVES

- **A `200` from the refund endpoint.** The site's response is not the ledger. Read the provider, or the order's own refund
  records, before calling it a refund.
- **An amount that looks wrong because tax or shipping is included.** Recompute from the order's own line items.
- **A "refund" that only queues a manual step.** Nothing has moved; the finding is that the queue is processed on a
  stranger's word, which is a different request to make.
- **A cancellation of an unpaid order.** Nothing was reversed because nothing was taken. It is a state change, not a money
  finding, and it is worth filing only with the consequence named.
- **A guest order cancelled with a valid order key.** The key is the credential by design; the finding is that the key is
  guessable or enumerated, and that needs the enumeration arm rather than one success.
- **A nonce-protected action that refuses without the nonce.** Filed as a negative by three lanes on this estate's record
  already. It is a positive observation about the nonce and nothing else.
- **A double refund claimed from two responses.** The second provider read is the finding.
- **A refund performed by an administrator who owns the order.** That is the feature.

## WHAT IT PAYS

Money out of the merchant's account, and on the destination arm money into an attacker's. Unauthenticated refund initiation
is the strongest version and pays at the top of the range because there is no precondition and no account: the Eupago case
scores 8.6 with no privileges required. The multi-tenant shape pays twice, once for the money and once for the isolation
claim a marketplace sells. The cancellation shape pays less on its own and more as a chain: a cancelled booking releases
inventory, and a cancelled order releases a payment authorisation.

## BENCHMARK

Accepted:

- The provider-side read: refunded amount, destination, subscription or order state after the request.
- The request that moved it, with the field that the server should have decided.
- The control pair on an order you own.
- For the nonce shape, the harvest from a public page and the bad-nonce control together.
- For the tenant shape, the administrator's own-channel control beside the cross-channel success.
- A statement of what was cancelled, refunded or left unused, and in which environment.

Rejected:

- A `200` with no ledger read.
- An amount echoed back in the response and called an over-refund.
- A cancellation claimed from the same response that wrote the status.
- A nonce refusal filed as a negative.
- A double refund with one provider read.
- A refund or cancellation performed on an order that is not yours, in any environment.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2026-7862 and
  https://wpscan.com/vulnerability/b4ce2a06-b435-4b77-851f-4406f2a91ca6/ - Eupago Gateway for WooCommerce before 4.7.2,
  unauthenticated refund initiation with the amount and the payout IBAN in the request. The proof of concept is in step 5's
  shape and the artifact line.
- [S2] https://wpscan.com/vulnerability/e539d37e-91bb-4d79-b812-ac3c6c1a0f70/ - CVE-2026-74991, WPForms Lite, a Stripe
  PaymentIntent identifier supplied by a logged-out visitor refunded in full. Its three stated controls are THE CONTROL
  section's absent-value and second-refund lines.
- [S3] https://github.com/vendurehq/vendure/security/advisories/GHSA-7qvr-c5vf-xxfh - Vendure before 3.7.3, a channel-scoped
  administrator refunding another channel's order; the guard skipped by an empty `lines` array. Step 7.
- [S4] https://cveawg.mitre.org/api/cve/CVE-2026-11868 and
  https://wpscan.com/vulnerability/a82da13b-ee86-495b-a684-324c1541d7ab/ - WP Travel before 11.7.1, unauthenticated booking
  cancellation with a public nonce and the bad-nonce control. Step 6 and the nonce-absent control.
- [I] Estate: `_knowledge/hybris-occ/` rows 3 and 35 put the order surface on this estate and record that no order existed
  on the accounts held as of 2026-12-07, so the fixture this class needs first is one paid order on an account we own. Until
  that exists, every arm above is unmeasured rather than negative, which is the vocabulary the three-outcome rule asks for.
