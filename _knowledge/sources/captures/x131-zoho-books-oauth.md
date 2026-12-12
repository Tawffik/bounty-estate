# X131 - Zoho Books API v3, "OAuth"

URL: https://www.zoho.com/books/api/v3/oauth/ - fetched 2026-12-11 23:20 EET. Page shows no revision date.

Quoted, verbatim:

- "The Zoho Books APIs use the Open Authorization (OAuth) 2.0 protocol for authentication."
- "Each access token is valid only for an hour and can be used only for the operations that are specified in the scope."
- "Refresh Token - The token that can be used to obtain new access tokens. This token has an unlimited lifetime until it is revoked by the end-user."
- "The format to define a scope is scope = service_name.scope_name.operation_type" and "Operation type: CREATE, READ, UPDATE, DELETE, ALL".
- Scope rows printed include `ZohoBooks.invoices.CREATE, ZohoBooks.invoices.UPDATE, ZohoBooks.invoices.READ, ZohoBooks.invoices.DELETE, ZohoBooks.invoices.ALL`.
- Client types printed: Client-based, Server-based, Mobile-based, Non-browser, and "Self Client - Applications that do not have a redirect URL or a web UI, operating solely in the backend without requiring user interaction."
- "Access Tokens must be kept confidential ... Do not expose your Access Tokens anywhere in public forums, public repositories, or on your website's client-side code like HTML or JavaScript."

Not printed on the page: any per-device bound, any shorter refresh lifetime, any statement about what happens when a
token's org and a request's org differ.
