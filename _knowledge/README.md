# _knowledge - the knowledge base

This library is mirrored byte-for-byte into `Tawffik/hunt-method-layer` by `scripts/sync-knowledge.py`; this copy is the source and the mirror is not.


The library the rest of the tree cites by number: one row per published way to attack a stack, one class file per
class that closes it, and the registers that make every row checkable. Two axes, three layers, and a gate that
refuses a count the cells do not support.

Every figure below was read at commit `dcc07779` on 2026-12-09, and each one names the command that produces it in
section 7, so a reader re-cuts it rather than trusting it.

## 1. What this is

One row per published way to attack a stack, held at the repo root, organised by stack and then by class. Not by
programme: a primitive belongs to the stack, a target is an instance of it. The Superdrug compile that produced these
rows is one target's reading of them, and it is recorded as such in `programmes/superdrug/KNOWLEDGE.md`.

There are two axes, and they answer different questions. The **stack axis** (the ten stack files in section 3) asks what a named
product gets wrong and where it is written down. The **class axis** (`classes/PRIMITIVES.md`) asks what a technique looks
like on whatever product happens to have it: agent tool calling, identity chains, cache and parser differentials, CI/CD,
the business-logic arithmetic of loyalty, coupons, refunds and gift cards. A row on the stack axis is a product; a row on
the class axis is a technique, and it never names a product as its subject.

Two reasons this lives above `programmes/`:

1. **The numbers are cited.** Three lanes quote primitives by number and the Superdrug map keys on them, so the rows have
   to survive any one programme's folder being reorganised, archived or deleted.
2. **A result is worth more than a description.** A primitive that took a result on one target is the first thing the
   next target running the same stack should read. That only happens if the result lands in the row itself, not in the
   lane's own report.

## 2. The goal, as an outcome

A row a lane can send, and a result that lands in the row it came from. Concretely, a row is only in this library if
it transfers, if no scanner already covers it, and if its precondition is visible from outside (section 3). A result
is only in it if the row's `Tested against` and `Result` cells carry the target, the date and the control, written by
a script rather than by hand.

Where that stands, as one reading: 209 rows, 266 anchors, 218 of them resolving, and 0 failing the
lint's own L2, L3 or L4 rules (`python3 scripts/knowledge-lint.py --repo . --report`). The two axes account for 156
of those rows: 86 on the stack axis and 70 on the class axis.

Two rows in `FINISH-LINES.md` are this project's own unfinished outcomes:

| Row | Done means | Where it stands |
| --- | --- | --- |
| `FINISH-LINES.md:16` the 3-of-3,000 selection data | The selection data (3 picked out of 3,000, classified and ranked) is a file under `_knowledge/` with its source named, and a row in this README | No update, commit or lane report names it; the base landed at `6063ef11` without it |

`FINISH-LINES.md:12`, the class row `C63`, is closed: the row landed 2026-12-09 as Part 10 of `classes/PRIMITIVES.md`,
provenance `F`, key `X78`, with three anchors that resolve verbatim in the capture and the tip (`X79`) cited by key
because it carries no request line. The count line now reads sixty-seven rows. P3 of that patch, the cache-key field
in `_knowledge/METHOD.md`, has not landed and is the method lane's.

## 3. The shape

### The admission rule

A row is admitted only if it passes all three tests. One failure and the row is refused, however good its source is:

1. **It transfers.** The technique applies to more than one target or to a whole product family. A bug that depends on
   one company's own data model is a finding, and findings live in `programmes/`.
2. **A scanner does not already cover it.** If every scanner ships a template or a check for it, a lane learns nothing
   from the row, and the target's own patching is the answer. This is the test that keeps the library from becoming a
   CVE list.
3. **The precondition is visible from outside.** An operator can tell, without authenticating and without guessing,
   whether the precondition holds on the target in front of them. A precondition that only becomes visible after
   exploitation is not testable, and the row is not admitted.

The tests are applied when a row is written. They are not applied retroactively to the rows compiled before 2026-12-07,
which were admitted under an older test (a public source gives a shape and a precondition): deleting or renumbering
those would break the lanes and programme maps that cite them. The rule governs additions from this date forward, and a
stack row a reader believes fails it is argued in a new row rather than edited in place.

### The row

