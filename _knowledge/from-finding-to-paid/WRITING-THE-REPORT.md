# Writing the report

**Read the programme's own terms first when it has an entry in `_shared/SUBMISSION-RULES.md`.** Those are the terms that
can end the account rather than the report: Firo's entry (SR-01) makes undisclosed AI use and a reference to code that
is not in `master` grounds for a permanent ban across every identity the submitter is known to use.


The stage that lost the most money. Eleven answered filings: three duplicates, five rejections, two Not an Issue, one accepted and unpaid. Four of the five rejections are one defect in the write-up, and it is the same defect four times: **the report proved that a state changed and stopped there.**

This file is built from those four, from the one rejection that was an argument rather than a missing test, and from the reports we hold that a triager could act on without us.

## 1. The four rejections, in the reviewer's own words

Quoted from `_shared/REJECTION-AUTOPSY-2026-12-06.md`, which carries the mail id for each. Patchstack rule 3.9 is a significance rule: a report has to name a loss.

| Row | What the report claimed | What the reviewer said | The sentence the report did not have |
| --- | --- | --- | --- |
| S-021 | Live Sales Notifications 2.3.76 reads customers' order details: names, locations, products | "The report only reads customers' order details such as names, locations and products, which is not significant enough to be accepted." | What the victim loses when a stranger has their name, town and order. The report listed fields instead of naming a loss |
| S-022 | Express Checkout PayPal 1.9.6 marks a pending order paid without payment | "Marking a pending order as paid without paying for the goods is payment tampering on an order, which is not an accepted vulnerability type." | The attacker receives goods against an order that says paid. The report claimed integrity of a status field |
| S-023 | HitPay 4.2.1 cancels other customers' unpaid orders through the public return URL | "Cancelling other customers' unpaid orders through the public return URL only changes an order status, which is not sensitive enough to be accepted." | The whole impact was the status flip. If there is no consequence beyond it, this is a hardening note, not a report |
| S-024 | Essential Real Estate 5.4.0 publishes other users' draft listings | "Publishing other users' draft listings only changes a post's status and reveals unpublished content, which isn't significant enough to be accepted." | The one part with a victim cost, the unpublished content, was stated as a side effect. It was the finding |

The pattern is not that the reviewers were harsh. Each sentence names exactly what the report left out: a victim, a loss, or a next step for the attacker. In all four, the technical work was done and the write-up stopped one paragraph short of the thing the clause is about.

**The one that was different.** S-020, NETOPIA 1.4.4 keeping a merchant private key at a path built from two public facts. It lost on a single unknown value, a Seller Account ID inside the filename. The reviewer asked one question: is that identifier derivable without merchant-private data? The appeal answered with reasoning about repeatability. The verdict: "the AC:H assessment remains unchanged, report stays rejected as out of scope under rule 4.12." A narrow question deserves the specific answer, and here the specific answer did not exist. That is not a writing failure; it is a finding that was one measurement short, and the honest move was to say so.

## 2. The structure that survives triage

Seven parts, in this order. The model is our own `programmes/aiven/findings/valkey-migration-host-filter/REPORT.md`, which is the best-structured report in the estate and has not been filed yet.

**1. A title that states the boundary crossing, not the class.** Aiven's: "the migration host filter blocks localhost by name but accepts the cloud metadata address, and the service dials what it accepts." That title carries the asset, the asymmetry and the consequence. "SSRF in Aiven Valkey" carries none of them and reads like the duplicate it might be.

**2. Impact, in the first three lines: who is harmed, what it costs, what an attacker does next.** Aiven's opens: "An authenticated Aiven customer with a free account sets one field ... the API accepts it, the service dials it from the instance's own network, and the platform reports back the first bytes the target answered with." A triager can decide the severity from that paragraph alone, which is the point.

**3. The limit of the claim, stated by you before the reviewer states it.** Aiven's: "What the attacker does not get, and this is why it is not rated higher: the migration client speaks RESP, and it surfaces only the target's first bytes ... There is no cross-tenant read and no data exfiltration here." `WORKING-STANDARD.md` rule 5 makes this a test: find the sentence that limits your own claim. A report that only argues for itself is marketing, and a reviewer reads it as an attempt.

**4. The exclusion you expect to meet, named up front.** If the programme has a rule that could close this (a significance clause, an out-of-scope class, a severity cap), say which one and why the finding clears it. Naming it first does two things: it shows you read the programme's rules, and it stops the reviewer from discovering the objection for you. S-020's reviewer found the unknown value; the report had not named it.

