---
name: orm-injection
description: Use when a value reaches a query through an ORM - an HQL or JPQL fragment, a sort property, a JSON function path, a criteria builder - and the question is whether the ORM's own renderer concatenated it.
triggers: [orm injection, hql, jpql, hibernate, jpa, criteria builder, json_value, order by property]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, savers-api
feeds: [playbooks/sqli.md, playbooks/mass-assignment.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# orm-injection

This is the class that catches teams who believe an ORM makes injection impossible. The estate's back end is Java on an
OCC-shaped stack [I, `programmes/superdrug/SYSTEM-MAP.md` section 1], so an ORM is in the path by default and this file is
worth more here than its frequency suggests. No route is confirmed; the candidates are any HQL or JPQL fragment built
from a parameter, any `sort=` property the API passes into a query, and any JSON or function call in a query where a path
argument comes from the request.

## WHEN TO USE

- A parameter is a sort property, a filter expression, or a path inside a JSON function, and the API documents it as a
  string.
- The application builds a query string for the ORM from request data: `createQuery("... " + value)`, a `CriteriaBuilder`
  with a raw expression, or a `@Query` with concatenation.
- An error names the ORM rather than the database: `org.hibernate.hql.internal.ast.QuerySyntaxException`,
  `SemanticException`, `IllegalArgumentException: org.hibernate.QueryException`.
- The stack is Hibernate, JPA, EclipseLink or an ORM wrapper, which is the normal shape of a Java commerce back end.

## THE PRIMITIVE

An ORM protects bound parameters, not the syntax around them. Three positions stay raw because they are not values: a
property or column name in `ORDER BY`, a function name or path argument the ORM renders itself, and any HQL or JPQL
fragment the developer assembles as a string. The vulnerability is in the renderer, so "we use an ORM" and "we use
prepared statements" are both true statements about a query that is still injectable.

## THE REAL CASE

**GHSA-v5mr-59hq-7mvm, CVE-2026-133442, Hibernate ORM, CVSS 8.6, published 2026-11-25**: a SQL injection in Hibernate's
`json_*` HQL functions through unsanitised bind parameters on MySQL and MariaDB. The advisory states the exact
preconditions: Hibernate ORM 8.0.0.Alpha1 or later, or 7.0.0.Beta2 or later with
`hibernate.query.hql.json_functions_enabled` set true; a MySQL or MariaDB connection; and an HQL call of the shape
`json_value(, passing :pathParam as paramName)` where the path parameter holds an untrusted string. Impact: authorization
bypass and data exfiltration. Read at https://github.com/hibernate/hibernate-orm/security/advisories/GHSA-v5mr-59hq-7mvm

The case is unusually useful because it names the renderer, the configuration flag, the database and the query shape. That
is why THE TEST asks for the ORM and its configuration in step 1 rather than treating "an ORM is present" as a verdict
either way, and why step 4 targets function and path arguments rather than the ordinary bound parameters that the ORM
does protect.

## THE TEST

1. Establish the ORM and its configuration from the contract, an error page or a version header: which ORM, which
   version, and whether the risky renderers are on. That is part of the artifact, because the case above is only a
   vulnerability under a named configuration.
2. Baseline the parameter three times: valid value, absent, invalid-but-harmless. Record status, bytes and body hash.
3. Syntax probe on the property position: a value that is not a property name, then a value with a comma or a bracket.
   The ORM's own error naming the property is the lead.
4. Function and path argument probe, the case's arm: a JSON or string function call where the path comes from the request,
   with a value that would be a valid path and one that is a syntax fragment. Compare bodies.
5. Boolean pair through the ORM's own syntax, using the measurement discipline in `playbooks/sqli-blind.md` if nothing is
   reflected.
6. Read one scalar the query shape cannot produce, then stop.
7. Confirm on the twin host or a second parameter before writing the finding.

**Artifact the attempt carries.** The ORM, its version and the relevant configuration; the three baselines; and the
confirming pair with both bodies and timestamps.

**Stop condition.** One confirmed pair plus one scalar. Do not enumerate entities or dump a table: the ORM knows every
mapped entity, and a dump through it is larger than any finding needs.

## THE CONTROL

- **A bound parameter that the ORM does protect.** A sibling parameter that is passed as a bound value answers the same
  way for a quote and for a clean value. That pair shows the difference between the protected path and the raw one, and it
  is the positive answer this class needs.
- **The valid property still sorts.** The legitimate sort or filter works in the same session.
- **The ORM's own error.** A `QuerySyntaxException` naming your input proves the string reached the query parser.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **A validation error from the framework, not the query parser.** Read the exception class.
- **A sort that is ignored.** The API accepts `sort=` and drops it; the property never reaches a query. Step 3's error
  text is how you tell.
- **A 500 from a null parameter binding.** Not injection, and it reproduces with any malformed value.
- **A database error surfaced through the ORM.** The ORM wrapped the database's message; the injection may be one layer
  below in a native query, which belongs to `playbooks/sqli.md`.
- **A WAF blocking the property name.** Gate first, then `playbooks/bypass-encoding-and-filters.md`.

## WHAT IT PAYS

The same as `sqli`, with one addition that matters for triage: the mapped entities are the application's own model, so a
successful injection reads exactly the objects the business cares about, and the CVE above lists authorization bypass as
its first impact.

## BENCHMARK

Accepted:

- The ORM, its version and the configuration that makes the renderer reachable, named.
- The confirming pair, plus the sibling bound parameter that behaves differently.
- One scalar or one entity row the query shape could not produce, and nothing beyond it.
- The query position named: property, function, path argument or fragment.

Rejected:

- "The ORM is present, therefore injection" with no request behind it.
- A framework validation error presented as a query error.
- A sort parameter that the API ignores.
- A dump of mapped entities.
- A finding that duplicates a fixed advisory at a patched version, which is the most common rejection for this class
  because the advisories publish exact version ranges.

## SOURCES

- [S1] https://github.com/hibernate/hibernate-orm/security/advisories/GHSA-v5mr-59hq-7mvm - CVE-2026-133442, the case:
  renderer, configuration flag, database and query shape all named.
- [S2] https://portswigger.net/web-security/sql-injection - the detection order that steps 2 and 5 follow, and the point
  that binding covers values and not syntax.
- [I] Java surface: the OCC back end (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10). No route
  confirmed.
