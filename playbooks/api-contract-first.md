---
name: api-contract-first
description: Use when a target answers JSON and you are about to enumerate its routes - read the application's own published contract first, and treat its security annotations as undifferentiated until a request proves otherwise.
triggers: [api-docs, openapi, swagger, occ, wp-json, build manifest, contract, spec, operations]
class: [axis gap: API and mobile; C68]
owner: api
feeds: [playbooks/edge-vs-app.md, playbooks/occ-property-exposure.md, _knowledge/classes/knowledge/IDOR-ADMIN.md]
fed_by: [_knowledge/classes/PRIMITIVES.md C68, _knowledge/classes/PRIMITIVE-GAPS.md G1, G2, G3]
---

# api-contract-first

## WHEN TO USE

- A host answers JSON and a front end calls it: an OCC-shaped `/occ/v2/<baseSite>/`, a `/api/v2/<baseSite>/`, any `/vN/` namespace.
- One of these is on the list you were about to probe: `/api-docs`, `/v3/api-docs`, `/api/v2/api-docs`, `/openapi.json`,
  `/swagger.json`, `/wp-json/`, `_next/static/<build>/_buildManifest.js`.
- You are about to guess paths, or the surface has more routes than you can probe one at a time.
- A lane has already written "the docs are closed", "not published", or "refused to every client" on the strength of one 404.

## THE PRIMITIVE

An application that serves an API usually publishes a machine-readable description of its own surface: OpenAPI/Swagger,
SAP Commerce's `api-docs`, the WordPress REST index, a Next.js build manifest. It is the only artifact that enumerates
operations, parameters, schemas and required fields without a single request, so it converts a guessed surface into a
counted one.

Two traps are the whole skill. **The decoy:** the first path that answers "Not found" is not the absence of a contract.
On this estate `/api-docs` answers a 9-byte "Not found" while `/api/v2/api-docs` serves the whole document, 1.18 MB,
351 paths and 413 operations, reachable from a tab on that origin and refused to every non-browser client - so a night of
lanes read those 9 bytes as "the docs are closed" [I, api lane, 2026-12-10; sha256 of the document read
`4caa22052e0e074490018d31eb52849a1b3b0240586e6416e6ab32717cb3903b`]. **The annotation that lies by being uniform:** the
document declares no anonymous operation at all, all 413 operations carrying the same `oauth2` requirement, so the auth
column carries zero discrimination. That is inheritance, not assessment: in OpenAPI a root-level `security` requirement
applies to every operation, individual operations may override it, and the list may be absent or empty [S2]. Which paths
answer anonymously, with a client token, or with a customer token is a server-side question that only a request answers.

Absent constraints are information too. A schema that declares `format: date` on one date field and nothing on another
is making a deliberate choice about the second; those unconstrained fields are where the only unknown is the value. On
this estate `Address.dateOfBirth` carries `format: date` and `EGiftCard.deliveryDate` carries nothing, and 46 request-body
schemas carry at least one such field across 176 field mentions [I, api lane, 2026-12-10].

## THE REAL CASE

**HackerOne #3676308, CoinMate.io, reported by glferreira-devsecops, submitted 2026-04-15.** The endpoint
`POST /api/bitcoinWithdrawalFees` returned live withdrawal-fee data with no authentication at all, while the official API
documentation labels that operation **USER OPERATION** and prints `clientId`, `nonce` and `signature` as required
parameters, and all three official client libraries call it through their `postPrivate()` methods. The report's control is
the part that makes it a case: every other private operation in the same API - `/api/balances`, `/api/openOrders`,
`/api/bitcoinDepositAddresses` - rejects the same unauthenticated request with `{"error": true, "errorMessage": "Invalid
request"}`. One endpoint's filter was missing; the contract said so and the sibling endpoints proved it. Read at
https://hackerone.com/reports/3676308

That is the whole procedure in one record: the contract gave the route list and the expected authentication, one request
per operation showed which annotation was false, and a sibling operation that refused was the control. Note what the report
does not claim - the fee data is not a secret - and that it is still a finding, because the contract says the operation is
private and the server does not enforce it. The class is the disagreement between the two, not the value of the data.

## THE TEST

1. Enumerate the decoys and record status **and** byte count, not status alone:
   `for p in /api-docs /api/v2/api-docs /v3/api-docs /openapi.json /swagger.json /rest/api-docs; do printf '%s ' "$p"; curl -sS -o /dev/null -w '%{http_code} %{size_download}\n' "https://HOST$p"; done`
   A 9-byte 404 is a decoy. A 200 with a few hundred bytes is a stub or a redirect shell.
