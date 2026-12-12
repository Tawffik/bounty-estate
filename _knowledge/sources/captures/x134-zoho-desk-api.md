# X134 - Zoho Desk API v1, the API document (orgId header, credits)

URL: https://desk.zoho.com/DeskAPIDocument - fetched 2026-12-11 23:20 EET. Page shows no revision date.

Quoted, verbatim:

- "`orgId`-ID of the organization to access. All API endpoints except `/organizations` mandatorily require the orgId."
- Documented example: `curl -X GET https://desk.zoho.com/api/v1/tickets -H "orgId:2389290" -H "Authorization:Zoho-oauthtoken ..."`
- Documented example: `curl -X GET https://desk.zoho.com/api/v1/tickets/903000000000099 -H "orgId:2389290" -H "Authorization:Zoho-oauthtoken ..."`
- Error section: "`OAUTH_ORG_MISMATCH` - This errorCode value appears if the user chooses a different organization while generating the OAuthToken instead of the organization in which they want to perform the operation."
- "Unused credits will expire after the 24-hour period ends." and "You can view the daily base credits available to your organization by navigating to Setup > Developer Space > APIs."
- Scope rows printed include `Desk.basic.READ`, `Desk.search.READ`, `Desk.tasks.UPDATE`, `Desk.tasks.DELETE`, `Desk.events.ALL`.

What this establishes: the organization is carried in a header on every route, and the product documents an error for the
token-versus-request organization difference. What it does not say is which of the two carriers the `OAUTH_ORG_MISMATCH`
check reads, or whether a request naming a foreign `orgId` with a valid token is refused at the header or at the object.
