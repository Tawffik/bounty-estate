# X69 - bugbounty.wiki class page, cache: disclosed reports and how many carried a public bounty
fetched 2026-12-08 by the class-knowledge lane from https://bugbounty.wiki/class/cache

[1] Cache bugs: how it works, what to try, and real reports | bugbounty.wiki — bugbounty.wiki
https://bugbounty.wiki/class/cache

Cache bugs: how it works, what to try, and real reports | bugbounty.wiki

# Web cache poisoning and deception

A cache and the origin disagree about a request, so a poisoned response is served to everyone or a private page is stored as public.

 disclosed reports 

313

 with a public bounty 

24

 median public bounty 

$1,000

 highest public bounty 

$9,700

## How it works

Full lesson

The pattern behind every report in this class.

Web cache poisoning and deception are two sides of the same problem: a shared cache stores something it should not, or stores it under a key that does not capture everything that shaped the response. In poisoning, an attacker slips a value into an unkeyed input so the cached copy served to everyone is wrong or malicious. In deception, the attacker gets a private or sensitive response stored under a public-looking URL, then reads it back without credentials. Both matter to bug bounty programmes because a single poisoned entry can affect every visitor of a page, and a deceived entry can leak another user's data at scale.

The impact ranges from reflected content and phishing to full account compromise. Cached responses have carried session tokens, API keys, private profile JSON and admin data, and poisoned redirects or links have pointed users at attacker domains. Some reports show denial of service when cached errors or redirect loops take a page down for everyone. Programmes care because the flaw usually sits in shared infrastructure, so one finding can cover many users and many endpoints.

It turns up wherever a CDN or reverse proxy sits in front of dynamic code. Common places are pages that build absolute links from the Host or forwarded-host headers, dynamic endpoints that can be reached by appending a static file extension, GraphQL endpoints accepting GET, Next.js server-rendered routes, package registries and artifact caches, CI/CD caches, and cache management endpoints that accept purge requests. DNS resolvers and browser caches have also been hit, though those are a different flavour of the same trust mistake.

The core idea is a mismatch between what the cache uses to identify an entry and what the backend uses to build the response. The cache keys on the URL, maybe a few headers, and decides cacheability from the path or extension. The backend may also read other headers, cookies, query parameters or duplicate headers. Anything the backend reads but the cache ignores is an unkeyed input, and that is the lever.

## Things to try

Each line worked in a disclosed report. Test only what a program's scope allows.

### Host header and forwarded-host poisoning 32

- Send a request with a modified Host header and then a normal request to see whether the injected host is served from cache.
- Send a request for a page with the Host header set to a domain you control and check whether links in the returned page are rewritten to that domain.
- After confirming the Host header is reflected into links, request the same page again without the header and see whether the poisoned response is served from cache.
- Set the Host header to an arbitrary domain on the homepage and signup pages and check whether links are injected or users redirected.

### Unkeyed header discovery and reflection 26

- Inject CRLF sequences through an unkeyed parameter such as utm_content and check whether a cached JavaScript file is poisoned.
- Use Fetch to send a request with headers that cause a malicious response to be cached, then force navigation to the same URL to load the poisoned response.
- Inject a header value through a path parameter and check whether it is reflected into the response headers and then cached.
- Find an analytics collection endpoint, send requests with custom headers that influence the response, wait for caching, then fetch without headers and read the cached data.

### Web cache deception via crafted URLs 22

- Request the cart, checkout and account pages with an extra plus, minus or dot before the path and check whether the no-cache headers are missing.
- Trick a user into opening a crafted link on a subdomain and then retrieve the cached sensitive information yourself.
- Craft a URL using path confusion that ends with an .avif extension, trick a user into clicking it and then retrieve the cached content from the edge.
- Have a victim visit a search URL ending in an image extension with a query string, then request the same URL from another browser and grep the response for the session token.

### Error page and 404 caching 15

- Send a request with a cache-busting query string and an invalid app-instance routing header, then request the same URL without cookies to see whether the cached 404 is served.
- Send a request with an Accept-Version header to a non-versioned Fastify route behind a CDN and check whether the resulting 404 is cached for normal requests.
- Send a request for a cached JavaScript file with an invalid custom header and check whether a 501 error replaces the cached response.
- Add a cache-buster parameter and an X-Forwarded-Host header with a value that causes a 404, then open the URL in an incognito window to confirm the cached 404.

### Internal endpoints, debug pages and metadata 12

- Look for cacheable internal debug or status endpoints behind a CDN and check whether their responses are served to unauthenticated users.
- Enumerate subdomains for legacy or internal names, resolve them, and probe for live internal endpoints such as user exports.
- Look for internal operations dashboards that are publicly reachable without authentication and probe their cache preview features.
- Point a forwarded-host header at an internal hostname and at the cloud metadata address and check whether internal service names or instance metadata appear in the cached response.

