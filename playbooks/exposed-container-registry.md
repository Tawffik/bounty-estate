---
name: exposed-container-registry
description: Use when a container registry answers without authentication - /v2/ on 5000 or 443, a Harbor, Nexus or Artifactory instance - and the question is what images it holds and what their layers carry. The finding is the image contents, not the catalog.
triggers: [docker registry, /v2/, container image, harbor, nexus, artifactory, image layers, registry catalog, manifest]
class: [axis gap: misconfiguration and exposed services; CWE-306 nearest]
owner: AT-06 class knowledge
used-by: infra
feeds: [playbooks/exposed-orchestration-api.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/cloud-storage.md]
---

# exposed-container-registry

A registry is where an organisation keeps the images it deploys: the application, its build tooling, its base images, and
whatever was baked in at build time. The API that serves them is small and standardised, and a registry without
authentication hands over the catalogue and then the images themselves. An image layer is a tar file, and a tar file
carries the build's environment, its config files and its keys.

## WHEN TO USE

- `/v2/` answers on a host, with `200` and `{}` or a `401` carrying `WWW-Authenticate`.
- A Harbor, Nexus, Artifactory, GitLab registry or a bare `registry:2` answers on a subdomain named for images or builds.
- A cluster's pod spec, a CI config, or a leaked `.docker/config.json` names a registry host that resolves publicly.
- You have the catalogue and are about to download every image in it.

## THE PRIMITIVE

The registry's HTTP API is **read-mostly and unauthenticated by default in its own test configuration**: `GET /v2/` for the
version check, `GET /v2/_catalog` for the repository list, `GET /v2/<name>/tags/list` for the tags,
`GET /v2/<name>/manifests/<tag>` for the manifest, and the manifest's layer digests for the blobs. Nothing in that sequence
is an exploit; it is the documented protocol, served to whoever asks.

The class is what the layers contain. A build image carries the build's arguments, and a runtime image carries the
application's config: a `.env`, a `settings.py`, a kubeconfig, a `.npmrc` with a token, a CI variable baked into a
frontend bundle. So the measurement is **one image, one layer, one classified secret** - not the size of the catalogue.

## THE REAL CASE

**HackerOne #924487, U.S. Department of Defense, submitted 2020-07-15.** The report: "The docker registry at ██████ has no
authentication in place and is therefore exposed to the public. This leads to full disclosure of all available docker
containers, the possibility to upload docker container and manipulate and delete existing docker containers." The reporter
quotes Acunetix's description of the registry API to explain the protocol, then records the three consequences separately:
read everything, write images, delete images. Read at https://hackerone.com/reports/924487

The record's value is the way it separates the verbs. Reading is what a lane does; writing and deleting are what the
exposure *also* allows and what this file does not do. A report that says "full read and write access" without saying which
verb was exercised is a report that has not measured anything - and on a registry, one push is a supply-chain act against
everyone who pulls that tag.

## THE TEST

**Before the first request, consult what already exists.** Read the programme's rules for infrastructure and for image
downloads: pulling a layer is a download of someone's build, and some programmes treat it as data handling. Then check the
estate's inventory for registry hosts before scanning: a registry is usually named in a CI file or a pod spec the recon lane
already holds.

1. **`GET /v2/` and read the answer, not the status.** `200` with `{}` is an open registry. `401` with
   `WWW-Authenticate: Bearer realm="..."` is a registry with a token service, which is the control and usually the end of
   this class. Record which one answered.
2. **`GET /v2/_catalog` and count.** Record the repository count and the first and last names. Do not page through the whole
   catalogue; the count is the measurement.
3. **One repository, one tag, one manifest.** `GET /v2/<name>/tags/list`, pick the tag that looks like production
   (`latest`, a semver, a commit sha), `GET /v2/<name>/manifests/<tag>` with the manifest's own `Accept` header. Record the
   layer count and the config digest.
4. **The config blob before the layers.** The image config is JSON: `Env`, `Cmd`, `Labels`, `created_by`. It is small and it
   names the environment variables the image was built with. Record the variable **names** and mask the values; that list
   alone often answers the class.
