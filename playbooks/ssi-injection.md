---
name: ssi-injection
description: Use when input reaches a page served by a server with server-side includes enabled - a .shtml or .stm page, an Apache or nginx SSI block - and a comment-shaped directive comes back processed.
triggers: [ssi, server side includes, shtml, exec cmd, include virtual, apache ssi]
class: [axis gap: injection; none in the axis]
owner: AT-06 class knowledge
used-by: web-front
feeds: [playbooks/lfi-path-traversal.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/recon-asset-discovery.md]
---

# ssi-injection

No verified public case exists for this class that survived reading, and no SSI-enabled host has been identified on this
estate. The searches were "SSI injection CVE advisory server side includes" and "server-side includes injection testing web
application security" on 2026-12-10: the only identifier returned (CVE-2025-58098, Apache mod_cgid SSI argument injection)
was reachable only through an aggregator, and the one advisory with detail (a GHSA for `mongoose`'s SSI `#include`) is a
path traversal inside a library, not this class. Both are recorded in `playbooks/CASE-LEDGER.md` under Rejected.

So this file stands on its falsifier and its benchmark alone, and it is short on purpose. It exists for the host that
turns up with `.shtml` in a directory listing, which `playbooks/recon-asset-discovery.md` can produce.

## WHEN TO USE

- A response is served from a `.shtml`, `.shtm` or `.stm` path, or a directory listing shows one.
- An Apache or nginx configuration error page mentions `Includes` or `ssi on`.
- A value you control is echoed into a page whose other content is assembled by includes: a header, a footer, a banner.
- The estate's inventory produced a host that answers `.shtml` for a known path.

## THE PRIMITIVE

The web server parses `<!--#directive ... -->` comments before the response leaves the host. `echo` prints a server
variable, `include` pulls a file or a URL into the page, and `exec` runs a command whose output replaces the directive. The
parser runs after the application has finished, so escaping in the application does not help.

## THE REAL CASE

None verified. Queries run on 2026-12-10: "SSI injection CVE advisory server side includes" and "server-side includes
injection testing web application security". The only identifier returned, CVE-2025-58098 (Apache mod_cgid SSI argument
injection), was reachable only through an aggregator, and the one advisory carrying detail, a GHSA for `mongoose`'s SSI
`#include`, is a path traversal inside a library rather than this class. Both sit in `playbooks/CASE-LEDGER.md` under
Rejected, with those reasons.

What the file stands on instead is the enablement probe in step 2: the server either renders its own `DATE_LOCAL` or it
does not, and that answer is a positive control rather than an inference.

## THE TEST

1. Baseline the page with plain text in the parameter, and save the raw body. That is the artifact.
2. Enablement probe: `<!--#echo var="DATE_LOCAL" -->` in the value. The server's date appearing in the body proves SSI is
   processed on that path. This step is both the test and the control.
3. File read: `<!--#include virtual="/etc/passwd" -->`, and the Windows twin.
4. Command execution, one command only: `<!--#exec cmd="id" -->`, and the Windows twin.
5. Remote include, the SSRF arm: `<!--#include virtual="http://<your-host>/x" -->`, with a host you control logging the
   request. Stop rules for that arm belong to `playbooks/ssrf-cloud-metadata.md`.
6. Confirm the directive is processed and not merely echoed: the response must contain the directive's output, not its
   text.

**Artifact the attempt carries.** The raw body from step 2 with the server's date, and one file-read or command output with
its request line and timestamp.

**Stop condition.** Stop at the enablement probe plus one read. A confirmed `#echo` is a finding on a page that should be
static; the command is the escalation, and only `id` is ever run.

## THE CONTROL

- **A static page on the same host.** The same directive sent to a page served without SSI comes back as literal text. Same
  host, same payload, one processed and one not.
- **The enablement probe's own answer.** The server's date is a value the application cannot produce, which is why it beats
  a refusal as a control.
- **The escaped echo.** The directive appearing as text with the angle brackets encoded means the application escaped it
  and the server never saw it.

## FALSE POSITIVES

- **The directive reflected as text.** Read the raw source; a browser hides it inside a comment and the page looks
  unchanged.
- **A CDN or WAF stripping HTML comments.** The directive disappears rather than being processed.
- **A cached page from before the change.** Buster.
- **The application's own date rendering.** `DATE_LOCAL` produces a format the application would not; compare with the
  page's other dates.
- **An SSI directive in a page you uploaded.** That is `playbooks/upload-parser.md`, not this class.

## WHAT IT PAYS

File read and command execution on the web host, plus an SSRF primitive through `#include virtual`. On this estate it
would rank with `playbooks/command-injection.md` if it existed. The reason the file is short is that no host has shown the
marker.

## BENCHMARK

Accepted:

- The server's own variable rendered by your directive, with the raw body and the request.
- One file read or one command output, from a page that was not yours to write to.
- The server and its SSI configuration named, since the class is decided by configuration and not by application code.

Rejected:

- A directive echoed back as text, with no processing.
- A finding on a page you uploaded yourself.
- A date or a timestamp that the application also renders.
- A "possible SSI" from a scanner with no rendered output.
- A resource-exhaustion or file-write payload as the proof.

## SOURCES

- [S1] https://wstg.owasp.org/latest/11-Injection/05-SSI_Injection/ - the directive set, the enablement probe and the
  include/exec split.
- [S2] https://portswigger.net/kb/issues/00101100_ssi-injection - the remediation view, which is what tells you which
  server configurations are candidates at all.
- [I] No SSI-enabled host identified on this estate, and no verified case found (search recorded in
  `playbooks/CASE-LEDGER.md`, read 2026-12-10).
