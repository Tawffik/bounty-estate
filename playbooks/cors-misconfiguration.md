---
name: cors-misconfiguration
description: Use when a response carries Access-Control-Allow-Origin and you are deciding whether it lets another site read this one - the test is a foreign origin, with credentials, reading a body the visitor's session authorised.
triggers: [cors, access-control-allow-origin, allow-credentials, origin reflection, preflight, cross-origin read, wildcard]
class: [axis gap: client-side]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/api-contract-first.md, playbooks/cache-per-user.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md, playbooks/recon-js-and-params.md]
---

# cors-misconfiguration

The OCC back end and the storefront both answer cross-origin traffic, because the storefront calls the API from the
browser [I, `programmes/superdrug/SYSTEM-MAP.md` section 1]. That makes a permissive CORS header the normal state of the
estate and the test has to separate the header the storefront needs from the header that lets an attacker's page read the
same body. The difference is two things together: a reflected origin, and `Access-Control-Allow-Credentials: true`.

## WHEN TO USE

- A response carries `Access-Control-Allow-Origin`, `Access-Control-Allow-Credentials`, `Access-Control-Allow-Headers` or
  `Access-Control-Expose-Headers`.
- `Access-Control-Allow-Origin` equals the `Origin` you sent rather than a fixed host or `*`.
- The endpoint answers with a body that is per-user: a profile, an order, a payment method, a token, an admin config.
- A preflight (`OPTIONS`) answers 200 or 204 with a broad `Allow-Methods` and a reflected origin.
- A `null` origin is accepted, which is what a sandboxed iframe and a `file://` page send.

## THE PRIMITIVE

CORS is a browser permission, and the server grants it by naming the caller. Two grants are safe and one is not: a fixed
allowlist host is safe; `*` without credentials is a public grant, and it cannot read a credentialed response because the
browser refuses to send credentials with a wildcard; a reflected origin with credentials is the dangerous one, because it
turns "any site" into "any site, with the visitor's cookies". The header pair is the whole class:
`Access-Control-Allow-Origin: <anything the caller sends>` plus `Access-Control-Allow-Credentials: true`.

There is a second half that lanes skip: the grant only pays if the body is worth reading. A reflected origin on a public
catalogue response is a misconfiguration with no impact. The finding needs a per-user body that the victim's session
authorises, and the artifact has to name it.

## THE REAL CASE

**CVE-2024-29026, Owncast 0.1.2, GHSL-2023-261**: the CORS handler for the admin functions reflects the `Origin` header
and sets `Access-Control-Allow-Credentials: true`, so an attacker's page can make an authenticated cross-origin request and
read privileged information. The published advisory shows the exact pair in the code, then the working exploit: a page with
`xhr.withCredentials = true` against the admin server config endpoint, alerting the response body, which leaks the admin
password. Reported by Kevin Stubbings (GitHub Security Lab), patched to allow only localhost. Read at
https://securitylab.github.com/advisories/GHSL-2023-261_Owncast/ and the CVE record for CVE-2024-29026

The case is useful because it names the impact chain rather than the header: reflected origin plus credentials plus an
endpoint that returns a secret equals account takeover. That chain is what THE TEST walks, and it is why step 4 of the
test is a read of a body that matters and not a read of any body.

## THE TEST

1. Find the endpoints that answer with CORS headers at all, using the API inventory from
   `playbooks/api-contract-first.md`. Record the header set per endpoint in one table.
2. Send a request with `Origin: https://zqx7.example` (a domain you control, not a lookalike of the target) and record the
   `Access-Control-Allow-Origin` that comes back. Three outcomes: no header (closed), the fixed target host (allowlist),
   your origin echoed (reflection, and the class is live).
3. On the reflected endpoints, check `Access-Control-Allow-Credentials` and the preflight: `OPTIONS` with
   `Origin: https://zqx7.example`, `Access-Control-Request-Method: GET`, `Access-Control-Request-Headers: authorization`.
   The preflight is where an allowlist that only applies to `GET` usually falls over.
4. The read arm: from a page on `https://zqx7.example` in a browser logged into the target, fetch the reflected endpoint
   with `credentials: 'include'` and read the body. The artifact is the body, with the endpoint named and the field that
   makes it sensitive marked. A reflected origin that returns an empty body, or a body identical to the anonymous one, is
   not a finding and step 4 is where that is decided.
