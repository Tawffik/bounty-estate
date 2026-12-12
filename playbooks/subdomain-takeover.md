---
name: subdomain-takeover
description: Use when a name in scope resolves to a provider that no longer holds a claim on it - a CNAME into a Pages, Heroku, S3-website or CDN target that answers "no such app", or an A record on a released cloud IP - and the question is who can claim it, and what the name carries.
triggers: [subdomain takeover, dangling cname, dangling dns, github pages, heroku, s3 website, azure websites, fastly, unclaimed bucket, released elastic ip, ns takeover]
class: [axis gap: infrastructure, cloud and recon; CWE-350 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/host-header-injection.md, playbooks/open-redirect.md, playbooks/cloud-storage.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# subdomain-takeover

## WHEN TO USE

- A name in scope resolves, through a CNAME chain, to a provider whose own page for that target says the app, site or bucket does not exist.
- A name resolves to an IP that now presents a certificate naming a different company.
- The scope file itself mentions decommissioned, retired or dangling names, which is a map of where to look and, sometimes, a list of what you may not touch.

## THE PRIMITIVE

Control of a name is split between the DNS record and the provider that the record points at. The provider grants the name to whoever completes its own onboarding first, and it does that without asking the DNS owner. So a record that outlives the resource is a claim ticket lying on the ground, and the finding is not the dangling record: it is the provider's own page serving content under the organisation's name.

Two shapes, one primitive. The **CNAME into a lapsed claim** (GitHub Pages, Heroku, an S3 website endpoint, Azure websites, a CDN distribution) needs the provider to release the name while the record still points at it. The **released IP** needs the address to go back into the cloud's pool, where anyone can hold it, and it is latent until someone does. The artifact differs by shape: for the first, the provider's page with your marker on the organisation's name; for the second, the certificate and the current holder of the address.

## THE REAL CASE

**HackerOne #2085260, "Takeover of hackerone.engineering via Github", reported by m0chan, 2023-07-26, disclosed 2023-07-31.** HackerOne's own summary: the researcher "was able to takeover https://hackerone.engineering after a small window of misconfiguration (~10 minutes) introduced by us, where GitHub released the CNAME hold whilst the DNS records were still pointing towards GitHub, allowing them to claim the domain in their own repository." The fix was GitHub Domain Verification for the host, and the Pages domain was transferred back. Triage moved it from high (7.0) to medium (5.9); the asset was neither in nor out of scope, so there was no bounty table, and the programme paid a bonus without a bounty. HackerOne confirmed no malware was hosted while it was live. Read at
https://hackerone.com/reports/2085260

**HackerOne #1112679, "Dangling cloud instance at vpn.inverselink.com", reported by Ian Carroll, 2021-02-27, disclosed 2021-03-11.** The name pointed at `54.202.130.246`, which was serving a certificate for `*.workdaysuv.com`. The report's own dig and curl are in the record. When triage could not reproduce it, the reporter's follow-up is the most useful paragraph in either report: the address was no longer Workday's, it was either another customer's or back in AWS's free pool, and "it's not possible for it to be controlled by HackerOne at this point". HackerOne's infrastructure team deleted the record; severity went from medium to low, the bounty was $500, and the reason for the downgrade was stated: a quick audit found the most critical services under the domain had cookies correctly scoped, and the VPN hostname had been retired with its credentials regenerated. The reporter accepted the assessment and noted the theoretical impact on any old VPN client that still tried to connect. Read at
https://hackerone.com/reports/1112679

The pair is worth more together than either alone: the first shows a takeover completed in a ten-minute window and paid as a bonus; the second shows a dangling record that was real, unclaimed, and worth $500 because everything the name could have carried had already been retired. Severity in this class is a property of what the name carries, not of the dangling record.

## THE TEST

1. Build the candidate list and record where each name came from: the scope file, certificate transparency, the bundle, a DNS pass. A name with no recorded source is not a candidate.
2. Resolve each name to its terminal target and record the full chain: `dig +short <name>`, `dig CNAME <name>`, then the target's own A record. Classify the provider from the target's suffix, not from the organisation's story about it.
3. Test one **known-good** name first, one whose target still belongs to the organisation. The provider's page for that target shows the organisation's app. That is the control that makes the next step readable.
4. For each candidate, fetch the target directly, not through the name, and record the exact body and status: the provider's "repository not found", "no such app", `NoSuchBucket`, or its parking page.
5. Where the target answers a provider's not-found page, the name is dangling. Write the report from that fingerprint. Claiming the name is a second, separate decision.
6. Claim only if the programme's scope covers the provider and its policy allows it, and then with a static marker page that names the finding and nothing else. Remove it when the report is acknowledged or after the programme's stated window.
7. For the IP shape, record who holds the address now (RDAP), the certificate presented, and whether the certificate names the organisation or a third party. Do not attempt to acquire the address.
8. Stop at one fingerprint and, if permitted, one claim. Report the chain, the provider page, and what the name carries: cookies scoped to the parent domain, mail, VPN clients, OAuth redirect URIs, CORS origins.

**Artifact the attempt carries.** The resolution chain, the provider's own not-found page fetched at the target with its status and body, and the known-good name's provider page as the control.

**Stop condition.** One name, one fingerprint, and a claim only with a static marker where the programme allows it; never content that could deceive a user of the real name, never a cookie or credential capture, and the marker removed on the report's schedule.

## THE CONTROL

- **A known-good name whose target still belongs to the organisation** shows the provider serving the real app. Without it, a not-found page cannot be told from a provider that serves not-found pages for everything.
- **The target's own answer, fetched directly.** Through the name, a CDN or a proxy may answer for a target that no longer exists; at the target, the provider's own body is the fact.
- **The provider's page names the target you resolved.** A "repository not found" page for a different target than the one in the chain is a redirect or a default vhost, not a dangling claim.
- **The certificate on the IP names the organisation** for a live takeover; a third-party name means the address has already been reallocated and the record is dead rather than claimable.

## FALSE POSITIVES

- **A wildcard DNS record.** Every name answers, every name looks claimable, and none of them is a record the organisation maintains. Resolve the apex first and check for `*`.
- **A provider page that is a 404 for a path** while the app exists at another path. Fetch the target's root.
- **A name pointing at a domain someone else owns.** A parked page is not a dangling claim; the owner is the parking company.
- **An IP the organisation still holds**, where the certificate belongs to a shared CDN or a hosting provider's default vhost.
- **A CNAME into a provider the organisation never used.** Someone else's record is not their exposure, and filing it is filing on a stranger.
- **A dangling name whose every carrier has been retired.** That was the second case above: real, and worth $500 rather than $5,000, because the cookies were scoped and the hostname had been replaced.
- **An out-of-scope dangling name.** Some programmes list decommissioned hosts as out of scope explicitly; on this estate `programmes/doctolib/READINESS.md` does, so the class is closed there by policy and not by absence.

## WHAT IT PAYS

It pays as a chain, and its price is set by what the name carries: cookies scoped to the parent domain (session theft across every sibling), OAuth redirect URIs, CORS origins, mail (SPF and DKIM), and VPN or client credentials. A bare marketing name on a provider page pays a bonus or a few hundred dollars, which is what the two cases above show at $500 and a bonus.

On this estate the class is a scope question before it is a technical one. `programmes/doctolib/READINESS.md` lists decommissioned and dangling hosts as out of scope, and `programmes/doctolib/ATTACK-PLAN.md` already states the evidence rule: a CNAME can point anywhere, and "a dangling one is the takeover case, not a live host". Measured 2026-12-10.

## BENCHMARK

Accepted:

- The resolution chain, the provider's not-found page at the target, and the known-good control.
- What the name carries: cookie scope, redirect URI, mail, client configuration, with the reading that shows it.
- For a claim, the marker page and the timestamp, plus the removal.
- For a released IP, the certificate and the current holder.

Rejected:

- "This CNAME looks dangling", with no provider page.
- A wildcard answer read as a claim ticket.
- A parked domain filed as the organisation's record.
- A takeover claimed and left live.
- A name the scope file lists as out of scope.

## SOURCES

- [S1] https://hackerone.com/reports/2085260 - HackerOne, reported by m0chan, 2023-07-26: a GitHub Pages CNAME hold released for about ten minutes while DNS still pointed at GitHub, the domain claimed in the researcher's own repository, high 7.0 lowered to medium 5.9, bonus without bounty, Domain Verification as the fix.
- [S2] https://hackerone.com/reports/1112679 - HackerOne, reported by Ian Carroll, 2021-02-27: `vpn.inverselink.com` pointing at an AWS address serving a Workday certificate, the failed reproduction, the address already reallocated, the record deleted, medium lowered to low and $500, with the cookie-scope audit as the stated reason.
- [I] Estate: `programmes/doctolib/READINESS.md` (dangling hosts out of scope) and `programmes/doctolib/ATTACK-PLAN.md` (a CNAME alone is not evidence; a dangling one is the takeover case). Measured 2026-12-10.
