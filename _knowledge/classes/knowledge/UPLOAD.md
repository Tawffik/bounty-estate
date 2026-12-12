# Upload and the file receiver - the request that worked, the test that closes it, and what the record shows

One class with two halves that are usually tested apart: the receiver that decides what an uploaded file is, and the route
that serves it back. The first half is where a lane learns whether the route is the application's or the edge's; the
second is where an upload stops being a stored file and becomes a rendered document. Read this before the first request on
any route that takes a file. The technique rows are `C67` on the class axis, with `C57` for the path half and `C56` for the
case where the stored file is rendered through a template.

**Ids here are local to this file** (`UPL-1` onwards) and do not consume the class-axis `C` space. One row is our own run
and says how far it got; the rest are quoted from stored captures, and `Tested against` stays blank on those until a lane
measures one.

## 1. The falsifier: what closes an upload on a route

A file that executes server-side needs three things at once: an extension the server's own handler maps to code, a path
inside the served tree the file can be reached from, and a server that runs it rather than handing it back. A filter on
one of the three is not a control on the class, and that is the defect the published case in `UPL-2` shows: the extension
blacklist answered a question about server-side execution and the route then served the file as a document.

**What closes the receiver:** a server-side allowlist of extensions, a name the application generates, a real-type check
against that name, and storage outside the webroot (`S104`). The client's `Content-Type` and the client's filename are the
caller's values, not the server's, and a check that reads them measures the caller's honesty.

**What closes the browser half:** the response's own `Content-Type` and its sanitisation. A `.txt` served as `text/html`
executes, and then the class is a stored XSS with the upload as its carrier, which is `UPL-2` here and `XSS-3` in
`XSS.md`.

**Before either:** the receiver answers its own field validation before it looks at the file. That is the control which
tells a lane the route is the application's and not the edge's, and it is the only thing our own run established.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| UPL-1 | A file receiver answers its own field validation before it inspects the file, so the route is the application's and its required fields are named in its own reply | recon / file receiver | An upload route on an application whose API is reachable with a session the product issues to any customer, and the route named in the application's own bundle beside a read-back sibling. The required fields must be ids the programme supplies, not another customer's | Our own run: an empty multipart `POST` to the photo-submission route answered 422 in the application's own envelope naming the two fields it requires as strings, so the handler ran and the edge did not refuse it. [A: X89 "POST /api/v3/mckesson/photosubmit" captures/x89-superdrug-upload-u1-2026-12-09.md] [A: X89 "pharmacyId must be a string, patientId must be a string" captures/x89-superdrug-upload-u1-2026-12-09.md] [A: S103 "/v3/mckesson/photosubmit" captures/s103-superdrug-pharmacy-app-routes.md] The control is the same request with the fields filled and a file attached, which the record could not reach: the ids are not in the programme pack, and the run closed as blocked by design | D | X89 J 2026-12-09, our own run: one empty `POST`, no file sent, the `file` field name UNTESTED. S103 V fetched 2026-12-09, the application's own route list. The row is a receiver identified and not exercised | superdrug app.pharmacy.superdrug.com, 2026-12-09 | Measured to the field error only. 422 naming `pharmacyId` and `patientId` as required strings; nothing created; the `file` field name is UNTESTED |
| UPL-2 | The filter blocks the extensions that run on the server, and the stored file is served back as a document, so the upload executes in the browser instead | xss / stored through upload | A route that accepts a file and a route that serves what was stored, where the type filter is a blacklist of server-side script extensions. Visible from outside: the accepted set includes a text type, and the served response carries an HTML content type | A `.txt` carrying HTML was accepted where `.php` was blocked, and the route the system generated rendered it as a document. [A: X56 "Although there was a basic filter that blocked server-side scripts (such as `.php`), the system generated a dynamic route to render the uploaded content." captures/x56-katrinasec-ssti.md] [A: X56 "POST https://site.target.com/mtt/public/acc/teste/s/base/uploadResource" captures/x56-katrinasec-ssti.md] The control is the same body uploaded with a server-side extension, refused, and the same route serving a harmless image | F | X56 O 2026-04-25, X111 V 2025-01-07, X117 O fetched 2026-12-10 | - | - |
| UPL-3 | The handler decides where the file goes and what type it is from the client's own fields, and the framework's check that compares the real type with the extension is never called | business logic / upload path | A handler that trusts the client's `type` or the filename extension, writes outside the framework's upload directory, or takes the destination path from the request | No request is printed by the source: the reference describes the check core applies, [A: S60 "Attempts to determine the real file type of a file." captures/wp-check-filetype-and-ext.md], and the row is the reading - a plugin that does its own check does not call it. The request to send is a multipart upload with the filename and the type set by the caller, then a fetch of the path the response named | D | S60 V (page dated 2026-08-20, fetched 2026-12-07) | - | - |
| UPL-4 | The upload is closed by four things the server controls, and a check in the browser is none of them | upload / validation | Any route that takes a file, and the question of which of the four the route actually does before a payload is chosen | The rule the row is written against: allowlist the extension, ignore the `Content-Type` the client sends, generate the name, and store outside the webroot. [A: S104 "Validate the file type, don't trust the Content-Type header as it can be spoofed" captures/s104-owasp-upload-cheat-sheet.md] [A: S104 "Change the filename to something generated by the application" captures/s104-owasp-upload-cheat-sheet.md] [A: S104 "Store the files on a different server. If that's not possible, store them outside of the webroot" captures/s104-owasp-upload-cheat-sheet.md] The falsifier is one upload per control: a double extension, a text file whose body is HTML, and the same file fetched from the path the response named | D | S104 V fetched 2026-12-09: the cheat sheet states the four controls and prints no payload, and it says in its own words that blocking extensions is a weak protection on its own | - | - |

