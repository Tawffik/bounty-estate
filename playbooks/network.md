# Playbook: network

**Researched 2026-12-06.** Stale when an end-to-end agentic pentest result is reproduced outside a lab, or when the surveys below are superseded.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| End-to-end autonomy of AI pentest agents | stage-level success does not establish reliable end-to-end results | [V] | https://www.mdpi.com/2624-800X/6/6/218 |
| Open limits named across the surveys | long-horizon planning, state management, standardised evaluation, safe operation | [V] | https://doi.org/10.54691/fqh3kw44 |

No public number exists for agent throughput per target in network pentesting that we could verify. Treat any vendor
figure as [R] and any internal claim as [J].


**What moved: agents do stages well and end-to-end badly, and the literature now says so plainly.**

- **The systematic review to cite:** AI agents for penetration testing, MDPI J. Cybersecur. Priv., 2026. Its central
  finding is the one that matters: stage-level success does not establish reliable end-to-end autonomy.
  https://www.mdpi.com/2624-800X/6/6/218
- **LLM-driven pentest survey**, taxonomy and open challenges: https://arxiv.org/pdf/2607.02605
- **YAML-defined workflows** (EzPentest) are the practical middle: conditional logic, loops and parallelisation declared
  in a file, so a run is reproducible. https://doi.org/10.54644/jte.2026.1971
- **The honest limits** named across the surveys: long-horizon planning, state management across stages, standardised
  evaluation, safe operation. https://doi.org/10.54691/fqh3kw44

**The trade-off.** An agent-driven run covers more hosts; a hand-run gives a chain you can defend. Use agents for coverage, humans for the chain you will actually report.

**Now outdated.** Unstructured manual recon that leaves no artefact. A scan report with no reproduction steps. Treating
an agent's chain of tool calls as evidence of a vulnerability.

**What this means for us.** Recon should produce files (`architecture.md`, host lists, a scope record) that the next run
reads, which is what our recon sheets already do badly and inconsistently.

## 2. What excellent looks like

- **Protocol-level proof.** The packet, the handshake, the header sequence. "It responded oddly" is not a finding.
- **Exact scope.** The host, the port, the path. Network work is where scope violations happen most easily and cost most.
- **Rate discipline.** A scan that degrades a service is an incident, not a test.
- **A map before a probe.** What is reachable, from where, through what, written down before anything is sent.
- **Clean capture.** Every session recorded, so the next person does not have to repeat it.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| subfinder | free, MIT (tip 2026-12-04) | passive enumeration from a large source list with no DNS brute, so it is the fast first pass | https://github.com/projectdiscovery/subfinder; `_shared/CAPABILITIES.md` section 5 | it cannot find a name that no source has published, which is most of the interesting ones |
| amass | free, Apache-2.0 (tip 2026-10-25) | active techniques on top of passive sources (DNS brute, transfer attempts, certificate graph), so it reaches names subfinder cannot | https://github.com/owasp-amass/amass; `_shared/CAPABILITIES.md` section 5 names it "deeper than subfinder alone" | slow and memory-hungry; on 1 GB it runs alone, not beside anything; measured below, it needs its datasource list wired before it does anything, and its passive mode still resolves and leaves the root domain |
| dnsx | free, MIT | resolution and record queries at scale, the step that separates a name in a list from a host that answers | https://github.com/projectdiscovery/dnsx | needs a name list, so it is a feeder, not a discovery tool |
| naabu | free, MIT | fast port discovery at recon speed | https://github.com/projectdiscovery/naabu | noisy, and it needs the scope guard before it runs unattended |
| nmap | free, NPSL licence (not OSI) | service and version detection plus NSE scripts, the only one here that says what the service is | https://nmap.org/ | too slow for an estate sweep; right for the twenty hosts that survived |
| Shodan | Membership $49 one-time (100 query and 100 scan credits a month); Freelancer $69/mo (10,000); Small Business $359/mo (200,000) | its own internet-wide banner index, including hosts that never answer us, which is how an origin behind a CDN is found | https://account.shodan.io/billing, read 2026-12-06 [V] | credits, and it is an index, not a live probe |

**Measured on our own scope, 2026-12-06.** `*.superdrug.com` is an in-scope wildcard row in `programmes/superdrug/SCOPE.md` (scope re-read 2026-12-06, out-of-scope list empty). subfinder ran with no API keys. amass ran with its datasource list wired by hand (CIRCL, HackerTarget) and no API keys.

