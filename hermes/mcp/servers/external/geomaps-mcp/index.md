---
title: "GeoMaps MCP - CRM Records on a Map"
description: "OAuth remote MCP that plots CRM and spreadsheet records on a map: nearby search, drive-time areas, 100-stop routes and territory design."
category: "Business Operations"
stars: "n/a (hosted remote Streamable HTTP; OAuth 2.1, account required)"
added: 2026-12-27
source: "chatmcp/mcpso issue #10834 (2026-12-27T11:33:59Z); POST initialize and the OAuth discovery documents read on 2026-12-27 between 17:03Z and 17:12Z; https://geomaps.co/mcp, https://geomaps.co/pricing and https://geomaps.co read the same hour; official registry record co.geomaps/geomaps 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, crm, mapping, field-sales, territory, route, oauth]
last_updated: "2026-12-27"
---

# GeoMaps MCP

**A CRM and a spreadsheet on a map, driven from the chat: which customers sit within 25 miles of downtown Dallas, how many leads per status and their deal value, the fastest-order route through tomorrow's open leads, and a 30-minute drive-time ring around a warehouse with the customers counted inside it. GeoMaps is the catalog's first territory-design and route-planning map server.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://api.geomaps.co/mcp
serverInfo:    not read (initialize answers 401 before a token)
Auth:          OAuth 2.1, PKCE S256 only, dynamic client registration, scopes read and write
Registry:      co.geomaps/geomaps 1.0.0
Vendor page:   https://geomaps.co/mcp
Pricing:       14-day free trial (1,000 locations, no card); Pro $20/mo yearly or $25/mo monthly; Enterprise $79/mo yearly or $99/mo monthly
Filed:         chatmcp/mcpso #10834, 2026-12-27T11:33:59Z
```

## The handshake, measured

A keyless `POST initialize` to `https://api.geomaps.co/mcp` answered **401** with a `WWW-Authenticate` header naming the protected-resource document:

`Bearer resource_metadata="https://api.geomaps.co/.well-known/oauth-protected-resource/mcp", scope="read write"`

The JSON-RPC body was `{"jsonrpc":"2.0","id":null,"error":{"code":-32001,"message":"Connect GeoMaps first."}}`. The same 401 carried `ratelimit: limit=120, remaining=118, reset=5` (120 requests a minute).

- The protected-resource document answered **200** at both the bare route and the `/mcp`-suffixed route: `resource` `https://api.geomaps.co/mcp`, `authorization_servers` `["https://api.geomaps.co"]`, `scopes_supported` `["read","write"]`, `bearer_methods_supported` `["header"]`, `resource_name` **GeoMaps**, `resource_documentation` `https://geomaps.co/help`.
- The authorization-server document answered **200** on the API host: issuer `https://api.geomaps.co`, authorization at `/oauth/authorize`, token at `/oauth/token`, registration at `/oauth/register`, revocation at `/oauth/revoke`; `response_types_supported` `["code"]`, `grant_types_supported` `["authorization_code","refresh_token"]`, `code_challenge_methods_supported` `["S256"]`, `token_endpoint_auth_methods_supported` `["none"]`, `scopes_supported` `["read","write"]`, `client_id_metadata_document_supported` true and `authorization_response_iss_parameter_supported` true.
- The product host answered **404** for `/.well-known/oauth-protected-resource`, so the discovery documents live on `api.geomaps.co` only. No server card: `/.well-known/mcp/server-card.json` answered **404** at the API host and the product host.

**Documented tier, no account created.** The tool list sits behind the same 401, so no tool was enumerated and no `tools/call` was driven this pass.

## What the vendor documentation says it does

The MCP page (`geomaps.co/mcp`) gives the address, four worked example prompts and per-client setup for Claude, Claude Code, ChatGPT and VS Code. Its example prompts:

- "Which of my customers are within 25 miles of downtown Dallas? Start with the closest."
- "How many leads do I have per status, and what is their total deal value?"
- "Plan a route for tomorrow through my open leads in Austin. Start and end at 500 W 2nd St and use the fastest order."
- "Draw a 30-minute drive-time area around our Denver warehouse and count the customers inside it."

