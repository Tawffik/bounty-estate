---
name: source-map-recovery
description: Use when a production bundle carries a sourceMappingURL or a map sits beside it - and the question is whether the map parses into a sources list, what names it hands you, and whether it is the application's code or a library's.
triggers: [source map, sourceMappingURL, .js.map, unminified, sourcesContent, webpack, vite, source disclosure, bundle]
class: [axis gap: infrastructure, cloud and recon; CWE-540 nearest]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/recon-js-and-params.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# source-map-recovery

## WHEN TO USE

- A bundle's last line carries `//# sourceMappingURL=`, or a `.map` sits beside the bundle on the same host or CDN.
- The scope or the programme's disclosure policy mentions source maps, which is a signal that someone has filed this before.
- A build artefact is published: an npm package, a Docker image, a CDN bundle.

## THE PRIMITIVE

A source map is a pointer from minified code back to the files it was built from. Its `sources` array names those files, and its optional `sourcesContent` carries them whole. So the map is not interesting as "the source was exposed"; it is interesting as **a name list you could not otherwise obtain**: internal hostnames, dev build paths, admin routes, feature flags, and sometimes documentation.

The artifact is a map that **parses as JSON with a `sources` array**, not a 200. On this estate that distinction has already cost a lane a probe set: the doctolib source-map probes returned 404, a 429, and two 200s that were the SPA's HTML catch-all, all recorded `INCONCLUSIVE` and `never_confirmed` (`programmes/doctolib/recon/extracted/info_disclosure/derived_probes.jsonl`, 2026-12-09). A body is a map when `JSON.parse` succeeds and `sources` is an array of strings; anything else is a refusal wearing a 200.

## THE REAL CASE

**HackerOne #845677, "Sourcemaps and Unminified Source Code Exposed on Pages", reported against Imgur by gennaro, 2020-04-09, disclosed 2020-05-07.** The reporter was reading the sources the pages loaded and found that `s.imgur.com` under `desktop-assets/js` carried the expected minified files, and that `s.imgur.com` under `include/js` carried "a 'minified' folder and then all the unminified corresponding source code files", referenced from the upload page, the account settings pages, the per-user pages and the messages page. The impact section is the part worth keeping: assuming the files were not deliberately public, the loss was internal confidentiality, source code theft, and internal documentation that pointed at "multiple dev builds of the site and access to the git login, VPN login" - the hosts themselves are redacted in the record. Severity was medium, 4.0 to 6.9, and the weakness recorded as generic improper access control. Read at
https://hackerone.com/reports/845677

The reporter's own hedge is the reason this case teaches the class properly: "I'm not sure if this was actually meant to be made public on purpose." A published map is not automatically a finding, and the file's first false positive is that hedge. What made it a report was the documentation and the dev builds the source pointed at, not the source itself.

## THE TEST

1. For each bundle in scope, read the last line for `//# sourceMappingURL=` and record the map URL it names. Where there is no comment, try `<bundle>.map` beside it.
2. Fetch the map and require the parse: `curl -s <map-url> | python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d.get('sources',[])), 'sources')"`. A parse failure is a closed arm, recorded as such.
3. Record the `sources` list. Note whether `sourcesContent` is present, which means the original files are in the map and no further request is needed.
4. Classify the sources: the application's own code, `node_modules` and third-party libraries, or build tooling. Only the first kind is the organisation's exposure.
5. Harvest from the sources and from `sourcesContent`: hostnames, paths, internal package names, feature flags, and comments that name environments. Each new hostname becomes a candidate for `playbooks/edge-vs-app.md` before anything is sent to it.
6. Where the sources name an internal host, resolve it and record the DNS answer only. Do not send a request to a host outside scope.
7. Stop: one map, its sources count and list, the classification, and the names it produced. Never publish the map's contents, and never treat a `node_modules` path as the organisation's code.

**Artifact the attempt carries.** The bundle URL, the map URL, the parsed `sources` count, the first and last entries of the list, and the new names with the source file each came from.

**Stop condition.** One map per bundle, parsed and counted; no request to a host the map names unless that host is in scope, and no reproduction of the source itself in the report beyond the paths that matter.

## THE CONTROL

- **A bundle whose map answers 404.** That is the correct posture and the reading that makes a 200 meaningful. Record it for the same host.
- **A map you generate yourself** from a bundle you own, to see what a real map's JSON looks like beside the target's answer. A file that parses is a map; a file that does not is HTML.
- **The SPA catch-all.** A 200 with `text/html` and the application's shell is the front end answering every path. It is a refusal.
- **A map whose sources are all `node_modules`.** The parse succeeded and the exposure is a library's, which is not the organisation's code.

## FALSE POSITIVES

- **A deliberately published map**, which is the norm for open-source bundles and many npm packages. Read the programme's policy before filing.
- **A 200 that is the SPA's HTML shell**, the estate's own 2026-12-09 failure mode.
- **A truncated body** classified as a map because the first bytes looked like JSON. Parse it whole.
- **Third-party library maps** served from a CDN: the estate's own probe set hit `pdfjs-dist` on jsdelivr and Microsoft's `msauth.net` bundles, neither of which is the target's code.
- **A map for a bundle the application no longer serves**, which is history rather than exposure.
- **A map that parses but names only the application's own public routes**, which the bundle already exposes.

## WHAT IT PAYS

It pays through what the names unlock: Imgur's report was medium on documentation and dev builds, and the class is a recon multiplier rather than a finding in itself. The most valuable output is usually a hostname the organisation believed was internal, which then belongs to a different skill.

On this estate the probe set already exists and is recorded as inconclusive, which is the honest starting point: the doctolib set tested five URLs across the target and two third parties and confirmed none. What this file adds is the parse requirement and the third-party classification that would have closed three of those five in a minute.

## BENCHMARK

Accepted:

- The parsed map, its sources count, and the specific entries that are the organisation's own code.
- The new hostnames or paths, each with the source file it came from.
- The 404 control on the same host.

Rejected:

- "Source map found", with no parse and no sources list.
- A 200 HTML catch-all.
- A library's map on a CDN.
- A map from a bundle the site no longer serves.
- Any request sent to a host the map named that is outside scope.

## SOURCES

- [S1] https://hackerone.com/reports/845677 - Imgur, gennaro, 2020-04-09: minified and unminified source trees on `s.imgur.com`, the pages that referenced them, internal documentation pointing at dev builds and git and VPN logins, medium 4.0-6.9, and the reporter's own uncertainty about intent.
- [I] Estate: `programmes/doctolib/recon/extracted/info_disclosure/derived_probes.jsonl` (five `source_map` probes, 404, 429, and two SPA catch-alls, all `never_confirmed`) and `programmes/doctolib/recon/extracted/triage/DISCLOSURE_DESK.md` section 3. Measured 2026-12-09.
