---
name: http-parameter-pollution
description: Use when two components in front of the application each parse the same request - a WAF, a proxy, a framework, a filter - and the question is which one the gate reads and which one acts, when a parameter appears twice.
triggers: [http parameter pollution, hpp, duplicate parameter, parameter smuggling, duplicate filename, content-disposition, waf bypass, last wins, first wins]
class: [axis gap: bypass and chains; CWE-235 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/upload-parser.md, playbooks/waf-evasion.md, playbooks/edge-vs-app.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# http-parameter-pollution

## WHEN TO USE

- A request passes through more than one parser before it acts: an edge WAF, a reverse proxy, a framework router, a security filter, and then the handler.
- The application has a parameter whose value decides something: a tenant or account id, a role, a filename, an amount, a price, a redirect.
- A filter in front of the application inspects a parameter that the handler also reads.

## THE PRIMITIVE

Two parsers, one request. When a parameter appears twice, every parser has to choose one, and the HTTP specifications do not say which. Some keep the first, some keep the last, some join them with a comma, some reject. The class is the disagreement: **the gate reads one value and the sink uses the other**, so a filter can pass a request it believes is safe while the application acts on a value it never saw.

The artifact is one request in which two components demonstrably resolved the duplicate differently, plus the downstream effect of the value the gate did not check. Not the duplicate itself: a duplicate that both sides resolve the same way is a curiosity.

## THE REAL CASE

**GHSA-36hh-x5p5-jgc8, `@hapi/content` before 6.0.2, High 7.7, published 2026-05-20.** The advisory's own description: "The two parsers resolved duplicates inconsistently and silently: `Content.disposition()` retained the last occurrence of each parameter. `Content.type()` retained the first occurrence of charset and boundary. Either behavior creates a parameter-smuggling primitive when another component in the request-processing chain (a WAF, reverse proxy, security filter, or alternate parser) resolves duplicates the opposite way." The primary attack vector it names is the one worth carrying into every upload test: an upload filename allowlist bypass, with the example header

`Content-Disposition: form-data; name="file"; filename="safe.txt"; filename="shell.php"`

Patched in 6.0.2, and the documented workaround is to validate headers for duplicates before or after parsing. Read at
https://github.com/hapijs/content/security/advisories/GHSA-36hh-x5p5-jgc8

This is the class stated in a library rather than in a deployment, which is why it is the file's spine: the vulnerable component is a parser whose contract is "pick one", and the finding lives wherever the other component picks differently.

## THE TEST

1. Name the components in order, from the response headers and the behaviour: CDN, WAF, load balancer, framework, filter, handler. Record which one you believe is gating.
2. Choose the parameter that decides something - tenant id, filename, role, amount - and send it once, as the control. Record the gate's decision and the handler's action.
3. Send the same parameter twice with the same value. If the response differs from the control, the duplicate itself is being mishandled and that is the first fact.
4. Send it twice with two different values: the safe one first, then the unsafe one, and then the reverse. One of those orders tells you which component reads first and which last.
5. Vary the carrier, because each parser has its own: query string, `application/x-www-form-urlencoded` body, multipart part headers, cookies, JSON duplicate keys, and the same parameter in both the query and the body.
6. The positive is the pair: the gate's answer showing it evaluated the safe value, and the handler's effect showing it used the other one - a file stored under the second name, an object read from the second tenant, a price taken from the second amount.
7. Prove the effect with the least harmful action available: the stored filename in the response, the object's id in the body, a value you can undo. Then stop.

**Artifact the attempt carries.** The single-parameter control, the duplicated request with both orders, the gate's recorded answer, and the downstream effect of the value it did not read.

**Stop condition.** One parameter, one duplicate pair, one downstream effect you can undo. Never an upload that executes, never a cross-tenant write, and never a second attempt after the first effect is visible.

## THE CONTROL

- **The single-parameter request.** The gate blocks it or the handler acts on the safe value; that is the behaviour the duplicate is measured against.
- **A duplicate with identical values.** If nothing changes, the application tolerates duplicates, and the smuggling needs a second, different value.
- **The framework rejecting duplicates** with a 400. That is the fixed behaviour, and it closes the arm.
- **The gate's own words.** A WAF block page, a 403 with a reference number, or a pass-through: recorded verbatim, because the claim is about which value it read.

## FALSE POSITIVES

- **A duplicate both components resolve the same way.** No disagreement, no class; the duplicate is noise.
- **A parser that rejects duplicates outright.** The 400 is the fix, not a failure of the test.
- **JSON duplicate keys where the parser errors**, which is the strict behaviour rather than a bypass.
- **A parameter the handler never reads.** The gate may read it and the sink may ignore it; nothing is smuggled.
- **A duplicate that produces the same downstream effect as the single parameter.** Same outcome, no bypass.
- **A gate answer read as the handler's answer.** On this estate that distinction already cost two lanes: a 403 with an Akamai reference number was read as adaptive throttling and written into two lanes' files, and the variable turned out to be the user-agent (`playbooks/INDEX.md`, gap list item 2). The same mistake, one value further in, is reading the WAF's decision as the application's.

## WHAT IT PAYS

It pays as a filter bypass with the filter's own cooperation: an upload allowlist that checks the first filename and a handler that writes the second, a tenant check that validates the first id and a query that uses the last. The library case above is High 7.7 on a filename alone.

On this estate the question "which component answered" is already the estate's own hard-won lesson - `playbooks/edge-vs-app.md` exists for it - and this file is that lesson applied to two values inside one request instead of two components behind one path.

## BENCHMARK

Accepted:

- The control request, the duplicated request in both orders, and the gate's answer for each.
- The downstream effect, named, with the value the handler used.
- The component order, from headers and behaviour.

Rejected:

- "Duplicate parameter accepted", with no downstream effect.
- A gate block page filed as a bypass.
- A duplicate with identical values.
- An effect that cannot be undone or that wrote another user's data.
- A claim about which parser read first, with no order test.

## SOURCES

- [S1] https://github.com/hapijs/content/security/advisories/GHSA-36hh-x5p5-jgc8 - `@hapi/content` before 6.0.2, High 7.7, published 2026-05-20: `Content.disposition()` keeping the last occurrence against `Content.type()` keeping the first, the parameter-smuggling primitive when another component resolves duplicates the other way, the duplicate-`filename` upload bypass, and the patch and workaround.
- [I] Estate: `playbooks/INDEX.md` gap list item 2, the Akamai 403 that was read as throttling and written into two lanes' files before the user-agent turned out to be the variable. Measured 2026-12-10.
