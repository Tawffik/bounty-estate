---
name: unauthenticated-asset-url
description: Use when a file, preview or attachment is served at a URL that carries its own access - a storage URL, a signed link, a preview endpoint keyed by an id - and the question is whether that URL answers a caller with no session and no relationship to the file. The finding is the bytes arriving for a caller who should not have them.
triggers: [active storage url, signed url, share link, attachment url, preview endpoint, unauthenticated file access, object storage link, bearer url, file id in url]
class: [axis gap: information disclosure; CWE-284 and CWE-639 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/secret-in-url.md, playbooks/idor-object-level.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/upload-metadata-exposure.md, playbooks/cloud-storage.md]
---

# unauthenticated-asset-url

Every application that accepts uploads eventually serves them back, and the serving path is where the authorization
question gets lost. The page that shows the file checks who may see the page. The URL that returns the bytes often checks
nothing, because the framework handed the developer a link that was already supposed to be unguessable, or because the
preview endpoint was written to be called by an `<img>` tag, which cannot carry a session header.

## WHEN TO USE

- A response contains a URL to a file, a preview, a thumbnail or a download, on a storage host or a path like
  `/rails/active_storage/...`, `/attachments/<id>`, `/files/<id>/download`, `?file=`, `?path=`.
- The URL contains a long random token, or a numeric id, or a hash - and the question is which of those is doing the
  authorizing.
- A share or preview endpoint exists that renders content for a link recipient: an image preview, a PDF thumbnail, an
  OpenGraph card, a "view in browser" page.
- The file's own page is behind authentication or behind a role, and the file URL was observed in the HTML of that page.
- You have a second account on the same programme with no relationship to the first - that account is the control.

## THE PRIMITIVE

The primitive is **the URL as the only credential**. Two designs look identical from the outside and behave differently:

- **A signed URL**: the query carries a signature over the path and an expiry, and the storage layer verifies it. The link
  is a capability, scoped and time-bound. Anyone holding it can read the object until it expires - by design - and the
  finding is about scope, lifetime, and whether the signature can be re-pointed at another object.
- **A bare URL**: the path or id is the whole address, and the serving layer performs no check at all. Here the finding is
  simply that a caller with no session receives the bytes.

The distinction decides the report. A signed URL that works for an anonymous holder is not a defect; a signed URL that
works for an object it was not signed for is. A bare URL that answers anyone is a defect and needs no cleverness to
demonstrate - which is also why it gets filed badly, with a screenshot of a PDF and no statement of what the file was.

## THE REAL CASE

**HackerOne #3467641, Basecamp, submitted 2025-12-16, resolved, low, $100 bounty, weakness recorded as IDOR, "Unauthenticated
access to private files on app.fizzy.do via Active Storage URLs leads to information disclosure".** The reporter's steps are
the class in miniature: sign in as User A, upload a file to a card, view it so the preview or download link renders, copy
the Active Storage URL out of the page, open a fresh browser with no session (or sign in as a different user), paste the
URL, and the file renders. His own note on the mechanism is the part worth keeping: "The issue does not require guessing or
brute-forcing URLs. The application exposes these URLs during normal usage (e.g., in HTML markup and browser requests). The
same behavior was observed across multiple file types, including PDFs, images, text files, and HTML files." Read at
https://hackerone.com/reports/3467641

Two things in that record are the file's spine. First, the discovery route is the normal product surface - the URL is in
the markup of a page the user is entitled to see - so the test never involves fuzzing, which is why it is cheap and why a
lane should try it on every upload feature it meets. Second, the bounty was $100 at low severity, which is the honest
market for "a file I already had a link to is readable by someone else". Severity in this class comes from what the file
is, not from the mechanism, and the reporter who says "PDFs and images" gets low while the reporter who says "the
attachment is the customer's signed contract and the link is in a shared card" gets more.

**HackerOne #231917, Nextcloud, submitted 2017-05-25, resolved, medium, $50 bounty, "Shared file link - password
protection bypass under certain conditions".** The share link was password protected; the preview endpoint
`index.php/apps/files_sharing/ajax/publicpreview.php?x=[width]&y=[height]&t=[share ID]` returned the image's preview to an
unauthenticated caller holding only the share id, without the password. For an image share, the reporter notes, the
preview is the file. Read at https://hackerone.com/reports/231917

That is the second shape this file covers: the front door has a gate and the side door does not. A password on a share is a
control the owner chose and believes in, and a preview endpoint that answers before the password does voids it silently.
Every application that renders previews for protected content has this door, and the door is found by asking which
endpoints the renderer calls, not by asking which endpoints the user is told about.

## THE TEST

1. **Establish what the file is before touching the URL.** Upload a file you own to the feature under test, and write down
   what a file in that feature contains in real use - a contract, a receipt, an ID scan, a chat image. The severity of
   every outcome in this class is decided by that line, and it is written before the request.
2. **Capture the served URL from the rendered page.** Copy it exactly, including the query string, and classify it: does it
   carry a signature and an expiry, a long opaque token, or a short numeric id? The classification tells you which of the
   two designs you are testing.
