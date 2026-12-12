---
name: graphql
description: Use when the API is one endpoint and a schema - /graphql, an Apollo or urql client, a response with data and errors - and the question is which resolver checks what, and whether the check it declares is the check it runs.
triggers: [graphql, introspection, resolver, mutation, alias, batch, apollo, urql, __typename, field-level authorization]
class: [axis gap: API and mobile; C52]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/idor-object-level.md, playbooks/occ-property-exposure.md, playbooks/mass-assignment.md, playbooks/bfla-authz.md, playbooks/CASE-LEDGER.md, _shared/EVIDENCE-STANDARD.md]
fed_by: [playbooks/api-contract-first.md]
---

# graphql

## WHEN TO USE

- A path answers a POST with a JSON body containing `data` and `errors`, or the bundle imports `apollo` or `urql`.
- `/graphql`, `/api/graphql`, `/v1/graphql` is in the contract or the bundle.
- The front end asks for a named set of fields on an object, which is the tell that a schema exists.
- A field or a mutation is supposed to be gated by a role, a claim or an owner, and the gate is declared in the schema
  rather than in code you can read.

## THE PRIMITIVE

GraphQL collapses the route surface into one endpoint and moves authorization into the resolvers. Every field is a
resolver, so there are two authorization questions per field rather than one per route: may this caller read this object,
and may this caller read this property of it. The schema is published by design: introspection returns the types, fields and
arguments, which is the contract this class reads [S2]. And one request can carry many operations, through aliases and
through a JSON array of operations, so anything the application rate-limits per request is not rate-limited at all.

The class-axis row nearest this file is `C52` (a conversation authorized by its identifier), because the estate's own
runnable GraphQL block - `IDOR-1` in `_knowledge/classes/knowledge/IDOR-ADMIN.md` - is exactly a field keyed by an integer
id. There is no generic GraphQL row in the axis; that is a gap, named rather than papered over.

The part that makes this class different from IDOR with a different transport is the third question, and both cases below
are it: **a rule can be declared and never evaluated.** GraphQL's authorization is per field, and the frameworks compose
rules in ways that silently drop one. A schema that looks more defensive can be the vulnerable one, which is why reading the
declaration and then testing the behaviour are two different steps in THE TEST and neither replaces the other.

## THE REAL CASE

**GHSA-82m8-p9px-c3x5, `@neo4j/graphql`, affected `>= 5.2.0, < 5.12.15`, `>= 6.0.0` and `>= 7.0.0, < 7.6.0`;
patched 5.12.15 and 7.6.0, v6 end-of-life with no fix, v5 before 5.2.0 not affected** (High, CWE-285, published
2026-08-18): "fails to enforce field-level `@authentication` rules on root custom-resolver fields when a type-level
`@authentication` rule is also present on the same operation type. When both a type-level `@authentication` (on
`Query`/`Mutation`) and a field-level `@authentication` (on a root custom-resolver field within that type) are declared,
only the type-level rule is evaluated and the field-level rule is silently discarded. As a result a stricter per-field
requirement - such as an admin-role JWT claim (`jwt: { roles_INCLUDES: "admin" }`) - is never checked, and any client that
satisfies the coarser type-level requirement can invoke the more-restricted field. No token forgery is involved: a
legitimately issued, correctly signed non-admin token (e.g. `roles: ["user"]`) is sufficient." The record's own
preconditions: `features.authorization` enabled, and a root operation type carrying `@authentication` that also contains a
custom-resolver field with its own stricter rule. Read at
https://github.com/neo4j/graphql/security/advisories/GHSA-82m8-p9px-c3x5

The advisory's own sentence is the one to carry into a report: "the exposure is counterintuitive: the more defensive schema
is the vulnerable one." Adding a broad login requirement to the operation type is what silenced the admin-only field. A
reviewer reading the schema sees two rules; the runtime applies one.

