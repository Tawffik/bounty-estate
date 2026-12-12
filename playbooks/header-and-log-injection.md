---
name: header-and-log-injection
description: Use when a value you control ends up in a response header, a redirect, a cookie, or a log line - a filename, a locale, a user agent, a referrer - and the question is whether the receiving parser treats part of it as structure.
triggers: [crlf, header injection, response splitting, log injection, log4shell, log forging, set-cookie]
class: [axis gap: injection; none in the axis; class-techniques.md C7 injection row]
owner: AT-06 class knowledge
used-by: api, web-front
feeds: [playbooks/cache-poisoning.md, playbooks/xss-stored.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# header-and-log-injection

Two classes in one file because they share a primitive and a control: a value the application treats as data is read by
the next consumer as structure. The consumer is an HTTP parser for the header half and a logging framework for the log
half. On this estate the candidates are the storefront's redirect and download routes (a filename in
`Content-Disposition`), any route that echoes a locale or a referrer into a header, and any Java service that logs a
request field [I, `programmes/superdrug/SYSTEM-MAP.md` section 1].

## WHEN TO USE

- A value you control appears in a response header, a `Set-Cookie`, a `Location`, or a `Content-Disposition` filename.
- A redirect target or a download name is built from a parameter.
- The application logs request fields and the stack is Java, which is where the log half pays.
- A response header carries a value you sent, verbatim, without encoding.

## THE PRIMITIVE

Header half: a CR (`\r`) or LF (`\n`) inside a header value ends the header and starts a new one, so a value that reaches a
header unencoded can add headers or a whole second response. Log half: the log consumer interprets part of the message.
The canonical case is a lookup substitution: the string `${jndi:ldap://...}` in a logged field is not data to Log4j 2, it
is an instruction to resolve a remote object.

## THE REAL CASE

**CVE-2021-44228, Log4j2 2.0-beta9 through 2.15.0, CWE-502**: "JNDI features used in configuration, log messages, and
parameters do not protect against attacker controlled LDAP and other JNDI related endpoints. An attacker who can control
log messages or log message parameters can execute arbitrary code loaded from LDAP servers when message lookup
substitution is enabled." Read at https://cveawg.mitre.org/api/cve/CVE-2021-44228

The case fixes two things in THE TEST. It shows the log half is not cosmetic: a logged field is a code path. And it shows
the precondition is configuration, which is why step 1 asks what the consumer is and whether substitution is enabled
rather than sending a payload and hoping.

For the header half the reference case is CVE-2022-41204 on this estate's own product: SAP Commerce 1905 to 2205, CWE-601,
where the login page's content could be changed through a manipulated URL so that form submissions went to an attacker's
server. It is a redirect case rather than a CRLF case, and it is registered in `playbooks/CASE-LEDGER.md` under
open-redirect; it is named here because it is the same primitive, a URL the application trusts becoming structure.

## THE TEST

1. Identify the consumer: which header is built from your value, or which logger receives it, and whether the logger
   substitutes lookups. That is the artifact's first line.
2. Header half, encoding probe: put `%0d%0a` and a raw newline in the value and read the raw response with a client that
   shows every header (`curl -i` or a proxy), not a browser.
3. Header half, structural probe: a value that would add `Set-Cookie` or a second `Location` if the parser accepted it.
   One header per attempt.
4. Header half, filename probe on downloads: a filename parameter with a newline and with a quote, checking
   `Content-Disposition` in the raw response.
5. Log half, harmless first: a value that would produce a *detectable but inert* marker if substitution runs (a lookup to
   a host you control that answers nothing). `interactsh-client` is installed [I, `_shared/INSTALL-webapp.md`]. A DNS
   query carrying your identifier is the proof.
6. Log half, stop at the callback: no second-stage payload, no LDAP server of your own, no code execution attempt.
7. Repeat the confirming request once, from a different client, to rule out a proxy that added the header.

**Artifact the attempt carries.** The raw response with the injected header visible, or the callback with its identifier
and timestamp, plus the request that produced it and the consumer named.

**Stop condition.** For the header half, one added header or one split response is the finding. For the log half, one
callback is the finding. Never run the second stage of a JNDI chain against a live host: the class is proven by the
resolution attempt, and anything past it is uncontrolled code execution on somebody's production.

## THE CONTROL

- **A value the application encodes.** The same payload in a field the application URL-encodes into the header arrives
  percent-encoded. That pair is the positive answer: one field encodes, the other does not.
- **The header as the application intends it.** The legitimate value produces the header with its normal shape, so you
  know the header is built from your input rather than added by a proxy.
- **A logged field that is escaped.** A sibling field logged through a parameterised logger shows the escape working,
  which is what a fixed consumer looks like.

The edge gate is `playbooks/edge-vs-app.md` and is not restated.

## FALSE POSITIVES

- **A proxy or CDN that adds the header.** Compare the response from two clients, and from a direct origin request where
  the estate allows one.
- **A browser that hides the injected header.** Read the raw response; a browser will not show a second `Location`.
- **A value echoed in the body, not a header.** That is reflection, and it belongs to `playbooks/xss-reflected.md`.
- **A log callback from your own resolver or from the scan infrastructure.** Attribute by identifier and source address.
- **A 400 from a strict parser.** The server rejected the newline, which is the fix working.

## WHAT IT PAYS

Header half: response splitting, cache poisoning (the poisoning arm is `playbooks/cache-poisoning.md`), cookie injection
and, through a redirect, credential theft. Log half: on a vulnerable logger, remote code execution; on a safe logger,
log forging that can mislead an investigation, which is informational on its own and should be reported as such.

## BENCHMARK

Accepted:

- The raw response showing the added header, or the callback with your identifier, plus the request.
- The consumer named: which header, which logger, which framework version.
- For the log half, the configuration that makes substitution possible, since the class is decided by it.
- A statement that the payload stopped at detection.

Rejected:

- A header that a proxy added.
- A newline that the server rejected, reported as injection.
- A log "injection" that only wrote a misleading line, filed as high severity.
- A second-stage JNDI or LDAP payload, which is uncontrolled execution.
- A reflected value in the body presented as a header injection.

## SOURCES

- [S1] https://cveawg.mitre.org/api/cve/CVE-2021-44228 - Log4j2 lookup substitution in log messages, the log-half case.
- [S2] https://cveawg.mitre.org/api/cve/CVE-2022-41204 - SAP Commerce login page manipulation through a URL, CWE-601, the
  same primitive on this estate's product.
- [I] `_shared/INSTALL-webapp.md` - `interactsh-client` installed, so the log-half detection needs no new tooling.
