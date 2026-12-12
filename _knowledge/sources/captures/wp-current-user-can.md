committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] current_user_can( string args ): bool — developer.wordpress.org
https://developer.wordpress.org/reference/functions/current_user_can/

Title: current_user_can
Published: April 25, 2014
Last modified: August 20, 2026

---

# current_user_can( string $capability, mixed $ args ): bool

## In this article

- Description See also
- Parameters
- Return
- Source
- Related
- Changelog
- User Contributed Notes

Returns whether the current user has the specified capability.

## 󠀁 Description󠁿

This function also accepts an ID of an object to check against if the capability
is a meta capability. Meta capabilities such as `edit_post` and `edit_user` are
capabilities used by the `map_meta_cap()` function to map to primitive capabilities
that a user or role has, such as `edit_posts` and `edit_others_posts`.

Example usage:

```
```php
current_user_can( 'edit_posts' );
current_user_can( 'edit_post', $post->ID );
current_user_can( 'edit_post_meta', $post->ID, $meta_key );
```

```

While checking against particular roles in place of a capability is supported in
part, this practice is discouraged as it may produce unreliable results.

Note: Will always return true if the current user is a super admin, unless specifically
denied.

### 󠀁 See also󠁿

- WP_User::has_cap()
- map_meta_cap()

## 󠀁 Parameters󠁿

`$capability` stringrequired

Capability name.

`$args` mixedoptional

Optional further parameters, typically starting with an object ID.

## 󠀁 Return󠁿

bool Whether the current user has the given capability. If `$capability` is a meta
cap and `$object_id` is passed, whether the current user has the given meta capability
for the given object.

## 󠀁 Source󠁿

```
```php
function current_user_can( $capability, ...$args ) {
	return user_can( wp_get_current_user(), $capability, ...$args );
}
```

```

View all references
View on Trac
View on GitHub

## 󠀁 Related󠁿

| Uses | Description |
| user_can()`wp-includes/capabilities.php` |

Returns whether a particular user has the specified capability.

|
| wp_get_current_user()`wp-includes/pluggable.php` |

Retrieves the current user object.

|

| Used by | Description |
| WP_REST_View_Config_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-view-config-controller.php` |

Checks if a given request has access to read view config.

|
| WP_REST_Icon_Collections_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-icon-collections-controller.php` |

Checks whether a given request has permission to read icon collections.

|
| WP_REST_Attachments_Controller::create_item_from_url()`wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php` |

Sideloads an external image from a URL into the media library.

|
| wp_set_up_cross_origin_isolation()`wp-includes/media.php` |

Enables cross-origin isolation in the block editor.

|
| WP_Posts_List_Table::get_no_title_excerpt()`wp-admin/includes/class-wp-posts-list-table.php` |

Gets a trimmed excerpt to display in place of a missing post title.

|
| WP_REST_Icons_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-icons-controller.php` |

Checks whether a given request has permission to read icons.

|
| wp_enqueue_command_palette_assets()`wp-includes/script-loader.php` |

Enqueues the assets required for the Command Palette.

|
| wp_create_initial_comment_meta()`wp-includes/comment.php` |

Register initial note status meta.

|
| _block_bindings_post_data_get_value()`wp-includes/block-bindings/post-data.php` |

Gets value for Post Data source.

|
| _block_bindings_term_data_get_value()`wp-includes/block-bindings/term-data.php` |

Gets value for Term Data source.

|
| WP_REST_Abilities_V1_Categories_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-abilities-v1-categories-controller.php` |

Checks if a given request has access to read ability categories.

|
| WP_REST_Abilities_V1_Categories_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-abilities-v1-categories-controller.php` |

Checks if a given request has access to read an ability category.

|
| WP_REST_Abilities_V1_List_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-abilities-v1-list-controller.php` |

Checks if a given request has access to read ability items.

|
| WP_REST_Abilities_V1_List_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-abilities-v1-list-controller.php` |

Checks if a given request has access to read an ability item.

|
| wp_register_core_abilities()`wp-includes/abilities.php` |

Registers the default core abilities.

|
| wp_initialize_site_preview_hooks()`wp-includes/block-editor.php` |

Initialize site preview.

|
| WP_REST_Menu_Locations_Controller::check_has_read_only_access()`wp-includes/rest-api/endpoints/class-wp-rest-menu-locations-controller.php` |

Checks whether the current user has read permission for the endpoint.

|
| current_user_can_for_site()`wp-includes/capabilities.php` |

Returns whether the current user has the specified capability for a given site.

|
| _block_bindings_post_meta_get_value()`wp-includes/block-bindings/post-meta.php` |

Gets value for Post Meta source.

|
| WP_Plugin_Dependencies::check_plugin_dependencies_during_ajax()`wp-includes/class-wp-plugin-dependencies.php` |

Checks plugin dependencies after a plugin is installed via AJAX.

|
| WP_Plugin_Dependencies::display_admin_notice_for_unmet_dependencies()`wp-includes/class-wp-plugin-dependencies.php` |

Displays an admin notice if dependencies are not installed.

|
| WP_REST_Font_Faces_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-font-faces-controller.php` |

Checks if a given request has access to a font face.

|
| WP_REST_Font_Faces_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-font-faces-controller.php` |

Checks if a given request has access to font faces.

|
| WP_REST_Font_Families_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-font-families-controller.php` |

Checks if a given request has access to a font family.

|
| WP_REST_Font_Families_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-font-families-controller.php` |

Checks if a given request has access to font families.

|
| WP_REST_Font_Collections_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-font-collections-controller.php` |

