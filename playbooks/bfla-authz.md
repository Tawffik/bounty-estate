---
name: bfla-authz
description: Use when a function is reachable by a principal who should not have it - an admin operation behind a session that is merely logged in, an internal component reachable from outside, a route whose permission is a role name the caller can claim - and the test is who can call it, not what it returns.
triggers: [bfla, function level authorization, missing authorization, role check, admin endpoint, yforms, internal component, privilege]
class: [axis gap: auth and authz; CWE-862, CWE-494]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/idor-object-level.md, playbooks/wordpress-authz.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# bfla-authz

Object-level authorization asks which object a caller may touch. Function-level authorization asks which function a caller
may call at all, and on this estate that question has paid twice inside the product the lane works on: a yForms component
reachable from outside, and a Data Hub Adapter that let an unauthenticated caller in through a default authentication
client [I, the two SAP records below, both read at the CNA]. The class is the second thing a lane should test on any
inventoried surface, after the edge gate, because it needs no second account and no fixture.

## WHEN TO USE

- An operation in the API inventory is administrative by nature: a content publish, a configuration write, an import, an
  export, a component deploy, a cache flush, a user creation.
- A route answers for an unauthenticated caller that the documentation says requires a session, a role, or an internal
  network position.
- The application has roles or scopes and a route names one in its contract (`ROLE_ADMIN`, `scope: write`, `is_staff`),
  which is a claim about the check rather than the check itself.
- A component of the product is designed to be internal (an adapter, a job runner, an admin console, an import endpoint)
  and answers on a public host.

## THE PRIMITIVE

A function-level check answers "may this principal call this". It fails in three ways that a lane meets constantly. The
check is missing, so authentication is mistaken for authorization: any logged-in user, or any caller at all, reaches an
admin function. The check is on the wrong subject, so it tests a role name the caller supplies, a path prefix, a header,
or the presence of a token rather than its scope. Or the check is on the object and not the function, so the caller may
reach the function with an object they own and the function then acts on the site rather than on the object.

The evidence is always the same shape: the function's effect, produced by a principal who should not have it, read back
from a route that shows the state changed. A 200 on an admin route that returns an empty list is a routing fact; a
configuration value that changed is the finding.

## THE REAL CASE

**CVE-2026-120171, SAP Commerce Cloud (yForms), COM_CLOUD 2211-JDK21, CWE-494, CVSS 10.0**: "A configuration issue in
affected SAP Commerce Cloud deployments resulted in unintended external access to a component within the environment. An
unauthenticated attacker could use this access to perform unauthorized operations, including modifications to content,
potentially resulting in a high impact on the Confidentiality, Integrity, and Availability of the application." Read at
https://cveawg.mitre.org/api/cve/CVE-2026-120171

**CVE-2026-58231, SAP Commerce Cloud (Data Hub Adapter), COM_CLOUD 2211 and 2211-JDK21, CWE-94, CVSS 10.0**: "SAP Commerce
Cloud allows an unauthenticated attacker to abuse a default authentication client and submit specially crafted input to
certain functions lacking sufficient validation", with arbitrary code execution and compromise of internal components
named as the outcome. Read at https://cveawg.mitre.org/api/cve/CVE-2026-58231

Both are this estate's product and both are the same lesson: the missing thing is not a permission on an object, it is
that a component meant for internal use answered an unauthenticated caller. That is why step 2 below is a surface question
(which components answer from outside at all) and not a role question, and why the artifact is the component's own effect.

## THE TEST

1. Take the operation inventory from `playbooks/api-contract-first.md` and mark every operation that is administrative by
   nature, then every component that the product documents as internal: adapters, importers, job runners, admin consoles,
   component endpoints. That marked list is the artifact's first table, and it is the scope of this file.
2. Unauthenticated arm, one request per marked operation, with no cookie and no token: record status, body shape, and the
   application's own error. On this estate a component that answers anything other than a refusal from the application
   itself is a candidate, and a component that answers 200 is the finding waiting for its effect.
3. Session-only arm: repeat as the lowest-privilege authenticated principal you can hold. A function that a customer
   session reaches, that the contract marks administrative, is the class.
