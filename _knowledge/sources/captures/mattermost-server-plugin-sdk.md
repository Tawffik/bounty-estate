fetched 2026-12-09 04:00  by the knowledge lane from https://docs.mattermost.com/developers/integrate/reference/server  (the capture was committed 2026-12-07 with no fetch time recorded; the capture is truncated at 420 lines and the text it holds is unchanged; no class row anchors this capture)

[1] Server plugin SDK reference | Mattermost Documentation — docs.mattermost.com
https://docs.mattermost.com/developers/integrate/reference/server

Server plugin SDK reference | Mattermost Documentation

# Server plugin SDK reference

This is the documentation for the Go `github.com/mattermost/mattermost/server/public/plugin` package. It can also be found on GoDoc.

Visit the Plugins section to learn more about developing Mattermost plugins and our recommended developer workflow for Mattermost plugins.

The plugin package is used by Mattermost server plugins written in go. It also enables the Mattermost server to manage and interact with the running plugin environment. 

Note that this package exports a large number of types prefixed with Z_. These are public only to allow their use with Hashicorp's go-plugin (and net/rpc). Do not use these directly. 

## API

The API can be used to retrieve data or perform actions on behalf of the plugin. Most methods have direct counterparts in the REST API and very similar behavior. 

Plugins obtain access to the API by embedding MattermostPlugin and accessing the API member directly. 

- GetSession(sessionID string) (*model.Session, *model.AppError)
- OpenInteractiveDialog(dialog model.OpenDialogRequest) *model.AppError
- KVSetWithOptions(key string, value []byte, options model.PluginKVSetOptions) (bool, *model.AppError)
- PublishWebSocketEvent(event string, payload map[string]any, broadcast *model.WebsocketBroadcast)
- RolesGrantPermission(roleNames []string, permissionId string) bool
- SendMail(to, subject, htmlBody string) *model.AppError
- PluginHTTP(request *http.Request) *http.Response
- PublishPluginClusterEvent(ev model.PluginClusterEvent, opts model.PluginClusterEventSendOptions) error
- RequestTrialLicense(requesterID string, users int, termsAccepted bool, receiveEmailsAccepted bool) *model.AppError
- GetCloudLimits() (*model.ProductLimits, error)
- EnsureBotUser(bot *model.Bot) (string, error)
- RegisterCollectionAndTopic(collectionType, topicType string) error
- SendPushNotification(notification *model.PushNotification, userID string) *model.AppError
- RegisterEntityType(t *model.EntityType) *model.AppError
- RegisterEntityMatcher(m *model.EntityMatcher) *model.AppError
- UnregisterEntityMatcher(name string) *model.AppError
- RegisterEntityProvider(p *model.EntityProvider) *model.AppError
- RegisterEntityTerms(typeName string, terms []model.EntityTerm) *model.AppError
- AccessControl

- EvaluateAccessControl(userID, resourceType, resourceID, action string) (*model.AccessDecision, *model.AppError)
- EvaluateAccessControlBatch(userID, resourceType, action string, resourceIDs []string) (map[string]*model.AccessDecision, *model.AppError)
- SaveAccessControlPolicy(actingUserID string, policy *model.AccessControlPolicy) (*model.AccessControlPolicy, *model.AppError)
- GetAccessControlPolicy(id string) (*model.AccessControlPolicy, *model.AppError)
- DeleteAccessControlPolicy(actingUserID, resourceType, id string) *model.AppError
- CheckAccessControlExpression(actingUserID, resourceType, expression string) ([]model.CELExpressionError, *model.AppError)
- CheckAccessControlExpressionForSearch(actingUserID, resourceType, expression string) ([]model.CELExpressionError, *model.AppError)
- QueryUsersForAccessControlExpression(actingUserID, resourceType, expression, term, cursorID string, limit int) (*model.AccessControlPolicyTestResponse, *model.AppError)
- GetAccessControlFieldsAutocomplete(actingUserID, after string, limit int) ([]*model.PropertyField, *model.AppError)
- GetAccessControlVisualAST(actingUserID, resourceType, expression string) (*model.VisualExpression, *model.AppError)
- Audit

