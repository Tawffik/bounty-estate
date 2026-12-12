fetched 2026-12-09 from https://cheatsheetseries.owasp.org/cheatsheets/Mass_Assignment_Cheat_Sheet.html

OWASP Cheat Sheet Series, "Mass Assignment". Three sentences: the allowlist rule, the instruction to review which
inputs the binding mechanism exposes including nested objects, and the limit of the fix - an allowlist or a DTO
restricts writable properties and does not replace authorization for the object and the operation. Copied from the
fetched page without editing; the page carries no publication date of its own, so the date on this capture is the
fetch date.

```
Explicitly allow-list fields when binding to an object with additional properties.

Review which inputs the binding mechanism exposes, including nested objects.

DTOs and field allowlists restrict writable properties; they do not replace authorization for the requested object and operation.
```
