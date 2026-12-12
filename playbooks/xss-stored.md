---
name: xss-stored
description: Use when a value you submit is rendered to someone else later - a profile field, a review, a booking note, a topic post - and the question is whether the store kept the bytes the renderer will execute.
triggers: [stored xss, persistent xss, profile field, review, comment, post meta, subscriber, kses, sanitize_textarea_field]
class: [axis gap: client-side]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/xss-reflected.md, playbooks/upload-parser.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/wordpress-authz.md]
---

# xss-stored

Stored XSS is the class where the sanitizer is usually present and the renderer undoes it. The value goes in through a
sanitizer that is correct for the field, sits in the database in a form that looks harmless, and is decoded back into
markup on the way out. The pharmacy host runs WordPress with plugins that collect free text from customers and from
low-privilege accounts [I, `programmes/superdrug/SYSTEM-MAP.md` section 1, `_knowledge/wordpress/`], which is the exact
shape: a Subscriber-level account is enough to reach a page an administrator will open.

## WHEN TO USE

- You can submit free text as a low-privilege user and something renders it back to another role: a profile, a review, a
  booking note, a support message, a forum topic.
- The stored value is displayed on a page you do not own the audience of, or in an admin list table, or in an email that
  renders HTML.
- The field advertises a sanitizer: `HTML off`, "plain text", a character limit, a "no HTML allowed" hint. That hint is
  the tell that a sanitizer stands between you and the renderer, and sanitizers are the thing this class defeats.
- A value you submitted appears in a different encoding from the one you sent.

## THE PRIMITIVE

Two functions run on the same bytes and only one of them is the security boundary. On the way in, a sanitizer decides
what a field may contain; on the way out, a renderer decides what the browser will parse. Where the renderer decodes
entities, or applies `wp_kses` with an allowlist of nothing and then decodes, or concatenates the stored value into a
template without escaping, the input filter's work is undone. Encoding is not escaping: a value that contains no real
tags passes a tag-stripper, and a renderer that decodes entities turns it back into tags.

So the test is a pair, always: the value that a naive payload would send (which the sanitizer strips, proving the filter
is real), and the value that survives the filter and comes back executable (which proves the renderer). Without the first
half, a stored payload proves nothing about where the bug is.

## THE REAL CASE

**CVE-2026-11766, Ultimate Member below 2.12.0, CWE-79, CVSS 8.0**: a Subscriber-level user stores JavaScript in a custom
textarea profile field and it executes when any user, including an administrator, views that profile. The mechanism is
stated in the record and is the reason this file exists: the value passes `sanitize_textarea_field` unchanged because it
contains no real HTML tags, and the profile output runs `wp_kses($value, 'strip')` and then `html_entity_decode($value)`,
so the stored entities are decoded back into live HTML and echoed without escaping. The record also carries the negative
control in its own words: submitting the un-encoded tag results in the literal tag being stripped on save, whereas the
entity-encoded form is stored and executes. Reported by Meher Sudhakar Abbireddi. Read at
https://wpscan.com/vulnerability/96adb2d3-af34-4455-97d4-90af58049e78/

The two halves of that record are the two halves of THE TEST below. The class is not "the plugin forgot to sanitize"; it
is "the plugin sanitized the input and decoded the output".

## THE TEST

1. Establish the write and the read as separate artifacts before any payload: submit the canary `zqx7canary` through the
   field, then read it back from the page that renders it to the other role. The artifact's first line is the write
   request and the read request, with the role for each.
2. Send the naive payload first, `<img src=x onerror=alert(document.domain)>`, and confirm it is stripped on save. This is
   the control arm and it is not optional: it proves the input filter exists, which is what makes the next step a bypass
   rather than an absence.
3. Send the entity-encoded form of the same payload (`&lt;img src=x onerror=alert(document.domain)&gt;`) and read back
   what was stored. Three outcomes: stored as entities (the renderer is the question, go to step 4), stored decoded (the
   filter is the question, and the payload may already be live), or stored stripped (the filter decodes before it strips,
   and this field is closed).
4. Load the rendering page as the other role in the estate's own browser and confirm `alert(document.domain)` fires. The
   screenshot and the two requests are the artifact. Where the field is a textarea whose output is filtered with
   `wp_kses(..., 'strip')` followed by a decode, this is the arm the Ultimate Member case documents.