| Run | Version | Command | Time | Names for the root | Resolved | Finished |
| --- | --- | --- | --- | --- | --- | --- |
| subfinder | v2.17.0 | `subfinder -d superdrug.com -all -silent -timeout 10 -max-time 1` | 43s | 621 unique | 76 (12%), stdlib resolver, 40 threads, 5s | yes |
| amass | v5.1.3 | `amass enum -passive -d superdrug.com -timeout 1 -config config.yaml` | cut at 100s | 46 unique, 44 host-shaped | not counted | no, 752 of 1,514 tasks |

**What each found that the other missed.** 35 of amass's 46 names were already in subfinder's 621. The 11 amass-only names were mail and DNS service records (`autodiscover.n3`, `lyncdiscover`, `emailom`, a DKIM record) and one that matters: `origin-www.superdrug.com`, an origin host, which is the asset the CDN vector in this section exists to find.

**What my first two runs got wrong, and why it stays in the file.** Both returned 0 names with an empty session log, and I nearly wrote that up as "amass finds nothing out of the box". It was a configuration failure: v5 writes a `config.yaml` that points at a relative `datasources.yaml`, and with nothing wired it runs zero tasks, exits 0, and finishes in ten seconds. Zero names and did not run look identical from outside; the task count and the session log are what separate them. Wired up, amass queried DNS itself (842 DNS events, 27 GLEIF, 16 RDAP) and never touched the two passive datasources I had enabled, so this file had a second thing wrong: `-passive` in v5 still resolves, still enumerates through DNS, and still leaves the root domain through reverse DNS.

**The scope warning that came out of it.** The reverse-DNS relationships reached hosts outside our scope: `theperfumeshop.com` and `deloitte.com` both appear in that session log. Nothing was tested there and nothing was sent beyond the DNS lookups that produced the relationship, but a lane that pipes amass straight into httpx will scan outside the programme. That is the scope guard this section calls the design work, and now it has a concrete example.

**Caveats, stated rather than hidden.** No API keys on either side, which understates both tools. One domain, one day, one network. amass was unfinished at the cut, so the coverage comparison between the two stays open; what is settled is the shape of the cost, not which tool finds more in the end. The 12% is resolution, not liveness: an unresolvable name can still appear in a certificate or a redirect chain, and a resolved one can be a parking page.

**The winner, by job.** The routine sweep is the free chain, in this order: subfinder, dnsx, httpx, naabu, nmap on survivors. amass is a second pass for the records passive sources do not carry, filtered to the scope root before anything touches it. The origin-behind-CDN question is the one place a paid index pays for itself, and the cheapest entry is the $49 one-time membership, not the $69 monthly.

**The discriminator.** Is the question "what names exist" or "what does this host serve that it does not admit to"? The first is free and finishes in an hour. The second needs an index we do not own.

**Held, not named.** None of these has run. `_shared/CAPABILITIES.md` section 5 is explicit: `playbooks/network.md` names eight tools and none of them has run, and the fetch link is manual with nothing on a schedule.

**Unsourced.** No measured comparison of subfinder against amass coverage on our own targets. That amass goes deeper is the project's own claim plus our judgement, and the honest test is one wildcard scope run both ways with the name counts recorded.

## 4. References to read before working

- Nmap Network Scanning (the book, free online): https://nmap.org/book/
- PTES, the penetration testing execution standard: http://www.pentest-standard.org/
- HackTricks, network and protocol pages: https://book.hacktricks.wiki/
- IETF RFC index, for the protocol you are about to test: https://www.rfc-editor.org/
- OWASP Transport Layer Security cheat sheet: https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html
- MITRE ATT&CK, for naming technique precisely: https://attack.mitre.org/

## 5. Checklist before delivering

1. Scope and rate limits confirmed from the programme's page, in writing, today.
2. Capture saved and referenced, with timestamps.
3. The control: the same probe against a host that should refuse.
4. No DoS, no fuzzing against production, no traffic from a shared IP without saying so.
5. Findings phrased at protocol level, with the exact bytes or headers.
6. TLS and DNS findings checked against the current configuration, not a cached scan.
7. Everything reversible: no state changed on a third party.

## 6. Where our own work has fallen short

- **Nothing adopted, nothing run.** The network field has no repo, no lab, and no adopted tool. Recon stops at HTTP.
- **Recon without a network model.** The programme recon sheets list hosts and URLs; none records what is reachable from
  where, which is the thing network work actually needs.

