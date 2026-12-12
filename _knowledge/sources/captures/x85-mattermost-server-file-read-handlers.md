fetched 2026-12-09 from https://raw.githubusercontent.com/mattermost/mattermost/v12.1.1/server/channels/api4/file.go

The server's five authenticated file read handlers at tag `v12.1.1`, the build the mattermost lab instance ran. Copied
from the download without editing. Each block is the permission pair the row quotes: the channel read is computed once,
and the creator test is the first branch of the condition, so for a file the caller uploaded the channel permission is
never consulted. The five blocks are the same five lines in five handlers.

`getFile` (840-858): the pair at 847 and 854:

```
		c.Err = model.NewAppError("getFile", "api.file.get_file_info.app_error", nil, "", http.StatusNotFound)
		setInaccessibleFileHeader(w, c.Err)
		return
	}

	model.AddEventParameterAuditableToAuditRec(auditRec, "file", fileInfo)

	perm, isMember := c.App.SessionHasPermissionToReadChannel(c.AppContext, *c.AppContext.Session(), channel)
	if !isContentReviewer {
		if fileInfo.CreatorId == model.BookmarkFileOwner {
			if !perm {
				c.SetPermissionError(model.PermissionReadChannelContent)
				return
			}
		} else if fileInfo.CreatorId != c.AppContext.Session().UserId && !perm {
			c.SetPermissionError(model.PermissionReadChannelContent)
			return
		}
	}
```

`getFileThumbnail` (905-921): 912 and 918:

```
	}

	channel, err := c.App.GetChannel(c.AppContext, info.ChannelId)
	if err != nil {
		c.Err = err
		return
	}
	perm, isMember := c.App.SessionHasPermissionToReadChannel(c.AppContext, *c.AppContext.Session(), channel)
	if info.CreatorId == model.BookmarkFileOwner {
		if !perm {
			c.SetPermissionError(model.PermissionReadChannelContent)
			return
		}
	} else if info.CreatorId != c.AppContext.Session().UserId && !perm {
		c.SetPermissionError(model.PermissionReadChannelContent)
		return
	}
```

`getFileLink` (982-997): 988 and 994:

```

	channel, err := c.App.GetChannel(c.AppContext, info.ChannelId)
	if err != nil {
		c.Err = err
		return
	}
	perm, isMember := c.App.SessionHasPermissionToReadChannel(c.AppContext, *c.AppContext.Session(), channel)
	if info.CreatorId == model.BookmarkFileOwner {
		if !perm {
			c.SetPermissionError(model.PermissionReadChannelContent)
			return
		}
	} else if info.CreatorId != c.AppContext.Session().UserId && !perm {
		c.SetPermissionError(model.PermissionReadChannelContent)
		return
	}
```

`getFilePreview` (1038-1052): 1043 and 1049:

```
	channel, err := c.App.GetChannel(c.AppContext, info.ChannelId)
	if err != nil {
		c.Err = err
		return
	}
	perm, isMember := c.App.SessionHasPermissionToReadChannel(c.AppContext, *c.AppContext.Session(), channel)
	if info.CreatorId == model.BookmarkFileOwner {
		if !perm {
			c.SetPermissionError(model.PermissionReadChannelContent)
			return
		}
	} else if info.CreatorId != c.AppContext.Session().UserId && !perm {
		c.SetPermissionError(model.PermissionReadChannelContent)
		return
	}
```

`getFileInfo` (1105-1120): 1111 and 1117:

```

	channel, err := c.App.GetChannel(c.AppContext, info.ChannelId)
	if err != nil {
		c.Err = err
		return
	}
	perm, isMember := c.App.SessionHasPermissionToReadChannel(c.AppContext, *c.AppContext.Session(), channel)
	if info.CreatorId == model.BookmarkFileOwner {
		if !perm {
			c.SetPermissionError(model.PermissionReadChannelContent)
			return
		}
	} else if info.CreatorId != c.AppContext.Session().UserId && !perm {
		c.SetPermissionError(model.PermissionReadChannelContent)
		return
	}
```
