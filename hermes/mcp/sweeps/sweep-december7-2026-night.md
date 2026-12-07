---
title: "MCP Server Discovery - December 7, 2026 (Night)"
description: "Night sweep: 264 directory additions that are one UsefulAPI ingestion, doc routes and actors rather than new products, plus two guide-worthy newcomers."
category: "Research"
added: 2026-12-07
source: "mcpservers.org /sitemap.xml and its fourteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-07 at 10:00Z to 10:04Z and diffed against the 04:31 MST baseline on disk (27,442 keys); mcp.so /feed read 2026-12-07 at 10:02Z and diffed against the saved 2026-12-06 03:00 feed; the chatmcp/mcpso queue window #9068-#9092 read the same hour; a keyless POST initialize on https://mcp.clarifo.com/mcp and its discovery documents, and dynamics365-mcp-server 1.1.0 driven over stdio in sandbox mode"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-07"
---

# MCP Server Discovery - December 7, 2026 (Night)

**The 03:00 MST tick, about six hours after the December 6 evening pass closed its capture at 04:12Z. The directory posted 264 new keys and almost none of them are new products: 83 are a single API aggregator publishing one page per target, 42 are documentation routes and 8 are Apify actors. Two genuinely new business surfaces cleared the bar and were driven or documented.**

```
Window:     2026-12-07T04:12Z to 2026-12-07T10:04Z, about six hours
Canonical:  14 numbered maps + priority + remote, all 200
Raw:        42,198 <loc> across the fourteen numbered maps (was 42,126)
Union:      27,705 keys against the 04:31 MST baseline of 27,442, 264 additions and 1 removal
Feed:       200 at 158,591 bytes, 36 anchors, 36 distinct slugs, 30 stamps
Queue:      #9068-#9092, 25 filings
Shipped:    2 servers with guides
```

## A directory that grew by 264 keys and one product

All fourteen numbered maps plus `priority-servers.xml` (261 raw over 34 keys) and `remote-mcp-servers.xml` (15 raw over 1 key) answered **200**. The fourteen numbered shards returned **42,198** raw `<loc>` entries against **42,126** at the evening read, and the keyed union is **27,705** against the **27,442** of the 04:31 MST baseline on disk: **264 additions and 1 removal**.

The additions decompose without a wave of products:

| Bucket | Count | What it is |
|---|---|---|
| `usefulapi-io-*` | 83 | one API aggregator (UsefulAPI) publishing a page per third-party target: Airtable, Calendly, QuickBooks, Zoho, Snowflake, Shopify and more behind one vendor |
| documentation routes | 42 | `*-docs`, `*-developers`, `*-integrations`, `/en-help` pages of vendors, not separate products |
| Apify actors | 8 | `apify-com-*` actor-per-target listings, the standing actor hold |
| `-v2` resubmissions | 4 | johnnythetank datawrapper, kleinanzeigen, makerworld and openscad re-posted with a `-v2` suffix |
| remote-mcp form | 1 | `/remote-mcp-servers/clockwise`, a non-locale form of a slug already in the union |
| single-vendor pages | 126 | the rest, several of which are already-catalogued products resurfacing (`briefcase-mcp`, `commentfile-com-mcp-server`, `play-digital-signage-mcp`, `thryvebaseline/hiring-signals-mcp` -> the existing `hiring-signals-mcp`) |

**The lastmod column could not carry this pass.** Stamps were present on only **17,345** of **42,198** locs because several shards pair stamps to only part of their entries, so a stamp-window diff under-reports and the set diff against the on-disk baseline is the reliable measure here. Recorded rather than smoothed over.

The UsefulAPI ingestion is held on the aggregator class this catalog has carried before: one vendor exposing many third-party APIs is a distribution surface, not 83 products, and none of its target pages was written up individually.

## Two ships

Both are new business-data surfaces on the thesis this catalog exists to argue - a business answer you can trace.

- [Dynamics 365 Business Central - Governed ERP Ledgers for Agents](/hermes/mcp/servers/external/dynamics-365-business-central-mcp/) - **the catalog's first Microsoft Dynamics 365 Business Central surface, and a governed one rather than a passthrough.** A local Python server (MIT, `pip install dynamics365-mcp-server` 1.1.0) that starts in a **zero-credential sandbox**. Measured: `initialize` **200** as `dynamics365-mcp-server` **1.1.0** on protocol **2025-06-18**, `tools/list` **200** with **6** tools, and four calls driven against the in-memory dataset - a **5**-account trial balance for **2026-03** (Operating Bank **3,180,000**, AR **2,410,000**, AP **-980,000**, Output VAT **-512,500**, Revenue **-4,097,500**), **2** purchase orders in **PKR** and **AED** (**650,000/767,000** and **28,000/29,400**), a **3**-entry customer ledger with an open **1,850,000 PKR** invoice, PII already scrubbed to `[REDACTED_EMAIL]`, `[REDACTED_PHONE]`, `[REDACTED_IBAN]` and `[REDACTED_CNIC]` before the model saw it, a PK_FBR_IRIS tax validation that recomputed the tax and refused my figure on `TAX_CALCULATION_MISMATCH: 299700.00 != expected 29970000.00`, and a write path that refused with `[D365_GOVERNANCE_ERROR]` while `D365_READ_ONLY=true`. Limits recorded: synthetic sandbox data, live mode needs an Entra ID app registration and the included AL page for customer ledger entries, **0 stars**, nothing driven against a live tenant.
- [Clarifo - Source-Cited SEC and Nordic Filings for Agents](/hermes/mcp/servers/external/clarifo-mcp/) - **financial research where every figure carries the page it came from: SEC EDGAR and Nasdaq Helsinki/Stockholm/Copenhagen reports across 7,000+ companies, with statements, screening, DCF, 13F holders and insider trades.** Measured keylessly: `initialize` on `https://mcp.clarifo.com/mcp` answered **401** at **76 bytes** with `Missing Authorization: Bearer <token>`, the protected-resource document answered **200** at the bare route with scopes **openid, email, mcp, offline_access**, and the RFC 8414 document answered **200** with `/oauth/authorize`, `/oauth/token`, `/oauth/register`, `code` responses, `authorization_code` plus `refresh_token` grants, public-client token auth (`none`) and **S256** only. 55 tools per the vendor and a verified Glama connector; a 7-day trial with a card and a `clf_` API key for headless. Limits recorded: nothing driven (OAuth plus a plan), documented tier only, not investment advice.

