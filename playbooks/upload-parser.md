---
name: upload-parser
description: Use when a route receives a file - an avatar, a CSV import, a prescription or document upload - and the question is which check the receiver consults, in what order, and where the bytes end up.
triggers: [upload, multipart, filename, content-type, magic bytes, svg, import, file receiver]
class: [axis gap: server-side; C67, C57]
owner: AT-06 class knowledge
used-by: web-front
feeds: [_knowledge/classes/knowledge/XSS.md, _shared/EVIDENCE-STANDARD.md, playbooks/edge-vs-app.md]
fed_by: [_knowledge/classes/knowledge/UPLOAD.md, _knowledge/classes/PRIMITIVES.md C67]
---

# upload-parser

## WHEN TO USE

- A route takes `multipart/form-data`: an avatar, a document, a CSV or XML import, a prescription attachment.
- A file route answers its own field validation before it looks at the file, which on this estate is `C67`: the receiver
  answers before the edge does, so the route is live on the application rather than blocked at the CDN.
- A stored file is served back at a path you can request.
- `_knowledge/classes/knowledge/UPLOAD.md` already holds the estate's shape table for this class; this file is the
  procedure that runs against it.

## THE PRIMITIVE

An upload receiver makes a sequence of decisions, and every bypass is about which decision it actually consults: the
filename extension, the client-supplied `Content-Type`, the magic bytes, the size, and then where to write it and how to
serve it back. A receiver that validates the extension and stores under the webroot is an execution path; one that validates
magic bytes, renames the file, stores outside the webroot and serves it with `Content-Disposition: attachment` from a
cookieless domain is not.

The second half is that the file's own format is a parser. An SVG is XML with script, an HTML file served inline is XSS on
the origin that serves it, a CSV is a formula injection into whoever opens it, and an archive is a path traversal into the
extractor.

## THE REAL CASE

**GHSA-2gr4-ppc7-7mhx, CodeIgniter4 before 4.7.2, patched in 4.7.3, published 2026-05-20.** The `ext_in` upload validation
rule checked the **MIME-derived guessed extension** instead of the client-provided filename extension. A file named
`shell.php` containing GIF-like content therefore passed
`uploaded[avatar]|is_image[avatar]|mime_in[avatar,image/gif]|ext_in[avatar,gif]`, because the detected MIME type maps to
`gif` even though the filename's extension is `php`. The advisory states the conditions in full: the application accepts
user-controlled uploads, relies on `ext_in` for the filename extension, saves with the original client filename
(`$file->move($path)`), stores into a web-accessible directory, and lets PHP run from that directory. Under those
conditions it is arbitrary code execution; the default application exposes no such endpoint. Read at
https://github.com/codeigniter4/CodeIgniter4/security/advisories/GHSA-2gr4-ppc7-7mhx

The record is a lesson in reading a validator as a sequence rather than a set. Four rules were present and three of them
were doing exactly what they said; the fourth asked the wrong property, and the filename the application then used was the
one the fourth rule had not checked. That is why the test below asks which check consults which property, in order, and
what the application does with the name afterwards - the check that fails is rarely the check that was missing.

## THE TEST

1. Send an empty multipart `POST` first and read the reply: the field names, the required fields and the accepted types are
   usually named in the error. On this estate that is the `C67` shape, and it costs one request.
2. Upload a benign file of the accepted type and fetch the returned path. Record `Content-Type`, `Content-Disposition`,
   `X-Content-Type-Options` and the host the file is served from. That is the baseline for everything below.
3. Extension bypasses, one per request: `.php5`, `.phtml`, `.jsp`, `.asp`, `.svg`, `.html`, double extension (`x.jpg.php`),
   trailing dot and trailing space, a null byte, and a case variant.
4. Content-Type against content: declare `image/png` and send a PHP or HTML body; declare `text/plain` and send a valid
   image. Whichever combination is accepted tells you which check is consulted.
5. Magic-byte bypass: a valid image header followed by your payload, and a polyglot where both parsers agree.
6. SVG and HTML specifically: upload an SVG carrying a `script` element and an HTML file carrying a script, then fetch the
   stored path and read the `Content-Type` the server returns it with.