| Column | What it means |
| --- | --- |
| `ID` | the primitive's permanent number. Numbers `1`-`42` are the stack axis, `C1`-`C67` are the class axis, and neither space is reused |
| `Primitive` | the class in one line, in the words an operator would use |
| `Class` | authz, authn, session, business logic, injection, crypto, transport. On the class axis the cell reads `family / domain`, such as `business logic / coupons`, so a row is findable by the target in front of you as well as by the technique |
| `Precondition it needs` | **the load-bearing cell.** A primitive whose precondition does not hold is not a candidate, whatever its CVSS. Where a source gives none, the cell says `not stated` |
| `Shape` | the request or sequence, copied from a public source. Where no source gives one, the cell says the shape is unknown rather than inventing it |
| `Provenance` | **F** a disclosed finding, with the request that finding used; **D** documented behaviour and something a lane may send; **P** a precondition with no sendable request, so the row is a reading order. Counts and how to treat each are under "What the rows are made of" |
| `Source` | the register key and its grade: **V** read from the source that owns the fact, **O** one organisation's report nobody independent checked, **J** judgement. A key is not a citation by itself; `sources/SOURCES.md` is. On the class axis the cell also carries the date, `X1 V 2026-07-10`, because how old a technique is belongs in the row, and an `M` marks a mirror of an original the reader cannot open |
| `Tested against` | `target, date`. Blank means nobody has taken a result anywhere |
| `Result` | what happened, with the control that makes it a result, and where the evidence sits |

### The stacks

**Ids.** Rows are permanent and global, and the next free number is written here so two lanes do not take the same
range in the same afternoon. **The next free row is 87. The next free source key is S104.** At this revision, the class axis is C1-C68 and its source keys run X1-X89; the next free class row and class source key are C69 and X90, with `C63` landed on 2026-12-09 as Part 10 of that file. X83-X87 are the mattermost block landed on 2026-12-09, which the four mattermost class rows quote: two captures of the plugin and server code at the tags the lab ran, and three run records. X88 and X89 are the two superdrug runs of 2026-12-09 that `C66` and `C67` quote, with S102 the OWASP rule beside `C66` and S103 the pharmacy application's own bundle beside `C67`. X78 and X79 are taken by the two captures of the cache landing of 2026-12-08; `C63` is that request's row, landed 2026-12-09 (patch P2). Read this line, not the highest number you can see in the one file you happen to be reading.

| Stack | File | Rows | What it covers |
| --- | --- | --- | --- |
| `hybris-occ` | [PRIMITIVES.md](hybris-occ/PRIMITIVES.md) | 1-5, 10, 13-15, 29-36, 39-41 (20) | the OCC v2 REST layer: per-user routes, cart and order objects, list APIs, the search facade, cache headers, the routes that fetch a URL |
| `hybris-platform` | [PRIMITIVES.md](hybris-platform/PRIMITIVES.md) | 8, 9, 11, 12, 16-25, 28, 37, 38, 42 (18) | the server core: the authorisation server and its clients, HAC, the form validator, Data Hub, Backoffice, transport |
| `asm` | [PRIMITIVES.md](asm/PRIMITIVES.md) | 6, 7 (2) | the Assisted Service Module webservice: impersonation and customer enumeration |
| `spartacus` | [PRIMITIVES.md](spartacus/PRIMITIVES.md) | 26, 27 (2) | the composable storefront: where the token lives and what the post-login state carries |

A second group covers the clinical vendors rather than the commerce platform, under `clinical/`. It is documented far
worse and the rows say so: sixteen rows, ten of which have no published request shape. Each vendor keeps its own
directory because each is a separate product with a separate identity model, not a layer of one platform.

| Stack | File | Rows | What it covers |
| --- | --- | --- | --- |
| `meddbase` | [clinical/meddbase/PRIMITIVES.md](clinical/meddbase/PRIMITIVES.md) | 55-62 (8) | the patient-portal API gateway: client key, session and CSRF carriers, the SSO login token, anonymous booking, 2FA as per-client configuration |
| `zava` | [clinical/zava/PRIMITIVES.md](clinical/zava/PRIMITIVES.md) | 63, 64 (2) | the hosted identity provider in front of a telemedicine estate: revocation windows, and suspension as the account-level revocation path |
| `healthera` | [clinical/healthera/PRIMITIVES.md](clinical/healthera/PRIMITIVES.md) | 65-67 (3) | two account populations on one platform: the pharmacy's patient list, the staff account's scope, and partner referral handoffs |
| `healthhero` | [clinical/healthhero/PRIMITIVES.md](clinical/healthhero/PRIMITIVES.md) | 68-70 (3) | enrolment by code and by invite across three patient products |
| `wordpress` | [PRIMITIVES.md](wordpress/PRIMITIVES.md) | 43-54 (12) | plugins, themes and the PHP under them: AJAX handlers and their capability checks, nonces, REST permission callbacks, options and meta, SQL built by hand, unserialize, uploads, loose comparison, output escaping. **No standalone filing route:** excluded on the Wordfence track and ineligible unless chained to a critical or high outcome on Automattic, so these rows are components of a chain rather than candidates (`programmes/JOINT-PLAN.md` 3.4) |
| `mattermost` | [PRIMITIVES.md](mattermost/PRIMITIVES.md) | 71-86 (16) | a Go service: API v4's permission model (system scheme, team override schemes, plugin-enforced decisions), its credential surfaces (access tokens, incoming webhook keys, personal access tokens), and the Go classes under it (SQL built by hand, paths, templates, math/rand) |

