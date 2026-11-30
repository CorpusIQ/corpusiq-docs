---
title: "AdManage MCP - Fifteen Ad Channels, Read-Only First"
description: "Fifteen ad channels and eight OAuth scopes, read-only by default, from a media buyer's launcher that routes Meta through Meta's own Ads MCP."
category: "Advertising"
stars: "0 (MIT, Admanage-ai/admanage-mcp, created 2026-11-29)"
added: 2026-11-29
source: "mcp.so listing createdAt 2026-11-29T21:21:39Z; RFC 9728 protected-resource document read 2026-11-29 on the bare and the /mcp route; RFC 8414 authorization-server document read 2026-11-29; api.admanage.ai/llms.txt, the repository README and the public pricing page read 2026-11-29; keyless initialize answered 401 Missing Authorization header"
relevance: "★★★"
tags: [advertising, google-ads, meta-ads, tiktok-ads, oauth, reporting, read-only, campaign-launch]
last_updated: "2026-11-29"
---

# AdManage MCP

**Most advertising connectors in this catalog answer one question about one platform: how does an assistant read a Google Ads account. AdManage answers the question an operator with eight channels actually has, which is what all of them did last week and what it cost. It reaches fifteen channels through one OAuth connection, it starts every new connection read-only, and it routes Meta through Meta's own Ads MCP rather than reimplementing it. The trade is the same one every agency-shaped tool makes: the connector is free on every plan because the plan is the product, and the read/write line lives in the vendor's console rather than on the consent screen.**

```
Server type:  Remote (Streamable HTTP)
Endpoint:     https://mcp.admanage.ai/mcp
Health:       https://mcp.admanage.ai/health
Auth:         OAuth 2.1 authorization code, S256 PKCE, dynamic registration advertised
              Bearer API key (ak_...) for the REST surface
Issuer:       https://mcp.admanage.ai/  (the website host does not serve the metadata)
Scopes:       organizations.read, organizations.write, workspaces.read,
              workspaces.write, ads.read, ads.write, reports.read, user.read
Default:      new connections are read-only; access is per connection
Scope of data: 15 channels, one company-scoped tenant, workspace optional
Pricing:      Essential 249.99 a month (1 ad account), Team 599.99 (5),
              Agency 1,199.99 (15); extra ad accounts 64.99 a month each
Directory:    mcp.so, submitted by Cedric Yarish, category Data and Analytics
```

## Fifteen channels, one of them borrowed

The vendor names the channel list rather than implying it, which is the first thing to check on a claim like this: **Meta, TikTok, Google Ads, Snapchat, Pinterest, Reddit, X, LinkedIn, AppLovin, Taboola, ChatGPT Ads, Mintegral, Moloco, Unity Ads and Apple Ads**. That is a credible list for a media buying tool and it is the reason the server is here rather than a single-platform reader. The Meta path is the interesting one. The README states that AdManage MCP connects to **Meta's official Ads MCP** and can use the **Meta Marketing API as a fallback**, so an operator who already has a first-party Meta connection is not being asked to trust a third-party proxy for the same data.

The rest is a launcher underneath the connector. The REST surface documents campaign, ad set and ad creation, duplication of campaigns, ad sets and ads, creative library drafts, media import from Drive, Dropbox, Frame.io, Box, Canva, Figma and SharePoint, reporting queries, and automation. The MCP server exposes the same core workflows as tools, including seven Google Ads management tools that are named one by one in the vendor documentation: `list_google_ads_campaigns`, `duplicate_google_ads_campaign`, `duplicate_google_ads_ad_group`, `update_google_ads_campaign_budget`, `update_google_ads_campaign_bidding`, `update_google_ads_bids` and `launch_google_ads`. The tool list is not readable without a grant, so this guide records what the vendor publishes rather than what a probe returned, and says so.

## The discovery chain is complete

A keyless `initialize` answers **401** with `{"error": "invalid_token", "error_description": "Missing Authorization header"}`, which is the failure a client should expect. Both well-known routes answer **200**: `/.well-known/oauth-protected-resource` names the resource `https://mcp.admanage.ai/` and `/.well-known/oauth-protected-resource/mcp` names `https://mcp.admanage.ai/mcp`, and both carry the same authorization server, the same eight scopes and a documentation pointer at `https://api.admanage.ai/llms.txt`.

The authorization server document names **`/authorize`**, **`/token`** and **`/revoke`** on the same host, allows only `response_types=code`, requires **S256** for PKCE, accepts `client_secret_post` and `none` as token authentication, and supports `authorization_code` with `refresh_token`. The same chain asked on the marketing host, `admanage.ai`, answers **404**, so a client that resolves metadata from the wrong host will see a dead end that is not a dead end.

