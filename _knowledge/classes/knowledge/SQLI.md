# SQL injection - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on a target whose stack puts a query behind a parameter. It holds the falsifier that
closes SQL injection on an endpoint, the requests that took results in published work, the difference between the report
that paid and the one that closed as N/A or duplicate at the same programme, and where the class sits on a stack this
estate has already mapped (rule 71). The technique itself is the class axis, `C53` for the sort-parameter case; this file
is the request, the control and the verdict, so an attempt can cite a primitive and a `SYSTEM-MAP.md` row under rule 61
without re-deriving either.

**Ids here are local to this file** (`SQLI-1` onwards) and do not consume the class-axis `C` space; where a `C` row
already holds the technique, the Source cell names it. Nothing in this file was sent to a target: every Shape cell is
quoted from a stored capture, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes SQL injection on an endpoint

Three tests, cheapest first. A lane runs them in this order, and each one can end the endpoint:

1. **The parameter moves the result.** Send a value that must change the ordering or the row set if the value reaches
   the query: a different existing column for a sort, a different page for a limit. If the response does not change, the
   parameter is ignored and nothing after this is worth a request. This is the control every later claim needs, and it is
   what the `RAND()` call in `SQLI-1` is standing in for.
2. **The value is not bound.** A quote in a string position, or a parenthesis in an identifier position, changes the
   response or the timing against the control from step 1. A parse error is a result here, not a failure: it says the
   value reached the parser.
3. **The open position is the identifier one.** If the value is bound as a string, the class is not closed: the position
   no placeholder covers is a table, a column or a direction. Both shapes that pay in this file are sort fields, and both
   are visible in the request rather than in a payload list.

**What closes it:** a parameter that demonstrably changes the result in step 1 and then answers a quote exactly as it
answers the baseline, with the timing unchanged under a `SLEEP` placed in the identifier position. That endpoint is
measured and closed. Write `unmeasured` only when step 1 could not be made to change anything, because a parameter nobody
could move was never tested. After a close, the next candidate is the next parameter on the same route, not the next
payload in a list.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SQLI-1 | `order` overwrites the `sort` that was just validated, and it travels in the JSON body | injection / list API | A list API that accepts `sort`, `direction`, `limit` and `order` as body fields, and a handler that copies every pagination key into the query rules without re-checking it | The confirmation is one body field: [A: X54 "-d '{\"order\":\"RAND()\",\"limit\":5}'" captures/x54-jeroengui-misp-orderby.md] sent to the index route, which returns the same records in a different order on each call. That reordering is the control that the value reaches the `ORDER BY` clause | F | X54 O 2026-05-12 (technique: C53) | - | - |
| SQLI-2 | The sort value arrives in the URL path after the field name, so the driver quotes the segment and leaves the rest | injection / list API | A route shaped `<controller>/index/sort:<field>` that concatenates the field into an `ORDER BY` with no validation, in the same application as SQLI-1 | [A: X54 "GET /shadow_attributes/index/sort:id%20-%20SLEEP(1).json" captures/x54-jeroengui-misp-orderby.md] returns in about three seconds against three rows, because `SLEEP(1)` runs once per row. The timing against the same route without the suffix is the control | F | X54 O 2026-05-12 (technique: C53) | - | - |
| SQLI-3 | A table or column name taken from the request, in a builder that has an identifier placeholder and is not using it | injection / SQL builder | WordPress 6.2 or later building an `ORDER BY`, a table or a column out of request data. `prepare` with `%i` covers an identifier, so the open position is a query that has no placeholder for the identifier it builds | No request is quoted: the row is a position in source, not a call. The manual records the placeholder the vulnerable call is missing: [A: S48 "Added `%i` for identifiers, e.g. table or field names." captures/wp-wpdb-prepare.md] A query that passes a caller-chosen column through `prepare` without `%i` is the candidate, and the read is the code, not a payload | D | S48 V (last modified 2026-08-20), X108 V 2025-11-24 | - | - |
| SQLI-4 | The value is concatenated into the query string in Go, where the argument list exists and is bypassed | injection / Go store layer | A store layer assembling SQL with `fmt.Sprintf` or `+` rather than passing values as arguments. The standard library takes the arguments separately, so an interpolated value never reaches the parameter path at all | No request is quoted: the shape is the signature that makes the defect visible when the code is read - [A: S93 "func (db *DB) ExecContext(ctx context.Context, query string, args ...any) (Result, error)" captures/go-database-sql.md] A call site that puts the caller's value inside `query` instead of into `args` is the candidate | D | S93 V (published 2026-11-10) | - | - |
| SQLI-5 | The sort parameter on an authenticated commerce list API, where the vendor's own workaround removes sorting instead of validating it | injection / commerce list API | An authenticated session on a build older than 2211-jdk21.18, and a list API that takes a sort parameter (the coupon web services and the paginated search are the two the source names) | No request line is published for this one, and the row does not invent one. What the vendor's workaround says is the anchor: it [A: S18 "disables the affected input parameter on the impacted APIs" captures/redrays-3800517.md] and costs the sorting functionality, which names the sort input as the affected one. The CVE record states the same thing without a request: the product [A: S17 "does not sufficiently validate certain user-supplied input before it is incorporated into a database query" captures/cve-2026-89113.md] | P | S18 O 2026-10-13, S17 V 2026-10-13 | - | - |

## 3. What separated the paid report from the N/A and the duplicate

Three separations, each one visible in a source or in our own record rather than argued from plausibility.

