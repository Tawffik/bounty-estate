# Playbook: DBA and data

**Researched 2026-12-06.** Stale when pgroll, Atlas or pgschema change their migration model, or when Postgres ships a version that changes DDL locking.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Leading cause of database-related outages in microservice estates | schema changes | [R] | https://doi.org/10.33545/27075907.2026.v7.i2a.145 |
| Cost of one botched zero-downtime migration (dual-write race) | four days of lost transactions | [R] | https://fordelstudios.com/research/we-ran-a-zero-downtime-migration-and-lost-four-days-of-transactions |
| A one-line ALTER TABLE blocking every query on the table | measured on PostgreSQL 16.15 while an unrelated transaction is open | [R] | https://glinr.com/research/2026-501-zero-downtime-migrations |

Schema change is the single most common way to take a database down, which is why the checklist here puts the down
migration and a restore ahead of the feature. [J]


**What moved: expand/contract became a tool feature instead of a discipline, and declarative schema is challenging
versioned migrations.**

- **Zero-downtime migrations are now a tool choice**: pgroll implements expand/contract with versioned schemas and a
  `search_path` switch, against Reshape and graphile-migrate. October 2026 comparison.
  https://www.pistack.xyz/posts/2026-10-26-postgres-zero-downtime-migrations-pgroll-reshape-graphile-migrate/
- **Declarative migrations** (pgschema, v1.11.0 June 2026, Postgres 14-18) diff desired state against live, with the
  honest caveat that "no external state" is also the trap. https://developers.pl/en/pgschema-declarative-postgres-migrations-c1fca26/
- **The comparison to read before choosing**: Ptah, Atlas, Flyway, Liquibase, Goose, with versions and the evidence used,
  updated November 2026. https://blog.ptah.run/posts/database-migration-tools-comparison/

**The trade-off.** Versioned migrations are explicit and verbose; declarative diffs are short and can surprise you in production. Versioned where the data matters, declarative where the schema is churn.

**Now outdated.** Hand-run SQL against production with no recorded down path. Migration frameworks that only go forward.
Assuming a lock-free `ALTER TABLE` on a large table.

**What this means for us.** We have no migration tooling at all, so the first adoption decision (versioned vs
declarative) is the one to make, and it should be made once for the account.

## 2. What excellent looks like

- **The schema states its constraints.** Types, nullability, uniqueness, foreign keys. A database that accepts wrong data
  will hold wrong data.
- **Migrations are reversible and reviewed.** Up and down, tested on a copy, with a plan for the data that already
  exists.
- **Indexes exist because a query needed them.** Each one is justified by a real query and its EXPLAIN plan.
- **Backups and restores are a routine, not an aspiration.** A restore was run, timed, and written down.
- **PII is mapped.** Which column holds personal data, why, how long, and who may read it.
- **The data model is written before the code.** Entities, relationships, state transitions.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| pg_stat_statements | free, part of Postgres | per-statement time and calls from inside the server, the only source that is not an estimate | https://www.postgresql.org/docs/current/pgstatstatements.html | needs the extension enabled and a restart |
| pgBadger | free, PostgreSQL licence | log analysis over time, so a slow query is tied to when it started | https://github.com/darold/pgbadger | log-based: it sees what was logged, not what was planned |
| Percona PMM | free, AGPL-3.0 | query analytics plus host metrics in one place, self-hosted | https://github.com/percona/pmm | a server to run it on, which this box is not |
| pganalyze | Production $149/mo for one server with 14 days of history; Scale $399/mo for four servers, then $100 per additional | plan-level advice over time, auto_explain capture, and a VACUUM advisor, which is the part a DBA cannot get from logs | https://pganalyze.com/pricing, read 2026-12-06 [V] | a monthly cost per server, and it is a hosted service |
| Atlas | free, Apache-2.0 | declarative migrations with linting, so a schema change is reviewed before it runs | https://github.com/ariga/atlas | it is a migration tool, not a monitor |

**The winner, by job.** pg_stat_statements plus pgBadger, free, for any database we run. pganalyze only when someone is paying for uptime and the question is why a plan changed, which is a $149/mo question, not a default.

**The discriminator.** Do we own the database and can we read its own statistics (free), or are we explaining plan regressions to someone with a support contract (paid)? Buying the second for the first case is a subscription for a dashboard.

**Held, not named.** Nothing installed. Our own databases are SQLite and Postgres in projects, and neither has had its statistics read.

**Unsourced.** No measurement of what our own queries cost; pg_stat_statements has not been enabled anywhere.

## 4. References to read before working

- Use The Index, Luke: https://use-the-index-luke.com/
- Postgres documentation, especially EXPLAIN and indexes: https://www.postgresql.org/docs/current/using-explain.html
- SQLite when to use it, and its limits: https://www.sqlite.org/whentouse.html
- OWASP cheat sheet on query parameterisation: https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html
- GDPR-style data minimisation thinking, applied even where no law binds: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/

## 5. Checklist before delivering

1. Constraints in the schema, not only in application code.
2. Migration up and down, run on a copy of real-shaped data.
3. Every index justified by a query and an EXPLAIN before and after.
4. Backup taken and a restore performed.
5. No PII without a stated reason and a retention line.
6. Queries parameterised; no string-built SQL.
7. Seed data and a reset path for tests.
8. A documented way to see slow queries.

## 6. Where our own work has fallen short

- **No migration tooling anywhere.** The knowledge-platform reference backend is FastAPI + SQLite with no migration
  story; Pola runs on its own server with its data model in code.
- **JSONL and CSV carry real state** (`_shared/findings-ledger.jsonl`, census outputs, recon sheets). That is fine for
  archives and wrong for anything that must be queried safely.
- **No PII map exists.** The repo rule is "no personal data", which is a good rule, but the databases we run have no
  written column-level map.

