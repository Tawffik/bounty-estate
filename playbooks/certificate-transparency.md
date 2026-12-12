---
name: certificate-transparency
description: Use when the target's name list is thin - the scope names three hosts and the brand has forty - and the question is which names exist at all, which of them answer, and which of them were never meant to be public.
triggers: [certificate transparency, crt.sh, ct logs, subdomain enumeration, passive recon, internal hostname, wildcard certificate, name list]
class: [axis gap: infrastructure, cloud and recon; CWE-200 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/recon-js-and-params.md, playbooks/subdomain-takeover.md, playbooks/exposed-admin-panels.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# certificate-transparency

## WHEN TO USE

- The programme's scope names fewer hosts than the brand plainly has, and the lane needs the rest of the list.
- The organisation runs its own services on subdomains: dashboards, CI, internal tooling, per-region deployments.
- A wildcard certificate is in use somewhere, and the question is which names exist under it that the wildcard hides from the logs.

## THE PRIMITIVE

Certificate Transparency is a public, append-only log of every certificate a CA issues. A certificate for a specific name publishes that name, by design, to everyone; a wildcard certificate publishes only the wildcard. So CT turns "guess a name" into "read the list", and the shape of the list is itself a fact about the organisation: which names have their own certificates, and which are hidden behind a wildcard.

The artifact is the name list with the query and date recorded, plus a classification of each name: public service, internal service, deployment host. The finding is never the list. It is the one name in the list that answers something it should not, and the CT log is only the shortest route to it.

## THE REAL CASE

**"Fun and games with certificate transparency logs", Matrix.org, Matthew Hodgson, 2019-11-06.** A researcher worked through the CT logs for `*.matrix.org`, `*.riot.im` and `*.modular.im` to identify and try to access non-public services. The blog states the outcome plainly: "this revealed a handful of internal-facing services using dedicated public TLS certificates which were accessible to the general internet - some of which should have been locked to be accessible only from our internal network." The named examples: `kibana.ap-southeast-1.k8s.i.modular.im`, a Kibana for an experimental cluster that was "exposed without authentication during deployment due to a firewall & config error" and was firewalled at 07:53 UTC the same morning, carrying no production traffic or user data; AWX deployments for the internal Modular platform, behind authentication but not meant to be public; and various semi-internal dev and test services that should have been IP-locked. The post thanks Linda Lapinlampi for notifying them, and states that no production services were compromised. Read at
https://tune-your-chat.github.io/blog/2019/11/06/fun-and-games-with-certificate-transparency-logs/

The post also names the mechanism that makes the class work, in the organisation's own words: a host with a dedicated public certificate is visible, and a wildcard hides it. That is why the first question about a brand is whether it uses wildcards, because that answer decides whether CT will produce anything at all.

## THE TEST

1. Query CT for the brand and record the exact query, the date, and the number of rows: `https://crt.sh/?q=%25.<domain>&output=json`. Use `%.<domain>` for subdomains and the apex form for the domain itself.
2. Deduplicate names, drop entries that are only wildcards, and sort the rest by shape: `admin`, `ci`, `jenkins`, `grafana`, `k8s`, `internal`, `dev`, `staging`, region and environment tokens.
3. Record the partiality: an error, a timeout, or a truncated response is a partial list, and the file says so rather than presenting it as complete. On this estate the ovhcloud pass recorded crt.sh returning 7 names for the brand with the wildcard query failing twice (`programmes/ovhcloud/TARGET-ANALYSIS.md`, 2026-12-09).
4. Cross-check with a second passive source before spending a request on any name: a second CT mirror, a host-search service, or the organisation's own published DNS. Two sources agreeing is the name list; one source is a lead.
5. Resolve each name and classify: no DNS answer (retired), an answer that belongs to a CDN (the certificate is the CDN's), or an answer that is the organisation's own service.
6. Send a request only to names inside the scope, and only through `playbooks/edge-vs-app.md` first. The CT list is a candidate list, not an authorisation to scan.
7. Stop: the name list with counts, the partiality statement, and for each name that answers, one classification. No request to an out-of-scope host, ever, even when the name looks internal.

**Artifact the attempt carries.** The CT query and date, the row count, the deduplicated name list, and the classification of each name that resolves.

**Stop condition.** Passive queries only, plus in-scope requests. A name that resolves outside scope is recorded and not touched, and the list is reported as partial whenever any query failed.

## THE CONTROL

- **A brand that uses wildcards only** yields no names, and that is a real answer: CT cannot help, and the file says so instead of reporting an empty list as coverage.
- **A known public host** of the same brand appears in the list, which proves the query works before its absences mean anything.
- **A name whose DNS no longer resolves** is retired, and its presence in the log is history rather than exposure.
- **A name that resolves to the CDN's own address** is the CDN's certificate, not the organisation's service.

## FALSE POSITIVES

- **Retired names.** The Matrix post itself notes that historical homeserver names remain in the log and leak only names that were already public in federated server IDs.
- **Names behind a shared CDN or a hosting provider's default vhost**, where the certificate belongs to the provider.
- **A name that answers only the organisation's catch-all**, which is a refusal, as the estate's own admin-path pass found.
- **A partial list read as complete**, which turns an unmeasured surface into an assumed one.
- **An internal-sounding name that is a public service**: `status`, `docs`, `support` and `api` are frequently public by design.
- **A certificate for a name the organisation does not own**, issued to a customer on a shared platform.

## WHAT IT PAYS

It pays only through what it finds: the Matrix case produced one unauthenticated Kibana and a set of internal services that should have been IP-locked, and the disclosure was a same-morning incident with no production compromise. As a recon step it is the cheapest way to turn three scope hosts into the organisation's real surface, which is why it earns a file even though the log itself is never the finding.

On this estate the pass has been run and recorded as partial: crt.sh returned 7 names for the ovhcloud brand, the wildcard query failed twice, and the attempt file states the list is partial rather than complete. That is the standard this file holds every CT pass to.

## BENCHMARK

Accepted:

- The query, the date, the row count, and the deduplicated list.
- The partiality statement with the failures named.
- A second passive source that agrees.
- For each name, one classification: retired, CDN, public by design, or the organisation's own service.

Rejected:

- A name list with no query and no date.
- A partial list presented as the surface.
- A request sent to an out-of-scope host because the name looked internal.
- A retired name filed as exposure.
- "CT shows internal hosts", with nothing resolved.

## SOURCES

- [S1] https://tune-your-chat.github.io/blog/2019/11/06/fun-and-games-with-certificate-transparency-logs/ - Matrix.org, Matthew Hodgson, 2019-11-06: a researcher reading CT logs for three brands, the unauthenticated Kibana on `kibana.ap-southeast-1.k8s.i.modular.im` firewalled the same morning, the AWX deployments and dev services that should have been IP-locked, the wildcard-versus-dedicated-certificate mechanism, and the note that no production services were compromised.
- [I] Estate: `programmes/ovhcloud/TARGET-ANALYSIS.md` and `programmes/ovhcloud/attempts/2026-12-09-soyoustart-api-sort.md` - crt.sh 7 names for the brand, the wildcard query 502 twice, the Identity parameter 404, the list recorded as partial. Measured 2026-12-09.
