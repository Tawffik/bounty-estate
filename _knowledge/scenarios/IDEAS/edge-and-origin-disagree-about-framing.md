# Idea: edge-and-origin-disagree-about-framing

3 entries: UNU-06, UNU-07, UNU-08.

## What the idea is

Two components in the request path disagree about where a request ends or what a header means, and one of them stores or forwards the result for someone else. The disagreement is the bug; the cache or the connection is the delivery.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `UNU-06` | Cloudflare | cache | one-account | A string function that decodes escapes runs before the protocol layer, so the output is interpreted as framing. |
| `UNU-07` | PayPal | cache | nothing | The cache stored a response for a key that a different request could produce, so one request poisoned what everyone else received. |
| `UNU-08` | Slack | cache | nothing | The desync gives the attacker a position inside other users' requests, and the rest is a chain to get the credential to leave: an open redirect, a reflected response, or a stored script. |

## What varies, and what that tells you

**What varies.** Where the disagreement is created (a transform function that decodes CRLF, a cache configuration, a CL.TE parser mismatch) and what the poisoned artifact is (a header, a cached redirect, another user's request).

**What that tells you.** The injection half (UNU-06) is a one-request test of any rewrite or transform feature; the desync half needs a front end and back end that disagree, which is a target-by-target question. What decides the severity is what sits behind the cache: a sign-in page makes it stored XSS for everyone (UNU-07), and a session cookie makes it mass account takeover (UNU-08). Read them in that order: find the framing bug, then ask what the next user's request carries.