Checks whether the user has permissions to use the Fonts Collections.

|
| wp_ajax_activate_plugin()`wp-admin/includes/ajax-actions.php` |

Handles activating a plugin via AJAX.

|
| wp_get_plugin_action_button()`wp-admin/includes/plugin-install.php` |

Gets the markup for the plugin install action button.

|
| WP_REST_Template_Revisions_Controller::delete_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-template-revisions-controller.php` |

Checks if a given request has access to delete a revision.

|
| _wp_footnotes_kses_init()`wp-includes/blocks.php` |

Registers the filter of footnotes meta field if the user does not have `unfiltered_html` capability.

|
| WP_REST_Navigation_Fallback_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-navigation-fallback-controller.php` |

Checks if a given request has access to read fallbacks.

|
| wp_get_theme_preview_path()`wp-includes/theme-previews.php` |

Filters the blog option to return the path for the previewed theme.

|
| wp_attach_theme_preview_middleware()`wp-includes/theme-previews.php` |

Adds a middleware to `apiFetch` to set the theme for the preview.

|
| WP_REST_Terms_Controller::check_read_terms_permission_for_post()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Checks if the terms for a post can be read.

|
| wp_refresh_metabox_loader_nonces()`wp-admin/includes/misc.php` |

Refresh nonces used with meta boxes in the block editor.

|
| WP_REST_Block_Patterns_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-block-patterns-controller.php` |

Checks whether a given request has permission to read block patterns.

|
| WP_REST_Block_Pattern_Categories_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-block-pattern-categories-controller.php` |

Checks whether a given request has permission to read block patterns.

|
| WP_REST_Global_Styles_Controller::get_theme_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-global-styles-controller.php` |

Checks if a given request has access to read a single theme global styles config.

|
| WP_REST_Menu_Items_Controller::check_has_read_only_access()`wp-includes/rest-api/endpoints/class-wp-rest-menu-items-controller.php` |

Checks whether the current user has read permission for the endpoint.

|
| WP_REST_Global_Styles_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-global-styles-controller.php` |

Checks if a global style can be read.

|
| WP_REST_Global_Styles_Controller::get_available_actions()`wp-includes/rest-api/endpoints/class-wp-rest-global-styles-controller.php` |

Get the link relations available for the post and current user.

|
| WP_REST_URL_Details_Controller::permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-url-details-controller.php` |

Checks whether a given request has permission to read remote URLs.

|
| WP_REST_Menus_Controller::check_has_read_only_access()`wp-includes/rest-api/endpoints/class-wp-rest-menus-controller.php` |

Checks whether the current user has read permission for the endpoint.

|
| WP_REST_Edit_Site_Export_Controller::permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-edit-site-export-controller.php` |

Checks whether a given request has permission to export.

|
| _resolve_template_for_new_post()`wp-includes/block-template.php` |

Sets the current WP_Query to return auto-draft posts.

|
| WP_Theme_JSON::remove_insecure_properties()`wp-includes/class-wp-theme-json.php` |

Removes insecure data from theme.json.

|
| wp_admin_bar_edit_site_menu()`wp-includes/admin-bar.php` |

Adds the “Edit Site” link to the Toolbar.

|
| WP_Widget_Block::update()`wp-includes/widgets/class-wp-widget-block.php` |

Handles updating settings for the current Block widget instance.

|
| WP_REST_Widgets_Controller::permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-widgets-controller.php` |

Performs a permissions check for managing widgets.

|
| WP_REST_Sidebars_Controller::do_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-sidebars-controller.php` |

Checks if the user has permissions to make the request.

|
| WP_REST_Templates_Controller::get_available_actions()`wp-includes/rest-api/endpoints/class-wp-rest-templates-controller.php` |

Get the link relations available for the post and current user.

|
| WP_REST_Templates_Controller::permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-templates-controller.php` |

Checks if the user has permissions to make the request.

|
| WP_REST_Templates_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-templates-controller.php` |

Checks if a given request has access to read templates.

|
| WP_REST_Templates_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-templates-controller.php` |

Checks if a given request has access to read a single template.

|
| WP_REST_Pattern_Directory_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-pattern-directory-controller.php` |

Checks whether a given request has permission to view the local block pattern directory.

|
| WP_REST_Widget_Types_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-widget-types-controller.php` |

Checks whether the user can read widget types.

|
| get_block_editor_settings()`wp-includes/block-editor.php` |

Returns the contextualized block editor settings for a selected editor context.

|
| get_default_block_editor_settings()`wp-includes/block-editor.php` |

Returns the default block editor settings.

|
| deactivated_plugins_notice()`wp-admin/includes/plugin.php` |

Renders an admin notice when a plugin was deactivated during an update.

|
| WP_REST_Posts_Controller::check_password_required()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Overrides the result of the post password check for REST requested posts.

|
| WP_REST_Server::add_active_theme_link_to_index()`wp-includes/rest-api/class-wp-rest-server.php` |

Adds a link to the active theme for users who have proper permissions.

|
| WP_REST_Themes_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-themes-controller.php` |

Checks if a given request has access to read the theme.

|
| WP_REST_Themes_Controller::check_read_active_theme_permission()`wp-includes/rest-api/endpoints/class-wp-rest-themes-controller.php` |

Checks if a theme can be read.

|
| WP_REST_Themes_Controller::prepare_links()`wp-includes/rest-api/endpoints/class-wp-rest-themes-controller.php` |

Prepares links for the request.

|
| wp_force_plain_post_permalink()`wp-includes/link-template.php` |

