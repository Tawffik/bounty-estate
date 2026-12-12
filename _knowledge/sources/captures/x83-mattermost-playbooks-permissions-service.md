fetched 2026-12-09 from https://raw.githubusercontent.com/mattermost/mattermost-plugin-playbooks/v2.12.1/server/app/permissions_service.go

The plugin's permission service as GitHub serves it at tag `v2.12.1`, the build the mattermost lab instance ran. Every
block below is copied from that download without editing; the line numbers are the file's own at the tag, and the
functions are quoted whole so a reader can see that nothing was cut out of the decision. Read as source code, not as a
vendor statement about the product: the four rows that quote it are asking what the code decides, and the answer is in
these functions.

`RunView` (lines 628-662), the decision every playbook run read passes through. The channel is read only inside the branch at line 640, which is taken for channel checklists and for DM/GM runs; a playbook run falls through to ownership, participation and `PlaybookView` at 649-661:

```
func (p *PermissionsService) RunView(userID, runID string) error {
	run, err := p.runService.GetPlaybookRun(runID)
	if err != nil {
		return errors.Wrapf(err, "Unable to get run to determine permissions, run id `%s`", runID)
	}

	// For DM/GM runs (empty TeamID), skip team check and use channel-based permissions
	if run.TeamID != "" && !p.canViewTeam(userID, run.TeamID) {
		return errors.Wrapf(ErrNoPermissions, "no run access; no team view permission for team `%s`", run.TeamID)
	}

	// For channelChecklists (including DM/GM runs), use channel-based permissions
	if p.isChannelChecklist(run) || run.TeamID == "" {
		// Check if user has permission to read the channel
		if p.pluginAPI.User.HasPermissionToChannel(userID, run.ChannelID, model.PermissionReadChannel) {
			return nil
		}

		return errors.Wrapf(ErrNoPermissions, "user `%s` does not have channel access to view channelChecklist `%s`", userID, runID)
	}

	// For playbook-based runs, use existing logic
	// Has permission if is the owner of the run
	if run.OwnerUserID == userID {
		return nil
	}

	// Or if is a participant of the run
	if slices.Contains(run.ParticipantIDs, userID) {
		return nil
	}

	// Or has view access to the playbook that created it
	return p.PlaybookView(userID, run.PlaybookID)
}
```

`PlaybookManageProperties` (208-219), the permission the `PATCH` handler calls:

```
func (p *PermissionsService) PlaybookManageProperties(userID string, playbook Playbook) error {
	permission := model.PermissionPrivatePlaybookManageProperties
	if p.PlaybookIsPublic(playbook) {
		permission = model.PermissionPublicPlaybookManageProperties
	}

	if p.hasPermissionsToPlaybook(userID, playbook, permission) {
		return nil
	}

	return errors.Wrapf(ErrNoPermissions, "user `%s` does not have access to playbook `%s`", userID, playbook.ID)
}
```

`PlaybookEdit` (221-235), the only place `AdminOnlyEdit` is read as a permission:

```
// PlaybookEdit checks whether the user can edit a playbook's configuration.
func (p *PermissionsService) PlaybookEdit(userID string, playbook Playbook) error {
	if !playbook.AdminOnlyEdit {
		return p.PlaybookManageProperties(userID, playbook)
	}
	if IsSystemAdmin(userID, p.pluginAPI) {
		return nil
	}
	if !p.canViewTeam(userID, playbook.TeamID) {
		return errors.Wrapf(ErrNoPermissions, "user %s cannot edit playbook %s: no team access", userID, playbook.ID)
	}
	if p.IsPlaybookAdmin(userID, playbook) {
		return nil
	}
	return errors.Wrapf(ErrNoPermissions, "user %s cannot edit playbook %s (admin-only)", userID, playbook.ID)
```

`PlaybookModifyWithFixes` (280-292), which calls `PlaybookEdit` first and then guards the flip of the flag itself, because `PlaybookEdit` reads the old state:

```
func (p *PermissionsService) PlaybookModifyWithFixes(userID string, playbook *Playbook, oldPlaybook Playbook) error {
	if err := p.PlaybookEdit(userID, oldPlaybook); err != nil {
		return err
	}

	// Toggling AdminOnlyEdit changes who can edit the playbook, so the flip itself must be
	// restricted to playbook admins (or system admins) regardless of direction. Without this,
	// a user with PlaybookManageProperties could enable the lock when oldPlaybook.AdminOnlyEdit=false,
	// because PlaybookEdit only enforces the admin-only path against the old state.
	if oldPlaybook.AdminOnlyEdit != playbook.AdminOnlyEdit {
		if !IsSystemAdmin(userID, p.pluginAPI) && !p.IsPlaybookAdmin(userID, oldPlaybook) {
			return errors.Wrapf(ErrNoPermissions, "only a playbook admin can change admin_only_edit on playbook %s", oldPlaybook.ID)
		}
```

`NoAddedBroadcastChannelsWithoutPermission` (403-422): the loop at 409-419 skips every id that is already in the old set, so a channel that leaves the list is never examined:

```
func (p *PermissionsService) NoAddedBroadcastChannelsWithoutPermission(userID string, broadcastChannelIDs, oldBroadcastChannelIDs []string) error {
	oldChannelsSet := make(map[string]bool)
	for _, channelID := range oldBroadcastChannelIDs {
		oldChannelsSet[channelID] = true
	}

	for _, channelID := range broadcastChannelIDs {
		if !oldChannelsSet[channelID] &&
			!p.pluginAPI.User.HasPermissionToChannel(userID, channelID, model.PermissionCreatePost) {
			return errors.Wrapf(
				ErrNoPermissions,
				"user `%s` does not have permission to create posts in channel `%s`",
				userID,
				channelID,
			)
		}
	}

	return nil
}
```
