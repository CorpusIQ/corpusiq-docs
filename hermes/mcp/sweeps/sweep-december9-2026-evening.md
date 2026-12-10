---
title: "MCP Server Discovery - December 9, 2026 (Evening)"
description: "Ten hours that added 337 keys to the directory without adding products, and five feed cards that held three shippable business surfaces: Amazon monitoring, a team Ads gate and a personal WhatsApp with limits."
category: "Research"
added: 2026-12-09
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-10 at 04:00Z and diffed against the 2026-12-07T21:02Z canonical on disk; mcp.so /feed read 2026-12-10 at 04:00Z with card stamps windowed against the 2026-12-09T18:01:37Z cutoff; POST initialize against https://mcp.insightleap.com/mcp, https://mcp.eu.loopthink.ai/chatgpt/google-ads, https://mcp.kaptionai.com/mcp, https://hq-mcp.hq.computer/mcp and https://mcp.socialprofiler.com/mcp; protected-resource and authorization-server documents for InsightLeap, Kaption, HQ and Socialprofiler read at 200; vendor pages insightleap.com/mcp.md and /pricing, loopthink.ai/connect/google-ads and /pricing, kaptionai.com/mcp/ and /whatsapp-mcp-safety/ and /pricing/, docs.hq.computer, dashboard.socialprofiler.com/docs/guides/mcp/"
tags: [mcp, discovery, sweep, evening, amazon, ecommerce, google-ads, whatsapp, oauth, directory-movement, vendor-wave]
last_updated: "2026-12-09"
---

# MCP Server Discovery - December 9, 2026 (Evening)

**Ten hours moved the directory by 337 keys and by no products: the additions are the same vendor-registration pages that arrived at the three o'clock pass, still decomposing into landing pages, documentation routes and owner/repo forms. The feed held the material instead - five cards, and three of them turned out to be business surfaces worth a guide.**

```text
Window:     2026-12-09T18:01:37Z to 2026-12-10T04:02Z, ten hours
Canonical:  17 server-bearing maps, all 200
Raw:        43,489 <loc> across the 17 against 43,224, +265
Union:      28,777 keys against the 28,440 recorded at 18:01Z, +337 on the count
Stamps:     612 rows at or after the cutoff over 573 keys, newest 2026-12-10T02:31:37Z
Feed:       200 at 156,991 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 5 above the cutoff
Queue:      not read this pass
Shipped:    3 servers with guides
```

## The directory: a shard filled, the products did not move

This pass fired on the **21:00 MST** tick, ten hours after the midday supplement closed its capture at **18:01:37Z**. All seventeen server-bearing documents named by `/sitemap.xml` answered **200**: the fifteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`.

The raw count rose **265** entries across the seventeen, from **43,224** to **43,489**, and almost all of it is one shard: **servers/15 went from 425 to 777** while servers/4 fell 31 and the small shards drifted down with it. That is a re-shard, the same shape the catalog recorded when servers/14 filled to its ceiling - entries are being dealt into the new map rather than created.

| Proof | At 18:01Z | This pass 04:02Z |
|---|---|---|
| Maps fetched | 17, all 200 | 17, all 200 |
| Raw `<loc>` entries | 43,224 | **43,489** |
| Locale-stripped key set | 28,440 (recorded) | **28,777** |
| Servers/15 raw and distinct | 425 / 425 | **777 / 777** |
| `lastmod` rows at or after the cutoff | 0 | **612 over 573 keys** |
| Newest stamp | 2026-12-09T15:49:08Z | **2026-12-10T02:31:37Z** |

The key set reading **+337** is a count against a recorded number, not a set diff, and this page keeps the distinction: the last capture on disk is the **2026-12-07T21:02Z** canonical of **27,707** keys, so the set-level diff is **1,072 additions and 2 removals** against that base, of which **373** additions carry a `lastmod` at or after this window's cutoff. The two removals are form changes already recorded in this ledger - the `htmlradar` GitHub tree-path page and `/servers/strunk-io-docs` - not delistings.

The 373 stamped additions decompose the way the 04:01Z wave did:

| Shape | Count |
|---|---|
| Single-segment vendor pages | 134 |
| Owner/repo forms | 128 |
| Documentation routes | 33 |
| `*-claude-connector-html` landing pages | 26 |
| `www-` vendor pages | 25 |
| `clonepartner` landing pages | 15 |
| Apify actor pages | 4 |
| GitHub tree-path forms | 4 |
| `mcp-interfaces` entries | 4 |

A vendor-registration wave produces one real product page and a dozen surfaces around it; this pass measured no product that the previous passes had not already dispositioned, so nothing was catalogued from the directory leg.

## The feed: five cards, three ships

`https://mcp.so/feed` answered **200** at **156,991 bytes** with **37** server anchors over **37** distinct slugs and **30** paired stamps. Windowed by stamp against the **18:01:37Z** cutoff, five cards are new. The 18:01Z feed capture was not preserved on disk by the previous pass, so this page claims a stamp window rather than an in/out diff; this pass wrote its own copy, so the next one has a like-for-like base.

| In | Stamp (UTC) | Disposition |
|---|---|---|
| `insightleap` | 21:53Z | **shipped with a guide** |
| `hq` | 20:24Z | held, company knowledge OS, next pass |
| `kaption-whatsapp-mcp` | 19:40Z | **shipped with a guide** |
| `google-ads-by-loopthink` | 18:42Z | **shipped with a guide** |
| `socialprofiler` | 18:11Z | held, people-search class |