**GHSL-2026-152, graphql-ruby, affected `>= 2.5.23, <= 2.6.5`** (tested at v2.6.5, commit 8b9f621, and reproduced on
v2.6.1; fixed in v2.6.6, released 2026-07-21): "`GraphQL::Schema::Resolver#call` (used by the `Execution::Next` Runner)
catches `GraphQL::UnauthorizedError` from a resolver's `authorized?` hook and incorrectly sets `is_authed = true`, causing
`resolve` to run and its data to be returned to the client despite the authorization failure. This bypasses the library's
documented `raise UnauthorizedError` authorization pattern for any schema using `Execution::Next`." Reported by Bas Alberts,
with the vulnerable block quoted from `lib/graphql/schema/resolver.rb` and a runnable PoC. Read at
https://securitylab.github.com/advisories/GHSL-2026-152_graphql-ruby/

The second case is the mirror of the first: there the rule was never evaluated, here it was evaluated, raised, and the
exception handler turned the failure into success. Both are invisible to a schema read and both are visible to one request
made as the lower-privileged principal, which is why step 6 exists.

## THE TEST

1. Send the introspection query and record whether it answers:
   `{"query":"{__schema{types{name kind fields{name args{name type{name kind ofType{name}}}}}}}"}`
2. If introspection is disabled, use the field-suggestion oracle: send a misspelled field and read the error. A response
   naming the closest match is the schema leaking one field at a time.
3. Build the operation list: every query and mutation with its arguments, and the input types of the mutations. This is the
   artifact of the skill, the same one `playbooks/api-contract-first.md` produces for a REST surface. Where the schema
   declares authorization directives, record them beside each field: what the field claims to require is the hypothesis that
   step 6 tests.
4. Per-field authorization, on an object you own: ask for fields the interface never asks for. A field that answers for your
   own object but is absent from the UI is the property-level question.
5. Per-object authorization: take the id argument from step 3 and run the three-request shape from
   `playbooks/idor-object-level.md` - own id, neighbour, nonexistent - against the same field, in one minute.
6. Declared-rule arm, the two cases' shape: take a field the schema says needs a stricter role or claim, and call it with
   the lowest-privileged token you hold, with the same call under the privileged token as the control. A field that answers
   for the weaker principal is the class. Then call a field whose resolver is documented to raise on failure and read the
   `data` rather than the `errors`: a failure that was raised and swallowed returns data.
7. Aliases: put the same mutation or query in one request twenty times under different aliases. If the application counts
   requests rather than operations, this is the rate-limit finding, and on a login or a coupon it is the money finding.
8. Batched operations: send a JSON array of operations in one request where the server accepts it, and compare the answer
   with the same operations sent one at a time.
9. Mutation input: add fields to the input object that the UI never sends, the mass-assignment shape
   (`playbooks/mass-assignment.md`), and read the object back.
10. Read the errors, not only the data: a resolver that throws often returns the exception message, the ORM query, or a
    file path.
11. Stop at one field that answers for a principal the schema says it should refuse, or one object read across accounts,
    with the privileged call as the control.

**Artifact the attempt carries.** The operation list from step 3 with the declared rule beside each field, the two requests
for the same field under the weak and the privileged principal, and the data or the mutation result the weak one got.

**Stop condition.** One field, on an object you own, with two tokens you hold. Never call a mutation that changes another
account's state, and where the only account available is a real user's, the arm is unmeasured with the blocker named.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The same field answers for your own id.** Own id 200 with your object, neighbour id 200 with an object you do not own,
  nonexistent id 404 or null, all in one minute. That triple is the finding and the control in one.
- **A field the schema declares and the resolver guards.** The field answers for your own object and refuses for another's
  with the application's own error, which is what a working per-field check looks like.
- **The privileged call beside the weak one.** The same field, the same arguments, the token that the rule names. If the
  privileged call works and the weak one also works, the rule is not being enforced; if the privileged call is the only one
  that works, the rule is enforced and there is nothing to file.
- **A resolver that returns an error in `errors` and no data.** The hook raised and was honoured, which is the positive
  answer for step 6's second half.
- **Introspection answering with the types the UI uses.** That proves the schema is the deployed one and not a stale copy.
- **The rate limit holding under aliases.** If twenty aliased attempts are counted as twenty, the control passes and there
  is no bypass to file.

## FALSE POSITIVES