The feature list on the vendor site covers: map your data with two-way CRM sync, nearby locations, find prospects, field-sales route optimization (best order for up to **100 stops**), heatmaps, clusters, grid and hexagons, demographics (income, population, homes), dashboard widgets, territories and areas (draw territories, ZIP and county boundaries, auto-create and balance territories by count, revenue or population), drive-time areas and radius rings, a store locator, share and team controls, and GIS layers (SHP, GeoJSON, KML, GPX, ArcGIS, WMS and tile layers). CRM integrations named on the site include HubSpot, Pipedrive, Zoho CRM, Dynamics 365 and Attio.

## Pricing

The pricing page states a **14-day free trial** covering up to **1,000 locations**, no credit card. After that, **Pro** at **$20/mo billed yearly** or **$25/mo monthly** (10,000 locations, 1 user, up to 100 stops per route) and **Enterprise** at **$79/mo billed yearly** or **$99/mo monthly** (100,000 locations, 10 users included). Add-ons: extra user $10/mo ($8 yearly), extra 10,000 locations $10/mo ($8 yearly). The page says there is no free plan; the workspace pauses when a trial ends and data is kept 60 days. Free, no-sign-up tools offered on the site are batch geocoder, file converters, radius, drive-time and territory maps, and Excel-to-map.

## Why this earns its place

The catalog carried [Crisphive MCP - Field Service Dispatch and Scheduling](/hermes/mcp/servers/external/crisphive-mcp/) for dispatch and scheduling, [Carrier Ledger MCP - FMCSA Checks Before Booking](/hermes/mcp/servers/external/carrier-ledger-mcp/) for carrier vetting, [Gaja Map MCP - Korean Places, Addresses and Transit Without a Key](/hermes/mcp/servers/external/gajamap-mcp/) for Korean places and transit, and [AgenticGeoMate MCP - Australian Geoscience Data for Agents](/hermes/mcp/servers/external/agenticgeomate-mcp/) for geoscience layers, but no owner for the territory-design and drive-time surface a field-sales or distribution operator asks: where are my records, how many sit in a 30-minute ring, and what is the best order for a 100-stop day. GeoMaps is the first such entry.

## Recorded limits and caveats

- **Discovery lives on the API host only.** The product host answered 404 on the protected-resource route, and no server-card document exists on either host.
- **The tool list is not readable keylessly.** `initialize` and everything behind it answer 401 with a pointer; tool names were not enumerated and no tool call was measured.
- **Vendor claims are not measured.** Two-way CRM sync, the integration count and the 100-stop route cap are statements on the vendor site, read on 2026-12-27 and not driven without an account.
- **No free plan.** The trial is 14 days and the workspace pauses after it until a plan is chosen.
- **The rate-limit hint was observed on the 401**: `limit=120` per 60 seconds.

## FAQ

### Do I need an account?

Yes. GeoMaps requires an account; the OAuth flow has dynamic client registration and PKCE S256 only, with `read` and `write` as the two scopes in the protected-resource document.

### Where are the OAuth endpoints?

On the API host: protected resource at `https://api.geomaps.co/.well-known/oauth-protected-resource/mcp`, authorization server metadata at `https://api.geomaps.co/.well-known/oauth-authorization-server`, authorization `/oauth/authorize`, token `/oauth/token`, registration `/oauth/register`, revocation `/oauth/revoke`.

### Can an agent read the tool list without an account?

No. The keyless `initialize` answers **401** with the resource-metadata pointer and the JSON-RPC message "Connect GeoMaps first."; no server card was found on either host to read the tools from.

### What does it cost?

A 14-day free trial up to 1,000 locations with no card, then Pro at $20/mo billed yearly ($25 monthly) and Enterprise at $79/mo billed yearly ($99 monthly). No free plan.

## Related guides

- [Crisphive MCP - Field Service Dispatch and Scheduling](/hermes/mcp/servers/external/crisphive-mcp/)
- [Carrier Ledger MCP - FMCSA Checks Before Booking](/hermes/mcp/servers/external/carrier-ledger-mcp/)
- [Gaja Map MCP - Korean Places, Addresses and Transit](/hermes/mcp/servers/external/gajamap-mcp/)
- [AgenticGeoMate MCP - Australian Geoscience Data for Agents](/hermes/mcp/servers/external/agenticgeomate-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