- LogAuditRec(rec *model.AuditRecord)
- LogAuditRecWithLevel(rec *model.AuditRecord, level mlog.Level)
- Bot

- CreateBot(bot *model.Bot) (*model.Bot, *model.AppError)
- PatchBot(botUserId string, botPatch *model.BotPatch) (*model.Bot, *model.AppError)
- GetBot(botUserId string, includeDeleted bool) (*model.Bot, *model.AppError)
- GetBots(options *model.BotGetOptions) ([]*model.Bot, *model.AppError)
- UpdateBotActive(botUserId string, active bool) (*model.Bot, *model.AppError)
- PermanentDeleteBot(botUserId string) *model.AppError
- Channel

- GetUsersInChannel(channelID, sortBy string, page, perPage int) ([]*model.User, *model.AppError)
- CreateChannel(channel *model.Channel) (*model.Channel, *model.AppError)
- DeleteChannel(channelId string) *model.AppError
- RestoreChannel(channelId string) *model.AppError
- GetChannelOfType(channelId string, channelType model.ChannelType) (*model.Channel, *model.AppError)
- GetPublicChannelsForTeam(teamID string, page, perPage int) ([]*model.Channel, *model.AppError)
- GetChannel(channelId string) (*model.Channel, *model.AppError)
- GetChannelByName(teamID, name string, includeDeleted bool) (*model.Channel, *model.AppError)
- GetChannelByNameForTeamName(teamName, channelName string, includeDeleted bool) (*model.Channel, *model.AppError)
- GetChannelsForTeamForUser(teamID, userID string, includeDeleted bool) ([]*model.Channel, *model.AppError)
- GetChannelStats(channelId string) (*model.ChannelStats, *model.AppError)
- GetDirectChannel(userId1, userId2 string) (*model.Channel, *model.AppError)
- GetGroupChannel(userIds []string) (*model.Channel, *model.AppError)
- UpdateChannel(channel *model.Channel) (*model.Channel, *model.AppError)
- RegisterChannelGuard(channelID string) *model.AppError
- UnregisterChannelGuard(channelID string) *model.AppError
- SearchChannels(teamID string, term string) ([]*model.Channel, *model.AppError)
- AddChannelMember(channelId, userID string) (*model.ChannelMember, *model.AppError)
- AddUserToChannel(channelId, userID, asUserId string) (*model.ChannelMember, *model.AppError)
- GetChannelMember(channelId, userID string) (*model.ChannelMember, *model.AppError)
- GetChannelMembers(channelId string, page, perPage int) (model.ChannelMembers, *model.AppError)
- GetChannelMembersByIds(channelId string, userIds []string) (model.ChannelMembers, *model.AppError)
- GetChannelMembersForUser(teamID, userID string, page, perPage int) ([]*model.ChannelMember, *model.AppError)
- UpdateChannelMemberRoles(channelId, userID, newRoles string) (*model.ChannelMember, *model.AppError)
- UpdateChannelMemberNotifications(channelId, userID string, notifications map[string]string) (*model.ChannelMember, *model.AppError)
- PatchChannelMembersNotifications(members []*model.ChannelMemberIdentifier, notifyProps map[string]string) *model.AppError
- DeleteChannelMember(channelId, userID string) *model.AppError
- GetPostsSince(channelId string, time int64) (*model.PostList, *model.AppError)
- GetPostsAfter(channelId, postId string, page, perPage int) (*model.PostList, *model.AppError)
- GetPostsBefore(channelId, postId string, page, perPage int) (*model.PostList, *model.AppError)
- GetPostsForChannel(channelId string, page, perPage int) (*model.PostList, *model.AppError)
- UploadFile(data []byte, channelId string, filename string) (*model.FileInfo, *model.AppError)
- HasPermissionToChannel(userID, channelId string, permission *model.Permission) bool
- ChannelSidebar

