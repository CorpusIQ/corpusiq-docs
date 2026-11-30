---
title: "MCP Server Discovery - November 30, 2026 (Night)"
description: "A flat directory proved by arithmetic, five mcp.so arrivals in six hours, and three guides: team memory, a brokerage and an x402 trust layer."
category: "MCP Ecosystem"
last_updated: "2026-11-30"
---

# MCP Server Discovery - November 30, 2026 (Night)

Fired on the **03:00 MST** tick, **six hours** after the evening pass. The directory did not move: **0 additions, 0 removals**, and the per-map distinct counts held at every one of the fifteen server-bearing documents. The window was entirely on **mcp.so**, where five cards carry a stamp newer than the evening capture, and all five are new products rather than rotations. Three of them ship below.

## The window, measured

```text
mcpservers.org /sitemap.xml   200, 17 documents named, 15 server-bearing read
raw <loc>, all server maps    39,700   (per-map block, adds to its own total)
  servers/1 ..... 4,137   distinct 1,987      servers/9 ..... 2,618   distinct 2,000
  servers/2 ..... 2,525   distinct 1,990      servers/10 .... 2,593   distinct 2,000
  servers/3 ..... 2,962   distinct 1,994      servers/11 .... 2,533   distinct 2,000
  servers/4 ..... 3,154   distinct 1,999      servers/12 .... 2,436   distinct 2,000
  servers/5 ..... 3,362   distinct 1,996      servers/13 .... 1,791   distinct 1,590
  servers/6 ..... 2,909   distinct 2,000      priority .....   262   distinct 34
  servers/7 ..... 5,910   distinct 2,000      remote .......    15   distinct 1
  servers/8 ..... 2,770   distinct 2,000
keyed union                   25,590   (evening read 25,590)
set diff                       0 added, 0 removed
lastmod stamps paired         15,222   newest 2026-11-30T02:48:06.000Z
stamp window                   0 rows at or after 2026-11-30T04:00:00Z
mcp.so feed                   200 at 157,993 bytes, 29 cards, 30 stamps,
                              5 stamps newer than the evening capture
mcp.so home                   200 at 306,416 bytes, 45 server hrefs,
                              29 distinct, all in the feed rotation or the
                              standing featured block
```

**Every per-map count is bit-identical to the evening read.** The shard that has carried every wave since November 26, `servers/13`, sat at **1,791 raw and 1,590 distinct** on both reads, and the twelve maps that hold their ceilings held them again: **1,987 / 1,990 / 1,994 / 1,999 / 1,996 / 2,000** seven times over. A directory that added a key would have moved one of those numbers. None moved.

**The union closes arithmetically, which is what proves flatness without the other pass's capture file.** The stored canonical on this host is the **04:35 MST November 29** file at **25,065** keys, and the fresh union is **25,590**: a diff of **528 additions and 3 removals**. That is not 528 arrivals in six hours. It is exactly the two published windows since that file was written: the midday pass's **353 additions and 1 removal** and the evening pass's **175 additions and 2 removals**, and `25,065 + 353 − 1 + 175 − 2 = 25,590` to the key. The three removals are `sobelendimm/deskhand`, `github-com-stackwares-casama-tree-main-packages-mcp` and `nodriver-project/chromeleon-mcp`, all three already published in the earlier passes. A new key anywhere would have broken the sum.

**The stamps agree with the set diff, and this time they agree by staying still.** The newest lastmod on the whole surface is **2026-11-30T02:48:06.000Z**, byte-identical to what the evening pass recorded as its newest, and there is **not one row at or after the 04:00Z cutoff**. Fifteen thousand two hundred and twenty-two stamps were paired across the maps that publish one per `<loc>`; the remaining maps publish none, which is the split the evening pass read as 36,383 rows across the surface.

**One arithmetic note belongs in the record.** The evening page printed a raw total of **39,977** while its own per-map block adds to **39,700**. This read returns **39,700** from the same per-map numbers, so the block is the figure that binds and the printed total was off by **277**. It changes no conclusion in either pass, and it is written down because a catalog that inherits a wrong total inherits the wrong arithmetic.

## Five mcp.so arrivals, three shipped

The feed answered **200** at **157,993 bytes** with **29** cards and **30** stamps, and the home page carried **45** server links across **29** distinct slugs, all of them either in the feed rotation or in the standing featured block (playwright, figma-context, github, pixellab, next-devtools, blockbench, supabase), which has not changed in days. Five cards sit above the evening capture:

| Listing | Stamp (UTC) | Disposition |
|---|---|---|
| `achiral` | **2026-11-30T04:19Z** | **shipped**, tool list read keylessly, 9 tools and 6 scopes |
| `waypost-data-b2b-data-tools` | **2026-11-30T06:11Z** | held, Apify actor class |
| `aries` | **2026-11-30T06:49Z** | **shipped**, OAuth chain walked, 147 published tools |
| `invar402` | **2026-11-30T07:36Z** | **shipped**, six free routes driven keylessly |
| `evonx-ai-game-maker` | **2026-11-30T09:20Z** | held, creative class and gated tool list |

## Three guides

