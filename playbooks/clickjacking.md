---
name: clickjacking
description: Use when an authenticated page carries a control whose click has a consequence and the response can be framed - the test is whether a click you place in your own page produces that consequence in the victim's session, not whether the header is missing.
triggers: [clickjacking, frame-ancestors, x-frame-options, ui redress, doubleclickjacking, iframe overlay, cursorjacking, frame busting, clickjacking poc]
class: [axis gap: client-side]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/csrf.md, playbooks/open-redirect.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon.md]
---

# clickjacking

Framing is a delivery mechanism, not a finding. A page with no `X-Frame-Options` and no `frame-ancestors` is a page that
renders inside someone else's tab, and on its own that is worth nothing: the VDP disclosure below was accepted, rated P5
and closed as "an accepted business risk" with the site owner's fix applied. The finding is the action the click forces,
in the victim's own session, with a consequence the attacker wanted. Everything in this file is arranged around getting
from a frame to that action, because the frame is the part that is free.

## WHEN TO USE

- An authenticated page carries a control whose click changes something an attacker wants: a role or permission change, an
  email or password change, an API key or token created, an application or scope approved, an order or payment confirmed,
  a delete or a revoke.
- The response that renders that control is frameable, or is protected only by JavaScript: a `confirm()` dialog, a
  `top !== self` frame-buster, an overlay check.
- The same page has a second rendering path: a partial, an `ajax=1` view, a print or embed route, a mobile host, a legacy
  path, or a second hostname on the same application. Defences are per response and the twin is where they are missing.
- An OAuth or OIDC consent screen, or an SSO authorize step, renders frameable. That is the version of this class with the
  largest consequence, because the click grants a token rather than changing a field.
- A login form is frameable and the programme pays for credential capture. Read the programme first: on a VDP this is the
  report that closes P5, and the fix is a header, not a bug.

## THE PRIMITIVE

The browser renders another origin's page inside a page you control, and it attributes your page's clicks to the
coordinates they land on. Two things stop that, and only one of them is reliable:

1. **A header the browser enforces.** `Content-Security-Policy: frame-ancestors 'none'` (or a list) and
   `X-Frame-Options: DENY`/`SAMEORIGIN`. Enforced before any of the page's script runs, so a frame either renders or does
   not, and the outcome is visible in the browser's own console message.
2. **A check the application makes.** A `confirm()` dialog, a same-site `Origin` check on the write, a step-up
   re-authentication, a CSRF token bound to the session. These run after the click and are the shapes that fail: the
   dialog is absent on a partial view, the token is not required on a second route, the step-up is skippable by calling
   the endpoint the click would have called.

The failure is therefore never "no header". It is one of three: no header anywhere; a header on the document and not on
the twin that actually performs the action; or a JavaScript defence that a second click, a replaced popup document, or a
partial view defeats.

## THE REAL CASE

**GHSA-j66v-hvqx-5vh3, FreshRSS <= 1.26.3, fixed 1.27.0, "Double clickjacking leads to privilege escalation"**: the
Promote button on a user's management page (`/i/?c=user&a=details&username=test2`) is protected against double
clickjacking by a JavaScript `confirm()` dialog. Appending `&ajax=1` returns the partial of the same page, which carries
no JavaScript and therefore no protection, so an attacker-controlled page can make an administrator promote an account
the attacker controls. The advisory ships the PoC: a popup whose document is replaced by the attacker's, `opener.location`
set to the partial, and the popup closed on `mousedown` so the second click of a double-click lands on the Promote
button. Read at https://github.com/FreshRSS/FreshRSS/security/advisories/GHSA-j66v-hvqx-5vh3

That is the case this file is built on because it is not a missing header: the application had a defence, the defence was
on one response and not its twin, and the bypass is a click sequence rather than a payload. A lane on a storefront admin,
a CMS backoffice or a SaaS console meets this shape far more often than it meets a page with no header at all.

## THE TEST

**Before the first request, read the programme's exclusion list.** On this estate, Swisscom closes clickjacking by name
(its `EXCLUSIONS.md` section 2 and class-matrix row `SW-M-XS-04`, status `out-of-scope`, quoted in
`_knowledge/targets/swisscom/PROFILE.json` row 50), and Capital.com
excludes "clickjacking without proof of a sensitive action" [I, `scripts/recon/scope/capital-scope.md`, read 2026-12-07].
A row closed by name does not run. The test below is for a programme that has not closed it.

