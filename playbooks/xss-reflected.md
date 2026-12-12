---
name: xss-reflected
description: Use when a parameter's value comes back in the response body and you are deciding whether that echo is executable - the reflected XSS test is a context read plus one execution in a browser, not a payload list.
triggers: [xss, reflected xss, cross-site scripting, echo, html context, admin-ajax, search parameter, error page]
class: [axis gap: client-side]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/xss-stored.md, playbooks/dom-xss.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md, playbooks/api-contract-first.md]
---

# xss-reflected

The pharmacy host is WordPress on MySQL with a plugin set that takes user input in several places [I,
`programmes/superdrug/SYSTEM-MAP.md` section 1, `_knowledge/wordpress/`, read 2026-12-10], and the WordPress admin is the
prize: a reflected payload that runs in an administrator's session is a full site compromise, and one that runs in a
customer's session is a session theft. The two are different findings with different payouts, and the test has to say
which one it is aiming at before it sends anything.

## WHEN TO USE

- A request parameter's value appears in the response body, in an attribute, in a script block, or in an error message.
- A plugin route takes a parameter that is echoed back on a page an administrator loads: a settings screen, a list table,
  a notice, a redirect target.
- The response is HTML and the reflection is inside an attribute value rather than between tags, which is the context most
  payload lists get wrong.
- You are looking at a search page, a filter, a pagination link, a "no results for X" message, or a 404 that names the path.

## THE PRIMITIVE

The browser decides what the bytes mean, and it decides after the server has finished. A response that contains the
request's value is not a finding; a response where that value changes the parse tree is. The class is the gap between the
two: the application's escaping is correct for one context and the value lands in another. An echo between tags needs
`<`; an echo inside `href="..."` needs only a `javascript:` or a quote break; an echo inside a `<script>` block needs
neither, because no tag is required to leave the string.

That is why the test is a context read first. The payload is chosen by where the value lands, and the proof is a browser
running it, not a response body containing it.

## THE REAL CASE

**CVE-2023-30777, Advanced Custom Fields (free and Pro) 5.8.10 to 5.12.5 and 6.0.0 to 6.1.5, CWE-79, CVSS 7.1**: the
plugin does not escape the `post_status` parameter before outputting it back on the page, giving a reflected XSS usable
against high-privilege users such as an administrator. Reported by Rafie Muhammad (Awesome Motive), fixed in 5.12.6 and
6.1.6. Read at https://wpscan.com/vulnerability/95ded80f-a47b-411e-bd17-050439bf565f/ and the version ranges at
https://www.wordfence.com/threat-intel/vulnerabilities/detail/advanced-custom-fields-615-reflected-cross-site-scripting-via-post-status

Two things in that record decide this file. First, the parameter is one a normal user never sends: `post_status` belongs
to the admin list table, so the reachable victim is an administrator and the delivery is a link. Second, the class is
unauthenticated on the sending side (PR:N) and needs user interaction (UI:R), which is exactly the shape a programme
scores as medium until the target is an admin, and then does not. So the test asks what the reflected page is, who loads
it, and whether the payload survives in the context it lands in.

## THE TEST

1. Choose the reflection with a canary, not a payload: send `zqx7canary` in the parameter and search the whole body for
   it. Record every offset and the 40 characters on each side. That is the context map and it goes in the artifact.
2. Classify each offset: between tags, inside a double-quoted attribute, inside a single-quoted attribute, inside a
   `<script>` block, inside a JSON string, inside an HTML comment, inside a `<textarea>` or `<title>`. One parameter can
   reflect in several contexts on one page.
3. For each context, send the smallest thing that would break it and nothing more: `zqx7"><b>` for a quoted attribute,
   `zqx7<b>` for between tags, `zqx7';</script>` for a script block. Read the response for whether the bracket was escaped,
   stripped, entity-encoded, or passed through unchanged. The response tells you which arm comes next.
4. Only where the bracket survived unescaped, run the execution arm in a browser: load the URL with a payload that calls
   `alert(document.domain)` and confirm the dialog appears in the estate's own browser session. A headless browser with a
   screenshot of the dialog is the artifact. `document.domain`, never `document.cookie`, and never a payload that posts
   anything anywhere.
