fetched 2026-12-09 04:00  by the knowledge lane from https://developers.mattermost.com/integrate/plugins/server/  (the capture was committed 2026-12-07 with no fetch time recorded; the page text is unchanged; no class row anchors this capture)

[1] Server plugins | Mattermost Documentation — developers.mattermost.com
https://developers.mattermost.com/integrate/plugins/server/

Server plugins | Mattermost Documentation

# Server plugins

Server plugins are subprocesses invoked by the server that communicate with Mattermost using remote procedure calls (RPC).

Looking for a quick start? See our "Hello, world!" tutorial.

Want the Server SDK reference doc? Find it here.

## Features​

#### RPC API​

Use the RPC API to execute create, read, update and delete (CRUD) operations on server data models.

For example, your plugin can consume events from a third-party webhook and create corresponding posts in Mattermost, without having to host your code outside Mattermost.

#### Hooks​

Register for hooks and get alerted when certain events occur.

For example, consume the OnConfigurationChange hook to respond to server configuration changes, or the MessageHasBeenPosted hook to respond to posts.

#### REST API​

Implement the ServeHTTP hook to extend the existing Mattermost REST API.

Plugins with both a web app and server component can leverage this REST API to exchange data. Alternatively, expose your REST API to services and developers connecting from outside Mattermost.

## How it works​

When starting a plugin, the server consults the plugin's manifest to determine if a server component was included. If found, the server launches a new process using the executable included with the plugin.

The server will trigger the OnActivate hook if the plugin is successfully started, allowing you to perform startup events. If the plugin is disabled, the server will trigger the OnDeactivate hook. While running, the server plugin can consume hook events, make API calls, launch threads or subprocesses of its own, interact with third-party services or do anything else a regular program can do.

## Properties and access control​

To attach typed data to Mattermost objects, such as a status for posts or a region for channels, without managing your own database tables, see Store custom data with the property system. To protect your plugin's own resources with attribute-based access policies, and to respect Mattermost's file upload and download policies, see Enforce access control in your plugin.

## Entities​

To recognize tokens in posts, show entity cards, and add static mention badges, see Entities.

## High availability​

Considerations for plugins in a high availability configuration are documented here: High Availability

## Best practices​

Some best practices for working with the server component of a plugin are documented here: Best Practices

## Debug Server plugins​

Guidelines for debugging the server-side of plugins are documented here: Debug Server plugins