**5. The control that makes the result readable.** Aiven's filter table is the whole argument in five rows: `127.0.0.1`, `127.0.0.2`, `localhost.localdomain`, `::1`, `127.1`, `0x7f000001`, `2130706433` all rejected with their exact error strings; `169.254.169.254`, `10.0.0.1`, `0.0.0.0`, `metadata.google.internal`, `localtest.me` all accepted. A closed port returns a different string (`Can't connect to the migration source`), which separates "the address is reachable" from "the address is filtered". One request, one variable changed, and the reviewer can see the boundary rather than take your word for it.

**6. A reproduction a triager can follow without you.** A script that takes the target as an argument, asserts the claim, and exits 0 only if it holds; then the same steps by hand, with the exact requests. Aiven's `repro.sh` runs in stages (`create`, `wait`, `migration`, `filter`, `delete`, `summary`) and deletes the service before it exits. A triager who can run it in five minutes is a triager who does not need a call.

**7. The band argument in one line, with its vector.** Aiven's: "P3 ... `CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:L/I:N/A:N` = 4.9, which sits at P3 in the Tier 1 band ($1,650-$4,620)." One line, one vector, one band. If the programme prices by VRT rather than CVSS, argue the VRT row instead; Mattermost's MM5 does exactly that and states why it is not the inherited row.

## 3. "I found this" versus "this is what it lets someone do"

The left column is what the reports said. The right column is the sentence each one was missing, written here as an illustration of the shape (**J**): where the autopsy gives a "single change" verbatim it is quoted in section 1, and the sentences below are constructed to show what the consequence reads like, not recovered from the filings.

| As filed | What it had to say instead |
| --- | --- |
| "`VerifyMessage()` does not verify that the signing public key corresponds to the claimed address" (S-016) | "Any key signs for any address, so a wallet integration that trusts this function accepts an authorisation its user never gave." The consequence, not the missing check |
| "A pending order can be marked as paid without paying" (S-022) | "The attacker receives goods against an order that says paid." File a payment-flow defect only when the attacker ends up with goods or money, never when they end up with a status |
| "Cancelling other customers' unpaid orders through the public return URL" (S-023) | The same test as S-022. If the only impact is that a status changed, the finding is a hardening note and the programme said so in one clause |
| "Publishing other users' draft listings" (S-024) | "Unpublished content is readable and can be published by a stranger." The unpublished content was the finding; it was written as a side effect |

A practical test before sending: **if the impact sentence contains the word "status", the report is not ready.** Four of five Patchstack rejections were exactly that sentence, and rule 3.9 is the clause that caught them.

## 4. The strongest public writeups we hold, and why they are the model

All four are in `_knowledge/sources/SOURCES.md` with a capture under `_knowledge/sources/captures/`. Grades are the register's: **O** means one organisation published it and nobody independent checked it, which is what a writeup is.

| Source | What it does that our rejected reports did not |
| --- | --- |
| **S32**, "Validation Endpoint, to Production Credentials", leoelsolh.com, 2026-10-26 | The title is the consequence and the whole piece is the path from a low-value endpoint to production credentials. The boolean oracle is the control: the same request twice, one character changed. It never asks the reader to believe a severity |
| **S6**, "Read other users orders via CDN Caching", dev.to, 2023-12-05 (CVE-2023-37486) | One request, one header (`cache-control: public, max-age=120`), the annotation that causes it, and the fixed versions (2205.14 / 2211.9). A triager can reproduce it and check the fix without contacting the author |
| **S14**, HackerOne #3966705 Essity (mirror, report 2026-08-24) | The full request sequence: token request body, introspect under Basic, `GET /occ/v2/{bs}/catalogs?fields=FULL`, and the `ROLE_ADMINGROUP` claim in the JWT that proves the privilege obtained. The evidence is the response, not the argument |
| **S40**, HackerOne #592803 WooCommerce Points and Rewards, 2019-05-30 | The nearest public report to our S-022 and S-023 shapes. What it records is value obtained, points credited on a status that does not imply payment, rather than the status flip. That is the difference between a report about a field and a report about a loss |
| **Our own** `programmes/aiven/findings/valkey-migration-host-filter/REPORT.md` | The internal standard: title as boundary crossing, impact in three lines, the limit stated by us, the filter table with negative controls, a repro script that asserts and cleans up, the band in one line |

What these have in common is not length or polish. Each one answers three questions in the first screen: what is wrong, what does it get someone, and how do I check it. None of them asks the reader to accept a claim that the report itself has not tested.

## 5. Before it leaves: the four-question gate

From the autopsy, each answerable in a minute. A report that fails any of them is not sent.

1. **Has this function or class been reported here before?** Search the programme's disclosed reports and the target's own history for the function name, not just the web for the class. Our gate searched the web; three duplicates got through it.
2. **What does the victim lose, in one sentence?** Money, data they are not entitled to see, or an action they cannot undo. If the sentence is "a status changed", it does not clear 3.9 and it does not clear Bugcrowd's equivalent.
3. **Does the exploit depend on a value the attacker must guess?** If yes, show it is derivable without the victim's private data, or file it as hardening and expect nothing.
4. **Is the asset in scope, and has this programme already answered a report from us?** Read the scope table before testing and the earlier close reason before filing again.

## 6. What this cannot tell you

- **We have no accepted bounty report to model on.** The one accepted filing in the record, S-025 (Spectra Blocks, missing authorization, fixed in 1.0.17.1 and verified 2026-12-04), went by email to a vendor with no programme and earned $0. It proves the class can be found and fixed; it proves nothing about what a programme pays for a write-up.
- **The public writeups are grade O.** We read them; nobody verified their claims independently, and none of them tells us what the programme paid.
- **Length, tone and formatting are not measured.** Nothing in the record correlates any of them with a verdict, and this file does not pretend otherwise.
- **The reviewer sentences for S-013 to S-015 do not exist in our mailbox.** Those three Intigriti verdicts are the record's word, not the platform's, so they cannot be used as evidence about write-up quality until someone logs in and reads them.
