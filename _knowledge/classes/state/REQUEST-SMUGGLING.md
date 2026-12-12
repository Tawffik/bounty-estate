# Request smuggling - the state of our work on this class

**One of the one-file-per-class records.** Each carries the same four things about our own work: the **state**, the
**evidence** (the file it came from, not a summary of it), the **precondition or falsifier** (what has to be true before
the class is reachable, or the test that closes it), and **why it is where it is**. A class with nothing gets an explicit
empty row, because "we have nothing here" is an answer and a missing file is not.

The class itself - the requests, the verdicts, the technique rows - is `_knowledge/classes/knowledge/REQUEST-SMUGGLING.md`. This file
does not restate it; it records what we hold.

## State

| Instance | Programme | State | Evidence | Why it is where it is |
| --- | --- | --- | --- | --- |
| - | - | **nothing held**: no smuggling instance has been measured in this estate | - | empty rather than absent |
| `api.search.ch` (+5 more search.ch/local.ch hosts behind the same edge) | swisscom | **surface only, deliberately not measured**: the edge answers 200 to an HTTP/1.1 request carrying both `Transfer-Encoding: chunked` and `Content-Length: 0`, and to two h2 header blocks RFC 9113 8.2.2 calls malformed (`connection: keep-alive`, `te: chunked`). Which framing the edge chose is **undetermined**, because no differential payload was sent and no second request followed a malformed one on the same connection | `programmes/swisscom/attempts/2026-12-10-h2-api-search-ch.md` (curl frame traces confirm the headers went on the wire) | left open on purpose: the class needs two parsers disagreeing about where a request ends, and getting there means putting a crafted body at a production edge of a programme whose rules say "avoid tests that could impair, interrupt or otherwise damage" services. The owner's decision, with its own limits, is the precondition - not a gap in the work |

## The falsifier

Two parsers disagree about where a request ends, shown by a smuggled prefix reaching the back end. See section 1 of `REQUEST-SMUGGLING.md`.

## What would change this file

A measurement that moves a row, and the register row that follows it in the same commit. Until then each row says what it says, and the empty rows stay visible rather than being tidied away.