2. If every non-browser client is refused, open the same path from a tab on that origin (`scripts/zt_cdp.py`, or the
   site's own DevTools) and save the body byte for byte: `curl` is not the only client, and the refusal may be the edge's
   user-agent rule rather than the origin. Record `sha256sum` of what you saved, so the next run can prove it holds the
   same document.
3. Count what the document declares before reading any of it:
   `jq '{paths:(.paths|length), operations:([.paths[]|keys[]|select(.!="parameters")]|length), schemas:(.components.schemas|length)}' spec.json`
   Paths and operations are different numbers (351 against 413 here); quote both or quote neither.
4. Inventory every operation to one row: method, path, `operationId`, declared security, parameter names, request-body
   schema name. Group by the first path segment so the surface is readable, counts at the top. That file is the artifact
   this skill owes.
5. Test the annotation instead of trusting it. Take three operations whose nominal roles differ and send each three
   ways - no credential, a client-credentials token, a customer token - recording the triple. Where the contract says
   every operation needs `oauth2`, the only map is the answer triple.
6. Mark the unconstrained fields, which are the cheap shots because the only unknown is the value. For each request-body
   schema, list fields with no `format`, no `enum`, no `pattern`, no `maxLength`:
   `jq -r '.components.schemas|to_entries[]|select(.value.properties)|.key as $s|.value.properties|to_entries[]|select(.value as $p|[($p|has("format")),($p|has("enum")),($p|has("pattern")),($p|has("maxLength")),($p|has("minimum")),($p|has("maximum"))]|any|not)|"\($s).\(.key)"' spec.json`
   Run against a three-field fixture this returned exactly the fields with no constraint of any kind and excluded one that
   carried only `maxLength`, which is the check that the command and the sentence above agree.
7. For each field that matters, find the server's real rule with one malformed request and read the error body: a 400
   names the field and often the rule. Two required fields this estate's contract calls unconstrained strings
   (`deliveryDate`, `deliveryTime`) were both enforced by the server, and a body missing one was rejected twice before
   anyone read the contract [I, api lane, 2026-12-10].
8. Fetch the document twice, or compare against the storefront's own copy, and confirm the `sha256` matches. A spec is an
   archive as often as it is a live description; a stale one describes a build that is not deployed.
9. Hand off: the operation list goes to surface classification; the id-bearing operations go to
   `_knowledge/classes/knowledge/IDOR-ADMIN.md`; the operations that take a field selector go to
   `playbooks/occ-property-exposure.md`; anything the contract says is unconstrained but the server validates becomes a
   value-fuzzing target, not a guess.

**Artifact the attempt carries.** The contract's location and hash, the operation list with the annotation each carries,
and for the operations that disagree with the server, the request and the response beside the annotation's own words.

**Stop condition.** One operation whose annotation and behaviour disagree, with the contract quoted and a sibling
operation's refusal as the control. No enumeration past the contract's own list, and no attempt on an operation whose
annotation the server honours.

## THE CONTROL

What a positive answer looks like through the sanctioned path, and a refusal is not one:

- **The document is the server's own.** A second fetch, or the storefront's tab, yields the same `sha256`. That is the
  control for the decoy step: it proves you are holding the contract and not a cached or archived copy.
- **The annotation is tested, not read.** An operation the contract marks identically to its siblings answers *differently*
  to the three credential classes. That difference is the map; uniformity is not.
- **The schema predicts the server.** Drop a field the contract marks required and get the application's own 400 naming
  it. Then send a field the contract marks unconstrained with a value the form would never produce, and get either a
  validation error naming the field (the rule exists, you now know it) or a 200 (the field is trusted).
- **The declared count matches what you see.** The number of operations in the inventory equals the number the document
  declares, and every path in the inventory was fetched from the document rather than typed from a blog.

## FALSE POSITIVES

- **A 404 at `/api-docs` read as "no contract".** It is the decoy. The real path was one segment deeper.
- **A 401 or 403 with an edge reference for a non-browser client read as "the docs are closed".** Re-test from a tab on
  the origin before writing that sentence; the estate's own refusals have twice turned out to be the client, not the door.
- **The security annotation read as authorization truth.** Uniform `oauth2` across 413 operations is a root-level default.
  It says nothing about which paths answer anonymously.
- **A schema with no constraints read as "undocumented" or "extraction failed".** It is a deliberate contract choice, and
  the server may still validate the field (it did, twice, on this estate).
- **Paths counted as operations.** 351 against 413 here; a lane that quotes the path count understates the surface.
- **A required field listed in the contract that the server ignores**, or the reverse. The contract is a claim about the
  build; only the 400 settles it.
- **A stale document.** An archived capture can carry an identical schema and describe a build that is no longer deployed.
  The `sha256` against a live fetch is what separates them.
- **A spec that omits the routes the front end calls.** The contract describes what the API publishes, not what the SPA
  actually uses; read the call graph from the bundle as well, or the surface is the document's surface and not the app's.

## WHAT IT PAYS

Nothing directly, and that is the honest rank: it makes every other class cheaper. It converts an uncounted surface into
an operation list, which is the difference between 433 unmeasured cells and a plan. It prevents requests spent on bodies
the contract already describes. It turns "the docs are closed" into a measured answer, which is the sentence that cost
this estate a night. On this programme it is the gate before enumeration on the OCC estate, and it is the cheapest
possible first hour on any host that answers JSON.

## BENCHMARK

Accepted:

- The contract, where it was read, and its hash.
- The operation, its annotation as written, and the request that contradicts it.
- The sibling operation that refused, as the control.
- What the disagreement costs: data returned, an action allowed, or a route reachable that the contract calls private.

Rejected:

- "The API documentation is exposed" with no operation tested against it.
- A route the contract never mentions, filed as a contract finding.
- A disagreement with no control, where the server may simply refuse everything.
- A finding on an operation whose data is public anyway, written as high because the annotation said private.
- A contract that is a stale archive of a build that is not deployed, filed without checking which build answers.

## SOURCES

- [S1] https://wstg.owasp.org/latest/16-API_Testing/01-API_Reconnaissance/ - API reconnaissance: public APIs typically
  publish their details in a Swagger/OpenAPI document, and finding that document is the first step of API recon. The
  authority for step 1 and for treating the document as the surface's own statement.
- [S2] https://spec.openapis.org/oas/latest.html - OpenAPI Specification v3.2.1, Security Requirement Object: a root-level
  `security` requirement applies to all operations, individual operations can override it, the list may be incomplete,
  empty or absent, and `{}` makes security explicitly optional. This is the mechanism behind a uniform annotation that
  says nothing per-operation, and the reason step 5 exists.
- [S3] https://owasp.org/API-Security/editions/2023/en/0x11-t10/ - OWASP API Security Top 10 2023, including API9:2023
  Improper Inventory Management: undocumented, deprecated and shadow versions are part of the surface. Why the inventory
  is written down rather than held in a head.
- [S4] https://wstg.owasp.org/latest/16-API_Testing/03-Excessive_Data_Exposure/ - WSTG-APIT-03 Excessive Data Exposure: an
  API returns more than the client needs because the server serializes whole objects. The bridge from "the schema lists
  the field" to "the response carries it", which is where this skill hands off.
- [S5] https://sap.github.io/spartacus-docs/loading-scopes/ - Spartacus Loading Scopes: OCC field selection (BASIC,
  DEFAULT, FULL) as a documented parameter. Why a `fields` parameter appears in the contract at all, and why the selector
  is the thing to vary.
