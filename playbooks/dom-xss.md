---
name: dom-xss
description: Use when the value that reaches the sink never passes through the server - a fragment, a query string read by script, a postMessage payload - and the test is a source-to-sink trace in the bundle, not a reflected payload.
triggers: [dom xss, postmessage, innerHTML, document.write, location.hash, event.origin, sink, bundle, iframe]
class: [axis gap: client-side]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/recon-js-and-params.md, playbooks/xss-reflected.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# dom-xss

The storefront ships third-party script for chat, reviews and analytics [I, `programmes/superdrug/SYSTEM-MAP.md` section 1],
and every one of those bundles is a source the server never sees. A DOM XSS is decided entirely in the browser, which means
the server-side reflection test cannot find it: the request that matters is a page load with a fragment or a message, and
the evidence is a sink executing.

## WHEN TO USE

- Script reads `location.hash`, `location.search`, `document.referrer`, `window.name`, `localStorage`, or a
  `postMessage` event and writes it somewhere that parses markup.
- A page can be framed, or a widget on the page is designed to be framed by a partner.
- The bundle contains `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `Function(`, `setTimeout`
  with a string, `$.html(`, or a template library's unescaped interpolation.
- A parameter's value changes behaviour without changing the server's response body, which is the signature of a
  client-side read.

## THE PRIMITIVE

A source is a value the attacker controls; a sink is a function that gives that value meaning. Neither is a finding. The
finding is a path from one to the other with no validation on it, and in the browser the validation that matters is almost
always the origin check: `event.source` says which window sent a message, `event.origin` says which site it came from, and
a listener that checks the first and not the second trusts any page that can frame it.

The second half is reachability. A sink in a bundle that no page loads, or a listener registered on a page that sets
`X-Frame-Options`, is a code smell rather than a bug. So the trace has to end at a page an attacker can get a victim to
load, and the frame arm is part of the test, not an afterthought.

## THE REAL CASE

**CVE-2023-46252, Squidex 7.8.2 and below, CWE-79**: a `message` event listener checks `event.source` but not
`event.origin`, and because the page also lacks `X-Frame-Options` and a CSP, a malicious site frames the Squidex page and
posts a `valueChanged` message; the value reaches `editor.render` from the editorjs package, which renders it, giving XSS.
Chained with an authenticated arbitrary file write (CVE-2023-46253) it reaches code execution, and Squidex Cloud was
affected as well as self-hosted installs. Both fixed in 7.9.0. Published writeup by the Sonar Vulnerability Research team
at https://www.sonarsource.com/blog/who-are-you-the-importance-of-verifying-message-origins/

The case is in this file rather than in the reflected one because of the shape of the fix: the patch added an origin check
against a configured allowlist. That is what a lane should look for, and what the test below reads for: not "is there a
listener" but "which of the two checks does it make".

## THE TEST

1. Build the source list from the bundle, not from the page: grep the loaded scripts for `location.hash`,
   `location.search`, `document.referrer`, `window.name`, `addEventListener('message'`, `onmessage`, `localStorage`. Record
   the file, the line and the surrounding function in the artifact. `playbooks/recon-js-and-params.md` produces the bundle
   list.
2. Build the sink list the same way: `innerHTML`, `outerHTML`, `insertAdjacentHTML`, `document.write`, `eval`, `new
   Function`, `setTimeout("`, `$.html(`, `$(...)` with an HTML string, and any template helper whose name marks it
   unescaped.
3. For each source, walk to a sink by hand and write the path down. If the value is only compared, only parsed as JSON, or
   only used as a key, there is no path and that pair is closed with the reason.
4. For a fragment or query source, send the payload in the URL, not in a parameter the server renders: `#zqx7"><img src=x
   onerror=alert(document.domain)>` in a fresh tab, then read the DOM and the dialog. The server response is unchanged in
   this arm, which is what makes it DOM.
5. For a `message` source, do what the case does: host a page on a domain you control, frame the target, and post a
   message to it. Record whether the listener acted, and whether it would have acted from any origin. A listener that
   acts on a foreign origin with no `event.origin` check is the finding; the payload's execution is the second half.
6. Check the frame condition: `X-Frame-Options` and `frame-ancestors`. If the page cannot be framed, the `message` arm
   needs another delivery (a window the victim opens, a partner frame allowlist entry) and the finding is written with
   that dependency stated.
7. Stop at one executed alert, from one source, through one sink.

**Artifact the attempt carries.** The source-to-sink path with file and line from the bundle, the page load or the framed
message that executed, the screenshot of the dialog, and the frame and origin conditions that made it reachable.

**Stop condition.** One execution, `alert(document.domain)`, in the estate's own browser. No payload that reads cookies,
no beacon, no payload left in a shared URL, and no test against a real customer's session. If the sink is only reachable
from a page that requires a real user's authenticated frame, the finding is written from the trace and the frame condition
and the execution arm is not run.

## THE CONTROL

- **The same page with a benign fragment.** `#zqx7canary` in the same position, with the DOM read back: if the canary
  appears as text and no sink ran, the difference is the payload and not the page.
- **A `message` from the page's own origin.** Posting the same message from the same origin proves the listener works and
  that the missing check is the finding, rather than the listener being dead.
- **A sibling listener that does check `event.origin`.** Where a bundle has two listeners, the one with the check answers
  the foreign message with nothing. That pair is the positive answer for the primitive.

## FALSE POSITIVES

- **A sink that receives a constant or a server-escaped value.** The grep hit is real, the path is not.
- **A listener that checks `event.source` only and is on a page that cannot be framed**, reported without the frame
  dependency.
- **A `postMessage` target that requires an exact origin to receive anything.** A listener that only replies to its own
  origin is safe.
- **A payload executed because a browser extension or a devtools snippet rewrote the DOM.** Re-run in the estate's clean
  profile.
- **`document.write` of a string the page built itself**, with no attacker-controlled source on the path.
- **A CSP that blocks the payload.** The finding then depends on the CSP, so the report states it and the payload that
  would run without it.

## WHAT IT PAYS

On the storefront, session theft in a customer's browser and actions in their account. In an admin console with a frame
and a file write nearby, code execution, which is what the Squidex chain reached. Programmes pay by reachability: a DOM
XSS that needs the victim to visit a URL is one finding, and one that fires on a page every visitor loads is another.

## BENCHMARK

Accepted:

- The source-to-sink path with the file and line, and the page that loads that bundle.
- The execution: the URL or the framed message, the dialog, the screenshot.
- The frame and origin conditions stated, including the header values that allowed the frame.
- The CSP or its absence stated, since it decides whether the payload is the finding or a note.

Rejected:

- A grep hit on `innerHTML` with no source on the path.
- A `message` listener with no `event.origin` check on a page that cannot be framed, reported without that dependency.
- A payload that only runs after the victim pastes it into the console.
- A DOM XSS reported with the server response as the evidence, which proves the request was reflected, not that a sink ran.
- A finding whose only artifact is a screenshot of a dialog with no URL.

## SOURCES

- [S1] https://www.sonarsource.com/blog/who-are-you-the-importance-of-verifying-message-origins/ - CVE-2023-46252 and the
  CVE-2023-46253 chain, the case this file is modelled on: `event.source` checked, `event.origin` not, frameable page, sink
  in a third-party editor.
- [S2] https://portswigger.net/web-security/dom-based/controlling-the-web-message-source - the framed-message arm in step 5
  and the origin-versus-source distinction.
- [S3] https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html - the sink list in step 2.
- [I] Candidate surfaces: the storefront's third-party bundles and any partner widget that expects to be framed
  (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
