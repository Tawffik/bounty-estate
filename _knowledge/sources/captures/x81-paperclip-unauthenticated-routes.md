fetched 2026-12-09 01:12  by the knowledge lane from https://github.com/paperclipai/paperclip/security/advisories/GHSA-xfqj-r5qw-8g4j

Unauthenticated Access to Multiple API Endpoints in Authenticated Mode · Advisory · paperclipai/paperclip · GitHub — github.com (2026-04-16)
https://github.com/paperclipai/paperclip/security/advisories/GHSA-xfqj-r5qw-8g4j

Unauthenticated Access to Multiple API Endpoints in Authenticated Mode · Advisory · paperclipai/paperclip · GitHub

# Unauthenticated Access to Multiple API Endpoints in Authenticated Mode 

 High 

cryppadotta published GHSA-xfqj-r5qw-8g4j

Apr 16, 2026

 No package listed 

## Affected versions

<0.3.1

## Patched versions

2026.416.0

## Summary

Several API endpoints in `authenticated` mode have no authentication at all. They respond to completely unauthenticated requests with sensitive data or allow state-changing operations. No account, no session, no API key needed.

Verified against the latest version.

Discord: sagi03581

## Steps to Reproduce

### 1. Unauthenticated issue data access

`GET /api/heartbeat-runs/:runId/issues` returns issue data for a heartbeat run with zero authentication. Every other endpoint in `server/src/routes/activity.ts` calls `assertCompanyAccess`, but this one was missed.

```
curl -s http://<target>:3100/api/heartbeat-runs/00000000-0000-0000-0000-000000000001/issues
# -> []  (HTTP 200, not 401 or 403)
```

If an attacker obtains a valid run UUID (from logs, error messages, shared URLs, or by probing), they can read issue data without any credentials.

### 2. Unauthenticated CLI auth challenge creation

`POST /api/cli-auth/challenges` creates a CLI authentication challenge with no actor check at all. The handler at `server/src/routes/access.ts:1638-1659` skips any auth verification.

```
curl -s -X POST -H "Content-Type: application/json" \
  -d '{"command":"test"}' \
  http://<target>:3100/api/cli-auth/challenges
# returns challenge ID, token, and a pre-generated board API key
```

The response includes a `boardApiToken` that becomes active once the challenge is approved. Combined with open registration (separate report), this enables persistent API key generation.

### 3. Unauthenticated agent instruction / system prompt leakage

These endpoints in `server/src/routes/access.ts` require no authentication:

```
curl -s http://<target>:3100/api/skills/index
# returns all available skill endpoints

curl -s http://<target>:3100/api/skills/paperclip
# returns the FULL agent heartbeat procedure including:
#   - every API endpoint and its parameters
#   - authentication mechanism (env var names, header formats)
#   - the complete agent coordination protocol
#   - the agent creation/hiring workflow

curl -s http://<target>:3100/api/skills/paperclip-create-agent
# returns the full agent creation workflow with adapter configs
```

This hands an attacker a complete map of the internal API without authenticating. It also leaks how agents authenticate, how heartbeats work, and what adapter configurations are available.

### 4. Unauthenticated deployment configuration disclosure

`GET /api/health` returns deployment mode, exposure setting, auth status, bootstrap status, version, and feature flags.

```
curl -s http://<target>:3100/api/health
# {
#   "deploymentMode": "authenticated",
#   "deploymentExposure": "public",
#   "authReady": true,
#   "bootstrapStatus": "ready",
#   "version": "2026.403.0",
#   ...
# }
```

Tells an attacker exactly how the instance is configured, whether registration is available, and what version is running.

## Impact

- Data exposure: heartbeat run issues accessible without credentials. Agent instructions and full API structure exposed to anyone.
- Reconnaissance: an attacker can fingerprint the deployment (mode, version, features) and map the entire internal API before attempting anything else.
- Auth bypass stepping stone: unauthenticated CLI challenge creation is a building block for the full RCE chain (reported separately).

## Suggested Fixes

1. Add authentication to heartbeat run issues in `server/src/routes/activity.ts`:

- `GET /api/heartbeat-runs/:runId/issues` -- add `assertCompanyAccess` like every other endpoint in the same file
2. Add authentication to CLI challenge creation in `server/src/routes/access.ts`:

- `POST /api/cli-auth/challenges` -- add `assertBoard` at minimum
3. Add authentication to skill endpoints in `server/src/routes/access.ts`:

- `GET /api/skills/available`
- `GET /api/skills/index`
- `GET /api/skills/:skillName`
4. Reduce health endpoint information -- consider removing `deploymentMode`, `deploymentExposure`, and `version` from the unauthenticated response, or gating the full response behind `assertBoard`
5. Consider a global auth rejection middleware for all `/api/*` routes in `authenticated` mode. Currently unauthenticated requests get `actor: { type: "none" }` and pass through to `next()`, relying on each route handler to check individually. A missing check means an open endpoint. Rejecting `type: "none"` at the middleware level for all routes except an explicit public allowlist (health, sign-in, sign-up, webhooks) would prevent this class of bug entirely.

## Contact

Discord: sagi03581

Happy to help verify fixes or provide additional details.

### Severity

 High 

 This score calculates overall vulnerability severity from 0 to 10 and is based on the Common Vulnerability Scoring System (CVSS). 

#### CVSS v3 base metrics

 Attack vector 

Network

 Attack complexity 