Stack-wide reading:

| File | What it holds |
| --- | --- |
| [CAPABILITIES.md](CAPABILITIES.md) | the rows grouped by the surface a lane names, upload, token handling, object ownership, caching, with each row's own word printed beside it so the grouping can be checked |
| [capabilities/privilege-escalation-test-identity.md](capabilities/privilege-escalation-test-identity.md) | the capability gap behind the privilege-escalation class: the estate can mint the bottom rung and the top of a target's permission model and not the middle, with the refusal that stops it. A limit, not a target fact |
| [CATALOGUE.md](CATALOGUE.md) | every row in the tree, one line each, grouped by the family its shape belongs to. Generated by `scripts/knowledge-catalogue.py`, whose `--check` proves it still matches the rows |
| [DESIGN-ERRORS.md](DESIGN-ERRORS.md) | what this architecture gets wrong by design: the operator's model, not a manual summary |
| [GAPS.md](GAPS.md) | plausible primitives with no public writeup, ranked by impact if true, `K1`-`K10` and `K37` |
| [sources/SOURCES.md](sources/SOURCES.md) | the source register: `S1`-`S103` for the sources the stack files and the class rows share and `X1`-`X89` for the rest of the class axis, each with its URL, date, grade and a stored capture |
| [clinical/IDENTITY-MODELS.md](clinical/IDENTITY-MODELS.md) | the four clinical vendors drawn as an operator needs them: where each session lives, what carries it, which component validates it, what the vendor documents about lifetime and revocation, and the one question to ask first |

The class axis:

| Axis | File | Rows | What it covers |
| --- | --- | --- | --- |
| `classes` | [PRIMITIVES.md](classes/PRIMITIVES.md) | `C1`-`C67` (66) | the technique axis, in nine parts: surfaces with no settled model yet (agent tool calling, MCP servers, OAuth and SAML chains, cache deception and cache poisoning, CI/CD and supply chain); business logic a scanner cannot see (loyalty arithmetic, coupons and voucher stacking, refunds, price and payment manipulation, subscription and trial boundaries, referrals, gift cards); the assistant surface; the primitive that transfers out of a recent unusual disclosure; the classes he named on 2026-12-07; a provider control plane that dials what the caller names; an admin API with an assistant as a second front door, and the identity end: a route that answers without a session, and a representation that carries more than the page |

The axes cross-reference and do not duplicate. `C24` cites the same source as stack row 33: the stack row is the
product reading of it, the class row is the technique. A result on a class row lands in the class file, a result on a
stack row lands in its stack file, and neither is a substitute for the other.

**The class files are a third layer, under `classes/knowledge/`.** `classes/PRIMITIVES.md` holds the technique
rows; these twelve files hold, per class, the falsifier that closes it, the requests that took results with their
anchors, the split between what paid and what did not, and where the class is reached on a stack this estate has
mapped. `INDEX.md` is the page a lane loads before its first request, and `MEASURE.md` says per class what changes
tomorrow and which number moves. Their ids are class-local (`SQLI-1`, `SSRF-1`) and do not consume the `C` space;
where a `C` row holds the technique, the class file names it rather than restating it.

**Reachability is a separate file.** `classes/MAP-superdrug.md` says which of the class rows could apply to each
user-scoped list route and each named surface on the one estate we hold, and which ten reach nothing there. A class row
is a technique; whether it is worth a day on a particular target is that file's question.

**The class axis has its own source keys, `X1`-`X89`, in the same register.** The `S` series is consumed by whichever
stack lane is writing that day, and a second axis appending to the same series collides with it the first time two lanes
push in the same hour. The `X` keys sit in `sources/SOURCES.md` beside the `S` keys and are never reused.

The economics axis:

| Axis | File | Rows | What it covers |
| --- | --- | --- | --- |
| `economics` | [economics/README.md](economics/README.md) | four files | what the payer's own table pays, by class and by programme: the payout curve with range and median rather than the top of the band, the programmes worth entering and the ones to stop reading, what our eleven answered filings earned, and what one accepted report costs in hours. Every price carries the page it came from and the date it was read |

**A price is a claim about a page on a day, not a fact about a programme.** That is why this axis is written with a date
on every row and why its keys are `E1`-`E22` in [economics/SOURCES.md](economics/SOURCES.md) rather than in
`sources/SOURCES.md`: every row there needs a stored capture, and a capture of a payout table is worth less than the
date it was read, because the payer changes the table without notice and the capture cannot say when. The `E` register
keeps the URL, the date and the grade, which is what a price is worth.

## 4. What is built today