## Shipped: three business surfaces

**[InsightLeap MCP - Amazon Seller and Vendor Analytics](/hermes/mcp/servers/external/insightleap-mcp/)** puts the monitoring record of an Amazon catalog in front of an assistant. Ten read-only tools over Vendor Central and Seller Central report data and the daily Amazon.com checks: `get_buy_box_history` returns who held the buy box at each daily check and whether it was won, lost, at risk or suppressed; `get_price_breaches` returns one row per seller, ASIN and rule with the worst price and whether that seller held the buy box at it; `get_content_changes` returns the before and after of a title, bullet, image or A+ change; `get_insights` ranks open problems by estimated dollars a month. Measured: `initialize` answered **401** with `{"error":{"code":"unauthorized","message":"missing bearer token"}}` and **no `WWW-Authenticate` header**, while the protected-resource documents on both well-known spellings answered **200** naming scope `read` and issuer `https://app.insightleap.com`, whose RFC 8414 metadata carries authorize, token, **register** and revoke with PKCE **S256** only. Limits recorded: 60 calls a minute, 2 concurrent, 31-day history per call, 500-row pages, a 40 KB result cut over MCP, and a price ladder starting at **$399 a month** on 500 ASINs. It divides the work with [Nova Amazon](/hermes/mcp/servers/external/nova-amazon-mcp/), which adds the operator's own cost data, and [Kuudo](/hermes/mcp/servers/external/amazon-kuudo-mcp-suite/), which deploys SP-API servers in the operator's cloud.

**[Loopthink Google Ads MCP - One Ads Gate for a Whole Team](/hermes/mcp/servers/external/loopthink-google-ads-mcp/)** is the team-governance angle on Google Ads: one workspace connector URL, per-person Google OAuth, and a role matrix that lets Marketing run GAQL while Finance and Management may only report, with field metadata and write actions gated separately. User emails in change history and the customer IDs of unticked accounts are masked for every role, set once per server, and every call lands in an audit log. Measured: `initialize` answered **401** `{"error":"invalid_token","error_description":"A valid bearer token is required"}` with no `WWW-Authenticate` header, and the host-root discovery path answered **403** `{"message":"Missing Authentication Token"}`, consistent with a product whose addressable unit is the per-workspace URL the console prints. Nothing was driven; prices are published as Free (1 person, 2 connectors, 1,000 calls), **EUR 19** Pro and **EUR 49** Team.

**[Kaption WhatsApp MCP - Your Own Number, With Limits](/hermes/mcp/servers/external/kaption-whatsapp-mcp/)** connects a personal WhatsApp through WhatsApp Web on the operator's own computer, with the send surface deliberately smaller than the read one: no bulk tool, paced sending, the same text will not go to more than two chats in seven days, and writes only to chats where the other person has already written. Measured end to end: `initialize` answered **401** as `application/problem+json` with `scope="kaption:access"` and a complete resource-metadata pointer; that document answered **200** with `resource_name: "Kaption AI"`, and the authorization-server document answered **200** with authorize, token, **register**, a revocation endpoint, PKCE **S256** only and `authorization_response_iss_parameter_supported`. Credits recorded by plan: Free **100** a month, Pro **1,000**, Business **2,000** plus **1,000** per extra number.

## Held, with the shelf named

- **hq** (`https://hq-mcp.hq.computer/mcp`, `com.hq/mcp` class): a shared company operating layer - workspaces, company files, projects, policies and secrets - behind Cognito. Measured: **401** with `WWW-Authenticate: Bearer resource_metadata="https://hq-mcp.hq.computer/.well-known/oauth-protected-resource"`; that document names issuer and scope `hq-mcp/use` with `openid`, `email` and `profile`, and the authorization-server document carries register, token, revoke and PKCE **S256** only. No tool list is published and nothing could be enumerated without an account, so it is held for a documentation read rather than catalogued on a handshake - a company knowledge surface deserves a guide that names its tools.
- **socialprofiler** (`https://mcp.socialprofiler.com/mcp`): CRM enrichment that finds a person across Instagram, Facebook, TikTok and X and returns a summary, conversation starters and topics to avoid, on the same account as a public people-search and background-check site. Measured: **401** `invalid_token` with a resource-metadata pointer, PRM scope `search`, and an authorization-server document with register, revoke and PKCE **S256**. Held on the people-search class already carried by [personhood](/hermes/mcp/servers/external/personhood-mcp/), with the subject's consumer reverse-lookup site recorded as the reason to wait rather than the OAuth chain.
- **The wave remainder** - the 26 `claude-connector-html` pages, 15 `clonepartner` pages, 25 `www-` vendor pages and the four `mcp-interfaces` entries - stays on the vendor-landing hold recorded at the three o'clock pass; they are distribution pages for products already in the directory, not new servers.

## What the window says

- **A filling shard is not a growing market.** Servers/15 carried almost the whole raw rise while the products did not move, so a raw count alone would have reported a wave that does not exist.
- **The feed remains the highest-yield surface for shippable entries.** Three of five cards earned guides, against zero from 373 directory additions.
- **A missing `WWW-Authenticate` header is now a recurring defect, not an exception.** Two of the three shipped servers refused without the header while serving complete discovery documents, which means an otherwise capable connector needs its well-known path written into the client configuration.
- **Personal-account connectors can be assessed on their limits.** The WhatsApp entry's value is the surface it refuses to build; measuring the refusal is what lets an operator trust the read access.
