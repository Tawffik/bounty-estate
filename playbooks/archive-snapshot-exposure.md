---
name: archive-snapshot-exposure
description: Use when a URL that once carried a secret, a token or private content is still readable in a web archive - Wayback, archive.today, a Common Crawl dump - and the question is what the snapshot holds now. The finding is the content in the snapshot, dated, not the page having existed.
triggers: [wayback machine, web archive, archive.org, cdx api, archive.today, common crawl, old version of page, archived url, removed page still online]
class: [axis gap: dorking and OSINT; CWE-200 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/secret-in-url.md, playbooks/deleted-content-still-served.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# archive-snapshot-exposure

A web archive is a third party that made copies of your URLs on a schedule, without asking, and keeps them. It followed a
link somebody published, stored the response, and never learned that the page was later fixed. Every value that was in a
URL at the moment of the crawl is in the archive now, and the archive is public, permanent, and outside the application's
control.

## WHEN TO USE

- A page used to put something in the URL that it no longer does: a config blob, an API key, a session id, an email in a
  confirmation token.
- A page or endpoint was removed or renamed, and you want to know what it used to answer.
- The application's JavaScript used to be served from a path that is gone, and the old bundle is worth reading
  (`playbooks/recon-js-and-params.md` is where that lead comes from).
- A secret found live has an unknown age, and the archive can date it.
- You are about to report that something was removed, and the archive is the check on whether it was.

## THE PRIMITIVE

The primitive is **a copy made by a crawler that was allowed in, retained after the permission changed**. Three properties
make it testable:

- The archive exposes its own index. Wayback's CDX endpoint answers a URL pattern with every capture it holds, with
  timestamps, without authentication: `web.archive.org/cdx/search/cdx?url=<host>/*&collapse=urlkey&fl=original&output=text`.
  That is a search over history, not over the live site.
- The copy is dated. A snapshot's timestamp is evidence of when the value was exposed, which is what turns "there is a key
  in a URL" into a timeline.
- The copy is not the application. Rotating the secret does not remove the snapshot, and removing the snapshot does not
  rotate the secret. Both halves are needed and they belong to different owners.

## THE REAL CASE

**HackerOne #2380084, Mozilla, submitted 2024-02-19, resolved.** The reporter queried Wayback's CDX API for
`subscriptions.firefox.com/*`, collapsed the results by URL key, and found the application's configuration encoded into a
path segment: a JSON blob carrying the PayPal `clientId`, a Stripe API key, a Sentry DSN with its public key, the
environment name, the analytics measurement id, the product ids and the backend service URLs. His reproduction is the
query and the decoded path, nothing more. Read at https://hackerone.com/reports/2380084

**HackerOne #3210022, Omise, submitted 2025-06-19, resolved medium.** The confirmation link on `dashboard.omise.co` carried
a token with the user's email address embedded in it, base64-encoded and readable by anyone who decoded it. Wayback had
archived such a link, so the address was public. The reporter's proof is three lines: the archived URL, the base64 decode,
and the address that comes out. His recommendations are the two halves this file insists on: stop putting PII in tokens,
and disallow crawling of the path. Read at https://hackerone.com/reports/3210022

The pair is the class's two shapes. Mozilla's is a **secret in the path** - a config blob the front end needed and the
server never should have accepted - and it pays because the keys are credentials. Omise's is **personal data in a token**
that a third party archived, and it pays as a privacy exposure with a named individual. Neither report required a request
to the live application. Both were found by searching an archive's index.

## THE TEST

1. **Query the index, not the site.** Run the CDX query for the host under test with `collapse=urlkey` and print the
   original URLs. Read them for the shapes that matter: a path segment that looks base64 or JSON-encoded, a query string
   carrying `token`, `key`, `code`, `email`, `config`, `env`, `debug`. Cap the output at a readable count and record the
   query verbatim in the artifact. One host per query, with the filter applied server-side: a filter applied after the
   response arrives has already paid for the response. When the sweep covers several hosts, run them one at a time with a
   timeout on each and record which hosts did not run, rather than letting one slow host stand for the estate.
2. **Fetch the snapshot that contains the candidate, and read it.** One capture, one URL. Record the snapshot's timestamp
   and what the body contains, with values masked. A URL that looks like it carries a key is a lead; the snapshot's body is
   the evidence. A capture that is a redirect with no body is still evidence: the URL in the index is what was captured,
   and an empty body is a fact about the capture rather than a reason to go and request the live URL.
3. **Ask whether it is still there, unless the value is not yours.** Request the same URL against the live host, only
   when the value in it belongs to the estate's own test account. Where the value belongs to another principal - a
   customer's token, a session, an address that is not the test account - the live request is not run at all: no GET, no
   HEAD, no validation of whether the token still resolves. The disclosure's date and the lifetime the application states
   for the value are the evidence; liveness is left unmeasured and the artifact says so in those words, "liveness not
   measured, not requested". For a value the estate owns, the live request is the right move. Three answers, three meanings: it still
   answers with the same content (the exposure is live, and the archive is a second copy), it answers with something else
   (the value was fixed and the archive is the only copy), it 404s (the endpoint is gone and the archive is the record).
4. **Date the value, then hand liveness to the right file.** The snapshot timestamp goes in the artifact. Whether the key
   is live is `playbooks/secret-scanning.md`'s question and its rules apply unchanged: one non-destructive read that only
   the owner could perform, or the statement that liveness was not established. Where the value belongs to another
   principal, step 3 has already stopped and this step records the stop rather than handing anything on.
5. **The control that rules out a crawler that never came.** Run the same CDX query for a host you control, or for a public
   page on the same host that is meant to be indexed. If the index has captures there, the archive does crawl this property
   and an empty result for the sensitive path means the path was never linked, not that the query failed.
6. **Name both owners and both fixes.** The snapshot is removed through the archive's own exclusion request, and the
   credential is rotated by the application's owner. A report that asks for only one of the two leaves the exposure open,
   and this is the sentence the report should end on.

**Three outcomes, and the skill uses these three words.** **Closed** means one archived URL whose snapshot contains a
credential or personal data, with the snapshot timestamp recorded and the live-URL answer recorded beside it - or, where
the value belongs to another principal, the words "liveness not measured, not requested" in place of that answer. **Clean negative** means the
index holds captures for the host but none carrying a secret, and the artifact shows the query and the URLs read.
**Unmeasured, blocker named** means the archive was unreachable or rate-limited before the snapshot could be read, and the
blocker is written down.

**Artifact the attempt carries.** The CDX query as run, the candidate URLs, the snapshot URL and its timestamp, the
snapshot's content with values masked, the live URL's answer or the words "liveness not measured, not requested" where the
value belongs to another principal, the liveness result in one of the forms `playbooks/secret-scanning.md` allows, and the
two fixes with their owners.

**Stop condition.** One archived URL, one snapshot read, one dated value, and the live-URL answer or the recorded reason
there is none. No credential used, no request to a live host carrying another principal's value, no bulk crawl of the
archive, and no attempt to remove anything from the archive yourself.

## THE CONTROL

- **A host that is definitely archived.** Proves the query works and separates "the archive has nothing" from "my query is
  wrong".
- **The snapshot's timestamp.** The control on the claim's tense: the value was exposed at that date, which is what the
  report says, rather than "is exposed" unless the live URL confirms it.
- **The live URL**, where it may be requested. Separates a fixed defect with a permanent record from a live exposure; for
  another principal's value the control is the application's own stated lifetime instead.
- **A public page on the same host.** Shows what the crawler was allowed to take, which is the baseline for judging the
  sensitive path.

## FALSE POSITIVES

- **A public key that is meant to be public** - a publishable Stripe key, a Sentry DSN's public half, an OAuth client id.
  The Mozilla report names these alongside real ones, and a lane that reports the public half alone gets closed.
- **A snapshot of a page that was public at the time and is public now.** No boundary was crossed.
- **An email address in a token that has expired.** The exposure is the address, not the token; say which.
- **The archive's own error page** served in place of the snapshot. Check the body.
- **A URL that only looks encoded.** Decode it before claiming it carries anything.
- **A capture from before the feature existed**, which shows a different application entirely.

## WHAT IT PAYS

A live credential in a snapshot pays as that credential's reach, exactly as `playbooks/env-and-config-exposure.md` argues,
with the archive adding a date and a second copy. A dead credential pays little on its own and pays as evidence when the
same secret is also live elsewhere. Personal data in a token pays as privacy, and Omise's medium is the market for a single
address embedded in a confirmation link. A snapshot of a removed page that contains internal documentation pays as
information disclosure with the caveat that the page was once reachable by anyone who looked.

## BENCHMARK

Accepted:

- The CDX query verbatim, the candidate URLs, the snapshot URL with its timestamp, and the masked content.
- The live URL's answer, so the report's tense is right - or "liveness not measured, not requested" where the value
  belongs to another principal.
- The liveness result in one of the three allowed forms: still answers, answers differently, 404s.
- Both fixes with their owners: rotation by the application, exclusion by the archive.

Rejected:

- "The page is in the Wayback Machine" with no snapshot content and no date.
- A publishable key reported as a secret.
- A credential reported as live without the one permitted read.
- A bulk list of archived URLs with no single case developed.
- A report that asks the application to remove a snapshot it does not control.
- A claim of current exposure when the live URL was never requested and the value was the estate's own.
- A request to a live host for another principal's token, in any method, including a HEAD that only asks whether the
  endpoint accepts it.

**Primitive gap, for the knowledge layer.** The axis covers the request and the application's behaviour, not the copies
third parties make of both. This file's class is an axis gap for that reason, and it is flagged here for the knowledge
layer to decide whether retention by third parties belongs on the axis.

## SOURCES

- [S1] https://hackerone.com/reports/2380084 - Mozilla, 2024-02-19: the Wayback CDX query for `subscriptions.firefox.com/*`
  returning a URL whose path carried the application's config, including a PayPal client id, a Stripe key and a Sentry DSN;
  resolved. Read 2026-12-10.
- [S2] https://hackerone.com/reports/3210022 - Omise, 2025-06-19: an archived confirmation link whose token embedded the
  user's email address in base64, resolved medium. Read 2026-12-10.
- [S3] https://hackerone.com/reports/835437 - the PlayStation token-in-URL case, cited in full in `playbooks/secret-in-url.md`
  as the live-surface half of the same primitive.