| Thing | Count | How it was counted |
| --- | --- | --- |
| top-level entries under `_knowledge/` | 11 markdown files and 16 directories | `ls _knowledge/` |
| markdown files in the tree below it | 286 | `find _knowledge -name '*.md'` |
| stack rows | 86 across 10 stack files | `ls _knowledge/*/PRIMITIVES.md`, then the row cells |
| class rows | 67, `C1` to `C67` | `python3 scripts/knowledge-wiring.py --repo .` |
| class files under `classes/knowledge/` | 15, plus `INDEX.md`, `MEASURE.md` and `CROSSWALK.json`; the wiring gate counts the same 15, having stopped counting `MEASURE.md` as a class on 2026-12-09 | `ls _knowledge/classes/knowledge/` against `python3 scripts/knowledge-wiring.py --gate` |
| rows the lint reads / anchors / resolving | 209 / 266 / 218 | `python3 scripts/knowledge-lint.py --repo . --report` |
| anchors that fail the lint's L2, L3 or L4 rules | 0 | same command |
| rows with no anchor | 0 | same command |
| source keys | `S1`-`S104` and `X1`-`X89` in `sources/SOURCES.md`, `E1`-`E22` in `economics/SOURCES.md` | the register files themselves |

`python3 scripts/knowledge-wiring.py --gate` reads `CLEAN`: 5 entry points, 5 pipelines, 12 class files, 0 failures,
and no declared-pending id, because the last one (`C63`) landed.

**What the map does not cover.** Three entries arrived on 2026-12-09 with their own rows already written
(`CAPABILITIES.md`, `CATALOGUE.md`, `capabilities/`), and eight still have no row anywhere in this file: `AUDIT/`,
`EXCLUSIONS-AUDIT.md`, `LANES.md`, `METHOD.md`, `REPORT-2026-12-08-0700.md`, `RUNS.md`, `from-finding-to-paid/` and
`prior-art/`. A reader who trusts the tables above will not learn that `AUDIT/BENCHMARK-2026-12-09.md` holds the
estate's external comparison, or that `prior-art/` holds the eight-repository read the harness's nine changes come
from. That is a gap in this map, not in the library.

**What is not measured.** `knowledge-sync` stays NOT MEASURED rather than being made to pass: there is no mirror
checkout and no token, and he ruled that check is his to make (`_shared/DAILY/2026-12-09.md:22`).

## 5. What is next

One step: **land the 3-of-3,000 selection data as a knowledge file with a row in this README** (`FINISH-LINES.md:16`).
It is the nearest open finish line this project owns, it is not blocked on him, and it needs a file and a row, nothing
else.

The row it replaces is closed: `C63` landed 2026-12-09 as Part 10 of `classes/PRIMITIVES.md`, so the nearest finish
line this project had is now a row in the library rather than a patch in `_shared/patches/`.

## 6. Results

**Provenance answers where the claim came from. F/D/P answers what a lane can send.** A reader who conflates them will
think a well-sourced row is a runnable one.

The first question lives in the `Source` cell - a key, a grade, a date, and an `M` for a mirror on either axis, or
`(lab)` for a demonstration - and it is answered row by row rather than counted here. The second is the column below,
on both axes.

Every row on the stack axis - 86 rows across ten stack files - carries a `Provenance` value. The class axis (`classes/PRIMITIVES.md`, `C1`-`C72`) carries the same column across seventy-two rows. The full library has 158 rows. Counts are from the row cells: class **F 36, D 29, P 7**; stack **F 5, D 40, P 41**. Both are recounts, not statements: `python3 scripts/knowledge-wiring.py --repo .` refuses a count in this file that the cells do not support, so no number here is written in two places and left to drift.

| Provenance | Rows | How a lane should treat it |
| --- | --- | --- |
| **F** | 41 | A disclosed finding, and the shape cell names the request that finding used. Reproducible from the row: send it, and if it holds it is a finding. The only value that is a technique |
| **D** | 69 | Documented behaviour and something a lane may send - a path, a parameter or a hook. Not a known bug: a 200 means the platform did what its documentation says. The line between `F` and `D` is where the shape comes from, not who published the source: a vendor's advisory or document that prints the request is `F`, and `D` is where the shape is inferred from prose. Use it to establish a boundary or a control, not as a finding. On the class axis it covers a mirror or a lab, where the shape is stated but the row itself says it cannot be confirmed against a live target - the same value for the same reason |
| **P** | 48 | A precondition and no sendable request. A reading order that ends in source: read the code the precondition names, and only then write a shape. Nothing is sent from a P row until that reading is done. On the class axis it covers a chain told in prose, with no request to lift out of the row |

By axis: the ten stack files hold **F 5, D 40, P 41** over 86 rows, the class axis **F 36, D 28, P 7** over 71.
The per-stack table below is the stack half of that, and it adds up.

**Two of the ten stack files hold a reproducible technique between them.** The other eight hold none, and a lane choosing
where to spend a day should read this table before it reads a row count:

