# X67 - bugbounty.wiki class page, ssrf: disclosed reports and how many carried a public bounty
fetched 2026-12-08 by the class-knowledge lane from https://bugbounty.wiki/class/ssrf

[1] SSRF: how it works, what to try, and real reports | bugbounty.wiki — bugbounty.wiki
https://bugbounty.wiki/class/ssrf

SSRF: how it works, what to try, and real reports | bugbounty.wiki

# Server-side request forgery (SSRF)

The server can be made to fetch an address the attacker chooses, reaching internal services, cloud metadata or other customers' data.

 disclosed reports 

2,011

 with a public bounty 

127

 median public bounty 

$1,500

 highest public bounty 

$42k

## How it works

Full lesson

The pattern behind every report in this class.

Server-side request forgery is when an application takes a destination from the user and makes an outbound request to it from the server. The program cares because the server often sits somewhere the attacker cannot reach directly, so the request can be aimed at internal services, cloud instance metadata or other hosts behind the firewall. The evidence shows this pattern across a very wide range of features, from webhook registration and image fetching to PDF renderers and XML-RPC pingbacks.

What it usually leads to depends on what the server can reach. Many reports are blind, where the only proof is a callback to a listener the hunter controls, while others return the fetched content and expose cloud credentials, internal pages or port state through error differences. The database shows a large number of reports, with a smaller proportion paid, which fits a class where impact and scope decide the outcome.

It turns up most often wherever a feature fetches a URL on the user's behalf: webhook and callback registration, avatar and image import from a URL, link previews, PDF and SVG rendering, import and migration tools, proxy endpoints and cloud connector settings. WordPress xmlrpc.php pingback and cloud metadata access are recurring themes in the evidence.

The core mistake is accepting a user-supplied destination and fetching it without restricting where the request can go. The application may validate the string, but the outbound client resolves and connects independently, so the check and the request can disagree. The evidence shows this repeatedly where the validator resolved the hostname at validation time and the request re-resolved it with no revalidation or IP pinning.

## Things to try

All 1,205

Each line worked in a disclosed report. Test only what a program's scope allows.

### Other 173

- Make the server issue requests on your behalf to reach internal networks and escalate privileges.
- Load the share upload service with cyclic requests to exploit a long server-side request timeout for denial of service.
- Influence the port or protocol parameters of an SDK session setup so the request token call goes to a host you control and leaks the client secret.
- Replace the source URL in a captured Sentry error request with a host you control and confirm the server fetches it.

### Cloud metadata access 139

- Send a specially crafted request to the user portal to make it request internal Azure Stack resources.
- Submit a link pointing at the cloud metadata service through the upload companion's get endpoint and download the resulting file to read the metadata.
- Register an HTTP check pointing at the cloud metadata URL and read the returned token from the response.
- Point a template iframe source at the cloud metadata endpoint and see whether the response is returned.

### Server-side fetch components 129

- Change an image URL parameter in a profile update to a callback address, then remove the type parameter and resend to see the response body.
- Point an image converter at a domain you control that redirects to an internal address, then vary the port and hostname to scan.
- Upload a crafted video whose HLS playlist references external files and check your server logs for requests from the transcoder.
- Crawl the app and inspect history for a url parameter on an image viewer, then load an external SVG.

### Proxy and URL query endpoints 105

- Send arbitrary HTTP requests through the ideas portal and read the response bodies to proxy to internal applications.
- Call a public controller method directly through the default route with a URL parameter pointing at localhost and at a redirect script.
- Pass a URL to an unauthenticated provider logo endpoint and check whether the server fetches it and reflects the response.
- Send a POST to a GeoServer TestWfsPost endpoint with a URL parameter and Host header pointing at your domain and check for a server-side request.

### DNS rebinding and filter bypass 102

- Put an encoded newline between an internal address and the rest of a url parameter to bypass the restriction, then use response timing to tell open from closed ports.
- With one local IP allowed in outbound request settings, try other local IPs to see if DNS rebinding protection is bypassed.
- Fuzz hostname restrictions in an alerting and actions feature to find parser differences that bypass the filter.
- Try characters such as a hash in the host component of an LDAP URI to bypass host validation.

