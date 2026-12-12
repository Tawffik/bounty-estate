fetched 2026-12-09 from https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html

OWASP Cheat Sheet Series, "DOM based XSS Prevention". Three sentences: that the fix is to choose the right sink
rather than to filter the value, that a script context reaches four subcontexts through DOM methods, and that each
subcontext treats encoded values differently. The third is the normalisation-layers family's rule. Copied from the
fetched page without editing; the page carries no publication date of its own, so the date on this capture is the
fetch date.

```
The best way to fix DOM based cross-site scripting is to use the right output method (sink).

In JavaScript code, the main context is JavaScript but with the right tags and context closing characters, an attacker can try to attack the other 4 contexts using equivalent JavaScript DOM methods.

The complication is compounded by the differing meanings and treatment of encoded values within each subcontext (HTML, HTML attribute, URL, and CSS) within the execution context.
```