## Bypasses and variations

- Add a cache buster parameter while testing so other users are not affected.
- Use a unique cache-buster parameter to isolate a victim's cached response.
- Repeat the Host header port poisoning across many paths to make large parts of the domain unreachable, getting around an earlier fix.
- Bypass Cache Deception Armor by appending an .avif extension that the page rule does not treat as non-cacheable.
- Request .js files because the WAF does not inspect them, letting a malicious User-Agent be cached.
- Use a single-packet attack to get past WAF rate limiting while poisoning the cache.

## Typical fixes

- Include every header, cookie and parameter that affects the response in the cache key.
- Build absolute URLs from a fixed configured hostname rather than the Host or forwarded-host header.
- Make the cache and origin agree on which URLs are static and cacheable.
- Set private or no-store cache directives on authenticated and personalised responses.
- Do not cache error responses, and serve generic error pages without debug data.
- Do not cache responses containing session cookies or user-specific data.

## Tips for beginners

All 14

- Start by spotting cacheable responses. Look for public cache headers, cache hit indicators and age values on pages and APIs you can reach. Confirm the cache is actually storing the response before you try to poison or deceive it, otherwise you are testing nothing.
- Use a unique cache buster on every test so you do not affect other users. This is the single most common beginner mistake and it can turn a valid finding into an incident. Keep the buster in place until you have confirmed the behaviour, then remove it only to prove the clean URL is served the poisoned copy.
- Hunt for unkeyed inputs. Try forwarded-host, forwarded-scheme, forwarded-port, original-URL and host variants, and watch whether their values appear in the response. If they do and the cache does not vary on them, you have a candidate. Header guessing tools help, but manual checks on a few likely headers often find the same thing.
- For deception, append a static file extension to a personalised or authenticated endpoint while logged in, then request the same URL without cookies. Look for private JSON, tokens or profile data. Try this on profile APIs, GraphQL GET endpoints, CV or export downloads, and account pages.
- Check whether error responses are cached. Send a request that triggers a 404 or 502 through an unkeyed header or parameter, then request the clean URL and see whether the error is served. Cached errors are a reliable denial of service and a good way to show impact without needing script execution.
- Test purge endpoints carefully. If a cache management endpoint accepts unauthenticated purge requests, you can demonstrate impact by clearing an entry and observing the change. Do this on your own test entry first and avoid disrupting production traffic.

## Start here: a reading path

Open the path

Clear reports in order, easiest first.

1. 1

Fiber's cache middleware default key generator ignores query string, causing response mix-up across distinct query parameters

The default cache key generator uses only the request path and does not include the query string, so different query parameters map to the same cache entry.

Beginner
2. 2

PURGE is not authenticated

Likely the caching layer (Varnish) was configured to accept PURGE requests from any client without authentication or IP restriction.

Beginner
3. 3

Caching Trouble: The Public Cache That Leaked Private User Data

The endpoint returned personalised data with a Cache-Control header of public, max-age=86400 and lacked a Vary header, so shared caches stored and served the response to other users.

Beginner
4. 4

Web Cache Deception : Comment j’ai volé la clé API d’un utilisateur avec Burp Suite

Likely the cache keyed on the full URL including the static-looking extension, while the origin server ignored the extra path segment and returned the private page, so the private response was cached publicly.

Beginner
5. 5

Practical Web Cache Poisoning

Likely the cache key does not include all request inputs that affect the response, so an attacker-controlled header can alter the cached response served to other users.

Intermediate
6. 6

How I Took a Website Completely Offline with a Funky Cache Poison

Likely the CDN cached responses based on a small set of predictable cookie values, and the server returned an empty response when a specific header was present, allowing an attacker to poison all cache variants.

Intermediate
7. 7

Cache poisoning DoS in CloudFoundry gorouter (CVE-2020-5401)

Likely the gorouter returned a cacheable 404 response for requests with an invalid X-CF-APP-INSTANCE header, and the caching layer did not include that header in the cache key.

Intermediate
8. 8

pnpm no-script global cache poisoning via overrides / `ignore-scripts` evasion

Likely, pnpm does not isolate or revalidate cached npm metadata per workspace, so overrides from one project persist in the global cache and affect others.

Intermediate

## Guides and techniques

The best explainers, cheat sheets and technique posts on Cache bugs, from around the web.

