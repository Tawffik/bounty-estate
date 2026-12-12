---
name: secret-scanning
description: Use when a credential turns up in a public artefact - a repository, an image layer, a package tarball, a bundle, a log - and the question is what kind of credential it is, whether it is live, and how to prove that without using it.
triggers: [secret scanning, leaked key, api key, aws access key, gitleaks, trufflehog, docker image secret, package tarball, ci log, credential exposure]
class: [axis gap: infrastructure, cloud and recon; CWE-798 nearest]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/source-map-recovery.md, playbooks/cicd-exposure.md, playbooks/bfla-authz.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# secret-scanning

## WHEN TO USE

- A scan of a public artefact reports a credential-shaped string: a repository, a Docker image, a package tarball, a bundle, a build log, a notebook.
- The programme's scope covers a repository or a package, not only a host.
- A hit was triaged as "test key" or "placeholder" without the vendor's own answer.

## THE PRIMITIVE

A secret in a public artefact is a credential until the vendor says otherwise, and the artefact set is wider than the repository: image layers keep files the build deleted, package tarballs keep what `.gitignore` excluded, bundles keep what a build step inlined, and logs keep what a step printed. The primitive is that **publication and rotation are separate events**, so a secret that was published once is live until someone rotates it.

The artifact is two things: the file inside the artefact, with its path, and one read-only identity call that shows whose credential it is. Neither alone is the finding: a path with no liveness check is a string, and a liveness check with no path cannot be reported.

## THE REAL CASE

**HackerOne #2401648, reported against Mozilla by ghaazy, 2024-03-04.** Mozilla's own summary: "A security vulnerability is identified in a Docker image hosted on Docker Hub. The image, associated with Mozilla's Common Voice project, is found to contain exposed AWS access keys, AWS secret keys, and database credentials. These sensitive credentials are discovered within the file `/code/scripts/test/config.json` of the Docker image and allowed unauthorized access to AWS resources associated with" the project. Mozilla notes that Common Voice was out of scope and that the report was accepted and rewarded anyway because it was critical. The reproduction is three lines: pull `mozilla/commonvoice` from Docker Hub, open `/code/scripts/test/config.json`, read the keys. Read at
https://hackerone.com/reports/2401648

Two details make this the right case for the file. The credential was not in a repository, so a repository-only scanner would have missed it, and it sat in a file named `config.json` under a `test` directory, which is exactly the kind of path a triage pass downgrades to "test credentials". The vendor's summary says they granted access to real AWS resources.

## THE TEST

1. Enumerate the artefacts the scope covers: repositories, published images, package tarballs, bundles, build logs. Record the artefact and its digest or commit.
2. Extract and scan locally, never by uploading the artefact anywhere: `gitleaks detect`, `trufflehog filesystem`, or the vendor's own pattern set. Record the tool and its version in the attempt header.
3. For each hit, record the path inside the artefact, the matched string's shape, and the surrounding ten lines. The path is the artifact; the secret is not reproduced in the report.
4. Identify the credential's owner and type from the vendor's own documentation: an AWS access key id names the account in the error it returns, a Stripe key names live or test by its prefix, a Google key names its restriction class.
5. Liveness, where the programme permits and the credential belongs to the target: one read-only identity call the vendor documents - `sts get-caller-identity`, a `GET` on a `/me` route, a token introspection. Never a write, never a list of the account's contents.
6. Where the programme does not permit use of the credential at all, the report is the path plus the vendor's own description of what that credential class can do, and it says the liveness arm was not run.
7. Stop: one credential, one path, one identity answer. The report asks for rotation, and names every other artefact the same secret appears in.

**Artifact the attempt carries.** The artefact and its digest, the file path inside it, the credential type per the vendor's documentation, and the read-only identity answer or the policy line that forbade it.

**Stop condition.** One credential and one read-only call. No write, no enumeration of the account's data, no retention of the secret beyond the report, and nothing tested outside the programme's scope.

## THE CONTROL

- **A credential you know is dead**, from your own account, returns the vendor's authentication error. That is what a rotated secret looks like, and it is the reading a target's hit must be compared with.
- **A placeholder** returns a malformed-credential error rather than an authentication error. The two errors are different and the difference is the triage.
- **A publishable key that is meant to be public** - Stripe's publishable key, a browser API key with a referrer restriction - is the control for "public by design", and the restriction, not the key, is what to test.
- **The same secret absent from the current artefact but present in an older digest** shows rotation happened and the tag still carries history.

## FALSE POSITIVES

- **Placeholders and fixtures**: `redacted: aws key id`, `changeme`, `xxx`, a test key the vendor documents as a test key.
- **A public-by-design key**, which the vendor's documentation classifies.
- **A hit inside third-party code** in `node_modules` or a vendored library, which is the library's secret and not the target's.
- **A rotated secret** that still appears in an old commit or an old image tag; the current artefact decides.
- **A credential for a service the programme excludes**, which is a scope question before it is a finding.
- **A hit whose liveness was never checked** and whose report says "potential exposure". That is a string, not a finding.

## WHAT IT PAYS

Mozilla's case was critical on an out-of-scope project, which is the shape of the class: the value is set by the credential, not by the artefact. A cloud key with write access is the highest-value finding a recon lane can produce without touching the target at all, and a database password next to it is a second.

On this estate the scanning half exists and is measured: the doctolib recon carries `triage/SECRETS_REVIEW.md` and `triage/secrets_review.json` built from gitleaks, trufflehog, secretfinder and mantra findings, with a review step per hit. What the record does not show is the liveness call, which is the half this file adds and the half that turns a hit into a report.

## BENCHMARK

Accepted:

- The artefact digest, the path inside it, the credential type per the vendor, and the identity answer.
- The tool and version that found it, so the hit is reproducible.
- A statement of what the credential can do, taken from the vendor's documentation, where liveness was not run.
- Rotation requested, with every artefact the secret appears in named.

Rejected:

- A key-shaped string with no vendor classification.
- "Potential exposure", with no liveness call and no policy reason.
- A placeholder or a documented test key.
- A secret reproduced in the report body or a screenshot.
- A credential used to write, list, or change anything.

## SOURCES

- [S1] https://hackerone.com/reports/2401648 - Mozilla, ghaazy, 2024-03-04: AWS access keys, secret keys and database credentials inside `/code/scripts/test/config.json` in the `mozilla/commonvoice` Docker Hub image, access to real AWS resources, accepted and rewarded as critical although the project was out of scope. Steps 1, 3 and 7 are this report's shape.
- [I] Estate: `programmes/doctolib/recon/extracted/triage/SECRETS_REVIEW.md` and `secrets_review.json` - gitleaks, trufflehog, secretfinder and mantra output with a per-hit review. Measured 2026-12-09.
