# The daily count, December 2026

**This file begins on 2026-12-09.** No day before that date is recorded here, and the days before it are not to be read
as quiet days - they are unrecorded.

**How it is kept.** One line per day, written at the 21:00 wake of the daily-attempts lane (`_shared/AGENT-TASKS.md`
row AT-20), with the basis for the number underneath it, one line per file. A day with no attempt file is written as
"no record" rather than left out, because a missing line cannot be told apart from a day off.

**The three units, kept apart** (main's definitions, 2026-12-09 15:44, because the standing rule is written in attempts
and the files count three different things):

- **An attempt** is one hypothesis tested against one surface with a recorded result, positive or negative. "Tried X,
  got Y" is an attempt.
- **A surface** is a host or endpoint examined. Several attempts can sit on one surface, and a surface can be examined
  with no hypothesis at all.
- **Recon** is enumeration without a hypothesis: a route inventory, a sitemap pull, a request log. Recon is work, it is
  not an attempt, and counting it as one is the padding the rule exists to prevent.

**What "serious" means.** The standing todo's own words (`todo-01M91GE49XTE27QA9Y6X6XSTVB`, set by Tawfik on
2026-12-04): serious tested surfaces, each day ending with the surfaces tested, the reports produced and one-line
negatives for what did not prove, and no padding of the number.

## 2026-12-09

**46 attempts across 6 programmes** (aiven, cloudinary, hubstaff, mattermost, ovhcloud, perlego). 0 reports, 0
candidates. Recon: 7 files (2 route inventories, 1 sitemap pull, 2 estate maps, 1 request log, 1 redirect-shape pass).
Surfaces examined, where the files state them: Cloudinary 5 hosts; OVH api.ovh.com 11 routes; OVH soyoustart 9 hosts and
14 routes; OVH redirect shells 4 hosts (301 at the root only, 404 on every other path, so the target is not built from
the path); Hubstaff 4 product hosts and 12 job-object rows; Mattermost 10 object routes, 6 write routes and 4 lab route
families; Perlego 38 page routes, 3 keyterm pages, 15 locale probes, 6 publisher-route requests, 4 reader-route
requests, 4 topic and subtopic pages.

### Basis, one line per file

- `programmes/cloudinary/attempts/2026-12-09-first-anonymous-boundary.md` - **1 attempt** (does the anonymous boundary
  match the product's own model, on 5 hosts), 5 surfaces, 9 requests, negative.
- `programmes/ovhcloud/attempts/2026-12-09-api-namespace-sort.md` - **1 attempt** (does the schema's `noAuthentication`
  flag predict behaviour), 11 routes, 83 requests, negative.
- `programmes/ovhcloud/attempts/2026-12-09-soyoustart-api-sort.md` - **1 attempt** (same question on the brand API), 9
  hosts and 14 routes, 48 requests, negative.
- `programmes/ovhcloud/attempts/2026-12-09-redirect-shell-shape.md` - **1 attempt** (is the redirect shell's
  `Location` built from the request path), 4 hosts, 5 requests, negative.
- `programmes/hubstaff/attempts/2026-12-09-anonymous-surface-pass.md` - **1 attempt** (the sourcemap gap: 0 of 47
  bundles publish a map) plus a surface read, negative.
- `programmes/hubstaff/attempts/2026-12-09-login-flow-shape.md` - **1 attempt** (is the OIDC authorize endpoint's
  redirect target constrained), 11 requests, negative.
- `programmes/hubstaff/attempts/2026-12-09-talent-public-surface.md` - **2 attempts** (do public job pages expose
  employer contact details; is the apply route reachable without a session), 10 requests, both negative.
- `programmes/hubstaff/attempts/2026-12-09-job-object-depth.md` - **12 attempts** (one per row on the job object family,
  each a route with a recorded result), of which 10 resolved and 2 were refused by the edge before the application.
- `programmes/hubstaff/attempts/2026-12-09-talent-public-map.md` - **recon** (robots and sitemap read), 7 requests.
- `programmes/hubstaff/attempts/map-2026-12-09.md` - **recon** (certificate SAN set against the four named products),
  written by the external-programmes lane.
- `programmes/mattermost/attempts/2026-12-09-lab-four-families.md` - **4 attempts** (four route families on the local
  lab, each with owner, self-object and nonexistent-id controls), all negative.
- `programmes/mattermost/attempts/2026-12-09-object-reads.md` - **10 attempts** (the file's own count: ten object-level
  surfaces), 4 answered, 3 by design, 3 refused at the edge.
- `programmes/mattermost/attempts/2026-12-09-writes.md` - **6 attempts** (the file's own count: six write surfaces),
  4 negative, 2 refused at the edge.
- `programmes/perlego/attempts/2026-12-09-route-inventory.md` - **recon** (38 routes measured from the build manifest).
- `programmes/perlego/attempts/2026-12-09-html-sitemaps.md` - **recon** (17 requests measuring the HTML sitemaps and
  their pagination; one dead self-link noted).
- `programmes/perlego/attempts/2026-12-09-book-id-space-and-reader-route.md` - **1 attempt** (are `/book/` and
  `/ereader/` one id space, and what does the reader route answer without a session), negative.
- `programmes/perlego/attempts/2026-12-09-keyterm-passages.md` - **1 attempt** (does the keyterm payload ship book
  passages to an anonymous caller), 6 requests, negative.
- `programmes/perlego/attempts/2026-12-09-locale-consistency.md` - **1 attempt** (do the failure codes follow the route
  or the locale), 17 requests, negative.
- `programmes/perlego/attempts/2026-12-09-publisher-surface.md` - **1 attempt** (is the publisher slug load-bearing and
  what an unknown id returns), 12 requests, negative.
- `programmes/perlego/attempts/2026-12-09-reader-preview-anonymous.md` - **1 attempt** (does the anonymous reader call
  `book-extract` at all), 2 browser sessions and 2 HTTP requests, negative.
- `programmes/perlego/attempts/2026-12-09-topic-subtopic-surface.md` - **1 attempt** (the `/discover` surface and its
  failure codes), 7 requests, negative.
- `programmes/perlego/attempts/map-2026-12-09.md` - **recon** (estate map), written by the external-programmes lane.
- `programmes/aiven/attempts/2026-12-09-attempts.log` - **recon** (a request log: 61 requests, every one recorded with
  its response), no hypothesis of its own.

Two judgement calls, stated so they can be checked: the Cloudinary five-host pass is counted as one attempt rather than
five because the five hosts answered one question; and the twelve Hubstaff job-object rows are counted as twelve
attempts rather than one because each row tests a different route's ownership check with its own recorded result.

Days before 2026-12-09: not recorded in this file.