- CreateChannelSidebarCategory(userID, teamID string, newCategory *model.SidebarCategoryWithChannels) (*model.SidebarCategoryWithChannels, *model.AppError)
- GetChannelSidebarCategories(userID, teamID string) (*model.OrderedSidebarCategories, *model.AppError)
- UpdateChannelSidebarCategories(userID, teamID string, categories []*model.SidebarCategoryWithChannels) ([]*model.SidebarCategoryWithChannels, *model.AppError)
- Cluster

- GetClusterNodeID() string
- GetClusterNodes() ([]*model.ClusterInfo, error)
- Command

- RegisterCommand(command *model.Command) error
- UnregisterCommand(teamID, trigger string) error
- ExecuteSlashCommand(commandArgs *model.CommandArgs) (*model.CommandResponse, error)
- Configuration

- GetConfig() *model.Config
- GetUnsanitizedConfig() *model.Config
- SaveConfig(config *model.Config) *model.AppError
- Emoji

- GetEmojiList(sortBy string, page, perPage int) ([]*model.Emoji, *model.AppError)
- GetEmojiByName(name string) (*model.Emoji, *model.AppError)
- GetEmoji(emojiId string) (*model.Emoji, *model.AppError)
- GetEmojiImage(emojiId string) ([]byte, string, *model.AppError)
- File

- CopyFileInfos(userID string, fileIds []string) ([]string, *model.AppError)
- GetFileInfo(fileId string) (*model.FileInfo, *model.AppError)
- SetFileSearchableContent(fileID string, content string) *model.AppError
- GetFileInfos(page, perPage int, opt *model.GetFileInfosOptions) ([]*model.FileInfo, *model.AppError)
- GetFile(fileId string) ([]byte, *model.AppError)
- HasPermissionToFileAction(sessionID, fileID, action string) bool
- GetFileLink(fileId string) (string, *model.AppError)
- ReadFile(path string) ([]byte, *model.AppError)
- UploadFile(data []byte, channelId string, filename string) (*model.FileInfo, *model.AppError)
- Frontend

- SendToastMessage(userID, connectionID, message string, options model.SendToastMessageOptions) *model.AppError
- Group

- GetGroup(groupId string) (*model.Group, *model.AppError)
- GetGroupByName(name string) (*model.Group, *model.AppError)
- GetGroupMemberUsers(groupID string, page, perPage int) ([]*model.User, *model.AppError)
- GetGroupsBySource(groupSource model.GroupSource) ([]*model.Group, *model.AppError)
- GetGroupsForUser(userID string) ([]*model.Group, *model.AppError)
- UpsertGroupMember(groupID string, userID string) (*model.GroupMember, *model.AppError)
- UpsertGroupMembers(groupID string, userIDs []string) ([]*model.GroupMember, *model.AppError)
- GetGroupByRemoteID(remoteID string, groupSource model.GroupSource) (*model.Group, *model.AppError)
- CreateGroup(group *model.Group) (*model.Group, *model.AppError)
- UpdateGroup(group *model.Group) (*model.Group, *model.AppError)
- DeleteGroup(groupID string) (*model.Group, *model.AppError)
- RestoreGroup(groupID string) (*model.Group, *model.AppError)
- DeleteGroupMember(groupID string, userID string) (*model.GroupMember, *model.AppError)
- GetGroupSyncable(groupID string, syncableID string, syncableType model.GroupSyncableType) (*model.GroupSyncable, *model.AppError)
- GetGroupSyncables(groupID string, syncableType model.GroupSyncableType) ([]*model.GroupSyncable, *model.AppError)
- UpsertGroupSyncable(groupSyncable *model.GroupSyncable) (*model.GroupSyncable, *model.AppError)
- UpdateGroupSyncable(groupSyncable *model.GroupSyncable) (*model.GroupSyncable, *model.AppError)
- DeleteGroupSyncable(groupID string, syncableID string, syncableType model.GroupSyncableType) (*model.GroupSyncable, *model.AppError)
- GetGroups(page, perPage int, opts model.GroupSearchOpts, viewRestrictions *model.ViewUsersRestrictions) ([]*model.Group, *model.AppError)
- CreateDefaultSyncableMemberships(params model.CreateDefaultMembershipParams) *model.AppError
- DeleteGroupConstrainedMemberships() *model.AppError
- KeyValueStore

