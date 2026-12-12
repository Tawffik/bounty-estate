# Gaps: plausible primitives with no public writeup

Ranked by impact if true. Each entry says what is missing, what it blocks, and what would close it: the primitive, the
precondition that would have to hold, what it would be worth, and the capture or measurement that would settle it. These
are the entries with no published shape behind them, which is exactly why they are worth a lane's time: nothing in the
public record tells a defender to look.

Ids `K1`-`K10` and `K37` are permanent and are cited by lanes. `K11`-`K36` are unused at HEAD and are left free, so
that a block landing in that range does not collide with the new entry, which is numbered `K37` for that reason. Every
entry is judgement (J) unless a source is named. `Stack` says which stack file the primitive would land on, so the row
that carries the result is obvious. The last column was added on 2026-12-07 so that every entry names the evidence that
would close it and not only the impact if it holds.

| ID | Primitive | Stack | Why it is plausible | Precondition that must hold | Impact if true | What would close it |
| --- | --- | --- | --- | --- | --- | --- |
| K1 | Cart takeover through ASM `bind-cart` with a token that is not an agent's | asm (row 6) | The operation is documented and shipped in Spartacus, and on the estate we measured the namespace had never been requested; the only ASM evidence there was two `/asm/*` 404s that are not these paths | The ASM webservice accepts a token we can obtain (customer token, guest token, or a client token with the `basic` scope) and binds on the ids it is given | Read and write of any live anonymous cart whose guid is known; a merge into an account; if the customer id is not checked against the token, a cart bound to another customer | A capture or a measurement of the webservice accepting a token we can obtain and binding on the ids it is given; a front door that answers the operation at all would be the first half |
| K2 | SQL injection in an authenticated list API's sort parameter | hybris-occ (row 10) | The CVE is recent, out-of-the-box, and SAP's workaround is to disable sorting, so a storefront that sorts has the parameter. The sort measurement we hold covered the public product search only | An authenticated list endpoint that accepts `sort` (coupons, orders, point history, customer lists) and a build below 2211-jdk21.18 | Read of any table the query can reach on a storefront database that also holds customer and order data; write only where the engine allows stacked statements | An authenticated list endpoint that takes `sort` on a build below 2211-jdk21.18, and one request whose response differs from the same request with the parameter removed |
| K3 | Order history cached publicly, exactly as CVE-2023-37486 describes | hybris-occ (row 3) | The edge caches anonymous API responses for an hour (measured, 2026-12-07), and the cache test there used `users/current/carts`, while the CVE's endpoint is `users/current/orders` | `GET /{bs}/users/current/orders` returns `cache-control: public` with a max-age, and a second unauthenticated fetch inside that window returns 200 | Every order list that passes through the edge inside the window: names, addresses, items, totals | One request to `users/current/orders` with its cache headers, and a second unauthenticated fetch inside the max-age window that returns 200 |
| K4 | Consignment or entry identifiers read across accounts | hybris-occ (row 35) | Order codes are sequential and the API takes them in the path; the checkout object graph has consignment and entry sub-resources with their own numbers | A route that takes a consignment or entry id without re-checking the parent order's owner, plus one id from any order | Partial order data (items, addresses, delivery) for orders whose parent check is the only control | A route that takes a consignment or entry id, plus one id from an order we do not own, with our own order as the control |
| K5 | Points spent twice by racing redemption | hybris-occ (row 31) | The points ledger is a counter, redemption is a two-step read-then-write in most implementations, and the platform already shipped a cart-level race in 2026 (S20) | Two concurrent redemption requests against one balance, and no server-side serialisation on the ledger | Free goods up to the balance, repeatable if the race is reliable | Two concurrent redemptions against one balance with a serial redemption as the control, and a ledger that moves twice |
| K6 | Post-login open redirect through the persisted `redirectUrl` | spartacus (row 27) | The auth state persists `redirectUrl` in browser storage next to the token (S31 V); the platform's own login form had this class at 9.6 (S26 V); Spartacus later sanitised a redirect URL in its payment form (S42 V) | A way for an attacker to set `redirectUrl` (a link parameter the storefront reads) and no origin constraint when it is consumed | Phishing-grade account takeover: the user authenticates on the real site and lands on the attacker's, and the token is in storage on that origin only if script runs there | A setter for `redirectUrl` that a link can reach, and a login that lands on an origin we chose |
| K7 | Customer enumeration through the ASM customer search with a non-agent token | asm (row 7) | The operation exists to return customer records from a partial query (S29 V); one measured deployment sets `asm.search.by.email.or.name.enabled=false`, which suggests someone thought about this surface | A token the ASM webservice accepts on `basic`, and a query parameter that returns suggestions | Name, email and account status for a partial match: the precondition for targeted phishing and for loyalty-record matching | A token the webservice accepts on `basic` and a partial query that returns suggestions |
| K8 | Guest order read where the token is the only control | hybris-occ (row 2) | The API's guest order read takes a code and a token, and the code is a sequence; the storefront's own thank-you page calls it | A route that accepts an order code plus a token and validates the token's format rather than its binding to that order | Any guest order, by code, without an account | An order code plus a token, where a token issued for another order is refused and the order's own is not |
| K9 | Cart guid carried in a marketing or newsletter link | hybris-occ (row 4) | One measured estate already has a newsletter endpoint that takes a guid and gives no oracle, and a share-link minter that is unauthenticated; a guid in a link is a cart credential if it is the cart's | A link that carries the cart guid and reaches a third party (email, analytics, referrer) | Cart contents, and with a write path, cart contents an attacker chose | A link that carries the cart guid to a third party, or a read of a cart by guid alone with no other credential |
| K10 | Data Hub Adapter reachable on the estate | hybris-platform (row 12) | The CVE is a 10.0 with a default authentication client, and Data Hub is a standard extension; nothing in the record says whether it is deployed | The adapter's endpoints reachable from an address the edge admits, and the default client present | Unauthenticated code execution on a Tier 1 estate | A reachable adapter endpoint from an address the edge admits, with the default client present |
| K37 | A stored-value identifier accepted as proof of ownership: a redeem, apply, checkout or transfer flow that takes a card number, voucher code or account identifier from the request and spends or moves the value behind it, with nothing binding that string to the session | classes (C41) | C41 names the primitive and sits at P with no source, so what is missing is the acceptor, not the idea. The identifier is obtainable here: F10 returns the loyalty card number for a name, date of birth and postcode, unauthenticated. A redeem or apply flow has to take the number from the request, because the customer types it, so the shape is ordinary; what is recorded nowhere is a flow that checks the string's format and existence and not the caller's title to it | A state-changing flow that accepts the identifier from the request with no session binding - a redeem, apply, checkout or transfer route that validates the string and not its owner - plus one identifier the caller can obtain (F10's card number, a receipt, or a sequence) | Spend or transfer the stored value behind any identifier obtained: points, a gift-card or voucher balance, another member's card. This is C5 on the Superdrug estate, a card number as proof of ownership, which the plan rejects for one reason only - no knowledge row covers it - and C5 needs no account and no object beyond the number F10 already returns | One capture or measurement of an acceptor: a redeem, apply, checkout or transfer route that takes an identifier the caller does not own and still moves the value, with the owner's own request as the control. A published disclosure of the same shape closes it at the source and moves C41 off P; without one the row stays a reading order |

Two notes on how to read this list. First, the impact column assumes the primitive works as the class implies; none of
these is confirmed on any estate, and K1 and K2 in particular depend on a token we can obtain, which is the part that
decides whether they are worth a run. Second, the list is deliberately short: entries were dropped where a public source
already gives the shape (those are rows in the stack files) or where the precondition cannot exist on the estate the list
was built for (no order code, no voucher, no agent credential).

When one of these takes a result, the result lands on the stack row named in the `Stack` column, and this table keeps the
id with a pointer to where it landed.

## Notes recorded here, not gap entries

Three notes belong beside this list and are not primitives, so they take no `K` id. Each is written in the same shape as
the entries above: what is missing, what it blocks, and what would close it.

**Note 1 - idea keys that hold one or two entries (a corpus question, not a primitive).** *What is missing:* an
`IDEAS/<key>.md` page for the thirty of the corpus's thirty-nine idea keys that carry one or two entries - twenty-three
with one, seven with two - because `scenarios/README.md` writes a page only for a key that reaches three. (The recur
table in that README lists seventeen keys, but nine of the seventeen carry three or more, so the one-or-two group is
thirty; the count is from the `idea:` tags in `scenarios/SCENARIOS.md`, read 2026-12-07.) *What it blocks:* nothing yet,
which is why this is a note and not a gap. It is a merge question: several of the thirty name one mechanism twice, and
every key left at a single entry is a mechanism the corpus has seen once and cannot be searched by. *What would close
it:* one judgement call naming the merges, after which the surviving keys at three or more get their page and the rest
are absorbed into them.

**Note 1 - closed 2026-12-07.** *What was missing:* the count of one-or-two-entry idea keys and the merge review behind it. *What closed it* (`_shared/patches/2026-12-07-note1-idea-key-merge-review.md`): All 73 scenarios were read by title, class and precondition: 39 keys, 9 at three or more, 30 at one or two, and **28 of the 30 are distinct mechanisms**, so merging cannot reduce the group to the nine that carry a page. One merge applied: `array-parameter-splits-the-payload` folded into `request-value-reaches-a-query` (identical class, same mechanism, the array is the delivery). One offered and left to the corpus lane with the reason to refuse it: `host-header-becomes-destination` into `server-fetches-a-url-the-caller-chose`. What remains is not a merge question but a rule question - a page per key at three entries leaves 28 pages owed for single-entry keys - and that rule is now applied in `scenarios/README.md`: a page is owed at three entries or when a lane's measurement cites the key, and the key is otherwise the tag that finds the mechanism. Only the offered merge stays open, and it is the corpus lane's to accept or refuse with a reason.

**Note 2 - crypto, mobile and agent/LLM are thin (a corpus question, not a primitive).** *What is missing:* entries.
The corpus holds four crypto scenarios, three mobile (plus two API entries) and two agent/LLM, inside seventy-three
scenarios across ten domains; `scenarios/README.md` states those three counts itself, under "Gaps, stated rather than
padded". *What it blocks:* a lane working a crypto, mobile or agent surface has almost nothing in the library to aim, so
it is back to the vendor's own documentation for a shape. The reason is the filter, not the field: most published
material in those three is a scanner finding (a weak cipher suite) or a lab demonstration, and neither passes the second
test, which requires a request or an observable rather than a description of a class. *What would close it:* a
first-party disclosure with a request in it - the mobile entries came from one vendor's component writeups and one
platform's disclosed reports - or an entry admitted from a summary and marked `programme summary only` on its source
line.

**Note 3 - closed 2026-12-07: both CVEs are sourced and admitted.** *What was missing:* two CVE entries the corpus wanted and could not source - Citrix Bleed and the ExifTool writeup - because the advisory and the writeup did not load. *What closed it:* both loaded on 2026-12-07 and are admitted at grade V and O in `scenarios/CVES.md` as CVE-2023-4966 (from the Cloud Software Group bulletin CTX579459, `S98`) and CVE-2021-22204 (from the devcraft.io writeup, `S99`, with the CVE record `S100` for the affected range). The entry count went from 5 to 7. The ExifTool pick is labelled in `_shared/patches/2026-12-07-note3-two-cve-entries.md`: CVE-2021-22204, not CVE-2022-23935, and the corpus lane can substitute if the other was meant.

**Note 4 - closed 2026-12-09: two class files were missing, not three.** *What was missing:* three class files were
recorded as absent on 2026-12-09 - cross-site scripting, template injection and upload - because the class axis had
rows for the first and the third (`C66`, `C67`) and no file in `_knowledge/classes/knowledge/` to hold them.
*What closed it:* `XSS.md` and `UPLOAD.md` were written the same night from `C66`, `C67` and their sources, with the
measurements and the gaps each of them states. Template injection was not missing: it is `INJ-1` and `INJ-2` in
`INJECTION-FAMILY.md`, and a separate file for template injection was considered and refused on 2026-12-09, because moving those two
rows out would leave the family file's LFI, RFI and header-injection rows without the file that carries their
falsifier. The count of missing class files was two, and the tree now says so here rather than only in a report.

**Note 5 - 127 finding and report files cite no library row, and 127 is the debt rather than a percentage.** *What is
missing:* a row in the record of a finding or a report. `scripts/finding-cite.py` reads the 130 markdown files under the findings
and reports directories of each programme; 3 of them name a row and the other 127 predate the rule, so the gate
passes them as grandfathered instead of retro-citing them. The strength-audit lane's wider reading is 200 of 203, and the
difference between the two figures is the file set and not the finding: that denominator adds the notes directory beside
those two, which
the rule's two globs never covered (207 files on the same day). *What it blocks:* a reader cannot tell from a finding
whether it came out of a row a lane read or out of a rediscovery, and a library whose use cannot be seen in the findings
cannot be said to have changed what the hunt did. *What would close it:* each of the 127 read once by the lane that owns
the file and either given the row it actually exercises or declared out of the library's scope, one line each. A
percentage cannot close it: the denominator moves with the rule, and a number that only looks better under a rule chosen
after the fact is worth less than the debt it hides.

## Four ids the estate has settled, and what settled each

This file's own contract says a result leaves the id in place with a pointer to where it landed. The four below were
cited as dead in the programme record on 2026-12-07 with a pointer that named no run. Each note here names the run, the
attempt or the rule behind the closure, and says plainly where there is no run of its own. Written 2026-12-09 by the
class knowledge lane, which took this file for the pass because the lane named in `LANES.md` line 40 is gone.

**K1 - closed 2026-12-07, on three recorded refusals rather than an attempt file.** *What was missing:* the ASM
webservice accepting a token we can obtain and binding a customer to an anonymous cart. *What closed it:* the
application's own 9-byte `Not found` at the ASM root, `404 UnknownResourceError` under `/api/v2/sd` with a valid token,
and no mapping at `www.` - recorded on superdrug, 2026-12-07, in the programme's dead list for that date ("Also closed
earlier today", the K1 row) and in the live-leads page the daily lane keeps. The subject is not deployed, so there
is no attempt file for it: the closure rests on those three answers and on nothing else. The programme's own knowledge
record for that date carries the same closure as MEASURED-NOT-A-FINDING.

**K3 - closed 2026-12-07, on the orders route measured twice.** *What was missing:* `users/current/orders` answering with
`cache-control: public` and a second unauthenticated fetch inside the window returning 200. *What closed it:* the
`public, max-age=3600` sits on the **401**, not on the 200, and the 200 for the same URL in the same session carries
`no-cache` - the control in the dead list's "Also closed earlier today" K3 row - and the route was measured again with
three arms two seconds apart on superdrug, 2026-12-08, over
`GET /api/v2/sd/users/current/orders?fields=DEFAULT&sort=...`. The fixture was empty, which the closure states rather
than hides: no data rode the directive because there was none to ride it.

**K7 - not closed by a run, and this note says so.** *What was missing:* customer enumeration through the ASM customer
search with a non-agent token. *What settles it:* the programme's own exclusion covering username and email
enumeration, plus K1's measurement that the ASM webservice is not deployed on any reachable front door. It is dead on
the estate by rule and by a neighbouring measurement, not by a test of its own, and a lane should not read the id as a
measured negative. The estate map for that programme carries the same reading.

**K9 - closed 2026-12-07, on the cart-id read recorded in the programme's own run log.** *What was missing:* the cart
guid carried to a third party in a marketing or newsletter link and acting as the cart's credential. *What closed it:*
a cross-account cart read by cart id, recorded on superdrug, 2026-12-07, answering **403**, which the estate map cites
as the C9 measurement and as the measurement that already covers K9. The guid is not a credential on this estate, so
the link question has nothing to leak.

## The seven ids still open, each with a lane on it

Every entry above keeps its id and its precondition. This table adds the two things a reader needs to know whether
anyone is coming: who runs it, and what the next request is. Both are read off the entry's own `What would close it`
column, and the owner is the lane `_knowledge/LANES.md` gives attempt work to, because every one of these
closes with a request on a host.

| Id | Owner lane | Next step | Closed by |
| --- | --- | --- | --- |
| K2 | Daily attempts lane, `agent-01M9B7M82DERYXX22BT7469J88` | one authenticated list endpoint on a build below `2211-jdk21.18`, the same request with `sort` added and with it removed, the two responses compared. The public search sort is already closed in the dead list (row 10) and does not carry here | one request whose response differs from the same request with the parameter removed |
| K4 | Daily attempts lane, `agent-01M9B7M82DERYXX22BT7469J88` | a consignment or entry id route, with an id from an order we do not own and our own order as the control in the same minute | a 200 on the other account's consignment with the owner's 200 beside it |
| K5 | Daily attempts lane, `agent-01M9B7M82DERYXX22BT7469J88` | two concurrent redemptions against one balance, with a serial redemption as the control and the ledger read before and after | a ledger that moves twice for one balance, against a serial run that moves it once |
| K6 | Daily attempts lane, `agent-01M9B7M82DERYXX22BT7469J88` | a setter for `redirectUrl` that a link can reach, then a login that lands on an origin we chose | a login on the real site landing on our origin with the token usable there |
| K8 | Daily attempts lane, `agent-01M9B7M82DERYXX22BT7469J88` | an order code plus a token, where a token issued for another order is refused and the order's own is accepted | the pair of answers, not the 200 alone |
| K10 | Daily attempts lane, `agent-01M9B7M82DERYXX22BT7469J88` | a Data Hub adapter endpoint reached from an address the edge admits, with the default client present | any answer from the adapter at all is the first half; the default client authenticating is the second |
| K37 | Class axis lane, `agent-01M9B79Z3HM90N23HW4F5MJYD5` | a published disclosure of an acceptor that takes an identifier the caller does not own and moves the value behind it, which moves `C41` off `P`; or the measurement of one on the estate, which lands on the stack row the `Stack` column names | one capture of an acceptor, with the owner's own request as the control |

**Note 6 - six classes the library cannot yet recognise, found by reading all 130 finding and report files against it.** *What is missing:* a row for each of these, and each is a class a lane would miss on a real target rather than a gap in the filing. (1) No session-lifecycle row: nothing covers a session that outlives sign-out, is not revoked on a password change, or is honoured after the account is removed. (2) No signature or proof-binding row: nothing covers a token whose signature covers a field the consumer does not read, or a proof bound to the wrong object. (3) No row for authorization decided by knowledge of a person's own data: a handler that admits a caller because they can name their own record - the class one programme closed as intended behaviour, so the hole sits exactly where a vendor told us the behaviour is by design. (4) No escape-off template row: nothing covers a template that is safe only because the current caller escapes its input, so the same sink is a finding under a different caller. (5) No row for a coarse capability standing in for an object-level one: a role check where the object check belongs, which is the shape that reads as protected in the code and is not protected in practice. (6) No authorization twin of `C64` for two handlers on the same object: the library has the authentication version of that asymmetry and none for the policy version, which is why the Mattermost PATCH finding was found by hand. *What it blocks:* a lane reading the library before it tests cannot see these six, so the work that finds them is rediscovery and the row that would have recorded it does not exist. *What would close it:* one row each, with the shape, the test that would show it and the primitive it hangs off, written from the finding and report files that already describe them - the same pass that produced this list.

**Note 7 - the reader accepts three verdict shapes and refused a fourth, which read as six attempts with no outcome.** *What is missing:* nothing from the rows; what is missing is a distinction in the reader between "the attempt records no outcome" and "the attempt records its outcome in a shape this reader does not read". On 2026-12-09 `scripts/knowledge-return.py` refused six of the forty attempt files - two hubstaff and four perlego - with the same sentence it uses for an attempt that holds no result at all: no `**Verdict.**` paragraph, no `verdict:` line and no `## Result` section. All six stated their result. Five hold a numbered heading (`## 3. Result`, `## 4. Result`, `## 6. Result`) and the sixth holds `## 1. The result` whose first paragraph is a table. The reader's heading test at line 87 matched `^#{2,3}\s*(?:the\s+)?(?:verdict|result)\b`, which a numbered heading does not satisfy, so that shape fell through to the same refusal as no shape at all. *What it blocks:* the count that says how much of the library the work has reached read `refused: 6`, and a refused attempt reads as work that came back with nothing, so the library's own measure was worse than the attempts inside it. The cost is not the patch: it is that six finished pieces of work looked unfinished, and the next lane to choose a heading style will produce the same six under a different number. *What would close it:* two things, and only one of them is the patch. First, the refusal naming the shapes it looked for and the headings the file actually carries, so a wrong shape is distinguishable from no outcome in one read rather than in a debugging session. Second, the numbered-heading widening in `2026-12-09-knowledge-return-numbered-result-heading.patch`, which is not at head. The six are closed today by an explicit `**Verdict.**` paragraph in each body (`2026-12-09-six-attempt-verdicts.patch`), and that is the durable fix: the outcome lives in the attempt, and the reader's accepted shapes are a convenience that should never be the only place a result is legible.
