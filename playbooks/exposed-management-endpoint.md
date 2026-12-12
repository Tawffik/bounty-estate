---
name: exposed-management-endpoint
description: Use when a framework's management or actuator surface answers on the public host - /actuator, /env, /heapdump, /metrics, a custom path that looks like one - and the question is what it discloses to an unauthenticated caller and what that disclosure opens. The finding is the data the endpoint returns, not the endpoint existing.
triggers: [actuator, heapdump, env endpoint, metrics, management port, spring boot, jmx, debug endpoint, admin surface, health endpoint]
class: [axis gap: misconfiguration and exposed services; CWE-16 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/env-and-config-exposure.md, playbooks/exposed-orchestration-api.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/env-and-config-exposure.md]
---

# exposed-management-endpoint

A management surface exists so operators can see inside a running process: its configuration, its metrics, its threads, a
dump of its memory. It is built for a network where only operators reach it. When it answers on the public host, the
question is not whether the path exists but what it returns, and the highest-value answer is a heap dump - the process's
memory, which contains every credential the process was holding when it was taken.

## WHEN TO USE

- The stack is one with a management surface: Spring Boot Actuator (`/actuator`, `/actuator/env`, `/actuator/heapdump`,
  `/actuator/configprops`), a JVM with JMX or a remote debug port, a Node process with an inspector, a Django or Flask
  admin, a metrics exporter that carries labels.
- A health or metrics path answers publicly, which is the cheapest signal that the management surface is routed the same
  way: `/health`, `/healthz`, `/metrics`, `/prometheus`, `/status`.
- The framework's default management port (`8081`, `9090`, `9000`) answers on the same host as the application.
- A custom path answered where the documented one did not. A renamed actuator base path is a deliberate act and it is also
  the reason an internal scanner missed it, which is exactly the case below.

## THE PRIMITIVE

A management endpoint is an **unauthenticated read of the process's own state**, and its authorization is a network
boundary rather than a check. Move the boundary - a reverse proxy that routes everything, a service mesh that exposes the
pod, a firewall rule that was right for the old subnet - and the endpoint is public with no code change at all.

Two properties make this class worth a file. The reads are cheap and mostly non-destructive, so the test can be run
without touching anyone's data: `/env` returns property names and values, `/heapdump` returns a binary, `/metrics` returns
counters. And the payoff is out of proportion to the request: a heap dump taken while the process served a request contains
the session tokens, the database password and the API keys that request was using. The class is therefore about
**classifying what one read disclosed**, not about enumerating paths.

## THE REAL CASE

**HackerOne #862589, LY Corporation (LINE), reported by kazan71p, submitted 2020-04-29.** The programme's own summary:
"Due to insufficient access controls, it was possible to access the Spring Boot Actuator endpoints /heapdump and /env. The
/heapdump endpoint leaks data from the Java Virtual Machine, leading to disclosure of admin credentials, user tokens and a
combination of other data." Two details in that summary are the file's spine. The endpoint "was not discovered by the
internal security team due to being put on a custom path, avoiding detection through our usual means" - so a renamed base
path is not a mitigation, it is a delay. And the impact is stated as a named possibility: "potential takeover of random
LINE Official Accounts through leaked tokens/cookies". The reporter's access triggered a CSIRT warning, the access was
restricted, and the programme found no activity other than the reporter's. Read at https://hackerone.com/reports/862589

Note how the record handles the heap dump: it does not claim the tokens were used, it names what was in the dump and what
that would have allowed. That is the standard for this file's artifact - the dump is evidence, not a weapon, and the
report says what it contained without using any of it.

## THE TEST

**Before the first request, consult what already exists.** Read the programme's rules on management endpoints and on
downloading data: several programmes treat a heap dump as personal data and require you not to retain it. Then read the
estate's map for the hosts that answer with a framework signature - on this estate the storefront and pharmacy APIs are
separate origins, and a management port open on one says nothing about the other [I, `programmes/superdrug/SYSTEM-MAP.md`,
read 2026-12-10].

1. **The health signal first, because it costs one request.** `GET /health`, `/healthz`, `/metrics`, `/actuator/health`.
   A 200 with a framework-shaped body says the management surface is routed publicly. A 404 says nothing about the other
   paths - they are separate routes - so record it and move on rather than concluding.
2. **The documented paths, one request each, body shape recorded.** `/actuator`, `/actuator/env`, `/actuator/configprops`,
   `/actuator/info`, `/actuator/metrics`, `/actuator/threaddump`, `/actuator/heapdump`. Record status, content type and the
   first line of the body. `/actuator` alone lists which children are exposed, which makes the rest of the sweep unnecessary
   where it answers.