4. Role-claim arm, only where a role or scope appears in the contract: a token or header carrying the role name the route
   asks for, a path prefix the route trusts (`/admin/`), or a scope string the token already has but the route does not
   check. One request each.
5. Effect read-out: for every candidate, read the state the function was supposed to change from a second route, before and
   after, and record both. A publish, an import, a configuration write, a user creation, a cache flush. A candidate with no
   readable effect is unmeasured, and it is written down as unmeasured rather than as a finding.
6. Internal-position arm: whether the component is reachable from a public host at all, and whether it trusts a header for
   its notion of where the caller is (`X-Forwarded-For`, `X-Internal`, a host allowlist on the `Host` header, which is
   `playbooks/host-header-injection.md` when it pays).
7. Stop at one function whose effect you read back, produced by a principal who should not have it.

**Artifact the attempt carries.** The marked operation list, the unauthenticated or low-privilege request, the state read
back before and after from a second route, and the principal that should have been required.

**Stop condition.** One function, one effect, read back and reverted where the effect is revertible. No destructive
operation (a deploy, a delete, a flush on a live cache), no effect that a customer or administrator will notice, and no
escalation from the first effect to a second function. Where the only way to prove the effect is destructive, the finding
is written from the request and the response shape, and the effect arm is not run.

## THE CONTROL

- **The same function as the privileged principal.** An administrator session produces the same effect, which proves the
  function works and that the difference is the check.
- **A neighbouring function that is protected.** The same unauthenticated shape against an operation next to it answers a
  refusal from the application, which shows the unprotected one is the exception and not the namespace's design.
- **A refusal in the application's own voice.** The error body, not an edge page; `playbooks/edge-vs-app.md` runs before
  any negative is written.

## FALSE POSITIVES

- **An admin route that answers 200 with an empty body or a login redirect.** Reachability is not authorization; the effect
  decides.
- **A public component by design.** A storefront search endpoint, a catalogue export meant for partners, a webhook receiver.
  Check the product's own documentation before filing.
- **A `wp_ajax_nopriv_` handler that writes only the caller's own record.** That is the feature.
- **A role claim the server ignores.** Sending `ROLE_ADMIN` in a header and getting the customer's own data back is a
  negative, and worth recording as one.
- **An edge 403 or a WAF block page** read as the application's refusal.
- **A staging or development host** where the component is documented as open. Note the environment before the finding.

## WHAT IT PAYS

On this estate the two records above are CVSS 10.0 with code execution named, and that is the ceiling for a component
reachable from outside. Below it: content modification on a live site, a configuration change that decides who may
register or what role they get, and an import path that writes files. Rank it by the effect, and rank a component with an
import or a deploy above a component that only reads.

## BENCHMARK

Accepted:

- The marked operation list, the request, and the effect read back from a second route, with the principal that should
  have been required named.
- The function's own error or success shape, quoted, so the reviewer sees the application answered rather than the edge.
- The environment and the version, where the product documents the component as internal for that version.
- A statement of what was reverted and what was left untouched.

Rejected:

- A 200 on an admin route with no effect and no second read.
- A missing role check claimed from a role name in the contract with no request behind it.
- A destructive effect produced to prove a point, or an effect a customer would notice.
- An edge refusal read as the application's.
- A finding on a component the product documents as public.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2026-120171 - SAP Commerce Cloud yForms, unauthenticated external access to an
  internal component, content modification, CWE-494, CVSS 10.0.
- [S2] https://cveawg.mitre.org/api/cve/CVE-2026-58231 - SAP Commerce Cloud Data Hub Adapter, a default authentication
  client abused by an unauthenticated attacker, CWE-94, CVSS 10.0.
- [S3] https://owasp.org/API-Security/editions/2023/en/0x11-t10/ - OWASP API Security Top 10 2023, API5:2023 Broken
  Function Level Authorization: the function-level question, and why a role name in the contract is a claim and not a check.
- [I] Estate surface: the OCC back end and its admin tooling, and the yForms and Data Hub components named in the two
  records (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