5. `null` origin arm: the same request with `Origin: null`. Acceptance of `null` is a finding on its own when the body is
   per-user, because a sandboxed iframe on any site can send it.
6. Subdomain and suffix arms only if the allowlist is a pattern: `https://zqx7.superdrug.example` if the check is a
   suffix, `https://superdrug.example.zqx7.example` if it is a prefix, and `https://zqx7.example` for a regex that is not
   anchored. One request each, and the outcome recorded as the pattern it reveals.
7. Stop at one endpoint whose body you read from the foreign origin, on your own account.

**Artifact the attempt carries.** The header set per endpoint, the reflected origin with the credentials header, the
preflight, and the foreign-origin read of a per-user body, with the field that makes it sensitive named.

**Stop condition.** One body, from one endpoint, on an account you own. Do not read another user's data, do not use the
leaked secret (a password, a token, a key) to authenticate anywhere, and do not leave the harness page up. Where the body
contains a credential, the artifact records its presence and one masked character, never the value.

## THE CONTROL

- **A fixed-origin endpoint on the same host.** The allowlisted endpoint answers your foreign origin with no
  `Access-Control-Allow-Origin` at all, which proves the browser would block it and that the difference is the check.
- **The same request without credentials.** A wildcard or reflected grant that returns the anonymous body, with the
  credentialed read returning more, is the pair that shows the session is what the grant exposes.
- **An endpoint that answers `*` without credentials.** It is the estate's normal state and it is safe, which is why it is
  in this file as a control and not as a finding.

## FALSE POSITIVES

- **`Access-Control-Allow-Origin: *` with no credentials.** Public by design, and the browser will not attach cookies to
  it.
- **A reflected origin on an endpoint that returns nothing the caller did not already have.** The header is a smell; the
  body decides.
- **A reflected origin where `Access-Control-Allow-Credentials` is absent.** The browser will not send cookies, so a
  foreign page reads the anonymous body only.
- **A preflight that answers 200 with `Allow-Methods: GET` only.** The write is blocked even though the header looks broad.
- **A CORS header on a response to a request that had no `Origin`**, which is a server default and not a grant.
- **A `Vary: Origin` missing** reported as the vulnerability. That is a cache risk, and it belongs to
  `playbooks/cache-per-user.md` with the cache arm run.

## WHAT IT PAYS

A per-user body read from an attacker's origin is a data breach with the victim's own session behind it: profile and
address data, order history, tokens, and in the Owncast case the admin password, which is account takeover. Programmes
score it by the body, so the artifact names the field. A reflected origin with no credentialed read is a low or a note,
and filing it as high is how a lane loses the report's credibility.

## BENCHMARK

Accepted:

- The endpoint, the reflected origin, the credentials header, and the foreign-origin read of a per-user body.
- The preflight result, since it decides whether a browser can make the request at all.
- The pattern arm where the allowlist is a prefix, suffix or regex, stated as the pattern it reveals.
- `null` origin acceptance, stated with the frame consequence.
- Any credential in the body recorded as present and masked, never quoted.

Rejected:

- A reflected origin with no credentialed read.
- `Access-Control-Allow-Origin: *` reported as a vulnerability.
- A header set copied from a response with no request that read anything.
- A missing `Vary: Origin` filed as CORS.
- A finding on an endpoint whose body is identical to the anonymous response.

## SOURCES

- [S1] https://securitylab.github.com/advisories/GHSL-2023-261_Owncast/ - GHSL-2023-261, CVE-2024-29026, the case this
  file is modelled on: reflected origin plus credentials plus an admin config endpoint, with the working exploit in the
  advisory.
- [S2] https://github.com/gofiber/fiber/security/advisories/GHSA-fmg4-x8pw-hjhg - the framework-side version of the same
  defect: a middleware that permits wildcard with credentials, CWE-346 and CWE-942.
- [S3] https://portswigger.net/web-security/cors - the origin-reflection, `null`, and pattern arms in steps 2, 5 and 6.
- [I] Candidate surfaces: the OCC back end and the storefront's browser calls into it
  (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
