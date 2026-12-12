---
name: prototype-pollution
description: Use when user-supplied property names reach an object-merge, a path setter or a query-string parser, and the question is whether a key like __proto__ can change what every object in the process inherits. The finding is a value you set on Object.prototype arriving in a place the application trusts.
triggers: [prototype pollution, __proto__, constructor prototype, lodash set, merge user input, Object.prototype, property path, deep merge, query parser pollution]
class: [axis gap: client-side; CWE-1321 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/dom-xss.md, playbooks/mass-assignment.md, playbooks/deserialization-java.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-js-and-params.md]
---

# prototype-pollution

JavaScript objects inherit from a prototype, and the prototype is mutable at runtime. Any code path that takes a property
name from input and walks it into an object - a deep merge, a path setter, a query-string parser that builds nested objects -
can be talked into writing to `Object.prototype` instead of to the object it was given. The write is silent, permanent for
the life of the process or the page, and it changes what every subsequent object inherits.

## WHEN TO USE

- A request body, query string or JSON payload is deep-merged into a configuration object, a default, or a model.
- The application uses a library with a documented prototype-pollution advisory: lodash below 4.17.19 (`set`, `setWith`,
  `update`, `updateWith`, `zipObjectDeep`, and `pick` in some forms), jQuery below 3.4.0 (`$.extend(true, ...)`), or a
  query-string parser that expands `a[b][c]=1` into nested objects.
- A client-side bundle parses `location.hash` or `location.search` into an options object.
- The stack is Node, and the question is whether a polluted property reaches a sink the process trusts - `child_process`
  options, `require` paths, template engine settings, an authorization flag read with `obj.isAdmin`.
- You have found a merge in the JavaScript and need the record that makes it a class rather than a guess.

## THE PRIMITIVE

The primitive is **a write to a shared object, reached through a property name the attacker controls**. Three parts:

- The **path**: `__proto__`, `constructor.prototype`, or `prototype` reached through a nested walk. A safe merge checks the
  key against these names at every level; an unsafe one checks only the top.
- The **write**: a value assigned into the shared object, which every other object then inherits.
- The **sink**: somewhere the inherited value changes behaviour. Without a sink, pollution is a hardening note; with a sink
  it is code execution, an authorization bypass, or a denial of service.

The class has two homes and they are tested differently. In a browser, the effect is per page and lives as long as the
document, so the sink is usually a DOM XSS gadget - a library that reads a configuration property it did not receive. On a
server, the effect is per process and can outlive the request that caused it, so the sink is usually a spawn, a require, a
template compile, or an authorization read.

## THE REAL CASE

**CVE-2020-8203, prototype pollution in lodash, published at the GitHub advisory database 2020-07-15, high.** Affected:
`lodash` from 3.7.0 before 4.17.19, patched in 4.17.19; the same advisory lists `lodash-es` (patched 4.17.20),
`lodash-rails`, `lodash.pick` up to 4.4.0, `lodash.set` up to 4.3.2, `lodash.setwith` up to 4.3.2, `lodash.update` and
`lodash.updatewith` up to 4.10.2. The advisory's own description: "The functions `pick`, `set`, `setWith`, `update`,
`updateWith`, and `zipObjectDeep` allow a malicious user to modify the prototype of Object if the property identifiers are
user-supplied. Being affected by this issue requires manipulating objects based on user-provided property values or arrays.
This vulnerability causes the addition or modification of an existing property that will exist on all objects and may lead
to Denial of Service or Code Execution under specific circumstances." Read at
https://github.com/advisories/GHSA-p6mc-m468-83gw

Two sentences in that record are the file's spine. "If the property identifiers are user-supplied" is the precondition, and
it is the thing a lane has to establish before writing anything: find the call, find the input, show that the key reaches
it. And "may lead to Denial of Service or Code Execution under specific circumstances" is the vendor being honest that the
pollution is not the impact - the sink is. A report that stops at "I polluted Object.prototype" is answered with that
sentence.

The advisory also links the disclosure that produced it, HackerOne report 712065, which is the pattern this class follows
in practice: the library's fix is the citation, and the application-level finding is a second report that names the sink.

## THE TEST

1. **Establish the version and the vulnerable function first, from the code you can see.** Read the bundle or the
   `package.json` the application ships. `lodash` 4.17.15 in a bundle is a lead; the version string in the artifact is what
   makes it a fact.
2. **Find the path from input to the function.** The key has to come from the request or the URL, not from a constant. Write
   the call site into the artifact with the parameter that carries the key. If the key is not user-supplied, the class is not
   reachable, whatever the version.