- KVSet(key string, value []byte) *model.AppError
- KVCompareAndSet(key string, oldValue, newValue []byte) (bool, *model.AppError)
- KVCompareAndDelete(key string, oldValue []byte) (bool, *model.AppError)
- KVSetWithExpiry(key string, value []byte, expireInSeconds int64) *model.AppError
- KVGet(key string) ([]byte, *model.AppError)
- KVDelete(key string) *model.AppError
- KVDeleteAll() *model.AppError
- KVList(page, perPage int) ([]string, *model.AppError)
- KVListWithOptions(page, perPage int, options model.PluginKVListOptions) ([]string, *model.AppError)
- Logging

- LogDebug(msg string, keyValuePairs ...any)
- LogInfo(msg string, keyValuePairs ...any)
- LogError(msg string, keyValuePairs ...any)
- LogWarn(msg string, keyValuePairs ...any)
- OAuth

- CreateOAuthApp(app *model.OAuthApp) (*model.OAuthApp, *model.AppError)
- GetOAuthApp(appID string) (*model.OAuthApp, *model.AppError)
- UpdateOAuthApp(app *model.OAuthApp) (*model.OAuthApp, *model.AppError)
- DeleteOAuthApp(appID string) *model.AppError
- Plugin

- LoadPluginConfiguration(dest any) error
- GetPluginConfig() map[string]any
- SavePluginConfig(config map[string]any) *model.AppError
- GetBundlePath() (string, error)
- GetPlugins() ([]*model.Manifest, *model.AppError)
- EnablePlugin(id string) *model.AppError
- DisablePlugin(id string) *model.AppError
- RemovePlugin(id string) *model.AppError
- GetPluginStatus(id string) (*model.PluginStatus, *model.AppError)
- InstallPlugin(file io.Reader, replace bool) (*model.Manifest, *model.AppError)
- GetPluginID() string
- Post

- SearchPostsInTeam(teamID string, paramsList []*model.SearchParams) ([]*model.Post, *model.AppError)
- SearchPostsInTeamForUser(teamID string, userID string, searchParams model.SearchParameter) (*model.PostSearchResults, *model.AppError)
- CreatePost(post *model.Post) (*model.Post, *model.AppError)
- AddReaction(reaction *model.Reaction) (*model.Reaction, *model.AppError)
- RemoveReaction(reaction *model.Reaction) *model.AppError
- GetReactions(postId string) ([]*model.Reaction, *model.AppError)
- SendEphemeralPost(userID string, post *model.Post) *model.Post
- UpdateEphemeralPost(userID string, post *model.Post) *model.Post
- DeleteEphemeralPost(userID, postId string)
- DeletePost(postId string) *model.AppError
- GetPostThread(postId string) (*model.PostList, *model.AppError)
- GetThreadFollowers(threadID string) ([]string, *model.AppError)
- SetThreadFollowing(userID, threadID string, following bool) *model.AppError
- GetPost(postId string) (*model.Post, *model.AppError)
- GetPostsSince(channelId string, time int64) (*model.PostList, *model.AppError)
- GetPostsAfter(channelId, postId string, page, perPage int) (*model.PostList, *model.AppError)
- GetPostsBefore(channelId, postId string, page, perPage int) (*model.PostList, *model.AppError)
- GetPostsForChannel(channelId string, page, perPage int) (*model.PostList, *model.AppError)
- UpdatePost(post *model.Post) (*model.Post, *model.AppError)
- UpdatePostWithOptions(post *model.Post, options *model.UpdatePostOptions) (*model.Post, *model.AppError)
- Preference

