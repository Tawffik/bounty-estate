---
name: path-traversal
description: Use when a parameter names a path or a file - a document, a template, a locale bundle, an image - and the question is whether the server's own normalisation lets the value leave the directory it was meant to stay in.
triggers: [path traversal, directory traversal, dot dot slash, file read, normalisation, alias directive, download]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: web-front, clinics-booking
feeds: [playbooks/lfi-path-traversal.md, playbooks/upload-parser.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# path-traversal

This class has a verified case in a web server rather than in an application, which changes what the test asks: the
question is not only "does the application concatenate my path" but "does the layer in front normalise it differently
from the layer behind". On this estate the candidates are the OCC document and media routes, the clinical front's
document viewer, and any route that takes a filename for a download or a render [I,
`programmes/superdrug/SYSTEM-MAP.md` section 1].

## WHEN TO USE

- A parameter is a filename, a path, a template name, a locale bundle, an image key, or a document id that resolves to a
  path.
- A download or a preview route builds a filesystem path from the request.
- The edge answers differently from the origin for the same encoded path, which is the tell that two normalisations are
  in the chain.
- A 404 for a traversal attempt arrives from the CDN's own error page rather than the application's, which means the edge
  decided before the application saw it.

## THE PRIMITIVE

Two normalisations disagree. The application (or the framework) decodes and normalises the path, and the server or the
proxy in front may normalise again, in a different order, or not at all. When the two disagree, a path that looks
confined to one layer escapes in the other. The classic form is `../` after a decode step; the modern form is an encoded
separator (`%2e%2e%2f`, `%2f`, a backslash on Windows) that one layer treats as data and the next treats as structure.

## THE REAL CASE

**CVE-2021-41773, Apache HTTP Server 2.4.49, CWE-22**: "A flaw was found in a change made to path normalization in Apache
HTTP Server 2.4.49. An attacker could use a path traversal attack to map URLs to files outside the directories configured
by Alias-like directives", with remote code execution where CGI is enabled for the aliased path, and known exploited in
the wild. Read at https://cveawg.mitre.org/api/cve/CVE-2021-41773

The case is the reason THE TEST starts at the edge and not at the application: the flaw was a change to *normalisation*,
it only affected one version, and it needed a second configuration (CGI on the alias) to escalate. So step 1 records the
server and its version, step 4 tests encoded separators rather than plain `../`, and step 6 treats execution as a
separate finding with its own precondition.

## THE TEST

1. Record the server and its version from headers and error pages, and whether a CDN sits in front. That is the artifact's
   first line, because this class is decided by version and configuration.
2. Baseline the parameter with a valid value three times: status, bytes, body hash.
3. Plain traversal: `../`, `..%2f`, `%2e%2e/`, `..%5c`, doubled and tripled variants, one per request, against a known
   file (`/etc/hostname`, or a Windows equivalent) and against a path that does not exist. The difference between those two
   answers is the read-out.
4. Encoded-separator arm, the case's shape: `%2e%2e%2f`, `%2f`, `%252e%252e%252f`, and a trailing `%00` where the stack
   is old PHP. Compare the edge's answer with the origin's where the estate allows a direct origin request.
5. Prefix arm: a path that begins with the allowed directory and then escapes (`/uploads/../../etc/hostname`), which is
   the shape that survives a naive `startsWith` check.
6. Execution arm only if a traversal read succeeded: whether the escaped path is executed rather than returned. The
   precondition is CGI or an interpreter on that directory, which is a separate finding and is reported as one.
7. Stop at one file whose content you could not otherwise read.

**Artifact the attempt carries.** The server and version, the three baselines, and the one request that read a file
outside the intended directory, with the response.

**Stop condition.** One file, and a harmless one: `/etc/hostname`, `win.ini`, or the application's own version file. Never
`/etc/shadow`, never a configuration file with credentials, never a key. If the escaped path is executable, the finding is
recorded and the execution arm is not run beyond a single benign command, on the reasoning in
`playbooks/command-injection.md`.

## THE CONTROL

- **A path that cannot exist.** The same traversal shape pointing at a file that is definitely absent answers differently
  from the one that exists. That pair is the positive answer: the difference is the file, not the request.
- **The valid path still works.** The legitimate document or image is returned in the same session.
- **A sibling parameter that is a value, not a path.** A parameter that names an id rather than a path answers the same
  for a traversal payload, which shows the difference is the path handling.

The edge gate is `playbooks/edge-vs-app.md`; a CDN 404 for the payload is the edge deciding, not the application.

## FALSE POSITIVES

- **A CDN that normalises and 404s before the origin.** Recorded as an edge negative, not as a finding.
- **A 404 that comes from the application's own router.** The path never reached a filesystem call.
- **A reflected path in the error page.** The response contains your `../` because it echoed the request, not because it
  read a file.
- **A file you uploaded yourself.** That is `playbooks/upload-parser.md`, and the read proves nothing about the root.
- **A path that resolves inside the allowed directory.** `/uploads/../uploads/x` is legal and is not a traversal.

## WHAT IT PAYS

File read on the application host, source disclosure, and where the escaped directory is interpreted, code execution. The
Apache case paid at both levels on one version, which is why the version line in the artifact matters as much as the
request.

## BENCHMARK

Accepted:

- The file's content, from a path outside the intended directory, with the request that produced it and the server
  version.
- The existence pair: one path that exists, one that cannot, with different answers.
- The layer named where the normalisation discrepancy is the finding, since that is what a fix has to change.
- A statement of which files were read and that the set stopped at one.

Rejected:

- A 404 or a 400 on a traversal payload, reported as a finding.
- A reflected `../` in an error page.
- A file read from a directory you can write to.
- A configuration file or a key as the "proof", which turns a read into a credential disclosure.
- A finding on a version the advisory does not cover.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2021-41773 - Apache 2.4.49 path normalisation flaw, CWE-22, the case this file
  is modelled on.
- [S2] https://portswigger.net/web-security/file-path-traversal - the traversal and encoding variants in steps 3 and 4.
- [I] Candidate surfaces: OCC document routes and the clinical front's viewer
  (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