| Stack | Rows | F | D | P |
| --- | --- | --- | --- | --- |
| `hybris-occ` | 20 | 2 | 11 | 7 |
| `hybris-platform` | 18 | 3 | 4 | 11 |
| `asm` | 2 | 0 | 2 | 0 |
| `spartacus` | 2 | 0 | 2 | 0 |
| `wordpress` | 12 | 0 | 6 | 6 |
| `mattermost` | 16 | 0 | 7 | 9 |
| `clinical/meddbase` | 8 | 0 | 7 | 1 |
| `clinical/zava` | 2 | 0 | 1 | 1 |
| `clinical/healthera` | 3 | 0 | 0 | 3 |
| `clinical/healthhero` | 3 | 0 | 0 | 3 |
| **all** | **86** | **5** | **40** | **41** |

The class axis (`classes/PRIMITIVES.md`, `C1`-`C72`) carries the same column across seventy-two rows. The count is written once, in the count block at the top of
`classes/PRIMITIVES.md`, and it reads **F 34, D 26, P 7** at 2026-12-09 from the cells themselves;
`python3 scripts/knowledge-wiring.py --repo .` refuses a count that the cells do not support. The enumeration
below was made when the axis held 64 rows and names twenty-four `D` rows, so it is short by two: the count block
is the authority. The twenty-four `D` rows it names are the seven
mirrors (C22, C23, C25, C29, C30, C31, C33, C34), the two lab demonstrations (C21, C26), C17 on a study and C24 on the source
the register itself calls a lab, five whose capture holds no request line for the shape they describe (C4, C12, C13,
C28, C35), four graded `D` on 2026-12-07 for stating the shape and printing no payload (C43, C46, C49, C50), two from
Part 5 for the same reason (C58, C59), and the two rows built from our own runs (C61, C62). C39 stays `F`, because its
capture does give the request the row needed. On that axis a row can be well sourced and still be P, and seven are: those
are reading orders, not candidates. **C41 is the one row with no source at all**, and it is here on purpose: a programme
rejected a chain because no row carried it, and an unnamed gap does the work of a verdict. A row that names the primitive
and says it is ungrounded is a better answer than silence.

That the F rows sit in two files is a fact about the sources, not a verdict on the other stacks: WordPress and Mattermost
are documented platforms with no disclosed finding behind these particular rows, and the clinical vendors publish
nothing. A D or P row is still worth having - a boundary, a control, or the order in which to read the code - but it is
not evidence of a bug, and this column exists so nobody has to infer that from the last cell.

**A row count is not a capability count.** Five rows of eighty-six are techniques. If a lane reports "the library covers
this class", ask which F row it means.

## 7. How an agent starts here

Read in this order:

1. `classes/knowledge/INDEX.md`: the page a lane loads before its first request.
2. `classes/PRIMITIVES.md`: the technique axis, and the row that matches what you are looking at.
3. The stack file for the product in front of you, from the table in section 3.
4. `classes/MAP-superdrug.md` if the target is the one estate we hold: it says which class rows could apply to which
   surface there.
5. `sources/SOURCES.md` before citing any row. A key is not a citation by itself.

The commands that are the way in:

    python3 scripts/knowledge-lint.py --repo . --report      # rows, anchors, what resolves, what fails
    python3 scripts/knowledge-wiring.py --gate               # entry points, pipelines, class files, failures
    python3 scripts/knowledge-wiring.py --repo .             # the same, with the count check that refuses drift
    python3 scripts/knowledge-scoreboard.py --repo . --check # the scoreboard against the cells
    python3 scripts/knowledge-result.py --list               # what has no measurement yet, by stack
    python3 scripts/knowledge-return.py --repo .             # which attempt verdicts would land in which class row
    python3 scripts/sync-knowledge.py --primary . --mirror ../hunt-method-layer --check   # mirror drift

### How a result lands

When any lane takes a result on any target, it updates that row in the same commit as the evidence, in this shape:

- **Tested against:** `target, yyyy-mm-dd`. A date range is written as a range and only when the record itself dates the
  measurement no tighter than that.
- **Result:** what the request did, what the control did in the same session, and the row or file that holds it. A
  refusal with no control that could have shown the behaviour is not a result, and it is written down as `unmeasured`
  rather than as a negative.
- A result is one measurement, not a verdict about the stack. It says this deployment answered this way on this date. A
  later target that answers differently gets its own line, and the row keeps both.
- `scripts/knowledge-result.py` writes those two cells for you and refuses the cases that go wrong quietly: an id that is
  not in the library, a second result over one that is already there without `--replace`, a pipe that would break the
  table, and text that names no control and no unmeasured marker. See "Landing a result" below.

### What never changes

The number. Ids are permanent and are never reused or renumbered, because lanes cite them and programme maps key on
them. The class axis has its own space for the same reason, and an id does not move between the axes. A primitive that turns out to be wrong, or a source that is retracted, gets a `Result` that says so; the row is
not deleted and the number is not freed.

