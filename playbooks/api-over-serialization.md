---
name: api-over-serialization
description: Use when an endpoint returns an object that carries more fields than the caller's screen uses - a user record, an order, an organisation - and the question is which of those fields the caller was never meant to see. The finding is a named field reaching a caller who has no business with it, not the object being large.
triggers: [excessive data exposure, over-serialization, api returns password hash, user object too many fields, pii in api response, unpaginated users endpoint, response contains internal fields, toJSON not filtering]
class: [axis gap: information disclosure; CWE-213 and CWE-200 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/occ-property-exposure.md, playbooks/mass-assignment.md, playbooks/idor-object-level.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md, playbooks/api-contract-first.md]
---

# api-over-serialization

The screen shows a name and an avatar. The response carries the name, the avatar, the email, the phone number, the
organisation, the internal role, the hashed password, the SSO identities and a timestamp nobody displays. The extra fields
are not a bug in the endpoint's logic; they are the default behaviour of a serializer that was never told what the caller
needs. This file is about reading that response the way an attacker does, and about the one question that decides whether
it is a finding: which field, and who should not have it.

## WHEN TO USE

- An endpoint returns a user, an order, a customer, an organisation or a product, and the response has fields the UI does
  not render. Compare the JSON keys against the screen: the difference is the candidate list.
- A list endpoint returns whole objects where the screen uses two fields, and the list is unpaginated or pageable to the
  whole table.
- The response includes `password`, `passwordHash`, `auth_data`, `apiToken`, `internalNotes`, `cost`, `margin`,
  `ssoGoogleEmail`, `deletedAt`, `role`, `permissions`, or a nested object that the caller's role should not reach.
- The same object is returned by an endpoint that requires no authentication at all.
- You have two accounts at different privilege levels and the same object: the difference between the two responses is the
  measurement.

## THE PRIMITIVE

The primitive is **a serializer that decides by shape rather than by caller**. The framework renders the model's fields,
sometimes minus a small deny-list, and the deny-list is written once, against the fields that were sensitive on the day it
was written. Fields added later arrive in the response by default. The authorization check, where it exists, decides
whether the caller may see *the object*; nothing decides whether the caller may see *each field*.

Two consequences shape the test. First, the finding is always a **named field**, and a report that says "the API returns
too much data" without naming one is unanswerable. Second, the caller's position matters more than the endpoint's: the same
response is fine for an administrator and a breach for an anonymous caller, and the difference between those two responses
is exactly what the artifact records.

## THE REAL CASE

**GHSA-p77f-p47g-h72p, 4gaBoards, published 2026-06-06, moderate, affecting `<= 3.3.8` and patched in `3.3.9`, "Mass
Information Disclosure (Internal PII Leakage) on /api/users to any authenticated user".** The advisory's own description:
the REST endpoints that fetch user accounts, `GET /api/users` and `GET /api/users/:id`, do not enforce authorization, so
"any authenticated user can query these endpoints to retrieve a full, unpaginated list of all users in the system."
The mechanism is stated precisely, and this is why the record is worth citing: the `User` model's `customToJSON` "successfully
hides the user passwords and SSO IDs, but it fails to sanitize other highly sensitive fields", leaving `email`, `phone`,
`organization`, `name` and the SSO addresses (`ssoGoogleEmail`, `ssoGithubEmail`) exposed for every user. The root cause is
two missing controls: `users/index` and `users/show` are absent from `server/config/policies.js`, so they fall back to the
global `is-authenticated` policy, and the controller calls `getMany()` with no administrative check. Read at
https://github.com/RARgames/4gaBoards/security/advisories/GHSA-p77f-p47g-h72p

That record is the class with every part labelled: a deny-list that was correct when it was written and stale afterwards, a
policy map with a hole in it, and an impact stated as a list of named fields. A report modelled on it says which fields
left, for how many records, and what the caller's privilege was - and it does not need a single clever request.

**HackerOne #3027405, U.S. Dept of Defense, submitted 2025-03-09, resolved low, "Information Disclosure in API Endpoint
/users".** The reporter found `/users` answering an unauthenticated caller with `id`, first name, last name, email, role
and `auth_data`, and stated the impact in four lines: PII exposure, unauthorised collection, phishing and social
engineering using the leaked emails and roles, and exposure of authentication-related data. Read at
https://hackerone.com/reports/3027405

The severity is the instructive part. The same field list on an internet-facing government property was triaged low, which
is the market's honest answer to "a list of names and emails with no password material". The `auth_data` field is what
could have lifted it, and the report never says what was in it. A lane that reads this record and writes its own with a
named field and its content will do better than the record it learned from.

## THE TEST

1. **Diff the response against the screen.** For the object under test, list the JSON keys and mark which ones the UI
   renders. The unrendered keys are the candidate set, and the artifact starts with that list.
2. **Request the object from the lowest position that can reach it.** Anonymous first, then the least-privileged account you
   can create. Record status, the full key list, and the byte length. Where an anonymous request works, that is the
   strongest position available and the rest of the test is about scope: how many records, and which fields.