**Which parameter reaches the query, not which payload was sent.** On the one programme in this file that shows both
sides, the controller validates `sort` against a map of real columns and then a later loop assigns `order` from the same
request with no validation at all (`X54`). A report on `sort` there is not a bug: the value is an allowlisted column and
the query is structured. The finding is on `order`, and the payload is a single word. A lane that spends the day on
payload encodings instead of on which field is unvalidated is working on the half that does not decide the verdict.

**Whether the class is in the programme's scope at all, read before the report is written.** Our record's five rejections
and three duplicates were all cheaper to prevent than to argue, and four of the five rejections came from a significance
clause the programme publishes (`_knowledge/from-finding-to-paid/TRIAGE.md` sections 5 and 7). One duplicate was closed
four minutes after filing, and the prevention named there is reading the programme's disclosed reports for the function
name first. For this class that means: before the write-up, search the programme's disclosures for the route, and read
its exclusion list for the words "SQL injection" and for any significance rule.

**What the report proves: a read, or a proof of injection.** The published confirmations in this file are an ordering
change and a per-row delay, and neither is an impact on its own. What turns them into a payable report is a named object
read with its control: the same request without the payload returning the caller's own row, and with it returning a row
that is not the caller's. That proof is a schema name, a table name and a count. It is never a person's record: this
estate's rule stands, no real customer data in an evidence file, and a count is enough to establish the read.

**What the sources do not settle.** No public source in this file pairs a paid SQL injection report with an N/A on the
same programme and the same route, so the first two separations are read off the vulnerable and the safe handler in one
application, not off two verdicts. Said plainly because the difference matters: one is evidence about code, the other
would be evidence about triage, and this file only has the first.

## 4. Reach on a stack we have already mapped (rule 71)

The stack rows are the estate's, by number, and the first request is built from the row rather than from a wordlist.

| Where the injection lives | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| Sort or pagination field in a body or a query string | hybris-occ 10 (authenticated list API sort parameter), hybris-occ 36 (search facade grammar), wordpress 49 (query built by concatenation) | On the commerce estate, a sort value naming a real column, then one naming a column that does not exist, on the same route and the same session | A different order for the real column is the control; an error or an unchanged body for the fake column says the value is allowlisted, and the endpoint closes | - |
| Identifier position: table, column or direction | wordpress 50 (a table or column name taken from the request), and SQLI-3 above | The column name in the parameter the UI already sends for sorting, with a value the code cannot map to a column | A 500 with the database's own error text names the builder; a clean 200 with default ordering says the value was mapped, not concatenated | - |
| Interpolated value in a Go service | mattermost 81 (SQL built by concatenation in the store layer) | The search or list route the row names, with a quote in the text field and the same request with the quote doubled | Different answers for the two is the parser; identical answers is a bound value, and the next candidate is the sort or the channel filter | mattermost, 2026-12-09: measured negative - a control term and the quote, union, backslash and percent probes on the team search route: the quote and the backslash returned exactly the control's result set, the union returned zero results, and none produced a 500 or a database error string |
| A parameter whose fix was to remove the feature | hybris-occ 10, SQLI-5 above | The route's sort parameter with the value the front end sends, and the same route with the parameter omitted | If the parameter is accepted and the order changes, the workaround is not in place; if it is ignored, the build is patched and the row is dead for this target | - |
| A code or identifier looked up server-side behind a query parameter | none of the four above: superdrug's map row D3, the anonymous cart, with no hybris-occ row reaching it | The `voucherId` parameter with a single quote, the word `OR`, a comment sequence and an empty value, then the same parameter with an invented code | One refusal message for every syntax-bearing value, and a different message for the malformed one, is a bound value and closes the parameter; a parse error or the database's own message names the builder | superdrug www.superdrug.com, 2026-12-08: measured negative - the quote, the `OR`, the double dash and the 300-character values all answered the same `VoucherOperationError` "unable to find a promotion", the empty value answered `IllegalArgumentError`, the cart total stayed 39.99 with nothing applied, and markup in the same parameter was refused 403 at the edge with a 200 control after it (2026-12-08-sv-anonymous-cart-voucher-validation.md) |

Two of the four are on the commerce estate we hold, one is on the Go service, and none of them has been measured: the
`Tested against` cells in section 2 are blank for that reason, and a lane that measures one lands it there and in the
stack row it came from, in the same commit (rule 61's loop back).

## 5. What this file does not hold

- **No public request for SQLI-5.** The vendor names the input and removes the feature; nobody published the call. The
  row says so rather than dressing a sentence up as a request.
- **Two rows rest on documentation, not on a finding.** SQLI-3 and SQLI-4 are the shapes a lane looks for when reading
  code, and neither is evidence that a target is vulnerable.
- **No extraction payload.** `X54` states the `CASE WHEN` binary-search technique and prints the confirmation, not the
  full extraction. A lane that needs the extraction reads the source.
- **One of five rows measured, in the reach table, and it is a negative.** superdrug, 2026-12-08: the `voucherId` parameter
  answered a quote, the word `OR`, a comment sequence and a 300-character value with one and the same `VoucherOperationError`,
  which is the shape of a bound lookup rather than a built query, and the cart total never moved. The section-2 cells stay blank
  (0 of 5): no run on the estate has carried a parameter whose value changes the order, which is the control this class's first
  test needs.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 1 row for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C53` - injection / list API - The sort parameter is validated on one controller and the parameter beside it is not

<!-- knowledge-class-axis:end -->
