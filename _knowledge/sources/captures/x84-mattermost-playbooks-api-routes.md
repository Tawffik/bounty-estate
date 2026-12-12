fetched 2026-12-09 from https://raw.githubusercontent.com/mattermost/mattermost-plugin-playbooks/v2.12.1/server/api/playbooks.go

The plugin's HTTP routes and the two playbook-write handlers, at the same tag. Copied from the download without editing.
The route block is what makes the pair a pair: one path, two verbs, two different permission calls.

The route table (lines 81-88): `PUT` and `PATCH` on the same path, lines 83 and 84:

```
	playbookRouter := playbooksRouter.PathPrefix("/{id:[A-Za-z0-9]+}").Subrouter()
	playbookRouter.HandleFunc("", withContext(handler.getPlaybook)).Methods(http.MethodGet)
	playbookRouter.HandleFunc("", withContext(handler.updatePlaybook)).Methods(http.MethodPut)
	playbookRouter.HandleFunc("", withContext(handler.patchPlaybook)).Methods(http.MethodPatch)
	playbookRouter.HandleFunc("", withContext(handler.archivePlaybook)).Methods(http.MethodDelete)
	playbookRouter.HandleFunc("/restore", withContext(handler.restorePlaybook)).Methods(http.MethodPut)
	playbookRouter.HandleFunc("/export", withContext(handler.exportPlaybook)).Methods(http.MethodGet)
	playbookRouter.HandleFunc("/duplicate", withContext(handler.duplicatePlaybook)).Methods(http.MethodPost)
```

`updatePlaybook`'s permission call (lines 318-326), through `PlaybookModifyWithFixes`:

```

	if err = h.validateMetrics(playbook); err != nil {
		h.HandleErrorWithCode(w, c.logger, http.StatusBadRequest, "invalid metrics configs", err)
		return
	}

	if !h.PermissionsCheck(w, c.logger, h.permissions.PlaybookModifyWithFixes(userID, &playbook, oldPlaybook)) {
		return
	}
```

`patchPlaybook`'s permission call (lines 376-389), straight to `PlaybookManageProperties`:

```
func (h *PlaybookHandler) patchPlaybook(c *Context, w http.ResponseWriter, r *http.Request) {
	vars := mux.Vars(r)
	playbookID := vars["id"]
	userID := r.Header.Get("Mattermost-User-ID")

	playbook, err := h.playbookService.Get(playbookID)
	if err != nil {
		h.HandleError(w, c.logger, err)
		return
	}

	if !h.PermissionsCheck(w, c.logger, h.permissions.PlaybookManageProperties(userID, playbook)) {
		return
	}
```
