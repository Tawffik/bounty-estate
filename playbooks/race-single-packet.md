---
name: race-single-packet
description: Use when one action is allowed once per user - a redeem, a coupon, a transfer, a vote, a claim - and the question is whether the check and the write are serialised.
triggers: [race, toctou, concurrency, redeem, coupon, gift card, transfer, single packet, limit]
class: [axis gap: business logic and money; C33]
owner: AT-06 class knowledge
used-by: closer
feeds: [_knowledge/classes/knowledge/RACE-CONDITIONS.md, _shared/EVIDENCE-STANDARD.md, playbooks/voucher-and-coupon-abuse.md, playbooks/wallet-and-store-credit.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/idor-object-level.md, playbooks/cache-per-user.md]
---

# race-single-packet

## WHEN TO USE

- An action is allowed once: a single-use code, a one-per-account coupon, a withdrawal, a vote, a claim, a referral credit.
- A balance, a counter or a limit is read and then written.
- The application answers a second sequential attempt with a specific error, which tells you the check exists and lives in
  application code.
- The estate's rows apply: `_knowledge/hybris-occ/PRIMITIVES.md` rows 30 (a race on add-to-cart and checkout), 31 (points
  and amount disagreeing) and `C33` (single-use redemption raced).

## THE PRIMITIVE

A check-then-act sequence with no serialisation: two requests both read "not yet redeemed", both pass the check, both
write. The window is the time between the read and the write, and it is usually microseconds to milliseconds, which is why a
naive threaded loop rarely lands in it. The single-packet attack closes the window instead of racing it: for HTTP/2, all
requests' headers and bodies are sent on one connection with each body minus its final byte, and every final byte is
released in one TCP packet, so the requests arrive together and the server processes them inside the same window [S1]. The
estate already holds the instrument: `raceattack` implements `h2`, `lastbyte` and `naive`, and it was measured at 19.4/20
wins against a 100 microsecond window where the naive loop won 6.8/20 [I, `_shared/INSTALL-webapp.md`].

The finding is never "the requests were concurrent". It is two successes where the product allows one, read back from the
account state.

## THE REAL CASE

**Advanced Dynamic Pricing and Discount Rules for WooCommerce up to 5.0.2**: "This is due to missing atomicity in the
discount rule max_usage limit check in the checkout handler, allowing concurrent requests to pass the usage check before any
is recorded. This makes it possible for unauthenticated attackers to bypass a discount rule's maximum usage limit by sending
simultaneous checkout requests, applying a limited-use discount more times than the configured maximum." Read at
https://www.wordfence.com/threat-intel/vulnerabilities/wordpress-plugins/advanced-dynamic-pricing-for-woocommerce/advanced-dynamic-pricing-and-discount-rules-for-woocommerce-502-unauthenticated-race-condition-to-discount-limit-bypass

The case is worth more than a generic race writeup because it names the exact defect a lane should look for and the exact
precondition the test needs: the check and the record are two statements, so the window is between them, and the control is
the sequential pair that must fail before the concurrent pair means anything. It also sits on the estate's own platform, in
the promotion engine that prices the cart, which makes step 6 of THE TEST (price it) the difference between a note and a
finding.

## THE TEST

1. The sequential control, first and always: perform the action once, record the result and the state. Perform it a second
   time serially, and record the refusal. That refusal is the rule you are about to break, and without it there is no race.
2. Choose the primitive by the window you expect: `lastbyte` for a wide window, `h2` for a narrow one, `naive` only as the
   baseline that shows the primitive was needed.
3. Run the primitive with the same body on every request:
   `raceattack --url https://HOST/PATH --n 20 --rounds 20 --mode h2 --reset-url https://HOST/reset`
   If there is no reset, use a fresh single-use object per round rather than repeating one object.
4. Read the state back after each round from the account, not from the responses: the balance, the redemption record, the
   counter. The responses are the server's opinion; the state is the result.