Determine whether post should always use a plain permalink structure.

|
| wp_ajax_send_password_reset()`wp-admin/includes/ajax-actions.php` |

Handles sending a password reset link via AJAX.

|
| WP_REST_Site_Health_Controller::validate_request_permission()`wp-includes/rest-api/endpoints/class-wp-rest-site-health-controller.php` |

Validates if the current user can request this REST endpoint.

|
| WP_REST_Application_Passwords_Controller::do_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Performs a permissions check for the request.

|
| WP_REST_Application_Passwords_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Checks if a given request has access to get application passwords.

|
| WP_REST_Application_Passwords_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Checks if a given request has access to get a specific application password.

|
| WP_REST_Application_Passwords_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Checks if a given request has access to create application passwords.

|
| WP_REST_Application_Passwords_Controller::update_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Checks if a given request has access to update application passwords.

|
| WP_REST_Application_Passwords_Controller::delete_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Checks if a given request has access to delete all application passwords for a user.

|
| WP_REST_Application_Passwords_Controller::delete_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-application-passwords-controller.php` |

Checks if a given request has access to delete a specific application password for a user.

|
| WP_REST_Block_Directory_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-block-directory-controller.php` |

Checks whether a given request has permission to install and activate plugins.

|
| WP_REST_Plugins_Controller::plugin_status_permission_check()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Handle updating a plugin’s status.

|
| WP_REST_Plugins_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Checks if a given request has access to get a specific plugin.

|
| WP_REST_Plugins_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Checks if the given plugin can be viewed by the current user.

|
| WP_REST_Plugins_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Checks if a given request has access to upload plugins.

|
| WP_REST_Plugins_Controller::update_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Checks if a given request has access to update a specific plugin.

|
| WP_REST_Plugins_Controller::delete_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Checks if a given request has access to delete a specific plugin.

|
| WP_REST_Plugins_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-plugins-controller.php` |

Checks if a given request has access to get plugins.

|
| WP_REST_Block_Types_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-block-types-controller.php` |

Checks whether a given block type should be visible.

|
| WP_REST_Attachments_Controller::edit_media_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php` |

Checks if a given request has access to editing media.

|
| wp_ajax_toggle_auto_updates()`wp-admin/includes/ajax-actions.php` |

Handles enabling or disable plugin and theme auto-updates via AJAX.

|
| wp_ajax_media_create_image_subsizes()`wp-admin/includes/ajax-actions.php` |

Handles creating missing image sub-sizes for just uploaded images via AJAX.

|
| paused_themes_notice()`wp-admin/includes/theme.php` |

Renders an admin notice in case some themes have been paused due to errors.

|
| WP_Site_Health::check_wp_version_check_exists()`wp-admin/includes/class-wp-site-health.php` |

Tests whether `wp_version_check` is blocked.

|
| WP_Site_Health::get_test_https_status()`wp-admin/includes/class-wp-site-health.php` |

Tests if the site is serving content over HTTPS.

|
| paused_plugins_notice()`wp-admin/includes/plugin.php` |

Renders an admin notice in case some plugins have been paused due to errors.

|
| validate_plugin_requirements()`wp-admin/includes/plugin.php` |

Validates the plugin requirements for WordPress version and PHP version.

|
| wp_ajax_health_check_get_sizes()`wp-admin/includes/ajax-actions.php` |

Handles site health check to get directories and database sizes via AJAX.

|
| wp_ajax_health_check_dotorg_communication()`wp-admin/includes/ajax-actions.php` |

Handles site health checks on server communication via AJAX.

|
| wp_ajax_health_check_background_updates()`wp-admin/includes/ajax-actions.php` |

Handles site health checks on background updates via AJAX.

|
| wp_ajax_health_check_loopback_requests()`wp-admin/includes/ajax-actions.php` |

Handles site health checks on loopback requests via AJAX.

|
| wp_ajax_health_check_site_status_result()`wp-admin/includes/ajax-actions.php` |

Handles site health check to update the result status via AJAX.

|
| WP_REST_Blocks_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-blocks-controller.php` |

Checks if a pattern can be read.

|
| WP_REST_Themes_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-themes-controller.php` |

Checks if a given request has access to read the theme.

|
| WP_REST_Autosaves_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-autosaves-controller.php` |

Checks if a given request has access to get autosaves.