- GetPreferenceForUser(userID, category, name string) (model.Preference, *model.AppError)
- GetPreferencesForUser(userID string) ([]model.Preference, *model.AppError)
- UpdatePreferencesForUser(userID string, preferences []model.Preference) *model.AppError
- DeletePreferencesForUser(userID string, preferences []model.Preference) *model.AppError
- PropertyField

- CreatePropertyField(field *model.PropertyField) (*model.PropertyField, error)
- GetPropertyField(groupID, fieldID string) (*model.PropertyField, error)
- GetPropertyFields(groupID string, ids []string) ([]*model.PropertyField, error)
- UpdatePropertyField(groupID string, field *model.PropertyField) (*model.PropertyField, error)
- DeletePropertyField(groupID, fieldID string) error
- SearchPropertyFields(groupID string, opts model.PropertyFieldSearchOpts) ([]*model.PropertyField, error)
- CountPropertyFields(groupID string, includeDeleted bool) (int64, error)
- CountPropertyFieldsForTarget(groupID, targetType, targetID string, includeDeleted bool) (int64, error)
- GetPropertyFieldOptions(groupID, fieldID string, cursorCreateAt int64, cursorID string, perPage int) (*model.PropertyFieldOptionPage, error)
- CreatePropertyFieldOptions(groupID, fieldID string, options []*model.PropertyFieldOption) ([]*model.PropertyFieldOption, error)
- UpdatePropertyFieldOptions(groupID, fieldID string, options []*model.PropertyFieldOption) ([]*model.PropertyFieldOption, error)
- DeletePropertyFieldOptions(groupID, fieldID string, optionIDs []string) error
- GetPropertyFieldByName(groupID, targetID, name string) (*model.PropertyField, error)
- UpdatePropertyFields(groupID string, fields []*model.PropertyField) ([]*model.PropertyField, error)
- PropertyGroup

- RegisterPropertyGroup(name string) (*model.PropertyGroup, error)
- GetPropertyGroup(name string) (*model.PropertyGroup, error)
- PropertyValue

- CreatePropertyValue(value *model.PropertyValue) (*model.PropertyValue, error)
- GetPropertyValue(groupID, valueID string) (*model.PropertyValue, error)
- GetPropertyValues(groupID string, ids []string) ([]*model.PropertyValue, error)
- UpdatePropertyValue(groupID string, value *model.PropertyValue) (*model.PropertyValue, error)
- UpsertPropertyValue(value *model.PropertyValue) (*model.PropertyValue, error)
- DeletePropertyValue(groupID, valueID string) error
- SearchPropertyValues(groupID string, opts model.PropertyValueSearchOpts) ([]*model.PropertyValue, error)
- UpdatePropertyValues(groupID string, values []*model.PropertyValue) ([]*model.PropertyValue, error)
- UpsertPropertyValues(values []*model.PropertyValue) ([]*model.PropertyValue, error)
- DeletePropertyValuesForTarget(groupID, targetType, targetID string) error
- DeletePropertyValuesForField(groupID, fieldID string) error
- UpsertPropertyValuesWithOptions(values []*model.PropertyValue, options model.PropertyRequestOptions) ([]*model.PropertyValue, error)
- UpsertPropertyValueWithOptions(value *model.PropertyValue, options model.PropertyRequestOptions) (*model.PropertyValue, error)
- DeletePropertyValueWithOptions(groupID, valueID string, options model.PropertyRequestOptions) error
- DeletePropertyValuesForTargetWithOptions(groupID, targetType, targetID string, options model.PropertyRequestOptions) error
- DeletePropertyValuesForFieldWithOptions(groupID, fieldID string, options model.PropertyRequestOptions) error
- Server

- GetLicense() *model.License
- IsEnterpriseReady() bool
- GetServerVersion() string
- GetSystemInstallDate() (int64, *model.AppError)
- GetDiagnosticId() string
- GetTelemetryId() string
- SharedChannels

