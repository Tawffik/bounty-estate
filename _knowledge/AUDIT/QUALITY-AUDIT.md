# QUALITY-AUDIT - what the library is grounded in, and whether its form produces work

Read-only audit. No row was edited, renumbered or added. Every number below is a count over the files as committed, and
the method that produced it is stated with it so the count can be repeated.

## Re-check at HEAD, 2026-12-08 18:10-18:20

The second re-check, a day after the first. Four denominators moved and one whole subtree appeared, so sections 1, 2 and
the counts in "What was read" describe a tree that no longer exists and must not be quoted until they are re-run.

| Item | 2026-12-07 15:05 | 2026-12-08 18:20 |
| --- | --- | --- |
| Primitive rows | 126 (86 stack, 40 class) | 148 (86 stack, 62 class) |
| Source register | 135 (`S1`-`S97`, `X1`-`X38`) | 177 (`S1`-`S100`, `X1`-`X77`) |
| Rows with a target and a date | 32 | 34 (C61, C62) |
| Class files with a falsifier and anchored requests | none | nine, under `classes/knowledge/` |

What appeared: `_knowledge/classes/knowledge/` - nine class files, `INDEX.md` and `MEASURE.md`, 41 shape rows and 46
anchors, every anchor resolving, `scripts/knowledge-lint.py --gate` reporting L1 to L9 at zero. It is the first tree
written to the Shape-anchor spec in section 6.1, so the audit's next run measures it with the same three tests rather
than exempting it, and its `Tested against` cells are blank on purpose: no lane has measured a class against a target we
hold since the files were written.

Closed on this re-check: the four class rows the anchor lint flags when their captures are absent (C42, C44, C45, C51)
are clean when the captures are present - L5 returns 0 over the class axis once `X39`, `X40`, `X43`, `X44`, `X45` and
`X51` are in the checkout. There is no defect there and nobody should spend a pass on it.

Open, and found by this re-check: `classes/PRIMITIVES.md` summarises its own Provenance column as F 29, D 12, P 8 over
sixty-one rows; the cells hold F 30, D 24, P 8 over sixty-two. Eleven `D` rows are unaccounted for by the summary, and
five of those (C4, C12, C13, C28, C35) state no reason for the grade. A patch is with the class axis lane.

What this re-check does not do: it does not re-read sections 1 to 5 row by row, so their counts, percentages and the
`F`/`D`/`P` cross-tab are stale rather than corrected. It measures the new subtree's gate result, not its content.

## Re-check at HEAD, 2026-12-07 15:03-15:05

The first pass was read at 14:55-15:01 EET on 2026-12-07; this version was re-read against HEAD at 15:03-15:05. Four
things changed between the two reads, and two of them were defects this audit had listed:

| Item | First read | At HEAD |
| --- | --- | --- |
| Class-axis capture paths (`X1`-`X38`) | register named `x44`-`x81`; 38 of 135 paths returned 404 | fixed: register names `x1`-`x38`, **0 of 135 paths unresolved** |
| Class file, part 1 header | said "Nineteen rows", held 20 (C1-C20) | fixed: says "Twenty rows" |
| Row contract | 8 columns | a `Provenance` column (`F`/`D`/`P`) added to all 126 rows, with counts in the README |
| Shape cells | rows 10, 20, 30, 35 unquoted | four shape cells now quote their source; row 35 records that its two HackerOne captures are page chrome and hold no request |

So items 4c and 4e of the first draft are withdrawn as defects, with what remains of 4e kept below.

Since the first pass, the primitive-row count has increased from 126 to 148. The maintained class-behavior measure is **0 of 9 class-specific next-target changes demonstrated by an attempt file**. That is not the same count as primitive rows with a target and date in `Tested against`; the latter row-state count is 33 in the current tree.

## What was read

