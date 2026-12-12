# Playbook: backend

**Researched 2026-12-06.** Stale when agent-consumed APIs change their expectations, or when a major framework's contract story changes.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Share of the top 1M home pages failing automated accessibility checks | 95.9% | [V] | https://www.a11yflow.dev/blog/web-accessibility-statistics |
| Leading cause of database-related outages | schema changes | [R] | https://doi.org/10.33545/27075907.2026.v7.i2a.145 |

No public number exists for "APIs that are safe for an agent to call". Any claim about agent-readiness in this field is
[J] until someone measures it. What we do have is the direction of travel: consistency and error shape matter more when
the caller is a model. https://www.infoq.com/podcasts/what-changes-remains-comes-next/


**What moved: the consumer of an API is increasingly an agent, and that changes what "good" means.**

- **InfoQ, APIs in the Age of AI:** consistency, naming, standards compliance and clear error handling matter more, not
  less, when the caller is a model; documentation alone is insufficient because agents act on what the API returns.
  https://www.infoq.com/podcasts/what-changes-remains-comes-next/
- **Protocol choice is now per layer, not per company:** REST by default, gRPC for internal service-to-service, GraphQL
  only when the client genuinely drives the shape, and persisted queries in production so a client can only run
  pre-approved operations. https://pineido.com/blog/what-you-need-api-design-backend-architecture-2026/
- **Envelope consistency** is the thing reviewers notice: one error shape, one pagination shape, everywhere.
  https://cadenya.com/handwritten/designing-cadenyas-api

**The trade-off.** REST plus a contract is slower to start and cheaper to keep; GraphQL is faster to iterate and easier to get wrong on authorisation. Pick REST first, GraphQL when the client genuinely drives the shape.

**Now outdated.** A REST API with no machine-readable contract. Free-form GraphQL in production. Error bodies that differ
per endpoint. Auth checked at the route only.

**What this means for us.** `security-research-agent` has a declared framework and no app; the contract-first habit is
what would have prevented that.

## 2. What excellent looks like

- **The contract is written first.** Paths, payloads, status codes and error shapes in a file, and the code and the
  tests both read from it.
- **Authorisation at the object, not the route.** Every read and write checks that this caller may touch this row, in the
  handler that touches it.
- **Idempotency and retries thought through.** What happens if the client sends it twice, or the network drops the
  response.
- **Failure is designed.** Timeouts, a dependency down, a full disk: each has a defined behaviour and a log line.
- **Migrations are reversible and tested.** A schema change ships with its down path and a restore that was actually run.
- **Observability by default.** A request ID, structured logs, and one endpoint that says whether the service is healthy.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Schemathesis | free, MIT | property-based and stateful tests generated from the schema, so coverage is a grid rather than a guess | https://github.com/schemathesis/schemathesis | needs a schema, and it tests the contract rather than the authorization model |
| RESTler | free, MIT | sequences from a spec, so it finds the second-request bugs | https://github.com/microsoft/restler-fuzzer | setup cost, and Windows-first history shows in the docs |
| Spectral | free, Apache-2.0 | lints the spec itself, so the API's own inconsistencies become findings before a request is sent | https://github.com/stoplightio/spectral | style rules, not vulnerabilities; it finds the spec's defects, not the server's |
| k6 | free, AGPL-3.0 for the OSS tool; Grafana Cloud is paid | load as a script, which is the only honest way to test a rate limit or a quota | https://github.com/grafana/k6 | it is a load tool: using it on a live target without the programme's permission is the classic way to lose a scope |
| OpenTelemetry | free, Apache-2.0 | traces across both halves, so a slow or broken path is attributed rather than guessed | https://opentelemetry.io/docs/ | instrumentation work before it returns anything |

**The winner, by job.** Schemathesis for coverage of a documented API, Spectral for the spec's own contradictions, k6 only when the finding is about capacity or a quota.

**The discriminator.** Is the claim about correctness of authorization (Schemathesis plus two identities) or about capacity (k6)? They are different findings with different evidence, and mixing them produces a report that argues neither.

**Held, not named.** Nothing installed. All four are free and run here; Schemathesis is the one `_shared/CAPABILITIES.md` section 1 calls the highest-yield addition in the security domain, which is the same tool this field needs.

**Unsourced.** No count of what Schemathesis found on one of our own API assets, because it has never been run on one.

## 4. References to read before working

- OWASP ASVS, the checklist reviewers grade against: https://owasp.org/www-project-application-security-verification-standard/
- Google API design guide: https://cloud.google.com/apis/design
- Stripe's API docs, the best worked example of an error model: https://docs.stripe.com/api
- 12-Factor App: https://12factor.net/
- Postgres documentation, especially indexes and EXPLAIN: https://www.postgresql.org/docs/current/using-explain.html
- OWASP cheat sheet series: https://cheatsheetseries.owasp.org/

## 5. Checklist before delivering

1. Contract file updated, and the implementation matches it.
2. Object-level authorisation test: caller A cannot read or write caller B's row.
3. Input validation at the edge, with a typed error body.
4. Idempotency or duplicate handling for every create.
5. Migration up and down, and a restore that ran.
6. Timeouts and retries set on every outbound call.
7. Structured logs with a request ID; no secrets or PII in logs.
8. Health endpoint and one metric that would show a failure.
9. Rate limit or quota where the endpoint is expensive.
10. Load test at expected peak, or the peak stated as unknown.

## 6. Where our own work has fallen short

- **security-research-agent** declares FastAPI and has no app. A dependency is not a service.
- **asas-bot** is one `index.js` with no `package.json`, no tests and no `wrangler.toml`; it was recovered from the
  dashboard after the fact.
- **knowledge-platform** reports 8/8 acceptance, 9/9 offline and 8/8 negative, but they are tests we wrote against our
  own contract. That is basic parity, not independent verification, and the repo says so.
- **Two dashboards** (hosted File and `control-panel` PWA) hold overlapping project state, which is the classic
  second-source-of-truth bug.