|
| WP_REST_Block_Renderer_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-block-renderer-controller.php` |

Checks if a given request has access to read blocks.

|
| wp_get_code_editor_settings()`wp-includes/general-template.php` |

Generates and returns code editor settings.

|
| do_block_editor_incompatible_meta_box()`wp-admin/includes/template.php` |

Renders a “fake” meta box with an information message, shown on the block editor, when an incompatible meta box is found.

|
| register_and_do_post_meta_boxes()`wp-admin/includes/meta-boxes.php` |

Registers the default post meta boxes, and runs the `do_meta_boxes` actions.

|
| WP_REST_Posts_Controller::get_available_actions()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Gets the link relations available for the post and current user.

|
| WP_Privacy_Policy_Content::notice()`wp-admin/includes/class-wp-privacy-policy-content.php` |

Adds a notice with a link to the guide when editing the privacy policy page.

|
| WP_Privacy_Policy_Content::text_change_check()`wp-admin/includes/class-wp-privacy-policy-content.php` |

Performs a quick check to determine whether any privacy info has changed.

|
| wp_ajax_wp_privacy_export_personal_data()`wp-admin/includes/ajax-actions.php` |

Handles exporting a user’s personal data via AJAX.

|
| wp_ajax_wp_privacy_erase_personal_data()`wp-admin/includes/ajax-actions.php` |

Handles erasing personal data via AJAX.

|
| wp_xmlrpc_server::get_term_custom_fields()`wp-includes/class-wp-xmlrpc-server.php` |

Retrieves custom fields for a term.

|
| wp_xmlrpc_server::set_term_custom_fields()`wp-includes/class-wp-xmlrpc-server.php` |

Sets custom fields for a term.

|
| WP_Customize_Manager::handle_load_themes_request()`wp-includes/class-wp-customize-manager.php` |

Loads themes into the theme browsing/installation UI.

|
| WP_Customize_Manager::check_changeset_lock_with_heartbeat()`wp-includes/class-wp-customize-manager.php` |

Checks locked changeset with heartbeat API.

|
| WP_Customize_Manager::handle_override_changeset_lock_request()`wp-includes/class-wp-customize-manager.php` |

Removes changeset lock when take over request is sent via Ajax.

|
| WP_Customize_Manager::handle_dismiss_autosave_or_lock_request()`wp-includes/class-wp-customize-manager.php` |

Deletes a given auto-draft changeset or the autosave revision for a given changeset or delete changeset lock.

|
| WP_Customize_Manager::handle_changeset_trash_request()`wp-includes/class-wp-customize-manager.php` |

Handles request to trash a changeset.

|
| wp_enqueue_code_editor()`wp-includes/general-template.php` |

Enqueues assets needed by the code editor for the given settings.

|
| WP_Widget_Custom_HTML::update()`wp-includes/widgets/class-wp-widget-custom-html.php` |

Handles updating settings for the current Custom HTML widget instance.

|
| WP_Widget_Custom_HTML::render_control_template_scripts()`wp-includes/widgets/class-wp-widget-custom-html.php` |

Render form template scripts.

|
| WP_Customize_Themes_Panel::content_template()`wp-includes/customize/class-wp-customize-themes-panel.php` |

An Underscore (JS) template for this panel’s content (but not its container).

|
| WP_Customize_Themes_Panel::render_template()`wp-includes/customize/class-wp-customize-themes-panel.php` |

An Underscore (JS) template for rendering this panel’s container.

|
| WP_Customize_Themes_Section::render_template()`wp-includes/customize/class-wp-customize-themes-section.php` |

Renders a themes section as a JS template.

|
| wp_load_press_this()`wp-admin/press-this.php` |  |
| wp_edit_theme_plugin_file()`wp-admin/includes/file.php` |

Attempts to edit a file for a theme or plugin.

|
| WP_oEmbed_Controller::get_proxy_item_permissions_check()`wp-includes/class-wp-oembed-controller.php` |

Checks if current user can make a proxy oEmbed request.

|
| WP_REST_Meta_Fields::delete_meta_value()`wp-includes/rest-api/fields/class-wp-rest-meta-fields.php` |

Deletes a meta value for an object.

|
| WP_REST_Meta_Fields::update_multi_meta_value()`wp-includes/rest-api/fields/class-wp-rest-meta-fields.php` |

Updates multiple meta values for an object.

|
| WP_REST_Meta_Fields::update_meta_value()`wp-includes/rest-api/fields/class-wp-rest-meta-fields.php` |

Updates a meta value for an object.

|
| WP_REST_Users_Controller::prepare_item_for_response()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Prepares a single user output for response.

|
| WP_REST_Users_Controller::check_role_update()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Determines if the current user is allowed to make the desired roles change.

|
| WP_REST_Users_Controller::delete_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Checks if a given request has access delete a user.

|
| WP_REST_Users_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Checks if a given request has access create users.

|
| WP_REST_Users_Controller::update_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Checks if a given request has access to update a user.

|
| WP_REST_Users_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Permissions check for getting all users.

|
| WP_REST_Users_Controller::get_items()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Retrieves all users.

|
| WP_REST_Users_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-users-controller.php` |

Checks if a given request has access to read a user.

|
| WP_REST_Revisions_Controller::delete_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-revisions-controller.php` |

Checks if a given request has access to delete a revision.

|
| WP_REST_Revisions_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-revisions-controller.php` |

Checks if a given request has access to get revisions.

|
| WP_REST_Attachments_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-attachments-controller.php` |

Checks if a given request has access to create an attachment.

|
| WP_REST_Post_Statuses_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-post-statuses-controller.php` |

Checks whether a given post status should be visible.

|
| WP_REST_Post_Statuses_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-post-statuses-controller.php` |

Checks whether a given request has permission to read post statuses.

|
| WP_REST_Settings_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-settings-controller.php` |

Checks if a given request has access to read and manage settings.

|
| WP_REST_Terms_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Checks if a request has access to create a term.

|
| WP_REST_Terms_Controller::update_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Checks if a request has access to update the specified term.

|
| WP_REST_Terms_Controller::delete_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Checks if a request has access to delete the specified term.

|
| WP_REST_Terms_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Checks if a request has access to read terms in the specified taxonomy.

|
| WP_REST_Terms_Controller::get_items()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Retrieves terms associated with a taxonomy.

