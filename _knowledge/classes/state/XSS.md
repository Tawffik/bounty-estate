# XSS - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/XSS.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| X7 / X8 / X9 - the storefront hash route, the OneTrust `geo` parameter, and the CMS read side | superdrug | X7 dead with a live control; X8 UNMEASURED(control) then UNMEASURED(edge) on a fresh session; X9 closed on the read side with steps 1 and 2 as its control | `programmes/superdrug/03-evidence/XSS-BLOCKA-2026-12-09.md` | three measured rows in one file, each with its own control |
| WP-2 - stored XSS through Elementor raw sinks | wordpress-plugins | in `submissions/_QUEUE.md` as WP-2, class `xss`, with the save-time kses control recorded | `submissions/_QUEUE.md` row WP-2 | staged in the queue |

## The falsifier

The payload executes in the page, with a live control proving the instrumentation records a hit. See section 1 of `XSS.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
