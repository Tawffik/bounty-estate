# The measure - what a lane does differently tomorrow, per class

A knowledge base that cannot be told apart from a well-organised summary has not been built. Each row is one change to
what a lane does on the next target, and the state that would show the change happened. That state is not a row count: it
is something an attempt file either shows or does not.

No attempt file exists under this directory; the runs live where the lanes record them, and ten of the twelve classes now
carry measurements from them - thirty-three across the ten, counted in the scoreboard below - while two carry none, each
with its number and its reason in its own file. Two rows of the table below were never blank, because runs of ours landed in
`PRIMITIVES.md` before it was written. C61 is an SSRF run
against a managed data service where a caller-named host reached `169.254.169.254`, and the row records reach proven
with exfiltration not shown: that is the destination named with its outcome, and the listener is still unrun. C62 is an
authz run against a merchant admin API where both surfaces refused at zero permissions: that is the owner-side half of
the IDOR row, and nothing crossed. Neither is an attempt file, so the shape of this table has not changed. What changed
is that two rows point at where their evidence is instead of at nothing. `C66` and `C67`, added on 2026-12-09, are the same case twice more: each carries a `Tested against` and a `Result` from our own run, and each says in its `Source` cell what the run did not measure. The third column is still what an attempt file
would have to show.

Template injection has no file of its own and does not need one: it is `INJ-1` and `INJ-2` in
`INJECTION-FAMILY.md`, beside LFI, RFI and header injection. A separate file for template injection was considered on 2026-12-09 and
refused, because moving those two rows out would leave the family file's neighbours without the falsifier they are
read beside, and would make its own "thinnest of the set" sentence false. `UPLOAD.md` and `XSS.md` are new files
of the same date and carry their own rows below.

| Class | What a lane does differently tomorrow | How we would know it worked | Today |
| --- | --- | --- | --- |
| SQL injection | The first request on a sort or pagination parameter is the control that the parameter changes the result, before any quote | The attempt file's first request is that control and its `Result` names it; no payload list appears in the file | one reach-table row: superdrug 2026-12-08, a voucher lookup that answered every syntax-bearing value as an unknown code |
| SSRF | A listener on the fetch parameter before any internal address, so a report never rests on a refused destination | The attempt file carries the listener hit, or a uniform refusal with the destination and both encodings named | C61: destination reached, exfiltration not shown, no listener |
| Anonymous read | The route comes from the application's own list - the front end's bundle, its generated client or the programme's published documentation - and never from a path a scanner guessed | The attempt file carries the pair on one route, one variable apart, and says which of the three readings it is: open, closed, or unmeasured for never reaching the application | 0 of 2 section-1 rows run: `ANON-1` needs the route list from the front end's own bundle, `ANON-2` needs an OCC client-credentials token and another user's identifier; the one measurement is the 66-request anonymous sweep, which read nothing |
| IDOR and admin panels | Two accounts and one object, both requests in the same minute, before any enumeration | The `Result` names the owner-side control and the second account's refusal, with both request ids | 10 measurements: five superdrug 2026-12-07 captures and one lab 2026-12-09 capture, plus the mattermost programme-days 2026-12-04, 2026-12-06 and 2026-12-09 in cells that carry no capture, all closed |
| SSTI, LFI and RFI, header injection | The engine or the base path is named from the response or the bundle before a delimiter or a traversal is chosen | The attempt names the engine or base path and where it came from; the payload set follows it rather than preceding it | nothing yet |
| Request smuggling and desync | The probe pair runs before any payload, and one code answering both closes the host | The file holds both probes and either the two-component answer or the single-code close, dated | nothing yet |
| Cache poisoning and deception | A stored copy is shown before a cache claim is written | The `Result` carries the HIT or the second client's answer for the changed value; a cache header alone is not the evidence | one reach-table row: superdrug 2026-12-07, a public header on a per-user body and a second client answered 401 with no `HIT` |
| Business logic | The legitimate run's numbers are recorded before the tampered one | Both numbers are in the attempt file, and the report's claim is the difference between them | 7 measurements, superdrug 2026-12-08 (six) and mattermost 2026-12-06 (one) |
| Mass assignment | One field, then a re-read from a fresh session; the write response is never the evidence | The file shows the re-read from the fresh session, with the field and its old value | 5 measurements, superdrug 2026-12-07 and 2026-12-08 |
| Race conditions | The sequential control runs before the concurrent run | The file holds the sequential refusal and the concurrent success, with their timestamps | nothing yet |
| Upload and the file receiver | The empty multipart `POST` goes before any payload, so the receiver names its own fields | The attempt file holds the validation error in the application's own envelope, and no upload follows until the fields are real | UPL-1: 422 in the application's envelope, nothing created, the block closed as blocked by design |
| Cross-site scripting | The carrier is named from the response before a payload is chosen: which block holds the term, and whether the filter strips or encodes | The attempt file names the carrier, shows the control term in it, and keeps the strip measurement separate from any execution claim | XSS-1: the strip held under four evasions, every payload-shaped row answered 403 at the edge, no breakout |