1. **Pick the action before the page.** Write the one sentence first: "a click by an authenticated <role> changes <field>
   to <attacker value>". If that sentence cannot be written, the class does not apply on this target and the run stops
   here. The artifact's first line is that sentence.
2. **Read the headers on the response that performs the action.** `curl -sSI -b <session> '<exact url of the page that
   renders the control>'` and record `content-security-policy` (the `frame-ancestors` directive, not `default-src`) and
   `x-frame-options`. Do the same with no cookie. A 302 to a login page is a different measurement from a 200 and both
   are recorded.
3. **The twin arm.** For the same action, request every second rendering of it and read its headers separately:
   `?ajax=1`, `?partial=1`, `.json`, `/print`, `/embed`, `/iframe`, the mobile host, the legacy path, the second
   hostname, the same path with a trailing slash. The FreshRSS case is this step alone: the document was protected, the
   partial was not. The artifact is one row per URL with its two headers.
4. **The frame test.** Serve a page on a host you control containing `<iframe src="<url>" width=1200 height=800>` and open
   it in the browser. The frame renders or the browser refuses it. Record the refusal text from the console when it
   refuses, because that text names which header did the work. This step proves the necessary condition and nothing else.
5. **The overlay, with coordinates measured, not guessed.** Position the bait under the target control so that the click
   lands on the control: take a screenshot of the framed page, read the control's position, and set the bait's
   `position:absolute` to that offset. The artifact is a screenshot taken at the moment of the click, with the bait and
   the framed control both visible.
6. **The click, and the state change read back.** Click once, then read the resource from the victim identity's own
   session: `GET <resource>` and show the field changed. The state change is the finding; the screenshot is the
   demonstration. A click that produced a 200 in your page and no change in the resource is a false positive and goes in
   the record as one.
7. **The JavaScript-defence arm, where step 2 found a dialog or a frame-buster.** Run the double-click sequence: open a
   popup, replace its document with yours, set `opener.location` to the target, and close the popup on `mousedown` so the
   second click of the double-click lands on the target's control. Record whether the action fires with no prompt. If the
   frame-buster is `top !== self` with a redirect, record where it sends the frame; a frame-buster that works is a
   negative and belongs in the record as one.
8. **The consent arm, where the frameable page is an OAuth or SSO authorize screen.** Complete the authorize flow inside
   the frame with your own identity and record the token or grant that arrives. The consequence is the grant, so the
   artifact is the grant, not the click.
9. **Stop at one state change, on an account you own, reverted.**

**Artifact the attempt carries.** The one-sentence action, the header pair for every URL that renders the action, the
iframe page, the screenshot at the click, the before-and-after read from the victim identity, and the revert.

**Stop condition.** One state change on an account you own, reverted after the read. No real user's session, no payment,
no delete that cannot be undone, no role change on an identity you do not own. Where the only reachable action is
irreversible, the finding is written from steps 2 to 5 and the state arm is not run, and the report says so.

## THE CONTROL

- **The same page on a sibling host that does send `frame-ancestors`.** The frame is refused there and renders here. That
  pair proves the test measures the header and not the browser's behaviour.
- **The same overlay pointing at a page you own.** The click lands where the geometry says it lands. That proves the
  overlay before the target is involved.
- **A click outside the bait area on the framed page.** Nothing happens. That proves the action came from the bait's
  click and not from the page's own onload behaviour.
- **The unmodified flow, clicked by you in a normal tab.** The action succeeds. That proves the endpoint and the role you
  are using, which is what makes the framed click the only difference.

## FALSE POSITIVES

- **A missing header on a page with no consequential action.** This is the base rate of the class and the reason the
  class is priced low: the NASA VDP disclosure (framing on login and solicitation pages, escalated in the reporter's own
  words to credential capture and forced action) closed P5, informational, "accepted business risk", with the fix
  applied [S2].
- **A header on the document and not on a partial, reported as if the document were frameable.** The partial is the
  finding; the document is the control.
- **A frame that renders but whose action requires a step-up re-authentication, a password re-entry or a second factor.**
  The click does not carry the consequence.
