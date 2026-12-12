---
name: command-injection
description: Use when a parameter is passed to a program the server runs - a conversion, a lookup, a render, an export - and the question is whether the server builds a command line from it.
triggers: [command injection, os command, shell, rce, ping, imagemagick, ffmpeg, export, oast]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/bypass-encoding-and-filters.md, playbooks/ssrf-cloud-metadata.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# command-injection

No live route on this estate is confirmed for this class. Neither the OCC surface nor the clinical front exposes a
parameter that names a file or a host to a server-side program, and the pharmacy host's plugin set has not been swept for
one [I, `programmes/superdrug/SYSTEM-MAP.md`, `_knowledge/wordpress/`, read 2026-12-10]. The candidates, in order: the
pharmacy host's import and export tools, an image or PDF render behind a product or prescription upload, and any
availability or stock check that reaches a supplier system.

## WHEN TO USE

- A parameter names something a program consumes: a filename, a hostname, a URL to fetch, an image to resize, a document
  to convert, a format string, a language code.
- The route is slow in the shape of process start rather than a query, and latency scales with the size of the input.
- The response carries output a shell produced: a `ping` summary, an `ls` listing, a `convert` warning.
- A feature exists only because something is executed: a thumbnailer, a virus scan, a PDF preview, a QR generator.

## THE PRIMITIVE

The application joins strings into a command line and hands it to a shell. Two properties make it exploitable: the shell
treats a set of characters as separators (`;`, `|`, `&`, newline, `$()`, backticks), and a program's own argument parser
may read a value beginning with `-` as a flag. A route that passes an argument array to an executor with no shell is not
vulnerable to the separator class, and deciding which shape the server uses is the first half of the test.

## THE REAL CASE

**ZDI-24-1231, Cohesive Networks VNS3, disclosed 2024-09-17, CVSS 9.8**: unauthenticated remote code execution in the web
service listening on TCP 8000, where "the issue results from the lack of proper validation of a user-supplied string
before using it to execute a system call", with the code running as root. Credited to Mehmet Ince of PRODAFT.
https://www.zerodayinitiative.com/advisories/ZDI-24-1231/

The case is useful beyond the class in two ways. It is unauthenticated, so the test starts at the login-free surface
rather than at a feature behind an account. And the flaw is in the product's own web service rather than a plugin, which
is the shape this estate's product (SAP Commerce) has produced before for other classes, so the first place to look here
is the application's own administrative or import surface, not the storefront.

## THE TEST

1. Baseline the feature with a valid input, three times: status, bytes, latency. That is the artifact.
2. Separator probe, one character per request, with a harmless command that proves execution rather than intent:
   `;sleep 5`, `|sleep 5`, `&sleep 5`, `` `sleep 5` ``, `$(sleep 5)`, and a newline variant. On Windows targets the twins
   are `& timeout /t 5` and `| timeout /t 5`.
3. Time comparison against the noise floor in `playbooks/sqli-blind.md`: 5 runs each side, same session.
4. Out-of-band, the only proof that survives output suppression: a payload that resolves a hostname you control.
   `interactsh-client` is installed on the webapp box [I, `_shared/INSTALL-webapp.md`]. The callback carrying your
   identifier is the artifact that closes the attempt.
5. Argument-injection arm where separators are refused: a value beginning with `-` that changes the program's behaviour
   (`-o`, `--output=/dev/null`, `--config=`), read from the program's own error text.
6. Blind output arm only where the webroot is writable and its path is known from the contract: redirect the program's
   output to a path the application then serves, and fetch it.
7. Confirm on a second parameter of the same route, or the same parameter on the twin host.

**Artifact the attempt carries.** The baseline trio, and either the timing distribution or the OAST callback with its
timestamp and your identifier, plus the exact request line.

**Stop condition.** Stop at the first proof of execution. The payload set is `id`, `whoami`, `hostname` and nothing else:
no reverse shell, no write outside the single read-only proof, no pivot. Every further command is unnecessary risk
against a live production host.

## THE CONTROL

- **A value the program rejects.** The same feature with an input the program itself refuses answers with the program's
  own error, proving the program is in the path and reaches your value.
- **The array-executor check.** If `;sleep 5` is inert but `-flag` changes behaviour, the server uses an argument array
  and the class is argument injection. That distinction belongs in the report.
- **A sibling route with no program behind it.** The same payload on a route that only reads the database answers at
  baseline, which makes the delay route-specific.

The edge gate is `playbooks/edge-vs-app.md`; a WAF delay is not this class.

## FALSE POSITIVES

- **A slow third-party API.** The feature calls a supplier or a scanner, so latency is the dependency. Check whether the
  delay scales with the input and whether it reproduces on an input the program rejects.
- **A WAF delaying shell metacharacters.** On this estate an Akamai 403 was read as throttling when the variable was the
  user agent [I, `playbooks/INDEX.md` gap 2].
- **A DNS callback from something other than the target.** Your resolver, a preview fetcher, or an unrelated probe. The
  identifier plus the source address is what attributes it.
- **A `ping` summary echoed from a cached page.** Confirm the host in the output is the one you supplied.
- **A shell error from the application's own templating.** `sh: not found` in a rendered page can come from a template
  engine.

## WHAT IT PAYS

Server compromise on the host that runs the program, which here is the application node behind the CDN and not the
customer's browser. ZDI scored the VNS3 case 9.8 with the code running as root, which is the ceiling of this class and
the reason its stop condition is the tightest in the library.

## BENCHMARK

Accepted:

- One command's output, or one callback with your identifier, plus the request that produced it.
- The distinction between shell injection and argument injection, stated.
- The execution context named: which user, which host, whether it sits behind the CDN.
- A statement that the payload set stopped at a read-only command.

Rejected:

- A delay with no output and no callback, on a route that calls a slow dependency.
- A reverse shell or a webshell as the "proof": triage reads it as uncontrolled access, and it is a scope violation on
  most programmes.
- A callback that cannot be attributed to the target.
- A finding on a scanner or preview service the programme does not own.
- Command injection claimed from an error string produced by a template engine.

## SOURCES

- [S1] https://portswigger.net/web-security/os-command-injection - the separator set, the time-delay and out-of-band
  methods, and the argument-array versus shell distinction.
- [S2] https://owasp.org/www-community/attacks/Command_Injection - the blind variants and the output-redirect arm.
- [S3] https://www.zerodayinitiative.com/advisories/ZDI-24-1231/ - the case: unauthenticated, web service, root, 9.8.
- [I] `_shared/INSTALL-webapp.md` - `interactsh-client`, `commix` and `xxeserv` installed, so both arms need no new
  tooling.
- [I] No confirmed route on this estate, and the three candidate surfaces named above.
