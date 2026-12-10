---
title: "InsightLeap MCP - Amazon Seller and Vendor Analytics"
description: "Read Amazon Vendor and Seller Central sales, buy box history, third-party offers, MAP breaches and listing changes through one read-only server."
category: "Commerce & E-Commerce"
stars: "n/a (hosted vendor endpoint; OAuth or a personal token, included in every plan and the 14-day trial)"
added: 2026-12-09
source: "the mcp.so /feed card for insightleap created 2026-12-09T21:53Z and its detail page read at 21:15 MST; https://insightleap.com/mcp and its Markdown twin https://insightleap.com/mcp.md read the same hour (tool table, access model, limits, pricing); POST initialize on https://mcp.insightleap.com/mcp answering 401; the protected-resource documents on both well-known routes and the authorization-server document on app.insightleap.com read at 200"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, amazon, ecommerce, seller-central, vendor-central, buy-box, map-pricing, listing-monitoring, ads, oauth, remote-mcp, read-only]
last_updated: "2026-12-09"
---

# InsightLeap MCP

**An Amazon catalog problem rarely arrives as a number first. It arrives as a sentence: did we lose the buy box this week, who took it, and at what price. Which sellers broke MAP in the last 30 days. What changed on that listing, and when. The sales figures explain it afterwards; the monitoring record is where the answer already sits, and this connector puts that record in front of an assistant.**

InsightLeap keeps three things for an Amazon seller or vendor: the weekly and monthly Vendor Central or Seller Central report data, a daily check of every monitored ASIN on Amazon.com, and the open problems its Insights engine found on the catalog. The MCP server is read-only over all three, and the same data is served to scripts over a REST API.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.insightleap.com/mcp
Auth:          OAuth 2.1 authorization code (PKCE S256), or a personal bearer token
Issuer:        https://app.insightleap.com
Scopes:        read
Tools:         10, all read-only
Price:         included in every InsightLeap plan; plans start at $399 a month
```

## The handshake, measured

`POST https://mcp.insightleap.com/mcp` with a JSON-RPC `initialize` and no credential answered **401** with `content-type: application/json` and the body `{"error":{"code":"unauthorized","message":"missing bearer token"}}`.

One detail worth recording: that refusal carried **no `WWW-Authenticate` header**, so a client that only follows the challenge cannot start OAuth from it. The bootstrap document is still served - it just is not pointed at. `https://mcp.insightleap.com/.well-known/oauth-protected-resource` answered **200** with the resource `https://mcp.insightleap.com/mcp`, authorization server `https://app.insightleap.com`, scope `read`, `bearer_methods_supported: ["header"]`, resource name `InsightLeap` and the documentation URL. The same document on the `/mcp`-suffixed well-known route answered **200** with identical content, so both spellings of the discovery path resolve.

The authorization-server document at `https://app.insightleap.com/.well-known/oauth-authorization-server` answered **200** with `authorization_code` and `refresh_token` grants, PKCE `S256` only, endpoints for authorize, token, **register** (dynamic client registration) and revoke, and `token_endpoint_auth_methods_supported: ["none","client_secret_post","client_secret_basic"]` - a public client works, and a confidential one is accepted.

## What the connector can do

The publisher's own tool table, read from `insightleap.com/mcp.md`; the endpoint will not enumerate tools without a token, so this is declared rather than measured.

| Tool | What it reads |
|---|---|
| `list_accounts` | The Vendor or Seller Central accounts the connection may read, with type, marketplace, product counts and newest report periods |
| `list_products` | The catalog: ASIN, title, brand, model number, tags, and the MAP, maximum price and discount threshold set for price alerts |
| `get_content_changes` | What changed on monitored listings and when - title, bullets, description, images, variations, A+ content, badges - with old and new values |
| `get_buy_box_history` | Who held the buy box on each monitored ASIN at each daily check, at what price, and whether it was won, lost, at risk, suppressed or unknown |
| `get_offer_history` | The sellers offering the monitored ASINs, with price, Prime and FBA status, seller rating and the date each seller first appeared |
| `get_price_breaches` | One row per seller, ASIN and rule for prices below MAP, above the maximum or past the discount threshold, with the worst price and whether that seller held the buy box at it |
| `get_product_sales` | Weekly or monthly figures per product: shipped revenue and COGS, units, glance views, Net PPM and inventory for vendors; ordered product sales, units, sessions, buy box percentage, fees and net proceeds for sellers |
| `get_account_sales` | Weekly and monthly totals including ad spend, ad sales, ACOS and TACOS |
| `get_insights` | Open problems ranked by estimated monthly dollar impact, each with the recommended action |
| `get_asin_overview` | One ASIN in one call: current buy box, the last 7 days of third-party offers, the 10 newest content changes, open findings, 13 weeks and 12 months of sales |

## Why this matters for operators

- **The three Amazon questions share one record.** Which ASIN lost the buy box and to whom, who undercut MAP, and what changed on the listing - each is a call here rather than three exports stitched together in a sheet.
- **MAP enforcement becomes a query.** `get_price_breaches` returns the breach, the worst price and whether the breaching seller held the buy box at that price, which is the difference between a rule violation and a lost sale.
- **Content drift is timestamped.** A listing that quietly lost its A+ content or had its title rewritten shows up with the old and new values, so the answer is not "something changed" but "this changed, then".
- **The problem list is priced.** `get_insights` ranks findings by estimated dollars a month, so an assistant asked "what should we fix first" answers with money rather than severity labels.
- **It divides the work with the two Amazon entries already in this catalog.** [Nova Amazon MCP](/hermes/mcp/servers/external/nova-amazon-mcp/) adds the operator's own cost data to answer whether an ACoS is profitable; [Kuudo](/hermes/mcp/servers/external/amazon-kuudo-mcp-suite/) deploys SP-API and Vendor Central servers in the operator's own cloud for order and listing operations. InsightLeap is the monitoring and reporting layer rather than the operations layer.

## Limits recorded

- **Nothing was authenticated and nothing was driven.** An InsightLeap account sits outside a sweep's authority, so the tool table above is the publisher's and the only measured defect is the missing `WWW-Authenticate` header on the refusal.
- **The daily check is not real time.** Buy box, offers, content and price cover the ASINs the account monitors, checked **once a day**; sales and account totals come from the vendor's weekly and monthly reports. An agent asked about the last hour has no data here.
- **Concurrency and history are bounded.** **60** calls a minute and **2** at once per person across all their tokens; history tools cover up to **31** days per call (the last 7 by default); lists page at up to **500** rows, **100** by default; an MCP result is cut at about **40 KB** and continued with a `next_cursor`; a catalog filter accepts up to **200** ASINs.
- **All tools read.** The publisher states no tool can change an account, a product, a price or anything in the Amazon accounts - this is a reporting surface, not an operations one.
- **Price is catalog-shaped, not seat-shaped.** The calculator starts at **$399 a month** on **500** ASINs, or **$3,990** billed annually with two months free, custom above 10,000 ASINs or 20 accounts, with unlimited users and the MCP server included; the **14-day** trial carries both.
- **The connector inherits the person's role.** Every call is checked against what the signed-in person may open, so the same connection answers differently for a merchandiser and an analyst, and a role change takes effect on the next call.

## Connect it

```bash
claude mcp add --transport http insightleap https://mcp.insightleap.com/mcp
```

Clients without OAuth support send a personal token from Account Settings > API Access; a token lasts 30 days, 90 days, a year or never, and the owner is emailed seven days before an expiring token that is still in use. Team admins can revoke connections under Team Settings > Integrations.
