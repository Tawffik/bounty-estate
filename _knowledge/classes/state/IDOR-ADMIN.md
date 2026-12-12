# IDOR and admin - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/IDOR-ADMIN.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| F10 - a customer's loyalty record returned to an anonymous caller from name, date of birth and postcode | superdrug | in `submissions/_QUEUE.md` as F10, class `authorization` | `programmes/superdrug/02-findings/F10-loyalty-search-disclosure.md` | staged in the queue |
| Organization isolation - another organization's event payloads, credentials or configuration | hookdeck | BLOCKED-ON-OWNER: every measurement in the class needs an account only he can create | `programmes/hookdeck/LIFECYCLE.md` row 1, `programmes/hookdeck/05-lanes/org-isolation-plan.md` | blocked rather than negative, and the blocker is named |

## The falsifier

The same request with another principal's identifier is refused, and the refusal is the object's own check rather than a 404 from a different route. See section 1 of `IDOR-ADMIN.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