- YE ![](https://bugbounty.wiki/logos/yeswehack.com.webp) 

Cache key injection: Smuggling poison through the door

Shows how cache key injection lets attackers smuggle poisoned responses past cache defences, with practical exploitation notes.

 Technique YesWeHack 17 Sep 
- XM ![](https://bugbounty.wiki/logos/xalgord.medium.com.webp) 

Web Cache Deception: How a Harmless .css Becomes Full Account Ta

Explains web cache deception, where cache and origin parse paths differently, letting attackers read victims' cached authenticated responses.

 Technique xalgord.medium.com 23 Oct 
- PN ![](https://bugbounty.wiki/logos/portswigger.net.webp) 

Web Cache Deception

PortSwigger explains web cache deception, how cached responses leak private data and how to test for it.

 Explainer portswigger.net 
- MC ![](https://bugbounty.wiki/logos/medium.com.webp) 

The Cache Poisoning Bible: Part 3 — Advanced Weaponization & Critical Impact Chains

Third part of a cache poisoning series covering advanced weaponisation and chaining to achieve critical impact.

 Technique medium.com 23 Nov 2025 
- YC ![](https://bugbounty.wiki/logos/yeswehack.com.webp) 

HTTP header hacks: basic and advanced exploit techniques explored

Explores HTTP header exploitation including cache-poisoned denial of service, Vary abuse and reverse proxy misconfigurations with real examples.

 Technique yeswehack.com 15 Apr 2025 

## Highest paid

The biggest public bounties for Cache bugs.

- PA ![](https://bugbounty.wiki/logos/paypal.com.webp) 

DoS on PayPal via web cache poisoning

 Medium PayPal HackerOne 23 Oct 2019 

$9,700 
- OC ![](https://bugbounty.wiki/logos/openai.com.webp) 

ChatGPT Account Takeover - Wildcard Web Cache Deception

 OpenAI (ChatGPT) Write-up 4 Feb 2024 

$6,500 
- VN 

Next.js and cache poisoning: a quest for the black hole

 vercel/next.js Write-up 

$5,000 
- SH ![](https://bugbounty.wiki/logos/shopify.com.webp) 

DoS Vulnerability via Cache Poisoning on cdn.shopify.com and shopify-assets.shopifycdn.com

 Medium Shopify HackerOne 4 Jun 2025 

$3,800 
- SH ![](https://bugbounty.wiki/logos/shopify.com.webp) 

https://themes.shopify.com::: Host header web cache poisoning lead to DoS

 Medium Shopify HackerOne 8 Apr 2021 

$2,900 
- HA ![](https://bugbounty.wiki/logos/hackerone.com.webp) 

Denial of service via cache poisoning

 Medium HackerOne 22 Dec 2018 

$2,500 
- WU ![](https://bugbounty.wiki/logos/medium.com.webp) 

My first two valid and rewarded Web Cache Deceptions, earning $2250

 Write-up 

$2,250 
- GL ![](https://bugbounty.wiki/logos/glassdoor.com.webp) 

Caching the Un-cacheables - Abusing URL Parser Confusions (Web Cache Poisoning Technique)

 Glassdoor Write-up 2 Sep 2022 

$1,700 

## Newest reports

Follow Cache bugs and get each week's new disclosures in one short email.

## Techniques

- Web cache poisoning 221
- Web cache deception 64

Reports disclosed per year Peak 2026: 100

2008 2026

Reports disclosed per year

| 2008 | 1 |
| --- | --- |
| 2013 | 1 |
| 2014 | 3 |
| 2016 | 3 |
| 2017 | 4 |
| 2018 | 8 |
| 2019 | 7 |
| 2020 | 8 |
| 2021 | 16 |
| 2022 | 13 |
| 2023 | 9 |
| 2024 | 26 |
| 2025 | 63 |
| 2026 | 100 |

## Where it turns up

- Cloudflare 59
- Node.js 22
- Python 14
- nginx 13
- Next.js 9
- Apache HTTP Server 6
- Java 6
- Ruby on Rails 5
- GraphQL 5
- Go 5

## Programs that disclosed the most

- GI ![](https://bugbounty.wiki/logos/gitlab.com.webp) GitLab 6
- NU ![](https://bugbounty.wiki/logos/nodejs.github.io.webp) nodejs/undici 6
- VN ![](https://bugbounty.wiki/logos/vercel.github.io.webp) vercel/next.js 5
- SH ![](https://bugbounty.wiki/logos/shopify.com.webp) Shopify 5
- GC ![](https://bugbounty.wiki/logos/chrome.google.com.webp) Google Chrome 4
- NN ![](https://bugbounty.wiki/logos/netty.github.io.webp) netty/netty 4
- GB ![](https://bugbounty.wiki/logos/gsa.gov.webp) GSA Bounty 3
- GI ![](https://bugbounty.wiki/logos/greenhouse.io.webp) Greenhouse.io 3
- MI ![](https://bugbounty.wiki/logos/microsoft.com.webp) Microsoft 3
- CU ![](https://bugbounty.wiki/logos/curl.se.webp) curl 3

© 2026 bugbounty.wiki
