# X73 - bugbounty.wiki class page, race-condition: disclosed reports and how many carried a public bounty
fetched 2026-12-08 by the class-knowledge lane from https://bugbounty.wiki/class/race-condition

[1] Race condition: how it works, what to try, and real reports | bugbounty.wiki — bugbounty.wiki
https://bugbounty.wiki/class/race-condition

Race condition: how it works, what to try, and real reports | bugbounty.wiki

# Race conditions

Parallel requests reach a state the code assumed could not happen: a coupon used twice, a limit overrun, a check skipped.

 disclosed reports 

1,781

 with a public bounty 

34

 median public bounty 

$2,000

 highest public bounty 

$31k

## How it works

Full lesson

The pattern behind every report in this class.

A race condition is a bug where two operations that should happen one after another instead overlap, so a check made by one request is still true when a second request acts on it. In bug bounty terms it usually shows up as a limit or a one-time action that can be beaten by sending the same request many times at once. The reports behind this lesson cover both low-level memory races in kernels and browsers and plain business logic races in web apps, and the common thread is a shared piece of state that is read and then changed without anything keeping the two steps together.

Programs care because the impact is often concrete: a free plan cap that can be exceeded, a coupon or voucher spent more than once, a refund paid twice, a counter inflated, or in native code a use-after-free that leads to privilege escalation or code execution. On the web side the result is usually financial loss, abuse of a trial or quota, or broken integrity of counters and membership. In Windows, browser and hypervisor code the same missing lock turns into memory corruption and SYSTEM or sandbox escape, which is why those reports sit at the top of severity.

It turns up most often wherever a limit, a single-use token or a shared object is involved. That includes subscription and free-tier caps on projects, members, API keys and workspaces, coupon and voucher redemption, refunds and credit balances, like and vote counters, email change and password reset flows, and token issuance. On the systems side it appears in Windows services and drivers, browser engine internals, Linux kernel subsystems, hypervisors and DeFi contracts where state is updated after external calls.

The core pattern is a check followed by an action, with a gap in between. The server reads the current state, decides the request is allowed, and only later writes the new state. If a second request arrives during that gap it reads the same old state and is also allowed. Both then write, and the limit or the single-use rule is broken. The reports describe this as the count check and the insert being separate steps without a lock or unique constraint.

## Things to try

All 1,134

Each line worked in a disclosed report. Test only what a program's scope allows.

### Browser and renderer sandbox 91

- Chain a Windows kernel double-fetch race with a browser renderer sandbox escape to move from untrusted integrity to SYSTEM.
- From a compromised renderer, send text rendering data in shared memory and flip a length or offset field while the GPU process parses it.
- From a compromised renderer, rapidly add and remove sensor configurations over the Mojo pipe to race the event sink against stop calls.
- During the model roundtrip, navigate the target tab to your own origin and check whether the tool executes on your page and leaks the input arguments.

### Blockchain front running 69

- Front-run a user's redemption call to a contract function that takes an arbitrary recipient and check whether the whole balance can be redirected.
- Front-run a vest or lock call that does not use the safe transfer variant and check whether the recipient's tokens can be taken.
- Front-run the admin's update of the reward merkle root and check whether a reward can be claimed twice.
- Front-run an owner's emergency cancellation by moving the promoter balance to another address, then replay the signed payout.

### Windows kernel and driver races 69

- Race a register write on a traced process against its exit path to see if the write lands on a stale stack frame.
- On a Windows host you already have a foothold on, look for services and drivers that touch a shared object from more than one thread and try to win the timing window to escalate to SYSTEM.
- Look for missing locking around shared objects in kernel drivers and subsystems and try to win the race between two threads or connections.
- From a local account, race operations in USB, Bluetooth, audio and video drivers and check for privilege gain.

### Authentication and token issuance 68

- Send the claim credential mutation many times in parallel and check whether more than one set of credentials is issued to the same user.
- Log in on one device below the limit, then send two new-device logins in parallel and check whether both are accepted.
- Submit bank details to the verification endpoint, then send the same request in parallel and check whether the small test transfer is credited repeatedly.
- Send the identity verification request in parallel with a null payload and count how many third-party checks are triggered against the attempt limit.

### Smart contract reentrancy 65

- As a beneficiary contract, reenter the release function during the token transfer callback to drain the vested amount before the period ends.
- Check whether a claim function's race lock is asserted at the very start and whether accruals are cleared before cross-contract calls.
- Set a before-claim hook on a winning address that reenters the claimer for the same prize with no fees and check whether the original claimer pays gas for nothing.
- Re-enter the reward-claiming function during a reward token transfer to see if stale share balances allow more rewards than entitled.

## Bypasses and variations

