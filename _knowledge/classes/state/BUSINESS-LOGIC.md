# Business logic - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/BUSINESS-LOGIC.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| F8 - a free-form `paymentstatus` body accepted by the order endpoint | superdrug | in `submissions/_QUEUE.md` as F8, class `business_logic`; its own filing status is that row | `programmes/superdrug/02-findings/F8-paymentstatus-free-form-body.md` | staged in the queue and not moved by this file |
| F15 - gift-card barcode generation | superdrug | recorded as a finding file; the queue row is where its filing state lives | `programmes/superdrug/02-findings/F15-giftcard-barcode-generation.md` | held as a finding, not filed by a lane |

## The falsifier

The server recomputes the value from its own record: the tampered request returns the same number as the legitimate one. A flow that answers with the client's number and a state change that justifies it is open. See section 1 of `BUSINESS-LOGIC.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
