---
title: "MCP Server Discovery - December 14, 2026 (Midday Supplement)"
description: "Midday supplement: a flat canonical, one feed arrival held, four queue filings triaged, and one Canadian procurement server catalogued."
category: "Research"
added: 2026-12-14
source: "mcpservers.org sitemaps (eighteen server-bearing maps, read 2026-12-14 at 18:00Z), the mcp.so feed, the chatmcp/mcpso issue queue, and the vendor endpoint of the catalogued server"
tags: [mcp, discovery, sweep, midday-supplement]
last_updated: "2026-12-14"
---

# MCP Server Discovery - December 14, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 midday sweep closed its capture. A supplement owns only the delta since the pass before it. Both directories came back flat, the feed carried one new card and the queue carried four filings; one of them is a Canadian procurement server whose nine tool schemas answer without a key and whose data calls are priced per use on x402.**

```
Window:        17:03Z (10:00 MST midday capture) to 18:00Z (11:00 MST supplement)
Canonical:     18 server-bearing maps all 200, 46,498 raw <loc>, per-map counts identical
Key set:       31,310 /servers/ keys on both bases = 0 additions, 0 removals
Stamps:        0 lastmod rows at or after the 17:04Z cutoff (newest 2026-12-14T11:31:27Z)
Feed:          200 at 156,406 bytes, 33 anchors, 30 stamps, 1 in (lena) and 1 out (hotato)
Queue:         #9810 to #9813, 4 filings (3 servers, 1 client)
Shipped:       1 server with a guide
```

## The canonical surface: flat on every count

All **18** server-bearing maps answered **200**: sixteen numbered shards, `priority-servers.xml` (**259** raw) and `remote-mcp-servers.xml` (**15** raw). Their per-map counts are identical to the 10:03 MST capture, **46,498** raw `<loc>` in total, and the locale- and fragment-normalised `/servers/` key set read **31,310 on both bases**, 0 additions and 0 removals. **0** `lastmod` rows sit at or after the **17:04Z** cutoff; the newest stamp remains **2026-12-14T11:31:27Z**, the same one the midday capture recorded.

## The feed: one new card

The mcp.so feed answered **200** at **156,406 bytes**, **33** card links over **33** distinct slugs and **30** stamps. Against the stored 10:00 capture the slug set gained one and lost one: **lena** came in at **12/14/2026, 05:13 PM** UTC and **hotato** rotated off the page. **Lena** (`https://www.letlena.com/mcp`) is a Meta ads server whose endpoint answers **401** with `WWW-Authenticate: Bearer resource_metadata="https://www.letlena.com/.well-known/oauth-protected-resource"`; the protected-resource document names one scope (`mcp`), and the authorization-server document describes OAuth 2.1 with PKCE, DCR and `resource_indicators_supported: true`. Its `llms.txt` describes bulk Meta creative upload, batched creative and ad creation, live insights, lead forms and brand research. Held on the **ads-operations shelf**, which is dense and carries the catalogued **Ryze Meta Ads MCP** for the same Meta ad-account surface; the bulk local-file uploader is the distinct slice.

## The queue: four filings, three servers and one client

The queue ran **#9810 to #9813**, four filings, all bodies read in one authenticated call:

- **Bashō Canadian Public & Procurement Intelligence** (`#9810`) - shipped, see below.
- **Battle Training** (`#9811`) - a game-bot ranking platform carrying an explicit paid-placement disclosure; held on the gaming shelf, out of the business-data scope.
- **jsonloupe** (`#9812`) - a local stdio tool over JSON files (12 tools: schema, query, diff, CSV/Excel export), official registry `io.github.priyanshuN/jsonloupe` **1.9.2**; held on the **local data-file shelf** carried by PipeTable (DuckDB over local CSV, Parquet, JSON and TSV).
- **Apollo** (`#9813`) - filed as an **MCP Client** (a macOS desktop workspace), not a server; out of catalog scope.

## Shipped: Bashō Canadian Public and Procurement Intelligence

[Bashō MCP](/hermes/mcp/servers/external/basho-intel-mcp/) answers `initialize` **200** keyless as **basho-intel-mcp 1.1.0** on protocol **2025-03-26**, and `tools/list` **200** with **9** read-only tools over Canadian permits, council pre-RFP signals, municipal contracts, open tenders (CanadaBuys and SEAO), lobbying, tribunal rulings and a contractor compliance check. Every `tools/call` returned HTTP **402** with a `payment-required` x402 v2 header (USDC on Base): the four headers read asked **50,000** base units (**$0.05**) for `search_tenders`, **100,000** (**$0.10**) for `search_permits`, **250,000** (**$0.25**) for `lookup_entity` and **1,000,000** (**$1.00**) for `check_compliance`, matching the prices in the tool descriptions. The API root reports **152,260** records across nine datasets (lobbying **84,923**, RBQ licences **54,744**, contracts **4,819**, tenders **1,595**, permits **147**, rulings **32**). Official registry `io.github.nicolaszindy/basho-intel` **1.1.0**, active.

## Listings

CorpusIQ's own presence was re-measured one hour ago by the midday sweep and is unchanged; it was not re-probed this pass.

## Held, with the shelf named

**Lena** is held on the ads-operations shelf (Meta Ads surface carried by Ryze Meta Ads MCP). **Battle Training** is held on gaming. **jsonloupe** is held on the local data-file shelf carried by PipeTable. **Apollo** is a client, not a server.
