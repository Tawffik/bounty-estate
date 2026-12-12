---
name: sqli-blind
description: Use when the parameter is injectable but nothing comes back - no error text, no result set, only a status, a length or a delay - and the question is whether one bit can be proved before the extraction turns into a data dump.
triggers: [blind sql injection, boolean, time based, oast, sleep, conditional response, length oracle]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, savers-api
feeds: [playbooks/sqli.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/sqli.md]
---

# sqli-blind

**This file owns the noise-floor measurement for the whole library.** Every other skill that needs a timing or boolean
channel points here instead of restating it. It assumes `playbooks/sqli.md` established that the parameter reaches the
query, and it answers one question: what is the smallest measurement that turns "the response differs" into a finding.

## WHEN TO USE

- `playbooks/sqli.md` step 2 or 5 produced a lead but the body carries no data: an empty list, a generic page, a 200
  either way.
- The response differs only in status, in `content-length`, in a redirect target, or in latency.
- The route is a POST whose body the application validates before the query, so the error never reaches you.
- A list route returns the same page shape for every filter value, which is the normal shape on the OCC surface
  [I, `programmes/superdrug/SYSTEM-MAP.md` section 1].

## THE PRIMITIVE

A blind injection turns the database into a one-bit channel: a different result set (boolean), a different error, a delay
(time), or a second connection the target opens to you (out-of-band). The class is the same concatenation as `sqli`; only
the read-out changes. The engineering problem is noise, because the channel carries one bit per request and the target's
own variance is worth several bits.

## THE REAL CASE

**SureCart WordPress plugin, Tenable advisory TRA-2024-44** (2024-11-05): an unauthenticated SQL injection in the `id`
parameter of the `surecart_async_webhook` admin-ajax action, where the advisory's reproduction is not an error but "the
delayed response due to this heavy request". The lesson is the one this file is built on: on a route that returns nothing
useful, the delay *is* the evidence, and the researcher had to establish that the delay was the payload and not the route.
https://www.tenable.com/security/research/tra-2024-44

Second case, for the boolean arm: **CVE-2024-5057**, Easy Digital Downloads before 3.3.1, unauthenticated SQL injection
by insufficient escaping on a user-supplied parameter, CVSS 10 per the WPScan record, which notes the researcher and the
fix version. https://wpscan.com/vulnerability/6195da7f-4da8-4e1a-b3ae-89500ef71712/

THE TEST's step 1 exists because both cases are only findings once the target's own latency has been measured without the
payload.

## THE TEST

1. **Noise floor, and this is the definition the rest of the library uses.** 10 requests with the benign value, same
   session, recording status, bytes and latency for each. Compute the range, not the mean. A channel is usable only when
   the payload's effect exceeds that range. The distribution is the artifact the attempt carries.
2. Boolean pair with a stable difference: `x' AND '1'='1` against `x' AND '1'='2`, each repeated 3 times. Usable only if
   every `1=1` run matches every other and no `1=2` run overlaps.
3. Error-based boolean where the application swallows data but not errors: `x' AND 1=CAST((SELECT 1) AS int)--` against a
   syntactically broken twin. The difference must be the error, not the value.
4. Time-based with a conditional delay: the payload delays only when the condition holds, 5 delayed runs against 5
   undelayed, and the delay must exceed the step-1 range by a wide margin.
5. Out-of-band last, and only with the estate's tooling: a payload that resolves a hostname you control, with the result
   as a DNS query. `interactsh-client` is installed on the webapp box [I, `_shared/INSTALL-webapp.md`].
6. Prove one bit end to end: the first character of the database name, or "is the current user a member of the admin
   group".
7. Record the exact request, the timestamp, the response and the measurement for the proving bit, in the same artifact as
   step 1.

**Artifact the attempt carries.** The noise-floor distribution (10 runs), the proving pair or the delay distribution with
both sides, and one extracted bit with the request that produced it.

**Stop condition.** One bit is the proof. If the proving bit needs more than 40 requests the channel is too noisy and the
honest result is a negative with the distribution attached.

## THE CONTROL

- **The undelayed twin.** The same payload with the condition inverted, in the same minute, answering at baseline
  latency. Without it a delay is weather.
- **A parameter the application ignores.** The same payload on a parameter the query does not read answers at baseline
  every time. That separates the query from the network.
- **The known-good value.** The legitimate value returns the normal page in the same session, so the route is alive while
  you measure.

The edge gate is `playbooks/edge-vs-app.md`; a refusal is not a control and this file does not re-argue it.

## FALSE POSITIVES

- **Server-side caching of the first response.** The second request in a pair returns the first one's body. Buster, and a
  different path parameter per run.
- **Rate limiting that adds latency under load.** The delay lands on the second half of every pair because it is the
  second request. Randomise the order.
- **A WAF that delays the payload and not the benign value.** That is the edge, not the database.
- **A `content-length` difference from an error page in a different locale.** Compare the body, not the length.
- **A boolean pair that differs because the value is echoed.** If the payload appears in the body, the difference is
  reflection. Strip the echoed string before hashing.

## WHAT IT PAYS

The same as `sqli`: database read. It pays slightly less in a report because the extraction is by inference and the
evidence is a distribution, which is why the proving bit has to clear the noise floor rather than merely be present.

## BENCHMARK

Accepted:

- A distribution on both sides of the condition, with the run count stated, and a delta far outside the range.
- One extracted value with the request that produced it, and the baseline it was compared against.
- An out-of-band callback that carries your identifier and arrives at a host you control, with the timestamp.
- A statement of what the channel is (boolean, error, timing, OAST) and why the other channels were unavailable.

Rejected:

- "Delayed response" with one run, or a delay smaller than the target's own variance.
- An extraction claimed without the request/response pair for the bit that proved the channel.
- A timing finding measured across different sessions, regions or times of day without saying so.
- A blind claim on a route whose ordinary response time varies by more than the claimed delay.
- Data dumped in full: triage reads a dump as an uncontrolled extraction, and the finding never needed it.

## SOURCES

- [S1] https://portswigger.net/web-security/sql-injection/blind - the three channels (conditional response, conditional
  error, time delay) and the out-of-band case; the structure of THE TEST.
- [S2] https://portswigger.net/web-security/sql-injection/cheat-sheet - the per-dialect delay functions.
- [S3] https://www.tenable.com/security/research/tra-2024-44 - the delay-as-proof case, SureCart.
- [S4] https://wpscan.com/vulnerability/6195da7f-4da8-4e1a-b3ae-89500ef71712/ - CVE-2024-5057, the unauthenticated
  WordPress shape with a named researcher and fix version.
- [I] `_shared/INSTALL-webapp.md` - `interactsh-client` and `ghauri` installed, so the OAST arm needs no new tooling.
