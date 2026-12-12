# X133 - Zoho Books API v3, error responses (the 1002 shape)

URL: https://www.zoho.com/books/api/v3/errors/ - fetched 2026-12-11 23:20 EET. Page shows no revision date.

Quoted, verbatim:

- The documented request that produces it: `curl https://www.zohoapis.com/books/v3/invoices/700000007942?organization_id=10234695 -H 'Authorization: Zoho-oauthtoken ...'`
- The documented body: `{"code": 1002, "message": "Invoice does not exist."}`

What this establishes: on the public namespace, an invoice the caller cannot obtain is answered with the same
"does not exist" sentence as one that is absent, so the response is not an existence oracle. What the page does not say
is whether "does not exist" is produced by a lookup that already filtered on the organization, or by a later check - the
two produce the same body and only a paired control separates them.
