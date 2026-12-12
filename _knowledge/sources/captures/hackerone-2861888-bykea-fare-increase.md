fetched 2026-12-10 from https://hackerone.com/reports/2861888

HackerOne #2861888, Bykea - ability to increase any customer's offered fare (broken access control). Captured as text from the report page (the page is client-rendered; this is the
rendered summary and timeline). This capture supports the `BUSINESS-LOGIC` class file: a price field the caller controls.

[1] Bykea | Report #2861888 - Ability to increase any customer offered fare (BAC) | HackerOne — hackerone.com (2024-11-23)
https://hackerone.com/reports/2861888

Bykea | Report #2861888 - Ability to increase any customer offered fare (BAC) | HackerOne

Ability to increase any customer offered fare (BAC)

Summary by Bykea

A business logic flaw was discovered by @grassye that allowed a malicious passenger or driver (acting as a passenger) to increase the fare of another customer’s ride without their involvement. By chaining two unauthenticated endpoints `GET /v1/config?trip_id=XXX` to generate a hash, and `PUT /v1/bidding` to place a forged bid an attacker could cause an inflated fare to appear on the driver’s screen.

Although the impacted passenger retains the ability to cancel, this behavior undermines trust, introduces potential for conflict, and highlighted a lack of authorization check in the backend logic.

Timeline 

grassye

 submitted a report to Bykea.

November 23, 2024, 6:31am UTC

November 23, 2024, 6:31am UTC

grassye 

Resolved

Severity

Medium (4 ~ 6.9)

Disclosed

June 13, 2025, 4:52am UTC

Weakness

Insecure Direct Object Reference (IDOR)

Bounty

Total reward
