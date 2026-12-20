---
title: "The Card API MCP - Trading Card Sales Prices and Grades"
description: "Four tools return dated sold prices for sports and trading cards with grades and price confirmation; a free API key gates every call."
category: "Commerce & E-Commerce"
stars: "mcp.so submission #10251, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10251; https://mcp.thecardapi.com/api/mcp initialized and listed keyless on 2026-12-19; registry record io.github.etsafe11/thecardapi-mcp 2.0.1; https://www.thecardapi.com/mcp, the repository README and https://www.thecardapi.com/pricing read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, trading-cards, sales-data, collectibles, e-commerce, remote]
last_updated: "2026-12-19"
---

# The Card API MCP

**Dated sold prices for sports cards, Pokemon, One Piece and other trading card games, with grades, graders and a confirmation flag on every price. Four read-only tools; a free key gates the calls.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.thecardapi.com/api/mcp
Auth:          Bearer API key (free key at https://www.thecardapi.com/pricing)
Tools:         4 (find_catalog_cards, search_sales, get_sale, get_catalog_card)
Registry:      io.github.etsafe11/thecardapi-mcp 2.0.1 isLatest
Category:      Commerce & E-Commerce
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `thecardapi-mcp` version **2.0.0**. `tools/list` answered **HTTP 200** with **4** tools: `find_catalog_cards`, `search_sales`, `get_sale` and `get_catalog_card`. There is no title or instruction string in the handshake.

The official MCP registry carries **io.github.etsafe11/thecardapi-mcp 2.0.1** `isLatest`, published **2026-12-19T19:33:48Z** (2.0.0 on 2026-12-08), repository `github.com/etsafe11/thecardapi-mcp`. The repository README names the version **2.0.1** while the endpoint reports **2.0.0**.

## The four tools

- `find_catalog_cards` takes `query` (required) and optional `set_name`, `card_number`, `year` and `limit` (the README caps it at 12), and returns candidate printings from the Catalog.
- `search_sales` takes a title `query` or a Catalog card id (`ucid` exact card, `cfid` card family, `usid` set or parallel, `urid` release; id search needs a Plus plan or above), plus optional `grader`, `grade`, `graded`, `platform`, `listing_type`, `date_from`, `date_to` and `limit` (README cap 100).
- `get_sale` takes the sale `id` from `search_sales`; the tool description says to use `price` only when `price_confirmed` is true, because otherwise only the listed price (`original_price`) is known.
- `get_catalog_card` takes a Catalog `id` and returns the printing plus a market block: sales counts over 30, 90, 365 days and all time, last sale date and price, raw and per-grade median prices over 365 days, and a 90-day trend in USD.

The repository README adds two boundaries: the response carries no card images, and only these four tool names exist (`search_cards`, `grade_impact_analysis`, `grader_comparison`, `price_momentum` and `grading_value_calculator` are rejected).

## The key gate, measured

Both `find_catalog_cards` (query "Charizard Base Set 1st Edition") and `search_sales` (query "Charizard") answered **HTTP 200** with a JSON-RPC result carrying `isError: true` and `structuredContent` `{"status": 401}`. The text reads:

> Get a free The Card API key at https://www.thecardapi.com/pricing and send it in the Authorization header as Bearer <your-key>.

The repo README says the key's plan applies the same sales-history window and daily row allowance as the REST API, and that hitting the allowance returns `isError: true`.

## What the vendor pages state

- The pricing page claims **44M+ sales indexed** and **16.7M+ cards in the Catalog**. Every new key starts with **14 days of Builder** (50,000 sales a day), then drops to Free: **2,000 sales a day and 30 days of history**. Paid plans listed: Plus **$19 a month**, Builder **$49**, Pro **$199**, Data **$449** (annual billing shows 2 months free).
- The status page publishes per-platform sales counts for **eBay, Fanatics Collect, Goldin, Hake's, Leland's, REA, SCP Auctions, TCGplayer** and **Yahoo Auctions Japan**, with a note that the counts are as of **Nov 17, 2026**. The same page shows the Free plan's sales history window as the last 730 days.

## Limits, recorded

- **No tool was driven to data in this pass.** The keyless discovery answered, and every `tools/call` returned the 401 message quoted above; no key was created.
- Matched sales carry card ids; unmatched sales come back without them, per the pricing page.
- Counts in the market block cover the sales the vendor holds, not every sale of the card (the `get_catalog_card` description says so).
- The endpoint reports version **2.0.0** against registry and README **2.0.1**.
- Sales history depth, daily rows and tool-call limits all follow the plan; the README says an allowance error arrives as `isError: true`, not as sales data.

## Where this earns its place

The external catalog had no trading-card sales surface before this pass: no collectibles price data, graded sales or card catalog. The Card API is the first one, and its own tools separate a confirmed paid price from a listing price (`price_confirmed`), which is the distinction a resale or tax valuation actually turns on. The vendor's claimed index (44M+ sales, 16.7M+ cards) and the platform list make it a real dataset rather than a scraper wrapper.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at https://mcp.thecardapi.com/api/mcp; serverInfo `thecardapi-mcp` 2.0.0, protocol 2025-06-18, **4** tools.
- `tools/call` `find_catalog_cards` and `search_sales` without a key: **HTTP 200**, `isError: true`, `structuredContent.status` 401, message quoted above.
- Official MCP Registry search `thecardapi`: `io.github.etsafe11/thecardapi-mcp` 2.0.1 `isLatest`, published 2026-12-19T19:33:48Z, repository `github.com/etsafe11/thecardapi-mcp`.
- https://www.thecardapi.com/mcp, the README and https://www.thecardapi.com/pricing read on 2026-12-19; no key was created and no account was registered.

## Frequently asked

### Do I need an API key for The Card API MCP?

Yes. `initialize` and `tools/list` answer without a key, but each `tools/call` returns `isError: true` with status 401 and a link to the free key page.

### What cards does it cover?

Sports cards, Pokemon, One Piece and other trading card games, per the listing and the MCP page; the status page lists eBay, Fanatics Collect, Goldin, Hake's, Leland's, REA, SCP Auctions, TCGplayer and Yahoo Auctions Japan.

### What does `price_confirmed` mean?

The tool description says to use `price` in a paid-price comparison only when `price_confirmed` is true; when it is false only the listed price (`original_price`) is known.

### Does a search return every card with the exact same printing?

No. `search_sales` is a title match unless you pass a Catalog id (`ucid` for the exact card, `cfid` for the family), and `find_catalog_cards` exists to pin the right printing first.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december19-2026-evening)