7. Filename as a path: `../../` and encoded variants in `filename`, then look for the file outside the expected directory.
8. Store-then-execute: request the stored path directly, and request it with a query string and a different extension, to
   see whether the same bytes are served as an executable or a document.
9. If the receiver validates asynchronously, race the fetch against the validation: upload and request the path in the same
   second, before the scanner has finished.

**Artifact the attempt carries.** The validator chain as the code or the behaviour shows it, one line per check naming
the property it reads (content, MIME header, filename extension, decoded bytes), the baseline that passes, the file that
passes the checks and is still dangerous, and the stored path with the `Content-Type` it is served under.

**Stop condition.** One file that passes every check the receiver applies and is still stored under a name or type the
receiver should not have accepted. No executable payload beyond a marker, nothing written outside the upload directory, and
no second file type until the first is written up.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The benign upload is served as a document.** The stored path returns the bytes with `Content-Disposition: attachment`,
  from a host that sets no session cookies, and with `X-Content-Type-Options: nosniff`. That is the control for "the file
  can be stored safely".
- **A rejected type is refused by the application**, with its own error and no stored file. An edge 403 is not that
  refusal; run `playbooks/edge-vs-app.md`.
- **The stored path is the one the reply named.** If you cannot fetch what you uploaded, the finding is unmeasured, not
  absent.
- **The executed file executed because of the server.** A payload that runs because you requested it from your own local
  server proves nothing.

## FALSE POSITIVES

- **A file stored on a separate cookieless domain and served as an attachment.** That is the mitigation, not a finding,
  even when the extension is `.html`.
- **An SVG served as `image/svg+xml`** where the response also carries a sandboxing CSP or is served from a domain with no
  session. Check the serving context before ranking it.
- **A filename echoed into a JSON field** that is never used as a path.
- **A 200 on the upload with the file silently discarded.** Fetch it back; the store is the evidence.
- **An antivirus rejection read as a WAF block.** The body usually says which.
- **A "successful" traversal** that wrote into a directory you own and can read anyway.
- **An upload endpoint that is authenticated and writes to the caller's own namespace** with a fixed, generated name.

## WHAT IT PAYS

Remote code execution where the file is written under the webroot and executed; stored XSS on the origin that serves it,
which on a pharmacy or clinical front is a session in a patient's browser; SSRF where the import fetches a URL; and disk
exhaustion where size is not bounded. Rank by the serving context, not by the extension you managed to store.

## BENCHMARK

Accepted:

- The check chain with the property each check reads, in the order the receiver applies them.
- The baseline file that passes legitimately, and the file that passes and should not.
- The stored path and the `Content-Type` it is served with.
- The consequence named: served as HTML, executed, or stored where a later component reads it.

Rejected:

- "Unrestricted file upload" with no check chain described.
- A file the receiver rejected, filed because the rejection message was unhelpful.
- A web shell or a command-execution payload used to prove execution.
- A stored file fetched from a path you guessed rather than the one the response returned.
- A content-type mismatch on a file the server never serves back.

## SOURCES

- [S1] https://portswigger.net/web-security/file-upload - Web Security Academy, file uploads: how a receiver's validation
  can be bypassed through the extension, the `Content-Type` and the file's own content, and what makes an upload lead to
  code execution rather than a stored file. The bypass families in steps 3 to 5, and the race in step 9.
- [S2] https://github.com/codeigniter4/CodeIgniter4/security/advisories/GHSA-2gr4-ppc7-7mhx - the case this file is modelled on: CodeIgniter4's `ext_in` rule checking the MIME-derived guessed extension instead of the client filename extension, so `shell.php` carrying GIF content passed the whole chain; the five conditions the advisory requires for code execution.
- [I] Estate: `_knowledge/classes/PRIMITIVES.md` `C67` (a file receiver that answers its own field validation before it
  looks at the file, so the route is live on the application and not the edge) and `C57` (a download route that prepends a
  base directory and never canonicalises the result); `_knowledge/classes/knowledge/UPLOAD.md` holds the estate's shape
  table and the "not in the register" note for this class, and `_knowledge/wordpress/PRIMITIVES.md` row 52 is the WordPress
  instance of the same failure.
