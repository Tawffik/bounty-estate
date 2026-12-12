---
name: exposed-admin-panels
description: Use when an administrative interface answers on a host in scope - a CI server, a metrics dashboard, a platform console, a CMS admin - and the question is whether the gate is identity or authorisation, and what the panel shows once you are through it.
triggers: [exposed admin panel, jenkins, grafana, kibana, actuator, hac, backoffice, wp-admin, manager/html, swagger-ui, console, default credentials, anonymous access, sso gate]
class: [axis gap: infrastructure, cloud and recon; CWE-306 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/bfla-authz.md, playbooks/wordpress-authz.md, playbooks/cicd-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# exposed-admin-panels

## WHEN TO USE

- A host in scope answers on an administrative path: `/jenkins`, `/grafana`, `/kibana`, `/actuator`, `/manager/html`, `/console`, `/wp-admin`, `/backoffice`, `/hac`, `/datahub-webapp`, `/swagger-ui`.
- A panel asks for a login and accepts an identity from anywhere - any GitHub account, any Google account, a self-service signup - rather than from the organisation's directory.
- The panel is reachable anonymously but shows only a login page, and the question is what is behind it.

## THE PRIMITIVE

An administrative panel answers two questions in one screen, and gets the order wrong: it asks "are you someone?" when the question is "are you one of us?". Identity is cheap and authorisation is expensive, so a panel gated by an external identity provider is a panel gated by nothing, and the artifact is the panel's own index page rendered under an identity that belongs to nobody in the organisation: the job list, the project list, the user table, the build history.

The second half of the primitive is what the panel is a door to. A CI server holds source and deployment keys; a metrics dashboard holds service names and query access; a platform console holds the application's own configuration. So the severity is set by the panel's contents, and the proof is a listing, not a change.

## THE REAL CASE

**HackerOne #182104, "Completed Compromise & Source Code Disclosure via Exposed Jenkins Dashboard at https://jenkins101.udemy.com", reported against Udemy 2016-11-14, disclosed 2017-06-17.** The report's summary: "Upon navigating to this address, I was presented with a Github authentication page. After authenticating, I was surprised to find that I had complete read access to the corresponding Jenkins Dashboard." The dashboard held the complete Udemy Django source code, database schemas, and credentials for Crowdin, Amazon Redshift, Exchange, Facebook, Google, Maxmind, Sendgrid, Sift, Twilio, Zencoder, Level3, Apple, Salesforce, Celery, PayPal, Stripe and Freshdesk. To verify that the credentials were live, the researcher logged into the Sendgrid account and stated that no change was made and no information was accessed. Severity was recorded as high, 7.0 to 8.9. The mitigation the report asks for is the correct one and is one line: "simply ensuring proper user authentication should prevent future unauthorized users from access the dashboard". The report is signed @n0rb3r7 and carries a programme-side summary credited to cha5m. Read at
https://hackerone.com/reports/182104

The lesson is not that Jenkins was exposed. It is that the GitHub login was read, by the application's designers, as authentication. It was; what it was not was membership of Udemy's GitHub organisation, and that is the difference between a login page and a gate.

## THE TEST

1. Build the path list before sending anything: the standard administrative paths for the platform the host runs, the admin URLs found in the bundle, and any path named in the programme's own scope notes. Record the source of each path.
2. Send a fabricated path on the same host in the same minute, and record its status and body. That is the control for every other answer: on this estate a catch-all 404 and a blanket "Forbidden" page have both been the answer, and both close the arm.
3. For each path that differs from the control, classify the gate: none (content), HTTP Basic, a login form, or an external identity provider. Record the response that proves the class.
4. Where the gate is an external identity provider, complete the login with an account you hold and record what the panel shows. The positive is a listing of the organisation's objects, not a 200.
5. Read the landing page as the artifact: which objects, how many, what the navigation names. Screenshot the listing, not the login.
6. If the panel shows source code or credentials, do not use them. At most, where the programme's policy allows it, verify one credential with a read-only identity check and state that nothing was changed. The Udemy report is the model: it logged in and stopped.
7. Stop: one panel, one authenticated landing page, one listed object. Never trigger a build, never change a configuration, never read a secret's value, never use a credential to write.

**Artifact the attempt carries.** The fabricated-path control's status and body, the panel's gate classification, and a screenshot of the panel's index listing objects that belong to the organisation.

**Stop condition.** One panel and one listing. No build triggered, no configuration changed, no credential used beyond a read-only identity check where policy allows, and no user data read beyond the listing's own names.

## THE CONTROL

- **The fabricated path on the same host.** A random path returning the same page as the panel path means the panel path is the application's catch-all, and there is nothing there.
- **The panel refusing your login.** A gate that authenticates and then answers "access denied" is authorisation working, and it is the reading that makes an open panel meaningful.
- **The same path with no session.** A redirect to a login page proves a gate exists; a 200 with the panel's own content proves it does not.
- **The organisation's own published statement** that a dashboard is public, such as a status page or a demo instance, which closes the arm before any login.

## FALSE POSITIVES

- **A 200 that is a login page.** Read the body, not the status.
- **A catch-all route.** On this estate `/hac` answers the SPA catch-all and `/backoffice`, `/actuator` and `/datahub-webapp` all return the same 9-byte "Not found" as a fabricated path (`programmes/aswatson/04-evidence/04-evidence-subdomains-misconfig-2026-12-07.md`, 2026-12-07); a second host returns the platform's own 25,708-byte "SAP Commerce Cloud - Forbidden" on all of them. Both are refusals, and both close the arm.
- **An intentionally public dashboard**, such as a service's public status board or a demo Jenkins.
- **An external identity gate that lands on an empty or forbidden view.** Authenticated, not authorised; the finding needs the listing.
- **A WordPress `/wp-admin` that redirects to the login page.** The gate exists; the class is elsewhere.
- **Anonymous Grafana access scoped to a public dashboard**, which the operator configured deliberately.

## WHAT IT PAYS

Udemy's report was high severity on the strength of what the dashboard held: complete source, schemas, and twenty service credentials, one of them proven live. A panel that shows only job names pays little; a panel that shows credentials or source pays as an access-control and information-disclosure report at once.

On this estate the two panels worth naming are the platform's own console (`/hac`, `/backoffice`, `/datahub-webapp`) and the WordPress administration on the plugin-heavy host. The platform paths have been probed and closed with the fabricated-path control on the aswatson programme, measured 2026-12-07, so the arm is closed there and not absent.

## BENCHMARK

Accepted:

- The fabricated-path control, the gate classification, and the listing under your own identity.
- What the panel holds, named at the level of object types, with one example.
- For a credential, the read-only identity check and the statement that nothing was changed.
- The programme's policy line where it permits the login.

Rejected:

- "Admin panel found at /jenkins", with no listing and no control.
- A login page filed as exposure.
- A catch-all route filed as a panel.
- A build triggered, a config changed, or a credential used to write.
- A public status page filed as an admin panel.

## SOURCES

- [S1] https://hackerone.com/reports/182104 - Udemy, reported 2016-11-14, disclosed 2017-06-17: a Jenkins dashboard behind a GitHub login page that granted complete read access to any GitHub account, the complete Django source and schemas it exposed, the twenty-odd services whose credentials were present, one credential verified by a read-only login, and high severity 7.0 to 8.9. Steps 3 to 6 are this report's shape.
- [I] Estate: `programmes/aswatson/04-evidence/04-evidence-subdomains-misconfig-2026-12-07.md` (the identical 9-byte "Not found" on `/hac`, `/backoffice`, `/actuator` and `/datahub-webapp` against a fabricated path, and the 25,708-byte blanket refusal on a second host) and `programmes/JOINT-PLAN.md` row 18 (`/hac` answers the SPA catch-all). Measured 2026-12-07 and 2026-12-10.
