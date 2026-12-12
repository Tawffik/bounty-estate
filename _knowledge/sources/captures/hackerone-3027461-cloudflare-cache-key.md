fetched 2026-12-10 from https://hackerone.com/reports/3027461

HackerOne #3027461, Cloudflare public bug bounty - bypass of Cloudflare's cache keys and WAF via header override. Captured as text from the report page (the page is client-rendered; this is the
rendered summary and timeline). This capture supports the `CACHE-DESYNC` class file: a request header the cache key does not include.

[1] Cloudflare Public Bug Bounty | Report #3027461 - Bypass of Cloudflare's Cache Keys and WAF via header overflow | HackerOne — hackerone.com
https://hackerone.com/reports/3027461

Cloudflare Public Bug Bounty | Report #3027461 - Bypass of Cloudflare's Cache Keys and WAF via header overflow | HackerOne

Summary by Cloudflare Public Bug Bounty

A limitation in our HTTP request header parsing in Front Line (FL) processing enables attackers to bypass defined rulesets. The maximum amount of headers being parsed by openresty is 100 HTTP headers including internal ones. This problem applies to any ruleset on HTTP headers. Attackers are able to bypass for instance WAF rules and perform cache forcing/poisoning. Our WAF team implemented a global rule to block, when too many headers were provided (https://developers.cloudflare.com/changelog/2025-10-20-waf-release/), which is recommended to be enabled. We want to emphasize that https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/http.request.headers.truncated/ indicates if rulesets is not seeing all the request headers. Moreover, the length problem of parsed HTTP headers will be mitigated with the rollout of our new Front Line implementation.

Summary by david96

# Summary

A vulnerability in HTTP request header processing allowed attackers to exploit cache poisoning attacks on all Cloudflare customers. By appending a keyed header after an overflow triggered by exceeding `94` headers, attackers could manipulate cache behavior.

- The vulnerability enabled attackers to bypass Cloudflare’s Cache Key configuration, refer to Cloudflare Cache Key documentation. Both custom and default keyed headers were excluded from the Cache Key evaluation when the header count exceeded `94`.
- This also allowed attackers to force caching of assets not intended for caching, bypassing Cache Rules. For example, responses configured to avoid caching based on specific headers or cookies were cached.
- When the header count surpassed `94`, Cloudflare’s evaluation of Cache Rules, Custom Cache Keys, and Default Cache Keys ceased.

e.g

Code• 113 Bytes

1 [94+ headers with arbitrary data] 2 1: 1 3 1: 1 4 1: 1 5 1: 1 6 1: 1 7 1: 1 8 X-HTTP-Method-Override: HEAD 9 Host: victim.com 10...

Attackers could add a header initially in the cache key (e.g., `X-HTTP-Method-Override`) to manipulate the response and cache incorrect or malicious content to be served in subsequent responses. 

This led to cache poisoning denial of service, and stored XSS attacks.

## WAF Bypass

Attackers could also bypass Cloudflare’s Web Application Firewall (WAF) and both custom and managed firewall rules, allowing malicious requests to reach the origin server uninspected.

This vulnerability could be exploited to achieve stored XSS through cache poisoning and WAF bypass. For example, consider a website with a strict rule that prohibits closing tags (e.g., ` `) and reflects the `User-Agent` header in its responses. The website's WAF returns a 403 error page if the request lacks the header overflow. By manipulating the `User-Agent` an attacker could chain these issues to poison the cache, and achieve stored XSS.

Code• 127 Bytes

1 [94+ headers with arbitrary data] 2 1: 1 3 1: 1 4 1: 1 5 1: 1 6 1: 1 7 1: 1 8 User-Agent: 9 Host: victim.com 10...

## Current Front Line (FL) Behavior:

As noted in the Cloudflare Ruleset Engine documentation, the current Front Line does not mitigate this issue. Header truncation detection (`http.request.headers.truncated`) is recommended to identify and block requests with excessive headers: https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/http.request.headers.truncated/

> Hi @david96, w.r.t WAF bypass - the behavior will stay like this with the current Front Line (FL): https://developers.cloudflare.com/ruleset-engine/rules-language/fields/reference/http.request.headers.truncated/ After a full migration to our new Front Line layer, WAF will have the capability to inspect/block all headers...

## This report was awarded $1,250

Timeline 

david96

 submitted a report to Cloudflare Public Bug Bounty.

March 12, 2025, 9:03am UTC

mschwarzl

Cloudflare Public Bug Bounty staff

April 17, 2025, 9:54am UTC

mschwarzl

Cloudflare Public Bug Bounty staff

updated the severity from medium to high. 

April 17, 2025, 9:54am UTC

mschwarzl

Cloudflare Public Bug Bounty staff

April 22, 2025, 5:33pm UTC

david96

April 22, 2025, 6:09pm UTC

rewarded godiego with a bounty. 

April 23, 2025, 2:31am UTC

rewarded david96 with a bounty. 

April 23, 2025, 2:31am UTC

david96

invited another hacker as a collaborator. 

April 24, 2025, 4:58pm UTC

david96

invited another hacker as a collaborator. 

April 25, 2025, 9am UTC

albinowax

joined this report as a collaborator. 

April 25, 2025, 9:07am UTC

david96

Cloudflare Public Bug Bounty staff

Cloudflare Public Bug Bounty staff

closed the report and changed the status to Resolved. 

May 13, 2025, 7:55am UTC

david96

requested to disclose this report. 

May 13, 2025, 5:46pm UTC

david96

cancelled the request to disclose this report. 

May 19, 2025, 1:36am UTC

david96

requested to disclose this report. 

June 20, 2025, 3:07pm UTC

June 23, 2025, 12:44pm UTC

david96

October 1, 2025, 5:36pm UTC

Cloudflare Public Bug Bounty staff

agreed to disclose this report. 

November 18, 2025, 8:08am UTC

This report has been disclosed. 

November 18, 2025, 8:08am UTC

March 10, 2025, 12:38am UTC

High (7 ~ 8.9)

Disclosed

November 18, 2025, 8:08am UTC

Weakness

Improper Access Control - Generic

CVE ID

None

Bounty

Hidden 

Total reward
