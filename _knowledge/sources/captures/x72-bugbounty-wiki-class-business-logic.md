# X72 - bugbounty.wiki class page, business-logic: disclosed reports and how many carried a public bounty
fetched 2026-12-08 by the class-knowledge lane from https://bugbounty.wiki/class/business-logic

[1] Business logic: how it works, what to try, and real reports | bugbounty.wiki — bugbounty.wiki
https://bugbounty.wiki/class/business-logic

Business logic: how it works, what to try, and real reports | bugbounty.wiki

# Business logic flaws

The application works as coded but not as intended: a negative price, a skipped payment step, a limit that can be crossed.

 disclosed reports 

2,627

 with a public bounty 

504

 median public bounty 

$1,500

 highest public bounty 

$30k

## How it works

Full lesson

The pattern behind every report in this class.

Business logic flaws are mistakes in how an application enforces its own rules rather than in how it parses input. The code does what it was written to do, but the rule it implements is wrong or can be skipped. In bug bounty terms this covers things like a checkout that trusts a price sent by the browser, a coupon that can be stacked past the subtotal, a password reset endpoint with no throttling, or an account that is activated before the email address is confirmed. The database behind this lesson holds 2380 reports, 1509 with a summary and 504 paid, which shows this is a well-trodden area rather than a niche one.

Programs care because these flaws usually translate directly into lost money, lost data or broken trust. A server that trusts a client-supplied amount or quantity can be made to sell goods below cost or for nothing, and a discount that is never clamped to the subtotal can produce a negative total. Flows around accounts are just as sensitive: deletion without re-authentication, email changes that do not verify ownership, and invitations that survive account deletion all let one user act on another's account or keep access they should have lost.

The most common places to find these are checkout and payment handling, coupon and cart logic, subscription and free-trial gating, and the account lifecycle: signup, email change, password reset, invitations and deletion. They also turn up in rate limiting and lockout logic, in email handling such as support tickets that trust the sender address, and in client-side enforcement of paywalls or premium features. The same class of mistake appears in browser and mobile platform code too, where a policy is meant to be enforced but an implementation gap lets it be bypassed.

The core pattern is a rule that lives in the wrong place. The server accepts a value the client sends, such as a price, amount, quantity or total, instead of recalculating it from its own catalogue. The request looks valid, the application processes it, and the only thing standing between the attacker and a wrong outcome was a number the browser was trusted to supply.

## Things to try

All 1,609

Each line worked in a disclosed report. Test only what a program's scope allows.

### Other 248

- Check for publicly accessible x.509 public and private keys.
- Switch a bounty programme to a response programme and revisit the public policy page to see if assets still show the eligible-for-bounty label.
- As the MR author, add yourself or a group you belong to as approver and check whether the UI shows the MR as approved.
- Create a local file with the same name as a keychain certificate nickname and check whether it overrides the keychain entry.

### Email address handling and aliasing 149

- Add or remove a non-preferred payout method and check if an email notification is sent to the user.
- Add a new PayPal payout email address and check if a notification or verification email is sent to that new address.
- Change the payout method through the add payout method flow and check if an email notification is sent and if password verification is required.
- Replay a subscribe request with different email addresses and check whether multiple addresses are added.

### Rate limiting and lockout 130

- Send repeated requests to the add card and balance check endpoints to enumerate card numbers and PINs without rate limiting.
- Submit the guest return form with a fake transaction number and email, then replay the GraphQL mutation repeatedly to check for missing validation and rate limiting.
- Rotate the X-Forwarded-For header on each request to see whether the rate limiter keys on it instead of the real connection address.
- Replay the email subscription request many times with a null payload and check whether confirmation emails are sent without limit.

### Wallet, credits and loyalty points 102

- Refresh a deposit or payment confirmation page repeatedly and check whether loyalty points, credits or rewards are granted more than once for a single payment.
- Intercept the request that submits account usage statistics and alter the trip counts and spend figures before the credit decision.
- Chain the bookings, location update and bid endpoints to reset availability and accept a trip while the wallet balance is negative.
- Place an order that grants promotional credit, cancel it immediately, and check whether the credit remains in the wallet.

### Payment amount and price tampering 98

- Intercept the payment request sent to the payment provider and modify the amount fields to check whether the server trusts them.
- Intercept the checkout request and change the amount parameter to a lower value, then complete the purchase.
- Submit a ride request with a non-existent payment method identifier to see if the server validates that the payment method exists.
- Add a card, cancel it, then make an instant purchase and check whether the card's active status is re-checked.

## Bypasses and variations

- Submit a negative quantity so the item price is subtracted from the total.
- Change the verification error response to success before forwarding it to the client.
- Editing the disabled attribute or removing a CSS class in the inspector re-enabled paid features.
- Applying the same coupon in several tabs before completing any order bypassed the single-use rule.
- Modify the X-Forwarded-For header on each request so the server treats it as a new client and skips CAPTCHA enforcement.
- Change the letter case of an email address to bypass the duplicate invite check.

## Typical fixes

All 149

- Recalculate prices, totals and quantities on the server from the catalogue and reject non-positive values.
- Key rate limits to the account or identifier rather than the exact path, and store counters server-side.
- Validate and gracefully handle unexpected input values.
- Require email ownership verification before activating the account or granting an authenticated session.
- Track which transaction public keys have already been processed so duplicate keys do not cause outputs to be counted multiple times.
- Remove subscriptions and pending invitations when an account or organisation is deleted.

