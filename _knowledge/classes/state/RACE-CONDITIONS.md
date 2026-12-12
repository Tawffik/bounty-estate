# Race conditions - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/RACE-CONDITIONS.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| - | - | **nothing held**: no race or concurrency instance has been measured here; the word appears in analysis files but no row in this estate is a race measurement | - | empty rather than absent |

## The falsifier

Two requests that must be serialised both succeed, with the second one's success visible in the server's own record. See section 1 of `RACE-CONDITIONS.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
