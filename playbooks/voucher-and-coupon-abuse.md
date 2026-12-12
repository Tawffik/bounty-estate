---
name: voucher-and-coupon-abuse
description: Use when a code, voucher or promotion is applied to a cart - a coupon, a discount rule, a referral code - and the question is whether the rule that limits it is enforced once, on the server, against the whole account rather than against one cart.
triggers: [coupon, voucher, promo code, discount, promotion rule, referral, stacking, usage limit, smart coupons]
class: [axis gap: business logic and money; CWE-840 nearest]
owner: AT-06 class knowledge
used-by: closer, api
feeds: [playbooks/price-and-quantity-tampering.md, playbooks/wallet-and-store-credit.md, playbooks/race-single-packet.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# voucher-and-coupon-abuse

A promotion is a rule with a limit, and the class is every way the limit is applied to something narrower than the thing it
was written about: one cart instead of one account, one request instead of one lifetime, one product line instead of the
order. The estate has already probed voucher validation on an anonymous cart [I,
`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-voucher-validation.md`], and the promotions engine is a shared
service the storefront calls, so the rule's scope is the question a lane can answer without touching money.

## WHEN TO USE

- A cart or checkout request carries a code: `coupon`, `voucher`, `promo`, `referral`, `gift_code`, `discount_code`.
- A discount rule has a usage limit, a per-customer limit, an expiry, a minimum spend, or a product scope.
- A plugin advertises coupon creation, bulk coupon generation, or a "smart" coupon feature.
- A promotion can be combined with another promotion, and the order of application is decided by the server.

## THE PRIMITIVE

A coupon is a rule evaluated against a cart, and the limit is a separate fact stored somewhere else: a usage counter on the
coupon, a per-user redemption record, or nothing at all. The failure modes are: the limit is counted per cart and a new cart
resets it; the limit is checked at validation and again at redemption, and the two disagree; the code is created by the
client or by a request that should not create one; and two promotions are applied to the same amount, each computing from
the original total, so the sum exceeds the intended cap.

The last one is why the test reads the arithmetic rather than the acceptance: a coupon that applies is not a finding, a
total that the promotion rules cannot produce is.

## THE REAL CASE

**CVE-2020-36841, WooCommerce Smart Coupons up to 4.6.0**: "authorization bypass due to a missing capability check on the
`woocommerce_coupon_admin_init` function in versions up to, and including, 4.6.0. This makes it possible for unauthenticated
attackers to send themselves gift certificates of any value, which could be redeemed for products sold on the victim's
storefront." That is the class's bluntest shape: not a limit bypassed but a code minted, at a value the attacker chooses. The record is at
https://github.com/advisories/GHSA-x279-24jv-7gr3 with the vendor's own writeup at
https://www.wordfence.com/blog/2020/03/coupon-creation-vulnerability-patched-in-woocommerce-smart-coupons/

The second record is the limit-at-scale shape and it is the one to design a test around: **Advanced Dynamic Pricing and
Discount Rules for WooCommerce below 5.0.2**: an unauthenticated race condition allows the discount's usage limit to be
bypassed. The record is at
https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/advanced-dynamic-pricing-for-woocommerce/advanced-dynamic-pricing-and-discount-rules-for-woocommerce-502-unauthenticated-race-condition-to-discount-limit-bypass
and the mechanism belongs to `playbooks/race-single-packet.md`: the check and the increment are two steps, so concurrent
requests both pass the check. A lane that only tests sequentially will report this class as closed.

## THE TEST

1. Map the rule before sending a code: where a coupon is created, where it is validated, where it is redeemed, and where the
   usage counter lives. Read the promotion's own description in the storefront or the admin response if the account has
   access; the rule's scope is written there.
2. Baseline: apply a valid code to your own cart once and record the total, the discount amount, and the code's state
   afterwards. That is the control pair for everything below.
3. Reset arm: apply the same code in a second cart, and in a third after emptying the first. A code with a one-per-customer
   limit that applies again is the finding, and the read-out is the code's own usage state, not the total.
4. Scope arm: apply the code to a cart that does not meet its minimum spend or product scope, by manipulating the qualifying
   line (a cheaper product, a different quantity). A discount granted outside its scope is the class.
5. Stacking arm: apply two promotions whose scopes overlap, and read the arithmetic: does the second compute from the
   original total or from the discounted one? A total that the published rules cannot produce is the finding, even when each
   code is individually valid.
6. Creation arm, the Smart Coupons shape: whether a request you can send creates a coupon, and whether it can set the value.
   Read the created coupon's amount and its owner back from the storefront.
7. Concurrency arm, only where a usage limit exists: send the redemption as a single-packet pair per
   `playbooks/race-single-packet.md`, with the sequential control first. Report the limit bypass with the pair and the
   counter read-out, not with the number of orders created.
8. Stop at the first rule that is enforced against the wrong scope, with the state read-out that proves it.

**Artifact the attempt carries.** The rule's scope as published, the baseline pair, the request that broke the scope, and
the state read-out: the code's usage counter, the total, or the created coupon.

**Stop condition.** One redemption beyond the rule, on an account you own, with the order cancelled or the credit unused.
Never redeem a real promotion to exhaustion, never create a coupon that others could use, and never run the concurrency arm
against a live promotion: a discount limit bypassed in production is money, and the finding is the pair, not the volume.

## THE CONTROL

- **The code's own state after one legitimate use.** The counter incremented once, the per-customer record written. That is
  what a correct enforcement looks like and it is the read-out every arm is compared against.
- **A code that refuses its second use.** The application's own refusal on the reset arm is the positive answer, and the
  common one.
- **The arithmetic of a legitimate stacked order.** Two compatible promotions applied once, in the published order, produce
  a total you can reproduce by hand. That is the baseline for the stacking arm.

## FALSE POSITIVES

- **A discount that applies as designed.** Read the rule's scope first; many "unlimited" coupons are unlimited.
- **A total that looks wrong because tax or shipping is computed after the discount.** Recompute by hand from the response's
  own line items.
- **A second cart that inherits a guest session.** The same customer, the same cart key; that is not a reset.
- **A code that applies twice in the response but once in the order**, where the second application is a display artefact.
  Read the order.
- **A race condition claimed from two sequential requests.** The sequential control must fail before the concurrent pair
  means anything.
- **A coupon created by an administrator-capable account.** That is the feature.

## WHAT IT PAYS

Margin on every order the code touches, and on a percentage coupon the loss scales with the basket. A creation flaw is
worse than a bypass because the code can be shared: it turns into a distributed discount that the merchant cannot revoke
without breaking legitimate orders.

## BENCHMARK

Accepted:

- The rule's published scope, the baseline pair, and the state read-out that shows it was exceeded.
- The mechanism: reset by a new cart, scope manipulated, stacking arithmetic, creation, or the check-and-increment race.
- The counter or ledger read, not the order count.
- For the race, the sequential control failing first and the pair that succeeded.
- A statement of what was cancelled or left unused.

Rejected:

- A coupon that applied, with no rule broken.
- A stacking claim with no arithmetic shown.
- A concurrency claim with no sequential control.
- A coupon created and left usable.
- A finding on a promotion that is unlimited by design.

## SOURCES

- [S1] https://github.com/advisories/GHSA-x279-24jv-7gr3 - CVE-2020-36841, WooCommerce Smart Coupons, coupon creation by a
  request that should not create one; the vendor writeup is
  https://www.wordfence.com/blog/2020/03/coupon-creation-vulnerability-patched-in-woocommerce-smart-coupons/
- [S2] https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/advanced-dynamic-pricing-for-woocommerce/advanced-dynamic-pricing-and-discount-rules-for-woocommerce-502-unauthenticated-race-condition-to-discount-limit-bypass
  - Advanced Dynamic Pricing and Discount Rules below 5.0.2, unauthenticated race condition to discount limit bypass.
- [S3] https://portswigger.net/web-security/logic-flaws - the business-logic failure families: rules enforced on the wrong
  scope, limits counted per request, and the arithmetic arms in steps 3 to 5.
- [I] Estate: the anonymous-cart voucher validation probe
  (`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-voucher-validation.md`) and the promotion fields probe
  (`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-promotion-fields.md`).