- **A page that renders in a frame but whose write endpoint refuses the request from a foreign origin** because the
  token is bound to the session. That is CSRF protection doing its job, and the class is CSRF, not this one.
- **A frame-buster that works.** Measure it before writing it up: a `top !== self` redirect that lands the frame on the
  login page is a defence.
- **A report whose evidence is the iframe and the missing header, with no click and no state read.** That is the shape
  that gets closed, and it is the shape most of the public reports on this class take.
- **A clickjacking on your own test account where the "victim" is described but never instantiated.** The state read has
  to come from a second identity you created.

## WHAT IT PAYS

The class is priced by the action. The only class-priced table in our files that names it is Google's: the row
"State-changing, IT0 or Critical (C1a)", which lists CSRF, XSLeaks, clickjacking and privilege escalation together, pays
$15,000 on T0/T1 assets, $7,500 on T2, $500 on acquisition T3a and $200 on T3b [I,
`_knowledge/economics/PAYOUT-CURVE.md` section 2, read 2026-12-07]. Read that as Google's shape for the class, not as a
price on our programmes: it says the class is worth thousands where the framed action is critical and hundreds where the
asset is an acquisition.
Two of the programmes we hold remove it before the action is considered: Swisscom by name, and Capital.com unless a
sensitive action is proven. Wordfence's class gate excludes missing authorization, IDOR, CSRF and business logic by name
[I, `_knowledge/economics/PROGRAMMES.md` section 3], which removes most of the actions a frame would be used to force, so
a frame there has nothing to escalate into. The rest of our list records no framing exclusion in our files, which is not
permission: read the live policy at S0, every time.

The money is in the escalation, not the frame. A frame that produces an administrator promoting an account, an email
change on a customer, an API key created, or an OAuth grant to an attacker's client is a different report from a frame
that produces a hover state.

## BENCHMARK

Accepted:

- The one-sentence action, with the role and the field, written before the test.
- The header pair for every URL that renders the action, including the twin that lacks it.
- The screenshot at the click, with the bait and the control both in it.
- The before-and-after read of the resource from the victim identity's own session.
- The revert, and how it was done.
- Where a JavaScript defence existed: which defence, on which response, and the click sequence that defeated it.

Rejected:

- "Missing X-Frame-Options" as the finding, with no click and no consequence.
- A frame with the iframe in a screenshot and no state read.
- A page whose action needed a step-up the click could not supply.
- A finding on a login page on a programme that pays for credential capture only where the report shows the capture.
- A clickjacking on a host outside the programme's scope because the header was missing there.

## SOURCES

- [S1] https://github.com/FreshRSS/FreshRSS/security/advisories/GHSA-j66v-hvqx-5vh3 - the case this file is modelled on:
  a JavaScript `confirm()` defence present on the document and absent on the `ajax=1` partial, defeated by a double-click
  sequence, to an administrator promoting an attacker-controlled account. Moderate, published 2025-09-27.
- [S2] https://bugcrowd.com/disclosures/3032e57f-b0e8-4d9a-8d3b-05cf441c3151/nspires-login-and-sensitive-pages-lack-anti-frame-protections-clickjacking-ui-redress-escalated-to-credential-capture-forced-action
  - the ceiling of a framing-only report: NASA VDP, disclosed 2025-11-19, P5, informational, "an accepted business risk",
  site updated. Read at the platform's own disclosure URL.
- [I] `scripts/recon/scope/capital-scope.md` - the programme's own exclusion text, read 2026-12-07: "Clickjacking without
  proof of a sensitive action" sits in the same bullet as CSRF without a meaningful state change.
- [I] `_knowledge/targets/swisscom/PROFILE.json` row 50 - the Swisscom step "Clickjacking - basic: frameable
  authenticated page" is recorded as printed and not run, because the programme's `EXCLUSIONS.md` section 2 closes
  clickjacking by name and class-matrix row `SW-M-XS-04` carries status `out-of-scope`. The programme files are not in
  this export; the profile row quotes them, which is why the row is the citation.
- [I] `_knowledge/economics/PAYOUT-CURVE.md` section 2 - Google VRP's class-priced table, the only one in our files that
  names clickjacking, read 2026-12-07.
- [J] The double-click sequence in step 7 is the technique the FreshRSS PoC documents; the overlay geometry in step 5 is
  ours and is why the screenshot is the artifact rather than the HTML.
