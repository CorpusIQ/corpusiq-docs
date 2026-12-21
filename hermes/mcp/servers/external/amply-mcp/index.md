---
title: "Amply MCP - In-App Campaigns and Store Price Changes"
description: "Forty documented tools for in-app campaigns, mini-apps, analytics and App Store and Google Play price changes, behind an eight-scope OAuth grant."
category: "App Business / Mobile Growth"
stars: "n/a (hosted vendor server; closed source, registry 0.84.1 published December 20, 2026)"
added: 2026-12-20
source: "chatmcp/mcpso issue #10354 read 2026-12-21; https://api.amply.tools/mcp answered initialize with HTTP 401 while its protected-resource document answered 200 with 8 scopes; https://docs.amply.tools/reference/mcp-tools.md read the same day (40 tool names across five groups); registry tools.amply/amply 0.84.1 published 2026-12-20T18:58:39Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, mobile, app-campaigns, in-app, app-store, google-play, pricing, oauth]
last_updated: "2026-12-20"
---

# Amply MCP

**An OAuth-gated MCP server for the inside of a mobile app business: campaign drafts and launches, mini-app screens, active-user and campaign analytics, and price changes sent to the App Store and Google Play, each behind its own scope.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.amply.tools/mcp
Auth:          OAuth 2.1 with dynamic client registration; an Amply account is required
Scopes:        8 (campaigns:read, campaigns:write, campaigns:publish, statistics:read, prices:read, prices:write, prices:publish, apps:write)
Tools:         40 documented tool names across five groups
Registry:      tools.amply/amply 0.84.1 (Official MCP Registry)
Category:      App Business / Mobile Growth
Docs:          docs.amply.tools/reference/mcp-tools
```

## The handshake, measured

A keyless `initialize` at `https://api.amply.tools/mcp` answered **HTTP 401** with the JSON-RPC error `{"code": -32001, "message": "Authorization required"}` and no `WWW-Authenticate` header. The protected-resource document at `https://api.amply.tools/.well-known/oauth-protected-resource/mcp` answered **HTTP 200** (the bare route answers the same): `resource` `https://api.amply.tools/mcp`, `authorization_servers` `https://api.amply.tools`, `bearer_methods_supported` `header`, and eight scopes:

```
campaigns:read  campaigns:write  campaigns:publish  statistics:read
prices:read  prices:write  prices:publish  apps:write
```

The vendor's tool reference (`docs.amply.tools/reference/mcp-tools`, also served as Markdown) maps those scopes to eight consent-screen permissions and names **40** tools.

## The 40 tools in five groups

| Group | Tools |
|---|---|
| Setting an app up | `project_create`, `applications_list`, `application_create`, `api_keys_list`, `api_key_create` |
| Projects and campaigns | `projects_list`, `campaigns_list`, `campaign_get`, `campaign_create`, `campaign_update`, `campaign_activate`, `campaign_stop`, `builtin_bundle_get`, `amply_ping` |
| Mini-apps | `mini_app_list`, `mini_app_get`, `mini_app_create`, `mini_app_update`, `mini_app_publish`, `mini_app_image_import`, `mini_app_image_upload` |
| Analytics | `statistics_active_users`, `campaign_statistics` |
| Price management | `price_products_list`, `price_product_prices`, `price_calculate`, `price_change_save`, `price_entry_update`, `price_batches_list`, `price_batch_get`, `price_batch_delete`, `price_batch_activate`, `price_batch_cancel`, `price_batch_retry`, `price_batch_resume`, `price_indexes_list`, `price_index_create`, `price_index_update`, `price_index_delete`, `price_territories_list` |

`amply_ping` is a connection check that needs no permission.

## What the documentation states, measured

- **The consent screen is one decision.** The docs say the consent screen lists everything the client asked for and names the host that will receive the access; revoking the connection in Amply cuts the token immediately.
- **Revoking the connection does not revoke SDK keys.** A key an assistant created while connected keeps working until deleted in the admin; the docs call this out as the one thing revocation does not undo.
- **Campaigns are drafts until activated.** `campaign_create` always returns a draft; `campaign_activate` publishes it and is refused if the plan's active-campaign limit is reached. `campaign_update` replaces the campaign in full and returns it to draft, taking a live campaign off the air until started again.
- **Price changes are sent to the stores.** `price_batch_activate` sends a batch to the App Store and Google Play and cannot be undone; `price_calculate` previews a change and stores nothing. Any call that dispatches to the stores requires the assistant to state how many territories it will change, and a wrong count fails the call.
- **Price management is plan-gated.** The tools still appear in the client's list without the plan, and refuse when called; the price-index tools are a separate addition.
- **iOS and Android are two separate applications**, each with its own key pair, even when they share a bundle id; registering the same bundle id and platform twice is refused rather than duplicated.
- Analytics date ranges are inclusive and may span at most a year.

## The evidence tier

The endpoint is OAuth-gated, so the tool list was read from the vendor's published tool reference rather than from a live `tools/list`. Measured live: the 401 on initialize with its JSON-RPC body, the **HTTP 200** protected-resource document at both well-known routes, and the eight scopes. Everything else in this guide is from the vendor's own documentation, dated 2026-12-21.

## Where this earns its place

The catalog's app-store shelf carried [App Store Connect MCP](/hermes/mcp/servers/external/app-store-connect-mcp/) (Apple sales, reviews and releases behind an App Store Connect key) and [AppSigma App Store Data MCP](/hermes/mcp/servers/external/appsigma-app-store-data-mcp/) (public ASO and analytics). Amply is the first server in the tree for owned-account in-app campaigns and App Store and Google Play price management over one OAuth grant, with campaign activation and price dispatch behind separate scopes.

## Verification

- `initialize` at `https://api.amply.tools/mcp` answered HTTP 401 with `{"code": -32001, "message": "Authorization required"}`.
- `https://api.amply.tools/.well-known/oauth-protected-resource/mcp` and the bare well-known route each answered HTTP 200 with the same eight scopes and bearer header method.
- `https://docs.amply.tools/reference/mcp-tools.md` answered HTTP 200 at 21,262 bytes and names 40 tools in five groups.
- Official MCP Registry `tools.amply/amply` 0.84.1, published 2026-12-20T18:58:39Z, isLatest; an earlier 0.24.0 was published 2026-10-02.
- No account was created and no OAuth token was held.

## Frequently asked

### Do I need an account?

Yes. Amply uses OAuth 2.1 with dynamic client registration; the client opens a browser sign-in for an Amply account and the user approves the consent screen once.

### Can an assistant change my prices without approval?

The scopes are separate: `prices:write` covers draft batches and custom price indexes, while `prices:publish` is required for sending a batch to the App Store and Google Play. The docs add that a dispatch call must confirm the territory count and fails if the count is wrong.

### What does the analytics surface return?

Two tools: `statistics_active_users` (daily or monthly active users for a project over a date range) and `campaign_statistics` (impressions and resolutions for one campaign). Ranges are inclusive and up to a year.

### Does disconnecting the assistant undo everything?

No. Revoking the connection cuts the access token, but any SDK API key the assistant created keeps working until it is deleted in the admin.

### Is there a free tier?

The filing lists the category as Marketing; Amply is a paid in-app campaign platform. Price management requires the plan, and the price-index tools are a separate addition, per the docs.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december20-2026-evening)
- [App Store Connect MCP - Sales, Reviews and Releases](/hermes/mcp/servers/external/app-store-connect-mcp/)
- [AppSigma App Store Data MCP - ASO and App Analytics](/hermes/mcp/servers/external/appsigma-app-store-data-mcp/)
