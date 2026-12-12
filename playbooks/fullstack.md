# Playbook: full stack

**Researched 2026-12-06.** Stale when the TypeScript runtime and ORM landscape settles, or when end-to-end type safety stops being the differentiator.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Origins passing all three Core Web Vitals, August 2026 | 55.6% | [V] | https://optimisedwebsite.com/learn/core-web-vitals-statistics/ |
| Developer time lost to flaky tests | about 2.5% | [R] | https://katalon.com/resources-center/blog/flaky-tests-in-test-automation |


**What moved: end-to-end type safety became the normal expectation, and the runtime layer fragmented.**

- **The chain is the standard**: database schema to ORM types to API response types to client types to components, so a
  column rename breaks the build. https://eden-stack.com/blog/best-full-stack-typescript-starter
- **The 2026 TypeScript backend map**: Node 22/24, Bun, Deno 2, with Hono and Elysia as the light routers and Effect as
  the structured-effects option, plus Drizzle and Prisma as the ORM split. https://ttlab.hopto.org/blog/culture/2026-05-16-typescript-ecosystem-bun-deno-hono-elysia-nestjs-effect-trpc-drizzle-prisma-zod-vitest-2026-deep-dive?lang=en
- **T3-style stacks are now explicitly scoped**: strong for a single TypeScript product, wrong when you must expose a
  public REST API to third parties or run a polyglot backend. https://thecodeforge.io/javascript/t3-stack-complete-guide/

**The trade-off.** One TypeScript codebase across both halves removes a class of bugs and couples the deploy; two codebases deploy independently and drift. Couple them only where the money and permission logic lives.

**Now outdated.** Hand-written client types that mirror the server by hand. Two dashboards holding the same state. A
monorepo with no shared contract package.

**What this means for us.** Pola's storefront and app both implement catalogue and quote rules; globalhackmap is the
counter-example that got the chain right.

The field where most of our real products live. The bar is not "can build both halves"; it is "one truth across both".

## 2. What excellent looks like

- **One owner for money and permissions.** The server decides; the client renders. Any rule computed twice will
  eventually disagree.
- **Types across the boundary.** The API contract generates or validates the client types; a field rename breaks the
  build, not production.
- **One deploy story.** Front end, API and database ship together, in an order that is safe to roll back.
- **The same validation on both sides, with the server authoritative.** Client validation is UX; server validation is
  correctness.
- **Data modelled before screens.** Schema and state transitions written down first, screens built against them.
- **A single environment truth.** One `.env.example`, one secrets list by name, no config drift between local and live.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Playwright | free, Apache-2.0 | one runner across Chromium, Firefox and WebKit, and a scripted browser that the evidence harness already drives | https://github.com/microsoft/playwright; `_shared/CAPABILITIES.md` section 2 names it the daily driver behind `tools/video-harness` | it tests what a script does; it does not watch production |
| Cypress | free, MIT for the runner; Cloud from $799/yr (Team) and $3,199/yr (Business) | the time-travel debugger and a recorded-run dashboard a non-engineer can read | https://www.cypress.io/pricing, read 2026-12-06 [V] | the paid part buys a dashboard, not a capability; the free runner is single-tab and Chromium-family |
| Sentry | free tier; Team $26/mo; Business $80/mo | production errors with stack traces and release attribution, which no test runner can produce | https://sentry.io/pricing/, read 2026-12-06 [V] | it is a service, so it is a monthly cost and a data-sharing decision |
| OpenTelemetry | free, Apache-2.0 | vendor-neutral traces and metrics, so the data outlives whichever backend is fashionable | https://opentelemetry.io/docs/ | instrumentation is work, and the backend is still needed |

**The winner, by job.** Playwright, free, because it is already the engine of the evidence harness and a second browser runner adds nothing. Cypress Cloud only if a non-engineer needs to read a test run, which is a reporting problem, not a testing one. Sentry's free tier on our own surfaces, because an error nobody saw is the defect that matters most on a site we run.

**The discriminator.** Are we trying to prove a flow works (Playwright) or to find out what breaks for real users (Sentry)? The second cannot be replaced by the first, and the free tier of Sentry is enough to start.

**Held, not named.** Playwright is installed and in use by the harness. Sentry is not, and it is the cheapest real addition in this field.

**Unsourced.** No measurement of how many of our own defects a Playwright suite would have caught; we have no suite.

## 4. References to read before working

- Stripe API docs, as the model for a contract both halves trust: https://docs.stripe.com/api
- Postgres docs: https://www.postgresql.org/docs/
- 12-Factor App: https://12factor.net/
- web.dev, for the client half of the budget: https://web.dev/
- OWASP ASVS, for the security baseline both halves share: https://owasp.org/www-project-application-security-verification-standard/

## 5. Checklist before delivering

1. Money and permission logic lives in exactly one place, and it is the server.
2. Contract file is the source of the client types; a rename breaks the build.
3. One command brings the stack up locally from a clean checkout.
4. Seed data and a reset path exist.
5. End-to-end test covers one full user journey, including the failure path.
6. Deploy order written down, with the rollback.
7. Secrets listed by name; nothing in the bundle.
8. The two halves version together, or the API is explicitly versioned.

## 6. Where our own work has fallen short

- **Pola storefront and app** both implement catalogue and quote rules; the README of the app states prices come from
  the server, which is right, but the rules are still written twice (web and app).
- **Two project dashboards** again: a hosted File and a Worker PWA, both claiming to be the project state.
- **globalhackmap** is the best example we have of the opposite: one Next app, server routes, typed data, MCP server on
  top, deployed to one platform.