|
| WP_REST_Terms_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-terms-controller.php` |

Checks if a request has access to read or edit the specified term.

|
| WP_REST_Posts_Controller::prepare_links()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Prepares links for the request.

|
| WP_REST_Posts_Controller::sanitize_post_statuses()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Sanitizes and validates the list of post statuses, including whether the user can query private statuses.

|
| WP_REST_Posts_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a post can be read.

|
| WP_REST_Posts_Controller::check_update_permission()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a post can be edited.

|
| WP_REST_Posts_Controller::check_create_permission()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a post can be created.

|
| WP_REST_Posts_Controller::check_delete_permission()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a post can be deleted.

|
| WP_REST_Posts_Controller::handle_status_param()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Determines validity and normalizes the given status parameter.

|
| WP_REST_Posts_Controller::check_assign_terms_permission()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks whether current user can assign all terms sent with the current request.

|
| WP_REST_Posts_Controller::update_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a given request has access to update a post.

|
| WP_REST_Posts_Controller::can_access_password_content()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if the user can access password-protected content.

|
| WP_REST_Posts_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a given request has access to create a post.

|
| WP_REST_Posts_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-posts-controller.php` |

Checks if a given request has access to read posts.

|
| WP_REST_Taxonomies_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-taxonomies-controller.php` |

Checks if a given request has access to a taxonomy.

|
| WP_REST_Taxonomies_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-taxonomies-controller.php` |

Checks whether a given request has permission to read taxonomies.

|
| WP_REST_Taxonomies_Controller::get_items()`wp-includes/rest-api/endpoints/class-wp-rest-taxonomies-controller.php` |

Retrieves all public taxonomies.

