---
name: host-header-injection
description: Use when the application builds an absolute URL - a reset link, an invite, an invoice, a canonical tag, a redirect - and the host in it comes from the request rather than from configuration. The proof is a mail you received whose link points at your host.
triggers: [host header injection, password reset poisoning, x-forwarded-host, absolute url, reset link, vhost routing, forwarded header]
class: [axis gap: server-side; CWE-640, CWE-644]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/open-redirect.md, playbooks/cache-deception.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# host-header-injection

This is the class where a header decides the host of a link the application sends to someone else, and the estate has the
surface for it: the booking plugins send confirmation and reset mail [I, `_knowledge/wordpress/`], and the OCC login and
reset flows build absolute URLs [I, `programmes/superdrug/SYSTEM-MAP.md` section 1]. The finding is not that the header is
reflected. It is that a link carrying a live token was delivered pointing at a host the requester chose.

## WHEN TO USE

- The application sends mail or a message with a link in it: password reset, email verification, an invitation, an order
  confirmation, a booking confirmation, a webhook callback registration.
- A response contains an absolute URL built from the request: `Location`, `og:url`, a canonical tag, a sitemap entry, a
  form `action` with an absolute host.
- The stack is a reverse proxy in front of an application that trusts `X-Forwarded-Host`, `Forwarded`, `X-Host` or
  `X-Forwarded-Server`.
- Two vhosts share one IP and the application routes on the `Host` header, so a foreign `Host` may reach the wrong site.

## THE PRIMITIVE

The `Host` header is request data, and HTTP requires the server to treat it as such: a cache key, a routing key, and, in
the hands of a careless framework, a base URL. The application is entitled to know which host the client asked for. It is
not entitled to put that value into a security-sensitive URL, because the value is chosen by whoever sends the request.

The failure is a fallback: a configured base URL is empty, so the code falls back to `HTTP_HOST`. Everything after that is
one line of code and one mail. The second half is the token: a reset link contains a live secret, so the host in the link
decides who receives that secret.

## THE REAL CASE

**GHSA-73cv-hx7f-9v27, Meeting Room Booking System (MRBS) up to 1.12.3, CWE-640 and CWE-644, fixed in 1.13.0**: when the
optional `$url_base` configuration is not set, which is the default, `url_base()` falls back to the client-controlled `Host`
header with no validation, and because that value is cached in a static on first call, the first call happens while the
attacker's request is being processed. The reset e-mail link is then built from it, so an unauthenticated attacker requests
a reset for a victim while sending a forged `Host`, and the victim receives a link to the attacker's domain carrying the
live reset key. The advisory records the code at `web/init.inc:33-39` and `web/lib/MRBS/Auth/AuthDb.php:613`, and the full
PoC: request with a forged `Host`, capture `usernames[0]` and `key` from the inbound request, then submit them to the real
server to set a new password. Published at
https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27

Two things in that record shape the test. The default configuration was the vulnerable one, so "we did not configure a base
URL" is the finding and not a defence. And the static cache means the poisoned value is not just per-request, which is the
same mechanism that lets this class chain into a cache. A booking system is also the exact software class this estate runs
on the WordPress host, so the surface is not hypothetical.

## THE TEST

**Before the first request, consult what already exists.** Two questions, and both of them cost less than one request.
First, what can the transport carry here: read the estate's transport facts for the origin you are firing from, because a
header the transport cannot carry makes the arm unmeasured rather than negative, and the fact is usually already written
down. Second, has this arm already been run: read the run register and the programme's do-not-redo list before repeating a
shape, because an arm that was recorded last week is not a new hypothesis. A lane that skips both spends its minutes on a
false path and then files a duplicate.

1. Find the absolute URLs first, without touching a header: request the reset, invite and confirmation flows for an account
   you own and read the mail. The link's host tells you whether the application uses configuration or the request. Record
   the flows that produce an absolute URL in the artifact's first table. Identify the inbox before the first request: the
   address on the account is often not a mailbox at all but a relay into one of several connected mailboxes, and only the
   account's own record says which one it reaches, so read that record first. A lane that searches the wrong mailbox
   records "no mail arrived" and calls it a negative. If the address is a relay and you have not found the inbox, "no
   mail" is not a negative: it is an unmeasured arm.