3. **Name the fields that matter and say what each one is.** A hash is a hash until you say which algorithm and whether it
   is salted; `auth_data` is a word until you say what it contains; a phone number is PII and a role is an authorization
   map. The artifact carries the field name, the value's shape with the value masked, and one line on what it enables.
4. **Establish the count without taking the data.** One request with the list endpoint, and the count of records in the
   response or in a `total` field. Do not page through the table; the count plus one full record is the report.
5. **The privilege differential.** Fetch the same object as the higher-privileged account and as the lower one, and diff
   the key sets. If both receive the same keys, the serializer does not consider the caller at all - that is the sentence
   the report needs. If the higher one receives more, the control exists and the finding narrows to the fields the lower
   one should not have.
6. **The control that rules out a public field.** For each field you intend to name, check whether the same value is
   already published elsewhere by design - a public profile page, a directory listing, a marketing page. A field that is
   public by design pays nothing, and this check is what keeps the report honest.
7. **Stop at the boundary.** One object, one list response, one count. No export, no storage of other users' records, and
   no attempt to use a hash or a token that appears.

**Three outcomes, and the skill uses these three words.** **Closed** means a named field reached a caller who should not
have it, with the privilege differential and the public-field control recorded. **Clean negative** means the key set is the
same as the rendered set, or every unrendered field was already public by design, and the artifact names which. **Unmeasured,
blocker named** means the endpoint could not be reached from the low position (a client certificate, a mobile-only flow),
and the blocker is written down.

**Artifact the attempt carries.** The endpoint and method, the caller's position, the full key list with unrendered keys
marked, each named field's shape with values masked and one line on what it enables, the record count, the privilege
differential, and the public-field control per named field.

**Stop condition.** One endpoint, one caller position, one named field that should not be there, with the differential and
the public-field control recorded. No bulk retrieval, no password material used, and nothing stored beyond the single
record the artifact quotes with its values masked.

## THE CONTROL

- **The privilege differential.** The same object from two accounts. It answers whether the serializer considers the caller,
  which is the difference between a design flaw and a missing check.
- **The public-field check.** For each named field, the same value on a page that is public by design. It removes the
  fields that pay nothing.
- **The rendered-field diff.** The UI's own key set as the baseline; anything outside it is a candidate, not a finding.
- **The single-record rule.** One record proves the field reaches a caller; a second record only proves the endpoint is a
  list. The count field answers the rest without touching the data.

## FALSE POSITIVES

- **Fields the UI does not render but the caller is entitled to** - an owner reading their own record, an admin reading a
  managed user.
- **A hash presented as a credential.** An unsalted MD5 in a `password` field is a serious finding; a bcrypt hash in an
  internal admin response is not, and the report has to say which one it saw.
- **An internal id or a `deletedAt` timestamp** with no consequence. Name it as noise or leave it out.
- **A field that is public by design**, such as a display name on a public profile.
- **A GraphQL schema exposing a field type** where no query returns a value. The schema is not the data.
- **A response that includes another user's email because the caller legitimately shares a team with them.** Read the
  boundary the product states.

## WHAT IT PAYS

Pays by field. Password material with a weak algorithm pays as account takeover at scale and is the top of this class.
Session tokens, API keys and `auth_data` that turns out to be a credential pay next. Email plus role pays as a targeting
list for phishing that names the right person with the right pretext, and on internal tools that is worth more than the
same list on a consumer site. Organisation, phone and address pay as privacy with a regulatory edge. Names alone pay
nothing. The count multiplies whatever the field is worth, which is why the count line belongs in the report and the
severity argument.

## BENCHMARK

Accepted:

- The endpoint, the caller's position, the unrendered key list, and the named field with its shape and what it enables.
- The record count from the response or a total field, without a bulk download.
- The privilege differential between two accounts.
- The public-field control for each named field.

Rejected:

- "The API returns excessive data" with no field named.
- A field named but its value pasted in full.
- A severity argued from the number of users without the field's consequence.
- A finding on a field the caller is entitled to see.
- A bulk export of user records presented as evidence.
- A hash described as a password without saying what it is.

## SOURCES

- [S1] https://github.com/RARgames/4gaBoards/security/advisories/GHSA-p77f-p47g-h72p - 4gaBoards, published 2026-06-06,
  moderate, `<= 3.3.8` patched in `3.3.9`: `GET /api/users` and `/api/users/:id` returning every user's email, phone,
  organisation, name and SSO addresses to any authenticated caller, with the stale `customToJSON` deny-list and the missing
  policy entries as the stated root cause. Read 2026-12-10.
- [S2] https://hackerone.com/reports/3027405 - U.S. Dept of Defense, 2025-03-09: `/users` answering an unauthenticated
  caller with id, name, email, role and `auth_data`, resolved low, cited for the severity market in this class. Read
  2026-12-10.
- [S3] https://hackerone.com/reports/3000510 - HackerOne's own `.json` twin endpoint disclosing reporter attributes, the
  same primitive on a single object; read in full in `playbooks/occ-property-exposure.md`.
