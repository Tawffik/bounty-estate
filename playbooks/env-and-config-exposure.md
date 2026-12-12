---
name: env-and-config-exposure
description: Use when a deployment convention puts secrets in a file the web server can reach - .env, application.properties, wp-config.php, a settings module, a config route - and the question is whether that path answers a request with a body instead of a 404. The finding is the file's content reaching you, not the path existing.
triggers: [.env, config file, application.properties, wp-config.php, database credentials, environment variables, settings exposure, secrets in config, env route]
class: [axis gap: information disclosure; CWE-538 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/backup-archive-exposure.md, playbooks/verbose-error-and-debug-page.md, playbooks/secret-scanning.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# env-and-config-exposure

This is the class where the file that holds the application's secrets is inside the document root, or a route prints it. It
is a deployment mistake rather than a code bug, which is why it survives reviews: nothing in the application's own code is
wrong. The question this file answers is narrow and mechanical - does this path hand back the file's text - and the second
half is what the text opens.

## WHEN TO USE

- The stack is one whose secrets live in a file beside the code: PHP (`.env`, `wp-config.php`), Node (`.env`, `.env.local`,
  `.env.production`), Java (`.properties`, `.yml` under a config directory), Python (`.env`, `settings.py`, `local_settings.py`).
- A framework exposes its configuration as a route: a `/env`, `/config`, `/settings`, `/debug/config` path, or a management
  endpoint whose `env` child prints property names and values.
- The document root and the application root are the same directory, which is the default in most one-click deploys and in
  most "upload the zip and extract it" hosting.
- You have already found a directory listing, an archive, or a source map that names a config file. Those are leads for
  this class, and this file is where the lead turns into a request.

## THE PRIMITIVE

A config file is read by the application and by nothing else. The web server, however, serves whatever is inside the
document root, and it decides by path, not by intent. So the primitive is a **path convention plus a server that has no
rule for it**: `/.env` is a legal URL, the file is a legal file, and the only thing standing between the two is a deny rule
somebody had to write.

Two consequences shape the test. The file is static, so the response has no application logic in it: the body is the file,
and the content type is whatever the server guesses. And the path is guessable, so this class is cheap to test and cheap to
test badly, which is how lanes end up with a list of 200s that are all the same catch-all page.

## THE REAL CASE

**HackerOne #2784712, AWS VDP, reported by necr0mancer, submitted 2024-10-16, disclosed 2024-10-22.** The report: "A
`.env` file was discovered on the server at ████, exposing sensitive application configurations, including database
credentials, email settings, and more." The steps are two lines - open a browser, navigate to the address, the file's
content is displayed - and the impact names the keys it carried: `DB_HOST`, `DB_USERNAME`, `DB_PASSWORD` for the database,
`MAIL_USERNAME` and `MAIL_PASSWORD` for the mail service. HackerOne triage moved it from critical (9.8) to high (7.5) the
next day, and AWS VDP staff closed it **Informative**: the exposure was on the customer side of the shared responsibility
model, AWS could not fix it, and the programme notified the affected customers itself. The report's weakness field reads
"Information Exposure Through Directory Listing". Read at https://hackerone.com/reports/2784712

Three things in that record are the file's spine. The impact is stated as **keys and what each one opens**, not as "sensitive
information was exposed", and that is the sentence that survives triage. The severity moved when the triage team asked what
the keys reached, which is why the artifact asks for it too. And the closure is the honest outcome for a great many of these:
the owner of the platform is not the owner of the file, the customer is, and the report's job is to reach the customer with
enough detail to act. A lane that reads "Informative" as "not a finding" has misread the record; a lane that files a
customer-side exposure as a platform vulnerability has misread the programme.

## THE TEST

**Before the first request, consult what already exists.** Read the programme's scope and its exclusion list for
configuration files and for the hosting model, because a shared host, a CDN origin, and a managed platform put the file on
different sides of the responsibility line, and the report has to name the side. Then read the estate's own map for the
document-root question: on this estate the OCC storefront and the pharmacy app answer on separate hosts, and media is served
from a third, so a config path that answers on one of them says nothing about the others [I, `programmes/superdrug/SYSTEM-MAP.md`
rows D17, D23, E12, read 2026-12-10].

1. **The named-path sweep, small and fixed.** Request the convention paths for the stack you identified, one per request,
   `GET`, no parameters: `/.env`, `/.env.local`, `/.env.production`, `/.env.backup`, `/wp-config.php`, `/wp-config.php.bak`,
   `/config.php`, `/application.properties`, `/application.yml`, `/appsettings.json`, `/settings.py`, `/.aws/credentials`.
   Cap the list at the conventions the stack actually uses and write the list into the artifact before sending; an open-ended
   sweep of config-shaped names is a fuzzing run with no control.
2. **Read the body, not the status.** A config file answers with its own text: `KEY=value` lines, XML, YAML, or PHP with the
   array literal. A catch-all router answers every one of those paths with the application's HTML shell and a 200, which is
   the single most common false positive in this class. Record the first 40 characters of the body and the content type for
   each request; the shape of the body is the measurement.
3. **The control, before any 200 is written.** Request a path in the same directory that cannot exist
   (`/zqx7-nothing-here.env`, `/zqx7-nothing-here.php`) and, where the server is a PHP host, the same file name with a
   trailing slash. If the impossible path also answers 200 with the same body, the server is answering everything and nothing
   about this class has been measured. If the impossible path 404s and the config path answers, that pair is the finding's
   first half.
4. **Mask, then classify.** Copy the response once, note which keys are present by name, and replace every value with a
   fixed marker in anything you keep. The artifact carries key names and value lengths, never values. Then classify each key
   by what it opens: database credentials (the data), mail credentials (sending as the brand, and reset interception), a
   signing or API key (forging or calling), a cloud key (whatever its policy allows). The classification is what the severity
   argument is made of.
5. **Liveness, without using the secret.** `playbooks/secret-scanning.md` owns the proof that a credential is live and the
   rules for proving it without acting on it. This file does not restate them; it hands that file the credential's type and
   the minimum: one non-destructive read that only the credential's owner could perform, or the statement that liveness was
   not established. A credential you did not prove live is still a finding, and the artifact says so in those words.
6. **The route form, if the stack has one.** Where a management or config route is the exposure rather than a file
   (`/env`, `/configprops`, a debug endpoint), the same test applies with one addition: request the route with a query
   parameter that cannot matter and one that should, and record whether the body changes. A route that prints every property
   regardless of the caller is the finding; a route that prints the caller's own settings is not.

**Three outcomes, and the skill uses these three words.** **Closed** means a config path returned the file's own text and
the impossible-path control refused, with the keys classified. **Clean negative** means every convention path 404'd, or the
catch-all answered both the real path and the impossible one, and the control says so. **Unmeasured, blocker named** means
the transport could not reach the path (an edge answering for the whole host, a WAF refusing the path shape, an origin
behind a CDN that rewrites), and the blocker is written down rather than the sweep being called clean.

**Artifact the attempt carries.** The stack you inferred and the evidence for it, the exact path list with the body's shape
and content type per path, the impossible-path control's response, the key names with values masked, and each key's
classification plus the liveness result in one of the two allowed forms.

**Stop condition.** One path that returns the file's own text, one impossible-path control that refuses, and one
classification per key. No attempt to authenticate with anything found, no second config file after the first success, and
nothing written outside the artifact's masked table.

## THE CONTROL

- **The impossible path.** The control this class cannot do without, and the one the skill puts before any 200 is written:
  a name that cannot exist in the same directory. Same body as the real path means a catch-all, not an exposure.
- **The 404 with a directory listing that still answers.** A listing that enumerates the directory is a separate finding
  (it is how the AWS case was labelled) and it is the lead, not the exposure; the exposure is the file's text.
- **The same file name with a different extension.** `wp-config.php.bak` answering while `wp-config.php` executes as PHP is
  the backup rule (`playbooks/backup-archive-exposure.md`), and it belongs to that file's artifact when it is the one that
  answers.
- **A path that answers 403 rather than 404.** The deny rule exists and is doing its job. Record it as the positive answer
  and stop on that path; do not vary the case, the encoding, or the trailing slash to get around a rule that is working.

## FALSE POSITIVES

- **A catch-all router answering every path with the application shell and a 200.** The body shape is the tell, and the
  impossible-path control is the proof.
- **A `200` on `/.env` whose body is the site's HTML** because the server routes unknown paths to the front controller. This
  is the most common false positive in the class and it is filed constantly.
- **A property name echoed in a debug page with its value masked by the framework.** That is
  `playbooks/verbose-error-and-debug-page.md`, and it pays differently.
- **A config file that is a public artefact by design**: a published SDK's sample config, a documented default. Read what the
  file is for before writing that it leaked.
- **Keys present but provably placeholders.** `DB_PASSWORD=changeme` is not a credential; the artifact says placeholder and
  the row is not a finding.
- **A `.env` behind an authenticated admin route.** Authentication is a control; the finding needs the body reaching an
  unauthenticated caller, or a role that should not see it.

## WHAT IT PAYS

Database credentials are the strongest: they reach the data the application is trusted to hold, and on this estate that is
customer accounts, addresses and order history. Mail credentials are next, because a mail account that can send as the brand
is phishing with a real domain, and a mailbox that receives reset mail is account takeover by another route. A signing key
forges sessions. A cloud key pays whatever its policy allows, which is a sentence the report has to earn with one read, not
assert. A file with no live credential in it pays nothing and should be written as nothing.

## BENCHMARK

Accepted:

- The path, the body's shape, the content type, and the impossible-path control's response, as a pair.
- Key names with values masked, and one line per key saying what it opens.
- The liveness result in one of the two allowed forms, with the read that established it or the statement that it was not
  established.
- The responsibility line: whose file it is, and which programme or customer can act on it.

Rejected:

- "Sensitive information exposed" with no key named and no consequence.
- A 200 from a catch-all router, filed because the path existed.
- A credential value pasted into the report.
- A finding on a config file that is a documented sample or a placeholder.
- A `.env` on a host outside the programme's scope, filed because the file was there.
- A severity argued from the file's name rather than from what its keys reach.

**Primitive gap, for the knowledge layer.** `_knowledge/classes/PRIMITIVES.md` has no row for a static file served out of
the document root: the axis covers application behaviour and the request's own structure, not the deployment's file layout.
That is why this file's class is an axis gap rather than a row, and it is flagged here so the knowledge layer can decide
whether the deployment's layout belongs on the axis at all.

## SOURCES

- [S1] https://hackerone.com/reports/2784712 - the case this file is modelled on: the `.env` served with database and mail
  credentials, the severity move from 9.8 to 7.5, and the Informative closure on the shared responsibility model.
- [S2] https://hackerone.com/reports/3066548 - the same class reached through an archive in a listing: WordPress
  configuration with database credentials, authentication keys and API secrets inside a downloadable zip. Read for the
  variant, cited in full in `playbooks/backup-archive-exposure.md`.
- [I] Candidate surfaces on this estate, read 2026-12-10: the storefront and pharmacy hosts, the media host as a separate
  origin, and the message centre's attachments (`programmes/superdrug/SYSTEM-MAP.md` rows D17, D23, E12). The document-root
  question in step 1 is the one these rows leave open.
