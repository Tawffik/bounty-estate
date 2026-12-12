# Playbook: cloud

**Researched 2026-12-06.** Stale when the dominant cloud attack path changes away from identity, or when the major providers change their default credential and role behaviour.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Analysed cloud identities carrying excessive permissions | 99% | [R] | https://www.paloaltonetworks.com/blog/cloud-security/2026-state-of-cloud-security-report-ai-agents-cloud-risk/ |
| Organisations still classifying data manually | nearly half | [R] | https://www.paloaltonetworks.com/resources/whitepapers/posture-security-modern-cloud-stack |
| Effect of identity threat detection adoption on breaches | no reduction reported | [R] | https://www.sans.org/white-papers/2026-state-of-identity-threats-defenses-survey-how-identity-became-new-security-perimeter |


**What moved: the perimeter is non-human identity.** The attack path is no longer a misconfigured bucket; it is a token,
a service account, or an agent with permissions nobody reviewed.

- **Cloud Security Alliance, State of Cloud and AI Security 2026:** the shift is machine-to-machine identity, and the
  defender's job is governing the non-human perimeter. https://cloudsecurityalliance.org/blog/2026/03/13/the-state-of-cloud-and-ai-security-in-2026
- **Palo Alto's 2026 State of Cloud Security Report** (2,800 respondents, 10 countries): 99% of analysed identities carry
  excessive permissions, and autonomous AI is creating a new identity and visibility problem.
  https://www.paloaltonetworks.com/blog/cloud-security/2026-state-of-cloud-security-report-ai-agents-cloud-risk/
- **SANS 2026 State of Identity Threats:** adoption of identity threat detection did not reduce identity breaches, which
  is the important negative result. https://www.sans.org/white-papers/2026-state-of-identity-threats-defenses-survey-how-identity-became-new-security-perimeter
- **IBM X-Force:** attackers target the cloud ecosystem and its identities rather than the infrastructure itself.
  https://www.ibm.com/think/x-force/cloud-attacks-evolving-what-2025-trends-mean-for-defenders-2026

**The trade-off.** CSPM gives breadth in an hour and no path; manual identity tracing gives one real path and takes a day. Report the path, cite the scanner as the map.

**Now outdated.** Public-bucket hunting as a primary strategy. Reporting "permissive IAM policy" without the effective
permissions path and a proof of what it reaches. CSPM screenshot as a finding.

**What this means for us.** Cloudflare Workers and our own tokens are the realistic surface: an over-scoped API token is
the finding shape to look for in our own account before hunting anyone else's.

Covers cloud platforms and cloud security together, because in this account they are the same work: we run on
Cloudflare, Vercel, GitHub and Render, and none of it has been reviewed.

## 2. What excellent looks like

- **Least privilege proven, not assumed.** Every token, Worker secret and CI secret has a named scope, an owner and a
  rotation date.
- **Reproducible deployment.** Infrastructure described in a file, deployed by a command, rolled back by a command.
- **Blast radius known.** What a compromised token or Worker can reach, written down before something goes wrong.
- **Cost visible.** Free tiers have ceilings; a surprise bill or a suspended account is a delivery failure.
- **Logs you can read at 3am.** Request IDs, error rates, and one place that shows whether the thing is up.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Trivy | free, Apache-2.0 (tip 2026-12-03) | defects inside an artifact: image layers, IaC files, dependency manifests | https://github.com/aquasecurity/trivy; `_shared/CAPABILITIES.md` section 4 | it answers "is this artifact built badly", which is the class that pays least and duplicates most |
| Prowler | free, Apache-2.0 | hundreds of posture checks across providers, so it is the fastest way to see which of the known misconfigurations exist | https://github.com/prowler-cloud/prowler | posture output is exactly what every other hunter runs, so it is a duplicate generator [J] |
| ScoutSuite | free, GPL-2.0 | one multi-cloud configuration report from read-only credentials, useful when the target spans providers | https://github.com/nccgroup/ScoutSuite | static report, no path analysis |
| CloudFox | free, MIT (tip 2026-11-02) | enumerates AWS permissions as paths toward exploitable targets, so it answers "what can this identity reach" rather than "what is misconfigured" | https://github.com/BishopFox/cloudfox; `_shared/CAPABILITIES.md` section 4 | AWS only, and it needs credentials of some kind to say anything |
| Cartography | free, Apache-2.0 (tip 2026-12-04) | pulls the estate into a graph database so cross-asset questions become one query | https://github.com/cartography-cncf/cartography | needs memory for a real graph, which this box does not have [RENT] |
| Steampipe | free, AGPL-3.0 | SQL over cloud APIs, which is the cheapest way to ask an ad hoc question across accounts | https://github.com/turbot/steampipe | it is a query engine, not an analysis: the question is still ours |

**The winner, by job.** Identity paths: CloudFox. Artifact and IaC defects: Trivy. Cross-asset questions: Cartography, when a machine with memory exists. Posture scans: Prowler last, and only as a duplicate check on what everyone else already found.

**The discriminator.** Are we asking "is this configured badly" or "can this identity reach that data"? The first is a posture tool and the money is thin. The second is CloudFox or Cartography, and it is where cloud bounties actually pay.

**Held, not named.** No cloud tooling is held and we have no cloud account of our own in the record (`_shared/ACCOUNTS.md` lists Bugcrowd and Intigriti only). CloudGoat, the practice range, needs a real AWS account and costs real money when it leaks.

**Unsourced.** No cloud finding of ours exists to compare tools against. The claim that posture classes duplicate most is [J], from the shape of the public disclosures we read, not from a count we made.

## 4. References to read before working

- AWS Well-Architected Framework (the vocabulary reviewers use): https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html
- CIS Benchmarks: https://www.cisecurity.org/cis-benchmarks
- Cloudflare Workers limits and best practices: https://developers.cloudflare.com/workers/platform/limits/
- HackTricks Cloud: https://cloud.hacktricks.wiki/
- Rhino Security Labs blog (AWS privilege escalation paths): https://rhinosecuritylabs.com/blog/
- Google SRE Book, for reliability vocabulary: https://sre.google/sre-book/table-of-contents/
- 12-Factor App: https://12factor.net/

## 5. Checklist before delivering

1. Every secret named with its scope and where it lives (never its value).
2. Deployment is one command, rollback is one command, and both were run.
3. Free-tier limits checked against expected traffic; a quota alarm exists or the limit is written down.
4. Logs and a health endpoint exist and were read.
5. A compromised-token scenario written in three lines: what it reaches.
6. Backups exist and a restore was tested, not just scheduled.
7. No public bucket, no open admin route, no secret in a client bundle.
8. Cost and ownership recorded in the repo, not only in a dashboard.

## 6. Where our own work has fallen short

- **asas-bot and cyberos-download:** both were recovered from the Cloudflare dashboard after the fact, and neither had
  been deployed from its repo. The live worker and the source disagreed until 2026-11-29.
- **No secret inventory across Workers.** Secrets are "read from Worker env bindings", which is correct, but there is no
  written list of which binding holds what and who rotates it.
- **No cloud security review has ever run.** The tools above are catalogued in `security-stack` and none is adopted.

