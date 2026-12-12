# Methodology - lifecycle for classes, duplicate checks and closures

Built 2026-12-11 on the owner's instruction: one system in the repo, not in chat. Three parts, and each one replaces a
place where the estate currently loses a measurement.

## The tree

    _knowledge/classes/CARDS/INDEX.md                     ten class cards, the count, and what each card supersedes
    _knowledge/classes/CARDS/<CLASS>.md                   one file per vulnerability class (10)
    _shared/templates/DUPECHECK.md                        the record block a candidate must carry before filing
    scripts/dupe_record_check.py                          refuses a filed candidate whose record is incomplete
    _shared/gates/DUPE-RECORD.md                          the gate, with the exact line to add to gate-loop.py
    submissions/CLOSED.md                                 every submission a programme has answered, by class

## 1. One file per class, not per target

Ten cards. Each carries the technique as steps, the preconditions, a "Targets tried" table with the date, what was done,
the result and the exact evidence path, the filed rows with what the programme said, whether any programme pays for the
class with the source of that price, and what would make it pay.

The estate already had 15 class files and a generated `LOOKUP.md` that counts 40 classes. What it did not have was a
file per class that carries the attempts and their results, which is why 46 attempts could not be bound to any row. Each
card names the files it supersedes, so the retirement is deliberate.

## 2. The duplicate check is a record, not a heading

The old template asked four questions and required no evidence that anyone looked. The new one requires a block per
source: `searched / where / when / returned`, at least two blocks, plus a verdict. `cannot tell` is a valid verdict and
blocks the filing. `scripts/dupe_record_check.py` reads the blocks and exits 1 for any candidate that has a `REPORT.md`
and an incomplete record, so it drops into `scripts/gate-loop.py` as one line.

## 3. Closures land in git

`submissions/CLOSED.md`: 17 rows, one per answered submission, with target, class, what was submitted, what the
programme said, the reward, the date and the source. A row exists only where a programme replied. The four open Zoho
reports are not rows: an acknowledgment is not a decision.

## What it cost to build, and what it did not do

No entry was invented. Every target, result and evidence path comes from `submissions/LEDGER.md`,
`submissions/OUTCOMES.md`, `_knowledge/classes/LOOKUP.md`, the 19 `DUPECHECK.md` files, or a live measurement taken on
2026-12-11 and named as one.

It does not renumber the existing class files, does not run their generator, and does not touch `scripts/gate-loop.py`.
Those are three small edits the landing lane makes with the files in hand.

## Converted duplicate checks (second change, 2026-12-11)

`converted/<programme>/<finding>/DUPECHECK.md` holds eleven candidates whose existing prose checks were rewritten in the
recorded block form, so `scripts/dupe_record_check.py` can read them. Nine were reformatted from files that already
carried at least two sources; two (mattermost finding-5 and wc-vendors mvdp) were reformatted after a fresh pass on
2026-12-11 that turned up a new source, and those blocks carry that date.

Against `converted/`: 11 candidates, 11 ready, 0 with a REPORT.md and not ready. Five read clear and six read duplicate.
`submissions/CLOSED.md` also gained a short section for candidates closed at the gate and never filed.
