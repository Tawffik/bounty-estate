# Injection family - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/INJECTION-FAMILY.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| Template injection on the storefront search and 404 paths | superdrug | measured, negative, with a literal control in the same page | `programmes/superdrug/03-evidence/TEMPLATE-INJECTION-2026-12-09.md` | closed negative; the control is why it counts as measured |

## The falsifier

The payload arrives as data, with a control in the same page proving the instrument would have recorded a hit. See section 1 of `INJECTION-FAMILY.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
