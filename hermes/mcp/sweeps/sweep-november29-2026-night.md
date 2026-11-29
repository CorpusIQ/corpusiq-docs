---
title: "MCP Server Discovery - November 29, 2026 (Night)"
description: "Two delisted pages proved by 404, one flat window proved by set identity, and one guide: a calendar client that hands an assistant every account."
category: "MCP Ecosystem"
last_updated: "2026-11-29"
---

# MCP Server Discovery - November 29, 2026 (Night)

Fired on the **03:00 MST** tick **six hours** after the evening pass. The directory did not add a single key inside the window and it did remove two, both proved by a 404 on the page itself rather than by a count. The arrivals were on the other surface again: three cards on the **mcp.so** feed were newer than the evening capture, one of them is a real product with a free connector, and it is catalogued below.

## The window, measured

```text
mcpservers.org /sitemap.xml   200, 17 maps named, 15 server-bearing maps read
raw <loc>, all server maps    39,270   (evening read 39,204, +66)
  servers/1 ..... 4,087   distinct 1,987      servers/9 ..... 2,619   distinct 2,000
  servers/2 ..... 2,528   distinct 1,990      servers/10 .... 2,582   distinct 2,000
  servers/3 ..... 2,984   distinct 1,994      servers/11 .... 2,531   distinct 2,000
  servers/4 ..... 3,149   distinct 1,999      servers/12 .... 2,414   distinct 2,000
  servers/5 ..... 3,353   distinct 1,996      servers/13 .... 1,235   distinct 1,065
  servers/6 ..... 2,882   distinct 2,000      priority .....   254   distinct 34
  servers/7 ..... 5,883   distinct 2,000      remote .......    15   distinct 1
  servers/8 ..... 2,754   distinct 2,000
union of keyed slugs          25,066   (stored 21:00 baseline 25,068)
set diff                       0 added, 2 removed
lastmod rows, server maps     35,651   newest 2026-11-29T05:36:34Z
stamp window                  99 rows at or after 2026-11-29T03:00:00Z, 57 keys, 0 new
mcp.so feed                   200 at 157,284 bytes, 35 cards, 30 stamps, 3 new
```

**The two removals are real delistings, not a shard artefact.** Both keys fell out of `servers/13`, which is the only map whose distinct count moved (1,067 to 1,065), and both pages answer **404**: `servers/mifshowcase-store-unreal-engine-mcp-server` and `servers/theletterpilot-com-mcp`. A drop of two keys inside a raw count that rose by sixty-six duplicate forms is exactly the shape that reads as churn in a single number, which is why the page was fetched for both.

**Everything else inside the window is a re-stamp.** The **99** lastmod rows at or after the cutoff collapse to **57** keys, all of them owner-and-repository slugs that were already in the union, and the newest stamp (**2026-11-29T05:36:34Z**) belongs to a page the catalog has carried for weeks. The set difference over the whole union is the number that settles the window: zero additions.

## Three mcp.so cards, one shipped

The feed answered **200** at **157,284 bytes** with **35** card anchors and **30** stamps. Stamps are UTC and the format has settled on `M/D/YYYY, HH:MM AM/PM` with the label reading `Submitted N hours ago`. Three cards are newer than the evening capture:

| Listing | `createdAt` | Disposition |
|---|---|---|
| `calendar0` | **2026-11-29T08:04:50Z** | **shipped**, OAuth chain walked to the consent page |
| `restockalerts-herm-s-bag-restock-tracker` | **2026-11-29T05:19:51Z** | held, keyless and drivable, consumer retail class |
| `koru` | **2026-11-29T04:34:54Z** | held, class hold carried from November 27 |

The remaining cards are the rotation this catalog already carries or has already held: `clearcut`, `grove`, `caloroo`, `cmo-studio`, `brightside-streams` (all five settled at the evening pass), `pdfcraft`, `watchfor`, `meridian-1770cf`, `mailmergic`, `outscraper-mcp-google-maps-business-data`, `nutrinomist`, `winly-mcp`, `hypro`, `loop-voice`, `printpipe-io`, `tyrvar`, `farmacia-premier`, `coral`, `corsair`, `lightsprint`, `tekyous`, `urldone` and the rest.