- [S6] https://docs.archibald.netconomy.net/docs/guides/commerce/sap-commerce/occ - OCC as the RESTful layer between a
  headless front end and SAP Commerce, with `fields` named as the control that prevents over-fetching. The same parameter
  that prevents over-fetching is the one that selects what leaves the server.
- [S7] https://hackerone.com/reports/3676308 - the case this file is modelled on: CoinMate.io's `POST /api/bitcoinWithdrawalFees`, documented as a USER OPERATION with `clientId`, `nonce` and `signature`, answering with no authentication while every other private operation refused; the contract quoted at its own line, and the sibling refusals as the control.
- [I] Estate measurement, api lane, 2026-12-10: the 9-byte decoy at `/api-docs`; `/api/v2/api-docs` at 1.18 MB, 351
  paths, 413 operations, `sha256 4caa22052e0e074490018d31eb52849a1b3b0240586e6416e6ab32717cb3903b`, reachable only from a
  tab on that origin; no anonymous operation declared, all 413 carrying one `oauth2` requirement;
  `Address.dateOfBirth` with `format: date` against `EGiftCard.deliveryDate` with none; 46 request-body schemas carrying
  at least one unconstrained field across 176 field mentions; two POSTs spent on a body missing `deliveryTime`, which the
  contract does not constrain and the server requires.