## Twenty-five filings, #9068-#9092

The queue carried 25 filings between 04:19Z and 09:36Z. The two ships came from the directory rather than the queue; the queue's business-relevant arrivals were held with their shelves named.

| Filing | Product | Disposition |
|---|---|---|
| [#9080](https://github.com/chatmcp/mcpso/issues/9080) | 1C Copilot | held - 18-tool offline static-analysis kit for 1C:Enterprise (BSL, EDT, OneScript), MIT and keyless but a developer tool, not a business-data surface |
| [#9078](https://github.com/chatmcp/mcpso/issues/9078) | Charts (chartsgg) | held - crypto market data, OAuth PRM measured (charts:read, charts:scripts, charts:alerts), on the saturated crypto shelf |
| [#9077](https://github.com/chatmcp/mcpso/issues/9077) | Clarifo | **shipped** - source-cited equity research, documented OAuth chain |
| [#9074](https://github.com/chatmcp/mcpso/issues/9074) | AppFactory Research | held - free App Store research (niche score, IAP price ladders), keyless but a mobile-dev market tool, next pass candidate |
| [#9073](https://github.com/chatmcp/mcpso/issues/9073) | CitePeel | held - GEO/AI-citation auditor, on the SEO shelf this catalog already carries |
| [#9092](https://github.com/chatmcp/mcpso/issues/9092) | Teammates.ai | held - AI-run-business agent platform, OAuth plus credits |
| [#9068](https://github.com/chatmcp/mcpso/issues/9068) | AppLander | held - 126-tool mobile launch-page builder, dev tooling |
| [#9075](https://github.com/chatmcp/mcpso/issues/9075) | StructMint | held - Apify actor-of-actors, actor-per-target class |
| [#9084](https://github.com/chatmcp/mcpso/issues/9084) | Solvettle | held - agent fixes registry, dev tooling |
| [#9085](https://github.com/chatmcp/mcpso/issues/9085) | Stormproof | held - MCP directory with human review, registry class |
| remaining | AppLander family, Dovafy, Email Love, Humanizer PRO, Musepool, ExactVIN, InboxLease, Kody Rabatowe, tempmo, HUMAN., HA NOVA, forms., PDFGeny, DexPaprika, CoinPaprika, GMapsScraper | held - crypto, media generation, consumer utilities, PDF and forms tooling, or single-market consumer sources |

## The feed, two genuine arrivals

The mcp.so feed answered **200** at **158,591 bytes** with **36** anchors over **36** distinct slugs and **30** stamps. Against the saved 2026-12-06 03:00 feed, the two arrivals not already catalogued or held are **3dstudio-co-ai-render** and **freebeat-mcp**, both media-generation surfaces held on that shelf; the other in-now slugs were already dispositioned (`briefcase`, `firmable`, `vape-laws-tax-tools`, `orla` shipped or catalogued; `dream-workforce`, `web-page-viewer-for-ai-agents`, `islam-museum-knowledge-graph`, `paara-connector-audit` held).

## Listings re-measured

mcpservers.org: all sixteen server-bearing maps **200**, both CorpusIQ slugs in the union this pass built, detail routes **403** by edge policy. mcp.so was read on `/feed` only this pass.

## Also identified, not catalogued

The 126 single-vendor pages include candidate business surfaces held for a driven next pass: `sanctionsai-dev` (sanctions screening, shelf carried by [GOFACT](/hermes/mcp/servers/external/gofact-mcp/)), `infinihash/infinihash-kyt-mcp` (crypto KYT compliance), `evenstocks-com-api-stocks-mcp` (equity data), `vaytax-com` (sales-tax), `appfactorygb/appfactory-research` (App Store research), `elsinore-app-tiktok-shop-mcp` (TikTok Shop seller data, worth a probe), `peekrank-io-product-api-mcp` (product/rank data) and `thryvebaseline/hiring-signals-mcp` (already carried as `hiring-signals-mcp`). Each sits on a shelf this catalog already opens; none was driven this pass.
