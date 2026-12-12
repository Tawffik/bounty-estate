---
name: csrf
description: Use when a state-changing request is authenticated by a cookie and you are deciding whether the token in front of it is a real binding - the test is whether the request succeeds with a token that was minted for someone else, or for nothing at all.
triggers: [csrf, cross-site request forgery, nonce, wp_rest, samesite, origin header, state change, form submission]
class: [axis gap: client-side]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/wordpress-authz.md, playbooks/jwt-session.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/wordpress-authz.md]
---

# csrf

A CSRF test is not "does the form have a token". It is "is the token bound to the session, the action and the intent", and
the WordPress estate answers that question in a way that surprises lanes: `wp_rest` nonces are handed to unauthenticated
visitors by several plugins, because the plugin legitimately needs to accept a form from a logged-out visitor [I,
`_knowledge/wordpress/`, `programmes/superdrug/SYSTEM-MAP.md` section 1]. A token that exists, that validates, and that
anyone can obtain is not protection.

## WHEN TO USE

- A state-changing request authenticates with a cookie and nothing else: a POST to a profile, an email change, a password
  change, an order, a booking, an admin action.
- A form carries a `_wpnonce`, `wp_rest`, `csrf_token`, `authenticity_token`, or a hidden field whose name suggests a
  token, and you want to know what it is bound to.
- A plugin exposes a `wp_ajax_nopriv_` action or a REST route that takes a write method.
- The session cookie has no `SameSite` attribute, or has `SameSite=None`, and the response also carries CORS headers.
- A write endpoint accepts `GET`, or accepts a `POST` with `Content-Type: text/plain` or `multipart/form-data`, which are
  the two content types a cross-origin page can send without a preflight.

## THE PRIMITIVE

The browser attaches cookies to requests it did not intend to make. The defence is a value the attacking page cannot
learn, bound to the victim's session and to the action. Three things break that binding, and they are the three arms of
the test below: the token is not bound to the session (it is generic, so an attacker can fetch one), the token is not
bound to the action (a nonce minted for one endpoint satisfies another), or the token is not required at all on some path
into the same handler (a second route, a `GET`, a legacy action).

`SameSite` is the second line and it is not the same thing: a `SameSite=Lax` cookie still rides a top-level `GET`
navigation, so a write on `GET` survives it. Origin and Referer checks are a third line, and they fail open when the
header is absent.

## THE REAL CASE

**CVE-2025-12535, SureForms below 1.13.2, CWE-352, CVSS 5.3**: the plugin distributes generic WordPress REST nonces
(`wp_rest`) to unauthenticated users through the `wp_ajax_nopriv_rest-nonce` action. It needs to support unauthenticated
form submissions, but it uses generic REST nonces instead of form-specific ones, so an unauthenticated attacker can bypass
CSRF protection on REST endpoints that rely on nonce verification without additional authentication checks. Reported by
type5afe. Read at https://wpscan.com/vulnerability/629b9d2d-ed61-4795-ae9f-d77994f53b2a/

That is the case this file is built on because it is the version a lane will actually meet: not a missing token, a token
whose scope is wrong. The test below therefore starts by asking what the token is bound to, and only then whether a
cross-site request can be made at all.

## THE TEST

1. Enumerate the write endpoints and their authentication: method, cookie, token field, and the handler behind each. The
   artifact's first table is endpoint by endpoint, because this class is decided per endpoint and not per site.
2. Token scope arm, the case's shape: fetch a token as an unauthenticated visitor, then use it in an authenticated
   session's write request. If the write succeeds, the token is generic and the endpoint is CSRF-able by anyone who can
   read the page that hands it out. Record both requests.
3. Token binding arm: take the victim session's token and replay the write with the token removed, then with a token from
   a different session, then with a syntactically valid but random value. Three answers: missing token accepted (no
   check), foreign token accepted (no session binding), random accepted (no validation).
4. Cross-origin arm: send the same write from a page on a domain you control, in the victim's browser, with credentials.
   Record the response. Where the response is not readable, the state change is the read-out: re-read the resource from
   the victim's session afterwards and show the value changed.
