---
name: exposed-ci-dashboard
description: Use when a CI or build dashboard answers publicly - Jenkins, GitLab CI, TeamCity, Drone, Argo - and the question is whether the identity in front of it authenticates anyone or authorizes staff. The finding is what the dashboard shows a person who signed in with their own account.
triggers: [jenkins, ci dashboard, build server, teamcity, drone, argo, sso misconfiguration, github oauth, build logs, pipeline]
class: [axis gap: misconfiguration and exposed services; CWE-306 nearest]
owner: AT-06 class knowledge
used-by: infra, web-front
feeds: [playbooks/exposed-container-registry.md, playbooks/secret-scanning.md, playbooks/vcs-metadata-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/exposed-orchestration-api.md]
---

# exposed-ci-dashboard

A build server holds the organisation's source, its build secrets and the keys it deploys with, and it is usually put
behind a login and then forgotten. The interesting failure is not a dashboard with no login at all - that is loud and gets
fixed. It is a dashboard behind an identity provider that **authenticates anyone with an account** and then grants them the
default role, because the login looks like a control and is not one.

## WHEN TO USE

- A host named for builds answers: `jenkins`, `ci`, `build`, `drone`, `argo`, `teamcity`, `gitlab` as a subdomain.
- The dashboard redirects to GitHub, Google, Okta or an internal SSO, and the question is what happens after the redirect.
- A build log, a job name, or a repository list is visible without an account, which is the louder version of the same
  class.
- You have an account with the identity provider the dashboard trusts - your own, on your own name - and are about to use
  it. Read the programme's rules first: signing in to a third party's dashboard with your own identity is an act.

## THE PRIMITIVE

The dashboard's authorization model has two layers, and only one of them is usually configured. **Authentication** says who
you are, and a CI server delegating to GitHub OAuth gets that for free from anyone with a GitHub account. **Authorization**
says what you may see, and it is a separate setting: a matrix, a role, an organization membership check. A server with the
first and not the second is a public read of everything the build system knows.

So the primitive is **an identity provider that answers a question nobody asked**: "is this person a member of the
organisation" is the question, and "is this a valid GitHub user" is the answer the server accepts. The measurement is
therefore a comparison of what the dashboard shows a signed-in stranger against what the same dashboard shows
unauthenticated - and the artifact is the delta.

## THE REAL CASE

**HackerOne #182104, Udemy, reported by cha5m, submitted 2016-11-14.** The report: an exposed Jenkins dashboard at
`https://jenkins101.udemy.com`, which presented a GitHub authentication page. "After authenticating, I was surprised to find
that I had complete read access to the corresponding Jenkins Dashboard. Contained within the dashboard was the complete
Udemy source code, including the keys for various Udemy services." Read at https://hackerone.com/reports/182104

The record is the class with nothing added. The dashboard was not open - it had a login, and the login was GitHub - and the
finding was that the login was the whole control. The two nouns in the impact sentence are the ones this file's benchmark
asks for: **source code** and **keys for services**, which are the two things a CI dashboard holds and the two things a
stranger should not see. Note also what the report does not do: it does not run a build, change a job, or use a key. It
reads and stops.

## THE TEST

**Before the first request, consult what already exists.** Read the programme's rules for authenticating to third-party
services: signing in with your own GitHub or Google account leaves your identity in their logs, which is normally fine and
occasionally forbidden. Then read the estate's host inventory for build-shaped names before scanning - a CI host is
usually named in a source map, a package manifest, or a CI badge in a page.

1. **Unauthenticated first, and read what leaks without a login.** Request the dashboard root, `/api/json` on Jenkins,
   `/job/*/`, a build log URL. A redirect to an identity provider is the authentication layer; a `200` with a job list is
   the louder failure and needs no account at all.
2. **Identify the identity provider and the role model from the redirect**, without signing in: the `client_id` in the
   OAuth URL names the provider, and the callback path names the product. Record both.
