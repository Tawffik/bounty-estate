# Idea: text-lands-in-an-html-context

3 entries: INJ-12, INJ-13, INJ-14.

## What the idea is

Attacker-controlled text is rendered into markup without escaping for the context it lands in. The text is often metadata (a filename, a slug, a chat message) that nobody classified as input.

## The entries

| Id | Target | Surface | Precondition | What it adds to the idea |
| --- | --- | --- | --- | --- |
| `INJ-12` | CS Money | file-upload | one-account | The filename is attacker-controlled text that lands in an HTML context, and nobody treats it as input because the file itself is the payload in their mental model. |
| `INJ-13` | GitLab | detail-endpoint | one-account | A value that is validated as a name in one context (a page slug) is reused as a URL in another, and the scheme check exists in neither. |
| `INJ-14` | CS | browser | nothing | A game or desktop UI embeds a browser engine and then passes protocol messages into it as markup, so a chat message becomes script in a context with more privileges than a web page. |

## What varies, and what that tells you

**What varies.** Which text (a filename, a page slug, a chat or kick message) and which context it lands in (a support UI, an href, an embedded game UI).

**What that tells you.** The escaping, where it exists, was done for the field's own type rather than for the sink, which is why a filename reaches HTML in one product and a slug reaches an href in another. The game case shows the sink can be a native bridge, which turns XSS into code execution; the support case shows the reader can be staff, which turns it into a privilege boundary crossing. Both raise the impact without changing the test: put the payload in every name the product shows back.

