---
name: occ-property-exposure
description: Use when a JSON response carries a field selector - OCC's fields=BASIC/DEFAULT/FULL, a projection parameter, a machine-readable twin of a page - and the question is which fields leave the server that the page never renders.
triggers: [fields, projection, FULL, DEFAULT, occ, dto, excessive data exposure, machine-readable twin, _next/data]
class: [axis gap: API and mobile; C65]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/idor-object-level.md, _shared/EVIDENCE-STANDARD.md]
fed_by: [playbooks/api-contract-first.md, _knowledge/hybris-occ/PRIMITIVES.md]
---

# occ-property-exposure

## WHEN TO USE

- A response changes when you change a `fields` parameter: SAP Commerce OCC answers `BASIC`, `DEFAULT` and `FULL`, and
  also accepts a comma-separated field list.
- A page renders a slice of a record and the same data is available as JSON: the `_next/data/<build>/<route>.json` twin of
  a Next.js page, a `?format=json` sibling, a JSON-LD block, an API route the page calls.
- The API returns an object whose keys outnumber the ones the interface shows, in any product.
- You have the contract (`playbooks/api-contract-first.md`) and a schema listing fields the page never renders.

## THE PRIMITIVE

The server, not the caller's rights, decides which fields leave. Where a framework serializes a whole DTO into the
response and the client filters it, the filter is in the browser and the data has already crossed the network. OCC makes
this visible by making the serializer a parameter: `fields=FULL` fills nested and related objects that the storefront never
asks for, which is why the parameter exists at all - it is documented as the control that prevents over-fetching [S5][S6].
The same parameter is therefore the one that selects what leaves.

The machine-readable twin is the same failure without a framework: a page that renders a name and a price has a JSON twin
carrying the whole record, because the twin was built from the model and the page was built from a design.

This is property-level authorization, not object-level: the caller is entitled to the object and not to all of its fields.
`C65` is the class-axis row (the machine-readable twin serialises the whole record); it is claimed by `ANON-READ.md`,
whose subject is anonymous routes, so the authenticated version of the test lives here.

## THE REAL CASE

**HackerOne #3000510, HackerOne's own programme, reported by avinash_, submitted 2025-02-19.** The `.json` twin of a
disclosed report - `GET /reports/<id>.json` - returned far more than the page rendered: the reporter's email address, phone
number, OTP backup codes, a `graphql_secret_token`, a t-shirt size, and the rest of the account's internal attributes. The
page for the same report showed none of it. HackerOne triaged it the same day, reproduced it, deployed a fix and invited a
retest; four duplicate reports were filed on the same endpoint before the fix landed. Read at
https://hackerone.com/reports/3000510

This is the class in its cleanest form and on a programme whose own product is the target, which removes any argument about
whether the reporter understood the surface. Three things in the record shape the test. The exposure was on the
**machine-readable twin**, not the page, so the test has to fetch both and diff the key sets rather than read one. The
fields were **account internals the product never intended to render anywhere**, so the finding is not "the API returns a
lot"; it is a named field that belongs to someone else's account. And the value was in a **secret** - the OTP backup codes
and a token - which is what turns a data-exposure row into an account-takeover row.

## THE TEST

1. Capture the storefront's own request for the object, from the bundle or from a browser context, and record its `fields`
   value exactly. That value is the sanctioned projection and the baseline for every diff.
2. Replay the identical request with `fields=FULL`.
3. Replay it with a field list that names a candidate nested object: `fields=FULL,user`, `fields=FULL,deliveryAddress`.
4. Diff the three bodies by key path, not by eye:
   `jq -S '[paths(scalars)]|flatten' a.json > a.keys; jq -S '[paths(scalars)]|flatten' b.json > b.keys; comm -13 <(sort a.keys) <(sort b.keys)`
5. Classify every key that appears only at `FULL`: a property of an object the caller owns, a property of another
   principal, an internal identifier, credential material (a hash, a token), or a field that is public by design.
6. Run the invalid-field control in the same minute: `fields=FULL,bogusField` must answer `400` naming the field. On this
   estate it does, which proves the selector is validated and that the extras at `FULL` are the serializer's choice rather
   than a malformed request [I].
7. Cross-principal: repeat step 2 with a second account's object id in the path. If it answers, the finding is object-level
   and belongs to `playbooks/idor-object-level.md`; if it refuses while `FULL` still returns your own extra fields, the
   finding is property-level and belongs here.
8. Anonymous: repeat step 2 with no credential at all. An anonymous `FULL` answer is the stronger finding and hands off to
   `_knowledge/classes/knowledge/ANON-READ.md`.
9. Machine-readable twin: fetch the rendered page and the JSON twin it was built from, and diff the key sets. Record the
   keys the page never renders.
10. Repeat from a clean client with no cookies and check `X-Cache`, `Age` and `Vary`. A per-user `FULL` answer under a
    public cache key is the cache class, not this one (`playbooks/cache-per-user.md`).

