# X132 - Zoho Books API v3, "Introduction" (organization_id, API call limits)

URL: https://www.zoho.com/books/api/v3/introduction/ - fetched 2026-12-11 23:20 EET. Page shows no revision date.

Quoted, verbatim:

- "In Zoho Books, your business is termed as an organization. If you have multiple businesses, you simply set each of those up as an individual organization."
- "The parameter `organization_id` along with the organization ID should be sent in with every API request to identify the organization."
- "The `organization_id` can be obtained from the `GET /organizations` API's JSON response."
- "You can make 100 requests per minute per organization. The limits on total requests per day are listed below for each plan: Free Plan - 1000 API requests/day; Standard Plan- 2000 requests/day; Professional Plan- 5000 requests/day".
- "An error with HTTP status code 429 will be returned if the number of requests per minute per organization exceeds 100."
- Rate-limit body printed: `{"code": 45, "message": "The API call for this organization has exceeded the maximum call rate limit of 1000."}`
- "The concurrent rate limit varies based on the plan: Free Plan - 5 concurrent calls; Paid Plans - 10 concurrent calls (soft limit)."
- Request example printed: `curl https://www.zohoapis.com/books/v3/invoices/700000007942?organization_id=10234695 -H 'Authorization: Zoho-oauthtoken ...'`
- Status table printed includes `404 URL Not Found`, `405 Method Not Allowed`, `429 Rate Limit Exceeded`, `500 Internal Error`.

Not printed: any statement about an id that belongs to a different organization than the one in the parameter.
