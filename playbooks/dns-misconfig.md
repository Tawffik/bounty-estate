---
name: dns-misconfig
description: Use when the question is not one name but the delegation above it - an NS set pointing at a provider that no longer holds the zone - and what taking that zone would give: every name under it, and the mail authentication on the apex.
triggers: [dns misconfiguration, dangling ns, ns takeover, zone takeover, delegation, lame delegation, mx record, spf, dkim, dns hijack, soa]
class: [axis gap: infrastructure, cloud and recon; CWE-350 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/subdomain-takeover.md, playbooks/host-header-injection.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# dns-misconfig

## WHEN TO USE

- A subdomain's NS records point at a provider whose zone for that name no longer exists.
- The parent zone delegates a name to a set of nameservers that answer nothing for it.
- The question is what controls the apex's mail: MX, SPF, DKIM and DMARC records that a zone takeover would rewrite.

## THE PRIMITIVE

A record grants one name; a **delegation** grants the whole zone. When the parent zone says "for this name, ask these nameservers", whoever controls the zone at those nameservers controls every record under it: every A, every CNAME, every MX, every TXT that carries SPF and DKIM, and every certificate-issuance CAA. So a dangling NS delegation is a strictly larger finding than a dangling CNAME, and it is the same failure mode one level up: the record outlived the resource.

The artifact is the parent's own answer plus the provider's answer for the zone. The parent names the delegation; the provider either serves the zone (control) or has no zone by that name (finding).

## THE REAL CASE

**HackerOne #748647, reported by kcho on 2019-11-30, recorded in GitLab's own infrastructure issue #8544, "services.gitlab.com zone takeover".** GitLab's issue quotes the report directly: "the domain contains a dangling NS pointer, so we can do a NS takeover by registering the domain as a zone in the DNS server", and then the resolution output that shows it - `services.gitlab.com. is dangling`, with authorities `ns-cloud-a1.googledomains.com`, `ns-cloud-a2` and `ns-cloud-a3`, the Google Cloud DNS nameservers, for a zone that no longer existed at that provider. Read at
https://gitlab.com/gitlab-com/gl-infra/infrastructure/-/issues/8544

The record is worth reading for the form of the evidence as much as the finding: the proof is a `dig` output with the authority section in it, and the finding is a sentence about what could be registered. No content was served, no certificate was issued, and the whole report is one query and its interpretation.

## THE TEST

1. From a public resolver, ask the parent for the delegation: `dig +short NS <name> @8.8.8.8` and `dig NS <name>` for the authority section. Record both answers with the resolver named.
2. For each nameserver in the set, ask it for the zone directly: `dig SOA <name> @<ns>`. Record the status and the SOA.
3. Read the three answers: an SOA that names the zone means the delegation is live and the arm closes; `REFUSED`, `SERVFAIL` or an empty answer from every nameserver in the set means the delegation is dangling.
4. Check the apex as well as the name: MX, TXT (SPF, DKIM selectors, DMARC) and CAA. A zone takeover would rewrite these, and their presence is what raises severity.
5. Compare the provider in the NS set against the provider the organisation uses elsewhere on the same domain. A single name delegated to a provider that appears nowhere else is the candidate shape.
6. Stop at the reading. Registering the zone is a separate decision that needs the programme's scope and the provider's terms, and the report does not need it: the dangling delegation is the finding.
7. Record partiality: which resolvers answered, which timed out, and whether the parent's own nameservers were reachable from where you ran the query.

**Artifact the attempt carries.** The parent's NS answer with the resolver named, each nameserver's own answer for the zone, and the apex records a takeover would control.

**Stop condition.** Queries only. No zone is registered, no record is changed, and no mail is sent to an address the delegation would let you create. The report stands on the delegation answer alone.

## THE CONTROL

- **A name whose nameservers answer the zone.** The SOA names the zone, the delegation is live, and that is what a correct configuration looks like beside the candidate.
- **The organisation's other subdomains** delegated to the same provider, where the zone exists. If those answer and this one does not, the difference is the finding.
- **A lame delegation**, where the nameserver is authoritative for the parent but not for the child: a configuration smell, not a takeover, because nobody outside can claim it.
- **A resolver that cannot reach authoritative servers.** On this estate that constraint is recorded: the aswatson pass noted DNS came from the local resolver only and direct queries to the authoritative nameservers were blocked (`programmes/aswatson/04-evidence/preprod-exposure-2026-12-07.md`, 2026-12-07). A blocked query is not an empty answer.

## FALSE POSITIVES

- **A delegated subdomain the organisation still controls at the provider**, where the zone exists and only the name looks unusual.
- **A transient `SERVFAIL`** from one nameserver, read as an empty zone. Ask all of them, twice.
- **A wildcard answer** for any name under the parent, which makes a delegation look present when it is inherited.
- **A retired name that no longer has any records at all**, which is an absence rather than a dangling delegation.
- **An apex outside scope**, where the delegation belongs to a parent the programme does not cover.
- **A zone that is delegated to the organisation's own secondary DNS**, which is redundancy rather than exposure.

## WHAT IT PAYS

It pays as the largest version of the takeover class: every name in the zone, plus the mail authentication on the apex, which is why a zone takeover is usually filed as critical where a single-name takeover is filed as medium. GitLab's own record treats it as a production incident rather than a bug report.

On this estate the class sits behind a measurement constraint that belongs in the record: the box reads DNS from the local resolver, and the authoritative nameservers of a CDN-fronted programme are not directly reachable, so the delegation check must be run from a public resolver and the constraint stated.

## BENCHMARK

Accepted:

- The NS set, the resolver it came from, and each nameserver's own answer for the zone.
- The apex records the delegation would control: MX, SPF, DKIM selectors, CAA.
- The comparison with a sibling name delegated to the same provider that does answer.

Rejected:

- "NS records point at a third party", with no zone query.
- A single `SERVFAIL` filed as a dangling delegation.
- A lame delegation filed as a takeover.
- A zone registered to prove the point.
- A DNS answer taken through the target's own resolver and reported as the parent's delegation.

## SOURCES

- [S1] https://gitlab.com/gitlab-com/gl-infra/infrastructure/-/issues/8544 - GitLab's own infrastructure issue, "services.gitlab.com zone takeover", quoting HackerOne report #748647 by kcho, 2019-11-30: a dangling NS pointer to the Google Cloud DNS nameservers, with the `dig` authority output as the evidence and registration of the zone as the stated consequence.
- [I] Estate: `programmes/aswatson/04-evidence/preprod-exposure-2026-12-07.md` - DNS read from the local resolver only, direct queries to the authoritative nameservers blocked. Measured 2026-12-07.