- **[Achiral MCP - Team Memory That Explains Itself](/hermes/mcp/servers/external/achiral-mcp/)** - **nine tools, six scopes, and a tool list that answers before anyone signs in.** Keyless `initialize` on `https://mcp.achiral.ai/mcp` answered **200** as `achiral-chiro 1.0.0` with `_meta` marking the call discovery-only, and a keyless `tools/list` returned all **nine** tools with schemas and annotations, because the manifest sets `unauthenticatedToolsList: true` beside `executionRequiresAuthentication: true`. The six scopes split memory three ways, **`memory:read`**, **`memory:write`** and **`memory:control`**, and the split is real: `reinforce_memory` needs control where writing a new memory needs write, and `explain_memory` is a **read-only** call that still needs control because provenance and suppression state are an administrative view. **`request_action`** is the only `destructiveHint` tool and it files an approval request rather than executing. The product is **ACT-R**-shaped memory for teams, procedural, episodic, semantic, flashbulb and core, with a reflection loop and per-memory provenance, and it is an MCP **client** as well as a server: MCP sources snapshot another server's resources into memory on a schedule. Pricing is per seat, **Founder free to 2 seats**, **Team $30/seat/month** graduated from seat 11, agents **$10/month**, apps **$19/month**, no token metering; SOC 2 Type II and ISO 27001 both stated as **in their observation period** and **no HIPAA BAA**.
- **[Aries MCP - 147 Stock Market Tools and a Brokerage Behind OAuth](/hermes/mcp/servers/external/aries-mcp/)** - **147 published tools in 19 sections, one OAuth grant, no API key, paper trading included.** `https://mcp.aries.com/mcp` answered a keyless `initialize` with **401** and an in-body `oauth_discovery` object that walks the client through six steps, protected resource, authorization-server metadata, dynamic registration at `/register`, authorize with **S256**, token exchange, reconnect. Both well-known documents answer **200**; the registration endpoint, `code` response type, `refresh_token` grant, `none` and `private_key_jwt` client auth and `client_id_metadata_document_supported` all check out. The tool list is public and countable: **Prediction markets 20, Options 16, Stock prices 15, Alternative data 12, Analyst estimates 10, Accounts and orders 9**, down to the Stock screener at **2**. **Ten** tools are flagged **Changes your account**, and the order-safety line is the vendor's own: the tools *"tell the AI to show the user each order and wait for their OK"*, which is a convention rather than a control, so a simulation account is the first connection to make. **Two things worth knowing:** `scopes_supported` is **empty** on both discovery documents, so the grant is the account and there is no read-only scope to ask for; and `finance.dev/mcp` is a **different server**, a documentation search surface that answers keyless, so the URL on the directory card gets site search and not quotes.
- **[Invar402 MCP - Trust Scores for Pay-Per-Call APIs](/hermes/mcp/servers/external/invar402-mcp/)** - **a $0.002 verdict on whether a paid API actually delivered.** The listing calls it an MCP server, and a POST to `/mcp` answered **405**, so the MCP layer is a **one-day-old MIT wrapper** and the durable asset is the HTTP API. Six free routes were driven on **2026-11-30**: `/check?id=58` returned **known true, up, 5 of 5 probes**, and the same call for an uncatalogued URL returned **known false** with *"Not in the rated catalog"*; `/rankings` returned `data_version 20261129T113652Z` with **8,032 crypto-price services, 30 paid-verified** and **517 fx, 15 paid-verified**; `/search?q=bitcoin` returned five rows that separate **`paid`** from **`quote_only`** verification; `/preview` returned three samples in the full paid shape. The paid path is **x402 v2, $0.002 USDC on Base**, bulk **$0.01** for up to 20 ids, and a trial of **3 verifies per wallet per ISO week** unlocked by an EIP-191 signature. **The honest limits:** history in the catalog begins **2026-11-24**, the wrapper has **zero stars** and one owner, and independence is asserted by the vendor with its own Bitcoin node named as one reference. Two stars for that reason, and it sits beside **Signal Lab** rather than replacing it: Signal Lab grades free sources and MCP servers, Invar402 grades paid endpoints by paying them.

## Also arrived, not catalogued

- **Waypost Data** (`waypost-data-b2b-data-tools`, `2026-11-30T06:11Z`) is three **Apify actors** behind the hosted Apify MCP endpoint: a company-website enricher, a US business-leads actor and a website contact finder, with the repository at `github.com/waypost-data/business-leads-mcp`. This is the actor-per-target class the catalog has held since August, and lead scraping is the most saturated corner of it. Held on class.
- **EvonX** (`evonx-ai-game-maker`, `2026-11-30T09:20Z`) is an AI game maker whose MCP lets a client build, play and publish 2D and 3D browser and mobile games, hosted at `api.evonx.ai` with an API-key path and a local `npx` option. The keyless probes were unhelpful and are recorded as such: `/api/v1/public` answers **404** with an empty body, and `/api/v1/public/games` answers **401** with `Bearer realm="EvonX API", error="invalid_token"` and a message naming the key page. The documentation is client-rendered, so the tool list was not readable without an account. Held on class, creative and game-making, with the gate recorded.

## Core listing check

The fresh canonical still carries `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`, and `servers/13` still holds at the count the evening pass read, so no delisting and no shard rebuild is in progress. The mcpservers.org detail pages answer the standing **403** Cloudflare interstitial to this network, which is their edge policy rather than a delisting, and mcp.so remains unlisted.

## Counts

Fifteen server-bearing maps, raw **39,700** against the evening's own per-map block of **39,700**, keyed union **25,590** against **25,590**, **0 additions** and **0 removals**, **15,222** paired stamps with the newest at **2026-11-30T02:48:06.000Z** and **zero** inside the window, mcp.so **29 cards and 30 stamps** with **5** above the evening capture, **5** candidates evaluated with **3** catalogued and **2** held, **26** endpoint and document reads across those five, and **3** guides.
