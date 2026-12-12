---
name: sqli
description: Use when a parameter reaches a query the application builds at runtime - a sort clause, a filter, a search term, a date range, a product code - and you need the injection test as numbered requests rather than "try a quote".
triggers: [sql injection, sqli, sort parameter, order by, filter parameter, union, error based, boolean based]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, savers-api, web-front
feeds: [playbooks/sqli-blind.md, playbooks/occ-property-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [_knowledge/classes/MAP-superdrug.md section 1, _knowledge/wordpress/PRIMITIVES.md rows 49 and 50]
---

# sqli

The class axis has no row for query injection. `playbooks/class-techniques.md` C7 has an injection row and it is a
technique comparison, not an axis row. That is a library gap, recorded as one rather than borrowed from the nearest row
that mentions a query.

This file owns the class. It does not own the measurement of a blind channel (that is `playbooks/sqli-blind.md`) and it
does not own the edge-versus-application gate (that is `playbooks/edge-vs-app.md`). Where those apply it points at them.

## WHEN TO USE

- A parameter is a sort key, a filter, a search term, a page size or a date range. These are where a query builder leaves
  a string raw, because identifiers and clauses cannot be bound as parameters.
- The estate's map says where to look: `_knowledge/classes/MAP-superdrug.md` section 1 carries ten sort-parameter routes
  on the OCC surface [I, written 2026-12-07]. On the WordPress host the same shape is `orderby`, `order` and `sort`, and
  `_knowledge/wordpress/PRIMITIVES.md` row 50 is the row that names it [I, read 2026-12-10].
- A route answers a malformed value with a database error, a 500, or a body that is not the application's own error shape
  (`403 AccessDeniedError`, `400 UnknownResourceError` naming the path [I, `programmes/superdrug/SYSTEM-MAP.md`]).
- The contract names a parameter ending in `sort`, `order`, `filter`, `q`, `search`, `from`, `to`. `fields` is a
  projection and belongs to `playbooks/occ-property-exposure.md`.

## THE PRIMITIVE

The application concatenates a value into query text instead of binding it. Binding covers values; it does not cover the
parts of a statement that are syntax, which is why sort clauses, `ORDER BY` direction, `LIMIT` and identifiers are where
the class survives an otherwise well-built application. The observable is a value the application considers invalid still
producing a query the database accepted.

## THE REAL CASE

Two, because they are the two shapes this estate can actually reach.

- **CVE-2026-89113**, SAP Commerce Cloud (OOTB Code), COM_CLOUD 2211-JDK21, CWE-89, published 2026-10-13 by SAP as the
  CNA: "does not sufficiently validate certain user-supplied input before it is incorporated into a database query", with
  an authenticated user reading, modifying or deleting data. The lesson for this programme is that the defect sits in the
  product's own code path, not in a plugin, so the storefront's own filters and sort parameters are the first surface and
  not the last. CNA record: https://cveawg.mitre.org/api/cve/CVE-2026-89113
- **SureCart WordPress plugin, Tenable advisory TRA-2024-44**, unauthenticated SQLi where the `id` parameter of an
  `admin-ajax.php` action (`surecart_async_webhook`) reaches the query with no authentication, and the advisory's own
  reproduction is a *delayed response* rather than an error. That is the WordPress shape on this estate's pharmacy host:
  `POST /wp-admin/admin-ajax.php` plus an action name plus one parameter, proved by time.
  https://www.tenable.com/security/research/tra-2024-44

THE TEST below traces to both: steps 2 and 3 are the in-band shape the SAP record describes, and step 5 is the delay
proof the Tenable advisory used. Neither payload is copied; both are re-derived against the target in front of you.

## THE TEST

1. Baseline three times: the parameter absent, at a valid value, and at an invalid-but-harmless value (`sort=zzz`).
   Record status, byte count and a body hash. This is the artifact the attempt carries; every later step is a diff.
2. Single-quote and bracket probe on the same parameter: `'`, `"`, `')`, `';`, `--`, `#`. A status change or a body
   carrying the database's own error text is a lead, not a finding.
3. Boolean pair, one minute apart, same session: `x' AND '1'='1` against `x' AND '1'='2`. The responses must differ from
   each other and the first must equal the baseline.
4. Sort clause, the estate's own surface: `sort=name:asc` against
   `sort=(CASE WHEN 1=1 THEN name ELSE code END):asc` and the `1=2` twin. A list that reorders on the first and not the
   second is the query accepting syntax from the value.
5. Time probe on a parameter silent in step 3, using the measurement discipline in `playbooks/sqli-blind.md`: the payload
   delays only when the condition holds, and the delay is compared against that file's noise floor rather than against a
   single run.
6. Column count only after step 3 or 4 confirms: `ORDER BY 1`, `ORDER BY 2`, upward until the response changes shape.
7. Repeat the confirming pair on the twin brand host. The object layer separates the two base sites while the front doors
   do not [I, `_knowledge/classes/MAP-superdrug.md`], so the twin is a second reading.

**Artifact the attempt carries.** Three baselines with status, bytes and body hash; the confirming pair with both bodies;
the parameter, the route and the minute each request was sent.

**Stop condition.** One confirmed pair closes the attempt. Read one scalar the query shape cannot produce (the database
name, truncated) and stop. Enumerating tables past that point is a data dump the finding does not need.

## THE CONTROL

A control here is a positive answer, not a refusal:

- **The parameter provably reaches the query.** A valid sort value reorders the list, or a valid filter narrows it, in the
  same session.
- **A sibling parameter is treated as an enum.** The same payload sent to `fields=BASIC` or a fixed enum answers with the
  application's own invalid-value error. That pair separates "the query broke" from "the query is built from my string".
- **The invalid-value baseline is stable.** Three runs of `sort=zzz` give one shape.

The edge-versus-application gate is `playbooks/edge-vs-app.md` and is not restated here. It is a required step before any
negative, because on this estate the same anonymous request answered 401 and 403 minutes apart.

## FALSE POSITIVES

- **A 500 from the application's own parser.** A body missing a field the contract names throws before the database is
  touched. The last library wave lost two POSTs to exactly this [I, `playbooks/INDEX.md` gap 1].
- **A WAF block page.** `playbooks/edge-vs-app.md` owns the discrimination; an Akamai reference number on a 403 was read
  as throttling here when the variable was the user agent [I, `playbooks/INDEX.md` gap 2].
- **A quote that returns an empty result set.** That is the escaping working, and it is the class's most common false
  positive. It is why step 1 is three baselines.
- **Timing jitter on a cold connection.** Compare distributions, not single values; the method is in
  `playbooks/sqli-blind.md`.
- **A cached response.** A body identical to a different payload's response is the cache. Buster, re-run the pair.
- **A sort that reorders client-side.** If the order changes for a value the server rejects, the sort never reached a
  query.

## WHAT IT PAYS

Read access to the database behind the route: other customers' records on tables the route already queries, credential
hashes where the store is co-located, and on an OCC-shaped surface the order and address tables the IDOR routes also
reach. Combined with `playbooks/idor-object-level.md` it upgrades a single-object read to a table read, which is the
difference between a personal-data finding and a database-disclosure finding.

## BENCHMARK

What gets a report of this class accepted:

- One parameter, one route, and a pair of requests whose difference is reproducible on demand, with the raw request and
  response for both arms and the timestamps.
- A control on the same route with a benign value, and a control on a sibling parameter that the application treats as an
  enum.
- A single scalar read that the query shape could not otherwise produce, and nothing beyond it.
- The affected product and version named, where the target is a known product (SAP Commerce, a named plugin), so triage
  can match it to a CVE or a patch level.

What gets it rejected:

- A 500 with no evidence the database was reached, or a quote that "caused an error" without the error text.
- A scanner finding with no manual pair behind it.
- A delay inside the target's own variance, or a single timing run.
- Data from your own account presented as another user's, or a table dump with no ownership argument.
- A known plugin CVE re-reported without a version check, which reads as automated output rather than a finding.

## SOURCES

- [S1] https://portswigger.net/web-security/sql-injection - the class page: detection order (quote, boolean, timing) and
  the point that binding covers values and not syntax.
- [S2] https://portswigger.net/web-security/sql-injection/union-attacks - step 6, the column count from the error.
- [S3] https://portswigger.net/web-security/sql-injection/cheat-sheet - the per-dialect delay and comment syntax.
- [S4] https://cveawg.mitre.org/api/cve/CVE-2026-89113 - SAP Commerce Cloud SQLi, the estate's own product, CWE-89.
- [S5] https://www.tenable.com/security/research/tra-2024-44 - SureCart unauthenticated SQLi through an `admin-ajax.php`
  action, proved by delay: the WordPress shape on this estate's pharmacy host.
- [I] Ten sort-parameter routes (`_knowledge/classes/MAP-superdrug.md` section 1, 2026-12-07); the WordPress identifier
  rows 49 and 50 (`_knowledge/wordpress/PRIMITIVES.md`, read 2026-12-10); the application error shapes
  (`programmes/superdrug/SYSTEM-MAP.md` sections 1 and 3).