3. **The custom-path arm, which is the one the case turns on.** If the documented paths all 404, try the same children under
   a plausible renamed base (`/manage`, `/admin/actuator`, `/internal/actuator`, `/monitoring`). This is a short, fixed list,
   not a wordlist: the point is that a rename is not a control, and one or two requests demonstrate it.
4. **Read the least, and classify.** For `/env`, record property **names** and mask every value; the names alone tell you
   whether a database password, a mail credential or a cloud key is in the process. For `/heapdump`, do not download it in
   full: request it with a `Range` header for the first kilobyte to prove it is served, record the advertised size, and stop.
   If the programme's rules allow a download and the finding needs it, `strings` the dump for the property names you already
   saw in `/env` and record the count of matches, never the values.
5. **The consequence, named in the record's own terms.** "Admin credentials and user tokens were present" is a finding;
   "which accounts those tokens belong to" is the next question, and answering it means using them, which this file does
   not do. The artifact stops at what the dump contained.
6. **The retention rule.** If a dump or a property list was downloaded, say where it is and delete it when the report is
   written. A file of live credentials in a workspace is a second incident.

**Three outcomes, and the skill uses these three words.** **Closed** means an endpoint returned process state - properties,
metrics labels, a dump - and a sibling path refused, so the exposure is scoped. **Clean negative** means every path refused
or the surface is not routed publicly, with the custom-path arm recorded. **Unmeasured, blocker named** means the paths
answer only from an address you do not have, or the programme forbids the read, and the blocker is named.

**Artifact the attempt carries.** The paths requested with status and content type each, the exposed-children list if
`/actuator` answered, the property names seen with values masked, the heap dump's advertised size and whether it was
downloaded, and the consequence in the terms the record uses.

**Stop condition.** One endpoint read, one classification of what it held, and the dump not retained. No credential used,
no token replayed, no second host's management surface in the same attempt.

## THE CONTROL

- **A sibling path that refuses.** `/actuator/health` answering while `/actuator/env` refuses proves the surface is
  routed with some rules, which scopes the finding. Both answering proves neither is protected.
- **The documented path 404 with the custom path 200.** The rename, measured. It is the case's own detail and it is worth
  one request.
- **The wrong-credential request.** Where an endpoint asks for anything, send a wrong value: a refusal proves a check
  exists and that the endpoint is not simply open.
- **`/actuator` answering with an empty exposed list.** The framework is configured correctly and the children are off;
  that is a clean negative, not a lead.

## FALSE POSITIVES

- **`/actuator/health` returning `{"status":"UP"}`.** Liveness is meant to be public on many deployments; it discloses
  nothing and is not a finding.
- **`/actuator/info` with build metadata.** A version string is a lead for a CVE, not an exposure on its own.
- **A metrics endpoint with no labels carrying user data.** Counters and timings are operational.
- **An endpoint behind authentication that answers 401 with a framework body.** The control is working.
- **A heap dump that is served but empty or truncated.** The size and the magic bytes are the measurement.
- **A management surface on a host outside scope**, filed because it answered.

## WHAT IT PAYS

A heap dump is the highest-value read in this family: session tokens, database credentials and API keys in one file, which
on a consumer product is account takeover and on this estate would be customer accounts and order data. `/env` pays less
and is safer to read: property names tell you whether the process holds a credential worth pursuing. `/configprops` sits
between them. Metrics pay when their labels carry user identifiers, which happens more often than it should.

## BENCHMARK

Accepted:

- The paths with status and content type, and the exposed-children list.
- Property names with values masked, and one line per name saying what it would open.
- The heap dump's size and whether it was retained, with the retention statement.
- The custom-path result where the documented paths refused.

Rejected:

- "Actuator endpoints are exposed" with no body shape and no content named.
- A health endpoint, filed as an exposure.
- A dump downloaded and attached.
- A token from a dump replayed to prove it works.
- A finding on a host the programme excludes.

## SOURCES

- [S1] https://hackerone.com/reports/862589 - the case this file is modelled on: `/heapdump` and `/env` publicly available
  on a custom path that evaded the internal scanner, admin credentials and user tokens in the dump, and the impact stated
  as a possibility rather than a demonstrated takeover.
- [S2] https://docs.spring.io/spring-boot/reference/actuator/endpoints.html - Spring Boot Actuator's endpoint reference: the
  endpoint list, which are exposed by default, and the `management.endpoints.web.exposure.include` setting that decides it.
  The mechanism behind step 2 and the reason `/actuator` alone is a complete answer.
- [I] Candidate surfaces on this estate, read 2026-12-10: the storefront and pharmacy answers are separate origins
  (`programmes/superdrug/SYSTEM-MAP.md`), and no management path has been probed on either, so this class is unmeasured here.