## The scoreboard, 2026-12-09

One row per class, and one counting rule per column. `Measurements` counts the attempt captures the file's `Tested against`
cells cite, in either table: one per `(YYYY-MM-DD-*.md)` attempt capture, and one per `<programme>, YYYY-MM-DD` citation in
a cell that holds no capture. `Section-1 cells` and `Reach-table cells` count filled cells in the two tables separately,
each over its own table's row count, because the two tables test different things and one fraction over both would hide
which table a number came from. `Anchors` counts the `[A: ...]` anchors in the file - every one byte-verbatim in its
capture, which `scripts/knowledge-lint.py --gate` checks on every commit. Thirty-three measurements exist across ten
classes, counted in the scoreboard below, and twenty-three more are cited on the class axis in `PRIMITIVES.md`, which
this table does not row; the two files with no measurement say so in their own file,
with the reason, and that line is the file's answer for today.
`python3 scripts/knowledge-scoreboard.py --repo .` prints every figure in this table, per file and in total, from the tree it is
run on.

| Class | File | Measurements | Section-1 cells | Reach-table cells | Unmeasured, and why | Anchors |
| --- | --- | --- | --- | --- | --- | --- |
| SQL injection | `SQLI.md` | 2 (superdrug 2026-12-08, mattermost 2026-12-09) | 0 of 5 | 2 of 5 | the section-2 rows: no run has carried a parameter whose value changes the order, which is the control; the one measurement is a bound lookup that closed the parameter | 6 |
| SSRF | `SSRF.md` | 1 (aiven 2026-12-07, `C61`) | 0 of 4 | 1 of 3 | the fetch-parameter row needs a listener and the XML-entity row needs a body the parser resolves; neither has been run, and the aiven run used no listener of ours | 7 |
| Anonymous read | `ANON-READ.md` | 3 (superdrug 2026-12-07; superdrug 2026-12-10) | 0 of 2 | 1 of 1 | both section-1 rows are unrun: `ANON-1` needs the route list taken from the front end's own bundle, and `ANON-2` needs an OCC client-credentials token and another user's identifier; the one measurement is the 66-request anonymous sweep, which read nothing | 4 |
| IDOR and admin panels | `IDOR-ADMIN.md` | 10 (superdrug 2026-12-07, lab 2026-12-09, mattermost 2026-12-04, mattermost 2026-12-06) | 5 of 10 | 1 of 4 | ten rows, one of which (`ADMIN-2`) has no printed request | 26 |
| SSTI, LFI, RFI, header injection | `INJECTION-FAMILY.md` | 0 | 0 of 5 | 0 of 3 | no attempt, finding or report on the estate carries a template, path or include arm; needs a route that renders a caller's value or includes a path | 5 |
| Request smuggling and desync | `REQUEST-SMUGGLING.md` | 1 | 0 of 4 | 1 of 3 | the one filled reach cell is the mixed superdrug 2026-12-07 capture, not a probe; no attempt file carries a `Content-Length` or `Transfer-Encoding` probe, and the probe pair needs a host behind an edge | 4 |
| Cache poisoning and deception | `CACHE-DESYNC.md` | 4 (superdrug 2026-12-07; aswatson 2026-12-07; mattermost 2026-12-10; hubstaff 2026-12-10) | 1 of 5 | 1 of 4 | a negative on the HIT: the public header is on record, the second client was refused by the origin and saw no stored copy; the delimiter, wildcard and forward-host rows are unrun | 7 |
| Business logic | `BUSINESS-LOGIC.md` | 7 (superdrug 2026-12-08, mattermost 2026-12-06) | 1 of 7 | 1 of 4 | coupons, refunds and invitations, which the cart runs did not reach | 8 |
| Mass assignment | `MASS-ASSIGNMENT.md` | 7 (superdrug 2026-12-07 and 2026-12-08) | 1 of 3 | 2 of 3 | all three section-1 rows: no live-programme run behind any of them, and the five measurements are in the reach table, where the profile-record row is the one still blank | 12 |
| Race conditions | `RACE-CONDITIONS.md` | 0 | 0 of 4 | 0 of 4 | no attempt file on the estate sends two requests together, so there is no sequential control and no concurrent run; every row is `D` with no raced call printed | 4 |
| Upload and the file receiver | `UPLOAD.md` | 1 (superdrug 2026-12-09) | 1 of 4 | none | three rows rest on a writeup, a reference and a rule, with no run behind them; the run itself stopped at the field error and the `file` field name is UNTESTED | 9 |
| Cross-site scripting | `XSS.md` | 1 (superdrug 2026-12-09) | 1 of 3 | none | the run measured a strip under four evasions and every payload-shaped row answered 403 at the edge, so no execution was observed; the other two rows are a CVE record and a writeup | 13 |
| Account takeover and recovery | `ACCOUNT-TAKEOVER.md` | 0 | 0 of 7 | 0 of 4 | no attempt capture is cited in any row of this file, so every row is unmeasured: the class file names the composed flow and the refuter for each step, and no step has been run | 24 |
| Account token lifecycle | `ACCOUNT-TOKEN-LIFECYCLE.md` | 0 | 0 of 7 | 0 of 3 | no attempt capture is cited in any row of this file, so every row is unmeasured: the file's question is whether anything behind the token can be revoked, and no run has asked it | 22 |
| Vertical role escalation | `AUTHZ-VERTICAL-ROLE.md` | 0 | 0 of 7 | 0 of 1 | no attempt capture is cited in any row of this file, so every row is unmeasured: the file carries the admin function and the rule that misses it, and no admin surface has been tested | 16 |
| Code audit of the product | `CORE-CODE-AUDIT.md` | 0 | 0 of 2 | none | no attempt capture is cited in any row of this file, so both rows are unmeasured: stated 2026-12-12 by the chat-archive lane, which changed this file's cells |
| OAuth code fixation | `OAUTH-CODE-FIXATION.md` | 0 | 0 of 2 | none | no attempt capture is cited in any row of this file, so both rows are unmeasured: stated 2026-12-12 by the chat-archive lane, which changed this file's cells |
| The class axis, every `C` row | `classes/PRIMITIVES.md` | 33 | not rowed | not rowed | 54 of 73 rows have no measurement; 19 rows carry 33 citations over 19 distinct programme-days, named in their own `Tested against` cells | 103 |