3. **Send the smallest polluting payload and observe the object, not the effect.** In a browser: set a marker property and
   read it back from an unrelated object (`({}).polluted === 'yes'`). On a server: the same, through a response that renders
   an unrelated object, or through a second request whose behaviour changed. One marker, one read.
4. **The control that rules out a fixed library.** The same payload against a path you know is patched (a second endpoint on
   the same version, or the documented safe call), and against a merge that filters `__proto__`. If the marker appears in
   both, the marker is arriving some other way - a shared global, a cached response - and nothing has been measured.
5. **Then find the sink, and stop at the sink's own boundary.** For a browser, a gadget: a library that reads a property it
   did not get, and a DOM sink behind it. For a server, a spawn or a require whose options object is read after the
   pollution. Prove the sink with the least destructive effect available - a benign command, a callback to a host you
   control, a read that changes an authorization answer for your own account only.
6. **Do not leave the process polluted.** On a server, a polluted property persists. Record what you set, and prefer a
   property that the application does not read so the pollution cannot affect other users while you test.

**Three outcomes, and the skill uses these three words.** **Closed** means a user-supplied key reached the prototype, with
the marker read back, the version, the call site and the sink named. **Clean negative** means the key is filtered, the
version is patched, or the input does not reach the function, and the artifact shows which of the three. **Unmeasured,
blocker named** means the version cannot be established from the outside or the merge runs in a context you cannot observe,
and the blocker is written down.

**Artifact the attempt carries.** The library and version with where it was read, the call site and the parameter carrying
the key, the payload, the marker's read-back, the control's result, the sink and the least destructive proof of it, and the
statement of what you left set in the process.

**Stop condition.** One marker read back from an unrelated object, one control refused, one sink named. No destructive
command, no persistence left beyond the marker, and no attempt to pollute a shared production process in a way another
user could feel.

## THE CONTROL

- **The marker read from an unrelated object.** The only proof that the prototype, rather than the object, was written.
- **A patched path on the same version.** Separates "the library is vulnerable" from "this call reaches it".
- **A merge that filters `__proto__`.** The control for the claim that the filter is missing.
- **The sink's own preconditions.** A gadget that is not present on the page, or a spawn that validates its options, means
  the pollution is real and the impact is not, and the artifact says which.

## FALSE POSITIVES

- **A vulnerable library version with no path from input to the function.** Most of the ecosystem, and not a finding.
- **A payload that pollutes and shows nothing else.** Denial of service is a claim that needs the crash.
- **A browser-side pollution that dies with the page and reaches no gadget.** Hardening note.
- **`__proto__` in a JSON body rejected by the parser.** The parser is the filter; check it before claiming the merge.
- **A server-side pollution in a request-scoped clone** where the prototype is not shared.
- **A version number read from a CDN URL** rather than from the bundle the application actually serves.

## WHAT IT PAYS

On a server, it pays as code execution when the sink is a spawn or a require, and as an authorization bypass when the sink
is a permission read - both are high, and both need the sink proven. On a client, it pays as DOM XSS through a gadget, and
the price is the XSS price on that page (`playbooks/dom-xss.md`'s market). Where the effect is a crash, it pays as denial
of service, which most programmes rate low. Where nothing but the marker is proven, it pays nothing, and the honest report
says the library is vulnerable and the application is not reachable.

## BENCHMARK

Accepted:

- The library, the version, where the version was read, and the vulnerable function.
- The call site with the user-supplied parameter that carries the key.
- The marker read back from an unrelated object, and the control that refused.
- The sink named with the least destructive proof of it.

Rejected:

- "Vulnerable to prototype pollution" with a library version and nothing else.
- A payload with no read-back.
- A denial-of-service claim with no crash.
- A pollution demonstrated on a path that filters `__proto__`.
- A destructive command run to prove a spawn sink.
- A severity argued from the CVSS of the library advisory rather than from the sink in this application.

## SOURCES

- [S1] https://github.com/advisories/GHSA-p6mc-m468-83gw - CVE-2020-8203, prototype pollution in lodash, published
  2020-07-15, high: `pick`, `set`, `setWith`, `update`, `updateWith` and `zipObjectDeep` modifying `Object.prototype` when
  property identifiers are user-supplied, affected 3.7.0 to before 4.17.19, with the denial-of-service and code-execution
  caveat quoted in this file. Read 2026-12-10.
- [S2] https://hackerone.com/reports/712065 - the disclosure linked from that advisory, cited as the route from a library
  fix to an application finding; not read at source on 2026-12-10 and therefore not used as this file's case.
- [S3] https://github.com/cure53/DOMPurify/security/advisories/GHSA-r47g-fvhr-h676 - the sanitizer bypass that depends on a
  clobbered property name, cited in full in `playbooks/dom-clobbering.md` as the markup-side sibling of this class.