Low

 Privileges required 

 User interaction 

 Scope 

Unchanged

 Confidentiality 

High

 Integrity 

 Attack vector: More severe the more the remote (logically and physically) an attacker can be in order to exploit the vulnerability. 

 Attack complexity: More severe for the least complex attacks. 

 Privileges required: More severe if no privileges are required. 

 User interaction: More severe when no user interaction is required. 

 Scope: More severe when a scope change occurs, e.g. one vulnerable component impacts resources in components beyond its security scope. 

 Confidentiality: More severe when loss of data confidentiality is highest, measuring the level of data access available to an unauthorized user. 

 Integrity: More severe when loss of data integrity is the highest, measuring the consequence of data modification possible by an unauthorized user. 

 Availability: More severe when the loss of impacted component availability is highest. 

CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:L

### CVE ID

### Weaknesses

 Weakness CWE-306 

#### Missing Authentication for Critical Functionality

 The product does not perform any authentication for functionality that requires a provable user identity or consumes a significant amount of resources. Learn more on MITRE.

### Credits

- ![@sagilayani](https://avatars.githubusercontent.com/u/18100317?s=40&v=4) sagilayani Reporter

[2] When the Whole Data API Forgot to Ask Who You Were - Sbeve Blog — blog.saleheddinetouil.tech (2026-02-25)
https://blog.saleheddinetouil.tech/posts/bugbounty-missing-auth-middleware-jsonapi-role-enumeration/

When the Whole Data API Forgot to Ask Who You Were - Sbeve Blog

There’s a specific flavor of missing-authentication bug that’s more interesting than “someone forgot a login check on one endpoint.” It’s the one where the application clearly knows how to authenticate, proves it on a couple of routes, and then serves its entire data layer to anonymous callers anyway. That gap tells you the auth wasn’t forgotten so much as never wired into the layer that mattered. On a public-sector platform built from a stack of small services behind a JSON

 dispatcher, that’s exactly what I found, and a leftover development artifact explained how it got that way.

## The endpoints that did check, and the ones that didn’t#

I always start a missing-auth hunt by mapping which routes enforce something, because the contrast is where the story is. Two routes on this platform behaved correctly. The file endpoint answered a `403` to an anonymous request, and the current-session endpoint answered with an `invalid session` error rather than data. So the stack has working authentication logic, and it’s applied in at least two places. Good. That means any endpoint that doesn’t enforce it is an omission, not a design where nothing is protected.

Then I asked the data endpoints for data, with no cookie, no token, no header:

```
GET /accounts?page[size]=3 HTTP/1.1
Host: <target>
Accept: application/vnd.api+json

-> 200 OK
{ "data": [ { "type": "accounts", "attributes": { "roles": [ ... ] } } ],
  "meta": { "count": <thousands> } }
```

A `200`, real records, and a `meta.count` in the thousands telling me exactly how many more there are. The same held across the standard JSON

 resource names: the accounts, the linked user profiles carrying first and last names, the contact records carrying email addresses and phone numbers, the physical addresses, the organizational bodies. Every data-reading endpoint on the dispatcher was open. The authentication the file and session routes demonstrated simply wasn’t present on the layer that serves the actual records.

## Following the links into a full PII graph#

JSON

 is relationship-driven, and that’s what turns a list of account ids into something worse. Each account exposes a link to its linked user, and that user links onward to an organization, which links to contact info and to an address. So the anonymous reads compose into a chain: start at an account id, walk to the person’s name, walk to their organization, walk to email, phone, and a street address. Nothing along that path asked me to authenticate. A single opaque id at the top unspools into a complete profile at the bottom, and the pagination counts told me the same walk worked for the entire population, not a lucky handful.

The accounts also carried their full role assignments in plain sight, which is its own problem distinct from the raw PII. Role enumeration hands an attacker a targeting list: the accounts holding oversight, personnel, or administrative roles stand out immediately, and those are precisely the identities worth aiming social engineering or credential attacks at. Exposing who holds power in a system is often more useful to an attacker than exposing an ordinary user’s data, because it tells them where to push.

## The dev login provider that shouldn’t have been there#

The detail that turned this from “an endpoint is exposed” into “understand why the whole layer is exposed” was hiding in the account records themselves. Every account named the same authentication provider, and it pointed at a mock login service, the throwaway component these stacks use in local development to fake a logged-in user without standing up the real identity integration. Its entire job is to skip authentication so developers don’t have to log in while building.

Finding it referenced by every production account means production was seeded from, or is still running against, a development authentication setup. That single artifact explains the shape of the whole finding. The real identity layer, the one that would enforce authentication and scope each user to their own organization’s data, was never the thing standing guard here. A stand-in built to have no teeth was, which is consistent with a data layer that checks nobody. The mock provider and the wide-open dispatcher are the same story told twice.

## One middleware, applied to the layer that serves data#

The fix is a single missing piece placed correctly: authentication middleware on the JSON

 dispatcher, so a valid session is required for the data endpoints the same way it already is for files and sessions, and authorization on top so a caller only sees the records belonging to their own organization rather than everyone’s. The mock login provider has to come out of production entirely and be replaced by the real identity integration, with a pipeline check so a development auth stand-in can never ship to a live environment again. Because these platforms share one architecture across many deployments, the same missing-middleware pattern is worth auditing everywhere the stack runs, since a systemic gap tends to be exactly that, systemic. Everything I pulled came from plain unauthenticated GETs, and I redacted the personal data out of the evidence rather than collecting it; the finding is that the front door to the data layer was never locked, and a leftover dev key in every account explained who left it open.

Author Saleh Eddine Touil

Published at 2026-02-25

[3] Excessive Data Exposure · Advisory · dfir-iris/iris-web · GitHub — github.com (2026-05-28)
https://github.com/dfir-iris/iris-web/security/advisories/GHSA-g588-5gmf-p5cx

Excessive Data Exposure · Advisory · dfir-iris/iris-web · GitHub

# Excessive Data Exposure 

 Moderate 

whikernel published GHSA-g588-5gmf-p5cx

May 28, 2026

## Affected versions

<= 2.4.27

## Patched versions

2.4.28

# IRIS Excessive Data Exposure

## Vulnerability Overview

The IRIS web application return sensitive data to the user which are not required for the client’s operation.

- Identifier : SBA-ADV-20260126-04
- Type of Vulnerability : Excessive Data Exposure
- Software/Product Name : IRIS
- Vendor : DFIR-IRIS
- Affected Versions : <= 2.4.27
- Fixed in Version : v2.4.28
- CVE ID : CVE-2026-42539
- CVSS Vector : CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N
- CVSS Base Score : 6.5 (Medium)

## Vendor Description

> IRIS is a collaborative digital platform designed for incident response analysts to share complex investigations at a technical level. It can be installed on a dedicated server or as a portable application for roaming investigations where internet access might not be available.

Source: https://docs.dfir-iris.org/2.4.24/

## Impact

The following data points are returned by the application without necessity:

- Password hashes
- Multi Factor Authentication (MFA) secrets
- Local storage paths on the server

## Vulnerability Description

When accessing certain objects from the API, the response contains more fields than necessary for the application. Among these additional fields, there are sensitive ones that might be misused by an attacker. This might severely increase the impact of other vulnerabilities, such as access control issues.

## Proof of Concept

### User Details

If an administrator updates information about an account, several sensitive data which is not required for the application’s operations are returned by the server:

- The hash of the user’s password
- The Multi Factor Authentication (MFA) secret configured for the user

```
POST /manage/users/update/2?cid=1 HTTP/1.1
Host: myiris.local
Cookie: session=.eJwt[...]
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0
Accept: application/json, text/javascript, */*; q=0.01
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate, br
Content-Type: application/json;charset=UTF-8
X-Requested-With: XMLHttpRequest
Content-Length: 233
Origin: https://myiris.local
Referer: https://myiris.local/manage/access-control?cid=1
Sec-Fetch-Dest: empty
Sec-Fetch-Mode: cors
Sec-Fetch-Site: same-origin
Priority: u=0
Te: trailers
Connection: keep-alive

{"csrf_token":"IjgyNDllMDhhZjJhMWYwZmVkMmFkYTdjNzU0ODZlNDM1Y2JlZGY1YTYi.aWTS9Q.NpxZMD7Mi_3VtCQ8TTjBDG9mvvo","user_name":"Pen Tester I","user_login":"pt1","user_email":"pt1@sba.zone","uuid":   "00000000-0000-48a3-bf5e-88455ce6c207"
}

HTTP/1.1 200 OK
Server: nginx
Date: Mon, 26 Jan 2026 11:02:00 GMT
Content-Type: application/json
Content-Length: 524
Connection: keep-alive
Vary: Cookie
Content-Security-Policy: default-src 'self' https://analytics.dfir-iris.org; script-src 'self' 'unsafe-inline' https://analytics.dfir-iris.org; style-src 'self' 'unsafe-inline'; img-src 'self' data:;
X-XSS-Protection: 1; mode=block
X-Frame-Options: DENY
X-Content-Type-Options: nosniff
Strict-Transport-Security: max-age=31536000: includeSubDomains
Front-End-Https: on

{"status": "success", "message": "User updated", "data": {"user_name": "Pen Tester I", "user_login": "pt1", "user_email": "pt1@sba.zone", "user_password": "$2b$12$bYeULWZhSC/yg62cO/0tUuB9RjA2UACEWTI6EbPe/HXH2IiIS/aOm", "user_id": 2, "user_is_service_account": false, "id": 2, "uuid": "00000000-0000-48a3-bf5e-88455ce6c207", "active": true, "external_id": null, "in_dark_mode": true, "has_mini_sidebar": false, "has_deletion_confirmation": false, "mfa_secrets": 3VJMGO3K7JYRV5SQUJ2N33UQ5IY4UHVD, "webauthn_credentials": [], "mfa_setup_complete": true}}
```

The same information is returned if a user changes their own password:

```
POST /user/update?cid=1 HTTP/1.1
Host: myiris.local
Cookie: session=.eJwt[...]
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0
Accept: application/json, text/javascript, */*; q=0.01
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate, br
Content-Type: application/json;charset=UTF-8
X-Requested-With: XMLHttpRequest
Content-Length: 139
Origin: https://myiris.local
Referer: https://myiris.local/user/settings?cid=1
Sec-Fetch-Dest: empty
Sec-Fetch-Mode: cors
Sec-Fetch-Site: same-origin
X-Pwnfox-Color: cyan
Priority: u=0
Te: trailers
Connection: keep-alive

{"csrf_token":"ImU0OTZmMjYyYzBjOTg0MmFhMmM1OTQ5YmRiMzZiODdlM2Q0N2JjMDci.aWe5GA.cEJbHuA4NiOkRPLF3NMw3pzyVU4","user_password":"Password123."}

HTTP/1.1 200 OK
Server: nginx
Date: Mon, 26 Jan 2026 15:41:43 GMT
Content-Type: application/json
Content-Length: 588
Connection: keep-alive
Vary: Cookie
Content-Security-Policy: default-src 'self' https://analytics.dfir-iris.org; script-src 'self' 'unsafe-inline' https://analytics.dfir-iris.org; style-src 'self' 'unsafe-inline'; img-src 'self' data:;
X-XSS-Protection: 1; mode=block
X-Frame-Options: DENY
X-Content-Type-Options: nosniff
Strict-Transport-Security: max-age=31536000: includeSubDomains
Front-End-Https: on

{"status": "success", "message": "User updated", "data": {"user_name": "Pen Tester I", "user_login": "pt1", "user_email": "pt1@sba.zone", "user_password": "$2b$12$JlEi/KilzrYHP42PDte83.vL/soWPs3ktooy/eYbTCQ2iNM6H580K", "user_id": 2, "user_primary_organisation_id": 1, "user_is_service_account": false, "id": 2, "uuid": "00000000-0000-48a3-bf5e-88455ce6c207", "active": true, "external_id": null, "in_dark_mode": true, "has_mini_sidebar": false, "has_deletion_confirmation": false, "mfa_secrets": "3VJMGO3K7JYRV5SQUJ2N33UQ5IY4UHVD", "webauthn_credentials": [], "mfa_setup_complete": true}}
```

### Datastore

If a file gets uploaded to the Datastore, the full path where it is stored on the server gets sent to the client. This information can help to facilitate an attack and is never used by the client.

```
POST /datastore/file/update/1?cid=1 HTTP/1.1
Host: myiris.local
Cookie: session=.eJwt[...]
User-Agent: Mozilla/5.0 (X11; Linux x86_64; rv:140.0) Gecko/20100101 Firefox/140.0
Accept: application/json, text/javascript, */*; q=0.01
Accept-Language: en-US,en;q=0.5
Accept-Encoding: gzip, deflate, br
X-Requested-With: XMLHttpRequest
Content-Type: multipart/form-data; boundary=----geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Length: 886
Origin: https://myiris.local
Referer: https://myiris.local/case?cid=1
Sec-Fetch-Dest: empty
Sec-Fetch-Mode: cors
Sec-Fetch-Site: same-origin
Priority: u=0
Te: trailers
Connection: keep-alive

------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Disposition: form-data; name="csrf_token"

ImRmMTMzZTczYzAwZDRjMDk5ZjhiZWQ3MDViYTk0YmE4MDdiZDZjOTAi.aWjqnQ.TSlFufL8ddu9Yv4p6rgbo1dWn90
------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Disposition: form-data; name="file_original_name"

xss.svg
------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Disposition: form-data; name="file_description"

<script>alert(19)</script>
------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Disposition: form-data; name="file_tags"

------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Disposition: form-data; name="file_is_evidence"

y
------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a
Content-Disposition: form-data; name="file_content"

undefined
------geckoformboundaryd21c3536d53c9c4ccda05f864fdff09a--

HTTP/1.1 200 OK
Server: nginx
Date: Thu, 22 Jan 2026 13:25:08 GMT
Content-Type: application/json
Content-Length: 812
Connection: keep-alive
Vary: Cookie
Content-Security-Policy: default-src 'self' https://analytics.dfir-iris.org; script-src 'self' 'unsafe-inline' https://analytics.dfir-iris.org; style-src 'self' 'unsafe-inline'; img-src 'self' data:;
X-XSS-Protection: 1; mode=block
X-Frame-Options: DENY
X-Content-Type-Options: nosniff
Strict-Transport-Security: max-age=31536000: includeSubDomains
Front-End-Https: on

{"status": "success", "message": "File updated in datastore", "data": {"file_original_name": "xss.svg", "file_description": "<script>alert(19)</script>", "file_id": 1, "file_uuid": "c162ea6b-4133-4dc6-b648-f467e0cfa08e", "file_local_name": "/home/iris/server_data/datastore/Regulars/case-1/dsf-c162ea6b-4133-4dc6-b648-f467e0cfa08e.zip", "file_date_added": "2026-01-22T13:17:42.118517", "file_tags": "", "file_size": 379, "file_is_ioc": false, "file_is_evidence": true, "file_password": "1234", "file_parent_id": 2, "file_sha256": "206D7864487C8B35155BD20657738F38985785182FA6204392495EF5CDD2B19C", "added_by_user_id": 3, "modification_history": {"1768483062.118545": {"user": "pt2", "user_id": 3, "action": "created"}, "1768483508.544956": {"user": "pt2", "user_id": 3, "action": "updated"}}, "file_case_id": 1}}
```

## Recommended Countermeasures

We recommend updating to IRIS version 2.4.28 or later.

We strongly recommend taking an allowlist approach when it comes to serializing object properties for API responses. Do not approach the vulnerability by blocklisting sensitive and unnecessary fields, as this is very error prone. Sensitive fields added to entities later on might be forgotten to put on the blocklist.

Another approach would be the usage of Data Transfer Objects (DTOs). Those are classes which only hold those attributes that are required in the context at hand.

## Timeline

- `2026-01-26` Identified the vulnerability in version 2.4.26
- `2026-01-30` Initial vendor contact via e-mail
- `2026-02-27` Second vendor contact via e-mail
- `2026-03-30` Report on GitHub due to a missing response from the vendor
- `2026-04-27` Version containing fix (v2.4.28) tagged by vendor
- `2026-04-28` CVE assigned by vendor
- `2026-05-04` Confirm fix for v2.4.28
- `2026-05-19` Public disclosure on https://github.com/sbaresearch/advisories

## References

- OWASP API Security Top 10. API3:2023 Broken Object Property Level Authorization: https://owasp.org/API-Security/editions/2023/en/0xa3-broken-object-property-level-authorization/
- Baeldung. The DTO Pattern (Data Transfer Object): https://www.baeldung.com/java-dto-pattern
- Common Weakness Enumeration. CWE-201 Insertion of Sensitive Information Into Sent Data: https://cwe.mitre.org/data/definitions/201.html

## Credits

- Michael Koppmann (SBA Research)
- Mathias Tausig (SBA Research)

The discovery of this vulnerability was made possible through support from CYSSDE and the European Union.

![image](https://private-user-images.githubusercontent.com/1511226/582561386-505bd2ab-9eba-47b0-8b87-ccd5ff5b83e8.png?jwt=[redacted-jwt: HS256, header {"typ":"JWT","alg":"HS256"}, claims iss=github.com aud=raw.githubusercontent.com key path nbf exp, payload 627 chars, signature 43 chars removed])

### Severity

 Moderate 

 This score calculates overall vulnerability severity from 0 to 10 and is based on the Common Vulnerability Scoring System (CVSS). 

#### CVSS v3 base metrics

 Attack vector 

Network

 Attack complexity 

 User interaction 

 Confidentiality 

 Attack vector: More severe the more the remote (logically and physically) an attacker can be in order to exploit the vulnerability. 

 Attack complexity: More severe for the least complex attacks. 

 Privileges required: More severe if no privileges are required. 

 User interaction: More severe when no user interaction is required. 

 Scope: More severe when a scope change occurs, e.g. one vulnerable component impacts resources in components beyond its security scope. 

 Confidentiality: More severe when loss of data confidentiality is highest, measuring the level of data access available to an unauthorized user. 

 Integrity: More severe when loss of data integrity is the highest, measuring the consequence of data modification possible by an unauthorized user. 

 Availability: More severe when the loss of impacted component availability is highest. 

CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N

### Weaknesses

 Weakness CWE-201 

#### Insertion of Sensitive Information Into Sent Data

 The code transmits data to another actor, but a portion of the data includes sensitive information that should not be accessible to that actor. Learn more on MITRE.

### Credits

- ![@mtausig](https://avatars.githubusercontent.com/u/1511226?s=40&v=4) mtausig Reporter 
- ![@mkoppmann](https://avatars.githubusercontent.com/u/21209717?s=40&v=4) mkoppmann Reporter

[4] Exposure of hashed user passwords via REST API · Advisory · nautobot/nautobot · GitHub — github.com (2023-10-24)
https://github.com/nautobot/nautobot/security/advisories/GHSA-r2hw-74xv-4gqp

Exposure of hashed user passwords via REST API · Advisory · nautobot/nautobot · GitHub

# Exposure of hashed user passwords via REST API 

 High 

glennmatthews published GHSA-r2hw-74xv-4gqp

Oct 24, 2023

## Package

 nautobot (pip) 

## Affected versions

2.0.0, 2.0.1, 2.0.2

## Patched versions

2.0.3

## Description

### Impact

In Nautobot 2.0.x, certain REST API endpoints, in combination with the `?depth= ` query parameter, can expose hashed user passwords as stored in the database to any authenticated user with access to these endpoints.

> The passwords are not exposed in plaintext.

> Nautobot 1.x is not affected by this vulnerability.

Example:

```
GET /api/users/permissions/?depth=1

HTTP 200 OK
API-Version: 2.0
Allow: GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS
Content-Type: application/json
Vary: Accept

```

```
{
    "count": 1,
    "next": null,
    "previous": null,
    "results": [
        {
            "id": "28ea85e4-5039-4389-94f1-9a3e1c787149",
            "object_type": "users.objectpermission",
            "display": "Run Job",
            "url": "http://localhost:8080/api/users/permissions/28ea85e4-5039-4389-94f1-9a3e1c787149/",
            "natural_slug": "run-job_28ea",
            "object_types": [
                "extras.job"
            ],
            "name": "Run Job",
            "description": "",
            "enabled": true,
            "actions": [
                "run",
                "view"
            ],
            "constraints": null,
            "groups": [
                {
                    "id": 1,
                    "object_type": "auth.group",
                    "display": "A Group",
                    "url": "http://localhost:8080/api/users/groups/1/",
                    "natural_slug": "a-group_1",
                    "name": "A Group"
                }
            ],
            "users": [
                {
                    "id": "e73288e2-1326-4bfb-8fea-041290dd7473",
                    "object_type": "users.user",
                    "display": "admin",
                    "url": "http://localhost:8080/api/users/users/e73288e2-1326-4bfb-8fea-041290dd7473/",
                    "natural_slug": "admin_e732",
                    "password": "pbkdf2_sha256$260000$jQb7hA48HYJ0MLWQgOZiBl$b72+gz6SpZiRpxceRQfT5Zv/aUac0eJ4NdBTZ8ECOow=",
                    "last_login": "2023-10-18T14:19:08.780857Z",
                    "is_superuser": true,
                    "username": "admin",
                    "first_name": "",
                    "last_name": "",
                    "email": "",
                    "is_staff": true,
                    "is_active": true,
                    "date_joined": "2023-10-18T14:18:55.854023Z",
                    "config_data": {}
                }
            ]
        }
    ]
}
```

> Note the "password" field present in the nested `"users"` data.

This information is not exposed during direct access to the `/api/users/users/` endpoint, but can be exposed through any endpoint which contains a nested reference to User object(s) when an appropriate `?depth= ` query parameter is specified. Known impacted endpoints include:

- `/api/dcim/rack-reservations/?depth=1`(or any greater `depth` value)
- `/api/extras/job-results/?depth=1` (or any greater `depth` value)
- `/api/extras/notes/?depth=1` (or any greater `depth` value)
- `/api/extras/object-changes/?depth=1` (or any greater `depth` value)
- `/api/extras/scheduled-jobs/?depth=1` (or any greater `depth` value)
- `/api/users/permissions/?depth=1` (or any greater `depth` value)

but this is not necessarily an exhaustive list.

> Plugin REST API endpoints for any models with a foreign key to the User model may also be impacted by this issue.

> The patch identified below mitigates the issue for both Nautobot core REST APIs and plugin REST APIs; no code change in plugins is required to address this issue.

### Patches

Refer to #4692 for the patch that resolved this issue.

### Workarounds

Upgrading to v2.0.3 or later, or applying the above patch, is the preferred workaround for this issue; while it could also be partially mitigated by updating permissions to deny user access to the above list of impacted REST API endpoints, that is not recommended as other endpoints may also expose this issue until patched.

### References

#4692

### Severity

 High 

 7.7 

 This score calculates overall vulnerability severity from 0 to 10 and is based on the Common Vulnerability Scoring System (CVSS). 

#### CVSS v3 base metrics

 Attack vector 

Network

 Attack complexity 

Low

 Privileges required 

Low

 User interaction 

 Scope 

 Confidentiality 

High

 Integrity 

 Attack vector: More severe the more the remote (logically and physically) an attacker can be in order to exploit the vulnerability. 

 Attack complexity: More severe for the least complex attacks. 

 Privileges required: More severe if no privileges are required. 

 User interaction: More severe when no user interaction is required. 

 Scope: More severe when a scope change occurs, e.g. one vulnerable component impacts resources in components beyond its security scope. 

 Confidentiality: More severe when loss of data confidentiality is highest, measuring the level of data access available to an unauthorized user. 

 Integrity: More severe when loss of data integrity is the highest, measuring the consequence of data modification possible by an unauthorized user. 

 Availability: More severe when the loss of impacted component availability is highest. 

CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:C/C:H/I:N/A:N

### Weaknesses

 Weakness CWE-359 

#### Exposure of Private Personal Information to an Unauthorized Actor

 The product does not properly prevent a person's private, personal information from being accessed by actors who either (1) are not explicitly authorized to access the information or (2) do not have the implicit consent of the person about whom the information is collected. Learn more on MITRE.

[5] The /reports/:id.json endpoint discloses potentially sensitive (HackerOne) — bugbounty.wiki (2025-04-01)
https://bugbounty.wiki/r/security-the-reports-id-json-endpoint-discloses-potentially-sensitive-user-attr

The /reports/:id.json endpoint discloses potentially sensitive (HackerOne)

# The /reports/:id.json endpoint discloses potentially sensitive user attributes when reporter summary is present

The JSON endpoint for disclosed reports exposed sensitive reporter account details, including email, phone number, backup codes, and an internal token. An attacker could retrieve these attributes for any reporter whose report was disclosed.

 HA ![](https://bugbounty.wiki/logos/hackerone.com.webp) Originally disclosed on HackerOne · 1 Apr 2025 

- Triaged in 2 days
- Fixed in 2 days
- Paid in 2 days
- Disclosed after 41 days

> Hi The.json endpoint of any disclosed report is leaking reporter's email, OTP backup codes, reporter's phone number, "graphql_secret_token", tshirt size all the reporter account's internal details etc. I was checking Hackerone's disclosed report ██████████ and suddenly during check found .json point is leaking too much…
> 
> avinash_, on HackerOne

Read the original

The original is short, so this covers everything it reports, then explains this kind of bug in general: how it works, how to test for it and how it is fixed. The general sections are about the bug class, not this target. Written with AI and checked against the original; the original is the record. 4 min read.

## What the report shows

The target is HackerOne's public report pages on `hackerone.com`. Disclosed reports can be fetched in a machine-readable form by appending `.json` to the report path. The researcher found that this JSON representation returns far more than the rendered report page: it includes attributes belonging to the reporter's account rather than to the report itself.

The request that returns the data is a plain GET against the JSON variant of a report:

HTTP

```http
 GET /reports/█████.json HTTP/2
Host: hackerone.com

```

According to the report, the response leaks the reporter's email address, OTP backup codes, phone number, a `graphql_secret_token`, T-shirt size and other internal account details. The researcher describes browsing a disclosed report, noticing the `.json` endpoint, and finding that it exposed the reporter's data, then reporting it immediately.

The report is short and stops after the proof of concept. It does not include the response body, the exact fields beyond those named, or any remediation detail. The platform records the outcome as critical severity, CVSS 9.2, an information disclosure weakness, and a bounty of 25,000 USD, disclosed on 1 April 2025.

## Impact

The report's stated impact is that a reporter's private HackerOne account data is disclosed. The endpoint is reachable for disclosed reports, and the request returned the reporter's account attributes. The items named include OTP backup codes and a `graphql_secret_token`, alongside email, phone number and T-shirt size. Email address and phone number are among the leaked attributes. The report's stated impact is disclosure of the reporter's private HackerOne account data.

## How this kind of bug works

Many web applications expose the same resource in several formats: an HTML page for people and a JSON, XML or API representation for clients. Each format is often implemented by a different controller, serialiser or query, and the alternative format is frequently written once and then forgotten. When the JSON path loads the full database record, including joined relations, and serialises it without an explicit allow-list, every column on the related record becomes reachable. This is mass assignment in reverse: over-serialisation.

It also tends to be invisible in the UI, which is why it survives review. Defences are structural: serialise through explicit view models or DTOs that name each field, never return ORM entities directly, keep secrets such as TOTP seeds and API tokens in a separate table that is not reachable from user-facing serialisers, and add automated tests that assert the exact key set of public responses.

## How to test for it

1. Find resources that are intentionally public: disclosed reports, public profiles, published posts, shared documents. Note the canonical URL.
2. Try format suffixes and content negotiation on the same path: append `.json`, `.xml`, `.csv`, or send an `Accept: application/json` header, and compare the result with the HTML page.
3. Compare key sets, not just values. A positive result is any key that is not rendered on the public page and that belongs to a related object, such as an owner, author or reporter.
4. Look specifically for fields that should never leave the server: authentication seeds, backup codes, API or GraphQL tokens, internal identifiers, email and phone fields, and free-text internal notes.
5. Check nested objects and arrays, since relations are where over-serialisation usually appears.
6. Confirm the data belongs to another account and is not your own, and use a test account you control where possible so you can prove the leak without touching a stranger's data.

Common false positives: fields that are already public on the profile page, opaque identifiers that reveal nothing, and values that are present but always null or masked. A key that exists but is empty is not a disclosure.

## How it is fixed

Replace implicit serialisation with explicit projections that list the permitted fields for each public representation. Remove secrets such as OTP backup codes and service tokens from any object that can be serialised for a user-facing response, ideally by storing them separately. Apply authorisation and field-level filtering at the serialiser layer so that a new format cannot bypass it. Add regression tests that snapshot the exact keys returned by public endpoints, and audit other format variants of the same resource for the same mistake.

## Hunting notes

This bug class hides wherever a public page has a machine-readable twin: report and issue trackers, profile pages, public gists, shared dashboards, RSS and Atom feeds, sitemap and search endpoints, and mobile API routes that mirror web pages. Recon signals include `.json` links in page source or JavaScript bundles, API hosts referenced by the web front end, and endpoints that accept a format suffix.

The original is short, so this covers everything it reports, then explains this kind of bug in general: how it works, how to test for it and how it is fixed. The general sections are about the bug class, not this target. Written with AI and checked against the original; the original is the record. 6 min read.

## What happened, in plain words

HackerOne is a website where security researchers report bugs to companies. When a company agrees, the report can be made public so anyone can read it. Each public report has its own page, and the address of that page ends in a number, for example `/reports/12345`.

Many websites can show the same page in two forms. One form is the normal page you see in a browser, with headings, text and pictures. The other form is a machine-readable version, usually ending in `.json`, which is a plain block of data meant for programs rather than people. JSON is just a text format for structured data: names (called keys) paired with values, like a labelled list.

The researcher was reading a public HackerOne report and noticed that adding `.json` to the address returned a data version of the same report. That data version contained far more than the public page. It included details about the person who wrote the report, not just the report itself: their email address, their phone number, their OTP backup codes, a `graphql_secret_token`, their T-shirt size, and other internal account details.

OTP backup codes are one-time passwords used as a spare key when you cannot use your phone for two-factor authentication, the second check (usually a code) that protects an account beyond a password. OTP backup codes are spare one-time passwords for two-factor authentication. A token is a secret string that acts like a key to a system; the leaked data included a `graphql_secret_token`.

The request that returned all this was a simple GET, which is the standard browser request for fetching a page:

HTTP

```http
 GET /reports/█████.json HTTP/2
Host: hackerone.com

```

Line by line: `GET` is the method, meaning "give me this resource". `/reports/█████.json` is the path of the report with the `.json` suffix that asks for the data version. `HTTP/2` is the version of the web protocol used for the request. `Host: hackerone.com` tells the server which site the request is for, because one server can host many sites.

The researcher requested the same address with `.json` added and received the extra data. The researcher reported it immediately.

The report itself is short and stops after the proof of concept, the demonstration that the problem is real. It does not show the response body or list the exact fields beyond the ones named. The platform records the outcome as critical severity, a CVSS score of 9.2 (a standard 0 to 10 scale where higher means more serious), an information disclosure weakness, and a bounty of 25,000 USD, disclosed on 1 April 2025.

## In general, how this kind of bug works

This is a common pattern: a website offers the same content in several formats, one for people and one for programs. The human version is carefully built to show only what should be public. The data version is often written separately, sometimes long ago, and then forgotten. If it loads the full database record, including linked records such as the author of a post, and dumps everything without a list of allowed fields, then every stored field on that linked record becomes readable.

A useful comparison is a restaurant menu versus the kitchen's stock list. The menu shows what guests may order. The stock list shows everything in the kitchen, including things guests should never see. If the data version of a page is built from the stock list instead of the menu, it hands out the whole inventory.

The bug class is called information disclosure: data that should stay private is exposed. It is also easy to miss, because nothing looks wrong on the page itself.

Defences are structural. The data version should be built from an explicit list of permitted fields, never by returning the whole database record. Secrets such as backup codes and API tokens should live in a separate place that public responses cannot reach. Automated tests should check the exact set of keys a public response returns, so a new field cannot slip in unnoticed.

## How to test for it

1. Find pages that are meant to be public: disclosed reports, public profiles, published posts, shared documents. Note the normal address.
2. Try format suffixes on the same address: add `.json`, `.xml` or `.csv`, or send an `Accept: application/json` header (a request line telling the server which format you prefer), and compare the result with the normal page.
3. Compare the names of the fields, not only the values. A problem exists when a field appears in the data version that is not on the public page and that belongs to a related object, such as an owner, author or reporter.
4. Look for fields that should never leave the server: authentication seeds, backup codes, API or GraphQL tokens, internal identifiers, email and phone fields, and internal notes.
5. Check nested objects and lists, because linked records are where this mistake usually appears.
6. Confirm the data belongs to another account, not your own, and use a test account you control where possible, so you can prove the leak without touching a stranger's data.

Common false positives: fields that are already public on the profile page, identifiers that reveal nothing, and values that are always empty or masked. A field that exists but is blank is not a disclosure.

## How it is fixed

Replace automatic dumping of records with explicit lists of the fields each public format may contain. Remove secrets such as OTP backup codes and service tokens from any object that can be returned to a user, ideally by storing them separately. Apply permission checks and field filtering where the data is assembled, so a new format cannot bypass them. Add tests that record the exact keys public endpoints return, and check other format variants of the same resource for the same mistake.

## Where to look

This bug hides wherever a public page has a machine-readable twin: report and issue trackers, profile pages, public code snippets, shared dashboards, RSS and Atom feeds (formats for following site updates), sitemap and search endpoints, and mobile app routes that mirror web pages. Useful signals are `.json` links in page source or scripts, API addresses referenced by the website, and endpoints that accept a format suffix.

## Glossary

- JSON: a text format for structured data, made of named keys and their values, used by programs to exchange information.
- Endpoint: a specific address on a server that accepts requests and returns a response.
- GET: the standard web request method for fetching a resource, such as a page.
- Request: a message a browser or program sends to a server asking for something.
- Host header: the part of a request that names which website the request is for.
- HTTP/2: a version of the protocol browsers and servers use to exchange web requests and responses.
- Proof of concept (PoC): a demonstration that a vulnerability is real, usually a request and its result.
- Information disclosure: a weakness where data that should stay private is exposed.
- Two-factor authentication (2FA): a second check, usually a code, required in addition to a password.
- OTP backup codes: spare one-time codes that let you sign in when you cannot use your usual second factor.
- Token: a secret string that acts like a key to a system or account.
- GraphQL: a way for programs to query a server for exactly the data they need.
- Serialiser: the part of a program that turns stored data into a format such as JSON for sending out.
- Over-serialisation: returning more fields than a response should contain, often by dumping a whole record.
- Allow-list: an explicit list of what is permitted, with everything else denied.
- CVSS: a standard 0 to 10 scale for rating the severity of a vulnerability.
- Bounty: a payment a company gives a researcher for reporting a valid vulnerability.
- False positive: a finding that looks like a problem but is not one.
- Accept header: a request line telling the server which response format the client prefers.
- RSS/Atom feed: a machine-readable format for following updates from a site.

Spotted a mistake, or want this page removed? Request a correction or removal.

## HackerOne today

Current status, scope and rewards are on bugbounty.fyi

Current status and scope on bugbounty.fyi

## Key facts

Program

HackerOne

Platform

HackerOne

Bug class

Information disclosure

Weakness

Information Disclosure

CWE

CWE-200 MITRE

Severity

Critical

CVSS

9.2 v4.0

State

Resolved

Bounty

$25,000

Class median

$560

Asset

www.hackerone.com

Asset type

Web

19 Feb 2025

Triaged

21 Feb 2025 (2 days)

Fixed

21 Feb 2025 (2 days)

Bounty paid

21 Feb 2025 (2 days)

Disclosed

1 Apr 2025 (41 days)

Upvotes

627

Comments

HackerOne

## Timeline

41 days in all

1. Submitted 19 Feb 2025 
2. Severity changed 19 Feb 2025 
3. Triaged 21 Feb 2025 

2 days later
4. Retest requested 21 Feb 2025 
5. Fix retested 21 Feb 2025 
6. Fixed 21 Feb 2025 
7. Bounty awarded 21 Feb 2025 
8. Researcher asked to disclose 11 Mar 2025 

17 days later
9. Program agreed to disclose 1 Apr 2025 

22 days later
10. Disclosed 1 Apr 2025 

## CVSS 4.0

Critical 9.2

Attack vector

Network

Attack complexity

Low

Attack requirements

Privileges required

Integrity

Other systems: confidentiality

Other systems: integrity

Other systems: availability

CVSS:4.0/AV:N/AC:L/AT:N/PR:N/UI:N/VC:H/VI:N/VA:N/SC:H/SI:N/SA:N

## avinash_

7 disclosed reports

## Information disclosure

The lesson behind this report.

© 2026 bugbounty.wiki
