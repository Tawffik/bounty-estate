---
name: ssrf-cloud-metadata
description: Use when a parameter makes the server fetch a URL - an image import, a webhook test, a PDF renderer, a payment callback - and the question is what the server can reach that you cannot.
triggers: [ssrf, url parameter, webhook, import, fetch, callback, 169.254.169.254, metadata, gopher]
class: [axis gap: server-side; C46, C61]
owner: AT-06 class knowledge
used-by: api
feeds: [playbooks/idor-object-level.md, _shared/EVIDENCE-STANDARD.md]
fed_by: [_knowledge/hybris-occ/PRIMITIVES.md row 41, playbooks/api-contract-first.md]
---

# ssrf-cloud-metadata

## WHEN TO USE

- A parameter, body field or JSON property takes a URL: `url`, `imageUrl`, `callback`, `webhook`, `redirect_uri` on a
  server-side exchange, an import "from URL", a "test connection" button.
- A document, screenshot or preview is generated from a URL you supply.
- The estate's own row applies: `_knowledge/hybris-occ/PRIMITIVES.md` row 41, a body or parameter that reaches a
  server-side fetch (the `applepay/...` shape), and class-axis `C46` (a fetch tool taking its URL from the model) and `C61`
  (a managed service that dials a caller-named host and checks the name rather than the address class).

## THE PRIMITIVE

The server makes the request, so the attacker's reach is the server's network position: loopback, the link-local metadata
address, and anything routable from that host but not from the internet. On AWS the metadata service is
`http://169.254.169.254/latest/meta-data/`; since IMDSv2 it requires a token obtained with a `PUT` to
`/latest/api/token` and sent in a header, which is exactly what a naive fetch cannot do [S2]. That is why "IMDSv2 is on" is
a control and not a closed door: the same fetcher may still reach loopback services, internal DNS names, or a metadata
endpoint that accepts a session token obtained through a redirect.

The class splits by what the fetcher will do with the URL. A name-based blocklist (`169.254.169.254`, `localhost`) is
defeated by a redirect from a host you control, by a decimal or octal encoding of the address, by an IPv6 form, or by a DNS
name that resolves to the blocked address. An address-class check applied after resolution is the only one that holds.

## THE REAL CASE

**CVE-2018-2463, SAP Hybris Commerce 6.*, SSRF in the OCC API**: "The Omni Commerce Connect API (OCC) of SAP Hybris
Commerce, versions 6.*, is vulnerable to server-side request forgery (SSRF) attacks. This is due to a misconfiguration of
XML parser that is used in the server-side implementation of OCC." Read at
https://cveawg.mitre.org/api/cve/CVE-2018-2463

**CVE-2020-26811, SAP Commerce Cloud (Accelerator Payment Mock), 1808 to 2005, CVSS 5.3**: "allows an unauthenticated
attacker to submit a crafted request over a network to a particular SAP Commerce module URL which will be processed without
further interaction, the crafted request leads to Server Side Request Forgery attack which could lead to retrieval of
limited pieces of information about the service with no impact on integrity or availability." Read at
https://cveawg.mitre.org/api/cve/CVE-2020-26811

Both records are this estate's own product, and they say two different things that the test below depends on. The first
puts the fetcher inside an XML parser rather than behind a parameter called `url`, which is why step 1 looks for a fetch
wherever it happens and not only at the obvious field: an OCC parser resolving an external entity is an SSRF with an XXE
body, and `playbooks/xxe.md` runs the entity arm. The second is the honest calibration for what a payment mock pays:
unauthenticated, one crafted request, no interaction, and limited information about the service, with no integrity or
availability impact. A lane that finds a fetcher in that module should write down what came back, not cloud credentials it
does not have.

## THE TEST

1. Find the fetcher and prove it fetches, before aiming it anywhere: register a listener (`interactsh-client`), send your
   listener's URL, and record the DNS and HTTP interaction that arrives with the server's egress address.
2. Separate DNS from HTTP. A DNS-only callback proves resolution, not a fetch; a request line and headers in your listener
   log prove the fetch.
3. Aim at loopback first, because it needs no cloud: `http://127.0.0.1:80/`, `http://[::1]:80/`, and a port the application
   itself listens on.
4. Aim at the metadata address in the plain form: `http://169.254.169.254/latest/meta-data/`, then
   `http://169.254.169.254/latest/meta-data/iam/security-credentials/`. If the response comes back, that is cloud
   credentials and the finding is finished.
5. Test IMDSv2 properly rather than concluding from a 401: the token is a `PUT` with the header
   `X-aws-ec2-metadata-token-ttl-seconds`, and a fetcher that cannot set methods or headers will fail. Record which of the
   two it is, because it changes what the finding is worth.
