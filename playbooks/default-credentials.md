---
name: default-credentials
description: Use when a product ships with a documented default administrator account - a sample .env, a first-run password, an installer's fallback - and the question is whether this deployment still has it. The finding is one successful sign-in on a default credential, with the account named and nothing changed.
triggers: [default credentials, default password, admin admin, sample env, first run password, hardcoded credentials, ChangeMe, installer default]
class: [axis gap: misconfiguration and exposed services; CWE-1392 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/exposed-management-endpoint.md, playbooks/exposed-ci-dashboard.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# default-credentials

A product needs to be usable the moment it starts, so it ships with an account: a sample `.env` with a value, a first-run
password printed to the console, a documented fallback for when the environment variable is missing. The default is a
convenience for the first five minutes of an install, and the class is a deployment that never had a sixth minute. It is
also the cheapest class in this library to get wrong: a login attempt is an action against a real account, and a lane that
tries twenty passwords has caused an incident rather than found one.

## WHEN TO USE

- The login page identifies the product and its version, and the product's own documentation or sample configuration names
  a default account.
- The deployment looks like a first install: a setup wizard, a "welcome" page, a banner that says the admin password is
  printed in the logs, a `.env.example` copied verbatim.
- The advisory you are following says the default is activated under a condition - an environment variable absent, a
  sample value left unchanged - and the deployment's behaviour suggests the condition holds.
- You are about to try a credential list against a login form. Stop: this file is one credential, from the product's own
  documentation, and only after the condition is established.

## THE PRIMITIVE

A default credential is **a value that is public by construction** - it is in the product's source, its docs, or its
installer - paired with a deployment where nobody changed it. There is no vulnerability in the code: the product intends
the account to exist. The weakness is that the value's publicness survives the install.

Two consequences shape the test. The credential can be **established without touching the target**: read the product's own
repository, advisory or documentation and see what the default is and under what condition it applies. And the
verification is **one request**, because a login is an action: the artifact is one successful sign-in on an account whose
existence the product documents, and the stop is immediate.

## THE REAL CASE

**GHSA-vwjq-gm9w-6xh7, Wiredoor through v1.7.2, patched in v1.7.3, published 2026-07-23.** The advisory's summary:
"Wiredoor v1.7.2 ships with hardcoded fallback administrator credentials (`admin@example.com` / `ChangeMe1st!`) that are
activated whenever `ADMIN_EMAIL` or `ADMIN_PASSWORD` environment variables are absent or left unchanged from the sample
`.env.example` file. The unauthenticated `POST /api/auth/login` endpoint accepts these credentials and returns a signed
admin JWT, granting a remote unauthenticated attacker complete administrative control over the server." Read at
https://github.com/wiredoor/wiredoor/security/advisories/GHSA-vwjq-gm9w-6xh7

That record is the pattern in full, and it is worth reading for the condition rather than the password. The default is
**conditional**: it applies when a variable is missing or still equal to the sample value, which is exactly the state of a
deployment that copied `.env.example` and never edited it. So the test has two halves - establish that the condition holds
on this deployment, then make one request - and the first half is what keeps the attempt from being a guess. The advisory
also names the consequence precisely: the login returns a signed admin JWT, so the success is a token, not a session in a
browser.

## THE TEST

**Before the first request, consult what already exists.** Read the product's own repository, installer or advisory for the
default and its activation condition, and write both into the artifact before touching the target. Then read the
programme's rules on authentication testing: some programmes forbid credential testing entirely, and a default-credential
attempt on a shared admin account can lock out the operator.

1. **Identify the product and version from what it serves**, not from a banner alone: a static asset's hash, a login page's
   markup, an error string, a `Server` header. The version decides which default applies.
2. **Establish the condition without logging in.** Where the default is conditional on a variable being absent, look for the
   evidence that the deployment is a fresh copy: a setup route that still answers, a default site name, a welcome banner, a
   sample value echoed in a page, a `.env.example` served. Record the evidence. If the condition cannot be established, the
   attempt is a guess and this file stops.
3. **One request, one credential.** `POST` the login with the documented default exactly as documented. Record the status
   and whether a token or a session cookie came back. A `200` with a token is the finding; a `401` is a clean negative for
   that credential and the class ends there for this host - a second guess is a credential-stuffing attempt.
4. **Stop at the token.** Do not open the admin panel, do not change the password, do not create a user, do not read any
   data behind it. The finding is that the documented default authenticated; the artifact says which account and what role
   the token carries, and that is all. Reading a customer record to prove the role would be an unrelated act.
5. **The remediation sentence belongs in the report**: the credential is public, so the fix is not a password change on one
   deployment, it is removing the fallback or refusing to start with an unset variable, which is what v1.7.3 does.
6. **Say what the deployment is**, where the account is shared or the host is a demo: a default credential on a vendor's own
   demo instance is a documentation bug, not a breach of a customer's data.

**Three outcomes, and the skill uses these three words.** **Closed** means the documented default authenticated and returned
a token or session, with the condition's evidence recorded. **Clean negative** means the documented default was refused,
which is a real answer and worth writing because it says the deployment was changed. **Unmeasured, blocker named** means the
condition could not be established, the programme forbids the attempt, or the login is rate-limited to the point where one
attempt is not measurable.

**Artifact the attempt carries.** The product and version with the evidence for them, the documented default and its
source, the evidence that the activation condition holds, the one request and its response, and the role the token carries.

**Stop condition.** One credential, one request, one host. Nothing behind the login touched, no second credential, and no
password changed.

## THE CONTROL

- **The wrong-password request, if any second request is allowed at all.** It proves the login path evaluates credentials
  rather than accepting anything; where the programme allows two requests, this is the pair.
- **The documented default refused.** A `401` is the clean negative and it is a real result: the operator changed it.
- **A sibling deployment on the same product that also accepts the default.** Two hosts answering the same default is the
  difference between one careless operator and a product shipping a bad fallback.
- **The setup route that no longer answers.** A completed install is evidence about the condition, and it is cheaper than a
  login attempt.

## FALSE POSITIVES

- **A demo or documentation instance with the documented default.** It is published on purpose; name it as such.
- **A login form that returns `200` for every attempt** with an error in the body. Read the body, not the status.
- **A default that the deployment has clearly changed** - a custom admin email, a renamed site. The condition fails.
- **An account that exists but cannot do anything** - a read-only demo role.
- **A rate-limit response read as a refusal.** `429` is unmeasured, not negative.

## WHAT IT PAYS

Administrative control of the product, which is whatever the product can do: on an estate like this one, that is the
storefront's content, the pharmacy's order data, or the mail the platform sends. It is also the class with the shortest
report and the longest consequence, which is why the stop condition is one request: the finding does not need a second one,
and the operator does.

## BENCHMARK

Accepted:

- The product and version, with the evidence used to identify them.
- The documented default quoted with its source.
- The evidence that the activation condition holds on this deployment.
- One request, its response, and the role the resulting token carries.
- The remediation that matches the cause: remove the fallback, not change one password.

Rejected:

- "Default credentials" with no request and no documentation.
- A credential list tried against a login form.
- The admin panel browsed after a successful login.
- A password changed, a user created, or data read behind the login.
- A demo instance filed as a customer breach.
- A `429` or a lockout read as a negative.

## SOURCES

- [S1] https://github.com/wiredoor/wiredoor/security/advisories/GHSA-vwjq-gm9w-6xh7 - the case this file is modelled on:
  hardcoded fallback admin credentials activated when the environment variables are absent or left at the sample values,
  and the login returning a signed admin JWT.
- [S2] https://cwe.mitre.org/data/definitions/1392.html - CWE-1392, Use of Default Credentials: the parent weakness, and the
  reason this class is a deployment finding rather than a code finding.
- [I] Candidate surfaces on this estate, read 2026-12-10: the estate runs third-party WordPress plugins and hosted booking
  components (`_knowledge/wordpress/`), which are the products most likely to ship a documented default; no default has
  been established or tried, so this class is unmeasured here.
