---
name: recon-js-and-params
description: Use when the target is a single-page app or a storefront with a bundle - the JavaScript the app ships to every visitor is its own route and parameter list, and it is cheaper to read than to guess.
triggers: [bundle, javascript, build manifest, source map, endpoints, parameters, spa, next.js, chunk]
class: [axis gap: infrastructure, cloud and recon; C68, C19]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/api-contract-first.md, playbooks/idor-object-level.md, playbooks/occ-property-exposure.md]
fed_by: [_knowledge/classes/PRIMITIVE-GAPS.md G2, G3]
---

# recon-js-and-params

## WHEN TO USE

- The target is a SPA: a framework bundle, a `_next/` build, a chunk manifest, or an app shell that renders nothing without
  JavaScript.
- You are about to enumerate paths with a wordlist, which is guessing, when the application has already published the list
  to every visitor.
- A route answers but you do not know which parameter changes its behaviour.
- The estate's gap rows apply: `_knowledge/classes/PRIMITIVE-GAPS.md` `G2` (a build manifest as a route inventory) and `G3`
  (a sitemap index as the site's own statement of its object namespaces), both now bound to `C68`.

## THE PRIMITIVE

A bundle is the application's own description of its surface, shipped to every visitor: the routes it can render, the API
paths it calls, the parameter names it sends, and often the feature flags that decide which of those are live. A build
manifest names the chunks so you do not have to crawl; a source map, when published, gives the original code back. This is
the front-end twin of `playbooks/api-contract-first.md`: the contract describes what the API publishes, the bundle
describes what the app actually calls, and the difference between the two is where hidden routes live.

On this estate the same bundle is served from more than one host: both storefronts serve identical bundle hashes, one build
with per-brand runtime configuration, which is why the call graph is identical on both and why reading one host's bundle
answers for both [I, web-front lane, 2026-12-10].

## THE REAL CASE

**HackerOne #547145, ok.ru, reported by iframe, submitted 2019-04-23, rewarded and disclosed 2019-07-23.** ok.ru's own
summary of the report: "insufficient authorization at okl.lt which allowed regular users to perform actions intended to be
accessible to administrators only. This vulnerability was aggravated by the fact that administrators-only API could be
reversed-engineered from the HTML code." The weakness field on the record reads Privilege Escalation. Read at
https://hackerone.com/reports/547145

The programme wrote the lesson itself, and it is this file's thesis in one clause: the admin API was recoverable from the
code the site ships to everyone, and the recovered route list is what made the missing authorization findable. Two
consequences for the test. The artifact is a **route and parameter list**, not a secret - nothing here needs a key to be
valuable, because the value is knowing which operations exist. And the handoff is explicit: the moment a recovered route
takes an id, or an admin-only action, the attempt moves to `playbooks/idor-object-level.md` or `playbooks/bfla-authz.md`
with the route in hand, because the bundle gave the map and a different class owns the exploit.

## THE TEST

1. Fetch the page and list the scripts it loads:
   `curl -sS https://HOST/ | grep -oE 'src="[^"]+\.js[^"]*"' | sort -u`
2. If it is a Next.js build, read the manifest rather than the HTML:
   `curl -sS https://HOST/_next/static/<buildId>/_buildManifest.js | head -c 2000` and the chunk list beside it. The build id
   is in the HTML as `/_next/static/<buildId>/`.
3. Beautify and extract endpoints from every chunk. `LinkFinder` does this with a set of regular expressions over full
   URLs, absolute paths and query keys [S1]; a plain grep for `/(api|rest|v[0-9]|occ)/` over the beautified bundle is the
   cheap version and catches most of it.
4. Extract the parameter names, not only the paths: the object literals passed to the API client, the query builders, and
   any `params` or `searchParams` construction. Those are the parameter names a scanner cannot guess.
5. Extract the runtime configuration object: base site, API base URL, feature flags, tenant ids. It names hosts and
   switches you would otherwise infer.
6. Check for source maps: `//# sourceMappingURL=` at the end of a chunk, then fetch the `.map` and read the original
   module names and any comments.
7. Diff two builds, an old one and the current one, for routes that appeared or disappeared. The estate's own record shows
   old builds are sometimes still served, which is a different finding from a route in the current build.
8. Feed the result forward: the endpoint list goes to `playbooks/api-contract-first.md`, the id-bearing routes to
   `playbooks/idor-object-level.md`, and the routes that take a field selector to `playbooks/occ-property-exposure.md`.

**Artifact the attempt carries.** The bundle and chunk URLs read, the route list with the source chunk each came from, the
parameters each route takes, and the routes that are admin-only or internal by name.

**Stop condition.** One build read, its route list extracted and de-duplicated, with the source named per route. No request
to a recovered route beyond the one that establishes it exists, and no second build until the first is written up.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **The extracted route list matches the network tab.** Load the page in a browser context and compare the requests it
  actually makes with the list you extracted. The list is only a map if the app walks it.
- **A parameter you extracted changes the response.** Send the route with and without the parameter, and read the
  difference. A name in a bundle that does nothing is dead code.
- **The manifest is the deployed build.** The build id in the manifest equals the one in the HTML you fetched, in the same
  minute.
- **The route answers through the app's own client.** A route that only answers to your curl and not to the app's request
  shape is unmeasured.

## FALSE POSITIVES

- **Minified strings that look like paths.** Vendor chunks and polyfills carry strings that resemble routes. Check each one
  against the network tab before adding it to a list.
- **Routes behind a feature flag** that is off for your tenant. They are real code and not a reachable surface.
- **Parameters that are dead code** in the current build.
- **A source map that is a 404** with an HTML body, read as "no source map".
- **An old build still served** read as a current route. Compare the build id.
- **A path in the bundle that the API does not serve**, because the bundle is shared with a different deployment.
- **A route the app calls with a token you do not hold** read as "the route is closed". That is an authorization answer, not
  a missing route; run `playbooks/edge-vs-app.md` before writing it down.

## WHAT IT PAYS

Nothing directly, and it is the cheapest hour on any SPA: it turns a wordlist into the application's own list, finds the
parameter names that make every other class testable, and finds the routes the interface hides. On this estate it is the
`C68` shape that eleven of fifteen attempts actually exercised.

## BENCHMARK

Accepted:

- The chunk URLs, and the route and parameter list with its provenance per entry.
- The routes that the rendered site never links, named as such.
- The handoff: which recovered route goes to which class, and why.
- The build identity (hash, version string) the list came from.

Rejected:

- A bundle fetched and described as "the source is exposed", with no route list.
- A secret found in the bundle, which is `playbooks/secret-scanning.md`.
- A route list with no provenance, so the next lane cannot re-derive it.
- Routes guessed from naming conventions and presented as extracted.
- A source map parsed for its module names, which is `playbooks/source-map-recovery.md`.

## SOURCES

- [S1] https://raw.githubusercontent.com/GerbenJavado/LinkFinder/master/README.md - LinkFinder: a script that discovers
  endpoints and their parameters in JavaScript files, using jsbeautifier and a set of regular expressions for full URLs,
  absolute paths and query strings, on the stated purpose that this is where hidden endpoints are found. The extraction in
  steps 1 to 4.
- [S2] https://hackerone.com/reports/547145 - the case this file is modelled on: ok.ru's own summary that the administrators-only API could be reverse-engineered from the HTML the site ships, and that regular users could then call it - the recovered route list as the finding's enabler.
- [I] Estate: `_knowledge/classes/PRIMITIVE-GAPS.md` `G2` (Next.js `_buildManifest.js` and siblings as a route inventory)
  and `G3` (a sitemap index as the site's own object namespaces), both bound to class-axis `C68` on 2026-12-09; the measured
  fact that both storefronts serve identical bundle hashes with per-brand runtime configuration (web-front lane,
  2026-12-10), which is why one host's bundle answers for both.
