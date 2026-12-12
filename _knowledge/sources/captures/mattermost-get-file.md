fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, S97)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] Get a file | Mattermost Documentation — docs.mattermost.com
https://docs.mattermost.com/api/reference/get-file

Get a file | Mattermost Documentation

# Get a file

GET

## /api/v4/files/:file_id

Gets a file that has been uploaded previously.

##### Permissions​

Must have `read_channel` permission or be uploader of the file.

## Responses​

- 400
- 401
- 403
- 404
- 501

Invalid or missing parameters in URL or request body

No access token provided

Do not have appropriate permissions
