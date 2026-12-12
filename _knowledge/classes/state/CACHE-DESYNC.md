# Cache desync - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/CACHE-DESYNC.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| F13 - a personalised loyalty balance marked publicly cacheable with no cache key on the customer | superdrug | in `submissions/_QUEUE.md` as F13, class `cache_misconfiguration` | `programmes/superdrug/02-findings/F13-loyalty-points-publicly-cacheable.md`, `programmes/superdrug/03-evidence/f13-cacheability-raw-requests-2026-12-05.md` | staged in the queue |

## The falsifier

A personalised response is stored under a key that another caller can reach: fetch as A, fetch as B, and see whether B's response is A's. See section 1 of `CACHE-DESYNC.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
