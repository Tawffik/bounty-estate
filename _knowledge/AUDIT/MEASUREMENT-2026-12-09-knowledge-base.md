# The knowledge base, measured

**Head measured:** `24ec39b8a8019c4119bf7c9039162b0d0d812313` (`Tawffik/bounty-targets`, cloned 02:36 EET, 9 December 2026),
the commit before the C66/C67 patch. The tree moved to `63589f78` while this was being written: C66 and C67 landed at
`eaa92a19`. Section 1b carries the delta and every other number below is as measured at `24ec39b8`.

**Where this file lives.** `_knowledge/AUDIT/`, beside `QUALITY-AUDIT.md`, because that directory is where measurements of
this knowledge base already live. It is not a new directory and it is not a class file: it holds no row, no Shape cell and
no anchor, and no gate reads it as one.

**Read-only.** Nothing edited, nothing pushed, no rows added, no gates run as a way to change the tree. Every number is
from a script run against the clone; the scripts and their output are named where a number is load-bearing.

**What is measured.** The whole of `_knowledge/` (272 files, 271 markdown, 63,958 lines, 188 stored captures), with the
class axis and the nine class files read row by row, and the skills read as skills. The stack axis (86 rows) is measured
for anchors and sources, not for claim-vs-source row by row; section 7 says why.

---

## 1. Inventory, with sizes

| What | Count | Where |
| --- | --- | --- |
| Files under `_knowledge/` | 272 | 271 `.md` plus `classes/knowledge/CROSSWALK.json` |
| Lines under `_knowledge/` | 63,958 | `wc -l` over the tree |
| Source keys in the register | 187 | `sources/SOURCES.md`: S1-S100, X1-X87 |
| Grades on those keys | V 98, O 85, J 4 | the register's own Grade column, counted |
| Stored captures | 188 | `sources/captures/`; every register key has one, 0 missing |
| Rows on the three axes | 197 | 86 stack, 64 class (`C1`-`C65`, no `C63`), 47 in the nine class files |
| Anchored fragments `[A: ...]` | 241 | 190 with a key, a quote and a capture path; 51 are `[A: none]` |
| Rows with no anchored source at all | 49 of 197 | 41 of 86 stack, 8 of 64 class (`C6 C15 C16 C20 C32 C37 C40 C41`) |
| Class-axis grades | F 32, D 24, P 8 | the `Provenance` column, counted cell by cell |
| Class-file grades | F 24, D 22, P 1 | the same column in the nine files |

**Anchor integrity, checked rather than assumed.** Of the 190 anchored fragments, every key resolves in the register,
every capture path equals the register's `Local copy` for that key, and 189 of 190 quotes appear byte-verbatim in the
capture they name. The one miss is in `_knowledge/AUDIT/QUALITY-AUDIT.md`, an audit document, not a row.

**The gates, quoted as consistency only.** `knowledge-lint` 0 failures (rows 197, anchors 234, resolving 185);
`knowledge-wiring` 0 failures (5 entry points, 5 pipelines, 10 class files); `knowledge-join` CLEAN (64 lifecycle rows,
31 claims matched); `finding-cite` 9 findings, **0 citing, 9 grandfathered, 0 refused**. They say the tree does not
contradict itself. They say nothing about whether it is worth what it cost, which is what the rest of this file measures.

---

## 1b. The delta at 63589f78

The two rows the patch added are inside no count above. Re-counted at `63589f78`:

| Count | At 24ec39b8 | At 63589f78 | Why |
| --- | --- | --- | --- |
| Files under `_knowledge/` | 272 | 276 | the four captures the patch adds |
| Lines under `_knowledge/` | 63,958 | 64,211 | +253 |
| Source keys | 187 | 191 | S102, S103, X88, X89 |
| Stored captures | 188 | 192 | the same four |
| Class rows | 64 | 66 | C66, C67 |
| Class rows with a run behind them | 5 | 7 | C66 and C67 each carry a `Tested against` and a `Result` from our own run |
| Class rows named by a class file | 19 of 64 | 19 of 66 | neither row is named by a class file; `MEASURE.md` mentions both, which is not a class file naming a row |
| Anchored fragments | 241 | 253 | +12, with `[A: none]` at 51 in both |
| Verdict | | unchanged | both rows are `D`, each says in its `Source` cell what its run did not measure, and neither is reachable from a class file |

