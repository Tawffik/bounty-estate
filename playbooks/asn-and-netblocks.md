---
name: asn-and-netblocks
description: Use when the estate's hostnames are not the whole estate - a netblock, an ASN, a cloud provider's ranges - and the question is whether something answers on an address no name points at. This file carries no verified case: the records its queries returned belong to other classes, and it says so with the queries and the date.
triggers: [asn, netblock, ip range, bgp, whois, reverse ip, censys, shodan, origin ip, host without dns name, cloud ranges]
class: [axis gap: dorking and OSINT; no case found, recorded 2026-12-10]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/exposed-management-endpoint.md, playbooks/exposed-admin-panels.md, playbooks/dns-misconfig.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/certificate-transparency.md, playbooks/subdomain-takeover.md]
---

# asn-and-netblocks

Every hostname the programme lists is a name someone chose to publish. The addresses behind those names are a range, and a
range is bigger than the names on it. This file is about the gap - and about the fact that, as of 2026-12-10, the cases its
queries returned all belong to a class another file already owns.

## WHEN TO USE

- The programme's scope is written in hosts and CIDR ranges, and the ranges contain more addresses than the hostnames
  resolve to.
- You are looking for an origin behind a CDN, or a management interface that was never given a public name.
- A certificate transparency search or a subdomain list gave you names, and the next question is what else sits in the same
  range (`playbooks/certificate-transparency.md` is the source of that lead).
- You are deciding whether a scan of a range is in scope before running it, which is the question this file should be read
  for even when the answer is "do not scan".

## THE PRIMITIVE

The primitive is **an address space wider than the name space**. A netblock contains every address the provider allocated,
most of which have no DNS record and no published purpose. A scan of the range therefore finds services that no hostname
list would have produced, and the finding is whatever answers there.

Two properties make this the weakest file in the family. First, the discovery method is not the vulnerability: what a scan
finds is an exposed service, and `playbooks/exposed-management-endpoint.md`, `playbooks/exposed-admin-panels.md` and
`playbooks/exposed-orchestration-api.md` already own those, with cases and with the verb they do not use. Second, scanning
a range is the highest-collateral activity in the whole library - it touches hosts that may not be in scope, it is noisy,
and on many programmes it is prohibited outright. A lane that reaches for a range scan before reading the scope is
producing an incident, not a finding.

## THE REAL CASE

**No verified case found, 2026-12-10.** The queries run, verbatim:

- `hackerone report service found on netblock IP range scan exposed internal port`
- `bug bounty writeup discovered internal admin panel via ASN netblock enumeration`

What came back, and why none of it is this file's case:

- `hackerone.com/reports/288950` (HackerOne) and `hackerone.com/reports/2015554` (Mozilla) are SSRF reports where the
  server-side request reached internal netblocks. The discovery method is a request the application makes, not a scan, and
  the class is `playbooks/ssrf-cloud-metadata.md`'s.
- `hackerone.com/reports/8064` (Localize, "Numerous open ports/services") is an exposed-service report. It is a real
  record of what a range scan finds, and the exposure it describes belongs to the misconfiguration family, not here.
- `hackerone.com/reports/1409` (Factlink, "Proxy discloses internal web servers") is an information disclosure through a
  proxy, again another file's class.
- The rest of the results were recon guides and aggregator pages (`bugbounty.info`, `bugbounty.wiki`, Medium posts), which
  are not citable under this library's rule.

The honest statement is therefore narrow: **the method is real and widely used, and no published record was found in which
the netblock scan itself is the finding.** The class is recorded as a gap rather than filled with a case that belongs to
another file, and the queries above are the evidence that it was looked for.

## THE TEST

1. **Read the scope before anything else.** Hosts, CIDR ranges, excluded ranges, and the programme's stance on scanning.
   Write the scope line into the artifact. If range scanning is excluded, the test is over and the outcome is a clean
   negative with the policy line quoted.
2. **Work from published data first, and stay inside it.** The range's registration, the names that resolve into it from
   certificate transparency, and the programme's own host list. Everything here is a read of a public record; nothing is
   sent to a host yet.
3. **If scanning is permitted, start with the smallest useful probe on the smallest in-scope range.** One address, one
   port, one request, and the response recorded. A full sweep is not this file's test; it is the thing the programme's
   rules exist to prevent.
4. **When something answers, stop and switch files.** An exposed management endpoint, an admin panel, an orchestration API:
   the moment you know which it is, the class file takes over and its test, its controls and its stop condition apply. This
   file's only job is to have found the address.
5. **The control.** Request the same port on an address in the same range that the programme does not own, if any exists in
   the range you were given, or on a documented dead address. If that answers too, the range is not yours to read and the
   result is unmeasured.

**Three outcomes, and the skill uses these three words.** **Closed** means an in-scope address answered on a port no
published name pointed at, and the class file it belongs to has taken over. **Clean negative** means the in-scope range
produced no service outside the published names, or the programme's rules forbid the scan. **Unmeasured, blocker named**
means the scope was ambiguous about ranges and the question went to the programme instead of to the network.

**Artifact the attempt carries.** The scope line quoted, the range, the address and port that answered, the response's
first lines, the control address's answer, and the name of the class file that took over.

**Stop condition.** One address, one port, one answer, one class file named. No sweep beyond the single address, no service
banner grabbed, nothing exploited, and no scan run on a range whose scope line was not read first.

## THE CONTROL

- **The out-of-scope address in the same range.** Separates "this range is mine to read" from "this range answers
  everything".
- **The scope line.** Not a control on the network, a control on the report: quoted, or the report has no standing.
- **The published name for the same address.** If a hostname already points at it, the address is not new information and
  the finding belongs to whatever the hostname serves.

## FALSE POSITIVES

- **An address that turns out to belong to the CDN** rather than the programme, which is the most common mistake in this
  class and the one that produces out-of-scope reports.
- **A service on a shared host** where the programme is one tenant among many.
- **A default page from a hosting provider** with no application behind it.
- **An address that was in scope last quarter**, from a stale range list.
- **Anything found by a scan the programme prohibits**, which is a policy violation however interesting the result.

## WHAT IT PAYS

Nothing by itself, because the method is not the finding. What it finds pays at the rates of the class it finds, and the
value of this file is that it stops a lane from running the scan before reading the scope. The one thing it pays on its
own is the origin address behind a CDN when the origin answers directly with something the CDN was protecting - and even
then the report is about what the origin serves.

## BENCHMARK

Accepted:

- The scope line quoted, the range, the single address and port, and the class file that took over.
- The control address's answer.

Rejected:

- A sweep of a range presented as a finding.
- An address that belongs to the CDN or the hosting provider.
- A report produced from a scan the programme prohibits.
- "Found an open port" with no class file and no service identified.
- A range taken from a source that predates the programme's current scope.

## SOURCES

- [S1] The queries in THE REAL CASE, run 2026-12-10, and the records they returned:
  `hackerone.com/reports/288950` and `hackerone.com/reports/2015554` (SSRF to internal netblocks),
  `hackerone.com/reports/8064` (Localize, numerous open ports and services), `hackerone.com/reports/1409` (Factlink, proxy
  disclosing internal web servers). Each read as far as its public record allowed on 2026-12-10 and each attributed to the
  class file that owns it.
- [S2] https://hackerone.com/reports/924487 - the DoD Docker registry, the kind of service a range scan finds, cited in
  full in `playbooks/exposed-container-registry.md`.