3. **Sign in with your own account only where the programme allows it**, and record the delta: what the dashboard shows you
   after the redirect that it did not show before. A "you do not have permission" page is the control and the clean
   negative; a job list, a repository list, a credentials binding list, or a build log with environment variables is the
   finding.
4. **Read the three things that matter and nothing else.** Source: whether a repository or workspace is browsable. Secrets:
   whether a credentials store, an environment variable list, or a build log with masked-but-present values is visible.
   Deployment: whether the deploy keys or the target hosts are named. Record each as present or absent, with one example
   path.
5. **Never trigger.** No build started, no job configured, no credential added, no script console used. On Jenkins the
   `/script` console is remote code execution with a text box; its availability is recorded as a capability and is not
   exercised, and the same rule as `playbooks/exposed-orchestration-api.md` step 5 applies: name the verb you did not use.
6. **The account you used is part of the artifact.** Your own identity, the provider, and the time, because the operator's
   log will show it and the report should match the log.

**Three outcomes, and the skill uses these three words.** **Closed** means the dashboard showed you, signed in with your own
account, something a stranger should not see - source, a secret, or a deployment target - with the unauthenticated delta
recorded. **Clean negative** means the dashboard refused the role after authentication, which is authorization working.
**Unmeasured, blocker named** means signing in was not permitted, no identity provider account was available, or the host
was out of scope.

**Artifact the attempt carries.** The unauthenticated responses, the identity provider and its `client_id`, the identity
used, the delta after signing in, and one example path per thing that was visible: source, secret, deployment target.

**Stop condition.** One host, one sign-in, read-only. No build triggered, no job changed, no script console used, and no
credential read past its name.

## THE CONTROL

- **The unauthenticated request.** A redirect to the identity provider proves the first layer exists; a job list proves it
  does not.
- **The post-authentication refusal.** A permission page for a valid account is the second layer working, and it is the
  clean negative this class needs.
- **A second account without organization membership**, where you have one and the programme allows it: the difference
  between "authenticated" and "member" is the finding's precise shape.
- **The admin-only path.** `/manage`, `/configure`, `/script` answering for a stranger's account is a different, worse
  finding than a readable job list, and it is recorded separately.

## FALSE POSITIVES

- **A public build status page.** Badges and status are meant to be public.
- **A dashboard that redirects to an identity provider and then refuses the role.** Authorization working.
- **A job list of a public open-source project's CI.** Public by design.
- **A build log with secrets masked.** The masking is the control; a masked value is not a leak.
- **An authenticated session that shows only your own account's settings.**
- **A demo Jenkins with the documented admin account**, which is `playbooks/default-credentials.md`.

## WHAT IT PAYS

Source code and deploy keys, which is the estate's own product and its infrastructure in one place. A CI dashboard that
shows a build log with environment variables is a credential store with a web interface; one that shows a deploy key is the
production host. The class is also the cheapest way into a supply chain on a small team, because the dashboard is the one
place where the repository, the secrets and the deploy target meet.

## BENCHMARK

Accepted:

- The unauthenticated responses and the redirect to the identity provider.
- The identity used, the provider, and the time.
- The delta after signing in, with one example path per visible thing.
- The capability statement: which verbs and consoles were available and not exercised.

Rejected:

- "Jenkins is public" with no request.
- A login page filed as an exposure.
- A build triggered, a job edited, or a script console used.
- A masked value filed as a leaked secret.
- An account you created for the purpose, presented as a normal user.

## SOURCES

- [S1] https://hackerone.com/reports/182104 - the case this file is modelled on: a Jenkins dashboard behind GitHub
  authentication that granted complete read access after signing in, exposing the complete source code and keys for
  various services.
- [S2] https://www.jenkins.io/doc/book/security/securing-jenkins/ - Jenkins' own securing guide: the authorization matrix,
  the difference between authentication and authorization, and why the security realm alone does not restrict what a user
  can see. The mechanism behind steps 2 and 3.
- [I] Candidate surfaces on this estate, read 2026-12-10: no build host appears in the estate's map
  (`programmes/superdrug/SYSTEM-MAP.md`), so this class is unmeasured here rather than clean.