5. Name the audience: which role sees the rendered value, on which page, and whether an unauthenticated visitor sees it
   too. A profile field that renders to logged-out visitors is a different finding from one that renders only in an admin
   list table, and the second needs the administrator named as the victim.
6. Check the second renderer: the same value in an email notification, an export, a PDF, or a REST response. A field can
   be safe on the profile page and live in the admin email that quotes it. On this estate the booking plugins send
   notifications [I, `_knowledge/wordpress/`], so the mail arm is worth one request.
7. Stop at one stored value, in one field, executed once.

**Artifact the attempt carries.** The write request and the read request for the same value, the stored form as the
database or the API returns it, the rendered page in a browser with the alert, and the control arm showing the raw tag
stripped.

**Stop condition.** One field, one stored value, `alert(document.domain)`, in the estate's own account. Do not store a
payload in a field a real customer or administrator will see, do not leave the value behind after the screenshot (delete
it or overwrite it with the canary), and do not escalate to a session-stealing payload. If the field is shared with real
users, the finding is written from the control arm and the mechanism, and the execution arm is run in a staging copy or
not at all.

## THE CONTROL

- **The raw tag, stripped.** Step 2's result is the control: it proves the filter runs, and it is the pair that makes the
  bypass meaningful. A stored payload with no stripped control is an untested filter.
- **A field on the same form that is escaped correctly.** The dedicated Biography field in the Ultimate Member case is
  escaped with `esc_html()` and does not execute, which shows the difference is the renderer for that one field and not
  the plugin's whole output path.
- **The canary read back unchanged.** The same read request with `zqx7canary` stored returns the string inert, so the
  renderer is proven to be doing something to entities rather than nothing at all.

## FALSE POSITIVES

- **A stored value that only executes in your own browser session** because you are the one who submitted it and you are
  also the only viewer. That is self-XSS until a second role is shown to load it.
- **A payload rendered inside a `<pre>`, a `<textarea>` or an attribute** where it is inert, presented as execution.
- **An entity-encoded value displayed as entities.** `&lt;img&gt;` in the page source is the renderer being correct.
- **A field whose value is escaped on the profile page but live in an admin column**, reported as if the profile page were
  the finding. Name the page the payload actually runs on.
- **A plugin's own "preview" pane** that renders the value client-side for the author only.
- **A stored payload in a field that only an administrator can write.** That is not this class; it is a privilege the
  administrator already has.

## WHAT IT PAYS

A Subscriber-level account that reaches an administrator's browser is the highest-value form of this class on a WordPress
host, because the next step is plugin editing and code execution. Against customers, it is session theft and actions in
their account, and against an unauthenticated audience it is mass exploitation of every visitor. The Ultimate Member
record scores 8.0 on a Subscriber-plus write, which is the number to keep in mind when deciding whether a low-privilege
account is worth the setup.

## BENCHMARK

Accepted:

- The write request, the stored form, the read request and the rendered execution, all for the same value.
- The control arm: the raw payload stripped, stated as evidence that the input filter exists.
- The renderer named, with the function or the behaviour that undoes the filter (a decode after a strip, an unescaped
  echo, a template concatenation).
- The audience named: which role, which page, and whether logged-out visitors see it.

Rejected:

- A stored payload with no second role and no browser execution.
- An entity-encoded value in the database described as execution.
- A payload that fires only in the author's own session.
- A finding that leaves the payload in place for real users, or that escalates to a session-stealing payload for a
  screenshot.
- A report that names the plugin's missing sanitizer when the sanitizer ran and the renderer decoded.

## SOURCES

- [S1] https://wpscan.com/vulnerability/96adb2d3-af34-4455-97d4-90af58049e78/ - CVE-2026-11766, the case this file is
  modelled on: `sanitize_textarea_field` passing entities, `wp_kses(..., 'strip')` then `html_entity_decode` on output,
  with the negative control recorded in the advisory.
- [S2] https://portswigger.net/web-security/cross-site-scripting/stored - the store-then-render split and the
  second-renderer arm in step 6.
- [S3] https://developer.wordpress.org/apis/security/sanitizing/ - what `sanitize_textarea_field` and `wp_kses` are for,
  which is what makes step 3's three outcomes readable.
- [I] Candidate surfaces: the WordPress profile and booking-plugin free-text fields, and the notification mail those
  plugins send (`_knowledge/wordpress/`, `programmes/superdrug/SYSTEM-MAP.md` section 1, read 2026-12-10).