## Bypasses and variations

All 169

- Supply a legitimate external URL that passes string checks and then redirects to an internal address, since the HTTP client follows redirects without re-validating.
- The SSRF protection filter was bypassed using IPv6/IPv4 address embedding.
- Encode the injected markup in full-width Unicode characters so the ASCII-only filter misses it and the parser normalises it.
- Use a parsing discrepancy between the security check's parser and the fetcher's parser to reach an interface or address the check meant to block.
- Use a host form that refers to localhost to get past a private range blacklist.
- Use DNS rebinding that flips a domain's address from public to internal between checks.

## Typical fixes

- Restrict server-side fetches to an allowlist of external destinations and block link-local and internal address ranges.
- Validate the resolved IP with network primitives that understand CIDR ranges and address families, and pin the checked address for the actual connection.
- Re-apply destination checks after every redirect and normalise alternative address notations before comparing against a blocklist.
- Use IMDSv2 and least-privilege instance roles, and keep credentials out of instance startup data.
- Re-validate the final destination after every redirect rather than only the first.
- Create the viem client with CCIP-Read disabled or with guarded request options so the internal fetch uses the application's safe-fetch checks.

## Tips for beginners

- Start with features that obviously fetch a URL on your behalf: webhook registration and test buttons, avatar or image from URL, link previews, import tools, PDF and SVG export, and connector settings that store a remote API URL. These are the places the evidence shows most often.
- Check whether the destination is validated before the request is made, and whether the validation and the fetch use the same resolution. If you can make the server call a listener you control, you have a finding; then try to show what else it can reach.
- Use a controlled domain with a very short TTL that returns a public address on the first lookup and an internal address later, then trigger the webhook. This tests the time-of-check to time-of-use gap the evidence describes.
- Test redirects. Point a URL-fetching field at your own server that returns a redirect to an internal address and check whether the destination is revalidated. The evidence shows many fixes were needed because the final destination was not re-checked.
- For WordPress targets, check whether xmlrpc.php is reachable and whether pingback.ping is enabled, then use it to make the server call a listener you control. This is a recurring finding in the evidence and needs no authentication.
- Aim at cloud metadata only where it is in scope and you can show a concrete result, such as returned instance information or temporary credentials. Do not stop at a blind callback if the program expects impact; the evidence shows paid reports where metadata content was read back.

## Start here: a reading path

Open the path

Clear reports in order, easiest first.

1. 1

Mailpit is Vulnerable to Server-Side Request Forgery (SSRF) via Link Check API

The doHead() function creates an HTTP client without a DialContext hook or IP validation, so it will connect to any address including loopback, private, and link-local ranges.

Beginner
2. 2

Open WebUI vulnerable to Server-Side Request Forgery (SSRF) via Arbitrary URL Processing in /api/v1/retrieval/process/web

The application fails to validate or restrict the URL supplied by the user before fetching it, allowing requests to private IP ranges, localhost, and cloud metadata endpoints.

Beginner
3. 3

Ech0: Unauthenticated SSRF in GetWebsiteTitle allows access to internal services and cloud metadata

Likely the endpoint passes a user-supplied URL directly to an HTTP client without validating the scheme, host, or resolved IP address, and the route is public with no authentication.

Beginner
4. 4

BentoML SSRF Vulnerability in File Upload Processing

The file upload handlers automatically download files from user-provided URLs without validating that the URLs do not point to internal networks, localhost, or cloud metadata endpoints.

Beginner
5. 5

AVideo has Unauthenticated SSRF via plugin/Live/test.php

The endpoint takes a user-controlled URL, checks only that it starts with 'http', and fetches it without authentication, an allowlist or blocking of internal address ranges.

Beginner
6. 6

Cowrie has a SSRF vulnerability in wget/curl emulation enabling DDoS amplification