**Artifact the attempt carries.** The field selector or twin URL used, the rendered page's key set and the JSON's key
set with the difference named, and one line per extra field saying whose data it is and whether it is a secret.

**Stop condition.** One response whose key set is a strict superset of the page's, with the extra keys named and no other
user's values kept. No enumeration of other accounts' objects, and no field values from a real person in the artifact.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The storefront's own projection.** `fields=DEFAULT` (or the exact value the bundle sends) returns the same object, from
  the same session, in the same minute, without the extra keys. The extras are therefore not something the product shows
  anyone.
- **The selector is enforced.** `fields=FULL,bogusField` answers `400` naming the field, so the server parsed and validated
  the parameter. A `200` for an unknown field means the selector is ignored and the whole comparison is meaningless.
- **The object is the caller's.** The same request against your own object returns your own values, so the extra keys are
  not another user's data arriving through an authorization hole (which would be a different, larger finding).

## FALSE POSITIVES

- **Fields that are public by design.** Product codes, price rows, stock levels and store lists are the catalogue. Diffing
  them out is the first thing to do, not the last.
- **`FULL` on your own object returning your own PII.** No finding: the caller is the data subject.
- **Keys present with `null` values.** A key that exists and carries nothing for your account is unmeasured. Check with an
  object that has the field populated before ranking it.
- **A field the page itself already renders**, in HTML, JSON-LD or the twin. Published on purpose.
- **A `400` on an invalid field read as "no exposure".** The 400 proves validation; it says nothing about the `FULL` diff.
- **Version skew.** A newer build's `FULL` carries fields the current storefront has not adopted yet; compare against the
  same build the page was served from.
- **A hash where the hash is not usable.** A bcrypt hash of a password is credential material and worth reporting; a
  random internal reference is not. Rank by what the field unlocks.
- **A response served from a cache that belongs to another session.** Cache class. Vary the client before believing it.

## WHAT IT PAYS

Personal data at the scale of the route: addresses, phone numbers, order history, stored payment references, health
details on a clinical front. It also feeds object-level bugs, because the extra keys usually contain the identifiers that
make enumeration possible. Rank it below a working object-level read of another user's object and above a field that is
merely internal.

## BENCHMARK

Accepted:

- The selector or twin, the two key sets, and the difference named field by field.
- Whose data the extra fields carry, and whether any of them is a secret (a token, a backup code, a hash).
- The comparison against the rendered page, which is what makes it an exposure rather than an API shape.
- The anonymous or lower-privilege arm, where the same answer comes back without a credential.

Rejected:

- "The API returns too much data" with no field named.
- A key that the page also renders, filed as an exposure.
- An object you do not own, read to prove the point.
- A per-user `FULL` answer under a public cache key, which is `playbooks/cache-per-user.md`.
- A field that is a secret by name but empty or a placeholder in the response.

## SOURCES

- [S1] https://wstg.owasp.org/latest/16-API_Testing/03-Excessive_Data_Exposure/ - WSTG-APIT-03 Excessive Data Exposure: an
  API returns more than the client needs because the server serialises whole backend objects and relies on the client to
  filter. The mechanism in one paragraph.
- [S2] https://owasp.org/API-Security/editions/2023/en/0x11-t10/ - OWASP API Security Top 10 2023, API3:2023 Broken Object
  Property Level Authorization: the field, not the object, is the unit of authorization. The class name to file under.
- [S3] https://hackerone.com/reports/2788557 - HackerOne disclosed report #2788557 (Mars): an API response returning
  sensitive user information including hashed passwords, with sequential numeric ids. What a property-level leak looks like
  when it is accepted, and why the identifier shape matters beside it.
- [S4] https://docs.archibald.netconomy.net/docs/guides/commerce/sap-commerce/occ - OCC as the RESTful layer between a
  headless front end and SAP Commerce, with `fields` named as the control that prevents over-fetching. The parameter that
  prevents over-fetching is the parameter that selects what leaves.
- [S5] https://sap.github.io/spartacus-docs/loading-scopes/ - Spartacus Loading Scopes: OCC field selection (BASIC, DEFAULT,
  FULL) as a documented parameter with the storefront's own loading scopes built on it. Why `fields` appears in the
  contract and why varying it is legitimate traffic rather than an attack.
- [S6] https://hackerone.com/reports/3000510 - the case this file is modelled on: the `.json` twin of a disclosed report returning the reporter's email, phone number, OTP backup codes and a `graphql_secret_token` that the page never rendered, reproduced and fixed the same day, with four duplicates filed.
- [I] Estate measurements: `fields=FULL,bogusField` answers a clean `400`, so the selector is validated
  (`_knowledge/classes/MAP-superdrug.md` 2b baseline); the id-bearing routes that take `fields` are the ten in
  `_knowledge/classes/MAP-superdrug.md` section 1; `C65` is claimed by `ANON-READ.md` for the anonymous case only.
