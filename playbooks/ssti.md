---
name: ssti
description: Use when user input is rendered through a server-side template - a preview, a custom report, a name in a PDF, a page title - and a small arithmetic expression comes back evaluated instead of printed.
triggers: [ssti, template injection, jinja2, twig, freemarker, velocity, handlebars, report template]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: web-front, clinics-booking
feeds: [playbooks/expression-language-injection.md, playbooks/bypass-encoding-and-filters.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# ssti

No live route on this estate is confirmed for this class. The storefront front end is Angular, which renders templates in
the browser, and the pharmacy host's PHP templates are not user-editable [I, `programmes/superdrug/SYSTEM-MAP.md` section
1, `_knowledge/wordpress/`]. The candidates are the clinical front's notification and report templates, any "preview" or
"customise your card" feature, and any admin surface where staff edit a message body. The distinction this file spends
most of its space on is the one that matters here: a browser evaluating `{{7*7}}` is not this class.

## WHEN TO USE

- A value you control is rendered by a server-side template into a page, an email, a PDF or a filename.
- `{{7*7}}`, `${7*7}`, `#{7*7}`, `<%= 7*7 %>` or `{7*7}` comes back as `49`.
- An error page names an engine: Jinja2, Twig, Freemarker, Velocity, Handlebars, Smarty, Pebble, Thymeleaf.
- A feature exists to let someone customise text or a report layout, which is the shape the case below had.

## THE PRIMITIVE

The application builds template source from user input and then evaluates it. Escaping protects a value inserted into a
template; it does nothing when the value becomes part of the template. Detection is two stages dictated by the engine's
own syntax: find which delimiter evaluates, then fingerprint the engine with an expression whose result differs between
engines (`{{7*'7'}}` is `49` on Jinja2 and `7777777` on Twig).

## THE REAL CASE

**CVE-2024-46507, YETI 2.0 to 2.1.11**: the platform "allows its users to create custom report templates that users can
export their IoCs/intel into a custom format. The template content is not sanitized before being processed on the
backend, leading to the possibility of code execution." Chained with a second flaw (an insecure secret) the pair reached
unauthenticated remote code execution; fixed in 2.1.12. Published by Rhino Security Labs, author named on the write-up,
with the proof-of-concept in their CVE repository.
https://rhinosecuritylabs.com/research/cve-2024-46507-yeti-server-side-template-injection-ssti/

Two things in that case shape the test. The injection point was a *feature built to take template content*, which is where
step 1's candidate list should start rather than at a search box. And the class only paid because it chained, which is why
the stop condition below is one capability proof rather than a shell: the report needs the injection, and the chain is
the programme's decision to make.

## THE TEST

1. Baseline the feature with plain text, three times, raw response saved. That is the artifact.
2. Arithmetic probe, one delimiter per request: `{{7*7}}`, `${7*7}`, `#{7*7}`, `<%= 7*7 %>`, `{7*7}`, `@(7*7)`. Exactly
   one returning `49` identifies the family. Read the raw response body, not the rendered page.
3. Engine fingerprint: `{{7*'7'}}` for the brace family, `${7*'7'}` for the dollar family. Record which engine the answer
   implies, because the payload grammar after this point depends on it.
4. One read-only capability proof in the engine's own language: a configuration value the application already exposes, or
   the multiplication of two values the template does not know. One value, no filesystem, no shell.
5. Blind arm where output is not reflected: a payload whose effect is a delay or a DNS lookup, measured as
   `playbooks/sqli-blind.md` requires.
6. Confirm on a second parameter of the same feature, or a second account, before writing the finding.

**Artifact the attempt carries.** The raw response for each delimiter probe, the fingerprint result, and the one
capability proof with its request line and timestamp.

**Stop condition.** Stop at the capability proof. No shell, no file read outside the single configuration value, no reverse
connection. The YETI case reached RCE by chaining a second flaw; that is the programme's chain to build, not the lane's.

## THE CONTROL

- **The same string, escaped.** The same value in a field the application HTML-escapes renders literally. That pair is the
  positive answer: one field evaluates, the other prints.
- **The engine's own parse error.** `unexpected end of template` proves the template compiler saw your string, which is
  stronger evidence than a rendered result.
- **The plain-text baseline.** Step 1 unchanged after the probe, in the same session.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **Client-side evaluation.** Angular, Vue and Handlebars in the browser render `{{7*7}}` as 49 and are not this class. The
  check is the raw HTTP response: fetch the URL without a browser and look for `49` in the body. This is the most common
  way an SSTI is filed wrongly on a SPA, and this estate is a SPA.
- **A calculator or a price preview in the page.** The 49 is the application's own arithmetic.
- **Markdown or wiki rendering** that evaluates a subset of syntax. Read the engine's documentation before calling it
  injection.
- **A WAF rewriting the braces.** Gate first, then `playbooks/bypass-encoding-and-filters.md`.
- **A reflected payload inside a `<script>` block** that your own browser executed. View source.

## WHAT IT PAYS

Remote code execution on the rendering host, which here is an application node behind the CDN, and the secrets that node
holds: database credentials, token signing keys, and the mail credentials that send the notification. The YETI case
reached it as a chain; a report of the injection alone still ranks as critical on most programmes.

## BENCHMARK

Accepted:

- The raw response with `49` in it, and the escaped twin in a different field, in the same session.
- The engine identified, with the fingerprint that identified it.
- One capability proof that is not a shell, and a statement of what the engine can reach.
- The feature named: the report template, the preview, the notification body.

Rejected:

- `{{7*7}}` returning 49 in a browser, with no raw-response check.
- An engine fingerprint with no arithmetic probe behind it.
- A shell or a reverse connection as the proof.
- A payload that only rendered because the page reflected it inside a script block.
- A "template injection" claim on a Markdown or wiki renderer without the engine's syntax documented.

## SOURCES

- [S1] https://portswigger.net/web-security/server-side-template-injection - the detect/identify/exploit order, the
  delimiter set in step 2, and the engine fingerprint in step 3.
- [S2] https://rhinosecuritylabs.com/research/cve-2024-46507-yeti-server-side-template-injection-ssti/ - CVE-2024-46507,
  custom report templates, the case this file is modelled on.
- [I] No confirmed SSTI route on this estate, and the front-end fact that makes client-side evaluation the expected false
  positive here (`programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
