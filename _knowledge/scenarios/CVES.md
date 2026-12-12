# CVE layer

A CVE is admitted for its idea, not its number. Each entry carries the same four fields as a scenario, plus
the component and version range (what makes it checkable on a target) and its exploitation status with the
source for that claim.

**Most CVEs were refused.** A CVE whose idea is a missing capability check on one plugin teaches nothing a
scenario entry does not already say better, and a scanner already covers it. What survives is the small set
whose mechanism travels.

**Total: 7 CVEs admitted.**

## Count per idea key

| Idea key | CVEs |
| --- | --- |
| a-later-layer-interprets-the-value | 3 |
| bearer-session-token-is-enough | 1 |
| data-binding-reaches-class-loader | 1 |
| request-value-reaches-a-query | 1 |
| build-trusts-what-it-does-not-verify | 1 |

### CVE-2021-44228 - Log4Shell: a logged string was expanded by the logger and fetched a remote class

**Scenario.** A string the attacker controlled (a header, a username, a search term) was logged by a Log4j 2 application. The logger expanded ${jndi:ldap://...} inside the message, made an outbound LDAP request and loaded the class it was served, which ran in the application's process.

**Idea.** Validation happened at the edge and the value was re-interpreted by a library two layers down, so the input was data to the code that accepted it and code to the code that logged it. The travelling rule: list every layer that interprets its input (loggers, template engines, expression languages, deserializers, shells) and ask what each one does with a string the previous layer approved.

**Precondition.** Any path where attacker-controlled text reaches a Log4j 2 message, including headers, form fields, chat messages and user-agent strings.

**Why it was missed / what would have stopped it.** The lookup feature was on by default and log messages were treated as inert text, so no one classified logging as a sink. The controls that would have stopped it: disabling message lookups, and an egress policy that does not allow the application to make arbitrary LDAP or RMI calls.

**Component and versions.** Component: Apache Log4j 2 (log4j-core). Affected: 2.0-beta9 through 2.14.1, in the ranges >=2.13.0 <2.15.0, >=2.4 <2.12.2 and >=2.0-beta9 <2.3.1. Fixed: 2.15.0, 2.12.2 and 2.3.1 (GHSA-jfh8-c2jp-5v3q).

**Exploited in the wild.** Yes. The joint CISA/FBI/NSA advisory states that according to public reporting Log4Shell and CVE-2021-45046 are being actively exploited, and that sophisticated actors were scanning for vulnerable systems (CISA AA21-356A, revised 2021-12-23).

**Tags.** domain: `other` | class: `injection / lookup expansion` | surface: `log-pipeline` | precondition: `nothing` | idea: `a-later-layer-interprets-the-value`

**Source.** https://github.com/advisories/GHSA-jfh8-c2jp-5v3q | published 2021-12-10 | grade V

### CVE-2022-22965 - Spring4Shell: data binding reached the class loader and wrote a file the server executed

**Scenario.** A Spring MVC application on JDK 9+ bound request parameters to a controller's object, and the binder walked into nested properties the developer never intended to expose. By reaching class.module.classLoader the researcher changed the logging configuration so that a JSP was written into the web root, then requested it and got code execution.

**Idea.** The binder is a generic mechanism that writes any parameter name into any reachable property, so the object graph is the attack surface and not the fields the developer declared. Any framework that binds request data to objects by name (Spring, Struts, ASP.NET model binding, Rails strong params gone wrong) has this question: how deep does the path go.

**Precondition.** A Spring MVC or WebFlux application on JDK 9+ that binds request parameters to an object, deployed as a WAR on Tomcat.

**Why it was missed / what would have stopped it.** The framework's binder treated the class loader as an ordinary property, and the deployment mode supplied the file-write sink. The controls that would have stopped it: a disallowed-fields list on the binder (the advisory's mitigation), and running the app as an executable jar rather than a WAR on Tomcat.

**Component and versions.** Component: Spring Framework. Affected: 5.3.0 through 5.3.17, and 5.2.19.RELEASE and earlier. Fixed: 5.3.18 per the advisory's table. The advisory notes the exploit requires a Tomcat WAR deployment and that a default Spring Boot executable jar is not exploitable by it.