- **Introspection disabled read as "no schema".** The suggestion oracle and the bundle's own queries still describe it.
- **A field returning null because the resolver refuses.** Null is a refusal, not an absence; check the `errors` array.
- **A field that answers for the weak principal because the schema's rule is on a different field or a different operation
  type.** Read the declaration at the field, not at the type: the neo4j case is exactly the two being confused by the
  runtime, and a lane can confuse them too.
- **A failure that returns `null` with an error in `errors`, read as a bypass.** The hook was honoured. The graphql-ruby
  shape returns data, which is the tell.
- **The graphql-ruby shape read as every schema's shape.** The record scopes it to the `Execution::Next` runner; the legacy
  Interpreter runs `authorized?` inside `after_lazy` and propagates the raised error correctly. A schema on the default path
  will not show it, and that is not a negative for the class.
- **An alias batch the application throttles anyway** at the resolver or the datastore layer.
- **A field that is intentionally public** on a type you own.
- **A `500` read as a finding.** An unhandled error is a bug only when it leaks something or is reachable repeatedly.
- **Depth-limit DoS.** A recursive query that the server rejects with a depth limit is the control; a query that succeeds is
  a low-value finding unless it takes the service down, which is not a bug-bounty action on most programmes.
- **A schema that is a superset of the deployed one** because a staging introspection endpoint is exposed on the same host.

## WHAT IT PAYS

Object-level reads through resolvers (personal data), mutations that write fields the UI never sends, and credential
operations at request-count scale. On this estate the shape has already produced a runnable block (`IDOR-1`), so the class
is live wherever a GraphQL endpoint appears.

The declared-rule arm pays more than any of them when it lands, because it is a privilege escalation with no forgery and no
unusual request: the neo4j case is High on a token the attacker obtained legitimately, and the report writes itself from the
schema's own declaration beside the response the weaker token got. It is also the arm most likely to be missed, because the
schema looks correct and the lane that only reads the schema concludes the opposite of the truth.

## BENCHMARK

Accepted:

- The declared rule, the weak call, and the privileged control, for the same field with the same arguments.
- For the swallowed-error shape, the `data` returned where the `errors` array carries an authorization failure.
- The object-level triple from step 5, with the object named.
- The operation list, because it is what makes the report reproducible.
- For the alias arm, the counted operations beside the counted requests.

Rejected:

- "Introspection is enabled", with nothing called.
- A field that refuses the weak principal, filed as a finding.
- A null response with an authorization error in `errors`.
- A depth or complexity claim with no service impact.
- A staging schema read as the deployed one.
- A privilege claim with no privileged control beside it.

## SOURCES

- [S1] https://portswigger.net/web-security/graphql - Web Security Academy, GraphQL API vulnerabilities: implementation
  flaws that leave the schema and its resolvers exposed, introspection and the suggestion-based recovery of a schema, and
  the per-resolver authorization problem. The structure of steps 1 to 4.
- [S2] https://graphql.org/learn/introspection/ - GraphQL documentation, introspection: the schema can be queried for the
  types and fields it supports, by design. Why introspection is the contract for this class and why a disabled
  introspection endpoint is not the end of the schema.
- [S3] https://github.com/neo4j/graphql/security/advisories/GHSA-82m8-p9px-c3x5 - `@neo4j/graphql`, a field-level
  `@authentication` rule silently discarded when a type-level rule is present; CWE-285, High. Step 6's first half and the
  "more defensive schema" sentence.
- [S4] https://securitylab.github.com/advisories/GHSL-2026-152_graphql-ruby/ - GHSL-2026-152, graphql-ruby's
  `Execution::Next` runner turning a raised `UnauthorizedError` into `is_authed = true` and running `resolve`; reported by
  Bas Alberts, affected `>= 2.5.23, <= 2.6.5`, fixed in 2.6.6. Step 6's second half and the FALSE POSITIVES lines that
  separate the two shapes and scope this one to the runner.
- [I] Estate: `IDOR-1` in `_knowledge/classes/knowledge/IDOR-ADMIN.md` is the runnable block for a GraphQL field keyed by an
  integer id, and `_knowledge/classes/PRIMITIVES.md` `C52` is the nearest class-axis row. The estate's GraphQL exposure so
  far is the mattermost lab, where four route families closed as negatives with three controls each.