**Total: 37 measurements, 12 of 81 section-1 cells and 10 of 42 reach-table cells filled, and 181 anchors across the seventeen
files.** A number that moves without its control is worse than no number, so the count that matters is the `Measurements`
column, not the `Anchors` column: the anchors say how much of each class rests on a source a reader can open, and they are
gated on every commit.

Every recorded attempt on the estate was mapped on 2026-12-09 to the rows it could fill - the twenty-three files under
`programmes/*/attempts/` that existed that day, forty-five today, each by the `primitive:` id it binds to - and three cells came out of it: `IDOR-4`, `MA-2` and
the Go-service row in `SQLI.md`'s reach table. The empties that remain have no run behind them, which is what the
`Unmeasured, and why` column says row by row; closing them needs requests on a target, not more writing here.

## What would count as this tree failing

1. A lane reads a class file and still sprays a payload list, because section 1 was not specific enough to run.
2. A report cites a class row and a stack primitive but cannot name the control, which means the falsifier was read as
   prose rather than as a test.
3. The same class is worked twice on the same route by two lanes, because `INDEX.md` was not loaded before the first
   request.
4. A `Tested against` cell stays blank for a class on a target we hold for a month, while the target is live.

Each is checkable by reading the attempt files, which is the point: the measure is in the record, not in a feeling about
how the knowledge base is going. A number that moves without its control is worse than no number, and the row that moves
first should be the one whose change was cheapest to run.
