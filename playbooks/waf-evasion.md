---
name: waf-evasion
description: Use when a payload is blocked and the question is whether the block is the application's decision or a filter's, and where the filter and the application stop agreeing about what the request says.
triggers: [waf, waf evasion, bypass, modsecurity, crs, block page, transform, base64 decode, normalisation, 403, rule matching]
class: [axis gap: bypass and chains; CWE-693 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/encoding-bypass.md, playbooks/edge-vs-app.md, playbooks/http-parameter-pollution.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# waf-evasion

## WHEN TO USE

- A request is refused with a page that is not the application's, and the refusal names a rule, a reference number or a vendor.
- The application itself would accept the same request, which is the hypothesis every evasion test starts from.
- The request carries a value the filter must transform to inspect: base64, JSON escapes, URL encoding, comment stripping.

## THE PRIMITIVE

A filter and an application must agree about what the request says. Every transformation the filter performs to inspect a value - decode, unescape, lowercase, strip comments - is a place where the two can diverge, and the divergence is the class: **the filter inspects one value, the application uses another.**

The artifact is not a request that passed the filter. It is a request that passed the filter **and produced the application-side effect the filter exists to prevent**, with the filter's decision recorded beside it. A pass with no effect is a false positive, and it is the most common way this class is filed badly.

## THE REAL CASE

**GHSA-4j47-8qcr-jf59, OWASP ModSecurity up to 2.9.14 and up to 3.0.16, patched in 2.9.15 and 3.0.17, Moderate, published 2026-09-30.** The advisory: "`t:base64DecodeExt` (and the shared decode engine behind it, `decode_forgiven_engine` in v3 / `decode_base64_ext` in v2) discards the entire decoded output - not just the malformed portion - whenever the input contains a base64 group with a single leftover data character immediately before `==` padding (e.g. `...V==`), which can occur anywhere in the string. The transformation still reports success." So a rule that decodes a value and then matches against the decoded content sees an empty string, while the application decodes the same value normally. The record names the entry points in both engines, and it also states the control: the strict `t:base64Decode` is not affected, because mbedtls validates the whole string up front and APR truncates without ever reporting a false success. Read at
https://github.com/owasp-modsecurity/ModSecurity/security/advisories/GHSA-4j47-8qcr-jf59

That control sentence is why this case is the file's spine: the vendor itself distinguishes "the transform failed" from "the transform silently produced nothing", and the second is the bypass.

## THE TEST

1. Identify the filter and the application's answer to the same request: send a payload the filter blocks, then send a benign request through the same path to record the application's own behaviour and its headers. That pair is the control.
2. Name the transform: what must the filter do to the value before it can match a rule? Decode base64, unescape JSON, URL-decode, strip comments, lowercase, normalise.
3. Send the payload in the transform's own input form (a base64 body, a JSON string with `\u` escapes, an encoded parameter) and record whether the filter blocks.
4. Produce the divergence: a malformed or doubled encoding that makes the transform fail or empty while the application still decodes it. The advisory's shape - one extra character before padding - is a template for this step: find the transform's failure mode in its documentation or its source.
5. Prove the application's effect with the value the filter never saw. A 200 from the filter's perspective is not the finding; the effect is.
6. Stop at the first effect. Record the filter's answer and the application's answer as two columns for the same request.

**Artifact the attempt carries.** The blocked baseline, the passing request, and the application-side effect of the value the filter did not read, with the filter's own decision recorded for the same request.

**Stop condition.** One effect, one request pair. No second payload after the effect is visible, no attack against the filter itself, and nothing that depends on the payload succeeding repeatedly.

## THE CONTROL

- **The unencoded payload blocked.** The ruleset works; that is the baseline the evasion is measured against.
- **The malformed encoding with a harmless payload.** It shows the transform's failure mode without an attack, and it separates "the transform emptied" from "the payload is wrong".
- **The patched filter version**, where the same request is blocked, or the strict transform, which the advisory names as unaffected.
- **The application's own refusal of the same payload**, which closes the arm: if the application also blocks it, the filter is not the boundary.

## FALSE POSITIVES

- **A pass with no application-side effect.** The filter let it through and the application rejected it; there is no bypass.
- **A block from a second layer.** A CDN rule, a proxy rule, or a framework filter answering after the first: the payload was never evaluated by the layer you are testing.
- **An encoding the application does not decode.** The divergence exists in theory and nowhere in the request.
- **A difference caused by caching**, where the passing response is a cached copy of an earlier allowed request.
- **A filter block page read as the application's 403.** On this estate that mistake is on the shelf already: a 403 with an Akamai reference number was read as adaptive throttling and written into two lanes' files before the user-agent turned out to be the variable (`playbooks/INDEX.md`, gap list item 2). Identify the component before interpreting its answer.

## WHAT IT PAYS

It pays by converting a blocked probe into a reportable one, which is the difference between a closed cell and a finding, and it pays nothing on its own. The case above is Moderate in the filter, and its real value to a lane is the pattern: a transform that reports success while producing nothing is a bypass wherever the filter and the application disagree.

On this estate the first step is always the component: the edge is a CDN in front of most of these targets, and `playbooks/edge-vs-app.md` is the file that decides which of the two answered.

## BENCHMARK

Accepted:

- The blocked baseline and the passing request, side by side.
- The application-side effect of the value the filter did not read.
- The transform named, with its failure mode and where it was read from.
- The component that answered each request, established rather than assumed.

Rejected:

- "WAF bypassed", with a 200 and no effect.
- A payload that the application also rejects.
- A block from a second layer read as the first layer's decision.
- A cached response read as a pass.
- A claim about the ruleset version with no evidence for it.

## SOURCES

- [S1] https://github.com/owasp-modsecurity/ModSecurity/security/advisories/GHSA-4j47-8qcr-jf59 - OWASP ModSecurity up to 2.9.14 and 3.0.16, patched 2.9.15 and 3.0.17, Moderate, published 2026-09-30: `t:base64DecodeExt` discarding the whole decoded value on a malformed padding group while reporting success, the entry points in both engines, and the strict `t:base64Decode` stated as unaffected.
- [I] Estate: `playbooks/INDEX.md` gap list item 2, the Akamai 403 read as throttling and written into two lanes' files before the user-agent turned out to be the variable. Measured 2026-12-10.