5. Content-type and method arm: the same write as `GET`, as `text/plain`, as `multipart/form-data`, and as a form post
   with no custom headers. Any of those that succeeds is the finding, because they are exactly what a cross-origin page
   can send.
6. Defence read-out, in the same session: `SameSite` on the session cookie, `Origin` and `Referer` handling when the
   header is present, absent, and foreign. A check that only runs when the header is present fails open, and that is worth
   one line in the artifact.
7. Stop at one state change you can read back, on your own account.

**Artifact the attempt carries.** The endpoint and its handler, the token's provenance, the one request that changed state
without a valid binding, and the before-and-after read of the resource from the victim session.

**Stop condition.** One state change, on an account you own, reverted after the read. No password or email change on a
real account, no order placed, no payment, no action that a third party will notice. If the only reachable endpoint is one
whose effect cannot be undone, the finding is written from steps 2 and 3 and the cross-origin arm is not run.

## THE CONTROL

- **The same write with a valid, correctly scoped token.** It succeeds, which proves the endpoint works and the handler is
  the one you think it is.
- **A read endpoint with the same cookie.** It answers the cross-origin request's preflight or refuses it, which shows the
  difference is the write's protection and not the browser's cookie policy.
- **A `SameSite=Strict` cookie elsewhere on the estate**, if one exists: the same cross-origin form fails there, which is
  the positive answer that the browser attribute is doing work.

## FALSE POSITIVES

- **A token is present and validated, and the report says "no CSRF protection" because the token is generic.** Generic is
  only a finding where the token is obtainable unauthenticated or where it satisfies an action it was not minted for; say
  which.
- **A cross-origin request that is blocked by the CORS preflight.** A `POST` with `Content-Type: application/json` from a
  foreign origin never reaches the handler, and that is not a CSRF.
- **A state change that required the victim to be logged in and to have visited your page**, where the endpoint also
  required a header the browser will not send cross-origin.
- **A `SameSite=Lax` cookie on a `POST`-only endpoint.** The attribute is doing its job.
- **An endpoint that requires a password re-entry or a second factor.** The token is not the boundary.
- **A response that changed only in your own browser's cache.** Re-read with a fresh client before calling it a change.

## WHAT IT PAYS

On a customer account, an email or password change is account takeover; an address change on an order is a physical
consequence. On the WordPress host, a CSRF against an administrator is plugin installation and code execution, and that is
the reason the admin-side endpoints are worth the setup. Programmes score this class by the action's consequence, so the
artifact must show the action and the read-back, not the request alone.

## BENCHMARK

Accepted:

- The endpoint, the token's scope, and the request that changed state without a valid binding, with the before-and-after
  read from the victim session.
- The token arm that decided it: generic, unbound, unvalidated, or absent.
- The method and content-type arm, stated, since it decides whether a browser can send the request at all.
- The `SameSite`, `Origin` and `Referer` behaviour, in the three cases.
- The revert, and how it was done.

Rejected:

- "Form has no token" as the finding, with no request that succeeded.
- A cross-origin request blocked by the preflight.
- A state change claimed from a response body without a read-back.
- A finding on a logout endpoint, or on any action with no consequence.
- A CSRF on an account you created and never logged into from a second origin.

## SOURCES

- [S1] https://wpscan.com/vulnerability/629b9d2d-ed61-4795-ae9f-d77994f53b2a/ - CVE-2025-12535, the case this file is
  modelled on: generic `wp_rest` nonces distributed to unauthenticated visitors, form-specific binding missing.
- [S2] https://wpscan.com/vulnerability/ced7f8be-acd4-4d6f-9745-6a1e57d4e5a9/ - CVE-2021-4414, the older and blunter
  version of the same class: plugins that did not check the nonce at all. Reported by Jerome Bruandet.
- [S3] https://portswigger.net/web-security/csrf/bypassing-token-validation - the token-scope and method arms in steps 2 to 5.
- [I] Candidate surfaces: the WordPress `admin-ajax` and REST writes, and the booking plugins' unauthenticated form
  endpoints (`_knowledge/wordpress/`, `programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
