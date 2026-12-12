---
name: price-and-quantity-tampering
description: Use when a request carries a price, a quantity, a total or a line item the client can set, and the question is whether the server recomputes it. The proof is an order at a total the catalogue does not allow.
triggers: [price manipulation, quantity, cart, line item, total, negative quantity, checkout, cart_data, unit price]
class: [axis gap: business logic and money; CWE-472 nearest]
owner: AT-06 class knowledge
used-by: closer, api
feeds: [playbooks/wallet-and-store-credit.md, playbooks/voucher-and-coupon-abuse.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md, playbooks/race-single-packet.md]
---

# price-and-quantity-tampering

The cart is the one place where the client's own numbers are supposed to be re-derived by the server, and the class is the
gap when they are not. On this estate the cart is a real target with real attempts behind it: client-supplied price fields
and promotion fields on an anonymous cart were probed on 2026-12-08 [I,
`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-price-fields.md`,
`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-promotion-fields.md`], and the money routes are blocked on data
rather than on the test, because neither account holds an order or a saved card [I, measured 2026-12-10, attempt path
pending, cited here as this estate's own observation and not as a published case].

## WHEN TO USE

- A cart or basket request carries `price`, `unitPrice`, `amount`, `total`, `price_total`, `cart_data`, `quantity`,
  `qtd`, or a line-item array with those fields in it.
- A plugin adds items through its own public endpoint rather than the platform's, and the endpoint accepts a price.
- A booking, ticket or appointment flow prices by a duration or a date range, so the total is computed from more than a
  quantity.
- A checkout accepts a partial payment, a deposit, or a wallet or credit line as an input.

## THE PRIMITIVE

The server is the only party that knows the price. The failure is a request that carries a number the server stores or
passes to the payment step without recomputing it from its own catalogue, its own promotions and its own currency rules.
Three shapes cover what a lane meets: the client's price is persisted as the line price (the cart endpoint takes it), the
client's price is persisted as an intermediate value and read back later at checkout (the booking case below), and the
client's quantity is accepted without a sign or range check, so a negative quantity reduces the total or turns a refund
into a credit.

The test is never "does the request accept my number". It is whether an order exists at the end whose total the catalogue
does not allow, and the artifact is that order.

## THE REAL CASE

**CVE-2026-10524, CoCart below 4.9.0**: the plugin "does not validate a user-supplied price value against the actual
product price when items are added to the cart through one of its public REST API endpoints, allowing unauthenticated users
to set arbitrary product prices and complete WooCommerce orders at manipulated totals". The advisory's PoC is the whole
method in five commands: create a guest cart and keep the session cookie, read the cart key from the
`wp_woocommerce_session_*` cookie, POST to `wp-json/cocart/v2/cart/add-item` with `{"id":"9","quantity":"1","price":"1"}`
and the cart key header, confirm the store API total reflects 1.00 per unit instead of 100.00, then check out normally.
Read at https://wpscan.com/vulnerability/99986e13-d38d-4890-b935-9f6fd238ec61/

The second record is the persisted-intermediate shape, and it is worth having beside the first because the fix is in a
different place: **CVE-2026-12128, Pinpoint Booking System up to 2.9.9.6.8**: the AJAX action `dopbsp_woocommerce_add_to_cart`
is registered with `wp_ajax_nopriv_*`, with no authentication and no nonce, and the `update` handler reads `price_total`
directly from the attacker-controlled `cart_data` POST parameter and persists it with `$wpdb->insert()` without checking it
against the calendar's configured pricing; the `woocommerce_before_calculate_totals` callback then reads the stored value
back and passes it to `$product->set_price()` without recomputing. Read at
https://wpscan.com/vulnerability/40b39d09-d7eb-4a2d-90ff-ed255085dcf2/

The third is the sign failure: **CVE-2023-45854, Shopkit 1.0**: a business logic vulnerability lets an attacker add products
with negative quantities through the `qtd` parameter in the add-to-cart function, with an integer wraparound named as the
consequence. Read at https://github.com/advisories/GHSA-VW3F-8R5J-7WQM

## THE TEST

1. Read the cart and checkout requests from the client, not from the documentation: the add-item call, the update call, and
   the checkout call. Record every field that is a number and could be a price or a quantity. That table is the artifact's
   first line.
2. Baseline one line item at the catalogue price, and record the total from the server's own cart read. This is the control
   for every arm below.
3. Price arm: the same add-item request with the price set to a value the catalogue does not allow (a lower unit price, a
   different currency's amount, a zero). Read the server's cart total back. If the total moved, the price is client-trusted.
4. Persisted-price arm, the booking shape: send the price in the intermediate field the plugin uses (`cart_data`,
   `price_total`, a serialised line item), then read the total from a different route than the one you wrote with, which is
   where the stored value shows up if it was persisted.
5. Sign and range arm: a negative quantity, a zero quantity, a fractional quantity where integers are expected, and a very
   large quantity. Read the total each time. A negative total, a credit, or a wraparound is the finding.
6. Currency and rounding arm: the same line item in another currency, with a different decimal separator, and with more
   precision than the currency allows. A total that rounds in your favour at scale is a finding even when one order is
   trivial.
7. Complete the flow to an order you can see, and stop there. The artifact is the order, not the request: an order total the
   catalogue does not allow, with the line items that produced it.

**Artifact the attempt carries.** The field table, the baseline total, the manipulated request, the server's own cart or
order read showing the manipulated total, and the order id.

**Stop condition.** One order, at the smallest manipulation that proves the point, on an account you own, cancelled or
refunded immediately where the platform allows it. Never place an order that ships, never manipulate a real customer's cart,
and never complete a payment for a total you manipulated without the programme's written approval for that test.

## THE CONTROL

- **The catalogue price, in the same session, in the same minute.** The unmanipulated add-item produces the catalogue
  total, so the difference is your number and not the session.
- **A price field the server ignores.** Some endpoints accept the field and recompute anyway: the response echoes your value
  and the total does not move. That is the positive answer that the recompute exists, and it is the common outcome.
- **A quantity the server bounds.** A negative quantity refused with a validation error, while a normal one succeeds.

## FALSE POSITIVES

- **A price in the request that the server recomputes.** The field exists in the contract and is ignored. The total is the
  read-out, not the echo.
- **A display-only manipulation.** A client-side total that changes in the browser while the server's cart read stays
  correct.
- **A discount the promotion engine granted.** Before filing a low total, check the promotions the catalogue actually
  applies; a sale price is not a finding.
- **A tax or shipping difference** read as a price manipulation.
- **An order created but never paid**, where the payment step re-prices the basket. Read the order's stored total.
- **A currency conversion that rounds in the merchant's favour**, which is not the class.

## WHAT IT PAYS

Every order at a self-chosen price, which is direct loss at the merchant's margin and scales with the attacker's patience.
On this estate the same manipulation against a booking product is a reservation at a fraction of its price, and against a
wallet or credit line it is money taken out of the system, which is the next file.

## BENCHMARK

Accepted:

- The field table, the baseline, the manipulated request, and the server's own read showing the manipulated total.
- The order id and its stored total, with the line items.
- Which layer failed to recompute: the cart endpoint, the persisted intermediate value, or the checkout.
- The sign or range failure named, where the quantity was the vector.
- The cancellation or refund, stated.

Rejected:

- A price echoed in a response with no total change.
- A browser-side total change with no server read.
- An order placed and shipped to prove the point.
- A low total that a promotion explains.
- A manipulation performed on another customer's cart.

## SOURCES

- [S1] https://wpscan.com/vulnerability/99986e13-d38d-4890-b935-9f6fd238ec61/ - CVE-2026-10524, CoCart, unauthenticated
  arbitrary price manipulation through the public cart endpoint, with the full five-command PoC.
- [S2] https://wpscan.com/vulnerability/40b39d09-d7eb-4a2d-90ff-ed255085dcf2/ - CVE-2026-12128, Pinpoint Booking, the
  persisted-intermediate shape and the two code paths that fail to recompute.
- [S3] https://github.com/advisories/GHSA-VW3F-8R5J-7WQM - CVE-2023-45854, Shopkit, negative quantities through `qtd`.
- [I] Estate: the anonymous-cart price and promotion probes
  (`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-price-fields.md`,
  `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-promotion-fields.md`), and the money routes being blocked on
  data rather than on the test (measured 2026-12-10, attempt path pending; this estate's own observation, not a published
  case).
