---
name: verbose-error-and-debug-page
description: Use when an application answers with a framework error page - a traceback, a stack, a settings dump, a debug toolbar - and the question is what that page says about the code, the versions and the configuration that a normal response does not. The finding is the specific values on the page, not that the page is verbose.
triggers: [stack trace, debug mode, DEBUG=True, traceback, error page, framework version, exception, verbose error, settings dump, debug toolbar]
class: [axis gap: information disclosure; CWE-209 nearest]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/env-and-config-exposure.md, playbooks/vcs-metadata-exposure.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/edge-vs-app.md]
---

# verbose-error-and-debug-page

An error page is the application talking about itself to whoever asked. In production it should say nothing; in a
development configuration it says the framework version, the file paths, the settings, and sometimes the database connection
string. This file is the procedure for getting one on purpose, reading it for the values that matter, and telling the
difference between a verbose page and a generic one.

## WHEN TO USE

- The stack has a debug switch that ships a detailed page: Django `DEBUG=True`, Flask's debugger, Laravel's `APP_DEBUG`, a
  Spring Boot whitelabel error page with a stack, a PHP stack trace with `display_errors` on.
- A route takes a typed value - an id, an enum, a date, a JSON body - and the application has to fail on a bad one.
- A response already carried something a production handler would not: a framework signature in the `Server` header, a
  `X-Debug-Token`, a stack frame in a 500.
- You are about to write "the application leaks information in error messages" and you have not read one error page yet.

## THE PRIMITIVE

The error handler is a second output path, and it is written for the developer, not for the caller. Where the normal path is
reviewed and hardened, the error path prints whatever the framework prints by default: the exception's message, the call
stack with file and line, the framework's version, the settings it loaded, and the values in scope at the failure. In debug
configurations it prints them to the response body.

So the class is **an output path whose audience was never reviewed**. The test is to make the application fail once, in a
way you chose, and read what it says. The value is in the specifics: a version number maps to a known vulnerability, a DSN
maps to a database, a path maps to a layout, an internal hostname maps to a host you did not know was there.

## THE REAL CASE

**HackerOne #1561377, Glovo, reported by omarelfarsaoui, submitted 2022-05-06.** The subdomain `pulpo.it.glovoint.com` ran a
Django application with `DEBUG = True`. The trigger was one request: a `POST` to `https://pulpo.it.glovoint.com/admin`
returned a 500 with the detailed traceback. The reporter lists what the page disclosed: the Django version, the Python
version, IP addresses, an `S3_URL`, the database's username, URL, type and port, and email addresses. The remediation in the
report is the setting: "Never deploy with DEBUG turned on." Read at https://hackerone.com/reports/1561377

Two things in that record shape this file. The trigger was not exotic - a `POST` to a login route - which is what makes this
class cheap and why the test in this file is one request per route rather than a fuzz. And the leak is a list of **named
values**, not "information": a version, a URL, a database's four fields, addresses. The artifact asks for the same list,
because a page that leaks only a stack of the framework's own files is a different finding from one that prints the database
connection string.

## THE TEST

**Before the first request, consult what already exists.** Read the estate's edge facts first: on a CDN-fronted host the
error page you receive may be the edge's, and the edge's page is a control rather than a finding
(`playbooks/edge-vs-app.md` owns that separation, and this file takes its answer rather than re-deriving it). Then check the
run register: error-page probes are recorded per route, and repeating a route that already has a row is the cheapest way to
spend a lane's minutes.

1. **One chosen failure per route.** Pick the parameter the route needs and give it a value of the wrong type or shape: an id
   that is not a number, an enum member that does not exist, a date in the wrong format, a JSON body missing a required
   field, a `Content-Type` the route does not accept. One request, then read the body. Do not send a payload list at a route;
   each 500 is a log line a person will read, and a lane that fills the error log is a lane the programme notices.
2. **Read the page as a list of values.** For each of: framework and language version, absolute file paths, the database
   connection (user, host, port, name), storage URLs and bucket names, internal hostnames, email addresses, request
   environment variables. Record which ones the page actually printed and in what form. A page with a stack of the
   framework's own files and nothing else is a low finding; a page with the DSN is not.
3. **The valid-request control.** Send the same route a valid request. A 200 with no trace proves the page is the error path
   and not the route's normal output. Without that pair, a route that always prints its own diagnostics reads as an error
   disclosure.
