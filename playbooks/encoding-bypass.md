---
name: encoding-bypass
description: Use when a value is checked in one encoding and used in another - a path or redirect validated before it is decoded, a filter that sees %252e%252e where the server sees .. - and the question is how many times each component decodes.
triggers: [encoding bypass, double encoding, url encoding, percent encoding, hex encoding, path traversal, redirect bypass, decode twice, cwe-177]
class: [axis gap: bypass and chains; CWE-177 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/path-traversal.md, playbooks/open-redirect.md, playbooks/waf-evasion.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# encoding-bypass

## WHEN TO USE

- A path, a filename, a redirect target or a hostname is validated by one component and decoded by another.
- A single-encoded payload is blocked and the question is whether a second layer of encoding is decoded somewhere downstream.
- A proxy, a gateway or a framework sits between the request and the code that uses the value.

## THE PRIMITIVE

Encoding is a layer, and every component in a request chain decodes a different number of times. Validation performed on the encoded form is validation of a string that is not the one the sink will use, so the class is arithmetic about layers: the filter decodes once and rejects `%2e%2e%2f`, the framework decodes twice and sees `../`.

The artifact is one request whose encoded form passes the check and whose decoded form reaches the other resource, with both readings recorded: what the filter evaluated, and what the sink received. The second reading is the effect, never the string.

## THE REAL CASE

**CVE-2022-3782, GHSA-g8q8-fggx-9r3q, Keycloak before 20.0.2, patched in 20.0.2, High, published 2022-12-13.** The advisory's description: "Keycloak does not properly validate URLs included in a redirect. An attacker could construct a malicious request to bypass validation and access other URLs and potentially sensitive information within the domain, or possibly conduct further attacks." The advisory carries two weaknesses, and the pair is the class: CWE-35, path traversal through doubled triple-dot-slash sequences, and CWE-177, improper handling of URL encoding, hex encoding specifically. The title states the mechanism: path traversal via double URL encoding. Read at
https://github.com/keycloak/keycloak/security/advisories/GHSA-g8q8-fggx-9r3q

An authentication server is the right place for this case to sit, because the value being validated is a redirect target and the consequence of getting it wrong is a session or a token moving to a host the validator approved.

## THE TEST

1. Find the value and the layers: which component validates it, which one decodes it, and how many times each. The component order comes from the response headers and the behaviour, not from the documentation.
2. Baseline with the plain form: `../` in the path, or the other host in the redirect. Record the refusal. That is the control the whole test is measured against.
3. Encode once and record: `%2e%2e%2f`, `%2f`, the host percent-encoded. A refusal here is the filter working at one layer.
4. Encode twice and record: `%252e%252e%252f`, `%252f`. The positive is the double-encoded form succeeding where the single-encoded one failed.
5. Confirm what the sink received by its effect: the file returned, the directory listed, the host redirected to, the path served. Do not infer the decode from the response body's echo.
6. Stop at one effect. Record the three requests - plain, single, double - as one table, because the comparison is the finding.

**Artifact the attempt carries.** The plain, single-encoded and double-encoded requests with their responses, the component order with the evidence for it, and the sink's effect for the one that succeeded.

**Stop condition.** One value, one double-encoded request, one effect you can undo. No traversal beyond the first directory, no redirect that lands on a host you do not control, and no second encoding layer after the first success.

## THE CONTROL

- **The single-encoded form refused.** That is the filter working at its own layer, and it is what makes the double-encoded success meaningful.
- **A benign double-encoded value.** `%2541` for `A` resolving to the same resource as `A` proves the double decode happens without any traversal, which separates "decodes twice" from "the payload is wrong".
- **The fixed version**, which refuses both forms, or a component that decodes exactly once.
- **A second path that the same component serves normally**, so a 404 is about the payload and not about the route.

## FALSE POSITIVES

- **A component that decodes once and rejects the rest.** Both forms refused; the arm is closed.
- **A gateway that normalises every layer** before the rules run, which is the fix stated as a behaviour.
- **A 200 that is the SPA catch-all** rather than the other resource. Read the body, not the status.
- **A redirect that lands on a host you already control** by another route, which proves nothing about the validator.
- **A difference in the error message** between the plain and encoded forms, read as a bypass. The effect is the proof.

## WHAT IT PAYS

It pays as the difference between a blocked probe and a reportable one, which is why it belongs beside `playbooks/waf-evasion.md`: the same divergence that lets a payload through also lets a path escape. Keycloak's case is High on a redirect, and the class is worth a file because most of this estate's targets sit behind a CDN that decodes before the application does.

## BENCHMARK

Accepted:

- The three-request table: plain refused, single refused, double accepted, with the effect.
- The component order, with the header or behaviour that establishes it.
- The sink's decoded value, shown by the effect.
- The benign double-encoded control.

Rejected:

- "Double encoding works", with no effect at the sink.
- A payload that the sink rejected for another reason.
- A 200 catch-all read as the other resource.
- A traversal beyond the first directory.
- A claim about layers with no component order behind it.

## SOURCES

- [S1] https://github.com/keycloak/keycloak/security/advisories/GHSA-g8q8-fggx-9r3q - Keycloak before 20.0.2, patched 20.0.2, High, published 2022-12-13: redirect URLs not properly validated, bypassable to reach other URLs within the domain, CWE-35 with CWE-177, titled path traversal via double URL encoding.
