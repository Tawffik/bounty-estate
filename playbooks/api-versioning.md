---
name: api-versioning
description: Use when a product serves more than one version of the same API, or a route the documentation calls deprecated still answers, and the question is whether the fix and the authorization were applied to every version that still serves the same object.
triggers: [api version, v1, v2, legacy endpoint, deprecated endpoint, version drift, sunset, backwards compatibility, old api still works]
class: [axis gap: API and mobile; CWE-284 and CWE-693 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/mass-assignment.md, playbooks/bfla-authz.md, playbooks/idor-object-level.md, playbooks/recon-js-and-params.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# api-versioning

An API is not one surface. It is a set of versions, a set of deprecated routes, and a set of undocumented handlers that all
reach the same rows in the same database. A fix lands on the route the report named. The question this file asks is whether
the same object is still reachable through a path that never got the fix.

`deprecated-endpoints` is the same primitive from the other end, and this file is where it lives: a route the documentation
has retired is a route whose authorization was written before the current one and rarely updated after. Writing two files
for it would put one class under two names, which this library does not do.

## WHEN TO USE

- A product with `/v1/`, `/v2/`, an `Accept-Version` header, a versioned GraphQL endpoint, or a mobile API older than the web.
- A route marked deprecated, legacy, internal, or "kept for compatibility" in the docs, a changelog, or a code comment.
- A route that appears in the JavaScript bundle or the mobile app but not in the published documentation.
- A fix whose advisory names one handler while the codebase has siblings that reach the same table.

## THE PRIMITIVE

The same object is reachable by more than one handler, and the security decision lives in the handler rather than in the
data layer. Three shapes:

- the deprecated route still serves and never received the **authorization** the current route has (a team scope, a role
  check);
- the deprecated route still serves and never received the **ownership filter** the current route has (the current handler
  filters by owner; the old one looks the row up by primary key);
- a version selector changes the **serialiser**, so an older version accepts fields the current one rejects or returns
  fields the current one removed. That shape belongs beside `playbooks/mass-assignment.md`, and this file is where it is
  found.

The test is a behavioural diff across versions on the same object. The current version's answer is the control, and the
finding is an older version that answers differently about the same row.

## THE REAL CASE

**CVE-2026-130758, Fleet before 4.92.0** is the missing-scope shape: "an authorization bypass vulnerability in the
deprecated POST `/api/latest/fleet/mdm/apple/enqueue` endpoint that allows team-scoped users to enqueue Apple MDM commands
outside their teams. Attackers with team admin, maintainer, or GitOps roles can include one own-team host UUID alongside
unresolved enrollment IDs to send commands like `InstallProfile` to deleted or user-channel enrollments without activity
logging." CVSS 8.6, CNA VulnCheck. Read at https://cveawg.mitre.org/api/cve/CVE-2026-130758

Two details in that record are the file's procedure. The endpoint is deprecated, which is why it kept the older scope. And
the bypass is a **mixed request**: one identifier the caller may legitimately use, sent beside the identifiers they may not,
so a check that validates the first and trusts the rest passes. That is why step 4 sends the legitimate object beside the
foreign one rather than alone.

**CVE-2026-105698, Langflow 1.0.0 to 1.10.0** is the missing-ownership-filter shape, and it is the cleaner demonstration
because the record states the code path: "Langflow did not verify flow ownership in the deprecated POST
`/api/v1/build/{flow_id}/vertices` and `.../vertices/{vertex_id}` handlers. Through version 1.7.1, an unauthenticated caller
who knew another user's flow UUID could reach these handlers; from version 1.7.2 through 1.10.0, callers had to
authenticate but needed no elevated privileges. Such a caller could cause `retrieve_vertices_order` to load and cache the
private graph, enumerate its vertex identifiers, and use `build_vertex` to execute selected vertices and receive their
results. `build_graph_from_db_no_cache` performed a primary-key lookup without an owner filter." CVSS 5.4, CNA GitHub.
Read at https://cveawg.mitre.org/api/cve/CVE-2026-105698

Read the pair together and the class is one sentence: **the deprecated handler is where the fix was not applied**, and the
consequence is whatever the current handler's check was protecting.

## THE TEST

1. Enumerate before sending: every version path the product answers (`/v1/`, `/v2/`, a version header, a version query
   parameter), every route the docs mark deprecated, and every route string in the JavaScript bundle and the mobile app that
   the docs do not mention. Write the table: version, route, what it returns for one object you own.
2. Baseline on the current version: the request for an object you own, with its status, its body's field set and its
   headers. That row is the control for every arm below.
3. Version arm: the same request on each older version path that answers. A route that is scoped on the current version and
   answers on an older one is the finding, and the read-out is the object you should not have reached.
4. Deprecated-route arm, the Fleet shape: for each deprecated route, send the request the current route requires, with the
   current route's credential, and include **one object you may legitimately touch beside the one you may not**. A success on
   the foreign object is the finding; a refusal that names the foreign object is the fix working.
5. Field-set arm: compare the fields each version accepts and returns for the same object. An older serialiser that returns
   a field the current one removed, or accepts one the current one rejects, is a finding in its own right and the test moves
   to `playbooks/mass-assignment.md` with the field in hand.
6. Stop at one object read or one state change through the older path that the current path refuses, with the current
   path's refusal beside it.

**Artifact the attempt carries.** The version table, the pair of requests for the same object (current version and older
version), and the object read or changed through the older path with the current path's refusal beside it.

**Stop condition.** One object you own, or one object you were granted. Never walk a deprecated route across production
objects to show scale: the pair is the finding and the count is what turns it into an incident. Where the only object
reachable through the old path belongs to a real user, stop at the current version's refusal and write the finding from the
route's contract.

## THE CONTROL

- **The current version's refusal on the same object.** The positive answer: the check exists on the route that got the fix.
- **The older version's answer on an object you own.** If it answers the same as the current version, the version is not the
  variable and there is nothing here.
- **The mixed request's legitimate half.** Fleet's own shape: the object you may touch must succeed in the same request, or
  the failure is about the request rather than the scope.
- **The bare route with no version path.** If the unversioned path answers, that is the default version, not a bypass.
- **A `404` or `410` on the old version.** The deprecation working, and the common answer.

## FALSE POSITIVES

- **A `404`/`410`/`403` on the old version.** That is the fix, and it is the answer most products give.
- **An old version that answers and applies the same check.** Not the class.
- **An old version that returns fewer fields.** Deprecation working, not a disclosure.
- **A route that is public on both versions by design.** Read the current version first.
- **An old route that answers only with a valid current token and the same scope.** No drift.
- **A `v1` in a path that is a product name or a tenant, not a version.**
- **A deprecated route that answers with the same object the current one answers, to the same caller.** The route is old;
  the authorization is not.
- **A version difference explained by a different object.** The same identifier, on both versions, or the comparison is not
  one.

## WHAT IT PAYS

It reopens every bug the current version has fixed, for the length of the deprecation window, and it pays at the severity of
the original bug rather than at the severity of "an old endpoint exists". Fleet's deprecated enqueue scores 8.6 because a
team-scoped user sends commands outside their team; Langflow's deprecated build route let an unauthenticated caller execute
vertices of a private flow until 1.7.1. On a product with a mobile app, the mobile version is the deprecation that never
sunsets.

## BENCHMARK

Accepted:

- The version table, the two requests for the same object, and the object read or changed through the older path.
- The current version's refusal beside the older version's success.
- For the mixed shape, the legitimate object succeeding in the same request.
- The route's own deprecation evidence: the doc line, the changelog, or the bundle string.

Rejected:

- "An old version exists" with no object.
- A `200` with no difference in scope shown.
- An old route answering for the caller's own object.
- A field-set difference claimed without the field's value read back.
- A deprecated route walked across production objects.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2026-130758 - Fleet before 4.92.0, the deprecated Apple MDM enqueue endpoint
  keeping the older scope, and the mixed legitimate/foreign identifier request; CVSS 8.6, CNA VulnCheck. Step 4 and the
  mixed-request control.
- [S2] https://cveawg.mitre.org/api/cve/CVE-2026-105698 - Langflow 1.0.0 to 1.10.0, deprecated `build/{flow_id}/vertices`
  handlers without an ownership filter, `build_graph_from_db_no_cache` looking the row up by primary key; CNA GitHub.
  Step 3 and the artifact line.
- [S3] https://wstg.owasp.org/latest/16-API_Testing/ - the API testing surface this file's enumeration step is built from,
  including version and deprecation testing.
- [I] Estate: `_knowledge/hybris-occ/` writes the estate's routes at `/occ/v2/{baseSiteId}/...`. Whether the same host
  answers a v1 path, a `/rest/` path, or an unversioned one was not measured as of 2026-12-10; that enumeration is step 1
  and it is the first request this class asks for on this estate, so the class is unmeasured here rather than absent.