- RegisterPluginForSharedChannels(opts model.RegisterPluginOpts) (remoteID string, err error)
- UnregisterPluginForSharedChannels(pluginID string) error
- UnregisterPluginRemoteForSharedChannels(remoteID string) error
- ShareChannel(sc *model.SharedChannel) (*model.SharedChannel, error)
- UpdateSharedChannel(sc *model.SharedChannel) (*model.SharedChannel, error)
- UnshareChannel(channelID string) (unshared bool, err error)
- UpdateSharedChannelCursor(channelID, remoteID string, cusror model.GetPostsSinceForSyncCursor) error
- GetSharedChannelCursor(channelID, remoteID string) (model.GetPostsSinceForSyncCursor, error)
- SyncSharedChannel(channelID string) error
- InviteRemoteToChannel(channelID string, remoteID string, userID string, shareIfNotShared bool) error
- UninviteRemoteFromChannel(channelID string, remoteID string) error
- ReceiveSharedChannelSyncMsg(remoteID string, msg *model.SyncMsg) (model.SyncResponse, error)
- ReceiveSharedChannelAttachmentSyncMsg(remoteID, channelID string, fi *model.FileInfo, data io.Reader) (*model.FileInfo, error)
- ReceiveSharedChannelProfileImageSyncMsg(remoteID, userID string, image []byte) error
- SlashCommand

- CreateCommand(cmd *model.Command) (*model.Command, error)
- ListCommands(teamID string) ([]*model.Command, error)
- ListCustomCommands(teamID string) ([]*model.Command, error)
- ListPluginCommands(teamID string) ([]*model.Command, error)
- ListBuiltInCommands() ([]*model.Command, error)
- GetCommand(commandID string) (*model.Command, error)
- UpdateCommand(commandID string, updatedCmd *model.Command) (*model.Command, error)
- DeleteCommand(commandID string) error
- Team

- GetUsersInTeam(teamID string, page int, perPage int) ([]*model.User, *model.AppError)
- GetTeamIcon(teamID string) ([]byte, *model.AppError)
- SetTeamIcon(teamID string, data []byte) *model.AppError
- RemoveTeamIcon(teamID string) *model.AppError
- CreateTeam(team *model.Team) (*model.Team, *model.AppError)
- DeleteTeam(teamID string) *model.AppError
- GetTeams() ([]*model.Team, *model.AppError)
- GetTeam(teamID string) (*model.Team, *model.AppError)
- GetTeamByName(name string) (*model.Team, *model.AppError)
- GetTeamsUnreadForUser(userID string) ([]*model.TeamUnread, *model.AppError)
- UpdateTeam(team *model.Team) (*model.Team, *model.AppError)
- SearchTeams(term string) ([]*model.Team, *model.AppError)
- GetTeamsForUser(userID string) ([]*model.Team, *model.AppError)
- CreateTeamMember(teamID, userID string) (*model.TeamMember, *model.AppError)
- CreateTeamMembers(teamID string, userIds []string, requestorId string) ([]*model.TeamMember, *model.AppError)
- CreateTeamMembersGracefully(teamID string, userIds []string, requestorId string) ([]*model.TeamMemberWithError, *model.AppError)
- DeleteTeamMember(teamID, userID, requestorId string) *model.AppError
- GetTeamMembers(teamID string, page, perPage int) ([]*model.TeamMember, *model.AppError)
- GetTeamMember(teamID, userID string) (*model.TeamMember, *model.AppError)
- GetTeamMembersForUser(userID string, page int, perPage int) ([]*model.TeamMember, *model.AppError)
- UpdateTeamMemberRoles(teamID, userID, newRoles string) (*model.TeamMember, *model.AppError)
- GetPublicChannelsForTeam(teamID string, page, perPage int) ([]*model.Channel, *model.AppError)
- GetChannelByNameForTeamName(teamName, channelName string, includeDeleted bool) (*model.Channel, *model.AppError)
- GetChannelsForTeamForUser(teamID, userID string, includeDeleted bool) ([]*model.Channel, *model.AppError)
- SearchPostsInTeam(teamID string, paramsList []*model.SearchParams) ([]*model.Post, *model.AppError)
- GetTeamStats(teamID string) (*model.TeamStats, *model.AppError)
- HasPermissionToTeam(userID, teamID string, permission *model.Permission) bool
- UpdateUserRoles(userID, newRoles string) (*model.User, *model.AppError)
- Upload

