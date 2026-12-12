# The economics of our own record

Eleven filings, ten adverse outcomes, one accepted and unpaid. What the pattern says about the classes we chose, with the
arithmetic.

**Record as of 2026-12-06** (`_shared/FILING-RECORD-2026-12-06.md`, `_shared/REJECTION-AUTOPSY-2026-12-06.md`, both
verified against live Gmail and the Zoho portal on that date). Prices read 2026-12-07. **The per-submission ledger, with each verdict in the programme's own words and the three
answers that arrived on 2026-12-08, is `_knowledge/economics/LEDGER-2026-12-08.md`.** This file keeps the arithmetic;
that one keeps the rows.

## 1. The record, counted

| State | Rows |
| --- | --- |
| Sent, final verdict verified | **11** |
| Sent, no final verdict verified | 8 |
| Intigriti final verdict unverified | 3 |
| Sent, bounced, never delivered | 1 |
| Not sent, still open or held | 13 |
| Dropped or closed before filing | 3 |

Of the eleven verified answers: **3 duplicate, 5 rejected, 2 Not an Issue, 1 vendor-confirmed reproduction and fix.**
That is ten adverse and one accepted. **Money received: $0.** No payout is evidenced on any row.

## 2. What we filed, by class

| Row | Programme | What it was | Class | Verdict | Price at that programme |
| --- | --- | --- | --- | --- | --- |
| S-016 | OKX (HackerOne) | Cardano `VerifyMessage()` accepts a signature from a key unrelated to the claimed address | crypto / verification bypass | duplicate of #3982920, 4 minutes after filing | $0 for a duplicate |
| S-017 | OKX (HackerOne) | `VerifySimpleForBip0322` skips the signature check for P2PKH | crypto / verification bypass | duplicate of #3740178 | $0 |
| S-018 | OKX (HackerOne) | `VerifySimpleForBip0322` (P2WPKH) derives the script from the supplied key | crypto / verification bypass | duplicate of #4008893 | $0 |
| S-020 | Patchstack | NETOPIA 1.4.4 keeps the merchant private key at a path built from public facts | information disclosure | rejected, rule 4.2; appeal answered, AC:H stands, 4.12 | $125 to $250 if accepted at 1K-5K installs |
| S-021 | Patchstack | Live Sales Notifications reads customers' order details | broken access control | rejected, rule 3.9: "not significant enough" | $125 to $250 |
| S-022 | Patchstack | Express Checkout PayPal marks a pending order paid without payment | business logic / payment tampering | rejected, rule 3.9: "not an accepted vulnerability type" | $0 for this class |
| S-023 | Patchstack | HitPay cancels other customers' unpaid orders through the public return URL | broken access control | rejected, rule 3.9: "only changes an order status" | $0 for this class |
| S-024 | Patchstack | Essential Real Estate publishes other users' draft listings | broken access control | rejected, rule 3.9: "only changes a post's status" | $125 to $250 |
| S-025 | Brainstorm Force (direct email) | Spectra Blocks ability returns every private, draft and pending post to a Contributor | missing authorization | **reproduced, fixed in 1.0.17.1, verified 2026-12-04** | $0: no bounty programme on the route |
| Z-01 | Zoho (portal) | not recorded in the estate | not recorded | Not an Issue, bounty not eligible | not published |
| Z-02 | Zoho (portal) | not recorded in the estate | not recorded | Not an Issue, bounty not eligible | not published |

Three rows of that table are worth staring at:

- **Three of eleven are duplicates in one library, and two of them are one function.** S-017 and S-018 are the same
  function, `VerifySimpleForBip0322`, filed six minutes apart, and each was a duplicate of a *different* earlier
  report. S-016 is a different function in the same library, `VerifyMessage`, and a duplicate of a third. Reading the
  three as one function overstates the overlap and understates the gate's failure: two functions, three reports, three
  prior disclosures. The duplicate gate we built searches
  the web, not the programme's own disclosed reports on the same function.
- **Two rows cannot be classified from our own record.** Z-01 and Z-02 carry an id, a verdict and nothing else. The four
  later Zoho rows in the same batch are attachment read, missing authorization and delete-on-attachment; what Z-01 and
  Z-02 were is not written down anywhere in the estate, and this file will not guess.
- **The one accepted report earned nothing**, because it went by email to a vendor with no bounty programme. It is the
  only technically clean result in the record and it is worth $0.

## 3. The arithmetic