2. Prove the transport before the variant loop: whether the client you have can carry the header at all. In a browser
   `fetch`, `Host` is a forbidden header name and a custom header on a cross-origin request dies at the preflight, so a
   refusal arrives as a preflight failure or as the origin's own CORS refusal rather than as a response to the request you
   meant to send. If no client you hold can carry the header, the class is **unmeasured** on that surface rather than
   negative, and the blocker is named in the artifact.
   Then forge the header on the flow that produced one, one variant per request: `Host: zqx7.example`, `X-Forwarded-Host:
   zqx7.example`, `Forwarded: host=zqx7.example`, `X-Host`, and a duplicate `Host` with both values. Then read the mail that
   arrives in your own inbox and record the host in the link.
3. Pacing before closure: a `403` on the first attempt is a pacing question before it is a closure question, and the
   control is the same request again after the idle. Some estates pace a reset POST behind an edge that refuses until the
   page has been idle; the interval is an estate fact and belongs in that estate's transport brief, not here. What belongs
   here is the rule: a first-attempt 403 is not a closure until the same request has been sent again after the pacing the
   estate documents, and a lane that reads it as closed loses the arm.
4. Shape arms on the same flow: a `Host` with a port, with a trailing dot, and with userinfo
   (`Host: superdrug.example@zqx7.example`). These are the forms that defeat a naive comparison and they are worth one
   request each. On a CDN-fronted estate the ordering inverts: the bare foreign host, the trailing dot, the port and the
   duplicate `Host` all refuse at the edge, and the userinfo shape (`real.example:443@evil.example`) is the one that
   answers `200`. So run the userinfo arm first there, and then ask the second question the shape leaves open: whether the
   application consumed the raw value or only the host the edge parsed.
   A shape that passes the edge proves nothing on its own. If the application still builds the link from a configured base,
   the class is dead and the lane has learned nothing from the pass.
5. The routing arm, which is a different finding from the mail arm: send a foreign `Host` to the **origin's** IP, not to
   the CDN edge in front of it. On a CDN-fronted estate the edge answers the allow-list question and says nothing about the
   origin, so an arm pointed at the shared edge address measures the CDN and not the application. Record whether the
   response is the default vhost, a 400, or an administrative or internal vhost. A 400 or a redirect to the canonical
   host is the allowlist working; the default vhost answering 200 is a routing finding on its own.
6. The cache arm only if a poisoned response was stored: a host that appears in a cached body or a cached `Location` is
   `playbooks/cache-deception.md` or `web-cache-poisoning.md`, and the test moves there with the poisoned URL in hand.
7. Name the consequence in the same terms as the case: a reset key delivered to your host is account takeover; an invite
   link is an invitation to the wrong domain; a canonical tag is an SEO and phishing finding with no direct payout.
8. Stop at one mail in your own inbox whose link points at your host, and one routing result.

**Artifact the attempt carries.** The flow, the forged header, the delivered mail with the link host visible (the token
masked), and the consequence named. For the routing arm, the foreign-`Host` request and the response that came back.

**And the timings, because this file asks the lane to care about them.** The write-up carries the attempt's wall clock, the
time to the first valid measurement, and how much of the total went into false paths: a transport the estate forbids, an arm
already recorded, a refusal read as closure. A number a lane computes and then leaves in a message is a number the next lane
does not have, and a report shape that does not demand it is how the only useful measurement of the run gets lost.

**Three outcomes, and the skill uses these three words.** **Closed** means the header reaches the link and the finding is
written. **Clean negative** means the flow built its link from configuration, or the routing allowlist refused, with the
control in hand. **Unmeasured, blocker named** means the deciding arm had no transport on this surface: no client that can
carry the header, no inbox that can be identified, or an edge that answers before the application does. The third outcome
is a result and is written as one; it is not a negative, and a lane that has to borrow another rule's vocabulary to say so
has already lost the finding.

**Stop condition.** One mail, to an account you own, on a host you control. Never trigger a reset for a real user's
account, never capture a reset key that is not yours, and do not complete the reset chain beyond proving the key arrives.
Where the only reachable victim is a real administrator, the finding is written from steps 1 and 2 with the header and the
flow, and step 6 is not run against them.

## THE CONTROL

- **The absent-parameter control.** Where the flow takes a parameter at all, send the request with the parameter absent, and
  with the value the application itself uses. If the foreign value, the application's own value and the absent parameter all
  answer identically, nothing about validation has been measured: that is one refusal for every shape, not a negative, and
  it is the error that turns a live mechanism into a closed row.
- **The meaningless-header control.** On any flow where the forged header produced no response at all, send the same request again carrying a header that means nothing and a value no rule could object to (`X-Probe: 1`). If that fails identically, the refusal is the transport - a preflight, the framework's own CORS filter, a rule on unknown headers - and says nothing about the forwarding header you meant to send. Without this arm, "the forwarding header was refused" and "no custom header can reach this route" are the same observation, and only the first of them is about this class. [I, `programmes/superdrug/attempts/2026-12-10-link-and-header-flows.md`, 2026-12-10]
- **The same flow with the correct `Host`.** The link points at the real host, which proves the flow works and that the
  difference is the header.
