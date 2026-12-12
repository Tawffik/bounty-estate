---
name: open-redirect
description: Use when a parameter or a path decides where the browser goes next - a return URL, a login redirect, a form action, an OAuth redirect_uri - and the question is whether the destination can be made to leave the origin, and what leaves with it.
triggers: [open redirect, redirect parameter, return url, next, form action, redirect_uri, location header, allowlist bypass]
class: [axis gap: server-side; CWE-601]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/ssrf-cloud-metadata.md, playbooks/cache-deception.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# open-redirect

An open redirect is priced by what travels through it, not by the hop. The storefront and the OCC login both take a
destination from the request [I, `programmes/superdrug/SYSTEM-MAP.md` section 1], and on this estate the class has already
been paid once at the login page, where the manipulated URL let an attacker change the form's target and collect the
credentials. That is the reason this file opens on what leaves through the redirect rather than on the `Location` header.

## WHEN TO USE

- A request carries a destination: `redirect`, `redirect_uri`, `return`, `returnUrl`, `next`, `continue`, `callback`,
  `success_url`, `RelayState`.
- A login, a logout, a password reset, an email verification, or an SSO exchange answers with a `Location` it built from the
  request.
- A form's `action` attribute, or a link the page renders, contains a value you supplied.
- A response sets a cookie whose `Domain` or a token whose audience came from the request.

## THE PRIMITIVE

The application tells the browser where to go, and the browser obeys because the instruction came from the trusted origin.
Three properties make it a finding, and they are ordered by what they pay: the destination is fully attacker-chosen (a
phishing page on the trusted domain's link), the destination is used as a form action or an OAuth `redirect_uri` (a
credential or a code leaves), or the destination is used by a server-side client (the redirect becomes an SSRF hop, which
belongs to `playbooks/ssrf-cloud-metadata.md`).

The technical question is always the same: what is the validation, and does it compare the parsed destination or the
string. A string prefix check on `https://superdrug.example` accepts `https://superdrug.example.evil.example`; a check for
`evil.example` anywhere in the value accepts `https://evil.example/?superdrug.example`; a check that requires the value to
start with `/` accepts `//evil.example` and `/\evil.example`, which browsers treat as protocol-relative. Parsing and then
comparing the host is the only form that holds.

## THE REAL CASE

**CVE-2022-41204, SAP Commerce 1905, 2005, 2105, 2011, 2205, CWE-601**: "An attacker can change the content of an SAP
Commerce login page through a manipulated URL. They can inject code that allows them to redirect submissions from the
affected login form to their own server. This allows them to steal credentials and hijack accounts." Read at
https://cveawg.mitre.org/api/cve/CVE-2022-41204

The second record is the blunter shape of the same class and it is the one a lane will meet on the WordPress host:
**CVE-2024-13888, WPMobile.App up to 11.56, CWE-601, CVSS 7.2**: insufficient validation on the URL supplied in the
`redirect` parameter lets an unauthenticated attacker redirect users to a site of their choosing. Reported by Krzysztof
Zając, fixed in 11.57. Read at https://wpscan.com/vulnerability/c49a0a75-517b-4ed5-9700-486260c09519/

The SAP case decides this file's order. A redirect that only moves the browser is a low; a redirect that moves a form
submission is credential theft, and on this estate the product that shipped it is the one the lane works on, so the form
arm in step 5 is not optional.

## THE TEST

**Before the first request, consult what already exists.** Read the estate's transport facts for the origin you will fire
from, so a header or a header-shaped arm that cannot be carried is called unmeasured rather than negative, and read the run
register for the shape you are about to send, because a redirect or authorize arm recorded last week is not a new
hypothesis.

1. Baseline the destination parameter with a legitimate in-site path and record status, `Location`, and whether the value
   was echoed verbatim. That is the artifact's first line and it is the control for every arm below.
2. Absolute external arm: `https://zqx7.example/` in the parameter. A `Location` that leaves the origin is the class,
   and the response is the evidence.
3. Protocol-relative and encoded arms, one per request: `//zqx7.example`, `/\zqx7.example`, `https:zqx7.example`,
   `//zqx7.example/%2f..`, `%2f%2fzqx7.example`, and a value with a userinfo prefix (`https://superdrug.example@zqx7.example`).
   Each tests a different string check, and the outcome per arm goes in the artifact.
4. Allowlist arms, only where steps 2 and 3 were refused: `https://superdrug.example.zqx7.example` for a suffix check,
   `https://zqx7.superdrug.example` for a subdomain check, `https://zqx7.example/?superdrug.example` for a
   contains-check, and `https://superdrug.example%2e.zqx7.example` for a check that decodes after comparing.