|
| WP_REST_Post_Types_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-post-types-controller.php` |

Checks whether a given request has permission to read types.

|
| WP_REST_Post_Types_Controller::get_items()`wp-includes/rest-api/endpoints/class-wp-rest-post-types-controller.php` |

Retrieves all public post types.

|
| WP_REST_Post_Types_Controller::get_item()`wp-includes/rest-api/endpoints/class-wp-rest-post-types-controller.php` |

Retrieves a specific post type.

|
| WP_REST_Comments_Controller::check_edit_permission()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Checks if a comment can be edited or deleted.

|
| WP_REST_Comments_Controller::check_read_post_permission()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Checks if the post can be read.

|
| WP_REST_Comments_Controller::check_read_permission()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Checks if the comment can be read.

|
| WP_REST_Comments_Controller::prepare_item_for_database()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Prepares a single comment to be inserted into the database.

|
| WP_REST_Comments_Controller::get_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Checks if a given request has access to read the comment.

|
| WP_REST_Comments_Controller::create_item_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Checks if a given request has access to create a comment.

|
| WP_REST_Comments_Controller::create_item()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Creates a comment.

|
| WP_REST_Comments_Controller::get_items_permissions_check()`wp-includes/rest-api/endpoints/class-wp-rest-comments-controller.php` |

Checks if a given request has access to read comments.

|
| wp_check_comment_flood()`wp-includes/comment.php` |

Checks whether comment flooding is occurring.

|
| WP_Customize_Nav_Menus::print_post_type_container()`wp-includes/class-wp-customize-nav-menus.php` |

Prints the markup for new menu items.

|
| WP_Customize_Nav_Menus::sanitize_nav_menus_created_posts()`wp-includes/class-wp-customize-nav-menus.php` |

Sanitizes post IDs for posts created for nav menu items to be published.

|
| WP_Customize_Nav_Menus::ajax_insert_auto_draft_post()`wp-includes/class-wp-customize-nav-menus.php` |

Ajax handler for adding a new auto-draft post.

|
| WP_Customize_Manager::validate_setting_values()`wp-includes/class-wp-customize-manager.php` |

Validates setting values.

|
| network_edit_site_nav()`wp-admin/includes/ms.php` |

Outputs the HTML for a network’s “Edit Site” tabular interface.

|
| wp_ajax_delete_plugin()`wp-admin/includes/ajax-actions.php` |

Handles deleting a plugin via AJAX.

|
| wp_ajax_install_theme()`wp-admin/includes/ajax-actions.php` |

Handles installing a theme via AJAX.

|
| wp_ajax_update_theme()`wp-admin/includes/ajax-actions.php` |

Handles updating a theme via AJAX.

|
| wp_ajax_delete_theme()`wp-admin/includes/ajax-actions.php` |

Handles deleting a theme via AJAX.

|
| wp_ajax_install_plugin()`wp-admin/includes/ajax-actions.php` |

Handles installing a plugin via AJAX.

|
| wp_ajax_get_post_thumbnail_html()`wp-admin/includes/ajax-actions.php` |

Handles retrieving HTML for the featured image via AJAX.

|
| WP_Customize_Partial::check_capabilities()`wp-includes/customize/class-wp-customize-partial.php` |

Checks if the user can refresh this partial.

|
| WP_Customize_Manager::customize_pane_settings()`wp-includes/class-wp-customize-manager.php` |

Prints JavaScript settings for parent window.

|
| WP_REST_Server::get_index()`wp-includes/rest-api/class-wp-rest-server.php` |

Retrieves the site index.

|
| wp_handle_comment_submission()`wp-includes/comment.php` |

Handles the submission of a comment, usually posted to wp-comments-post.php via a comment form.

|
| WP_Screen::render_meta_boxes_preferences()`wp-admin/includes/class-wp-screen.php` |

Renders the meta boxes preferences.

|
| wp_ajax_save_wporg_username()`wp-admin/includes/ajax-actions.php` |

Handles saving the user’s WordPress.org username via AJAX.

|
| wp_ajax_delete_inactive_widgets()`wp-admin/includes/ajax-actions.php` |

Handles removing inactive widgets via AJAX.

|
| wp_admin_bar_customize_menu()`wp-includes/admin-bar.php` |

Adds the “Customize” link to the Toolbar.

|
| wp_xmlrpc_server::_toggle_sticky()`wp-includes/class-wp-xmlrpc-server.php` |

Encapsulates the logic for sticking a post and determining if the user has permission to do so.

|
| WP_Customize_Nav_Menus::__construct()`wp-includes/class-wp-customize-nav-menus.php` |

Constructor.

|
| WP_Customize_Nav_Menus::ajax_load_available_items()`wp-includes/class-wp-customize-nav-menus.php` |

Ajax handler for loading available menu items.

|
| WP_Customize_Nav_Menus::ajax_search_available_items()`wp-includes/class-wp-customize-nav-menus.php` |

Ajax handler for searching available menu items.

|
| WP_Posts_List_Table::handle_row_actions()`wp-admin/includes/class-wp-posts-list-table.php` |

Generates and displays row action links.

|
| WP_Posts_List_Table::column_cb()`wp-admin/includes/class-wp-posts-list-table.php` |

Handles the checkbox column output.

|
| WP_Posts_List_Table::column_title()`wp-admin/includes/class-wp-posts-list-table.php` |

Handles the title column output.

|
| WP_MS_Themes_List_Table::column_name()`wp-admin/includes/class-wp-ms-themes-list-table.php` |

Handles the name column output.

|
| wp_ajax_crop_image()`wp-admin/includes/ajax-actions.php` |

Handles cropping an image via AJAX.

|
| WP_MS_Sites_List_Table::handle_row_actions()`wp-admin/includes/class-wp-ms-sites-list-table.php` |

Generates and displays row action links.

|
| WP_Terms_List_Table::handle_row_actions()`wp-admin/includes/class-wp-terms-list-table.php` |

Generates and displays row action links.

|
| WP_MS_Users_List_Table::handle_row_actions()`wp-admin/includes/class-wp-ms-users-list-table.php` |

Generates and displays row action links.

|
| WP_MS_Users_List_Table::column_username()`wp-admin/includes/class-wp-ms-users-list-table.php` |

Handles the username column output.

|
| WP_Media_List_Table::column_parent()`wp-admin/includes/class-wp-media-list-table.php` |

Handles the parent column output.

|
| WP_Media_List_Table::column_cb()`wp-admin/includes/class-wp-media-list-table.php` |

Handles the checkbox column output.

|
| WP_Media_List_Table::column_title()`wp-admin/includes/class-wp-media-list-table.php` |

Handles the title column output.

|
| WP_Customize_Manager::unsanitized_post_values()`wp-includes/class-wp-customize-manager.php` |

Gets dirty pre-sanitized setting values in the current customized state.

|
| WP_Customize_Theme_Control::content_template()`wp-includes/customize/class-wp-customize-theme-control.php` |

Render a JS template for theme display.

|
| WP_Customize_Media_Control::to_json()`wp-includes/customize/class-wp-customize-media-control.php` |

Refresh the parameters passed to the JavaScript via JSON.

|
| customize_themes_print_templates()`wp-admin/includes/theme.php` |

Prints JS templates for the theme-browsing UI in the Customizer.

|
| wp_ajax_update_plugin()`wp-admin/includes/ajax-actions.php` |

Handles updating a plugin via AJAX.

|
| wp_media_attach_action()`wp-admin/includes/media.php` |

Encapsulates the logic for Attach/Detach actions.

|
| wp_edit_attachments_query_vars()`wp-admin/includes/post.php` |

Returns the query variables for the current attachments request.

|
| wp_ajax_destroy_sessions()`wp-admin/includes/ajax-actions.php` |

Handles destroying multiple open sessions for a user via AJAX.

|
| Custom_Background::ajax_background_add()`wp-admin/includes/class-custom-background.php` |

Handles Ajax request for adding custom background context to an attachment.

|
| WP_Customize_Panel::check_capabilities()`wp-includes/class-wp-customize-panel.php` |

Checks required user capabilities and whether the theme has the feature support required by the panel.

|
| wp_ajax_parse_embed()`wp-admin/includes/ajax-actions.php` |

Applies Ajax handlers to a string.

|
| wp_ajax_parse_media_shortcode()`wp-admin/includes/ajax-actions.php` |  |
| wp_ajax_set_attachment_thumbnail()`wp-admin/includes/ajax-actions.php` |

Handles setting the featured image for an attachment via AJAX.

|
| _wp_handle_upload()`wp-admin/includes/file.php` |

Handles PHP uploads in WordPress.

|
| WP_MS_Users_List_Table::ajax_user_can()`wp-admin/includes/class-wp-ms-users-list-table.php` |  |
| WP_MS_Users_List_Table::get_bulk_actions()`wp-admin/includes/class-wp-ms-users-list-table.php` |  |
| wp_prepare_themes_for_js()`wp-admin/includes/theme.php` |

Prepares themes for JavaScript.

|
| get_theme_update_available()`wp-admin/includes/theme.php` |

Retrieves the update link if there is a theme update available.

|
| get_theme_feature_list()`wp-admin/includes/theme.php` |

Retrieves list of WordPress theme features (aka theme tags).

|
| WP_Plugins_List_Table::get_bulk_actions()`wp-admin/includes/class-wp-plugins-list-table.php` |

Gets the available bulk actions for the plugins list table.

|
| WP_Plugins_List_Table::single_row()`wp-admin/includes/class-wp-plugins-list-table.php` |

Generates the markup for a single plugin row.

|
| WP_Plugins_List_Table::__construct()`wp-admin/includes/class-wp-plugins-list-table.php` |

Constructor.

|
| WP_Plugins_List_Table::ajax_user_can()`wp-admin/includes/class-wp-plugins-list-table.php` |

Checks whether the current user can activate plugins for this screen.

|
| WP_Plugins_List_Table::prepare_items()`wp-admin/includes/class-wp-plugins-list-table.php` |

Prepares the list of items for displaying.

|
| WP_Plugins_List_Table::no_items()`wp-admin/includes/class-wp-plugins-list-table.php` |

Message to be displayed when there are no items.

|
| WP_Links_List_Table::ajax_user_can()`wp-admin/includes/class-wp-links-list-table.php` |  |
| Theme_Upgrader_Skin::after()`wp-admin/includes/class-theme-upgrader-skin.php` |

Performs an action following a single theme update.

|
| Bulk_Theme_Upgrader_Skin::bulk_footer()`wp-admin/includes/class-bulk-theme-upgrader-skin.php` |

Displays the footer following the bulk update process.

|
| Plugin_Installer_Skin::after()`wp-admin/includes/class-plugin-installer-skin.php` |

Performs an action following a plugin install.

|
| Theme_Installer_Skin::after()`wp-admin/includes/class-theme-installer-skin.php` |

Performs an action following a single theme install.

|
| Bulk_Plugin_Upgrader_Skin::bulk_footer()`wp-admin/includes/class-bulk-plugin-upgrader-skin.php` |

Displays the footer following the bulk update process.

|
| Plugin_Upgrader_Skin::after()`wp-admin/includes/class-plugin-upgrader-skin.php` |

Performs an action following a single plugin update.

|
| WP_List_Table::comments_bubble()`wp-admin/includes/class-wp-list-table.php` |

Displays a comment count bubble.

|
| check_import_new_users()`wp-admin/includes/ms.php` |

Checks if the current user has permissions to import new users.

|
| site_admin_notice()`wp-admin/includes/ms.php` |

Displays an admin notice to upgrade all sites after a core upgrade.

|
| WP_MS_Themes_List_Table::get_bulk_actions()`wp-admin/includes/class-wp-ms-themes-list-table.php` |

Gets the list of bulk actions for the list table.

|
| WP_MS_Themes_List_Table::__construct()`wp-admin/includes/class-wp-ms-themes-list-table.php` |

Constructor.

|
| WP_MS_Themes_List_Table::ajax_user_can()`wp-admin/includes/class-wp-ms-themes-list-table.php` |

Checks if the current user has permissions to perform AJAX actions.

|
| WP_MS_Themes_List_Table::prepare_items()`wp-admin/includes/class-wp-ms-themes-list-table.php` |

Prepares the themes list for display.

|
| wp_check_locked_posts()`wp-admin/includes/misc.php` |

Checks lock status for posts displayed on the Posts screen.

|
| wp_refresh_post_lock()`wp-admin/includes/misc.php` |

Checks lock status on the New/Edit Post screen and refresh the lock.

|
| wp_refresh_post_nonces()`wp-admin/includes/misc.php` |

Checks nonce expiration on the New/Edit Post screen and refresh if needed.

|
| WP_Theme_Install_List_Table::ajax_user_can()`wp-admin/includes/class-wp-theme-install-list-table.php` |  |
| maintenance_nag()`wp-admin/includes/update.php` |

Displays maintenance nag HTML message.

|
| core_update_footer()`wp-admin/includes/update.php` |

Returns core update footer message.

|
| update_nag()`wp-admin/includes/update.php` |

Returns core update notification message.

|
| update_right_now_message()`wp-admin/includes/update.php` |

Displays WordPress version and active theme in the ‘At a Glance’ dashboard widget.

|
| wp_plugin_update_rows()`wp-admin/includes/update.php` |

Adds a callback to display update information for plugins with updates available.

|
| wp_plugin_update_row()`wp-admin/includes/update.php` |

Displays update information for a plugin.

|
| wp_theme_update_rows()`wp-admin/includes/update.php` |

Adds a callback to display update information for themes with updates available.

|
| wp_theme_update_row()`wp-admin/includes/update.php` |

Displays update information for a theme.

|
| wp_welcome_panel()`wp-admin/includes/dashboard.php` |

Displays a welcome panel to introduce users to WordPress.

|
| install_plugin_install_status()`wp-admin/includes/plugin-install.php` |

Determines the status we can perform on a plugin.

|
| install_plugin_information()`wp-admin/includes/plugin-install.php` |

Displays plugin information in dialog box form.

|
| wp_dashboard_recent_posts()`wp-admin/includes/dashboard.php` |

Generates Publishing Soon and Recently Published sections.

|
| wp_dashboard_recent_comments()`wp-admin/includes/dashboard.php` |

Show Comments section.

|
| wp_dashboard_quota()`wp-admin/includes/dashboard.php` |

Displays file upload quota on dashboard.

|
| wp_add_dashboard_widget()`wp-admin/includes/dashboard.php` |

Adds a new dashboard widget.

|
| wp_dashboard_right_now()`wp-admin/includes/dashboard.php` |

Dashboard widget that displays some basic stats about the site.

|
| wp_network_dashboard_right_now()`wp-admin/includes/dashboard.php` |  |
| wp_dashboard_quick_press()`wp-admin/includes/dashboard.php` |

Displays the Quick Draft widget.

|
| _wp_dashboard_recent_comments_row()`wp-admin/includes/dashboard.php` |

Outputs a row for the Recent Comments widget.

|
| wp_dashboard_setup()`wp-admin/includes/dashboard.php` |

Registers dashboard widgets.

|
| user_can_access_admin_page()`wp-admin/includes/plugin.php` |

Determines whether the current user can access the current admin page.

|
| add_menu_page()`wp-admin/includes/plugin.php` |

Adds a top-level menu page.

|
| add_submenu_page()`wp-admin/includes/plugin.php` |

Adds a submenu page.

|
| add_users_page()`wp-admin/includes/plugin.php` |

Adds a submenu page to the Users/Profile main menu.

|
| validate_active_plugins()`wp-admin/includes/plugin.php` |

Validates active plugins.

|
| WP_Plugin_Install_List_Table::display_rows()`wp-admin/includes/class-wp-plugin-install-list-table.php` |

Generates the list table rows.

|
| edit_user()`wp-admin/includes/user.php` |

Edit user settings based on contents of $_POST

|
| WP_Plugin_Install_List_Table::ajax_user_can()`wp-admin/includes/class-wp-plugin-install-list-table.php` |  |
| WP_Plugin_Install_List_Table::prepare_items()`wp-admin/includes/class-wp-plugin-install-list-table.php` |  |
| WP_Internal_Pointers::enqueue_scripts()`wp-admin/includes/class-wp-internal-pointers.php` |

Initializes the new feature pointers.

|
| get_inline_data()`wp-admin/includes/template.php` |

Adds hidden fields with the data for use in the inline editor for posts and pages.

|
| wp_comment_reply()`wp-admin/includes/template.php` |

Outputs the in-line comment reply-to form in the Comments list table.

|
| meta_form()`wp-admin/includes/template.php` |

Prints the form in the Custom Fields meta box.

|
| WP_Themes_List_Table::ajax_user_can()`wp-admin/includes/class-wp-themes-list-table.php` |  |
| WP_Themes_List_Table::no_items()`wp-admin/includes/class-wp-themes-list-table.php` |  |
| WP_Themes_List_Table::display_rows()`wp-admin/includes/class-wp-themes-list-table.php` |

Generates the list table rows.

|
| wp_terms_checklist()`wp-admin/includes/template.php` |

Outputs an unordered list of checkbox input elements labelled with term names.

|
| wp_popular_terms_checklist()`wp-admin/includes/template.php` |

Retrieves a list of the most popular terms from the specified taxonomy.

|
| WP_MS_Sites_List_Table::ajax_user_can()`wp-admin/includes/class-wp-ms-sites-list-table.php` |

Checks if the current user has permissions to manage sites.

|
| WP_MS_Sites_List_Table::get_bulk_actions()`wp-admin/includes/class-wp-ms-sites-list-table.php` |

Gets an associative array of bulk actions for this table.

|
| WP_Users_List_Table::single_row()`wp-admin/includes/class-wp-users-list-table.php` |

Generates HTML for a single row on the users.php admin panel.

|
| WP_Users_List_Table::ajax_user_can()`wp-admin/includes/class-wp-users-list-table.php` |

Checks the current user’s permissions.

|
| WP_Users_List_Table::get_bulk_actions()`wp-admin/includes/class-wp-users-list-table.php` |

Retrieves an associative array of bulk actions available on this table.

|
| WP_Users_List_Table::extra_tablenav()`wp-admin/includes/class-wp-users-list-table.php` |

Outputs the controls to allow user roles to be changed in bulk.

|
| media_upload_max_image_resize()`wp-admin/includes/media.php` |

Displays the checkbox to scale images.

|
| get_media_item()`wp-admin/includes/media.php` |

Retrieves HTML form for modifying the image attachment.

|
| get_compat_media_markup()`wp-admin/includes/media.php` |

Retrieves the media markup for an attachment.

|
| media_upload_form_handler()`wp-admin/includes/media.php` |

Handles form submissions for the legacy media uploader.

|
| get_sample_permalink_html()`wp-admin/includes/post.php` |

Returns the HTML of the sample permalink slug editor.

|
| post_preview()`wp-admin/includes/post.php` |

Saves a draft or manually autosaves for the purpose of showing a post preview.

|
| wp_autosave()`wp-admin/includes/post.php` |

Saves a post submitted with XHR.

|
| wp_write_post()`wp-admin/includes/post.php` |

Creates a new post from the “Write Post” form using `$_POST` information.

|
| add_meta()`wp-admin/includes/post.php` |

Adds post meta data defined in the `$_POST` superglobal for a post with given ID.

|
| wp_ajax_save_attachment_order()`wp-admin/includes/ajax-actions.php` |

Handles saving the attachment order via AJAX.

|
| wp_ajax_send_attachment_to_editor()`wp-admin/includes/ajax-actions.php` |

Handles sending an attachment to the editor via AJAX.

|
| wp_ajax_get_revision_diffs()`wp-admin/includes/ajax-actions.php` |

Handles getting revision diffs via AJAX.

|
| wp_ajax_query_themes()`wp-admin/includes/ajax-actions.php` |

Handles getting themes from themes_api() via AJAX.

|
| _wp_translate_postdata()`wp-admin/includes/post.php` |

Renames `$_POST` data from form names to DB post columns.

|
| edit_post()`wp-admin/includes/post.php` |

Updates an existing post with values provided in `$_POST`.

|
| bulk_edit_posts()`wp-admin/includes/post.php` |

Processes the post data for the bulk editing of posts.

|
| wp_ajax_save_widget()`wp-admin/includes/ajax-actions.php` |

Handles saving a widget via AJAX.

|
| wp_ajax_upload_attachment()`wp-admin/includes/ajax-actions.php` |

Ha