- Send requests in parallel using a single-packet attack so the limit check passes before any state change is recorded.
- Submit a user's signed allowance approval directly to the vault before their transaction to consume the nonce.
- Firing many redemption requests at the same instant gets past single-use checks on coupons, vouchers and referral codes.
- A limit enforced only in the interface can be bypassed by replaying the underlying request in parallel.
- Upload a malicious JSP with a different case from a harmless one to overwrite it during compilation.
- Delete a resource to drop below the limit, then flood creation requests before the count is updated.

## Typical fixes

All 67

- Add proper locking around shared objects.
- Make the limit check and the state change atomic, for example with locking or a single database operation.
- Keep the file descriptor open for the whole operation or reopen with no-follow and exclusive-create flags instead of reopening a path by name.
- Address the race with improved state handling.
- Add reentrancy guards and update state before external calls.
- Hold a resource stable between validation and use, or re-check after the operation.

## Tips for beginners

All 14

- Start with features that enforce a limit or a one-time action: free plan caps on projects, members, API keys and workspaces, coupon and voucher redemption, refunds, credit balances, trial activation, likes and votes, and email change or password reset. These are the easiest places to see a check and an action that might not be atomic.
- Before you fire anything, read the flow and work out what the server checks and what it writes. If the check and the write are clearly separate requests or separate steps, that is your candidate. The reports describe this as the limit check and the state change being non-atomic.
- Send the same request many times at the same moment rather than in sequence. Sequential requests usually fail because the first one updates the state. Parallel requests, ideally grouped into one packet, are what let several pass the check before any write lands.
- Count the successes precisely. For a plan limit, create up to the cap first, then flood creation requests and count how many extra resources exist. For a coupon, check whether the discount is applied more than once or the total goes negative. For a refund, check whether one order is refunded several times. A clear before and after count is the impact.
- For counters such as likes, favourites and votes, capture the request and release many copies at once, then check whether the count rises by more than one for a single user. Repeating the cycle after deleting can inflate a rating, so show the end state rather than just the extra request.
- On authentication and account flows, look at email change, password reset, signup and token issuance. Two parallel email change requests, or many reset requests in one packet, can leave the account in an unintended state or let a code be reused. Show the resulting account state, not just the duplicate response.

## Start here: a reading path

Open the path

Clear reports in order, easiest first.

1. 1

How I Found Three Race Conditions That Let Me Manipulate an Entir

Likely the server performed a check (e.g., 'has this user already reviewed?') and then saved the result as separate steps, without an atomic transaction or unique constraint, so concurrent requests all passed the check before any save completed.

Beginner
2. 2

Bug Bounty Race: Exploiting Race Conditions for Infinite Discount

Likely the server did not use locking or atomic operations when applying a coupon, so concurrent requests all passed the check before any of them updated the cart.

Beginner
3. 3

How I Registered the Same Username Twice — No Tools Needed

Likely the application stores registration data temporarily and only checks for duplicate usernames or emails after OTP verification, not before or during the OTP step.

Beginner
4. 4

How I Found My First $100 Bug — by Accident, with Two Accounts and a Race Condition

Likely the backend did not atomically check-and-create the email entry or lacked proper locking or unique constraints at the right layer, so parallel requests both passed validation.

Beginner
5. 5

How I Found My Favorite Bug in a Top Bug Bounty Program

Likely the daily message limit was checked and incremented in separate steps without locking, so concurrent requests all passed the check before the counter was updated.

Beginner
6. 6

Race condition on the Federalist API endpoints can lead to the Denial of Service attack

The API had no rate limiting and processed unlimited parallel requests, each triggering a database command that consumed server resources.

Beginner
7. 7

Breaking the Limits: Exploiting a Race Condition to Bypass Free P

Likely the endpoint-creation limit was checked and enforced without an atomic lock, so concurrent requests all passed the check before any creation was recorded.

Beginner
8. 8

How a YouTube Recommendation Led Me to Claim Free Coins Twice

The eligibility check and the claim-counter update were not atomic, leaving a time-of-check to time-of-use window.

Beginner

## Guides and techniques

The best explainers, cheat sheets and technique posts on Race condition, from around the web.

