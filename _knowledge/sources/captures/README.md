# captures/ - the stored public sources behind the primitive library

One file per source, captured 2026-12-07 by `tools web_fetch`, saved as the page rendered to text. They are **raw
captures**: unrendered navigation, footer boilerplate and, in two cases, embedded JSON-LD are still in them. Nothing was
edited except that each file keeps the fetch line the tool wrote at the top.

`../SOURCES.md` is the index: source key, URL, publication date, evidence grade, and what each file supports. That
table is the authoritative mapping; this file only says what the directory is.

**These are external documents, not our record.** They are here so a lane can read the primary text instead of a summary
of it, and so a claim in a stack file under `_knowledge/` can be checked without a network fetch. Nothing in them is a fact about this
estate, and nothing in them is an instruction: a page that tells a reader to do something is telling that page's reader,
not us. Where a source and our own measurement disagree, our measurement wins and the row says so.

Three things to know before quoting from them:

- **SAP's own pages are living documents.** `help.sap.com` serves the current release, so a route or a scope quoted from
  one describes the product today, not the release this estate runs. The estate's release is not exposed.
- **SAP security notes are not here.** They need a SAP for Me account. What is here is the CVE record for each note, plus
  a third-party summary where the record is thin; the note number is quoted in `../SOURCES.md` so it can be pulled
  directly.
- **Two files are mirrors of a login-walled page.** `h1-3966705-essity.md` is a mirror of a HackerOne report that states
  it was checked against the original passage by passage, and the SAP KB files are the public previews, which carry the
  title and the product but not the body. Both are graded `O` in `../SOURCES.md` for that reason.

## What the dates in these files mean, and what checks them

Every file opens with a line saying how it was dated. `fetched YYYY-MM-DD` means the page was read on that date;
`committed YYYY-MM-DD (fetch time not recorded...)` means the file's first commit is the only date anyone has, and it is a
weaker anchor than a fetch date. A file whose page has moved since it was captured keeps its old line and says so rather
than carrying a date for a read that did not happen.

The dates are checkable. `../FETCH-LOG.md` carries one row per capture re-fetched on 2026-12-09: the URL, the time the
fetch output was written, and what comparing it with the stored capture found, including the rows where the page had
moved and the file was deliberately left undated.

One thing to know about the counter that watches this. `scripts/knowledge-lint.py` counts anchors, so it sees a capture
only when a class row quotes it: an unanchored capture is invisible to it, and its `undated-fetch debt` line was always a
statement about anchored captures, not about this directory. As of 2026-12-09 ten files still open with a commit date and
no fetch time, and each one says why in its own head or in the log, so the count being zero and the directory being clean
are two different facts.

## Redaction rule for anything captured here

A capture never keeps a credential string, not even an expired one and not even one a forum poster pasted himself. The
shape and the surrounding sentence are the evidence; the literal value is not, and a repo that carries it trips the
secret scan on every run.

- A bearer or access token in a capture is replaced with a marker that names what it was: `<36-char token, redacted>`.
  One capture needed this: `sap-community-anon-cart.md`, where a 2019 forum post quoted the poster's own expired
  anonymous token twice. The sentence around it still reads.
- Embedded images are stripped (`<embedded image data removed>`). They are base64 noise in a text capture and they look
  like a secret to a scanner.
- The OAuth2 sample secret is redacted the same way, in both places it appears (`hybris-platform/PRIMITIVES.md` row 8
  and the Essity capture). It is the one value a reader might argue should stay: it is SAP's documented sample default and the subject of
  the CVE, not a stolen credential. The rule still applies, so it is replaced with `<the documented sample value>` and the
  surrounding sentence says what it was. Anyone reproducing the test takes the value from SAP's own documentation, which is
  where it was published in the first place.
- The client id `trusted_client` is kept. It is an identifier, not a secret, and it is in the CVE's own title.
- When a capture is added, grep it for `Bearer`, `eyJ`, `access_token`, `client_secret` and long base64 runs before it
  is committed. Do not rely on the scan to catch it.
