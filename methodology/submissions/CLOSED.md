# CLOSED - every submission a programme has answered, one row each

Built 2026-12-11 from `submissions/LEDGER.md` (26 rows) and `submissions/OUTCOMES.md`. The words of each answer stay in
OUTCOMES.md; this file is the index that makes them countable and sortable by class.

**The rule.** A row exists only where a programme replied. Four of the 26 ledger rows have no reply and are therefore not
here: L-22 (mcp-use, two messages, no answer), L-23 (Homebase, no intake, closed 2026-12-11 with no verdict), L-24
(REDLINE, no programme) and L-25 and L-26 (never delivered). The four open Zoho reports are not closed either: an
acknowledgment is not a decision, and they sit in OUTCOMES.md as unread, never as zero.

**Paid so far: $0 across 17 answered submissions.**

| Ledger | Target | Class card | What was submitted | What the programme said | Reward | Answered | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| L-01 | Mattermost (Bugcrowd) | WEBHOOK-CREDENTIAL-READ | team member reads a public playbook's incoming webhook URL | Not applicable, $0: the URL is retrievable because the playbook is public, and making it private is the programme's mitigation | $0 | by 2026-12-07 | `OUTCOMES.md` O-16; screenshot Telegram `80118909` |
| L-02 | Mattermost (Bugcrowd) | IDOR-CROSS-TENANT-READ | Playbooks status-updates read of a private channel | Not applicable and marked duplicate of a prior report | $0 | 2026-12-07 12:44 GMT+0 | `OUTCOMES.md` O-17 |
| L-03 | Superdrug (Intigriti) | IDOR-CROSS-TENANT-READ | cross-application access via App ID manipulation | Informative, withdrawn at his request | $0 | 2026 (mail `19d3daa2cd5954ff`) | ledger L-03 |
| L-04 | Superdrug (Intigriti) | ANON-READ | publicly reachable Swagger UI and OpenAPI spec on the UAT API | closed out of scope; **verdict unread**, behind the Intigriti login | $0 | mail `19ffab183d383294` | ledger L-04; OUTCOMES O-02 |
| L-05 | Superdrug (Intigriti) | SECRET-IN-CLIENT-BUNDLE | live NHS API keys in the production Video GP frontend bundle | closed out of scope; **verdict unread** | $0 | mail `1a1cb1549e6378dd` | ledger L-05; OUTCOMES O-03 |
| L-06 | Superdrug (Intigriti) | BUSINESS-LOGIC-STATE | unauthenticated loyalty member records by last name, date of birth and postcode | Informative: intended functionality, already reviewed by the programme team (verbatim in OUTCOMES O-15) | $0 | 2026-12-06 08:32:11 | `OUTCOMES.md` O-15 |
| L-07 | OKG (HackerOne) | no card (crypto verification) | Cardano VerifyMessage accepts signatures from unrelated keys | Duplicate of #3982920 | $0 | 2026-11-09 onward | ledger L-07 |
| L-08 | OKG (HackerOne) | no card (crypto verification) | VerifySimpleForBip0322 skips the signature check for P2PKH | Duplicate of #3740178 | $0 | 2026-11-20 onward | ledger L-08 |
| L-09 | OKG (HackerOne) | no card (crypto verification) | P2WPKH script derived from the supplied key instead of the claimed address | Duplicate of #4008893 | $0 | 2026-11-20 onward | ledger L-09 |
| L-10 | wordpress-plugins (Patchstack) | SECRET-IN-CLIENT-BUNDLE | NETOPIA 1.4.4 keeps the merchant's private key at a guessable path | rejected, rule 4.2; appeal answered, AC:H stands, out of scope under 4.12 | $0 | 2026-12-02 | ledger L-10 |
| L-11 | wordpress-plugins (Patchstack) | BUSINESS-LOGIC-STATE | Live Sales Notifications 2.3.76 broken access control on order details | rejected, rule 3.9 | $0 | 2026-12-02 | ledger L-11 |
| L-12 | wordpress-plugins (Patchstack) | BUSINESS-LOGIC-STATE | Express Checkout PayPal 1.9.6 marks a pending order paid without payment | rejected, rule 3.9 | $0 | 2026-12-02 | ledger L-12 |
| L-13 | wordpress-plugins (Patchstack) | BUSINESS-LOGIC-STATE | HitPay 4.2.1 cancels other customers' unpaid orders via the return URL | rejected, rule 3.9 | $0 | 2026-12-02 | ledger L-13 |
| L-14 | wordpress-plugins (Patchstack) | BUSINESS-LOGIC-STATE | Essential Real Estate 5.4.0 publishes other users' draft listings | rejected, rule 3.9 | $0 | 2026-12-02 | ledger L-14 |
| L-15 | Zoho (portal) | PARENT-ID-IGNORED-WRITE | Invoice task delete ignores the project in the URL | Not an Issue, bounty not eligible | $0 | by 2026-12-09 | ledger L-15 |
| L-16 | Zoho (portal) | PARENT-ID-IGNORED-WRITE | Books task delete ignores the project in the URL | Not an Issue, bounty not eligible | $0 | by 2026-12-09 | ledger L-16 |
| L-21 | Brainstorm Force (direct ticket) | IDOR-CROSS-TENANT-READ | spectra-blocks search route returns other users' private and draft posts to a Contributor | reproduced, fix shipped in 1.0.17.1, verified 2026-12-04, **no payout offered** | $0 | 2026-12-04 | ledger L-21; mails `1a23a5cc965e1542`, `1a23fdafd12ebe10` |

**What the table shows without interpretation.** 17 answers, 3 duplicates, 5 rule rejections, 2 out of scope (one
unread), 2 informative, 3 not applicable, 2 not an issue. One valid finding, fixed upstream, paid nothing. No row has a
non-zero reward.

## Closed at the gate, never filed

Two candidates were closed on 2026-12-11 after the duplicate pass, before any report was written. They are not programme
answers and carry no reward column: they are here so the record shows a decision, not an omission.

| Candidate | Programme | Why it is closed | Closed | Source |
| --- | --- | --- | --- | --- |
| mcp-aiven write blocklist bypass | Aiven | duplicate on three independent grounds, any one sufficient: the vendor fix trail, the CVE and writeup searches, and the programme's own permission-model sentence plus a scope failure | 2026-12-11 | the lane's own two duplicate checks, kept beside the index file |
| spectra-blocks search route, Contributor reads private and draft posts | Brainstorm Force (direct ticket) | fixed before filing: 1.0.18 shipped 8 December 2026 and does fix the route, and it is the same candidate as row L-21, reproduced and fixed, no payout offered | 2026-12-11 | `OUTCOMES.md` O-14; the plugin's 1.0.18 changelog and code |
