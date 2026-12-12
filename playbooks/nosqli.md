---
name: nosqli
description: Use when a JSON body or a query string reaches a document store - a login, a filter, a list API, a session lookup - and the parameter can carry an operator instead of a value.
triggers: [nosql, mongodb, operator injection, dollar ne, where clause, document store, json body]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: web-front, clinics-booking
feeds: [playbooks/sqli-blind.md, playbooks/mass-assignment.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# nosqli

No live route on this estate is confirmed for this class. The OCC surface is Java on a relational store and the pharmacy
host is WordPress on MySQL [I, `programmes/superdrug/SYSTEM-MAP.md` section 1, `_knowledge/wordpress/`]. The candidate is
the clinical Next.js front, the only surface here that could sit in front of a document store. The file says that rather
than implying the class was tested here.

## WHEN TO USE

- A JSON body carries a field the server passes to a document-store query without a type check: a login, a filter, a list
  API's `query` parameter, a session lookup by token.
- A query-string parameter is parsed with bracket syntax (`user[$ne]=1`), which happens when the server builds an object
  from the raw query string.
- A route answers a malformed type with a driver error rather than a validation error. That is the tell that the object
  reached the driver.
- The stack is Node with a document store, which on this programme means the clinical front and not the storefront.

## THE PRIMITIVE

Two mechanisms share the name. Syntax injection puts query-language syntax into a string the driver evaluates, which is
the same concatenation as `sqli`. Operator injection puts a structured operator where the application expects a scalar, so
the query becomes a different query: `{"$ne": null}` matches everything, `{"$gt": ""}` matches every non-empty string. The
second survives input that is properly quoted, because the problem is the type and not the characters.

## THE REAL CASE

**HackerOne report #1130874, Rocket.Chat, 2021-03-19**: the `users.list` API takes a custom query through the `query` URL
parameter; the returned fields were restricted but the query was not validated, so a post-authentication user could run a
blind NoSQL injection, leak password reset tokens and 2FA secrets, take over an admin account and reach remote code
execution. https://hackerone.com/reports/1130874

Three things in that case shape THE TEST. The injection arrived as a parameter that was meant to *be* a query, which step
3 tests. The read-out was blind, so the measurement discipline in `playbooks/sqli-blind.md` applies unchanged. And the
payout came from the field set the endpoint returned, not from the injection alone, which is why step 7 asks what the
response carries rather than whether it errored.

## THE TEST

1. Baseline the login, filter or list route with a valid value, three times. Record status, body and whether the three
   agree. That is the artifact.
2. Type probe: replace the scalar with an object of the same shape, `{"user":"a","pass":{"$ne":"x"}}`. A 200 where the
   wrong-password baseline is 401 is a lead. A validation error naming the field type closes the class on that route.
3. Operator set, one per request and never combined: `$ne`, `$gt`, `$regex`, `$where`, `$exists`. Record which are
   accepted as objects at all. That map is the second half of the artifact.
4. Regex read-out if `$regex` is accepted: a prefix test against its negation, measured as `playbooks/sqli-blind.md`
   requires rather than compared once.
5. `$where` probe with a constant: `{"$where":"1==1"}` against `{"$where":"1==2"}`. Modern drivers refuse this, and a
   written negative is worth having.
6. Bracket syntax on the query string of the same route: `user[$ne]=x`, same read-out as step 2.
7. Read what the endpoint returns when it does answer: the field set is the impact. A list shape returning reset tokens is
   a different finding from one returning display names.

**Artifact the attempt carries.** The baseline trio, the accepted-operator map from step 3, and the confirming request
with its body and timestamp.

**Stop condition.** Stop at the first operator that changes authentication or returns records the baseline does not. Do
not enumerate the collection.

## THE CONTROL

- **The wrong-password baseline.** The same route with a wrong scalar answers 401 in the same minute.
- **A field the server validates.** A sibling field that rejects an object with a type error proves the server can
  type-check and chose not to here.
- **The valid value still works.** A legitimate login succeeds in the same session.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **A framework that coerces the object to a string.** `[object Object]` becomes the value and the login fails, which
  looks like a rejection and proves nothing about the query.
- **A validation error surfaced as a 500.** The driver was never reached. Read the error text for the field name.
- **A 200 for every input because the route sets a session cookie before checking.** Read the body and the cookie.
- **A gateway that re-serialises the body.** The operator never arrives as a type.
- **A rate limiter that answers 200 with an empty body.** Compare bodies.

## WHAT IT PAYS

Authentication bypass on a login route, and collection read on a filter route, with the payout decided by the field set
the endpoint returns. In the Rocket.Chat case those fields included reset tokens and 2FA secrets, which is why the report
escalated to account takeover and then to code execution.

## BENCHMARK

Accepted:

- The operator accepted as a type, shown by a request/response pair where the scalar twin fails in the same minute.
- The record or the login that resulted, named by what it gave you: a session, a field you should not read.
- A stated impact path from the field set: token, secret, session, role.
- The driver and framework version where it decides whether `$where` is even possible.

Rejected:

- A 200 that came from a session cookie set before the query ran.
- "NoSQL injection" claimed from an error string with no operator accepted.
- An operator coerced to a string and a login that failed "differently".
- Enumeration of a collection without an ownership argument.
- A finding that duplicates a known CVE in the same product at a patched version.

## SOURCES

- [S1] https://portswigger.net/web-security/nosql-injection - the syntax/operator split, the operator list in step 3, and
  the `$where` and `$regex` read-outs.
- [S2] https://hackerone.com/reports/1130874 - Rocket.Chat `users.list`, the case this file is modelled on.
- [I] Stack: OCC on Java with a relational store, WordPress pharmacy host on MySQL
  (`programmes/superdrug/SYSTEM-MAP.md` section 1, `_knowledge/wordpress/`, read 2026-12-10).
