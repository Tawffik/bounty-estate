---
name: dependency-confusion
description: Use when a build resolves a package name that exists only inside the organisation - an internal name in a bundle, a package.json in a public repo, an install error - and the question is which registry answers that name, and whether the public one can be made to answer it first.
triggers: [dependency confusion, namespace squatting, internal package name, npm, pypi, rubygems, preinstall, postinstall, extra-index-url, artifactory, azure artifacts, private feed, scoped package]
class: [axis gap: infrastructure, cloud and recon; CWE-427 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/recon-js-and-params.md, playbooks/cicd-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# dependency-confusion

## WHEN TO USE

- A public JavaScript bundle contains internal `package.json` content, internal paths, or `require()` calls naming packages that are not on the public registry.
- A public repository's `package.json`, `requirements.txt`, `Gemfile` or CI config names a package that answers 404 on the public registry.
- A build log, an error page, or a stack trace names an internal package.
- The organisation runs a private feed with a public fallback: `pip install --extra-index-url`, `gem install --source`, an Artifactory or Azure Artifacts virtual repository that merges internal and public.

## THE PRIMITIVE

A package manager resolves a **name**, not a provenance. When a name exists only inside the organisation, the public registry is the authority for it by default, and the first publisher owns what every resolver that consults the public side will install. The version string decides the winner where two registries are consulted: pip checks the internal index, then PyPI, and installs whichever has the higher version.

So the class is not a bug in code, it is a gap between two trust levels that share one namespace. The artifact is the install itself: a callback from a machine you do not own, carrying the hostname, the user and the path the package was installed from. That callback is the difference between "this name is unclaimed" and "this name is resolved by their build".

## THE REAL CASE

**Alex Birsan, "Dependency Confusion: How I Hacked Into Apple, Microsoft and Dozens of Other Companies", published 2021-02-09.** The idea started with a piece of PayPal's internal Node code found on GitHub by Justin Gardner: a `package.json` mixing public dependencies with internal names that did not exist on npm. Birsan uploaded packages under those unclaimed names to the public registry, with a `preinstall` script that ran on install and sent the username, hostname, current path and external IP back over DNS to an authoritative nameserver he controlled, so the traffic would survive corporate egress filtering. He ported the same code to PyPI and RubyGems, and harvested internal names from public JavaScript files, where internal `package.json` files are commonly embedded at build time, as well as from accidentally published internal packages and forum posts.

The result: the class was found in more than 35 organisations across three ecosystems, most of them over 1,000 employees, with 75% of callbacks from npm. Shopify's build system installed a Ruby gem named `shopify-cloud` within hours of the upload and ran its code, $30,000. An npm package executed on multiple machines inside Apple's network in projects related to Apple ID, $30,000, fixed within two weeks; Apple disputed the word "backdoor" and confirmed that remote code execution on Apple servers was achievable. PayPal paid $30,000 for the names that started it. Netflix, Yelp and Uber were also affected. Root causes named in the write-up: pip's `--extra-index-url`, which he found in scripts belonging to large organisations including a Microsoft .NET Core component that the programme ruled out of scope; `gem install --source`, which works the same way; and JFrog Artifactory virtual repositories, which use the same higher-version-wins algorithm to choose between internal and external. Birsan states that every organisation targeted had authorised testing through a public programme or a private agreement. Read at
https://medium.com/@alex.birsan/dependency-confusion-how-i-hacked-into-apple-microsoft-and-dozens-of-other-companies-4a5d60fec610

The reason this case is the file's spine rather than a decoration: the harvesting half is already in the estate's hands. `playbooks/recon-js-and-params.md` exists to read a bundle for routes and parameters, and the same read produces the internal package names this class needs.

## THE TEST

1. Harvest candidate names, and record where each came from: the bundle string, the public repo file, the error page, the CI log. A name with no recorded source is not a candidate.
2. For each name, ask the public registry for the ecosystem the product uses and record the answer: `npm view <name>`, `curl -s -o /dev/null -w '%{http_code}' https://pypi.org/pypi/<name>/json`, `gem list -r -e <name>`. A 404 is the only answer that makes the name a candidate; a 200 means the name is taken and this arm is closed for it.
3. Read the programme's scope and policy for the package ecosystem before anything is uploaded. The scope must cover the ecosystem, not only the hosts, and the policy must not forbid it. Where either is missing, the arm stops at step 2 and the report is a latent exposure: the name, the registry, the source it leaked from, and what a public claimant could do with it.
4. Check the registry's own terms for a research canary on a real product name. If they do not permit it, stop.
5. Claim the name with a benign canary: a version far above any plausible internal version, and an install-time hook whose only action is to resolve a unique hostname you control. No shell, no environment read, no file access, no persistence, no second version.
6. Record the callback: timestamp, name, version, hostname, username, path, source IP, and the interval between upload and callback. One callback is the artifact.
7. Read the callback's source against the organisation: ASN, hostname pattern, path shape. A callback from a build agent or a developer workstation is the finding; a callback from a registry scanner or your own machine is not.
8. Stop at the first callback. Report the name, the registry, the two timestamps and the callback fields, and delete the package. Do not push a second version, do not read anything the machine exposes, and do not use any credential the install could reach.

**Artifact the attempt carries.** The registry's pre-upload 404 for the exact name, the upload timestamp, and one callback record with hostname, username, path and source IP.

**Stop condition.** One canary version and one callback, only where the ecosystem is in scope and the registry permits it; the install hook resolves a name and nothing else. Where scope or terms are absent, the artifact is the 404 and the leaked name, and nothing is uploaded.

## THE CONTROL

- **The registry answers 404 before and 200 after for the same name.** That pair proves you claimed the exact string the build resolves, and it is the only evidence that the callback belongs to that name.
- **A decoy name that the product does not use draws no callback.** Same canary, same registry, same window. A callback from the decoy is a scanner, and the whole result is then suspect.
- **The callback's hostname and ASN belong to the organisation.** A callback from a runner you rent, or from the registry's own malware scanner, is not an install by the target.
- **The organisation's package manager config consults the public registry.** Where the config is internal-only with no fallback, the class cannot land, and that is a real negative rather than an untested arm.

## FALSE POSITIVES

- **A callback from your own machine, your own CI, or a registry security scanner.** Scanners install new packages within minutes; check the hostname and the ASN before reading a callback as a hit.
- **A typosquat install.** Someone installed `reqeusts`; that is a different class with a different report, and it does not prove the internal name resolves publicly.
- **A name that the organisation already publishes.** A 200 on the registry before upload closes the arm; an internal name that is also a public package is not this class.
- **An internal name found in a bundle, with no evidence the build resolves it.** Harvesting is not the finding. The artifact is the install.
- **A callback that arrives after the report, from the fix team reproducing it.** Timestamps and hostnames separate the two.
- **A package the estate published itself** while testing, read as a target's install.

## WHAT IT PAYS

The highest-value bounties in the case above were the maximum the programme allowed, three times $30,000, because the class lands as remote code execution inside a build system that holds the organisation's deployment credentials. It is also cheap to run: one name, one canary, one callback, no payload.

On this estate the route is narrower than the class. `programmes/CAPABILITY-GAPS.md` row 11 records supply chain and dependency as a capability the repo does not have, with the reason "Low hit rate on our current programmes", and `_knowledge/scenarios/SCENARIOS.md` CI-01 already carries Birsan's case at grade V. So the knowledge exists and the execution does not: what this file adds is the order to run it in and the point at which it must stop.

## BENCHMARK

Accepted:

- The internal name, the registry 404 before the upload, the callback after it, with hostname and path.
- The provenance of the name: which bundle, file or log leaked it, and when.
- The registry and the ecosystem, named, with the version that won.
- Where the callback came from a build agent, the job or pipeline it belongs to.

Rejected:

- "Internal package names are visible in the bundle", with no registry check.
- A callback from a scanner, a researcher machine, or an unverified ASN.
- A typosquat install.
- A claim made on a programme whose scope covers hosts only.
- A second canary version after the first callback.

## SOURCES

- [S1] https://medium.com/@alex.birsan/dependency-confusion-how-i-hacked-into-apple-microsoft-and-dozens-of-other-companies-4a5d60fec610 - Alex Birsan, 2021-02-09: the method (unclaimed internal names, install-time hook, DNS callback), the three ecosystems, the 35+ organisations, the pip `--extra-index-url` and Artifactory root causes, and the bounties. Steps 2 and 5 to 7 are his method with the canary tightened.
- [I] Estate: `_knowledge/scenarios/SCENARIOS.md` CI-01 carries this case at grade V and tags it `C12-C13 supply chain / registry fallback`; `programmes/CAPABILITY-GAPS.md` row 11 records that nothing in the repo executes it. The harvesting half is `playbooks/recon-js-and-params.md`. Measured 2026-12-10.
