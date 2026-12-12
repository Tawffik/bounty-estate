---
name: cicd-exposure
description: Use when a public repository's pipeline runs code the pipeline's own trigger does not control - pull_request_target, workflow_run, an issue comment - and the question is which secrets are in the job that runs it, and whether one can be reached without being disclosed.
triggers: [cicd, github actions, pull_request_target, workflow_run, issue_comment, poisoned pipeline, ppe, secrets exfiltration, runner memory, gitlab ci, jenkinsfile, build secrets]
class: [axis gap: infrastructure, cloud and recon; CWE-522 nearest]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/dependency-confusion.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# cicd-exposure

## WHEN TO USE

- A public repository carries pipeline configuration: `.github/workflows/*.yml`, `.gitlab-ci.yml`, a `Jenkinsfile`, `.circleci/config.yml`, `azure-pipelines.yml`.
- A workflow's trigger is one an outsider can start: `pull_request_target`, `workflow_run`, `issue_comment`, `repository_dispatch`, or a `pull_request` job that also gets secrets.
- A build log, a badge or a public pipeline page names a job that holds deployment credentials.

## THE PRIMITIVE

A pipeline is a program that runs someone else's code with the organisation's secrets. Two facts decide whether that is exposure, and they live in different places: the **trigger** decides who can start the job, and the **secret scope** decides what the job can read. The dangerous composition is a trigger an outsider controls, a checkout of the outsider's code, and a secret available to that job's process.

The subtlety that both the case and the platform documentation turn on is that a secret is available to the whole job, not to the step that names it. A workflow that carefully passes a key only to a later step, in a job that earlier ran the contributor's script, has still put the key in the runner's memory while that script ran. The artifact is a reading of the job's own environment or process space that proves the secret was reachable, without printing its value.

## THE REAL CASE

**GHSL-2024-268, "Poisoned Pipeline Execution (PPE) via execution of untrusted checked-out code in Hibernate ORM", GitHub Security Lab, reported by Alvaro Muñoz (@pwntester) 2024-10-11, fixed 2024-10-28.** The `contributor-build.yml` workflow runs on `pull_request_target` and checks out the tip of the pull request: `ref: "refs/pull/${{ github.event.pull_request.number }}/head"`. It then executes two scripts from that untrusted tree, `.github/ci-prerequisites.sh` and `ci/database-start.sh`. In the same job, a later step receives `DEVELOCITY_ACCESS_KEY` from `secrets.GRADLE_ENTERPRISE_ACCESS_KEY`. The advisory's point is the one worth carrying: the secret is "available in the runner's process memory for all the steps executed within the same job, not only those that receive the secret", so a contributor who can run code in that job can dump the runner's memory and read the key. The `atlas.yml` workflow had the same shape with the lower-privileged `GRADLE_ENTERPRISE_ACCESS_KEY_PR`. The workflow's own comments warn about exactly this, which is what makes the case useful: the intent was documented and the composition was still wrong. Read at
https://securitylab.github.com/advisories/GHSL-2024-268_Hibernate_ORM/

## THE TEST

1. Find the pipeline configuration, and record where you read it: the repository, a bundle, a leaked source map, a build log.
2. Classify every job by trigger and by what it checks out. Write the pair down: trigger, ref. `pull_request_target` with a checkout of `refs/pull/<n>/head` or `github.event.pull_request.head.sha` is the shape; `pull_request_target` that checks out the base branch is not.
3. Map secrets to jobs, not to steps. A `secrets.*` in job-level `env:` reaches every step in the job. A step-level secret still reaches the job's memory if untrusted code ran earlier in the same job.
4. Identify the untrusted entry point: a script in the repository (`ci/*.sh`), a build file (`pom.xml`, `build.gradle`, `Makefile`), a test, or a dependency resolved at install time.
5. Prove reachability without disclosure: in a pull request you author, add a step that lists the **names** of the environment variables present and whether the named secret is non-empty, and stop there. The run URL is the artifact.
6. Where the programme permits and the secret is the project's own, prove liveness with a read-only identity call that the provider documents, never a write, and record only the identity it returns.
7. Stop: the workflow path, the trigger and ref, the secret name, the untrusted entry point, and the run URL of your proof. No secret value is printed, stored or used beyond the identity check, and the branch is deleted.

**Artifact the attempt carries.** The workflow path with its trigger and checkout ref, the secret name as the workflow references it, and the run URL of a proof run that shows the secret present without showing its value.

**Stop condition.** Names, never values. One proof run, one branch, deleted after the report. No secret is used against any system beyond a documented read-only identity check, and none is used at all where the secret belongs to a third party.

## THE CONTROL

- **The same workflow on a trusted trigger.** A `push` run of the same job with the same secret present is the intended path, and it proves the secret exists and the job works.
- **A fork pull request where the secret is empty.** That is the platform's own protection working, and it is the negative that makes a non-empty reading meaningful.
- **A `pull_request_target` job that checks out the base branch.** Same trigger, no untrusted code, no finding. The trigger alone is not the class.
- **The secret's scope, stated by the provider.** A token that can only read build scans is a different report from one that can publish packages, and the difference is in the provider's own documentation of the token.

## FALSE POSITIVES

- **`pull_request_target` read as exposure by itself.** The safe pattern exists and is common; the checkout ref decides.
- **A job-level secret in a job that runs no untrusted code.** That is the intended design.
- **A secret that is a placeholder or a revoked key.** Prove liveness or report it as a name with the provider's answer, not as a live credential.
- **Untrusted code in a different job from the one holding the secret.** The boundary is per job, and a self-hosted runner shared across jobs is a separate finding.
- **`GITHUB_TOKEN` with default read-only permissions** read as a leak.
- **A workflow visible only in a fork you do not control**, where the upstream copy differs.

## WHAT IT PAYS

It pays as an entry point: a pipeline key that can publish to the package registry the project owns is a supply-chain compromise of everyone who installs the package, and a cloud key in a runner is the same as a cloud key in a repository. Hibernate's case is a Develocity access key, which is the low end of the class and still a report.

On this estate the shape was measured on our own repository rather than a target's: on 2026-12-10, `.github/workflows/` holds eight workflows whose triggers are `schedule`, `workflow_dispatch`, `push` and `pull_request` (`registry-check.yml`), none uses `pull_request_target` or `workflow_run`, and `grep -n 'secrets\.'` across all eight returns nothing. Our own pipeline is not exposed to this shape, which is why the case here is a project's and not ours.

## BENCHMARK

Accepted:

- The workflow path, the trigger, the checkout ref, and the secret name as referenced.
- The untrusted entry point, named by file.
- The run URL of a proof that the secret is present without its value.
- The secret's scope as the provider documents it.

Rejected:

- "This workflow uses pull_request_target", with no checkout ref.
- A printed secret value, in the report or in a screenshot.
- A placeholder key reported as live.
- A proof run that changed anything in the repository.
- A fork's workflow reported as the upstream project's.

## SOURCES

- [S1] https://securitylab.github.com/advisories/GHSL-2024-268_Hibernate_ORM/ - GHSL-2024-268, Alvaro Munoz, reported 2024-10-11, fixed 2024-10-28: `contributor-build.yml` on `pull_request_target` checking out the PR head and running `.github/ci-prerequisites.sh` and `ci/database-start.sh`, with `GRADLE_ENTERPRISE_ACCESS_KEY` in the same job, and the advisory's statement that a job-level secret is in the runner's memory for every step. Steps 2 to 4 are this advisory's reading order.
- [I] Estate: this repository's own `.github/workflows/`, eight files, triggers and secret references measured 2026-12-10 as described under WHAT IT PAYS.