### Claimed ranges

Ids and source keys are global, so two lanes writing in the same hour collide. A lane claims its range here, in its own
commit, before it writes the first row, and lands the rows under the same numbers. A claim that is not used is released
in this file when the work is abandoned.

| Range | Sources | Holder | What | Claimed | State |
| --- | --- | --- | --- | --- | --- |
| 71-86 | S84-S97 | the Mattermost stack, `mattermost/PRIMITIVES.md` | API v4's permission model, its credential surfaces and the Go underneath | 2026-12-07 | landed 2026-12-07; 87-88 and S98-S100 released |
| - | S98-S100 | the stack library lane, on the knowledge lane's sourcing | the two Note 3 CVE sources and one CVE record, admitted 2026-12-07 | 2026-12-07 | landed 2026-12-07 |

Before this table existed the ranges were agreed in conversation and two lanes crossed: 43-54 went to `wordpress`, and
55-70 with S63-S83 went to the clinical vendors. Both are landed, so the table starts from the next free number and the
earlier allocations are not up for renegotiation.

### Landing a result with the script

A lane working another programme, or another stack entirely, lands a result without reading this file or the row it is
writing into:

```sh
# what has no measurement yet, by stack
python3 scripts/knowledge-result.py --list

# land one: the two cells, and nothing else in the row
python3 scripts/knowledge-result.py --id 30 --target acme --date 2026-12-08 --result-file /tmp/result.md

# the mirror follows; the script refuses drift rather than overwriting
python3 scripts/sync-knowledge.py --primary . --mirror ../hunt-method-layer
```

Three things the script will not do for you, on purpose:

- **It will not write a result over one that is already there** without `--replace`. Two lanes measuring the same
  primitive on two targets both belong in the row, and the second one arriving is a decision, not an append.
- **It will not accept a refusal with no control.** If the text names neither a control nor a plainly unmeasured state,
  it stops, because a refusal that nothing could have contradicted is not a result.
- **It will not touch a programme's mapping.** If your programme has `programmes/<slug>/KNOWLEDGE.md`, move its
  `Measured here` cell in the same commit; that cell belongs to the programme.

#### The other direction: an attempt's verdict lands in the class row it came from

`scripts/knowledge-return.py` is the return edge. For every `programmes/<slug>/attempts/*.md` that carries a
`primitive:` header it resolves that primitive to the class row whose reach table names it, takes the attempt's
verdict, and writes `<target>, <date>: <verdict> (<attempt file>)` into that row's `Tested against` cell - the same
cell `knowledge-result.py` writes when a lane runs it by hand. Without it the class rows read as built and unused.

It refuses, and changes nothing, when an attempt has no `primitive:`, no verdict, or reaches no class row: a refusal
keeps the file unchanged and the run exits 1, because a silent skip is the thing it replaces.

```sh
# what would land, and every refusal with its reason
python3 scripts/knowledge-return.py --repo .

# land the verdicts
python3 scripts/knowledge-return.py --repo . --write

# the cases the script must get right, before a tree
python3 scripts/knowledge-return.py selftest
```

A stack that is not here yet gets a directory with a `PRIMITIVES.md`, the next free ids, and a row in the two tables at
the top of this file. The ids of the rows already here never move.

### Adding a primitive

- A new SAP note, CVE record or vendor document: a new row in the stack file with the next number, a new `S` key in
  `sources/SOURCES.md`, and the capture stored under `sources/captures/`.
- Every row carries a `Provenance` value, and it is assigned from the shape cell, not from how good the source was: a
  request a lane could send is F or D, and no sendable request is P whatever the documentation says. A row that cites a
  CVE whose shape came from the vendor's generic documentation is D, because the CVE named a class and not a request.
- Public sources only. Writing a row never involves a request to a target, and no request shape is invented: if no
  source gives one, the cell says so and states the precondition instead.
- No credential strings, even expired ones. A value that is a secret in a public source is replaced by a marker that
  names what it was and keeps the surrounding sentence readable.
- A new stack gets its own directory, a `PRIMITIVES.md` with the next free ids, and a row in the two tables above.
- A new class-axis row goes in `classes/PRIMITIVES.md` under the part it belongs to, takes the next free `C` id, and
  passes the three admission tests above before it is written. It names a technique, never a product, and it carries its
  source's date in the `Source` cell.
