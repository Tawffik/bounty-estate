---
name: wallet-and-store-credit
description: Use when a balance is spent rather than a card charged - a wallet, store credit, a gift card, a points balance - and the question is whether the debit and the credit are reconciled. The proof is a balance that went up without money arriving.
triggers: [wallet, store credit, gift card, balance, points, partial payment, debit, credit, voucher balance]
class: [axis gap: business logic and money; CWE-840 nearest]
owner: AT-06 class knowledge
used-by: closer, api
feeds: [playbooks/price-and-quantity-tampering.md, playbooks/voucher-and-coupon-abuse.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/race-single-packet.md, playbooks/api-contract-first.md]
---

# wallet-and-store-credit

A balance is a number the server owns, and the class is every way a request can move it without the other side of the
ledger moving with it. This is the family the estate's own attempts sit in: gift-card and store-credit runs on the second
brand [I, `programmes/aswatson/03-evidence/`, the money lane's gift-card work], the point-share transfer's validation read
[I, `programmes/superdrug/attempts/2026-12-07-point-share-validation-reads.md`], and voucher validation on an anonymous cart
[I, `programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-voucher-validation.md`]. It is also the family where a
finding is money out of the system rather than data out of it, so the stop condition is tighter than anywhere else in this
library.

## WHEN TO USE

- Checkout accepts a partial payment, a wallet amount, a deposit, or a credit line as an input field.
- A gift card, a voucher or a code is redeemed for balance, or a balance is issued as a code.
- A points, loyalty or cashback balance can be transferred, spent, or converted.
- A refund is issued to a balance rather than to the payment method.

## THE PRIMITIVE

Money in this class is a pair of writes: a debit and a credit, or an issue and a collection. The failure is one side
without the other, or both sides computed from the client's numbers. Four shapes: the amount spent is client-supplied and
never compared to the stored balance; the value issued is not reconciled against the amount collected; the debit and the
credit are two requests that can be interleaved, which is `playbooks/race-single-packet.md`; and the balance is a coupon
value the checkout trusts without a ledger entry behind it.

The test is a ledger question, not a request question. The artifact is two balance reads around one action, and the finding
is a balance that moved in the direction the request wanted while nothing else moved.

## THE REAL CASE

**CVE-2026-15045, Wallet System for WooCommerce below 2.7.10**: "The plugin does not validate a user-supplied wallet amount
against the customer's actual stored balance during checkout, allowing authenticated customers to arbitrarily reduce their
own order total, including down to zero, and complete checkout without paying the merchant." The advisory's PoC is precise
about the mechanism: a Customer whose real wallet balance is 0 sends `action=calculate_amount_total_after_wallet` with
`wallet_amount` equal to the cart total, the checkout then shows a "Via wallet" fee of minus the total, the payable total
is 0, the order completes charging the gateway nothing, and "the Customer's real wallet balance is never debited". Read at
https://wpscan.com/vulnerability/fc818fa4-5daa-430f-82da-0c96ec531ca3/

**CVE-2026-19436, Ultimate Gift Cards for WooCommerce before 3.2.10**: the plugin "does not reconcile the value of the gift
card coupon it issues against the amount actually collected at checkout, allowing unauthenticated users to obtain store
credit worth more than they paid". Read at https://github.com/advisories/GHSA-5j4r-9728-477v

The pair is the whole class in two records: one spends a balance that does not exist, the other issues a balance larger than
the money behind it. Both are decided by reading the balance, which is why step 2 and step 6 below are reads and not
requests.

## THE TEST

1. Map the balance's lifecycle: where it is issued, where it is read, where it is spent, and where it is refunded. Record the
   route for each in the artifact, because the class is a mismatch between two of them.
2. Read the balance from the server before anything, and write the number down. This is the control for every arm.
3. Spend-more-than-you-have arm: send the partial payment with an amount equal to the cart total while the balance is zero
   or smaller. Read the payable total and then the balance. A payable total of zero with an unchanged balance is the case
   above.
4. Issue arm: buy the smallest gift card or credit the product offers, then read the value issued. An issued value larger
   than the amount collected is the second case above. Do not spend the excess.
5. Transfer arm: move balance between two accounts you own, in both directions, with a fractional amount and with an amount
   larger than the source. Read both balances each time. A transfer that credits before it debits is the race shape.
6. Refund arm: refund the smallest order you can create, and read where the money went. A refund to a balance that was never
   debited, or a refund that is larger than the payment, is the finding.
7. Reconcile the two sides and write the ledger out: what the request said, what the balance did, and what the payment
   provider recorded. A finding needs the third column to disagree with the first.
8. Stop at the first balance that moved without the other side moving.

**Artifact the attempt carries.** The lifecycle map, the balance reads before and after, the request, and the reconciliation
showing which side is missing.

**Stop condition.** One action, the smallest amount the platform allows, on accounts you own, with the balance restored or
the credit left untouched and reported. Never spend credit you obtained, never move another user's balance, and never
repeat the action to measure scale: the amount and the mechanism are the finding, and a second execution is money.

## THE CONTROL

- **A legitimate spend.** Spend a small real balance you hold and watch both sides move: balance down, order paid. That
  proves the ledger works and gives you the shape of a correct pair.
- **A refused over-spend.** Where the check exists, spending more than the balance is refused with the application's own
  error, which is the positive answer.
- **The provider's own record.** The payment provider's amount for the order is the third column that turns a balance
  anomaly into a finding.

## FALSE POSITIVES

- **A balance that includes pending credit.** Read the balance twice, before and after a page load, before calling it
  wrong.
- **A promotional credit the catalogue grants.** Check the promotion rules before filing an issue that paid more than it
  collected.
- **A display balance that differs from the ledger.** The server's own balance route decides.
- **A refund that went to the original payment method**, which is the correct behaviour and not this class.
- **An amount that is only wrong by a rounding unit**, which is a note unless it scales.
- **A test that spent the credit** to see whether it worked. That is the harm.

## WHAT IT PAYS

Direct loss: credit issued for less than it is worth, orders paid with money that does not exist, and balances moved
between accounts. It is the class where the payout is denominated in currency rather than in data, so it is the one to
report with the amount and the mechanism and nothing else.

## BENCHMARK

Accepted:

- The lifecycle map, the balance reads before and after, and the reconciliation with the provider's record.
- The amount, stated once, with the smallest value that proved it.
- Which side of the ledger failed: the debit, the collection, or the reconciliation.
- A statement that the credit was not spent and the balance was restored.

Rejected:

- A balance anomaly with no second read.
- A finding that spent the credit to prove it.
- An amount computed by the reviewer rather than read from the server.
- A promotional credit treated as a bug.
- A finding on another user's balance.

## SOURCES

- [S1] https://wpscan.com/vulnerability/fc818fa4-5daa-430f-82da-0c96ec531ca3/ - CVE-2026-15045, Wallet System for
  WooCommerce, an unvalidated wallet amount at checkout and a balance that is never debited, with the full PoC.
- [S2] https://github.com/advisories/GHSA-5j4r-9728-477v - CVE-2026-19436, Ultimate Gift Cards for WooCommerce, issued
  credit not reconciled against the amount collected.
- [S3] https://github.com/advisories/GHSA-r9cj-c36h-r5w3 - CVE-2026-88814, the YITH gift card plugin record, the same
  family in a second plugin.
- [I] Estate: the gift-card and store-credit runs on the second brand (`programmes/aswatson/03-evidence/`), the point-share
  transfer's validation read (`programmes/superdrug/attempts/2026-12-07-point-share-validation-reads.md`), and the
  anonymous-cart voucher validation
  (`programmes/superdrug/attempts/2026-12-08-sv-anonymous-cart-voucher-validation.md`).
