# Idea: server-fetches-a-url-the-caller-chose

6 entries: SSRF-01, SSRF-03, SSRF-04, CLOUD-03, CLOUD-05, CLOUD-06.

## What the idea is

The server makes a request to an address the caller supplied, from its own network. What varies is the feature that does it, and the impact depends on what the fetcher can reach.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `SSRF-01` | GitLab | url-fetch | one-account | A model attribute that fetches a URL was reachable through an import format, so the SSRF surface was the importer rather than any UI field. |
| `SSRF-03` | Reddit's Matrix homeserver | url-fetch | one-account | A link-preview feature is an HTTP client driven by the caller, and even when the body is not returned, the error text and the timing name internal hosts. |
| `SSRF-04` | HackerOne | webhook | one-account | A webhook is a stored URL that the server fetches later, on its own schedule, from its own network. |
| `CLOUD-03` | Shopify Exchange | url-fetch | one-account | The impact came from the link between a request-forgery primitive and the metadata endpoint, and the fix was at the layer that made the link work rather than at the feature. |
| `CLOUD-05` | HackerOne | pdf-render | one-account | The forgery was in the render path of a document generator, and the output channel was an error message that reflected the input. |
| `CLOUD-06` | Evernote | url-fetch | nothing | A parameter that takes 'a path' is a scheme decision, and base64 makes it look opaque to everyone reading the code. |

## What varies, and what that tells you

**What varies.** The surface that fetches (an importer attribute, a preview endpoint, a webhook, a screenshot service, a PDF renderer, a path parameter) and the channel that returns information (full body, error text, timing, a credential).

**What that tells you.** The web cases (SSRF-01 to SSRF-04) are about whether the response comes back at all; the cloud cases (CLOUD-03 to CLOUD-06) are about what the fetcher is holding when it makes the request. The same bug is a low-severity blind SSRF on a worker with no identity and a critical one on a workload with an instance role. The practical order is to find the fetcher, then read what identity the process runs with, then decide whether to spend the day.