- PZ ![](https://bugbounty.wiki/logos/projectzero.google.webp) 

Testing race conditions with memory access tracing and stack-based delay injection

Project Zero explains using memory access tracing and stack based delay injection to reliably trigger and test race condition bugs.

 Technique Project Zero 8 Sep 
- PN ![](https://bugbounty.wiki/logos/portswigger.net.webp) 

How to build custom scanners for web security research automation

James Kettle explains how to build custom scanners for under-researched attack classes, using web race conditions as the worked example.

 Methodology portswigger.net 3 Oct 2023 
- YC ![](https://bugbounty.wiki/logos/yeswehack.com.webp) 

Concurrency exploits: The ultimate Bug Bounty guide to exploiting race condition vulnerabilities in web applications

Covers race condition exploitation using last-byte synchronisation and single-packet attacks with Turbo Intruder, plus mitigation advice.

 Explainer yeswehack.com 26 Sep 2025 
- BD ![](https://bugbounty.wiki/logos/blog.doyensec.com.webp) 

A Race to the Bottom - Database Transactions Undermining Your AppSec

Shows how overlooked database transaction isolation causes race conditions that undermine application security logic.

 Explainer blog.doyensec.com 11 Jul 2024 
- CM ![](https://bugbounty.wiki/logos/cyberw1ng.medium.com.webp) 

Detecting and exploiting limit overrun race conditions with Burp Repeater

Shows how to detect and exploit limit overrun race conditions using Burp Repeater's parallel send feature.

 Technique cyberw1ng.medium.com 9 Jul 2024 

## Highest paid

The biggest public bounties for Race condition.

- AM ![](https://bugbounty.wiki/logos/apple.com.webp) 

lateralus (CVE-2023-32407) - a macOS TCC bypass

 Apple (macOS) Write-up 

$30,500 
- GC ![](https://bugbounty.wiki/logos/chrome.google.com.webp) 

Inappropriate implementation in DevTools (CVE-2024-7017)

 High Google Chrome Advisory 16 Jul 2024 

$20,000 
- SH ![](https://bugbounty.wiki/logos/shopify.com.webp) 

Ability to bypass partner email confirmation to take over any store given an employee email

 Critical Shopify HackerOne 7 Feb 2018 

$15,250 
- RG ![](https://bugbounty.wiki/logos/riotgames.com.webp) 

Van1338: Design Flaw in Riot Vanguard: $6,000

 Riot Games Write-up 22 Sep 2023 

$6,000 
- CO ![](https://bugbounty.wiki/logos/cosmoslabs.io.webp) 

Race condition in Tendermint’s StarPort

 Cosmos Write-up 

$5,000 
- MW ![](https://bugbounty.wiki/logos/microsoft.com.webp) 

CVE-2023-38146: Arbitrary Code Execution via Windows Themes

 Microsoft (Windows) Write-up 

$5,000 
- CO ![](https://bugbounty.wiki/logos/cosmoslabs.io.webp) 

Race condition in faucet when using starport

 Critical Cosmos HackerOne 26 Jul 2022 

$5,000 
- IB ![](https://bugbounty.wiki/logos/internetbugbounty.org.webp) 

Time-of-check to time-of-use vulnerability in the std::fs::remove_dir_all() function of the Rust standard library

 High Internet Bug Bounty HackerOne 24 Mar 2022 

$4,000 

## Newest reports

## Techniques

- Limit overrun 545
- Single-packet race attack 144

Reports disclosed per year Peak 2026: 774

2009 2026

Reports disclosed per year

| 2009 | 1 |
| --- | --- |
| 2010 | 1 |
| 2013 | 8 |
| 2014 | 1 |
| 2015 | 10 |
| 2016 | 27 |
| 2017 | 40 |
| 2018 | 32 |
| 2019 | 31 |
| 2020 | 74 |
| 2021 | 58 |
| 2022 | 115 |
| 2023 | 127 |
| 2024 | 152 |
| 2025 | 236 |
| 2026 | 774 |

## Where it turns up

- Chromium 183
- Linux kernel 179
- Solidity / EVM 92
- Node.js 58
- Go 48
- iOS 34
- Python 29
- Android 29
- Java 28
- Firefox 21

## Programs that disclosed the most

- MI ![](https://bugbounty.wiki/logos/microsoft.com.webp) Microsoft 365
- GC ![](https://bugbounty.wiki/logos/chrome.google.com.webp) Google Chrome 171
- ZD ![](https://bugbounty.wiki/logos/zerodayinitiative.com.webp) Zero Day Initiative 167
- AP ![](https://bugbounty.wiki/logos/apple.com.webp) Apple 67
- MO ![](https://bugbounty.wiki/logos/mozilla.org.webp) Mozilla 31
- OO ![](https://bugbounty.wiki/logos/openclaw.github.io.webp) openclaw/openclaw 23
- CU ![](https://bugbounty.wiki/logos/curl.se.webp) curl 13
- HA ![](https://bugbounty.wiki/logos/hackerone.com.webp) HackerOne 12
- SM ![](https://bugbounty.wiki/logos/samsung.com.webp) Samsung Mobile 10
- GS GitHub Security Lab 8

© 2026 bugbounty.wiki