5. Test the value where it is consumed, not where it is stored. A post-login redirect parameter is read at submit, so
   reading the client's stored auth state before a sign-in will always show the default and can never show a setter: probe
   by completing the flow and recording where the browser lands, which is the only point at which the value is used. Where
   the application resolves an absolute URL as a relative route (`https://evil.example/` becoming the same-origin path
   `/https:`), that is a same-origin landing and the class is closed, not a bypass that needs another encoding.
6. The form and token arm, the case's shape: whether the parameter reaches a form `action`, a `redirect_uri` in an OAuth
   or SSO exchange, or a cookie `Domain`. If it reaches the form action, the finding is credential capture and the artifact
   is the rendered HTML with the attacker's action. If it reaches `redirect_uri`, send an exchange and record whether the
   code or token is delivered to the attacker's host, using a client you control.
7. The `javascript:` arm only if the value lands in an `href` or a `Location` that the browser executes; a `javascript:`
   in a 302 `Location` is inert in modern browsers and saying so is part of the result.
8. Stop at one redirect to a host you control, and at one rendered form action or one code delivery if the parameter
   reaches them.

**Artifact the attempt carries.** The baseline, the request whose `Location` left the origin (or whose rendered form
action did), the parameter's validation behaviour per arm, and the named consequence: phishing hop, credential capture, or
code delivery.

**Stop condition.** One hop to a host you control. No real user is redirected, no credential is captured from a real
session, and the attacker host is one you own and can take down. For the token arm, use an account you created, and never
exchange a code that belongs to another user.

## THE CONTROL

- **The absent-parameter control.** Send the flow with the parameter absent and with the value the application registers for
  itself. If the foreign value, the registered value and the absent parameter answer byte-identically, the endpoint refuses
  every shape and nothing about validation is measured. That is unmeasured, not a negative, and filing it as a negative is
  how a live mechanism gets closed by inference.
- **The in-site destination still works.** `/account/orders` in the same parameter answers with that path, so the
  parameter is a feature and the difference is the validation.
- **A refused external value.** Where the allowlist holds, the same request answers with the default destination and no
  external `Location`, which is the positive answer that the check exists.
- **A second parameter on the same endpoint that is not a destination.** It answers identically for every arm above, which
  shows the behaviour is the destination handling.

## FALSE POSITIVES

- **A `Location` to a fixed host.** No parameter reaches it, so there is nothing to redirect.
- **A "you are leaving" interstitial that names the external URL in the page but sends the browser through a fixed path.**
  That is the fix, not the bug.
- **`//evil.example` in a value the browser resolves relative to the current path** because the parameter is concatenated
  after a path segment. Read the final URL the browser would request, not the string.
- **An external redirect that requires the user to confirm on a page served by the target.** It is a two-step hop the
  target controls.
- **A `redirect_uri` that is validated by exact match** against a registered list. Steps 2 to 4 will all be refused, and
  that is the answer.
- **A redirect parameter that is HMAC-signed** with a key the client cannot compute. Say so and close the class.

## WHAT IT PAYS

Phishing on a link that carries the estate's own domain, credential capture where the parameter reaches a form action or a
login exchange, and authorization code theft where it reaches `redirect_uri`. It also turns into an SSRF hop when the
redirect is followed by a server-side client, which is the handoff in step 5. On this estate the login-page case is the
precedent, and it paid account takeover.

## BENCHMARK

Accepted:

- The parameter, the baseline, and the request whose `Location` pointed at a host you control.
- The validation behaviour stated per arm, so the fix is obvious: parsed host versus string prefix versus contains.
- The consequence named: a hop, a form action, a delivered code, or a cookie domain.
- Where the redirect is followed server-side, the SSRF evidence from `playbooks/ssrf-cloud-metadata.md`.

Rejected:

- A 302 to an external host that the application hard-codes, with no attacker input.
- A `Location` header to a relative path described as an open redirect.
- A `javascript:` payload in a 302, reported as execution.
- A finding that only works with a browser extension or a proxy rewriting the URL.
- An external redirect on a page that exists to warn the user before leaving, filed as high.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2022-41204 - SAP Commerce login page content changed through a manipulated URL,
  submissions redirected to the attacker's server, credential theft. The case this file is ordered around.
- [S2] https://wpscan.com/vulnerability/c49a0a75-517b-4ed5-9700-486260c09519/ - CVE-2024-13888, WPMobile.App `redirect`
  parameter, CWE-601, CVSS 7.2, fixed in 11.57.
- [S3] https://portswigger.net/web-security/dom-based/open-redirection - the destination arms and the browser's treatment of
  protocol-relative and encoded values in step 3.
- [I] Candidate surfaces: the OCC login and the storefront's login, logout and reset flows
  (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
