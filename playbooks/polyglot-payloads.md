---
name: polyglot-payloads
description: Use when an upload is validated on one property and served on another - content sniffed as an image, extension taken from the filename - and the question is whether one file can satisfy the validator and still be executed or served as the dangerous type.
triggers: [polyglot, file upload, mime mismatch, extension allowlist, magic bytes, image validation, webshell, cwe-434, content sniffing]
class: [axis gap: bypass and chains; CWE-434 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/upload-parser.md, playbooks/encoding-bypass.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# polyglot-payloads

## WHEN TO USE

- An upload is validated by content type or magic bytes, and the stored name or extension comes from the client.
- The upload directory is served by the same web server that runs the application.
- A validator accepts an image and the question is what else the file is.

## THE PRIMITIVE

Two validators, two properties, one file. A content check asks "is this an image?"; the extension decides how the server will serve it. A polyglot satisfies both, because the formats are permissive: a JPEG's trailing bytes are ignored by decoders and are still PHP to an interpreter. The class is the gap between the property that was checked and the property that decides the outcome.

The artifact is one file that the content validator accepts, stored under an extension the server executes, whose request returns a marker you chose. The marker, not the shell: the proof is execution, and execution is proved by one fixed string.

## THE REAL CASE

**CVE-2026-33647, GHSA-wxjw-phj6-g75w, AVideo up to 26.0, no patched version at publication, High, published 2026-03-22.** The advisory's summary: "The `ImageGallery::saveFile()` method validates uploaded file content using `finfo` MIME type detection but derives the saved filename extension from the user-supplied original filename without an allowlist check. An attacker can upload a polyglot file (valid JPEG magic bytes followed by PHP code) with a `.php` extension. The MIME check passes, but the file is saved as an executable `.php` file in a web-accessible directory." The record carries the code, `plugin/ImageGallery/ImageGallery.php` lines 80 to 108, with the allow-list of MIME types applied to the file's content and the extension taken from `pathinfo($file['name'], PATHINFO_EXTENSION)` with no check. Read at
https://github.com/WWBN/AVideo/security/advisories/GHSA-wxjw-phj6-g75w

The code is the lesson: the allow-list is real and correctly written, and it guards the wrong property. A review of that function that stops at `in_array($fileType, $allowedMimeTypes)` reads a secure upload handler.

## THE TEST

1. Read the validator: content type, magic bytes, extension, the `Content-Type` header, or a combination, and where the file is stored and under what name.
2. Baseline: a genuine image with its own extension. It must be accepted, or the arm is closed before the payload exists.
3. Negative control: a plain script with the executable extension and no image bytes. It must be rejected by the content check; if it is accepted, the class is simpler than this file.
4. Build the polyglot: valid image bytes first, so the content check passes, then the marker code. Choose the smallest marker that proves execution: a fixed string that the file prints when requested.
5. Upload with the executable extension and record the stored path from the response or from the served listing.
6. Request the stored file and record the marker in the response. That response is the finding.
7. Stop at the marker. No command execution, no file read, no second payload, and no attempt to make the file persistent.

**Artifact the attempt carries.** The validator's rule as read from the code or the behaviour, the accepted image baseline, the rejected plain script, and the stored path whose request returns the marker.

**Stop condition.** One file, one marker, one request to the stored path. No shell, no command output beyond the fixed string, and nothing written outside the upload directory.

## THE CONTROL

- **The plain script rejected** by the same handler, which proves the content check exists and is the thing being bypassed.
- **The same polyglot with an image extension**, accepted and served as an image with no execution. That is the reading that proves the extension decides the outcome, not the content.
- **A stored file requested with its original content type**, where the server forces the type and does not execute: the control for a deployment that is not vulnerable even though the handler is.
- **The fixed version's extension allow-list**, where the same file is stored under a safe name.

## FALSE POSITIVES

- **An upload directory that does not execute.** Static storage, a bucket with no interpreter, or a directory with execution disabled: the polyglot is stored and harmless.
- **A handler that renames the file to a server-chosen extension.** The extension is then not the client's, and the class is closed.
- **A server that forces `Content-Type` on serve** and never hands the file to an interpreter.
- **An image validator that re-encodes the image**, which destroys the appended bytes and is the correct fix.
- **A `.php` file accepted because the check was on the client**, which is a different defect: there the upload is unvalidated rather than validated on the wrong property.

## WHAT IT PAYS

It pays as remote code execution from a single request, which is the top of the ladder for a web finding. The case above is High with no patch at publication, on a product whose upload handler looked correct.

On this estate the pairing is explicit: `playbooks/upload-parser.md` owns the receiver's validation order and this file owns the property mismatch inside it, and the WordPress host is the surface where an upload handler is most likely to be the deciding component.

## BENCHMARK

Accepted:

- The validator's rule, quoted from code or established by the two baselines.
- The polyglot's construction, with the image bytes and the marker named.
- The stored path and the marker in the response.
- The image-extension control on the same file.

Rejected:

- "Upload accepted a .php file", with no execution and no content check tested.
- A file stored where nothing executes it.
- A marker that is a full command output rather than a fixed string.
- A payload that persists after the test.
- A client-side-only validation filed as a server bypass.

## SOURCES

- [S1] https://github.com/WWBN/AVideo/security/advisories/GHSA-wxjw-phj6-g75w - AVideo up to 26.0, no patch at publication, High, published 2026-03-22: `ImageGallery::saveFile()` validating content with `finfo` and taking the extension from the client filename, the polyglot JPEG-plus-PHP with a `.php` extension, and the vulnerable code at `plugin/ImageGallery/ImageGallery.php` lines 80 to 108.
