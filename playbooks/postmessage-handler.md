---
name: postmessage-handler
description: Use when a page listens for window messages and the question is what the origin check actually compares - a prefix, a substring, a parsed host, or nothing - and what the handler does with the data once it passes. The finding is a message you sent from an origin you control reaching a sink in the target page.
triggers: [postMessage, window message listener, addEventListener message, origin check bypass, message event handler, cross-window messaging, iframe messaging, postMessage xss]
class: [axis gap: client-side; CWE-346 and CWE-79 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/dom-xss.md, playbooks/cors-misconfiguration.md, playbooks/dom-clobbering.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# postmessage-handler

`window.postMessage` exists so two windows that do not trust each other can talk. The receiving side is supposed to check
`event.origin` and act only on the origins it named. The check is where this class lives, because the check is a string
comparison written by hand, and hand-written string comparisons fail in the same handful of ways every time.

## WHEN TO USE

- The application's JavaScript registers a `message` listener: `addEventListener('message', ...)`, `onmessage =`, or a
  library that wraps one.
- The page embeds a third-party iframe or is embedded by one: a payment widget, a chat, an SSO frame, an embedded form.
- You have read the bundle and found `event.origin`, `e.origin`, `postMessage(` or a `message` type switch
  (`playbooks/recon-js-and-params.md` is where that lead comes from).
- The handler's data reaches a sink: `eval`, `innerHTML`, `location`, `document.write`, a `postMessage` relay, a
  credential field.
- An existing report on this page was closed as fixed, and the question is whether the fix compares correctly.

## THE PRIMITIVE

The primitive is **a trust decision made by comparing strings, on a boundary the attacker can stand on both sides of**.
The attacker needs a page they control that can obtain a handle to the target window - an iframe they embed, a window they
opened, or the opener of a window the target opened - and then sends a message. The receiving code decides whether to
believe it.

Four checks fail, in order of how often they are found:

- **No check at all.** The handler acts on any message from any origin.
- **A substring or prefix check**: `if (e.origin.indexOf('https://app.example.com') === 0)`, `if
  (~e.origin.indexOf('https://app.example.com'))`, `if (e.origin.startsWith(...))`. The first two accept
  `https://app.example.com.attacker.tld` and, for `indexOf` without the position test, anything with the string anywhere in
  it. `startsWith` on the full origin is correct only if the string includes the trailing scheme and no path trick is
  possible - and it still accepts `https://app.example.com.evil.tld` only if written without a delimiter, which is the
  mistake the Upserve case shows.
- **A regex without anchors**, or one that anchors on `^https://` and then matches any host ending in the brand's name.
- **A check on the wrong field**: `event.source`, `document.referrer`, or a token in the message body that the attacker can
  also send.

The second half is the sink. A correct origin check with a harmless handler is not a finding; a wrong origin check with
`eval` is a high.

## THE REAL CASE

**HackerOne #603764, Upserve, submitted 2019-06-08, resolved high with a $2,500 bounty, "DOM Based XSS via postMessage at
https://inventory.upserve.com/login/".** The handler, quoted in the report:

```
window.addEventListener("message", function(e) {
  if (~e.origin.indexOf("https://hq.upserve.com")) {
    if (e.data && typeof e.data == "object") {
      try { if (e.data["exec"]) { eval(e.data["exec"]); } } catch (err) { ... }
```

The reporter's reading of it is the sentence this file is built on: "The origin check simply determines if
'https://hq.upserve.com' is anywhere in the origin so an origin like 'https://hq.upserve.com.mydomain.com' will pass this
check just fine." His proof is a page on a host he controls that frames the login page and posts a message with an `exec`
key. The impact line is the one that makes it a high: the page is the login page, so credentials entered there are readable
by the injected script. Read at https://hackerone.com/reports/603764

**HackerOne #499030, HackerOne's own programme, submitted 2019-02-21, resolved low, "DOM Based XSS in www.hackerone.com via
PostMessage (bypass of #398054)".** Here the check was `0 === i.indexOf(a.originalEvent.origin)`, where `i` resolved to
`https://app-sj17.marketo.com/[...]` - a prefix comparison against a string that ends in a slash. The reporter bypassed it
by registering the domain `app-sj17.ma` for EUR 60, because `https://app-sj17.ma` is a prefix of the expected string. The
report is a bypass of an earlier fix, which is the second half of this class's value: a fix that compares strings gets
fixed by comparing strings again. Read at https://hackerone.com/reports/499030

The pair shows both failures with the same root: the comparison was written against a string, not against a parsed origin.
The correct check parses the origin, compares the whole value against an allow-list, and treats the empty origin (`null`,
which arrives from a sandboxed frame or a `data:` URL) as untrusted.

## THE TEST

1. **Read the handler and write the comparison down verbatim.** Not a summary: the line. `indexOf`, `startsWith`,
   `includes`, a regex, a `switch` on `e.data.type`, or nothing. The line decides the attack you are about to try, and it
   goes in the artifact.
2. **Name the sink the data reaches.** `eval`, `Function`, `innerHTML`, `insertAdjacentHTML`, `location.href`, a
   `postMessage` relay, a form field. If the data reaches nothing, stop: there is no finding, whatever the check looks like.
3. **Build the attacking page on an origin you control, and match the comparison.** For a substring check, a host whose
   name contains the expected string (`app.example.com.attacker.tld`). For a prefix check against a string ending in `/`, a
   TLD that completes it (`app-sj17.ma` for `app-sj17.marketo.com/`), which costs a domain registration and is why the
   HackerOne case cost EUR 60. For a missing check, any origin. For a regex, the smallest string the pattern accepts.
4. **Frame or open the target, send one message, and observe the sink.** One message, one observable effect: a dialog, a
   request to a host you control, a change in the page. Record the effect, not the intent.
5. **The control.** Send the same message from the same page twice: once with the payload and once with a payload that
   should be ignored. If both are ignored, the check works; if both are accepted, the check is absent rather than weak, and
   the artifact says which. Then send from a benign origin (`https://example.com`) and confirm it is refused, which proves
   the handler is receiving messages at all and that the acceptance in step 4 was the check failing.
6. **State the impact in the page's own terms.** A login page means credentials. A page with a session cookie in scope means
   the session. A page that renders a token into the DOM means the token. The impact sentence names the page and what a
   script running there can read.

**Three outcomes, and the skill uses these three words.** **Closed** means a message from an origin you control reached a
sink, with the comparison line quoted, the benign-origin control refused and the payload effect observed. **Clean negative**
means the handler parses and compares the whole origin, or the data reaches no sink, and the artifact shows the line and the
sink analysis. **Unmeasured, blocker named** means the frame was refused (`X-Frame-Options`, `frame-ancestors`) and the
window could not be obtained, or the handler only runs behind a login you could not reach, and the blocker is written down.

**Artifact the attempt carries.** The listener's comparison line verbatim, the sink and its data path, the attacking origin
and how it satisfies the comparison, the message sent, the effect observed, the benign-origin control's result, and the
impact sentence naming the page and what a script there reads.

**Stop condition.** One listener, one message, one observed effect, one refused control. No persistent payload left on the
target, no credential captured from a real user, and no second message after the effect is observed.

## THE CONTROL

- **The benign origin.** The same message from an origin the handler should refuse. Without it, an effect proves only that
  the page reacted, not that the check failed.
- **The payload-versus-benign pair on the attacking origin.** Separates "the check is absent" from "the check is weak".
- **The sink analysis.** A wrong comparison with no sink is a hardening note; the control on whether this is a finding.
- **The frame headers.** `X-Frame-Options` and `frame-ancestors` decide whether the attack is reachable at all, and a report
  that ignores them is answered with them.

## FALSE POSITIVES

- **A handler that checks `event.origin` against a parsed allow-list and does nothing dangerous.** Correct code, filed
  often because the comparison "looks loose".
- **A message from the same origin**, which is not a boundary crossing.
- **`event.origin === 'null'` treated as a bypass** where the frame is sandboxed by the target itself and cannot be reached
  by an attacker.
- **A handler that only accepts messages after a handshake token the attacker cannot obtain.** Read the handshake before
  claiming the check is the only control.
- **A page that cannot be framed**, where the effect was produced in a browser that ignores the header. Say which browser
  and why.
- **A `postMessage` to `*` with no sensitive data**, which is sloppy and pays nothing.

## WHAT IT PAYS

A DOM XSS on a login page paid $2,500 at Upserve, and the reason is the sentence in the report: credentials could be logged
and stolen. The same defect on a page with nothing to read pays low, which is the HackerOne case at low. It pays most where
the page is in the authentication path or holds a token in the DOM, and it pays as a bypass when an earlier fix is
incomplete, because programmes pay for the fix that did not hold. Where the handler only relays messages between frames, the
finding needs the relay's destination to be attacker-chosen, and that is a different report with a different impact line.

## BENCHMARK

Accepted:

- The comparison line verbatim, the sink and the data path, the attacking origin and why it passes, the message, and the
  effect.
- The benign-origin control refused, and the frame headers stated.
- The impact named in the page's own terms: what a script running there reads.

Rejected:

- "postMessage handler does not validate origin" with no sink and no message sent.
- An effect shown without the control from a benign origin.
- A payload screenshot with no statement of what the page holds.
- A finding on a page that cannot be framed, presented as reachable.
- A message sent from the same origin.
- A severity argued from the presence of `eval` rather than from the page's content.

## SOURCES

- [S1] https://hackerone.com/reports/603764 - Upserve, 2019-06-08: `~e.origin.indexOf("https://hq.upserve.com")` followed by
  `eval(e.data["exec"])` on the login page, resolved high with a $2,500 bounty. Read 2026-12-10.
- [S2] https://hackerone.com/reports/499030 - HackerOne's own programme, 2019-02-21: a prefix check bypassed by registering
  `app-sj17.ma` against an expected `app-sj17.marketo.com/`, resolved low, and a bypass of an earlier fix. Read 2026-12-10.
- [S3] https://hackerone.com/reports/210654 - Slack, 2017-03-04: a bypass of postMessage origin validation through an FTP
  URL, resolved high. Its body was not readable on 2026-12-10 and it is cited as a lead for the origin-parsing failure
  rather than as a case.