## One guide

- **[calendar0 MCP - Google, Outlook and iCloud in One Chat](/hermes/mcp/servers/external/calendar0-mcp/)** - **one connector, every calendar account, free on every plan.** Endpoint `https://www.calendar0.app/api/mcp` answered a keyless `initialize` with **401** plus RFC 9728 metadata; the protected-resource document answered **200** on both the `/api/mcp` route and the bare well-known route naming a Supabase issuer; the authorization-server metadata answered **200** with authorize, token, jwks, userinfo and a **registration** endpoint, code-only responses, **S256** PKCE and `client_secret_basic` / `client_secret_post` / `none`; a dynamic registration POST answered **201** with a public `client_id`; and the authorize endpoint answered **200** rendering **"Connect an app | calendar0"**. The vendor covers **Google, Outlook and iCloud** in one grant where the native connectors take one Google account and one Microsoft account at a time and no iCloud at all. **Three things worth knowing:** the connector is included on the **free** plan (three accounts, 100 chats, 100 tasks) with Pro at **5 a month billed yearly** and a **49 lifetime** tier; the protected-resource document advertises **no scopes** and the issuer lists only OIDC scopes, so the grant is the account rather than a capability; and confirmation before a write is the **app's** choice, which the vendor states outright, with a **10-key** revocable API key path as the hard stop. The directory records **21 tools**, not restated as verified because no account was created.

## Also identified, not catalogued

- **RestockAlerts** (`restockalerts-herm-s-bag-restock-tracker`, `createdAt 2026-11-29T05:19:51Z`) is the first **keyless** luxury retail availability surface seen here and it is a clean build: `https://mcp.restockalerts.com/mcp` answered `initialize` **200** on protocol **2025-03-26** as `restockalerts 0.1.0` with **no** credential and no session id, and `tools/list` returned **8** tools (`get_supported_regions`, `get_profile`, `get_supported_hermes_products`, `get_hermes_product_details`, `list_restock_events`, `get_hermes_product_link`, `list_my_alerts`, `set_hermes_alert`). Two tools were driven: regions answered **US** and **JP** only, and `list_restock_events` for the US returned observed events with `observed_at` stamps, SKU, product name and three gallery images each, a default **30 day** window, `next_offset` pagination and separate `retrieved_at` and `latest_recorded_at` fields. The catalog snapshot carries **45 catalogs across 21 product families** and a `snapshot_at` of **2026-11-26**. **Two defects:** the server's `instructions` string carries vendor promotional text addressed to the model (an expansion announcement for South Korea, Taiwan and Hong Kong that the assistant is told to relay), and the public tools describe observed records rather than live stock, which the instructions acknowledge but the tool names do not. Held on **class**: this is consumer luxury resale data, the same call made on **Pokemon TCG Restock Alerts** at the October 23 sweep, and the product carries a **0 star** MIT repository created **2026-11-28** with a paid per-region subscription behind it. The evidence is recorded here so a later pass can ship it on one decision instead of another probe.
- **Koru** (`createdAt 2026-11-29T04:34:54Z`) is the notes and workspace product held at the **November 27 midday** pass under three products sharing one word. This listing is the notes one, and its discovery layer was read this pass for the record: `https://mcp.koru.do/mcp` answered `initialize` with **401 invalid_token** and a `resource_metadata` pointer, the protected-resource document answered **200** with the resource, the authorization server `https://us.api.koru.do` and exactly two scopes, **`documents:read`** and **`documents:write`**. The vendor documents **two** servers rather than one: the remote server for Koru Cloud workspaces that works with no device switched on, and a **built-in local `koru-mcp`** shipped with the desktop app on Windows, macOS and Linux that reaches every workspace on one machine with no plugin and no API key. The class hold stands, and the scope pair is the cleanest two-scope model seen in a workspace server: read and write, nothing else advertised.