| Measure | Value |
| --- | --- |
| Submissions with a verified answer | 11 |
| Accepted | 1 (9.1%) |
| Paid | 0 |
| Realised revenue | **$0** |
| Ceiling if every one had been accepted at the average for its class | **$2,185 to $2,810** (5 Patchstack at $125-250, 2 Intigriti at $780, 3 OKX duplicates at $0, 1 direct at $0; Zoho excluded because no payout is published) |
| What eleven submissions are worth at each programme's published rate per submission | WordPress core $132, Patchstack $311, Superdrug $588, Wordfence $1,121, GitLab $1,457, Shopify $7,145 |

Read the last row carefully, because it is the whole argument. **Eleven submissions are worth about $7,100 at Shopify's
published rate and about $130 at WordPress core's.** Our eleven earned zero, which is worse than every one of those
rates, and the gap is not explained by bad luck: it is explained by what we filed and where.

## 4. The pattern, stated plainly

**1. We filed the classes whose price is set by a significance rule, not by a technical bar.** Four of the five Patchstack
rejections are one defect in the write-up: each proved that a status changed and stopped there. The programme's rule 3.9
is a significance rule, so a report has to name what the victim loses. "An order says paid", "an order is cancelled", "a
draft is published" are all status changes, and the reviewer said so in one sentence each time. The fifth, S-020, lost on
one unknown value (a Seller Account ID inside a filename) and the appeal answered with reasoning instead of removing the
unknown.

**2. We filed where the same class pays least.** A broken access control finding on a 3,000-install WordPress plugin pays
$125 to $250 at Patchstack. The same class on a large SaaS pays a medium average of $1,385 at GitLab, $3,956 at Shopify
and $644 at OKX. We filed five at the programme that pays $125 to $250 for that class - two of those five were classes it does not pay
for at all - and none at the others. The class was not wrong. The
programme was.

**3. We have never filed the classes that pay.** In eleven filings: zero injection, zero SSRF, zero session finding, zero
account-takeover chain. Those are the classes priced at $4,000 to $24,000 in
[PAYOUT-CURVE.md](PAYOUT-CURVE.md). The nearest miss is Aiven's Valkey SSRF, which is written, has a video and
screenshots, and is parked on a duplicate check that returned UNKNOWN-CLOSED. It has never been filed.

**4. The duplicate rate is the cost of not reading the programme's own history.** 3 of 11 (27%) were duplicates, all three
on a surface where the prior reports were visible to the programme and, in one case, already public. One search of the
disclosed reports for the function name would have prevented all three.

**5. Our primary programme accepts 6.9% of submissions and decides in three weeks or more.** Superdrug's own page: 714
submissions, 49 accepted, average payout $780, average time to decide +3 weeks. We have four filings there and $0. That
is the lane with the most hours invested and the least returned, and the acceptance rate says the hours were spent
against a 14-to-1 rejection ratio before any judgement about our write-ups.

## 5. What would have to change, as rules with numbers

| Rule | The number behind it |
| --- | --- |
| **Do not file a report whose impact sentence contains the word "status".** | 4 of 5 Patchstack rejections were exactly that, and rule 3.9 is the clause |
| **Do not file an access-control finding on a component under 10,000 installs unless the class is on the payer's High Threat list.** | $125 to $250 against $1,385 to $3,956 for the same class elsewhere |
| **Search the programme's disclosed reports for the function name before writing.** | 3 duplicates in 11 filings, all preventable |
| **No more than two filings per programme per week until one is accepted.** | 5 Patchstack filings in 9 minutes produced 5 rejections; the second and later ones reused an argument the first had already lost |
| **A finding that reaches an account or moves money outranks a read, and the file should say which one it is.** | the chain is worth a median 6.1x the read on the same programme |
| **Do not count a filing to a route that pays nothing.** | 1 of 11 accepted, $0, and it was the best report in the set |

## 6. What this record cannot tell you

- **Eight sent reports have no verified verdict**, four Zoho rows are still open, and three Intigriti verdicts were
  recorded from our own notes rather than from the platform. The eleven are the answered set, not the sent set.
- **The class of two rows is unknown** (Z-01, Z-02), so the class table above covers 9 of 11.
- **The hours are not recorded anywhere.** No row in the estate carries the time spent. Everything in
  [EFFORT.md](EFFORT.md) is therefore built from filing timestamps and one measured batch, not from a time log.
- **A zero is not a verdict on the class.** S-025 proves the missing-authorization class can be found, reproduced and
  fixed. What the record shows is that the class pays nothing at the programmes we took it to.