6. Bypass the name blocklist, one technique per request: a 302 from your listener to `169.254.169.254`; the address in
   decimal (`2852039166`), octal and hex; an IPv6 form; a DNS name you control that resolves to the link-local address; and
   `http://169.254.169.254.nip.io/` style wildcard resolvers.
7. Change the scheme where the client supports it: `file:///etc/passwd`, `gopher://`, `dict://`, `ftp://`. A `file://` read
   is a different finding from an HTTP fetch and is filed as a local file read.
8. If the response is blind, use the error text and timing: a refused port is fast, a filtered port times out, and an
   application error often echoes the resolved URL or the exception.
9. Hand off: a reachable internal service becomes its own surface (`playbooks/api-contract-first.md` on the internal host),
   and a readable file becomes a file-read finding.

**Artifact the attempt carries.** The fetcher's parameter or parser position, the listener log showing the server's own
request with its source address, and the response from the target that only the server could reach, with the address class
of that target named.

**Stop condition.** One reachable target that you could not reach from your own client: the listener, loopback, or the
metadata endpoint. Never read a credential beyond proving it is there (record the role name, not the secret), never aim at
a host you do not own unless it is the estate's own internal service, and stop at the first file read if `file://` works.

## THE CONTROL

What a positive answer looks like through the sanctioned path:

- **Your listener logged the server's own request.** Method, path, headers and the source address. That proves the fetch
  and proves the server, not your client, made it.
- **The application's own error for an unreachable host.** A URL that does not resolve returns the application's error
  naming the fetch failure, so the parameter is a fetcher and the code path is the one you think it is.
- **The benign case still works.** The same parameter with a legitimate URL returns the expected object, so the fetch is a
  feature and you have not simply broken the request.
- **A metadata 200 with a role name.** `iam/security-credentials/` returning a role is the proof; a 401 from IMDSv2 with
  the plain form is the control that tells you which metadata version is live.

## FALSE POSITIVES

- **A DNS-only callback read as SSRF.** Resolution happens in a resolver, not in a fetcher. Without an HTTP request line it
  is not proof.
- **Your own browser or client making the request.** Check the source address in the listener log.
- **A blocklist that resolves before it fetches.** The request never leaves the application; the error names the block, and
  that is a control.
- **A 401 from IMDSv2 read as "the fetch failed".** It proves reachability and a version, and the finding is the reach, not
  the token.
- **A WAF or egress proxy refusing your listener.** That is the estate's edge-versus-application problem; run
  `playbooks/edge-vs-app.md` before writing anything down.
- **A redirect you followed with your own client** rather than the server following it.
- **A URL echoed back in a preview field** that the server never fetched.

## WHAT IT PAYS

Cloud credentials from the instance role, which is usually the largest single finding available on a cloud-hosted estate;
internal services that were never meant to be reachable; and local file reads where the client supports `file://`. Rank it
by what the credential opens, not by the fact of the fetch.

## BENCHMARK

Accepted:

- The fetcher proven by the server's own request in your listener, with its source address.
- The target named with its address class (loopback, link-local, internal name), and the response that proves the reach.
- The blocklist behaviour per arm, where the application has one: which encoding or redirect it refused and which it did
  not.
- For a metadata hit, the role name and that the credential itself was not read.

Rejected:

- A DNS-only callback described as SSRF.
- A request that your own client made, with the listener log showing your address.
- An IMDSv2 401 described as a failed fetch.
- A cloud-credential impact claimed from a fetcher that only reached loopback.
- A file read presented as an SSRF when the client supports `file://` and the finding is a local file read.

## SOURCES

- [S1] https://portswigger.net/web-security/ssrf - Web Security Academy, server-side request forgery: the parameter that
  makes the server fetch, the loopback and internal-target shapes, and the blocklist bypass family (alternate address
  encodings, redirects, DNS names). The structure of steps 1 to 8.
- [S2] https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instancedata-data-retrieval.html - AWS EC2 user guide, accessing
  instance metadata: the `169.254.169.254` endpoint, the IMDSv2 session-token `PUT` with
  `X-aws-ec2-metadata-token-ttl-seconds`, and the header requirement. The reason step 5 separates IMDSv1 from IMDSv2
  instead of treating a 401 as a closed door.
- [S3] https://owasp.org/API-Security/editions/2023/en/0x11-t10/ - OWASP API Security Top 10 2023, API7:2023 Server Side
  Request Forgery: the API fetches a remote resource without validating the user-supplied URI. The class name to file
  under and the reason a fetcher is a class rather than a parameter.
- [I] Estate: `_knowledge/hybris-occ/PRIMITIVES.md` row 41 (a body or parameter reaching a server-side fetch, the
  `applepay/...` shape) and the class-axis rows `C46` and `C61`, the second of which is the blocklist-by-name failure this
  file's step 6 tests.