| Item | Count |
| --- | --- |
| Row files (`PRIMITIVES.md`) | 11: hybris-occ, hybris-platform, asm, spartacus, wordpress, mattermost, meddbase, zava, healthera, healthhero, classes |
| Primitive rows | 126 (86 stack, 40 class) |
| Source register entries | 135 (`S1`-`S97`, `X1`-`X38`), plus 22 `E` keys in the economics register |
| Stored captures | 135, every capture the register names, all resolving at HEAD |
| Supporting files | `README.md`, `GAPS.md`, `DESIGN-ERRORS.md`, `classes/MAP-superdrug.md`, `clinical/IDENTITY-MODELS.md`, the six economics files |

Method. Every row was parsed out of its markdown table into `id, stack, class, precondition, shape, provenance, source,
tested, result`. Source cells were resolved to register keys, and each of the 135 keys was typed from its URL and title
into one of five kinds: a disclosure of a real target (CVE record, GHSA advisory, HackerOne or Bugcrowd report,
third-party writeup of a named system), vendor or platform documentation, a study or lab writeup with no live target, a
community or third-party page that is none of those, or no key at all. A row takes the strongest kind among the keys it
cites. Shape sendability was scored on two separate questions (a method with a concrete path or parameter; the expected
response stated), and every row was read rather than pattern-matched. Measurements were read one by one and split into
informative (a behaviour observed, with a control) and unproven (a target named, no usable measurement). The
source-supports-the-shape check greps the stored capture of each cited key for the path and parameter tokens in the
row's own Shape cell. The `Provenance` column was then compared with these counts, not used to produce them.

---

## 1. What the rows rest on

| Group | Rows | Disclosure of a real target | Vendor / platform docs | Study, lab or class-list blog | Community / other | No source |
| --- | --- | --- | --- | --- | --- | --- |
| hybris-occ | 20 | 10 | 5 | 2 | 1 | 2 |
| hybris-platform | 18 | 11 | 2 | 0 | 1 | 4 |
| asm | 2 | 1 | 1 | 0 | 0 | 0 |
| spartacus | 2 | 0 | 2 | 0 | 0 | 0 |
| wordpress | 12 | 0 | 12 | 0 | 0 | 0 |
| mattermost | 16 | 0 | 16 | 0 | 0 | 0 |
| clinical (4 vendors) | 16 | 0 | 15 | 0 | 1 | 0 |
| classes, part 1 | 20 | 19 | 0 | 1 | 0 | 0 |
| classes, part 2 | 14 | 11 | 0 | 3 | 0 | 0 |
| classes, part 3 | 6 | 6 | 0 | 0 | 0 | 0 |
| **Total** | **126** | **58 (46.0%)** | **53 (42.1%)** | **6 (4.8%)** | **3 (2.4%)** | **6 (4.8%)** |

The 58 split three ways, and the difference matters:

- **37** rest only on a third-party writeup, research post or HackerOne/Bugcrowd report that names a system: 34 of the
  36 disclosure-grounded class rows, and stack rows 11, 32, 35, 38, 39.
- **6** cite a writeup and a CVE or GHSA record together (rows 3, 8, 9, 10, C1, C36).
- **15** cite a CVE or GHSA record alone. Thirteen are SAP CVE records, which state a class and no request (rows 7, 12,
  13, 14, 15, 16, 17, 19, 20, 28, 30, 36, 42); two are GHSA advisories (C2, C3), which do carry a shape.

**The library now answers this question itself, more strictly.** The new `Provenance` column reads **F 32, D 51, P 43**
across the 126 rows, stated in the README per axis as stack F 9, D 42, P 35 and class F 23, D 9, P 8. Those are the
same numbers (9+23=32, 42+9=51, 35+8=43), and my recount from the cells matched the README exactly, so the column's
counts are accurate as committed. F asks a narrower question than my "disclosure-grounded": did the finding itself give
the request. Five rows do not survive it. **C17** rests on `X6`, a study that measured tool poisoning across four
frameworks and names no target. **C24 and 33** both rest on `S39`, which the register calls "a lab, not a live target".
**Rows 20 and 30** name the documented login and add-to-cart routes, not a request their CVE records contain (4b).
Appendix A specifies those five demotions, which take F to 27 and D to 56; the strict count of rows that are both a
disclosed finding on a real target and a request that finding used is **27 (21.4%)**, and that is the number the F
column is trying to express.