5. Record the win rate per round, not an average. A primitive that lands 19 of 20 rounds is a finding; one that lands twice
   in 200 rounds is a timing curiosity until you can make it repeat.
6. If the action is money, do not stop at "two succeeded": price it. Two redemptions of a fixed-value code is a number; a
   balance that is now negative is a bigger one.
7. Where the application has a delay-injection or a slow endpoint you control, measure the window before firing: a wide
   window means `lastbyte` suffices and the finding is easier to reproduce for a triager.
8. If the second write is discarded asynchronously, watch the state for longer than the reconciliation interval before
   calling it a finding.

**Artifact the attempt carries.** The sequential control pair, the primitive and the mode used, the per-round win rate, and
the state read back from the account: the counter, the redemption record, or the balance.

**Stop condition.** One limit broken once, on an account you own, with the value reverted where the platform allows it. Two
successes are enough to prove the window; a hundred is money taken from a live promotion, and the finding does not need it.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The sequential second attempt is refused by the application**, with its own error (`409`, a `already redeemed` message),
  in the same minute as the concurrent run.
- **One success where one is allowed.** A concurrent run that yields exactly one success is a control that passes: the
  write is serialised and there is nothing to file.
- **The state agrees with the response.** Two 200s and one redemption in the state is an idempotency key doing its job, not
  a race.
- **A repeatable win rate.** The same run, repeated, wins again. A single lucky round is unmeasured.

## FALSE POSITIVES

- **A second success that is reconciled away.** The second write is discarded a second later and the state is correct.
- **An idempotency key.** Both requests answer 200 because the second is a replay of the first, and the state moved once.
- **The naive loop's failures read as "protected".** A naive loop losing at a 100 microsecond window says nothing about the
  application; it says the instrument was too slow.
- **A 500 on one of the concurrent requests.** An unhandled error is not two successes.
- **A race on an action the product allows repeatedly** (adding the same item twice is the feature).
- **A concurrent run against a route that requires a token you rotated mid-run.** The failures are the token, not the race.
- **A coupon applied twice in the same cart** where the second application is a no-op by design.

## WHAT IT PAYS

Money first: gift cards, coupons, withdrawals, referral credits, loyalty balances. Then inventory (buying the last item
twice), votes, and rate-limited actions (an OTP or a login attempt). It is the class where a triager's first question is
"can you do it again", so the win rate is the deliverable as much as the two successes.

## BENCHMARK

Accepted:

- The sequential control failing first, with its refusal quoted.
- The primitive and mode, the request count, and the per-round win rate rather than an average.
- The state read back from the account after each round, naming the counter or balance that broke.
- The window explained from the code path or the endpoint's behaviour, so a triager can reproduce it.
- For money, the amount.

Rejected:

- Two concurrent requests that succeeded, with no sequential control.
- A win rate quoted as a single average across rounds.
- A race on an endpoint whose second write is discarded asynchronously, called before the reconciliation interval.
- A finding priced by the number of orders rather than by the counter.
- A race run to exhaustion on a live promotion.

## SOURCES

- [S1] https://portswigger.net/research/smashing-the-state-machine - PortSwigger Research, "Smashing the state machine: the
  true potential of web race conditions" (2023): sub-states, the limits of a naive concurrent loop, and the single-packet
  attack that releases every request's final byte in one TCP packet. The primitive in THE PRIMITIVE and the reason step 2
  chooses a mode rather than looping threads.
- [I] Estate: `raceattack` (`h2`, `lastbyte`, `naive`) ships with `_shared/INSTALL-webapp.md`, which records the measurement
  behind step 3 - 19.4/20 wins for the HTTP/2 single-packet mode against a 100 microsecond check-then-act window, 8.1/20
  for last-byte sync and 6.8/20 for the naive loop, with last-byte sync saturating at a 500 microsecond window. The
  estate's own rows are `_knowledge/hybris-occ/PRIMITIVES.md` 30 and 31 and class-axis `C33`.