3. **Request it with no session at all.** A fresh browser profile, or the same client with cookies and authorization
   headers stripped. Record the status, the content type, the byte length, and whether the body is the file or an HTML
   error page served with a 200.
4. **Request it as a second, unrelated account.** The strongest form of this finding is "another user who was never granted
   access", because it removes the argument that the link itself was a grant. Use an account you created on the same
   programme with no shared team, card or board.
5. **The id control.** Change exactly one character of the id or token, keeping the length and shape, and request it again.
   If a different file comes back, the ids are sequential or the endpoint ignores them; if a 403 or a 404 comes back, the
   endpoint does check something and the artifact says what. Then take an id from a file you did *not* upload - if the
   programme has a public sample, use that - and record the answer.
6. **The expiry and scope check, for the signed-URL design.** If the URL carries an expiry, record it and confirm the link
   stops working after it. If it carries a signature over a path, try the same signature against a different object's path
   and record whether the storage layer accepts it. Do not attempt to forge a signature; the question is whether the
   verification covers the object, and one re-pointed request answers it.
7. **The side-door sweep, for a protected share.** Where a share has a password or a role, list the endpoints the viewer
   calls (preview, thumbnail, download, embed, OpenGraph) and request each with the share id and no password. The gate is
   only as strong as the weakest of those.

**Three outcomes, and the skill uses these three words.** **Closed** means the file's bytes arrived for a caller with no
session or for an unrelated account, with the id control recorded. **Clean negative** means every request returned an
authorization failure or an error page, and the artifact names which check refused. **Unmeasured, blocker named** means the
URL is short-lived and expired before the second request, or the storage host refused the transport from outside, and the
blocker is written down.

**Artifact the attempt carries.** What a file in that feature contains, the served URL with its design classified, the
status, content type and byte length for the anonymous request and the second-account request, the id control's answer, the
expiry and scope result where a signature is present, and the side-door list where the share was protected.

**Stop condition.** One file you uploaded, retrieved once without a session or by an unrelated account, with the id control
recorded. No file belonging to another user downloaded beyond the single id-control probe, nothing published, and no
signature forged.

## THE CONTROL

- **Your own file, twice.** The first request proves the URL works for you; the second, without a session, proves it works
  for anyone. Without the first, a broken link reads as a pass.
- **The unrelated account.** Removes the "the link is the grant" argument, and is the difference between a low and a
  medium on many programmes.
- **The single-character id change.** Separates "the endpoint checks nothing" from "the endpoint checks the id against a
  session", and catches the sequential-id case that turns a low into an IDOR.
- **The expiry, watched.** For a signed URL, waiting out the expiry is the control that proves the design is what the
  developer thought it was.

## FALSE POSITIVES

- **A deliberately public asset** - a marketing image, a published PDF, a template - served from the same storage host. Read
  what the file is for.
- **A signed URL that works for an anonymous holder within its window.** That is the design; the finding is scope or
  lifetime, not anonymity.
- **An error page served with a 200** whose body is the application shell. Check the content type and the first bytes.
- **A preview that renders a generic placeholder** for content the caller may not see. The placeholder is the control
  working.
- **A CDN edge serving a cached copy of a public file** to a logged-out caller. The question is what the origin does.
- **Your own browser's cache** answering after you stripped the session. Use a fresh profile.

## WHAT IT PAYS

Pays in proportion to what the files are. Attachments on a support or CRM surface are customer documents and pay as a data
breach with named categories. Scans of identity documents, invoices and signed contracts pay most. Chat images and
screenshots pay as privacy with a real, if softer, argument. A file that is a stock image pays nothing, and the honest
report says so. The second-account form pays more than the anonymous form on most programmes because it demonstrates the
tenant boundary failing rather than a link being loose.

## BENCHMARK

Accepted:

- The file's nature stated, the URL's design classified, and the anonymous and second-account results shown with status,
  content type and length.
- The id control's answer, and the expiry result where a signature is present.
- For a protected share, the endpoint list with the one that answered without the password named.

Rejected:

- "A file is accessible without authentication" with no statement of what the file is or who it belongs to.
- A URL taken from a page the tester was not entitled to see, filed without saying how it was obtained.
- A finding on a public asset.
- A signed URL reported as a vulnerability because it works without a session.
- A severity argued from the number of files rather than from what they contain.
- A mass download of other users' files.

## SOURCES

- [S1] https://hackerone.com/reports/3467641 - Basecamp, 2025-12-16: Active Storage URLs on app.fizzy.do rendering private
  files for an unauthenticated caller and for a second user, across PDFs, images, text and HTML, resolved low with a $100
  bounty. Read 2026-12-10.
- [S2] https://hackerone.com/reports/231917 - Nextcloud, 2017-05-25: `publicpreview.php` returning a password-protected
  share's image to an unauthenticated caller holding the share id, resolved medium with a $50 bounty. Read 2026-12-10.
- [S3] https://hackerone.com/reports/300179 - Mavenlink's attachment ids answering any user, cited in full in
  `playbooks/deleted-content-still-served.md` for the deletion half of the same surface.