## 3. What separated the paid report from the unpaid ones

**This class has no aggregate in the register.** `X65` to `X73` carry a disclosed and paid count for nine classes and
upload is not one of them, so this file quotes no ratio and does not borrow SQL injection's. The class is paid as the
chain it starts, not as the stored file: `UPL-2` paid as a chain to RCE, and the report that carries it is titled for the
template injection at the end rather than the upload at the beginning.

**What the paid ones had.** The path the file was served from, the control upload with a harmless type, and the response
header that shows the document being rendered. `UPL-2` is the cheapest form of that in the estate: one accepted text file,
one generated route, one page that executes.

**What the unpaid ones look like.** An upload that is accepted and never fetched, so nothing is shown about what the
server does with it; an extension blocked on one handler while the destination path is still the caller's; and a
client-side check quoted as if it were the control. Each is a report on a precondition nobody established, which is the
shape `_knowledge/from-finding-to-paid/TRIAGE.md` section 7 records being closed on significance.

**What the sources do not settle.** `UPL-2` is one organisation's writeup of a live engagement with no bounty in the
record, and `UPL-3` and `UPL-4` are documentation rather than disclosures. No capture in the estate pairs a paid upload
with an N/A on the same route, so the claim here is about what a paid report contained, not about how a triager decided.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the file is taken | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you |
| --- | --- | --- | --- |
| An upload handler that decides the type or the path itself | wordpress 52 (type and path decided by the caller, core's own check not called), mattermost 86 (a file id that outlives its container) | The multipart upload with the filename and the type set by the caller, then a fetch of the path the response named | A path that serves the body back with an HTML content type is the browser half; a path that runs is the server half; a uniform 403 on the fetch closes it on that route |
| A receiver behind a session the product issues | superdrug pharmacy application, `C67` and `UPL-1` | The empty multipart `POST`, then the same request with the fields the reply named | A JSON validation error in the application's own envelope is the handler answering; the edge's denial page is not, and the field names come from the application rather than from a guess |
| A file that outlives its container | mattermost 86, filed as `IDOR-7` in `IDOR-ADMIN.md` | The file id from your own upload, after removal from the team | This is the authorisation half of the class and it is filed there, not here |

## 5. What this file does not hold

- **No file was sent on our own run.** `UPL-1` stops at the field error, the `file` field name is UNTESTED, and nothing in
  this file was executed anywhere.
- **No measured server-side execution.** `UPL-2` is a writeup and `UPL-3` is a reference; no route of ours has stored a
  file that ran.
- **No aggregate.** The register carries no upload class page, and the file says so rather than quoting another class's.
- **The path half is not here.** A filename that leaves its base directory is `C57` and `INJ-3` in `INJECTION-FAMILY.md`;
  the container half is `IDOR-7`. This file does not repeat either.
- **The edge is not measured.** Whether the edge refuses a file by extension, by body or not at all is unmeasured on every
  target we hold, and `UPL-1` says only that one empty `POST` reached the application.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 1 row for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C67` - recon / file receiver - A file receiver answers its own field validation before it looks at the file, so the route is live on the application and not on the edge, and the fields it requires are named in its own reply

<!-- knowledge-class-axis:end -->
