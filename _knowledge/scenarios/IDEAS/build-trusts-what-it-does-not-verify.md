# Idea: build-trusts-what-it-does-not-verify

5 entries: CI-01, CI-03, CI-04, CI-05, CVE-2024-3094.

## What the idea is

The build resolves a name, a script or an artifact and trusts it because of where it came from or who published it, without verifying the bytes. The attacker only has to be the thing the build trusts.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `CI-01` | Dependency confusion | package-registry | needs-code | The package manager resolved a name across two registries with different trust levels, and the public one won by version number. |
| `CI-03` | PayPal | package-registry | needs-code | A registry configuration default, not a code bug, decided where a trusted name resolved. |
| `CI-04` | event-stream | package-registry | needs-code | The attack was on the trust in a maintainer account, and the payload was conditional so that nobody else's install would notice. |
| `CI-05` | Codecov | build-pipeline | needs-code | A script fetched over the network at build time and executed is a remote code dependency, and its integrity depended on a key that lived in a published image. |
| `CVE-2024-3094` | XZ Utils | package-registry | needs-code | The artifact that consumers build from was not the artifact that reviewers read: the diff lived in the packaging step, so every review of the repository was correct and irrelevant. |

## What varies, and what that tells you

**What varies.** What is trusted (a package name, a maintainer account, a script downloaded at build time, a release tarball) and who can influence it (anyone at all, an account holder, a maintainer, a packaging step).

**What that tells you.** The two registry cases (CI-01, CI-03) need no access to the target: the attacker registers a name. The maintainer cases need patience and a plausible contributor. The artifact case (XZ) needs a maintainer and a packaging step, and it is the one that defeats repository review entirely. Reading them together, the control that covers all four is the same: verify the bytes rather than the provenance story.

