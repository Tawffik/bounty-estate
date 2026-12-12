# Unauthenticated reads on hidden routes - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/ANON-READ.md`. This
file does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| 88 documented GETs asked with no token, superdrug | superdrug (`api.superdrug.com`, `www.superdrug.com`) | **measured, no verdict**: the answers are in the attempt and the attempt does not close them | `programmes/superdrug/attempts/2026-12-07-anonymous-get-sweep.md` | the run recorded status, byte count and `cache-control` per path, and wrote no `**Verdict.**` paragraph, no `verdict:` line and no `## Result` section, so `scripts/knowledge-return.py --repo .` refuses it and nothing lands in this class. The verdict is the attempt lane's (`_knowledge/AUDIT/OPEN-ITEMS-2026-12-09.md` `K-10`) |

## The falsifier

The same route refused without a credential and accepted with the account's own credential, in the same minute, one
variable apart. See section 1 of `ANON-READ.md`.

## What would change this file

The attempt lane's verdict on the sweep, which turns the row above into a landed measurement or a closed negative, and
then the class-axis row it feeds in the same commit. Until then the row says what it says.
