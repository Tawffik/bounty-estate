run 2026-12-10 by the web lane, our own measurement, not a public source

The run record committed at `programmes/superdrug/attempts/2026-12-10-45-cors-preflight-allowlist.md`, copied
verbatim below including its header block, so the primitive row `C70` travels with the evidence it was written from.

map_row: E14
primitive: C70
asset: api.superdrug.com
class: transport reach, not an application behaviour
date: 2026-12-10, 04:12 EET
skill: playbooks/host-header-injection.md

# Attempt 45 - the CORS preflight allow-list on api.superdrug.com

`E14` is the map row this measures the per-client half of: Akamai in front of `api.`, `www.`, `media.`, `app.` and the
Savers twins, per-path, per-client, per-egress. `C70` is the primitive added from this run,
`_knowledge/classes/PRIMITIVES.md` Part 13, and the meaningless-header control in the skill is
`playbooks/host-header-injection.md` THE CONTROL, added at r26 on 2026-12-10.

## The question

Two lanes spent time on 2026-12-10 unable to tell two refusals apart. One recorded "the forwarding header was
refused"; the other recorded "no custom header can reach this route". The bodies were identical, because neither
request had been sent. This run asks the question underneath both of them: which request headers can a page on the
storefront origin put on a request to the API at all.

## Method

`GET https://api.superdrug.com/api/v2/sd/configurations/group`, a path the estate has used as a control since 2026-12-06
(200, 51,933 B, `application/json`). One header per request, `credentials:'omit'`, `cache:'no-store'`, a cache-busting
parameter on every arm, 2.5 s between arms, serial, one session, no retry on any arm. Fifteen requests total.

The control that makes the refusals readable is the second row: a header that means nothing, `X-Probe: 1`. Without it,
"`X-Forwarded-Host` was refused" and "no custom header is allowed" are the same observation.

## Result

| # | header sent | result | reading |
| --- | --- | --- | --- |
| 1 | none (control) | `200`, 51,933 B | the transport works and the path answers |
| 2 | `X-Probe: 1` | refused, `TypeError: Failed to fetch` | a meaningless header is refused, so the refusals below are the allow-list |
| 3 | `content-type: application/json` | `200`, 51,933 B | allowed |
| 4 | `x-anonymous-consents: []` | `200`, 51,933 B | allowed |
| 5 | `occ-personalization-id: zz` | `200`, 51,933 B | allowed |
| 6 | `occ-personalization-time: 0` | `200`, 51,933 B | allowed |
| 7 | `X-Intigriti-Username: 0xtefasoliman` | refused | not on the allow-list |
| 8 | `X-Forwarded-Host: zqx7.example` | refused | not on the allow-list |
| 9 | `X-Forwarded-Proto: https` | refused | not on the allow-list |
| 10 | `Forwarded: host=zqx7.example` | refused | not on the allow-list |
| 11 | `X-Host: zqx7.example` | refused | not on the allow-list |
| 12 | `X-Real-IP: 127.0.0.1` | refused | not on the allow-list |
| 13 | `X-Original-URL: /admin` | refused | not on the allow-list |
| 14 | `X-HTTP-Method-Override: GET` | refused | not on the allow-list |
| 15 | `X-Rewrite-URL: /admin` | refused | not on the allow-list |

The allow-list is exactly four headers: `content-type`, `x-anonymous-consents`, `occ-personalization-id`,
`occ-personalization-time`.

**A preflight refusal arrives as `TypeError: Failed to fetch` and never as a status code.** No request is sent, so no
response exists to read, and any sentence of the form "the host refused the header" is describing something that did
not happen at the host.

## What this closes

1. **The programme's attribution header cannot be set from this transport.** `EDGE-ACCESS.md` carried that as an open
   gap with a proposed workaround. It is now a measured fact: `X-Intigriti-Username` is refused at the preflight, so no
   page-console fetch from the storefront origin can carry it, and the fallback is a header-editing extension or an
   intercepting proxy, neither of which is a page-console fetch.
2. **The host-header class has no transport from a storefront page on this estate.** Every forwarding header is refused
   before the request exists. That is why attempt 46 recorded nine arms as UNMEASURED(transport) rather than negative,
   and it is the difference between the two readings above: the unskilled lane's "the header was refused" and the
   skilled lane's "no custom header can reach this route" were the same event, and this run is what says so.

## What it does not close

- Other clients. A header-editing extension, an intercepting proxy, or a native client can carry any of these headers;
  this run says nothing about what the application does with them once they arrive.
- Other origins. The API's own origin answers `403 Invalid CORS request` (recorded in attempt 46), which is a different
  refusal from the same allow-list question and was not re-run here.
- Whether an allowed header is *used*. Passing the preflight means the header arrives; it says nothing about whether the
  application reads it.

## Fixture state

No account, no token, no cookie sent, nothing created, nothing changed. Fifteen `GET`s on a public configuration path,
serial and paced. The estate's 5 req/s ceiling was never approached: 0.4 req/s.

verdict: closed-negative for the forwarding family on this origin, and closed as a measured allow-list
lead: no
minutes: 6