4. **The not-found arm, which is a different setting.** Request a path that cannot exist. The framework's own debug 404 page
   (a URL pattern list, a route table) proves debug mode is on for the whole application, not only for exceptions. That page
   often discloses more routes than the stack does, and it is the arm that turns "one route is verbose" into "the deployment
   is in debug".
5. **The generic-page control, and this is the one that gets skipped.** Where the response is a plain page with a reference
   number, a request id, or a branded apology, that is a production handler or an edge and the class is not present. Both
   pages were written as results on this estate and neither survived the control [I,
   `programmes/superdrug/attempts/2026-12-10-link-and-header-flows.md`, 2026-12-10].
6. **Follow the version, once.** A framework version on the page is a lead for the CVE that matches it, and that lookup
   belongs to the class the CVE is in rather than to this one. Write the version and the one candidate CVE identifier into
   the artifact; do not open a second class inside this attempt.

**Three outcomes, and the skill uses these three words.** **Closed** means a page printed values from the list in step 2 and
the valid-request control shows the same route is quiet when it succeeds. **Clean negative** means the error path printed a
generic page with a reference number, or the framework's own handler with no environment values. **Unmeasured, blocker
named** means the failure never reached the application - the edge answered, a WAF refused the payload shape, the route is
not served - and the blocker is named.

**Artifact the attempt carries.** The route, the request that failed it, the response's status, the list of values the page
printed with each one's form (version, path, DSN with the password masked, hostname, address), the valid-request control,
and the not-found arm's result.

**Stop condition.** One error page per route, at most one route per attempt family, and the valid-request control in hand.
No payload list at a single route, no repeated 500s after the first page is read, and no credential used from anything the
page printed.

## THE CONTROL

- **The valid request on the same route.** Proves the verbose output is the error path.
- **The generic page with a reference number.** The positive answer that a production handler exists; it is the control
  this class is most often missing.
- **The not-found arm.** Separates "this route is verbose" from "the deployment is in debug", which are different findings
  with different fixes.
- **A page that prints the framework's stack with no environment values.** Real, and the honest row says so; it is the
  control that keeps a low finding from being written as a high one.

## FALSE POSITIVES

- **A branded error page with a reference number and a support link.** A production handler doing its job.
- **A 500 with an empty body.** Nothing was disclosed; record the status and stop.
- **A stack frame in a header** (`X-Powered-By`, `Server`) with no body content. A version header is
  `playbooks/api-contract-first.md` territory, not an error page.
- **A debug toolbar that only the authenticated developer sees.** Authentication is the control.
- **A 404 page listing routes on a host where the route list is published anyway** (an API with a public OpenAPI document).
  Read what is already public before writing a disclosure.
- **A traceback that leaks only the application's own file paths.** A low finding, written as low, with the paths named.

## WHAT IT PAYS

A version number maps to a known vulnerability, and on a stack with a bad month that is the shortest path from an error page
to a real finding. A DSN is database access if the credential is live, which is the ladder in
`playbooks/env-and-config-exposure.md`. Internal hostnames expand the scope in a way the programme's rules may or may not
allow. Paths and framework versions pay little alone; the payout is in what the page hands the next attempt.

## BENCHMARK

Accepted:

- The route, the failing request, and the list of values the page printed, with the password field masked.
- The valid-request control on the same route.
- The not-found arm, when it shows debug mode is deployment-wide.
- The version and the one CVE it points at, as a lead.

Rejected:

- "Verbose error messages" with no value named.
- A branded reference-number page, filed as a disclosure.
- A page produced by sending fifty payloads to one route.
- A DSN pasted with its password, or a connection attempted with it.
- A finding on a route that requires an administrator to trigger the failure, without that condition stated.

## SOURCES

- [S1] https://hackerone.com/reports/1561377 - the case this file is modelled on: Django `DEBUG=True`, one `POST` to the
  admin route, the 500, and the named list of values the traceback printed.
- [S2] https://hackerone.com/reports/125197 - Uber's disclosed report on verbose stack traces at `track.uber.com`, cited for
  the variant where the page prints paths and internals with no credential in it. Read for the shape; the case above is the
  spine because its record enumerates the values.
- [I] The generic-page control in step 5 comes from this estate's own attempt record rather than from a published case:
  `programmes/superdrug/attempts/2026-12-10-link-and-header-flows.md`, read 2026-12-10, where a CORS refusal and a
  reference-numbered refusal were both written as results before the control.