F does not mean sendable even at 27. Ten of those rows give no method and no path (C11, C12, C13, C14, C18, C22, C28,
C36, 10, 38), because their writeups carry a request and the row carries a chain in prose. Rule L5 in 6.1 is what
closes that gap: an F row must anchor a fragment that contains a method and a path, so a row whose shape is prose stays
P until someone lifts the request out of the writeup.

Read against the two axes, that is the library's real fault line. The class axis is 36 of 40 disclosure-grounded. The
stack axis is 22 of 42. Three whole stacks, 44 rows (wordpress 12, mattermost 16, clinical 16), contain no disclosure of
a real vulnerability on the named product: they are product and language documentation, and the clinical register says
so in its own preamble. Those 44 rows are descriptions of how a product is built, not records of it failing. That is a
legitimate kind of row. It is not a disclosed finding.

## 2. Can a lane send it without inventing anything

The test used: does the Shape cell give (i) an HTTP method with a concrete path or a named parameter, and (ii) what the
response looks like when the precondition holds. Both were required.

| Group | Rows | Full triple | Method and path only | Response only | Neither |
| --- | --- | --- | --- | --- | --- |
| hybris-occ | 20 | 12 | 0 | 5 | 3 |
| hybris-platform | 18 | 6 | 0 | 7 | 5 |
| asm | 2 | 2 | 0 | 0 | 0 |
| spartacus | 2 | 0 | 0 | 1 | 1 |
| wordpress | 12 | 3 | 1 | 5 | 3 |
| mattermost | 16 | 7 | 0 | 8 | 1 |
| clinical (4 vendors) | 16 | 5 | 0 | 6 | 5 |
| classes | 40 | 16 | 0 | 10 | 14 |
| **Total** | **126** | **51 (40.5%)** | **1** | **42** | **32** |

Cross-tabbed against the library's own `Provenance`, the two judgements agree about `P` and diverge about `F`:

| Provenance | Both (full triple) | Method and path only | Response only | Neither |
| --- | --- | --- | --- | --- |
| F (32) | 20 | 0 | 12 | 0 |
| D (51) | 31 | 1 | 12 | 7 |
| P (43) | 0 | 0 | 18 | 25 |

`P` is internally consistent: no P row carries a method and a path, which is what P claims. `F` is not: 12 of the 32 F
rows give no method and no path, so a lane reading "F = a disclosed finding, and the shape cell names the request that
finding used" will not find a request in 12 of them. Nine are class rows whose shape is a chain in prose (C11, C12, C13,
C14, C17, C18, C22, C28, C36) and three are stack rows (10, 20, 38). The F/D labels are assigned from the shape cell, but
they are not checked against it.