- **The class axis is uneven by family, and the next free row should fix that rather than widen the deepest part.**
The distribution is in the count block at the top of `classes/PRIMITIVES.md`, and it moves with every row; the
figures below are the distribution as it stood when the axis held forty-one rows, kept because the principle is
what a lane needs, not the count:
  business logic 14, authz 7, authn 5, cache 3, agent 3, parser differential 2, supply chain 2, client-side 2, recon 1,
  cross-chain 1. Inside Part 1's twenty rows, agent tooling takes 7 (C1-C4, C16-C18) and identity/SSO 4 (C5-C8), which
  leaves cache 3, supply chain 2, parser differential 2 and client-side 2 to cover the rest of what a triager sees.
  Cloud, recon and cross-chain have one row each and all three are in Part 3. A row on any of those is worth more than a
  better row on agent tooling, and C41 did not improve the balance: it is a fifteenth business-logic row.
- A new class-axis source takes the next free `X` key in `sources/SOURCES.md` and a capture under `sources/captures/`.
  `X` is a separate series on purpose: the `S` keys are consumed by whichever stack lane is writing that day, and two
  lanes appending to one series collide the first time they push in the same hour.

### Ids that are not library ids

`programmes/superdrug/SYSTEM-MAP.md` keeps its own `C`, `E` and `G` ids for chains, token edges and trust gaps, and
`programmes/JOINT-PLAN.md` does the same for chains. They are file-local, they are not library ids, and they are cited as
`SYSTEM-MAP C6` or `JOINT-PLAN C5`, never bare. Section 4 of `CONTRACT.md`
makes `C` ids and `E` source keys global: `C1`-`C67` are the class rows and `E1`-`E22` are the economics keys, so a bare
`C6` in a programme file reads as class row 6 and is not. The map carries the matching legend line itself, so the rule
lives where the ids are.

## 8. Out of scope, and not claimed

- Public sources only. Writing a row never involves a request to a target, and no request shape is invented.
- No credential strings, even expired ones. A value that is a secret in a public source is replaced by a marker that
  names what it was and keeps the sentence readable.
- The mirror is not a third copy of this library. Two durable copies exist, this directory and
  `Tawffik/hunt-method-layer`; the export tarball a sync writes is a convenience for the session.
- `classes/MAP-superdrug.md` is one target's reading of the class rows, and it is recorded as such
  (`programmes/superdrug/KNOWLEDGE.md`). It is not a verdict on any other target.
- No purpose is recorded for the 20 repositories the estate names without a binding, and nothing here assigns one.

### The mirror, and the rule that keeps it a mirror

This directory is mirrored, whole and at the same relative path, into `Tawffik/hunt-method-layer`, so a lane that knows
nothing about any one programme can read it. One direction only, primary to mirror:
`python3 scripts/sync-knowledge.py --primary . --mirror ../hunt-method-layer`.

**An edit made in the mirror is not a change.** The mirror is read-only. If something there is wrong it is fixed here and
synced; a change that exists only in the mirror is a fork, and the sync refuses to run until that change is either
brought back here deliberately or reverted. The script fails loudly when the two trees differ in structure instead of
overwriting, and `--check` reports drift without writing anything.

**Two durable copies, not three.** The two repositories are the redundancy: this directory, and the mirror. Each sync
also writes `knowledge-export-<date>.tar.gz` with a manifest of file hashes and the commit it came from, but that tarball
lands on a working box's temporary storage and is a convenience for the session, not a backup. Do not count it as a third
copy, and do not let a reader believe there are three.

The stack files stay free of programme-specific content for that reason: a result here is a target, a date, what
happened and the control. Which of a programme's own records it lands on, and what it means for that programme's map,
stays in `programmes/<slug>/KNOWLEDGE.md`.

## 9. Sources, and the conflicts they carry

Every row below is a place where this tree disagrees with itself. Each was found by reading, and none was settled by
picking the more convenient side.

| # | The conflict | Where both sides are written |
| --- | --- | --- |
| 1 | The class axis's `D` count is 26 in the count block and in `classes/PRIMITIVES.md`, and the enumeration in section 6 names twenty-four. The enumeration was written at 64 rows, and a sentence beside it still counts the class axis's P rows as eight where the count block reads seven. | this file, section 6, against the count block at the top of `classes/PRIMITIVES.md` |
| 1b | The previous revision of this file carried the provenance paragraph twice inside one line, the second copy a day behind the first (66 rows against 67, `F 33` against `F 34`). A reader took whichever copy they landed on. The duplication was introduced by an edit that appended instead of replacing, and this revision removes it. | `git diff f1a0aa48..dcc07779 -- _knowledge/README.md` |
| 2 | The class axis's source keys are given as `X1`-`X89` in the register and in the ids paragraph, and as `X1`-`X80` in one sentence of section 3. The register wins, and the sentence was corrected to `X1`-`X89` in this revision. | `sources/SOURCES.md` against the former section 3 |
| 3 | `CONTRACT.md` section 4 said `C1`-`C40` are the class rows while the axis holds `C1`-`C67`. Corrected here; `CONTRACT.md` itself was not edited. | `_knowledge/CONTRACT.md` section 4 against `classes/PRIMITIVES.md` |
| 4 | `FINISH-LINES.md:47` counts "48 anchors that do not resolve" as debt, while the lint reads those 48 as `[A: none]` by design (a row whose shape must say `Unknown` or `no request`, with provenance `P`) and reports 0 failures. The finish line is counting a rule as a defect. | `FINISH-LINES.md:47` against `python3 scripts/knowledge-lint.py --repo . --report` |
| 5 | The ids paragraph in section 3 lost the head of its last sentence, which left a fragment starting "line, not from the highest number". Restored here as "Read this line, not the highest number you can see in the one file you happen to be reading." | this file's previous revision |
| 6 | The class axis's family distribution in section 7 was written at 41 rows and the axis now holds 66. The figures are kept, labelled with the row count they belong to, because the principle is what a lane needs. | section 7 against the count block in `classes/PRIMITIVES.md` |
| 7 | Eight top-level entries have no row in this map (section 4). The map is not the tree. | `ls _knowledge/` against the tables in this file |
| 8 | `C63` was declared-pending by the wiring gate while `FINISH-LINES.md:12` called it debt. Both closed on 2026-12-09 when the row landed, so the two files now agree; the conflict is recorded because the shape recurs whenever a row is asked for before it is numbered. | `FINISH-LINES.md:12` against `python3 scripts/knowledge-wiring.py --gate` |