- **A flow that builds its link from configuration.** The invite flow that uses a configured base URL ignores the forged
  header, which is the positive answer that the check exists and that the vulnerable flow is the exception.
- **A 400 or a canonical redirect for a foreign `Host`.** That is the routing allowlist doing its job, and it is the answer
  for step 4 on a host that has one.

## FALSE POSITIVES

- **The `Host` value echoed in a debug page or an error message** with no link and no routing effect.
- **A mail whose link uses the configured base URL** while the body quotes the request's host somewhere harmless.
- **A 421 or 400 for an unknown `Host`.** The allowlist is working.
- **A canonical tag that reflects the header** reported as account takeover. It is a phishing and SEO finding; say what it
  pays.
- **A preflight failure or an origin CORS refusal read as the application rejecting the header.** `TypeError: Failed to fetch`, or a `403 Invalid CORS request` answered by the framework itself, is the transport refusing before the application saw the request. Run the meaningless-header control above before either is written as a result; both were written as results on this estate and neither survived the control. [I, `programmes/superdrug/attempts/2026-12-10-link-and-header-flows.md`, 2026-12-10]
- **`X-Forwarded-Host` accepted by the proxy and overwritten before it reaches the application.** Read the application's
  own output, not the header you sent.
- **A reset link that ignores the header but a second mail (an invoice, a receipt) that does not.** One flow per finding,
  and the vulnerable flow is the one to name.

## WHAT IT PAYS

Account takeover where a reset or invite token is delivered to the attacker's host, which is the MRBS case exactly. On a
host with a default vhost, access to an internal or administrative site that was never meant to answer on the public IP.
The canonical-tag and og:url forms pay little on their own and are worth one line, not a report.

## BENCHMARK

Accepted:

- The flow, the forged header, and the delivered mail with the link host visible and the token masked.
- The consequence: which secret the link carried and what it opens.
- The routing result, if the routing arm was run, with the response from the foreign `Host`.
- The default-configuration fact, where the vulnerability depends on a setting being unset, as in the case.

Rejected:

- A `Host` reflected in a response body with no link and no mail.
- A reset mail whose link points at the real host, filed because the header was accepted somewhere else.
- A finding on a flow that requires an administrator to trigger it, without that condition stated.
- A captured reset key presented in full, or a reset completed on an account that is not yours.
- A `Host` injection on a host that answers 400 to every foreign value, filed as high because the header was "accepted".

**Primitive gap, for the knowledge layer.** `_knowledge/classes/PRIMITIVES.md` carries `C63` for a header a cache does not
key on, and nothing for a header that reaches a URL in a mail the application sends to someone else. That is why this
file's class axis is an axis gap rather than a row: the primitive does not exist yet, the knowledge layer owns that file,
and this is flagged here so an attempt header has something exact to point at once the row lands.

## SOURCES

- [S1] https://github.com/meeting-room-booking-system/mrbs-code/security/advisories/GHSA-73cv-hx7f-9v27 - the case this
  file is modelled on: `url_base()` falling back to `HTTP_HOST`, the static cache, the reset link, and the full PoC.
- [S2] https://portswigger.net/web-security/host-header/exploiting/password-reset-poisoning - the header variants and the
  reset-poisoning flow in steps 2 and 3.
- [S3] https://portswigger.net/web-security/host-header - the routing and vhost arm in step 4, and what a default vhost
  answering 200 means.
- [I] Measured on this estate 2026-12-10 in attempt 46, cited as this estate's own observation rather than a published
  case: `programmes/superdrug/attempts/2026-12-10-46-host-header-injection-the-reset-link-and-the-transport-that-cannot-carry-the-header.md`. The attempt ran 6m32s wall clock, 00:53:52Z to
  01:00:24Z, and four and a half of those minutes went into a false path: a transport this estate forbids, tried before the
  one that worked. 27 hypotheses on this class, 17 closed with both arms, and the honest headline that the class is neither
  closed nor proved here because the deciding arm has no transport on this estate. The lesson those numbers carry is the
  one to keep: the expensive part of this class is not the test, it is the transport hunt, so find the transport before
  counting hypotheses. The transport, pacing, inbox and CDN-ordering rules in steps 1 to 5 are that lane's findings,
  written into the procedure.
- [I] Candidate surfaces: the booking plugins' confirmation and reset mail (`_knowledge/wordpress/`), and the OCC login and
  reset flows (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