The 51 are not equal either. Eighteen name an explicit status code in the row itself (the hybris measurements give
403/401/200/201; Meddbase gives `RemainingTime`; C2 gives 403 on `/mcp` and execution on `/sse`). Seven Mattermost rows
lean on a status list the capture carries and the row does not repeat. The rest state an outcome in prose ("the second
is accepted", "the order moves to CONFIRMED"). A lane can send all 51; about half can tell, from the row alone, whether
what came back is the expected answer or a different failure.

## 2a - the class column, re-run over 62 rows (2026-12-08)

One reader's read of all sixty-two class rows at HEAD on 2026-12-08, using this section's two questions and its rule that
every row is read rather than pattern-matched. The instrument changed in one place, and the change is the finding: the four
columns above have no cell for a row that names an input but no method and no path, and twenty-two of the sixty-two rows
land there.

The questions, applied as written:

- **(i)** does the Shape cell give an HTTP method with a concrete path, or a concrete named input (a parameter, field,
  header, tool or operation) that a lane can put in a request without inventing anything;
- **(ii)** does it state what comes back when the precondition holds.

| Bucket | Rows | Ids |
| --- | --- | --- |
| HTTP method and path, plus the answer | 25 | C2, C5, C7, C8, C9, C10, C11, C14, C18, C19, C21, C22, C24, C26, C27, C36, C38, C39, C47, C48, C53, C54, C57, C60, C62 |
| A named input and the answer, no method or path | 21 | C1, C3, C4, C23, C28, C30, C31, C34, C35, C42, C43, C44, C45, C46, C49, C50, C51, C52, C55, C56, C61 |
| The answer only | 5 | C12, C25, C29, C33, C59 |
| A named input only | 1 | C58 |
| Neither | 10 | C6, C13, C15, C16, C17, C20, C32, C37, C40, C41 |

Against the four columns this section uses, that is **25 full triple, 0 method and path only, 5 response only, 10 neither**,
and **22 rows the four columns cannot hold**. The column above says 40 rows, 16 / 0 / 10 / 14.

**What moved, and why it is not only the row count.** At 62 rows the class axis is stronger than the 40-row column on every
count, and the gain is concentrated in C41 to C62, the rows added on 2026-12-07 and 2026-12-08: they carry an oracle in the
cell, which is what (ii) asks for. Twenty-one of the twenty-two rows outside the four columns name a concrete input (a tool
call, a field, a header, a payload) and no route, because the source published none. A lane can send those the moment it
finds the route on a target it holds; a count that files them under "neither" understates the axis, which is the reason the
fifth bucket exists.

**What stays true.** Ten rows cannot be sent from the row at all. Eight of them say so in the cell, in the words "no request
line is in the capture" (C6, C15, C16, C20, C32, C37, C40, C41). Two do not say so and should: C13 presents a campaign's
effect as a shape and C17 a study's success rate, and a reader who trusts either will look for a request that is not there.

**Changed after this read, 2026-12-09.** C15 was re-read against its own capture and the sentence was wrong: X19 holds the
malformed `POST`, the absolute URL smuggled in its body and the `Location` the edge built from it, so the row now quotes
that request and carries `F`. It leaves the ten `Neither` rows (nine remain) and the eight that said "no request line is in
the capture" (seven remain). The paragraphs above are kept as the 2026-12-08 reading they were.

**Where this read is weak, named.** This is one reader's judgement on one date, and the rows that a second reader might
place differently are these, so that moving one takes a reason rather than a re-read: C19 (the method and path come from an
action token, not a literal path), C35 (a payload in the body of "the protected route", with no path), C52 (a GraphQL
operation, not an HTTP path), C44, C45 and C46 (a tool call named, no HTTP surface), C23, C30 and C31 (a named input and no
route), C58 (a documented option and no request) and C59 (an oracle and no request).

## 3. What has been measured

| State | Rows | Where |
| --- | --- | --- |
| Names a target and a date, informative (a behaviour observed, with a control) | 22 | 12 hybris-occ, 8 hybris-platform, 1 spartacus, 1 classes (C61) |
| Names a target and a date, unproven (no usable measurement) | 11 | 5 hybris-occ, 3 hybris-platform, 2 asm, 1 spartacus |
| Reports a result without a complete target-and-date pair in `Tested against` | 2 | row 28 and C62 |
| No result at all | 113 | remaining rows |

All nine class-specific measures in `_knowledge/classes/knowledge/MEASURE.md` remain `nothing yet`, so the maintained measure is 0/9. This is separate from the 33 primitive rows that name a target and date. When the original audit was written, its 21 informative measurements were all on Superdrug (2026-12-05 to 2026-12-07); C61 added the first informative result on a second target, Aiven, on 2026-12-07. Thus the earlier statement that the library had never been exercised on a second target was true at that first pass, but is no longer true. C62 has a result and a named target but no date in its `Tested against` cell, so it is counted separately above.

Inside the 21 prior Superdrug informative measurements, only three record a behaviour a programme could be asked to pay for: row 13 (698 entries of tenant
configuration served anonymously; filed, then declined), row 22 (the shipped client credentials mint a token, with no
reach beyond anonymous), and row 25 (a refresh token captured before logout still mints a working access token). The
other 18 record a refusal with a control, a clean negative, or a design property (row 26, the token in `localStorage`).
That is the library's production so far: three confirmed behaviours, one filed, zero paid, against the eleven verified
filings and $0 in `economics/OUR-RECORD.md`.

The 11 unproven rows cost the most to read, because they look like measurements. Row 6 names a target and a date and the
subject does not exist on that estate. Row 7 names a target and a date and says "no request has been made". Row 37 names
a target and a date and says the probe never landed. They are honest, and they are indistinguishable from the 21 at a
glance, which is a form problem, not a writing problem.

## 4. Where the row contract breaks

**4a. Preconditions that cannot be checked before exploitation: 26 rows (20.6%).** Rows 15, 24, 33, 38, 42, 61, 63, 65,
66, 67, 69, 70, 74, 75, 77, 78, 79, 81, 82, 83, 84, 85 and C4, C16, C17, C24. The rule applied: a precondition is
checkable if an operator can establish it from outside with their own account or none (version, route present, header,
published default, a documented setting, an object they can create). It is not checkable if it needs another person's
object or secret (a live voucher code, a foreign trusted-client token, a hook key, a staff account at one pharmacy),
needs an internal code path only exploitation reveals (whether the dedup reads the last code, whether the handler
compares `:user_id`, whether the JWT is verified locally), or needs a state the operator cannot create (an activation
code issued by an organisation, an extension installed on a victim's browser). These 26 rows fail admission test 3 in
the README.

**4b. Shapes the cited source does not support: 4 rows.** Checked by grepping the stored capture of each cited key for
the row's own path and parameter tokens. Row 31's `paywithpoints?points=&amount=` appears nowhere in `S1` (the
CartsController page, 5.8 KB, which does document `createCart`). Row 36's `products/search?query=&sort=&query:value=`
appears nowhere in `S17`, a CVE record with no route and no parameter. Row 18's `/hac/console/scripting/` appears
nowhere in `S33`, a security-note index. Row 30's `entries` route appears nowhere in `S20`, a race-condition record that
names no path; the row now quotes the CVE for the behaviour, which is honest, but the route in the shape is the
documented add-to-cart route and not the finding's request.

Two F rows fail the library's own F rule for the same reason: **row 20** (F) gives "the ordinary login with the
passphrase field empty", which is the documented login route, not a request `S22` contains; **row 30** (F) is the case
above. The README says a CVE whose shape came from the vendor's generic documentation is `D`. Appendix A applies that.

**4c. Source keys and captures: 0 unresolved.** Every key cited by a row resolves in the register, and at HEAD all 135
register entries point at a capture file that exists. This item was a real defect at 14:55 (38 broken class-axis paths)
and was fixed before the re-check.

**4d. Duplicate rows: 2 clean, 2 near, 1 acknowledged.** Clean: row 3 and row 39 describe the same mechanism (a public
cache header on a per-user response) and the same experiment (fetch twice, compare `cache-control`, `Age` and HIT), and
row 39's Result is row 3's Result. C30 and C31 are the same root cause (no normalisation of the email string) split into
plus-addressing and the Gmail dot. Near: rows 29 and 34 both cover client price fields on a cart; rows 7 and 14 both
cover customer data in request URLs. Acknowledged: row 33 and C24, which the README calls a deliberate cross-axis pair.
Separately, `GAPS.md` `K1`-`K10` are 10 of 10 restatements of existing rows with the shape removed (`K1`→6, `K2`→10,
`K3`→3, `K4`→35, `K5`→31, `K6`→27, `K7`→7, `K8`→2, `K9`→4, `K10`→12). The file meant to hold the frontier holds no new
primitive.

**4e. Two breaks in the contract itself.** The README's numbering line still says "The next free row is 71. The next
free source key is S84" while the claims table in the same file records 71-86 and S84-S97 as landed, so two lanes
following that line collide on the first number it names. And no row records the date it was admitted, so the README's
exemption for rows compiled before 2026-12-07 cannot be applied by a reader: nothing in the library says which rows the
three admission tests govern.

## 5. Does this form produce a better chain than a search engine

For about a fifth of the library, yes. For the rest, no.

It wins in three situations. First, a negative already taken on our own estate with a control: row 3 says the estate
answers 401 with `cache-control: public` on the error path and 200 with `no-cache` on the body, so CVE-2023-37486's
freshness window does not exist here, which no search produces. Second, the method, path and expected status for a
product whose docs a lane cannot read: the Mattermost API rows and the five Meddbase routes. Third, the dead-end list:
rows 6, 7, 9, 18, 28 and 37 each close a route on the estate with a reason.

It loses everywhere else for a structural reason. A search hit carries the original working request, screenshots and the
target's responses; a row carries a paraphrase at grade O (7 of the 14 business-logic rows are mirrors that rewrote an
original nobody can open), 9 of the 12 wordpress rows give no method and no path at all, and the six sourceless rows are
one lane's notes in row form. The distinguishing field, `Precondition` plus `Tested against` plus `Result` with its
control requirement, is populated in 21 rows of 126, and the format has no state for "tried and could not", so a lane
cannot tell a dead row from an untried one without reading prose.

The missing structural element is not measurement. It is payability. The library answers "is this real" and never asks
"does any payer price this class, on this asset, at this severity", which is what the record says the losses were: of
eleven verified filings, five were rejected as "not significant" or "not an accepted vulnerability type" and three were
duplicates of prior disclosures on the same function. A library that produces true, unpriced facts produces exactly
that record.

---

## 6. The three changes, as a spec

### 6.1 Shape anchors, and the lint that enforces them

**Cell format.** Every Shape cell ends with one or more anchors, after the prose:

```
[A: S1 "GET /{baseSiteId}/users/{userId}/orders" captures/sap-cartscontroller-2205.md]
```

- One anchor per key that supports the shape. Repeated `[A: ...]` blocks are allowed and ordered by key.
- The quoted fragment is single-line, case-sensitive, copied verbatim from the capture, at least 12 characters, and
  contains the method and the path or parameter when the shape has them, plus the status or body field when the shape
  states one.
- The capture path must equal that key's `Local copy` cell in `sources/SOURCES.md`. A key's anchor may not name another
  key's capture.
- A row whose shape has no request carries `[A: none]`, allowed only when the Shape cell contains `Unknown` or
  `no request`, and only with `Provenance: P`.
- A `"` inside a fragment is written `\"`; a fragment may not contain a newline or a table pipe.

**Lint** (`scripts/knowledge-lint.py`, exits non-zero on the first failure per row, prints a per-row report):

| Rule | Fails when |
| --- | --- |
| L1 | no anchor, or the anchor does not parse |
| L2 | the key is not in `sources/SOURCES.md` |
| L3 | the capture path differs from the key's `Local copy`, or the file is missing |
| L4 | the fragment does not appear verbatim in that capture |
| L5 | `Provenance: F` and no anchor whose fragment contains both a method and a path (for a JSON-RPC row, `tools/call` plus the tool name); `D` and no anchor on a V or O graded key; `P` with an anchor that contains a method and a path |
| L6 | two rows in one stack share a shape fingerprint, normalised as: lowercase, strip backticks and anchors, replace `{...}` with `{}`, collapse whitespace |
| L7 | the Source cell is empty and the Result cell names no programme file |
| L8 | `Provenance` is not F/D/P, or is P while the shape has a method and a path |

**Proving number.** A first run on the backfilled library reports 0 L4 and 0 L6 failures, and the four rows that fail
L4 today (18, 30, 31, 36) are either fixed or demoted to `P` with `[A: none]`. That is 126 of 126 rows with a resolving
anchor, and 0 duplicate fingerprints.

The run prints one reconciliation line under its header: anchors that resolve verbatim, anchors that are `[A: none]`, and
anchors that fail L2, L3 or L4. The three add up to the anchor count, so a row that records an absence reads as the absence
it records rather than as a broken anchor, and the `resolving` figure in the header can never be read as a shortfall
without the line that explains it.

### 6.2 A typed Result state

**Cell format.** First the state, then the fields, then prose after a `|`:

```
state=refused-control; target=www.example.com; date=2026-12-05..07; control=own-object read returned 200 in the same session; evidence=programmes/superdrug/03-evidence/finding-01 | <the existing prose>
```

| State | Required fields | Meaning |
| --- | --- | --- |
| `untested` | none | nothing has been sent. The default, and the only state with no date |
| `blocked-fixture` | target, date, `fixture=` | tried; the object, account or deployment that the row needs did not exist |
| `refused-control` | target, date, `control=` | a request was refused, and a control in the same session could have shown the behaviour |
| `behaved-control` | target, date, `control=` | the claimed behaviour was observed, and a control rules out the trivial explanation |
| `lead-no-control` | target, date, `why=` | something was observed and no control could be run |

**Rules.** Any state other than `untested` without a `date` is a lint error. `date` is the last day of the measurement;
a range only when the record dates it no tighter. A Result cell with prose and no `state=` fails. `control=` names the
control request and what it returned; `evidence=` names the file or row holding it. `knowledge-result.py` accepts only
these five values and refuses to write a Result without `--state`. A `behaved-control` row may not be called a finding
in any programme document until the payable cell (6.4) names a programme and the filing record carries a verdict.

**Proving number.** At HEAD 33 rows carry a state (21 `refused-control` or `behaved-control`, 11 that split into
`blocked-fixture` and `lead-no-control`, and row 28 which has prose and no date), and 93 are `untested`. After the
backfill, `grep -c 'state=refused-control'` is the dead-end list a lane starts its day from, and each of the next ten
filings cites a row whose state is `behaved-control`.

### 6.3 A precondition probe, and the admission test that reads it

**Cell format.** Appended to the Precondition cell:

```
[probe: GET /occ/v2/{bs}/users/current/orders twice, no token; holds: 401 with cache-control public then 200 with no-cache on the same URL; cost: anon; falsifier: 401 twice with no public directive]
```

**Admission test 4, read by the lint and by `knowledge-result.py`:**

| Rule | Test |
| --- | --- |
| A1 | the probe is one request or one file read, with no chained steps |
| A2 | `holds` names a status code, a header, a body field or a byte count |
| A3 | `cost` is `anon` or `account`; `admin` is admitted only with `Provenance: P` and may not be filed |
| A4 | the probe uses no object belonging to another person and no secret the tester cannot obtain |
| A5 | the probe changes no state on the target: GET, HEAD, OPTIONS, or a read of a public file |

A row failing A1-A5 moves to `GAPS.md` as a `K` entry, keeps its number, and carries `Provenance: P` and
`state=untested`. It is not deleted, and it is no longer counted as a candidate.

**Proving number.** 26 rows fail A1-A5 today (the 4a list). After the pass the candidate set is 100 rows, every one with
a probe that resolves to a status or a field, and the 26 are `K11`-`K36` in `GAPS.md`. The test of the change is that a
lane can plan a day from `probe` alone, without reading a Precondition sentence.

### 6.4 The payable cell (the change the record asks for)

Not one of the three form changes above, and the one that decides whether any of them pays. Every row carries a
`Payable` cell: the programme class it maps to from the `E`-key payout tables, the band at a programme we can file to,
and the programme's own disclosed reports on the same function. A row with no payable class can become a control or a
boundary test and never a filing. The number that proves it: of the next ten filings, at least one paid and no more
than one duplicate, against zero paid and three duplicates in the last eleven, measured per filing in
`_shared/FILING-RECORD` with the row id, the class, the `E` key and date the band came from, and the verdict.

---

## Appendix A - the edits this audit requires with its commit

The machine-form patch set is `PATCHES.md` in this directory, addressed to each file's owner as `CONTRACT.md` section 3
requires; where this appendix and that file differ, `PATCHES.md` wins. This lane applies none of them.

Five `Provenance` cells change from `F` to `D`, one cell per row, nothing else in the row:

| Row | File | Change | Reason |
| --- | --- | --- | --- |
| C17 | `classes/PRIMITIVES.md` | F to D | `X6` is a study across four agent frameworks and names no target |
| C24 | `classes/PRIMITIVES.md` | F to D | `S39` is a lab; the register says "a lab, not a live target" |
| 33 | `hybris-occ/PRIMITIVES.md` | F to D | same source, `S39` |
| 20 | `hybris-platform/PRIMITIVES.md` | F to D | `S22` holds no request; the shape is the documented login |
| 30 | `hybris-platform/PRIMITIVES.md` | F to D | `S20` holds no request; the shape is the documented add-to-cart route |

After the five, F 27, D 56, P 43. Three cells in the README move with them, or the file contradicts the rows: the
per-stack table's `hybris-occ` row goes F 5 to 4 and D 10 to 11, its `hybris-platform` row goes F 4 to 2 and D 7 to 9,
and the class line under "What the rows are made of" goes from **F 23, D 9, P 8** to **F 21, D 11, P 8**.

One line of `README.md` changes. The paragraph under `## The stacks` currently reads, verbatim:

> **The next free row is 71. The next free source key is S84.**

It becomes:

> **The next free row is 87. The next free source key is S98.**

Rows 87 and 88 and keys S98 to S100 are the released range recorded in the claims table, and no row above 86 and no key
above S97 exists in the library, so 87 and S98 are the first free numbers at HEAD.

---

## What this audit did not check

Whether every capture is a faithful copy of its page (only that it exists and contains the tokens the row claims);
whether the mirror in `hunt-method-layer` is in sync with HEAD; whether the CVE records match NVD today; whether
captures exist for register entries beyond the 135 named; and the economics axis beyond reading it, since its rows are
prices and payout tables rather than primitives.

## The two columns that were being read as one number

Two measurements about the knowledge base have been quoted as if they were the same thing, and they are not:
one asks whether a lane could send something, the other asks whether the row has a source. They belong in one
table with the definition of each column above it.

**Definitions.** *Sendable* means the row carries a request a lane could put on the wire - a method, a path,
and the shape of the answer it expects. *Anchored* means the row carries a source that resolves: a quoted
fragment of a real document, at a path and a line, that says what the row says.

| measurement | number | definition (above) | produced by |
| --- | --- | --- | --- |
| rows that are both a disclosed finding and the request it used | F 27 of 197 | sendable **and** a finding on a real target | this file's row grades; `scripts/knowledge-lint.py` checks the anchors |
| rows graded D | 56 of 197 | partially sendable, per this file's grading rule | this file's row grades |
| rows graded P | 43 of 197 | provenance only, no request | this file's row grades |
| rows with no anchored source at all | 49 of 197 | not anchored (41 stack, 8 class) | `_knowledge/AUDIT/MEASUREMENT-2026-12-09-knowledge-base.md` |
| rows with no anchored fragment at all | 8 | not anchored at any level: `C6 C15 C16 C20 C32 C37 C40 C41` | the same file |
| rows that cannot be sent from the row at all | 10 | not sendable, stated in the cell as "no request line is in..." | this file, section on the ten |

**The claim that is not in this table.** "20 of 56 entries with no printed request" was quoted from a lane
report. Neither its denominator nor its predicate is a measurement this file or the knowledge-base measurement
produces, and no script in the tree at 2026-12-10T00:31 EET computes it. It stays out of the table until the
lane that measured it names the script that produces it and the file it lands in; then it becomes a column
with its definition above it, like the rest.

The rule this section exists for: a column without a definition is a number two people will read as two
different things, which is how a quality figure ends up quoted in a report as something nobody measured.