Unconfirmed, and marked as such:

- The count in the count block is only as good as the cells under it. It is recounted by a script, not audited by a
  reader, and no row has been re-checked against its stored capture since it was written.
- `C41` is the one row with no source at all, and it is here on purpose (section 6). A reader looking for a complete
  source chain will not find one there.
- The mirror's state is unknown from this tree: no checkout and no token (section 4).

## 10. Connections

**Read first, in this order:** `classes/knowledge/INDEX.md` → `classes/PRIMITIVES.md` → the stack file for the
product → `classes/MAP-superdrug.md` (for the one estate we hold) → `sources/SOURCES.md`.

**What this project takes from:**

- `programmes/<slug>/attempts/*.md`: every attempt that carries a `primitive:` header is the input to
  `scripts/knowledge-return.py`, which writes its verdict into the class row that names it. Without attempts, the
  class rows read as built and unused.
- `_knowledge/AUDIT/BENCHMARK-2026-12-09.md` and `economics/`: the numbers that make a class worth a day.
- The harness: `scripts/knowledge-lint.py` and `scripts/knowledge-scoreboard.py` are gate rows in
  `scripts/gate-loop.py`, so every push re-reads this library.

**What this project gives to:**

- `programmes/`: the primitive every attempt is bound to. Chain link 7 (`scripts/zt_gate.py`) refuses an attempt with
  no primitive, and link 2 compiles the lane briefs from these rows.
- `_shared/TARGET-STRUCTURE.md` and the scope files: link 6 and link 10 read the class rows and the stack files.
- The mirror `Tawffik/hunt-method-layer`, one direction only, primary to mirror. An edit made in the mirror is a fork,
  not a change, and the sync refuses to run until it is brought back or reverted.

**Gates, and where their definitions live:** `scripts/gate-loop.py` holds the list; `scripts/knowledge-wiring.py`,
`scripts/knowledge-lint.py`, `scripts/knowledge-scoreboard.py` and `scripts/knowledge-join-gate.py` are the rows that
read this library. `_knowledge/CONTRACT.md` is the prose those gates enforce, and `_knowledge/LANES.md` is who owns
which file.

**One-way links, recorded as one-way:** the mirror reads this directory and is never read back by it. `_ingest/`
feeds sources into the tree and reads nothing from here.

### Which programme reads which stack

| Programme | Stacks | Its mapping file |
| --- | --- | --- |
| Superdrug (A.S. Watson) | hybris-occ, hybris-platform, asm, spartacus | [programmes/superdrug/KNOWLEDGE.md](../programmes/superdrug/KNOWLEDGE.md): which primitives apply, the `SYSTEM-MAP.md` row each attaches to, the `LIFECYCLE.md` row that carries it, and what has actually been measured here |
| WordPress plugins (Wordfence track) | wordpress | no mapping file yet: the plugin rounds and their verdicts live in `programmes/wordpress-plugins/notes/`, and a mapping is worth writing once a lane works a plugin against these rows |
| Mattermost (Bugcrowd MBB) | mattermost | no mapping file yet: the four packages in `submissions/packages/` and the rounds in `programmes/mattermost/` predate this stack, so the mapping is worth writing before the next round runs |
| Superdrug clinical estate | meddbase, zava, healthera, healthhero | the same mapping file, for the vendors behind the clinical hosts. The evidence that each vendor sits there is `S69` (the clinic network running on Meddbase) and `S71` (the online doctor site's notice naming Health Bridge Limited, trading as Zava); the other two are recorded in the programme's own map, not here |