**Exploited in the wild.** Not stated in the advisory read for this entry (spring.io/security/cve-2022-22965). Exploitation status was not verified elsewhere in this pass, so this field is a gap rather than a negative.

**Tags.** domain: `web` | class: `injection / mass assignment to gadget` | surface: `mutation` | precondition: `nothing` | idea: `data-binding-reaches-class-loader`

**Source.** https://spring.io/security/cve-2022-22965 | published 2022-03-31 | grade V

### CVE-2022-26134 - Confluence: an OGNL expression in the URL path was evaluated before authentication

**Scenario.** A request to a Confluence Server or Data Center instance carried an OGNL expression in the URL path. The expression was evaluated before the request was authenticated, so an unauthenticated caller ran arbitrary code on the instance.

**Idea.** An expression language was reachable from the request line itself, so the path was code and no authentication gate existed in front of it. Any product that builds a navigation or routing decision from a path segment by evaluating it (OGNL, SpEL, Velocity, EL) is one request away from the same outcome.

**Precondition.** An internet-facing Confluence Server or Data Center instance, before the fixed versions.

**Why it was missed / what would have stopped it.** The advisory does not describe the code defect. The controls that would have stopped it: authentication before path evaluation, and not evaluating expressions taken from the request.

**Component and versions.** Component: Atlassian Confluence Server and Data Center. Affected: all versions after 1.3.0 before the fixed releases. Fixed: 7.4.17, 7.13.7, 7.14.3, 7.15.2, 7.16.4, 7.17.4, 7.18.1.

**Exploited in the wild.** Yes. The advisory states Atlassian was made aware of current active exploitation of the unauthenticated RCE, and that its investigation found no evidence of exploitation of Atlassian Cloud.

**Tags.** domain: `web` | class: `injection / OGNL` | surface: `detail-endpoint` | precondition: `nothing` | idea: `a-later-layer-interprets-the-value`

**Source.** https://confluence.atlassian.com/doc/confluence-security-advisory-2022-06-02-1130377146.html | published 2022-06-02 | grade V

### CVE-2023-34362 - MOVEit Transfer: an unauthenticated SQL injection in the file-transfer app installed a web shell

**Scenario.** An internet-facing MOVEit Transfer web application was reached without credentials and its SQL injection was used to install a web shell named LEMURLOOT. The shell ran operating-system commands on the server and was used to steal data from the MOVEit databases, in a campaign that began on 27 May 2023.

**Idea.** A file-transfer appliance is a public, unauthenticated web application that sits next to the data it moves, so an injection there is both a database read and a foothold on the host. Appliances and gateways are worth reading as one surface: their own admin UI, their own database and their own filesystem.

**Precondition.** An internet-facing MOVEit Transfer web application on an affected version.

**Why it was missed / what would have stopped it.** The advisory set describes the exploitation and the mitigation (patch, and hunt for LEMURLOOT artefacts) and does not describe the code defect. The control that would have stopped it: parameterised queries on the public endpoints, and egress filtering on the appliance.

**Component and versions.** Component: Progress MOVEit Transfer. Affected: the internet-facing versions CISA lists, MOVEit Transfer 2023.0.0, 2022.1.x, 2022.0.x, 2021.1.x and 2021.0.x. Fixed: the patched release for each branch per Progress's guidance; the exact fixed build numbers were not captured in this pass.

**Exploited in the wild.** Yes. CISA states that from 27 May 2023 the CL0P ransomware gang exploited this previously unknown SQL injection, that internet-facing instances were infected with LEMURLOOT, and that CISA added the CVE to the KEV catalog on 2 June 2023 on evidence of active exploitation.

**Tags.** domain: `web` | class: `injection / SQLi to code` | surface: `detail-endpoint` | precondition: `nothing` | idea: `request-value-reaches-a-query`

**Source.** https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a | published 2023-06-07 | grade V

### CVE-2024-3094 - XZ Utils: the release tarball contained a build script the git repository did not

**Scenario.** The xz/liblzma 5.6.0 and 5.6.1 release tarballs carried a modified build-to-host.m4 that the git repository did not. The script injected code during packaging so that liblzma would interpose on OpenSSH's authentication path, and the backdoor was found because an unrelated SSH performance anomaly was investigated.

