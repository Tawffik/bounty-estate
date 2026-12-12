---
name: dork-file-discovery
description: Use when a search engine query is proposed as the way to find exposed files - .env, .git, backups, exports - and the question is what the query adds beyond the exposure it finds. This file carries no verified case: the records its queries returned are exposure classes other files already own, and it says so with the queries and the date.
triggers: [google dork, dorking, site: ext:, index of, ghdb, search engine discovery, exposed file found by search, inurl]
class: [axis gap: dorking and OSINT; no case found, recorded 2026-12-10]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/env-and-config-exposure.md, playbooks/vcs-metadata-exposure.md, playbooks/backup-archive-exposure.md, playbooks/search-index-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# dork-file-discovery

A dork is a query, not a class. It is how a lane finds a host that has an exposed file; the exposure is the finding, and the
exposure already has a file, a case and a test in this library. This file exists to say that plainly, to record the queries
that were run before saying it, and to stop a lane from writing a report whose only content is the query.

## WHEN TO USE

- Someone hands you a dork - from a list, a blog, a course, another lane - and the next step is to decide what it is worth.
- You are choosing between spending an hour on search queries and an hour on a class file's test, and want the trade stated.
- A programme's scope excludes "findings from automated scanning or search queries", which several do.
- You already found a host with a dork and are about to write it up, which is the moment this file should be read.

## THE PRIMITIVE

The primitive is **a public index of pages, queried by pattern**. Its power is reach: it finds hosts the programme never
named, in seconds, without touching them. Its weakness is the same reach: what it returns is a page, and a page is not a
finding until a class file establishes that the page should not be reachable.

Two consequences. First, every dork result must be handed to the class file that owns the exposure, and that file's
controls decide whether there is anything there - the impossible-path control in `playbooks/env-and-config-exposure.md`, the
refusal test in `playbooks/vcs-metadata-exposure.md`, the archive-versus-live question in
`playbooks/backup-archive-exposure.md`. Second, dorks age: a query that returned two hundred hosts in 2019 returns the
fixed ones today, and a report built on a screenshot of search results rather than on a live request is a report about a
search engine.

## THE REAL CASE

**No verified case found, 2026-12-10.** The queries run, verbatim:

- `hackerone report google dork exposed backup file .env found via search engine`
- `bug bounty dork found exposed .git directory via google search`

What came back, and why none of it is this file's case:

- Google Hacking Database entries (`exploit-db.com/ghdb/6207`, `exploit-db.com/ghdb/4601`), `dorking.app` pages,
  `dorksearch.com`, a GitHub list of dorks and a Medium collection. These are query lists. Under this library's rule an
  aggregator is never a case, and a list of queries is not a record of anything being found.
- Named-author writeups about finding exposed `.git` directories and exposed `.env` files at scale
  (`hacklido.com/blog/213`, `blog.roysolberg.com` Case #21). These describe the exposure classes this library already
  carries, found with a query instead of a path sweep. The case they belong to is
  `playbooks/vcs-metadata-exposure.md` and `playbooks/env-and-config-exposure.md`, both of which hold records read at the
  primary source.

The statement is therefore: **the query is a discovery method and the class it discovers is already owned.** No case was
found in which the dork itself is the finding, and the file records that rather than manufacturing one.

## THE TEST

1. **Identify what the dork is looking for, then go to that class file.** A dork for `.env` is
   `playbooks/env-and-config-exposure.md`. A dork for `.git` is `playbooks/vcs-metadata-exposure.md`. A dork for `.zip`,
   `.bak`, `.sql` is `playbooks/backup-archive-exposure.md`. A dork for `index of` is a directory listing, which the
   misconfiguration family refused on unreadable records. Read the class file and run its test; the dork has done its job
   the moment it produced a host.
2. **Check the programme's stance on search-based discovery.** Where it is excluded, the outcome is a clean negative with
   the policy line quoted, whatever the query returned.
3. **Never report a search result as the finding.** The artifact's evidence is a live request and its response, taken
   against the host the dork produced, with the class file's controls.
4. **The control.** The class file's control, unchanged. A dork that returns two hundred hosts and a lane that reports one
   without the class file's control has reported a search engine, not an exposure.
5. **One host, one request, one class file.** A dork's value is in the choice of host, and the choice is made on the
   programme's scope, not on the size of the result set.

**Three outcomes, and the skill uses these three words.** **Closed** means the dork produced an in-scope host and the class
file's test closed on it. **Clean negative** means the dork's hosts are out of scope, fixed, or the programme excludes
search-based discovery. **Unmeasured, blocker named** means the query could not be run as specified (the engine no longer
supports the operator, a captcha, a region block) and the blocker is written down.

**Artifact the attempt carries.** The dork as run, the host it produced, the class file that took over, that file's control
result, and the programme's stance on search-based discovery quoted where one exists.

**Stop condition.** One dork, one host, one class file, one control. No bulk collection of hosts, no automated querying
against an engine that rate-limits, and no report whose evidence is a screenshot of search results.

## THE CONTROL

- **The class file's control.** The only control that matters here, because it is the thing that turns a query result into
  a finding.
- **The scope line.** The dork does not read scope; the lane does, before the request.
- **The staleness check.** The live request against the host the dork produced. A search result is dated; a finding is not.

## FALSE POSITIVES

- **A search-result screenshot** as the whole of the evidence.
- **A host outside the programme's scope**, which is the most common way a dork produces a wasted report.
- **A page that is public by design**, found by a dork that looks for documents.
- **An operator the engine no longer supports**, with a result set that is an artefact of the engine's fallback.
- **A dork list treated as a checklist**, which produces a sweep rather than a test.

## WHAT IT PAYS

Nothing on its own. What the dork finds pays at the rate of the class file that owns the exposure, and the reason this file
exists in the family is that a lane without it will spend an evening running queries and then write a report about the
query. The one case where the method adds value: a programme with a very large host estate, where the dork is the only
practical way to choose which host to test - and even there, the report is the class file's.

## BENCHMARK

Accepted:

- The dork as run, the in-scope host it produced, the class file that took over and that file's control result.
- The programme's stance on search-based discovery, quoted where one exists.

Rejected:

- A screenshot of search results as the finding.
- A dork pasted with no host and no request.
- A host outside scope, reported because the query found it.
- A list of affected hosts from a dork, with no single case developed.
- A report whose only impact is that a file is indexable.
- A finding produced by a query the programme prohibits.

## SOURCES

- [S1] The queries in THE REAL CASE, run 2026-12-10, and what they returned: Google Hacking Database entries
  `exploit-db.com/ghdb/6207` and `exploit-db.com/ghdb/4601`, `dorking.app`, `dorksearch.com`, a GitHub dork list, and the
  named-author writeups `hacklido.com/blog/213` and `blog.roysolberg.com` (Case #21). None of them is a case for this class
  under the library's rule; the exposures they describe are cited in the class files below.
- [S2] https://hackerone.com/reports/2784712 - the AWS VDP `.env`, the class a `.env` dork discovers, cited in full in
  `playbooks/env-and-config-exposure.md`.
- [S3] https://hackerone.com/reports/765825 - the DoD `.git`, the class a `.git` dork discovers, cited in full in
  `playbooks/vcs-metadata-exposure.md`.
