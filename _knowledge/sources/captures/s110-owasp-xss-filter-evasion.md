fetched 2026-12-09 from https://cheatsheetseries.owasp.org/cheatsheets/XSS_Filter_Evasion_Cheat_Sheet.html

OWASP Cheat Sheet Series, "XSS Filter Evasion". Two sentences from a page that is otherwise a payload list, and
only the two mechanism sentences are quoted: that the browser's parser and a filter disagree about what ends a tag
name, and that a character reference can carry leading padding and omit its semicolon. Nothing here is a payload;
the family these support varies the framing and the decoding layer, not the string. Copied from the fetched page
without editing; the page carries no publication date of its own, so the date on this capture is the fetch date.

```
The Firefox HTML parser assumes a non-alpha-non-digit is not valid after an HTML keyword and therefore considers it to be a whitespace or non-valid token after an HTML tag. The problem is that some XSS filters assume that the tag they are looking for is broken up by whitespace.

since most people don't know about padding - which can be used up to 7 numeric characters total.
```