- CreateUploadSession(us *model.UploadSession) (*model.UploadSession, error)
- UploadData(us *model.UploadSession, rd io.Reader) (*model.FileInfo, error)
- GetUploadSession(uploadID string) (*model.UploadSession, error)
- User

- CreateUser(user *model.User) (*model.User, *model.AppError)
- DeleteUser(userID string) *model.AppError
- GetUsers(options *model.UserGetOptions) ([]*model.User, *model.AppError)
- GetUsersByIds(userIDs []string) ([]*model.User, *model.AppError)
- GetUser(userID string) (*model.User, *model.AppError)
- GetUserByEmail(email string) (*model.User, *model.AppError)
- GetUserByUsername(name string) (*model.User, *model.AppError)
- GetUsersByUsernames(usernames []string) ([]*model.User, *model.AppError)
- GetUsersInTeam(teamID string, page int, perPage int) ([]*model.User, *model.AppError)
- GetPreferenceForUser(userID, category, name string) (model.Preference, *model.AppError)
- GetPreferencesForUser(userID string) ([]model.Preference, *model.AppError)
- UpdatePreferencesForUser(userID string, preferences []model.Preference) *model.AppError
- DeletePreferencesForUser(userID string, preferences []model.Preference) *model.AppError
- CreateSession(session *model.Session) (*model.Session, *model.AppError)
- ExtendSessionExpiry(sessionID string, newExpiry int64) *model.AppError
- RevokeSession(sessionID string) *model.AppError
- CreateUserAccessToken(token *model.UserAccessToken) (*model.UserAccessToken, *model.AppError)
- RevokeUserAccessToken(tokenID string) *model.AppError
- UpdateUser(user *model.User) (*model.User, *model.AppError)
- GetUserStatus(userID string) (*model.Status, *model.AppError)
- GetUserStatusesByIds(userIds []string) ([]*model.Status, *model.AppError)
- UpdateUserStatus(userID, status string) (*model.Status, *model.AppError)
- SetUserStatusTimedDND(userId string, endtime int64) (*model.Status, *model.AppError)
- UpdateUserActive(userID string, active bool) *model.AppError
- UpdateUserCustomStatus(userID string, customStatus *model.CustomStatus) *model.AppError
- RemoveUserCustomStatus(userID string) *model.AppError
- GetUsersInChannel(channelID, sortBy string, page, perPage int) ([]*model.User, *model.AppError)
- GetLDAPUserAttributes(userID string, attributes []string) (map[string]string, *model.AppError)
- GetTeamsUnreadForUser(userID string) ([]*model.TeamUnread, *model.AppError)
- GetTeamsForUser(userID string) ([]*model.Team, *model.AppError)
- CreateTeamMember(teamID, userID string) (*model.TeamMember, *model.AppError)
- CreateTeamMembers(teamID string, userIds []string, requestorId string) ([]*model.TeamMember, *model.AppError)
- CreateTeamMembersGracefully(teamID string, userIds []string, requestorId string) ([]*model.TeamMemberWithError, *model.AppError)
- DeleteTeamMember(teamID, userID, requestorId string) *model.AppError
- GetTeamMembers(teamID string, page, perPage int) ([]*model.TeamMember, *model.AppError)
- GetTeamMember(teamID, userID string) (*model.TeamMember, *model.AppError)
- GetTeamMembersForUser(userID string, page int, perPage int) ([]*model.TeamMember, *model.AppError)
- UpdateTeamMemberRoles(teamID, userID, newRoles string) (*model.TeamMember, *model.AppError)
- GetChannelsForTeamForUser(teamID, userID string, includeDeleted bool) ([]*model.Channel, *model.AppError)
- GetDirectChannel(userId1, userId2 string) (*model.Channel, *model.AppError)
- GetGroupChannel(userIds []string) (*model.Channel, *model.AppError)
- SearchUsers(search *model.UserSearch) ([]*model.User, *model.AppError)
- AddChannelMember(channelId, userID string) (*model.ChannelMember, *model.AppError)
- AddUserToChannel(channelId, userID, asUserId string) (*model.ChannelMember, *model.AppError)
- GetChannelMember(channelId, userID string) (*model.ChannelMember, *model.AppError)
- GetChannelMembers(channelId string, page, perPage int) (model.ChannelMembers, *model.AppError)
- GetChannelMembersByIds(channelId string, userIds []string) (model.ChannelMembers, *model.AppError)
- GetChannelMembersForUser(teamID, userID string, page, perPage int) ([]*model.ChannelMember, *model.AppError)
- UpdateChannelMemberRoles(channelId, userID, newRoles string) (*model.ChannelMember, *model.AppError)
- UpdateChannelMemberNotifications(channelId, userID string, notifications map[string]string) (*model.ChannelMember, *model.AppError)
- PatchChannelMembersNotifications(members []*model.ChannelMemberIdentifier, notifyProps map[string]string) *model.AppError
- GetGroupsForUser(userID string) ([]*model.Group, *model.AppError)
- DeleteChannelMember(channelId, userID string) *model.AppError
- GetProfileImage(userID string) ([]byte, *model.AppError)
- SetProfileImage(userID string, data []byte) *model.AppError
- CopyFileInfos(userID string, fileIds []string) ([]string, *model.AppError)
- HasPermissionTo(userID string, permission *model.Permission) bool
- HasPermissionToTeam(userID, teamID string, permission *model.Permission) bool
- HasPermissionToChannel(userID, channelId string, permission *model.Permission) bool
- PublishUserTyping(userID, channelId, parentId string) *model.AppError
- UpdateUserAuth(userID string, userAuth *model.UserAuth) (*model.UserAuth, *model.AppError)
- UpsertGroupMember(groupID string, userID string) (*model.GroupMember, *model.AppError)
- UpsertGroupMembers(groupID string, userIDs []string) ([]*model.GroupMember, *model.AppError)
- DeleteGroupMember(groupID string, userID string) (*model.GroupMember, *model.AppError)
- UpdateUserRoles(userID, newRoles string) (*model.User, *model.AppError)