5. **One layer, listed not extracted.** Pull the layer that the config says carries the application (the last one, usually)
   and `tar -tzf` it. Look for `.env`, `config`, `settings`, `.npmrc`, `.pypirc`, a kubeconfig, a private key. Record the
   paths, and read at most one file's key names with values masked - the same discipline as
   `playbooks/env-and-config-exposure.md` step 4.
6. **Never write.** No push, no tag mutation, no delete, no manifest replacement. The record's "possibility to upload" is
   reported as a capability of the exposure and never exercised: a pushed image is a supply-chain compromise against every
   consumer of that registry.

**Three outcomes, and the skill uses these three words.** **Closed** means the catalogue listed and one image's config or
layer carried a credential or config worth naming, with `/v2/`'s answer as the evidence. **Clean negative** means `/v2/`
returned `401` with a token realm, which is authentication working. **Unmeasured, blocker named** means the host is out of
scope, the layers were not downloaded under the programme's rules, or the registry answers only from inside a network.

**Artifact the attempt carries.** The `/v2/` answer, the repository count with first and last names, the repository and tag
read, the layer count, the environment variable names with values masked, and the paths inside the layer that matter.

**Stop condition.** One registry, one repository, one image, one layer listed. Nothing pushed, nothing deleted, no image
retained after the report, and no credential used.

## THE CONTROL

- **`/v2/` answering `401` with a token realm.** Authentication exists and works; that is the clean negative.
- **A sibling repository that refuses.** A registry with per-repository rules answers the catalogue and refuses the image,
  which scopes the finding to the catalogue.
- **The wrong tag.** A `MANIFEST_UNKNOWN` for a tag that does not exist proves the manifest path is being read rather than
  a catch-all answering.
- **The config blob's `created_by` history.** It shows what was installed and copied, which is how you choose the layer to
  list instead of pulling them all.

## FALSE POSITIVES

- **`/v2/` answering `401` with a realm.** The registry is authenticated.
- **A public image that is meant to be public** - an official base image, a vendor's published image.
- **A catalogue of one repository named for the product**, where the image is the vendor's own published build.
- **A layer with a `.env` whose values are placeholders.** Read the values before writing that a credential leaked.
- **An image config carrying build metadata** (`PATH`, `LANG`, `NODE_VERSION`). Those are the image working, not a leak.
- **A registry host that resolves but answers only on a private port.**

## WHAT IT PAYS

A registry is usually the shortest path to the deployment's own credentials: the image was built with the config the
application runs with, and that config holds the database URL, the API keys and sometimes a deploy token that reaches the
cluster. On a registry that also allows writes, the ceiling is a supply-chain attack against every consumer, which is why
the read-only boundary in step 6 is a rule and not a preference.

## BENCHMARK

Accepted:

- The `/v2/` answer, quoted.
- The catalogue count with first and last names.
- The image, the tag, the layer count, and the paths inside the layer that matter.
- Environment variable names with values masked, and one line each on what they would open.
- The verbs that were available and not exercised.

Rejected:

- "Registry is exposed" with no catalogue read.
- A `401` filed as an open registry.
- An image pushed, a tag changed, or a manifest deleted.
- A layer's `.env` pasted.
- A vendor's public base image filed as a leak.

## SOURCES

- [S1] https://hackerone.com/reports/924487 - the case this file is modelled on: a Docker registry with no authentication,
  full disclosure of the containers it held, and the write and delete capability stated as part of the exposure.
- [S2] https://distribution.github.io/distribution/spec/api/ - the OCI distribution specification: the `/v2/` version check,
  the catalogue, tags, manifests and blobs, and the `WWW-Authenticate` challenge that means authentication is on. The
  protocol steps 1 to 4 use.
- [I] Candidate surfaces on this estate, read 2026-12-10: no registry host is named in the estate's map
  (`programmes/superdrug/SYSTEM-MAP.md`), so this class is unmeasured here rather than clean.
