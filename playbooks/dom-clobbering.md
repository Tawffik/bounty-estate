---
name: dom-clobbering
description: Use when markup you control can shadow a named property that the page's own code or sanitizer reads - a form, an image, an element with a name or id that collides with a DOM property - and the question is what the code does when that property is no longer the object it expects. The finding is the shadowed read changing a decision, not the markup itself.
triggers: [dom clobbering, name attribute collision, document.x overridden, clobbered global, sanitizer bypass, _isClobbered, innerHTML form name, dom property shadow]
class: [axis gap: client-side; CWE-693 and CWE-79 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/dom-xss.md, playbooks/postmessage-handler.md, playbooks/prototype-pollution.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# dom-clobbering

Browsers expose named elements as properties: an element with `id="foo"` or `name="foo"` becomes `window.foo` and
`document.foo`. That is convenient, and it means markup can define variables in code it does not own. When the page or a
sanitizer reads a property expecting an object it created, and finds an element you wrote instead, the checks written
against that object stop meaning what they meant.

## WHEN TO USE

- The page renders HTML that a user can influence, and the code reads a global or a `document` property by bare name.
- A sanitizer runs over DOM nodes rather than over strings - `sanitize(node, { IN_PLACE: true })` is the shape to look for.
- The page's script does `if (window.config)`, `document.forms[0]`, `el.attributes`, or reads a library's clobber-guard
  properties: `nodeName`, `namespaceURI`, `setAttribute`, `insertBefore`, `hasChildNodes`, `childNodes`.
- The markup is rendered inside a template that allows `id` or `name` attributes but strips scripts, which is exactly the
  situation the class needs.
- You are testing a fix that added a clobbering guard, and the question is which property the guard forgot.

## THE PRIMITIVE

The primitive is **a name collision between the document's markup and the code's namespace**. Three conditions make it a
finding:

- **Control of the markup.** The attacker's HTML reaches the DOM, even in a restricted form: a profile field, a comment, a
  filename, a chat message rendered as HTML.
- **A shadowed read.** The code reads a property that the markup can now define. `window.foo` where `foo` is a config
  object; `document.body.attributes` where a form named `body` exists; a guard property on a node the sanitizer is walking.
- **A decision that depends on the read.** The shadowed value changes a branch: a guard that now returns early, a check
  that now passes, an attribute that is never inspected.

The class is the sibling of `playbooks/prototype-pollution.md`: that one writes to a shared prototype, this one shadows a
name in the document's namespace. Both produce a value the code did not expect, and in both the value alone pays nothing -
the sink pays.

## THE REAL CASE

**GHSA-r47g-fvhr-h676, DOMPurify, published 2026-05-26, moderate, CVSS 3.1 6.1
(`AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N`), affected `<= 3.4.5` and patched in `3.4.6`, "IN_PLACE mode preserves attributes
of a clobbered root element, allowing XSS via attacker-controlled root DOM".** The advisory's mechanism, in its own words:
when `DOMPurify.sanitize(root, { IN_PLACE: true })` is called and `root` is an element whose own attributes carry an event
handler, "a single descendant element with a `name=` attribute matching any of the property names `_isClobbered` checks
(`nodeName`, `setAttribute`, `namespaceURI`, `insertBefore`, `hasChildNodes`, `childNodes`) is sufficient to bypass attribute
sanitization on the root." The chain it gives is precise: `_forceRemove` silently no-ops because the root has no parent, the
iterator moves on to `_sanitizeAttributes`, which early-returns on clobbered nodes, "and the event handler attribute is
never inspected. The sanitized return is the same root, with the handler live." The advisory also states what is not
affected: string input, because the library builds its own document body as the root and a clobbered child of that body
cannot shadow it. Read at https://github.com/cure53/DOMPurify/security/advisories/GHSA-r47g-fvhr-h676

Three things in that record are the file's spine. The clobber is **one element with a `name=` attribute** - not a script, not
an event handler, nothing a filter would look at. The effect is **a guard returning early**, which is the general shape of
every clobbering finding: the code's protection is written as a property read, and the property is shadowable. And the
advisory is explicit about the mode that is affected, which is the first question a lane should ask: a sanitizer called on a
string is a different code path from one called on a node.

## THE TEST

1. **Read the code that consumes the markup, and list the bare property reads.** `window.X`, `document.X`, `el.X` where `X`
   could be an element name. The list is the artifact's first table, and it is built before any payload.
2. **Establish what markup you can place.** An `id` or `name` attribute that survives the filter is enough. If the filter
   strips both, the class is not reachable through that input and the test stops there.
3. **Clobber one name and observe the read.** Place an element whose name matches a property the code reads, then observe
   what the code does with it: a branch taken, a value rendered, a request sent. One name, one observation.
4. **The control that separates shadowing from coincidence.** Repeat with a name that matches nothing the code reads. If the
   behaviour changes in both cases, the change is not the clobber. Then confirm the shadowed read by reading the property in
   the console or by rendering it: `window.X` is now an element, not the object it was.
5. **Follow the shadow to a sink.** For a sanitizer, the sink is an attribute the sanitizer skipped; for application code,
   it is whatever the changed branch controls - an HTML insertion, a URL, a token written into the DOM. Prove the sink with
   the smallest visible effect.
6. **Name the guard that failed.** `_isClobbered`, an `instanceof` check, a `typeof` check that now sees an element, a
   `hasOwnProperty` on the wrong object. The guard's name is what makes the report answerable, and it is what the fix will
   change.

**Three outcomes, and the skill uses these three words.** **Closed** means a shadowed read changed a decision and the change
reached a sink, with the guard named and the control recorded. **Clean negative** means the markup cannot carry `id` or
`name`, or the code reads nothing that can be shadowed, and the artifact shows which. **Unmeasured, blocker named** means the
render path could not be exercised (a client-rendered page whose bundle would not run, a filter you could not satisfy), and
the blocker is written down.

**Artifact the attempt carries.** The bare property reads in the consuming code, the markup placed and the attribute that
survived, the shadowed read observed, the guard that returned early, the sink and its smallest proof, and the control with a
non-matching name.

**Stop condition.** One shadowed read, one changed decision, one sink. No script left in the target, no second payload after
the effect is observed, and nothing that persists for another user.

## THE CONTROL

- **The non-matching name.** The same markup with a name nothing reads. Without it, every behaviour change looks like a
  clobber.
- **The read itself.** `window.X` printed as an element rather than the expected object is the proof that the shadow exists,
  independent of the sink.
- **The input path.** The same payload through the string path (where the sanitizer builds its own root) is the control for
  the node path, and the DOMPurify advisory says exactly this.
- **The attribute that survived.** A clobber needs an `id` or `name`; if the filter strips both, the control is the filter.

## FALSE POSITIVES

- **An element that shadows a name nothing reads.** Harmless, and the most common result of trying this.
- **A clobbered global that the code reads but does not branch on.** No decision, no finding.
- **A page where the markup is inserted with `textContent`.** The markup never becomes elements.
- **A sanitizer called on a string** reported as vulnerable because a node-mode advisory exists.
- **A shadowed property in a page with no attacker-controlled markup**, where the shadow comes from the application's own
  template.
- **A behaviour change that also occurs with a non-matching name**, which is the control failing.

## WHAT IT PAYS

It pays as the sink behind it: a sanitizer bypass pays as XSS on that page, and the price is the page's XSS price; an
application branch that controls a URL pays as open redirect or as a token leak; a branch that controls an authorization
read pays as a bypass. The clobber itself pays nothing, and a report that stops at "the global is an element" is answered
with the sink question. The strongest version names the guard that failed, because that is the sentence a maintainer can act
on and the reason the DOMPurify advisory is written the way it is.

## BENCHMARK

Accepted:

- The property read, the markup placed, the shadow observed, and the guard that returned early, each named.
- The sink with its smallest proof, and the control with a non-matching name.
- The input path stated, and the code path it reaches (string versus node).

Rejected:

- "DOM clobbering possible" with no read and no decision.
- A shadowed global with no branch behind it.
- A sanitizer bypass claimed from a node-mode advisory on a string-mode call.
- A behaviour change with no control payload.
- A payload left in a page other users can see.
- A severity argued from the CWE of the advisory rather than from the sink.

## SOURCES

- [S1] https://github.com/cure53/DOMPurify/security/advisories/GHSA-r47g-fvhr-h676 - DOMPurify, published 2026-05-26,
  moderate 6.1, `<= 3.4.5` patched in `3.4.6`: a single descendant `name=` attribute clobbering a property `_isClobbered`
  reads, `_forceRemove` no-opping on a parent-less root, and the event handler on the root surviving sanitization; string
  input explicitly not affected. Read 2026-12-10.
- [S2] https://github.com/cure53/DOMPurify/wiki/Attack-Classes-&-Bypass-History - the maintainer's own catalogue of bypass
  classes, cited as the map of which guards have failed before; a wiki, not a case, and used only as a pointer.
- [S3] https://github.com/advisories/GHSA-p6mc-m468-83gw - prototype pollution in lodash, the shared-object sibling of this
  class, cited in full in `playbooks/prototype-pollution.md`.