## Hooks

Hooks describes the methods a plugin may implement to automatically receive the corresponding event. 

A plugin only need implement the hooks it cares about. The MattermostPlugin provides some default implementations for convenience but may be overridden. 

- OnActivate() error
- Implemented() ([]string, error)
- OnDeactivate() error
- OnConfigurationChange() error
- ServeHTTP(c *plugin.Context, w http.ResponseWriter, r *http.Request)
- ExecuteCommand(c *plugin.Context, args *model.CommandArgs) (*model.CommandResponse, *model.AppError)
- UserHasBeenCreated(c *plugin.Context, user *model.User)
- UserWillLogIn(c *plugin.Context, user *model.User) string
- UserHasLoggedIn(c *plugin.Context, user *model.User)
- MessageWillBePosted(c *plugin.Context, post *model.Post) (*model.Post, string)
- MessageWillBeUpdated(c *plugin.Context, newPost, oldPost *model.Post) (*model.Post, string)
- MessageHasBeenPosted(c *plugin.Context, post *model.Post)
- MessageHasBeenUpdated(c *plugin.Context, newPost, oldPost *model.Post)
- MessagesWillBeConsumed(posts []*model.Post) []*model.Post
- MessagesWillBeConsumedWithContext(c *plugin.Context, posts []*model.Post) []*model.Post

[truncated at 420 lines: the page continues with API listings the rows do not cite]