## Read-only is a setting, not a scope

This is the part an operator should read twice. The eight scopes include **`ads.write`**, **`workspaces.write`** and **`organizations.write`**, so the consent screen is capable of granting write access. The protection against a write is not the scope list, it is the connection: the README states that **new connections start read-only** and that each connection's access is managed in **MCP Access** at `admanage.ai/integrations/mcp`. On a tool that can launch ads across fifteen channels, that is the correct place for the switch and it is the thing to confirm before the first write, because the model cannot see the setting and the consent page does not describe it.

Two smaller design details are worth recording because they are the kind of thing that goes wrong quietly:

- **Organization selection is per request.** With an OAuth connector the caller may act on another organization it belongs to by sending `x-admanage-organization-id`, and the server checks live membership on every request. Unknown or revoked memberships return **403** without revealing whether the organization exists, and a workspace header from another organization is rejected with **403**. Ordinary API keys ignore the header entirely and return `data: []` with `canSwitchOrganization: false`.
- **Pagination is stable.** Results are sorted on the primary key with the unique `id` as a tiebreaker, so a full `page=1..totalPages` loop surfaces every row exactly once even when hundreds of rows share a timestamp, which is the normal state right after a bulk sync. `reports/query` uses `offset` and `limit` instead of pages and returns `hasMore`.

## Where a launch fails, it fails before launching

The vendor documentation is unusually specific about the two places a launch can mislead a person:

- **A TikTok One material ID is a 19-digit number and must be sent as a string.** JSON numbers lose precision at that length. An unknown material ID, an image material ID, or a material ID that conflicts with a `videoId` in the same item is rejected with **400 before anything launches**. Saving a draft does not publish an ad, and launch acceptance does not confirm platform success, which is stated outright.
- **Trybe creator videos are workspace-scoped and bill the brand's own Trybe quota**, returning `404 TRYBE_NOT_CONNECTED` when the integration is absent rather than an empty list.

For an operator reading a weekly report through this connector, the practical form of those two facts is the same: the server distinguishes what it accepted from what the platform did.

## What it costs, and the defect on the price page

Every plan includes **all fifteen platforms, the MCP server and the REST API**, and the vendor states plainly that it never charges a percentage of ad spend. **Essential** is **249.99 a month** for one ad account, **Team** is **599.99** for five, and **Agency** is **1,199.99** for fifteen; extra ad accounts are **64.99 a month** each, with volume pricing at the higher tiers. At the time of writing the site carried a launch promotion at **50 percent off annual billing**, which is what the screenshot prices of 124.99, 299.99 and 599.99 refer to, alongside a 7 day money-back guarantee on Essential and 30 days on the rest.

**One defect is recorded rather than smoothed over.** The page title reads **"Plans from 199.99 pounds a month"** while every price in the body is in dollars and the cheapest is 124.99 dollars at the promotion price and 249.99 at list. A reader who quotes the title and a reader who quotes the table give two different numbers for the same plan, and the title is a stale string from an earlier currency and price point.

## Connecting it

```json
{
  "mcpServers": {
    "admanage": {
      "type": "http",
      "url": "https://mcp.admanage.ai/mcp"
    }
  }
}
```

Claude takes the endpoint from **Settings, Connectors, Add custom connector** and its documentation uses the bare host, which resolves because the metadata is served on it. ChatGPT takes the same address as a custom plugin in a workspace that allows custom MCP connections. The command line paths are `claude mcp add --transport http admanage https://mcp.admanage.ai/mcp`, `codex mcp add admanage --url https://mcp.admanage.ai/mcp --oauth-resource https://mcp.admanage.ai/`, and a one-line `cursor --add-mcp` JSON. The vendor recommends starting with a read-only prompt: *"Show spend and ROAS by campaign for the last seven days."*

## Where it belongs

Beside the single-platform ad readers in the advertising group, and it earns the place on **channel coverage and the read-only default rather than on tool count**. The pattern this catalog keeps looking for is a connector that admits what it is: this one is the MCP face of a paid media buying platform, it says so on every plan page, and it does not pretend the connector is the product. The honest limits are an unreadable tool list without an account, write scopes that exist and are governed outside the consent screen, and a pricing page that contradicts its own title. An operator who wants one assistant answer across seven ad channels and an explicit read-only start will find it useful; an operator who wants to launch a campaign from a chat window should read the read-only setting before granting anything.