## Tips for beginners

All 12

- Start with flows where money or access changes hands: checkout, subscriptions, trials, coupons and refunds. Intercept the request and look for any field that carries a price, amount, quantity, currency or paid flag. Then ask whether the server could have calculated that value itself. If it could, try changing it and see whether the order still completes.
- Test quantities and totals with edge values rather than only large ones. Negative quantities, fractional quantities and values that push a total below zero are the classic cases, and they often reveal that the server never validated the sign or the type before using the number in pricing and shipping calculations.
- For coupons and discounts, apply two valid codes alternately, twice each, and check whether both discounts stack past the subtotal. Also try applying the same coupon in several tabs before completing any order. The bug is usually in the duplicate check or in when the single-use rule is enforced, not in the code itself.
- Walk the account lifecycle end to end. Register, change the email, request a password reset, accept an invitation, delete the account, then try to sign back in or reuse the invitation. Look for steps that should invalidate a token or re-check ownership but do not. These are often missed because each individual request looks correct.
- Check whether sensitive actions ask for the current password or a one-time code. Deleting an account, changing an email address or changing a payout method should require re-authentication. If a bearer token alone is enough, that is worth reporting, but make sure you can show a concrete consequence rather than just the missing prompt.
- Probe rate limits by replaying the same request many times and watching for any lockout, challenge or delay. Then vary one client-controlled value at a time, such as a forwarding header or a cookie, to see whether the limit is keyed to it. Password reset, login, OTP and invite endpoints are the usual suspects.

## Start here: a reading path

Open the path

Clear reports in order, easiest first.

1. 1

Bypassing file size limits to the NPM package repository

The application used a client-provided 'length' value to check file size limits instead of measuring the actual size of the uploaded data.

Beginner
2. 2

$5,800 for a Negative Number: Manipulating Checkout Totals Throug

The server calculated totals from client-supplied quantity values without checking they were positive integers, and the checkout flow trusted that total for payment decisions instead of recalculating safely.

Beginner
3. 3

WWBN AVideo: Authenticated wallet credit bypass in AuthorizeNet processPayment endpoint

The endpoint never performs or verifies a real payment and instead hardcodes success before crediting the wallet with the client-supplied amount.

Beginner
4. 4

I paid 0 euros for a 666 euro box of candy: a coupon stacking bug in Intigriti’s October challenge

Likely the coupon endpoint compared the incoming code only with the most recently applied code rather than checking whether it already existed anywhere in the cart.

Beginner
5. 5

CAPTCHA Bypass in WWBN/AVideo via Attacker-Controlled Length Parameter and Missing Token Invalidation on Failure

The CAPTCHA length was taken from the query string without clamping, the comparison was case-insensitive over a small alphabet, and the stored answer was only cleared on success rather than on every attempt.

Beginner
6. 6

How I Found My First CVE: CVE-2026–79630: Unauthenticated Price Manipulation in WPFunnels

The plugin read the discount from trusted server-side configuration but took the product identifier from the user request and never verified the two belonged together.

Beginner
7. 7

pyLoad: Rate-Limit Bypass and Audit-Log Spoofing via Trusted Client-Controlled `X-Forwarded-For` Header

The application trusts the client-supplied X-Forwarded-For header for security decisions without any trusted-proxy configuration, and takes the leftmost (client-written) value.

Beginner
8. 8

How to Buy a €666 Collectible for Free

The duplicate check used a single 'last coupon code' field instead of checking the list of all applied promotions, making the check order-dependent.

Beginner

## Guides and techniques

The best explainers, cheat sheets and technique posts on Business logic, from around the web.

- GB ![](https://bugbounty.wiki/logos/googleprojectzero.blogspot.com.webp) 

The State of State Machines

Project Zero analyses state machine bugs, a deep methodology for finding logic flaws in parsers and protocols.

 Technique googleprojectzero.blogspot.com 
- MC ![](https://bugbounty.wiki/logos/medium.com.webp) 

Mastering API Rate Limiting Bypasses: 10 Real-World Case Studies Every Pentester Should Know

Presents ten case studies of API rate limit bypasses, useful for testing login and OTP throttling.

 Technique medium.com 8 Apr 
- IC ![](https://bugbounty.wiki/logos/intigriti.com.webp) 

Exploiting business logic error vulnerabilities

Shows how logic errors enable access control bypasses, injection, price manipulation and cryptographic weaknesses in complex apps.

 Explainer intigriti.com 
- MC ![](https://bugbounty.wiki/logos/medium.com.webp) 

Advanced Vulnerabilities Part 1: Logic Bugs, Economic Attacks & MEV

Explores smart contract logic bugs, economic attacks and MEV, giving auditors angles for finding profitable flaws.

 Technique medium.com 10 Jul 
- IC ![](https://bugbounty.wiki/logos/infosecwriteups.com.webp) 

Breaking Business Logic: 7 Attack Scenarios in E-Commerce, Payments and Application Workflows

Covers seven business logic attack scenarios across e-commerce and payment workflows, giving hunters practical testing ideas.

 Technique infosecwriteups.com 10 Nov
