# Idea: redirect-validation-loses-to-a-parser

3 entries: AUTH-02, AUTH-03, AUTH-09.

## What the idea is

A redirect or callback target is validated as a string and resolved by something else, so a homograph, a traversal or a different response mode moves the destination while the check still passes.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `AUTH-02` | Semrush | oauth-callback | one-account | Redirect validation compared the name as text, and text has homographs, so the comparison and the browser's interpretation disagreed. |
| `AUTH-03` | pixiv | oauth-callback | one-account | The validator checked the string and the client resolved the path, so a traversal in the path component moved the destination. |
| `AUTH-09` | Reddit | oauth-callback | nothing | The client only expected one response mode, and the identity provider offered others that put tokens somewhere the client did not guard. |

## What varies, and what that tells you

**What varies.** Which parser disagreed with the validator: Unicode normalisation (AUTH-02), path resolution (AUTH-03), response mode (AUTH-09).

**What that tells you.** In all three the validator compared a string and something downstream resolved it, so the question is never whether there is an allowlist but what the client does with the value after the allowlist passes. The response-mode case is the most valuable of the three because it needs no lookalike domain and no traversal: the provider simply offers a mode the client never guarded, and the client's own assumption about where tokens arrive is what fails.

