---
title: "Play Digital Signage MCP - Screens, Playlists and Publishing"
description: "Remote MCP that reads every screen, builds playlists and schedules, and publishes to real screens only after a preview and your yes."
category: "Business Operations"
stars: "n/a (hosted vendor endpoint; OAuth, Play account, every plan)"
added: 2026-12-06
source: "the mcp.so /feed card created 2026-12-06T07:35:57Z and its detail page read at 03:14 MST; https://playsignage.com/support/ai-connectors read the same hour (what the connector can do, the four consent switches, the role boundary); POST initialize on https://mcp.playsignage.com answering 401 with a resource_metadata challenge naming four scopes; the protected-resource document and the authorization-server document on login.playsignage.com read at 200"
relevance: "★★"
tags: [mcp, discovery, sweep, night, digital-signage, screens, playlists, scheduling, publishing, oauth, pkce, remote-mcp, retail, facilities]
last_updated: "2026-12-06"
---

# Play Digital Signage

**The first digital-signage surface in this catalog, and the first entry whose subject is a physical screen rather than a database. A shop, a canteen or an office lobby runs its signage on Play; the connector puts the whole portal in reach of an assistant - which screens are offline and since when, a screenshot of what one is showing now, a playlist built and scheduled, a menu published to a group - with the screen touched only after a preview and an explicit yes.**

That is operator work that normally happens in a browser tab on a Tuesday morning: swap the lunch menu, schedule the Christmas playlist, find out why the reception screen is black. Play exposes it over OAuth, scoped so the read, the draft and the publish can be granted separately, and bounded by the role the signed-in person already holds in the team.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.playsignage.com
Auth:          OAuth 2.1, authorization code with PKCE S256, dynamic registration,
               public client (token_endpoint_auth_methods: ["none"])
Issuer:        https://login.playsignage.com
Scopes:        mcp:read, mcp:write, mcp:publish, mcp:billing (plus offline_access)
Account:       a Play account; the connector works on every plan
```

## The handshake, measured

`POST https://mcp.playsignage.com` with a JSON-RPC `initialize` and no credential answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.playsignage.com/.well-known/oauth-protected-resource"` and, separately on the challenge, `scope="mcp:read mcp:write mcp:publish mcp:billing"`. The body is `{"error":"unauthorized"}`.

The protected-resource document at `/.well-known/oauth-protected-resource` answered **200** and named the resource `https://mcp.playsignage.com`, one authorization server (`https://login.playsignage.com`), the four scopes, `bearer_methods_supported: ["header"]`, the resource name `Play Digital Signage` and its documentation URL. The authorization-server document at `https://login.playsignage.com/.well-known/oauth-authorization-server` answered **200** with `authorization_code` and `refresh_token` grants, PKCE `S256` only, a dynamic `registration_endpoint`, `token_endpoint_auth_methods_supported: ["none"]` (a public client, no secret) and the four scopes plus `offline_access`. A client can build the whole flow from those two documents; the signature on the refusal names them before any tool appears.

The scope split is the interesting part of this design: `mcp:read`, `mcp:write` and `mcp:publish` are separate grants, so an assistant can be allowed to draft a playlist without being allowed to put it on a screen.

## What the connector can do

The vendor's support page is the capability reference, not a tool schema - the mcp.so listing publishes none and the endpoint will not enumerate tools without a token, so this is the publisher's list rather than a measured `tools/list`.

| Area | What is available |
|---|---|
| See screens | every screen and whether it is online; a screenshot of what a screen shows now, one screen or up to 10 in a group; a screen's player log; its name, location and notes |
| Control screens | move a screen to another group or to Standby, change its tags and settings, and send a command: reboot, restart the app, clear the cache, download the content again, check for an update, turn the display on or off |
| Add and remove | pair a new screen with the 6-character code it shows, or remove one from the team |
| Groups and schedules | make and change groups, and plan which playlist plays when, on which days and between which dates |
| Library | find, upload, rename, move and delete files and folders; use Google Drive; an upload opens a box in the chat |
| Playlists | make, change, copy and share playlists, and change their settings |
| Slides | make slides from files or templates, and change text, pictures, shapes, QR codes and apps on a slide |
| Apps | add and configure apps on a slide: weather, clock, RSS, a website and the rest of Play's app catalogue |
| Publish | send changes to screens or to a group |
| Team, tags, alerts, billing | make, change and delete tags and switch one on so its playlist takes over its screens; read the team and alerts; billing and plan changes open Play's own checkout |

## The consent model, which is the part to read

After the sign-in, Play shows four switches, all ticked by default, and the operator unticks what the assistant may not do:

- **See screens, content and account** - most of what the app does needs this.
- **Create and edit drafts (not live on running screens)** - playlists, slides, files, schedules and settings.
- **Publish content to screens** - change what the screens show.
- **See billing and start plan changes on Play's checkout page** - for the team's owner.

Whatever is ticked, the connector can only do what the person's role in the team already allows. One connection works on one team; a second team means connecting again and choosing it. The connection keeps the sign-in for up to **90 days** unless that switch is turned off. An app Play has verified is labelled **Verified app**; any other app is labelled **not verified**, which is the right signal to stop at unless you added it yourself.

The publish path is gated in the product rather than in a prompt: the vendor states that it **shows a preview before it publishes or deletes anything** and that the operator confirms. The distinction between `mcp:write` and `mcp:publish` in the OAuth grant is the same boundary at the transport layer.

## Limits recorded

- **Nothing was authenticated and nothing was driven.** A Play account and a browser sign-in sit outside a sweep's authority, so the capability table is the vendor's support page, labelled as declared rather than measured.
- **The tool list is not published.** The mcp.so listing carries an empty `tools` array and the endpoint refuses enumeration without a token, so no `tools/list` and no parameter schemas are claimed here.
- **No price was published for the connector** beyond "it works on every plan", which is the vendor's statement; the Play subscription itself is priced on Play's own plans page and was not read this pass.
- **The subject is a screen, not a dataset.** Nothing here joins to a CRM, an accounting system or a warehouse. The value is that the signage stops being a separate portal someone has to remember to open.
- **A role still decides.** Granting the publish scope does not grant a role: an assistant acting for a viewer cannot publish, and the failure is the product's own permission model rather than a bug in the connector.

## Connect it

```
claude mcp add --transport http play-digital-signage https://mcp.playsignage.com
```

```json
{
  "mcpServers": {
    "play-digital-signage": {
      "type": "http",
      "url": "https://mcp.playsignage.com"
    }
  }
}
```

In Claude: Settings, Connectors, Add custom connector, paste the address, Connect, sign in as in the Play portal and Allow. In Cursor the same address goes into Settings, MCP; in any other client that accepts a custom MCP server, add the address with OAuth chosen and any key field left empty.

**See also:** [Screenpipe MCP](/hermes/mcp/servers/external/screenpipe-mcp/), [PhoneScreen MCP](/hermes/mcp/servers/external/phonescreen-mcp/)