---

## 2. The class axis, row by row

Four columns, scored separately, as asked.

- **Col 1, is the source real.** Every row except `C41` has a register key whose capture exists and whose path matches.
  Four URLs were re-fetched live on 9 December (`cve.org` CVE-2025-42906, the ToolHive advisories index,
  `portswigger.net/research/http1-must-die`, and the `bugbounty.wiki` page behind C14's mirror): all four answer 200.
  So col 1 is **yes** for 63 rows and **no source at all** for `C41`.
- **Col 2, is it among the best available for the class.** `A primary` = the record that owns the fact (CVE record,
  maintainer advisory, vendor documentation, the finder's own first-party disclosure, or primary research).
  `B writeup` = one organisation's writeup with a request and an outcome, unchecked by anyone else.
  `C mirror` = a page that says it rewrote an original the reader cannot open. `D lab` = a lab or CTF, never a live
  programme. `E own run` = our own run with no published result behind it. `X` = nothing.
- **Col 3, does the claim match the source.** `match (read)` = I read the row against the capture passage and the claim
  holds. `thin (read)` = read, and the row claims more than the anchored fragment carries. `anchor only` = the anchored
  fragment states the claim and I did not deep-read the whole source. `no anchored fragment` = the Shape cell carries
  `[A: none]`, so nothing in the tree can check the claim.
- **Col 4, does anything use it.** `class files` = the nine files that name it. `attempt` = an attempt header cites it
  (rule 61). `PIPELINE` = a target pipeline names its class file. No `C` row is cited by any finding (0 of 9 findings,
  `scripts/finding-cite.py`), and no `C` id appears anywhere in `_knowledge/METHOD.md`.

| Row | Prov | Col 2 tier | Key, grade | Anchors | Col 3 claim | Col 4 class file | Col 4 attempt | Col 4 pipeline |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | F | A primary | X1,X4 O,V | 2 | anchor only | - | - | - |
| C2 | F | A primary | X2 V | 1 | match (read) | - | - | - |
| C3 | F | A primary | X3 V | 1 | anchor only | - | - | - |
| C4 | D | B writeup | X5 O | 3 | match (read) | - | - | - |
| C5 | F | B writeup | X9 O | 1 | anchor only | - | - | - |
| C6 | P | A primary | X10 V | 0 | no anchored fragment | - | - | - |
| C7 | F | B writeup | X11 O | 1 | anchor only | - | - | - |
| C8 | F | B writeup | X12 O | 1 | anchor only | - | - | - |
| C9 | F | B writeup | X13 O | 1 | match (read) | CACHE-DESYNC | - | superdrug |
| C10 | F | B writeup | X14 O | 1 | anchor only | CACHE-DESYNC | - | superdrug |
| C11 | F | B writeup | X15 O | 1 | anchor only | CACHE-DESYNC | - | superdrug |
| C12 | D | B writeup | X16 O | 1 | anchor only | - | - | - |
| C13 | D | B writeup | X17 O | 1 | anchor only | - | - | - |
| C14 | F | A primary | X18 V | 1 | anchor only | REQUEST-SMUGGLING | - | - |
| C15 | P | B writeup | X19 O | 0 | no anchored fragment | REQUEST-SMUGGLING | - | - |
| C16 | P | B writeup | X8 O | 0 | no anchored fragment | - | - | - |
| C17 | D | B writeup | X6 O | 1 | match (read) | - | - | - |
| C18 | F | B writeup | X7 O | 1 | anchor only | - | - | - |
| C19 | F | B writeup | X20 O | 1 | anchor only | - | - | - |
| C20 | P | A primary | X21 V | 0 | no anchored fragment | - | - | - |
| C21 | D | D lab | X23 O | 2 | match (read) | MASS-ASSIGNMENT, BUSINESS-LOGIC | hubstaff, mattermost | mattermost, okx, superdrug, wordpress-plugins |
| C22 | F | C mirror | X34 O | 1 | thin (read) | - | - | - |
| C23 | D | C mirror | X22 O | 1 | anchor only | - | - | - |
| C24 | D | D lab | S39 O | 1 | anchor only | - | - | - |
| C25 | D | C mirror | X25 O | 1 | anchor only | - | - | - |
| C26 | D | D lab | X24 O | 1 | anchor only | - | - | - |
| C27 | F | B writeup | X26 O | 1 | anchor only | - | - | - |
| C28 | D | B writeup | X27 O | 1 | anchor only | - | - | - |
| C29 | D | C mirror | X28 O | 1 | anchor only | - | - | - |
| C30 | D | C mirror | X29 O | 1 | anchor only | - | - | - |
| C31 | D | C mirror | X30 O | 1 | anchor only | - | - | - |
| C32 | P | B writeup | X31 O | 0 | no anchored fragment | - | - | - |
| C33 | D | B writeup | X32,X33 O | 2 | thin (read) | RACE-CONDITIONS | - | okx |
| C34 | D | C mirror | X33 O | 1 | match (read) | BUSINESS-LOGIC, IDOR-ADMIN | - | aiven, mattermost, okx, superdrug, wordpress-plugins |
| C35 | D | B writeup | X20 O | 2 | anchor only | - | - | - |
| C36 | F | B writeup | X35 O | 1 | anchor only | - | - | - |
| C37 | P | B writeup | X36 O | 0 | no anchored fragment | - | hubstaff, perlego | - |
| C38 | F | B writeup | X36 O | 1 | anchor only | - | - | - |
| C39 | F | B writeup | X37 O | 1 | anchor only | - | - | - |
| C40 | P | B writeup | X38 O | 0 | no anchored fragment | - | - | - |
| C41 | P | X none | - - | 0 | no anchored fragment | - | hubstaff | - |
| C42 | F | B writeup | X39,X40 O | 3 | anchor only | - | - | - |
| C43 | D | B writeup | X41,X42 O | 2 | anchor only | - | - | - |
| C44 | F | A primary | X43 V | 1 | anchor only | - | - | - |
| C45 | F | B writeup | X44,X45 O,V | 2 | match (read) | - | - | - |
| C46 | D | A primary | X46,X47 O,V | 2 | anchor only | SSRF | - | aiven |
| C47 | F | A primary | X48 V | 1 | anchor only | IDOR-ADMIN | - | aiven, mattermost, okx, superdrug, wordpress-plugins |
| C48 | F | A primary | X49 V | 1 | anchor only | IDOR-ADMIN | - | aiven, mattermost, okx, superdrug, wordpress-plugins |
| C49 | D | B writeup | X50 O | 1 | anchor only | - | - | - |
| C50 | D | B writeup | X42 O | 1 | anchor only | - | - | - |
| C51 | F | A primary | X51 V | 1 | anchor only | - | - | - |
| C52 | F | C mirror | X52,X53 O | 1 | match (read) | IDOR-ADMIN | mattermost | aiven, mattermost, okx, superdrug, wordpress-plugins |
| C53 | F | B writeup | X54 O | 1 | anchor only | SQLI | - | - |
| C54 | F | B writeup | S32 O | 1 | anchor only | INJECTION-FAMILY | - | mattermost, wordpress-plugins |
| C55 | F | B writeup | X55 O | 1 | anchor only | - | - | - |
| C56 | F | B writeup | X56,X57 O | 2 | match (read) | INJECTION-FAMILY | - | mattermost, wordpress-plugins |
| C57 | F | B writeup | X58 O | 1 | anchor only | INJECTION-FAMILY | - | mattermost, wordpress-plugins |
| C58 | D | A primary | X59 V | 1 | anchor only | INJECTION-FAMILY | - | mattermost, wordpress-plugins |
| C59 | D | A primary | S10,S11 O,V | 2 | anchor only | IDOR-ADMIN | - | aiven, mattermost, okx, superdrug, wordpress-plugins |
| C60 | F | B writeup | X60 O | 2 | anchor only | - | - | - |
| C61 | D | A primary + own run | X61,X62,X63 J,V | 4 | match (read) | SSRF | aiven | aiven |
| C62 | D | E own run | X76 J | 4 | anchor only | - | shopify | - |
| C64 | F | A primary | X81 V | 1 | match (read) | - | - | - |
| C65 | F | A primary | X82 O | 1 | anchor only | - | - | - |

### What the table says as a whole

- **16 rows rest on a primary record** (A), 35 on a single unchecked writeup (B), 8 on a mirror (C), 3 on a lab (D),
  1 on our own run alone (E), 1 on nothing (X). The axis is mostly one organisation's word for it, and the rows say so.
- **19 of 64 rows are named by a class file.** The other 45 are techniques with no request, no falsifier and no control
  behind them. A lane that loads `INDEX.md` gets nine classes and 19 rows out of 64.
- **6 of 64 rows have ever been cited by an attempt** (`C21 C37 C41 C52 C61 C62`). Five of those six carry a
  measurement; the sixth, `C37`, was used as a mapping primitive on hubstaff and perlego.
- **5 of 64 rows carry a run** in their own `Tested against` and `Result` cells: `C21`, `C41`, `C52`, `C61`, `C62`.
  Four of the five record a negative, which is the honest and more useful result: the model held.
- **8 rows rest on a mirror.** `C22 C23 C25 C29 C30 C31 C34 C52` are marked `M` in their Source cell: the page says it
  rewrote an original nobody in the tree has opened. The original is still unread.
- **8 rows have no anchored fragment at all**: `C6 C15 C16 C20 C32 C37 C40 C41`. Seven of the eight do name a source
  key; the Shape cell simply carries nothing from it, so no reader can check the claim without going to the source cold.

---

## 3. The nine class files

| File | Rows | Anchors | Rows with a run | `C` rows it names | Named in a target PIPELINE | Cited by an attempt |
| --- | --- | --- | --- | --- | --- | --- |
| `IDOR-ADMIN.md` | 10 | 14 | 4 (`IDOR-5`, `IDOR-6`, `IDOR-7`, `ADMIN-3`) | C34 C47 C48 C52 C59 | aiven, mattermost, okx, superdrug, wordpress-plugins | yes (`IDOR-5`, 4 refs) |
| `BUSINESS-LOGIC.md` | 7 | 8 | 1 (`BL-7`) | C21 C34 | okx, superdrug | yes (via `C21`) |
| `MASS-ASSIGNMENT.md` | 3 | 5 | 0 | C21 | mattermost, wordpress-plugins | yes (`MA-3`, 2 refs) |
| `INJECTION-FAMILY.md` | 5 | 5 | 0 | C54 C56 C57 C58 | mattermost, wordpress-plugins | yes (`C56`, closure record) |
| `CACHE-DESYNC.md` | 5 | 7 | 0 | C9 C10 C11 (+`C63` requested) | superdrug | no |
| `SQLI.md` | 5 | 6 | 0 | C53 | none | no |
| `SSRF.md` | 4 | 7 | 0 | C46 C61 | aiven | no (`C61` was cited, the file was not) |
| `REQUEST-SMUGGLING.md` | 4 | 4 | 0 | C14 C15 | none | no |
| `RACE-CONDITIONS.md` | 4 | 4 | 0 | C33 | okx | no |

All nine carry the same five sections: the falsifier that closes the class, the requests that took results with their
anchors, what separated the paid report from the unpaid, the reach on a stack we have mapped (rule 71), and what the file
does not hold. None carries an `[A: none]`. As a document type they are the strongest thing in `_knowledge/`: 60 anchored
fragments, 47 rows, 0 unresolved.

**Invoked, in the only sense that counts.** A file was invoked when a record shows it changed what a lane did:
`IDOR-ADMIN.md` (the mattermost lab ran the falsifier's two-account, owner-side, nonexistent-id control and closed four
route families), `MASS-ASSIGNMENT.md` (`MA-3` in the hubstaff attempt), `BUSINESS-LOGIC.md` (the hubstaff attempt cites
`C21` and names the file). `INJECTION-FAMILY.md` was read by the superdrug template-injection lane and the lane closed
`UNMEASURED` without sending a request, which is a real decision but produced no measurement. The other five
(`SQLI`, `SSRF`, `CACHE-DESYNC`, `REQUEST-SMUGGLING`, `RACE-CONDITIONS`) have no record of a lane using them on a target.

---

## 4. The strength verdict, in numbers

| Question | Number | Where it comes from |
| --- | --- | --- |
| Rows with a run behind them | **5 of 64** class, **5 of 47** class-file | `Tested against` filled, counted |
| Rows with only a document behind them | 58 of 64 class | 64 minus 5 measured minus `C41`, which has a run but no source |
| Rows with nothing behind them | **0** | every row but `C41` has a source; `C41` has a run |
| Rows nothing cites | **45 of 64** class rows, 2 of 9 class files | no class file names the rows; `SQLI.md` and `REQUEST-SMUGGLING.md` are named by no pipeline and no attempt |
| Rows cited by a finding | **0 of 111** | `finding-cite`: 9 findings, 0 citing, 9 grandfathered |
| Rows that are the only row for their class family | **7** (`recon`, `logic`, `rce`, `csrf`, `ssti`, `lfi`, `rfi`) | family counts |
| Rows that are the only row for their family/domain pair | **41 of 64** | 52 distinct pairs, 41 with one row |
| Class files missing entirely | **7 families, 21 rows** | agent 8, authn 6, supply chain 2, client-side 2, recon 1, logic 1, csrf 1 |
| Class rows with a class file | 19 of 64 | section 2 |
| Anchored fragments that resolve | 190 of 190, 189 byte-verbatim | my own pass, independent of the lint |
| Mirrored rows, original unread | 8 | the `M` marks |

**The one-sentence verdict.** The tree is internally consistent and its citation discipline is unusually good: 190 of 190
anchors resolve and 189 are verbatim, and the two rows I expected to overreach state their own limits in the row. What it
is not is used. Five of 64 class rows have a run, 19 are reachable from a class file, six have ever been cited by an
attempt, and not one finding has ever cited a row.

---

## 5. The skills

There is no `SKILL.md` anywhere in the tree. The skills are two sets: the 21 files in `playbooks/` (20 field playbooks plus
the index), and the nine class files, which are procedures with a falsifier, a control and a refusal.

### 5a. The playbooks

| Playbook | Complete: steps, gate, refusals | Bound to | Invoked on a real target | Distinct |
| --- | --- | --- | --- | --- |
| `spec-vs-behaviour.md` | 11 sections, checklist, 7 refusal lines | `programmes/_INDEX.md`, `_shared/spec-vs-behaviour-sweep-2026-12-06.md` | **yes**: 7 targets, runner named, verdict recorded, changed what the estate planned to re-test | yes |
| `security.md` | 9 sections, 7 numbered steps, checklist, 11 refusal lines | `_shared/METHOD-LAYER.md` (3 citations), `_shared/PHASE-ASSIGNMENT.md` | **partly**: used as the standard for the mattermost review ("five areas reviewed, five negative verdicts"), which is a review record, not a run of the playbook's own steps | yes |
| `recon.md` | long-form, no `##` sections, no checklist, 12 refusal lines | `_knowledge/METHOD.md`, `scripts/knowledge-wiring.py` | no | yes |
| `osint.md` | long-form, no checklist, 14 refusal lines | index only | no | yes |
| the other 16 field playbooks | same 6-section template, checklist present, 0 to 6 refusal lines each | `_shared/START-HERE.md` index line, `_shared/CAPABILITIES.md` for 5 of them | no | yes, by text: the highest 5-gram similarity between any two is 0.06 |

**Skills verdict, in his terms.** Of 20 playbooks, **one** has changed a decision on a real target and produced a record
of it (`spec-vs-behaviour.md`, 7 targets), and **one** more has been used as the standard for a real review
(`security.md`). The other 18 are index entries. That is the honest count, and it is the sentence worth giving him: the
playbooks are a library of standards that nothing reads on the way into a run.

### 5b. The class files, as skills

Nine of nine are complete enough to act on: a falsifier, the requests with anchors, the paid/unpaid split, the reach, and
a section naming what they do not hold. Nine of nine are bound: `INDEX.md` is loaded at METHOD stage **S5** ("before the
sweep sends its first request"), and section 4 of each is the rule 71 stack line. Five of nine are named in a target
pipeline. **Three** have changed what a lane did with a measurement behind it (`IDOR-ADMIN`, `MASS-ASSIGNMENT`,
`BUSINESS-LOGIC`); one more changed a lane's decision without a measurement (`INJECTION-FAMILY`); five have never been
opened by a lane on a target.

So: **3 of 29 skills** in the estate (20 playbooks plus 9 class files) have changed a decision on a real target with a
measurement behind it. Four counting the one that stopped a lane without a run. The rest are unread, and that, not the
row count, is the number that answers "is what we have enough".

**Would one more skill make a difference?** Yes, and not because of the count. The gap is not a missing document type; it
is that a lane can reach 19 of 64 techniques and nothing routes a finding back into the axis. A tenth class file would be
read as little as `SQLI.md` is today. What would move the number is binding the files that exist to the lanes that run
them: `SQLI.md` and `REQUEST-SMUGGLING.md` are named by no pipeline at all, and the estate holds a SQLi CVE on the
superdrug stack.

---

## 6. The gap list, ranked by what it costs

Ranked by whether the absence lets a lane miss a real surface, not by how cheap the fill is.

1. **45 of 64 class rows have no class file.** The seven families no file reaches: agent (8 rows: `C16 C17 C18 C42 C43 C44 C50 C51`), authn/identity (6: `C4 C5 C6 C7 C36 C64`), supply chain (2: `C12 C13`), client-side (2: `C19 C20`), recon (1: `C37`), logic (1: `C40`), csrf (1: `C55`). A lane on an MCP or assistant surface, which is where
   Part 1 and Part 3 of the axis spend 19 rows, opens `INDEX.md` and finds nothing to run. To close: one file per family,
   in the shape of `IDOR-ADMIN.md`, starting with agent and authn. Cost: a build, not a citation.
2. **No XSS row and no XSS file.** Zero rows carry the class, though the estate already holds the sources (`S42`, the
   Spartacus redirect-sanitising PR; `x56`, stored XSS in the same report as the SSTI row) and the superdrug XSS sheet
   binds to `map_missing`. To close: one row from `S42`, one file, one falsifier (the response's own encoding at the
   sink). This is the largest single class with nothing behind it.
3. **No upload row and no upload file.** The superdrug upload lane ran (`UPLOAD-U1-2026-12-09.md`) and had to bind to
   `C47`, `C57`, `C64` as "nearest", because the class has no row. To close: one row from the lane's own empty-POST
   result plus the handler source it already holds, then a file.
4. **`SQLI.md` serves nothing.** It is named by no pipeline, no attempt, no lane, while `CVE-2026-89113` sits on the
   superdrug stack and `GAPS.md` `K2` has a lane assigned to it. To close: one line in `targets/superdrug/PIPELINE.md`
   naming the file, and the lane's first request taken from section 1 of the file. Cost: an hour, and it is the cheapest
   real win in this list.
5. **Findings cite nothing.** 9 of 9 findings predate the citation rule and are grandfathered. The loop the library is
   supposed to learn from has never run: no finding has ever landed a result back into a row. To close: one new finding
   written with a row id in it, which `finding-cite --strict` will then enforce.
6. **8 class rows rest on a mirror.** `C22 C23 C25 C29 C30 C31 C34 C52`. The original is one fetch each. Until then the
   row's shape is second-hand and a lane building a run on it is building on a rewrite.
7. **`C63` is requested and not written.** The cache class file asks for it; `knowledge-wiring` lists it as
   "declared-pending, not a failure". The cache file has 5 rows and 0 measurements partly because of it.
8. **8 class rows have no anchored fragment** (`C6 C15 C16 C20 C32 C37 C40 C41`), and they are exactly the 8 `P` rows:
   every row graded "a reading order, nothing to send" carries nothing from its source either. That is honest for a
   reading order and still leaves the `P` bucket unverifiable from the tree.
9. **`MAP-superdrug.md` says "the forty rows".** The axis has 64. The map that decides whether a class row is worth a day
   on our one live estate is 24 rows out of date, and it is the file a lane uses to decide what to try next.

---

## 7. What this does not measure

- **Claim-vs-source for 51 of 64 class rows.** I read 13 rows against their captures. The other 51 are scored
  `anchor only`: the anchored fragment states the claim, and I did not open the whole source. A row can pass that test and
  still overreach in the sentence the anchor does not cover. `C33` is the example I did catch.
- **The stack axis, row by row.** 86 rows, 41 of them with no anchored fragment, were measured for source and anchor only.
  The same claim-vs-source read has not been done on them.
- **Whether the 187 URLs are still live.** I re-fetched four. The captures prove what the page said on the fetch date, not
  what it says now. A source that has moved or been rewritten since is invisible to this measurement.
- **The counterfactual.** Nothing here can say a lane would have missed a surface without a file. The "changed a decision"
  test finds the cases where a record shows the file in the lane's hands; it cannot count the lanes that never opened it,
  because the tree does not record reads. There is no denominator.
- **Whether a pipeline naming a class file means anything.** A `PIPELINE.md` naming `IDOR-ADMIN.md` is a plan. It is not
  evidence the lane ran the file's falsifier.
- **Quality of the 20 measurements themselves.** I read the `Result` cells and the attempt files behind the five class
  rows; I did not re-run any of the requests. The estate's own `knowledge-join` gate (64 lifecycle rows, 31 claims) is the
  closest thing to that check and it covers one programme.
- **The economics axis and the 78 scenarios.** Counted for existence (78 scenarios, 11 domains, matching the README), not
  measured for use.

---

## 8. Where a document disagrees with the tree

The tree wins in every case below; each is a number a reader would trust and should not.

| Document | It says | The tree has | File |
| --- | --- | --- | --- |
| `_knowledge/README.md` | class source keys run "X1-X80" (twice) | X1-X87 | `README.md`, the stacks section |
| `MEASURE.md` | mass assignment: 5 measurements, 2 of 3 cells | 0 filled `Tested against` cells in the file | `classes/knowledge/MASS-ASSIGNMENT.md` |
| `MEASURE.md` | IDOR and admin panels: "eleven rows", 3 of 11 cells | 10 rows, 4 filled cells | `classes/knowledge/IDOR-ADMIN.md` |
| `MEASURE.md` | "Twenty measurements across three classes" | 20 attempt captures exist, but only 5 rows carry one and they sit in 2 files | `MEASURE.md` scoreboard |
| `INDEX.md` | "Four `Tested against` cells are filled, holding 15 measurements from 10 attempts" | 5 filled cells in the class files, 5 more on the class axis | `classes/knowledge/INDEX.md` |
| `MAP-superdrug.md` | "the forty rows" | 64 rows | `classes/MAP-superdrug.md` |
| `SOURCES.md` header | "Every URL below was fetched on 2026-12-07" | X83-X87 are 2026-12-09; X86 and X87 are our own runs, not URLs; 115 captures record no fetch time (109 say so verbatim) | `sources/SOURCES.md` |

Those four `MEASURE.md` figures, and the `INDEX.md` one above them, are what this audit found on 2026-12-09, and they are kept as found. The scoreboard has since been re-cut to one counting rule per column: it now reads 22 measurements, 0 of 3 section-1 cells and 2 of 3 reach-table cells on mass assignment, 4 of 10 section-1 cells on IDOR and admin panels, and it does not row the class axis, whose six citations are stated in the sentence above its table.

The SOURCES header is corrected by the C66/C67 patch. The other six are corrected by the patch that lands this document,
except the README one, which C66/C67 also fixed: at `63589f78` the README reads `X1-X89`. They are listed here because the
measurement found them, and a reader at this head should check the tree rather than this table.

---

## 9. What `F`, `D` and `P` actually mean, and what they track

The README defines them: **F** = the Shape cell names a request or payload quoted from a source the reader can open;
**D** = something sendable, but resting on a vendor's description or a second-hand source; **P** = a chain or reading
order with nothing to send.

Read against the rows, they mostly mean what the README says, with three qualifications:

- **F tracks column 1, not column 2.** An F row can rest on a mirror: `C22`, `C23`, `C34` and `C52` are F and `M` at the
  same time. F says "there is a request in this cell that came from somewhere openable", not "the source is good". So the
  grade answers "can I send this" and nothing about "should I believe it".
- **D is doing two jobs.** Some D rows are vendor documentation (`C58`, `C61`, `C59`), which is a primary record of a
  capability but not of a bug. Others are a mirror of somebody's report (`C25`, `C29`, `C30`, `C31`). The first is
  weaker on "is it a bug", the second on "is it real". One letter for both is why the D bucket reads as one thing when it
  is two.
- **P is the honest grade and it is used honestly.** All 8 P rows carry no request, and all 8 carry `[A: none]`, so the
  reading order is not anchored either. `C41` is a P row with no source at all, and it is the one row in the file that
  exists because a programme needed it. It is also one of the five rows with a run behind it. That combination is the
  clearest thing in the axis: a row invented from a need, then measured, is worth more than a row copied from a mirror
  and never tested.

**The grade does not track column 2.** 4 of the 32 F rows rest on a mirror (`C22`, `C23`, `C34`, `C52`) and all 8 `P` rows
carry no anchor at all. If the grade is meant to be read as "how much can I trust this", it is the wrong letter; if it
is meant as "can I send this today", it is the right one and the README's wording already says so.

---

## 10. Recommendation on the grades, for a decision rather than a change

Keep `F`, `D` and `P` as they are for now. They answer "can a lane send this today", which is the question a lane asks when
it opens a row, and that question is worth having answered.

What the grade cannot do is carry the second question, "how good is the source", and it is being asked to carry both. Four
`F` rows rest on a mirror. The `D` bucket holds vendor documentation (`C58`, `C61`, `C59`) and a rewrite of somebody
else's report (`C25`, `C29`, `C30`, `C31`) as one kind of weakness, when the first is weak on "is it a bug" and the second
on "is it real".

Re-grading 197 rows is not a night change and should not be made to fix six numbers in one document. If he wants the second
question answered, the cheap version is a second column that scores the source tier from section 2 (A, B, C, D, E, X) and
leaves `F`, `D` and `P` exactly where they are. That is a decision for him, not a patch from this measurement.