5. Name the victim and the delivery: which role loads the reflected page, from which route, and by what link. On this
   estate the split is the WordPress admin screens [I, `_knowledge/wordpress/`] against the customer-facing storefront
   [I, `programmes/superdrug/SYSTEM-MAP.md` section 1].
6. If the reflection is inside a script block or a JSON response that a script consumes, hand the sink to
   `playbooks/dom-xss.md` and stop here: the reflection is a source, and the test belongs there.
7. Stop at one executed alert in one context.

**Artifact the attempt carries.** The canary request, the context map with offsets, and the one request whose response,
loaded in a browser, executed `alert(document.domain)`, with the screenshot and the URL.

**Stop condition.** One execution, in the estate's own browser, with `alert(document.domain)`. No cookie theft, no
beacon to an external host, no payload aimed at a real administrator's live session, and no payload that persists
anywhere. If the only reachable victim is a real administrator, the finding is written up from the mechanism and the
request, and the execution arm is not run against their session.

## THE CONTROL

- **The same request with the canary escaped.** A parameter that the application encodes correctly on the same page (a
  sibling filter, a second search box) answers with `&lt;` where the vulnerable one answers with `<`. That pair is what
  proves the difference is the handling and not the page.
- **The value in a non-executing position.** The same payload in a parameter whose reflection lands in an attribute that
  cannot execute answers inert, which shows the browser is the deciding layer.
- **A plain `alert` in the console on a page you control**, so the browser's own capability is proven before it is used as
  evidence.

## FALSE POSITIVES

- **The payload is in the body and escaped.** `&lt;script&gt;` in the response is correct behaviour, and it is the most
  common thing filed as XSS.
- **The reflection is inside a `<textarea>`, `<title>` or comment** and the closing sequence was neutralised.
- **The value is in a JSON response with `Content-Type: application/json`** that no page parses into HTML. That is a
  source, and it is only a finding once a sink is named.
- **A WAF block page that echoes your payload.** The payload is in the block page, not in the application.
- **The payload executed in a browser with an extension or a debugger rewriting the DOM.** Re-run in a clean profile; the
  estate's own browser profile is the only instrument that counts.
- **`alert(1)` firing from the console** rather than from the page's own parse.

## WHAT IT PAYS

Against a customer, session theft and actions in their account. Against an administrator, plugin and theme editing, which
is code execution on the host. Programmes score reflected XSS by the victim's role, so the artifact has to state the role
plainly: an unauthenticated reflection that only an admin loads is a high, and the same reflection on a public page is a
low.

## BENCHMARK

Accepted:

- The canary request and the context map, then one request whose response executed in a browser, with the screenshot and
  the exact URL.
- The victim role named, with the route they load it from and how the link reaches them.
- The escaping behaviour stated per context: which characters survived, which were encoded.
- A note that the execution used `alert(document.domain)` and nothing else.

Rejected:

- A response body containing the payload, with no browser execution.
- A payload that only works in a browser with a disabled XSS filter, presented without that condition.
- `alert(1)` in a screenshot with no URL or request behind it.
- A "self-XSS" that requires the victim to paste a payload into their own console.
- A finding on a parameter the application does not reflect, where the payload appears only in a 404 body served by the CDN.

## SOURCES

- [S1] https://wpscan.com/vulnerability/95ded80f-a47b-411e-bd17-050439bf565f/ - CVE-2023-30777, the case this file is
  modelled on: unescaped `post_status`, admin-facing reflection, fixed in 6.1.6.
- [S2] https://www.wordfence.com/threat-intel/vulnerabilities/detail/advanced-custom-fields-615-reflected-cross-site-scripting-via-post-status
  - the affected and patched version ranges, and the CVSS vector quoted above.
- [S3] https://portswigger.net/web-security/cross-site-scripting/reflected - the context-first approach in step 2 and the
  attribute and script-block variants in step 3.
- [I] Candidate surfaces: the WordPress admin screens and the storefront search and filter routes
  (`_knowledge/wordpress/`, `programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