**Idea.** The artifact that consumers build from was not the artifact that reviewers read: the diff lived in the packaging step, so every review of the repository was correct and irrelevant. Any project where the published tarball is generated by a maintainer-controlled script has this gap, and the review has to happen on the artifact.

**Precondition.** A dependency consumed as a release tarball rather than a git checkout, and a maintainer account with publish rights.

**Why it was missed / what would have stopped it.** The review that would have caught it did not exist: the code that mattered was in the generated build input, and the maintainer account that produced it had been built up over roughly two years of legitimate contributions. The controls that would have stopped it: building from the repository rather than the tarball, and reviewing generated build inputs as code.

**Component and versions.** Component: xz / liblzma. Affected: 5.6.0 and 5.6.1 (the distributed tarballs; the repository does not contain the injection). Fixed: 5.6.2, which reverts the changes.

**Exploited in the wild.** No exploitation is reported in the disclosure. Andres Freund's oss-security post describes discovery through odd SSH behaviour, not an intrusion.

**Tags.** domain: `ci` | class: `supply chain / build artifact` | surface: `package-registry` | precondition: `needs-code` | idea: `build-trusts-what-it-does-not-verify`

**Source.** https://www.openwall.com/lists/oss-security/2024/03/29/4 | published 2024-03-29 | grade V

### CVE-2023-4966 - Citrix Bleed: an unauthenticated caller read session tokens out of a gateway's memory

**Scenario.** NetScaler ADC and NetScaler Gateway terminate sessions and hold the session tokens for them. An unauthenticated request to an appliance configured as a Gateway or as an AAA virtual server returned memory contents across a buffer boundary, and the session tokens in that memory are what the appliance then accepts as a logged-in session. Cloud Software Group's bulletin describes the class as "sensitive information disclosure" with CWE-119, states that there are no mitigating factors, and states that exploits on unmitigated appliances have been observed (S98).

**Idea.** On a device that terminates sessions, the session token is the whole of the authentication decision, so a defect that discloses memory is an authentication bypass that never touches a credential. The travelling rule: for every component that holds a bearer token in memory while it is in use, ask what an unauthenticated caller can make it return, and do not treat "the token is only in memory" as a control. It is the same idea as a token in a URL or in a log line - the token is not the secret, the store it sits in is.

**Precondition.** A component that terminates or brokers sessions and holds the session token, and that can be made to return memory contents to a caller with no session. The vendor names the configuration that must exist for this CVE: the appliance configured as a Gateway (VPN virtual server, ICA Proxy, CVPN, RDP Proxy) or as an AAA virtual server (S98).

**Why it was missed / what would have stopped it.** No published root-cause analysis was read for this entry, so this paragraph is judgement: a control that reads "no session, no data" has nothing to check when the response is memory rather than a record. What the sources support is the shape of the failure, not its cause. What would have stopped it on the estate: the vendor's fixed builds below, and for a defender, treating the gateway's memory as a credential store and not letting a session minted there be replayed anywhere that does not check where it came from.

**Component and versions.** Component: NetScaler ADC and NetScaler Gateway (Cloud Software Group). Affected: 14.1 before 14.1-8.50; 13.1 before 13.1-49.15; 13.1-FIPS before 13.1-37.164; 12.1-FIPS before 12.1-55.300; 12.1-NDcPP before 12.1-55.300; the 12.1 branch is end-of-life and vulnerable. Fixed: 14.1-8.50, 13.1-49.15, 13.1-FIPS 13.1-37.164, 12.1-FIPS 12.1-55.300, 12.1-NDcPP 12.1-55.300 (S98).

**Exploited in the wild.** Yes, in the vendor's own words: "Exploits of CVE-2023-4966 on unmitigated appliances have been observed", added in the bulletin's 2023-10-17 revision (S98).

**Tags.** domain: `cloud` | class: `memory disclosure / session token leakage` | surface: `edge-appliance` | precondition: `nothing` | idea: `bearer-session-token-is-enough`