Likely the emulated shell commands performed genuine outbound HTTP requests without any rate limiting or destination restrictions.

Beginner
7. 7

GHSL-2023-266_GHSL-2023-267: Blind server-side request forgery (SSRF) vulnerabilities in Audiobookshelf - CVE-2023-51665, CVE-2023-51697

The application passed user-controlled URL parameters directly to an HTTP client without validating or restricting the destination.

Beginner
8. 8

Flowise affected by Server-Side Request Forgery (SSRF) in HTTP Node Leading to Internal Network Access

The Flowise HTTP Node allows user-controlled URLs without restrictions on private IP ranges or localhost, enabling SSRF. An attacker can force the server to make requests to internal services, potentially reading cloud metadata or modifying internal resources.

Beginner

## Guides and techniques

The best explainers, cheat sheets and technique posts on SSRF, from around the web.

- K2 ![](https://bugbounty.wiki/logos/kd-200.medium.com.webp) 

The AWS Metadata Attack (IMDS) Deep Dive

Deep dive into abusing the AWS instance metadata service to steal cloud credentials during SSRF attacks.

 Technique kd-200.medium.com 3 Aug 
- IC ![](https://bugbounty.wiki/logos/intigriti.com.webp) 

Exploiting PDF generators: A complete guide to finding SSRF vulnerabilities in PDF generators

Practical guide to finding and escalating SSRF in HTML to PDF generators, including blind cases and cloud metadata access.

 Explainer intigriti.com 
- BC ![](https://bugbounty.wiki/logos/blackhillsinfosec.com.webp) 

Hunting for SSRF Bugs in PDF Generators

Explains how PDF generation features can be probed for server side request forgery and how to exploit them.

 Methodology blackhillsinfosec.com 11 Jan 2024 
- IC ![](https://bugbounty.wiki/logos/intigriti.com.webp) 

SSRF: A complete guide to exploiting advanced SSRF vulnerabilities

A deep SSRF guide covering host and protocol whitelist bypasses, PDF generator abuse, second-order and blind cases and DNS rebinding.

 Methodology intigriti.com 
- BA ![](https://bugbounty.wiki/logos/blog.assetnote.io.webp) 

A Glossary of Blind SSRF Chains

Catalogues blind SSRF exploitation chains through cloud metadata, internal services and protocol handlers.

 Cheat sheet blog.assetnote.io 13 Jan 2021 

## Highest paid

## Techniques

- Cloud metadata access 540
- Blind SSRF 461
- SSRF through PDF or image rendering 79

Reports disclosed per year Peak 2026: 857

2001 2026

Reports disclosed per year

| 2001 | 2 |
| --- | --- |
| 2006 | 1 |
| 2012 | 1 |
| 2014 | 6 |
| 2015 | 6 |
| 2016 | 22 |
| 2017 | 44 |
| 2018 | 52 |
| 2019 | 61 |
| 2020 | 91 |
| 2021 | 81 |
| 2022 | 85 |
| 2023 | 96 |
| 2024 | 138 |
| 2025 | 205 |
| 2026 | 857 |

## Where it turns up

## Programs that disclosed the most

- MI ![](https://bugbounty.wiki/logos/microsoft.com.webp) Microsoft 71
- ZD ![](https://bugbounty.wiki/logos/zerodayinitiative.com.webp) Zero Day Initiative 66
- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) GitLab 51
- OO ![](https://bugbounty.wiki/logos/openclaw.github.io.webp) openclaw/openclaw 39
- GS GitHub Security Lab 35
- JE ![](https://bugbounty.wiki/logos/jenkins.io.webp) Jenkins 34
- US ![](https://bugbounty.wiki/logos/defense.gov.webp) U.S. Dept Of Defense 26
- NE ![](https://bugbounty.wiki/logos/nextcloud.com.webp) Nextcloud 22
- MP ![](https://bugbounty.wiki/logos/mervinpraison.github.io.webp) MervinPraison/PraisonAI 17
- GO ![](https://bugbounty.wiki/logos/google.com.webp) Google 16
