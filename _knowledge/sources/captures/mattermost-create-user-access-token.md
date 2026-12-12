fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, S84)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] Create a user access token | Mattermost Documentation — docs.mattermost.com
https://docs.mattermost.com/api/reference/create-user-access-token

Create a user access token | Mattermost Documentation

# Create a user access token

POST

## /api/v4/users/:user_id/tokens

Generate a user access token that can be used to authenticate with the Mattermost REST API.

Minimum server version: 4.1

##### Permissions​

Must have `create_user_access_token` permission. For non-self requests, must also have the `edit_other_users` permission.

User access token creation successful

Invalid or missing parameters in URL or request body

No access token provided

Do not have appropriate permissions