**Source.** https://support.citrix.com/external/article/CTX579459/netscaler-adc-and-netscaler-gateway-secu.html | revisions through 2023-11-20, fetched 2026-12-07 | grade V

### CVE-2021-22204 - ExifTool: an annotation string inside an image was run as Perl

**Scenario.** ExifTool parses DjVu annotation chunks. In `ParseAnt` the parser accumulates a quoted token, escapes the characters it expects to be dangerous, and passes the result to Perl's `eval` inside double quotes so that C escape sequences expand. A crafted DjVu file whose annotation carries a backslash, a newline and a quote breaks out of the quoted string, and the rest of the annotation runs as Perl in ExifTool's process. The finder's route in was a search for `eval` in a Perl codebase and the `ParseAnt` call site (S99).

**Idea.** A format parser treated a piece of a file as data and handed it to a language that executes strings, so the value was approved by one layer and interpreted by another. The travelling rule: an `eval`, a template, a shell or a deserializer reachable from a parser is a sink, and escaping characters before an `eval` is a denylist that the escaper's own edge cases defeat - the fix is to take the interpreter out of the path, not to lengthen the denylist.

**Precondition.** A service that runs ExifTool over files a user supplies, on a version in the affected range, where the file type is decided by the uploader rather than by the service. The reachability that made it serious is a web application that runs metadata extraction on uploads: the CVE record's references include an exploit titled "GitLab Unauthenticated Remote ExifTool Command Injection" (S100).

**Why it was missed / what would have stopped it.** The `eval` was there for a legitimate reason - expanding C escape sequences - and the code escaped the characters it knew about, so a review that read the escaping as sufficient would pass it; the writeup shows the escaping was incomplete for the backslash-newline-quote case (S99). What would have stopped it: removing the `eval`, or a fixed version. For a defender holding this shape: any upload path that shells out to a metadata tool is the same sink with a different name.

**Component and versions.** Component: ExifTool (Perl). Affected: 7.44 and up, before 12.24; the CVE record states the range as `>=7.44, <12.24` and the writeup's reference list carries the 12.24 changelog (S100, S99).

**Exploited in the wild.** The CVE record states no in-the-wild exploitation, and none was found in the two sources read. The GitLab reference is a reachability fact, not an exploitation claim (S100).

**Tags.** domain: `other` | class: `injection / parser reaches eval` | surface: `file-upload` | precondition: `nothing` | idea: `a-later-layer-interprets-the-value`

**Source.** https://devcraft.io/2021/05/04/exiftool-arbitrary-code-execution-cve-2021-22204.html | published 2021-05-04 | grade O

## Ideas from CVEs that are still live on surfaces we hold

**Every line here is a hypothesis, not a finding.** None of it is a claim that the estate is vulnerable: it is
the idea, and where on our own surfaces to look for it. A positive would be a request that shows the behaviour,
not a version number that matches.

- **`request-metadata-reaches-query`** - hybris OCC and ASM: look for reporting or audit tables fed from request headers, then read the query that inserts them.
- **`filter-language-is-a-query-language`** - OCC list and search endpoints that accept $filter/$query style parameters, and the Spartacus search facade.
- **`object-id-trusted-from-client`** - the per-user OCC routes and cart/order objects the stack axis already maps; the check to look for is ownership of the object, not of the cart.
- **`argument-injection-into-cli`** - Data Hub and the impex importers, and any WordPress plugin that shells out to ImageMagick or ffmpeg.
- **`third-party-parser-decides-what-the-file-is`** - media and impex upload in hybris, and the WordPress upload path.
- **`otp-not-bound-to-the-object`** - the clinical booking flows: meddbase anonymous booking and healthhero enrolment by code.
- **`check-then-act-race`** - loyalty, coupon and voucher redemption in the Superdrug programme, where a single-use value is read and then written.
- **`name-resolution-spans-two-trust-domains`** - any JS or PHP build in the estate that installs from a private registry without scope pinning.
- **`instructions-and-data-share-one-channel`** - Mattermost bots and any assistant plugin that reads channel content.
- **`dangling-dns-record-is-claimable`** - the programme's own subdomains: one DNS lookup per host, and a request to the SaaS provider that the CNAME names.

