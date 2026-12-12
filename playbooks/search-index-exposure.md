---
name: search-index-exposure
description: Use when content that the live application protects may be readable in a search engine's index or cache, and the question is whether a copy exists that the protection does not cover. The finding is an indexed copy of protected content, with the engine's URL and the date, and the file says plainly that this class pays little on its own.
triggers: [google indexed private page, cached page, site: dork, noindex missing, x-robots-tag, search engine cache, private document indexed, sensitive page in search results]
class: [axis gap: dorking and OSINT; CWE-200 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/env-and-config-exposure.md, playbooks/backup-archive-exposure.md, playbooks/archive-snapshot-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# search-index-exposure

A search engine is a crawler that was allowed in, a copy, and a public list. When the application protects a page with a
session and leaves the page reachable by a crawler, or removes the page without telling the engine, the engine's copy
outlives the protection. This file is about proving that copy exists and about the fact, uncomfortable but true, that the
class pays very little on its own.

## WHEN TO USE

- A page or a file requires a session, a role or a link, and there is a chance a crawler reached it: no `noindex`, no
  `X-Robots-Tag`, no `robots.txt` rule, or a rule that was added after the fact.
- A URL pattern is guessable or was linked publicly once - a document path, an upload path, a report path - and the host is
  indexed at all.
- The application's own copy has been fixed or removed, and the question is whether the engine still has it.
- You have a dork in hand from another source, and you need to establish what it actually returns before writing anything.
- The programme's policy addresses search indexing, in either direction. Read that first; several programmes treat it as
  informational.

## THE PRIMITIVE

The primitive is **a crawler's copy of a response that the live application would not give you**. The index is a list of
URLs plus snippets, and where the engine keeps a cached copy, that copy is a full response from a past date.

Three properties shape the test, and the third is the one lanes ignore:

- The index is searchable by anyone, which makes it a discovery surface rather than a vulnerability in itself.
- The copy is dated and stale, so a fixed page can still be listed and a listed page can be long dead.
- The engine is not the application. Removing the content requires the application to answer 404 or 410 and to say
  `noindex`; asking the engine to forget is a separate, slower process.

The honest consequence: an indexed copy of content that is also reachable at its live URL is not this class at all. It is
the live exposure, owned by whichever file covers that exposure, and the index is only how you found it.

## THE REAL CASE

**HackerOne #80118, HackerOne's own programme, submitted 2015-08-02, closed Informative, "Information leakage - Private
reports cached by Google".** The reporter found two private reports whose Google cache entries exposed the title and part of
the description, and supplied the cache URLs as proof. The weakness field reads Information Disclosure. Read at
https://hackerone.com/reports/80118

**HackerOne #207435, Yelp, submitted 2017-02-19, closed Not Applicable, "Research papers on yelp are getting indexed by
google bots".** The reporter framed a dork for document extensions on the host and reported that research papers not meant
to be public were indexed, recommending a `noindex, nofollow` meta tag and a `robots.txt` rule. Read at
https://hackerone.com/reports/207435

Both records are cited here for the same reason, and it is not that they are good cases: **neither paid**. One was closed
Informative by the platform that runs the programme, the other Not Applicable by the customer. That is the market for
"something is in an index", and a lane that files this class expecting a bounty is going to be disappointed and will blame
the programme. The two records also show the two failure modes a report in this class has: HackerOne's case names content
whose sensitivity the reader cannot judge from the report, and Yelp's case names documents without establishing that the
live URL was protected - the dork in the report is even written against the wrong host, which is exactly the kind of
sloppiness that gets a real finding closed as Not Applicable.

## THE TEST

1. **Establish that the live URL is protected, first.** Request it with no session and record the status: a login
   redirect, a 403, a 404. If the live URL serves the content, stop: that is the live exposure and it belongs to the file
   that owns it, with the index as a footnote.
2. **Then establish that a copy exists.** Query the engine for the exact URL, or for the path pattern on the host, and
   record the result URL, the snippet, and the date shown. Where a cached copy exists, open it and record the first lines of
   the body with values masked. Where the engine shows only a listing with no cache, say so: a listing is weaker evidence
   than a copy.
3. **The indexing control.** Query the engine for a page on the same host that is public by design. If it is indexed, the
   host is crawlable and an empty result for the sensitive path means the path was not crawled - not that the query failed.
   If the public page is not indexed either, nothing about the host has been measured.
4. **Read the directives the application actually sends.** `robots.txt`, the meta tag, and the `X-Robots-Tag` header on the
   sensitive response itself. A `robots.txt` disallow prevents crawling but does not prevent indexing of a URL that is
   linked elsewhere, which is the detail most reports miss; the header on the response is the control that matters.
5. **Date the copy and the fix.** The engine's date, the application's fix date if it can be found, and the live status
   today. Three dates in one line, because "indexed" without a tense is not a finding.
6. **Name what the copy contains and who it belongs to.** A title and a snippet of a bug report is not the same as a
   customer's invoice. If the copy is a title, say that; if it is a document, say what the document is.

**Three outcomes, and the skill uses these three words.** **Closed** means a copy of protected content exists in an index,
with the live URL's refusal, the copy's URL and date, and the indexing control recorded. **Clean negative** means the host
is indexed but the sensitive path is not, and the artifact shows both queries. **Unmeasured, blocker named** means the
engine refused the query (a captcha, a rate limit, a region block) and the blocker is written down rather than the class
being called clean.

**Artifact the attempt carries.** The live URL's status without a session, the index or cache URL with its date, the first
lines of the copy with values masked, the indexing control's result, the directives the response actually carries, the
three dates, and one line on what the copy contains and whose it is.

**Stop condition.** One protected URL, one indexed copy of it, one indexing control. No crawling of the site to build a
list, no bulk enumeration of document paths, and no download of the copy beyond the lines the artifact quotes.

## THE CONTROL

- **The public page on the same host.** The control that separates a failed query from an uncrawled path.
- **The live URL's refusal.** The control on the whole claim: without it, the class collapses into the live exposure.
- **The response's own header.** `X-Robots-Tag` on the sensitive response, as against the `robots.txt` file, which is what
  the fix usually gets wrong.
- **The date.** The control on the tense, and the thing that makes the report answerable.

## FALSE POSITIVES

- **A page that is public by design**, indexed as intended. Filed constantly.
- **A `robots.txt` disallow presented as proof of protection** when the URL is indexed anyway - the disallow is the
  mistake, not the protection.
- **A listing without a copy**, where the engine shows a title and a URL and nothing else. Weaker, and the report should
  say which it has.
- **A stale listing for a page that now 404s** with no cached content. That is the engine's lag, not an exposure.
- **A dork that returns documents that are meant to be downloadable** from the site. Read one before writing.
- **Someone else's dork, reported without running it against the live host.** The Yelp record is the example.

## WHAT IT PAYS

Almost nothing on its own, and the two published cases in this file are the evidence: Informative and Not Applicable. It
pays when the copy is of content that the live application protects and the content is sensitive in a way the report can
name - a customer document, a private report with a named individual, an internal panel's HTML. It pays most as a
supporting fact inside another file's report, where the live exposure is the finding and the indexed copy is the reason the
exposure has been public for longer than the programme thinks.

## BENCHMARK

Accepted:

- The live URL's status without a session, the indexed copy's URL and date, and the indexing control.
- The directives the response carries, and whether the fix is the header or the file.
- One line on what the copy contains and whose it is.

Rejected:

- "Documents are indexed by Google" with no protected live URL.
- A dork pasted as the finding, with no result developed.
- A claim of exposure with no date.
- A listing presented as a cached copy.
- A report against a host the reporter does not name precisely.
- A severity argued from the number of indexed pages.

**Primitive gap, for the knowledge layer.** As with the archive file, the axis has no row for third-party copies of a
response. Flagged for the knowledge layer rather than invented here.

## SOURCES

- [S1] https://hackerone.com/reports/80118 - HackerOne's own programme, 2015-08-02: private reports cached by Google with
  title and part of the description visible, closed Informative. Read 2026-12-10.
- [S2] https://hackerone.com/reports/207435 - Yelp, 2017-02-19: research papers reported as indexed, closed Not Applicable,
  cited as the failure mode where the live URL's protection is never established. Read 2026-12-10.
- [S3] https://hackerone.com/reports/2380084 - Mozilla's archived configuration, the archive half of the same third-party
  copy problem, cited in full in `playbooks/archive-snapshot-exposure.md`.
