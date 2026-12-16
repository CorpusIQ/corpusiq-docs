---
title: "MCP Server Discovery - December 16, 2026 (Midday)"
description: "Midday sweep: one listing removed, 149 slugs restamped, seven feed cards held, and two servers driven to guides."
category: "Research"
added: 2026-12-16
source: "mcpservers.org /sitemap.xml index read 2026-12-16 at 10:00 MST naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 32,882-key capture of the 03:00 MST night sweep; mcp.so /feed read at 10:00 MST at 158,947 bytes and diffed against the 03:00 MST capture; chatmcp/mcpso issues #9971-#10009 read with bodies in one authenticated call; https://packopt.xyz/mcp initialized and driven keylessly and https://hydro.ai4wa.com/api/mcp probed for 401 and its OAuth metadata on 2026-12-16"
tags: [mcp, discovery, sweep, midday, logistics, hydrology, keyless, oauth]
last_updated: "2026-12-16"
---

# MCP Server Discovery - December 16, 2026 (Midday)

**The 10:00 MST tick, seven hours after the 03:00 MST night sweep closed. The directory lost one listing and restamped 149 others without adding a key; the feed turned over seven cards, all held; and the 39 queue filings carried two guides - a keyless parcel-cartonization engine and an OAuth-gated hydrology platform.**

```
Window:        2026-12-16T10:03Z (03:00 MST night capture) to 2026-12-16T17:05Z (10:00 MST midday sweep), about seven hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,229 <loc> rows across the 19 maps (shards 47,971 + priority 243 + remote 15); 48,214 under /servers/
Union:         32,881 locale- and fragment-normalised keys against 32,882 = 0 additions, 1 removal
Stamps:        149 lastmod rows at or after the 10:03Z cutoff over 149 distinct slugs (newest 2026-12-16T12:57:27Z)
Feed:          200 at 158,947 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 7 slugs new since the 10:03Z capture
Queue:         #9971-#10009, 39 filings, no gaps
Shipped:       2 servers with guides
```

## The directory: one removal, no additions, 149 restamps

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200** for **48,229** raw `<loc>` rows across the nineteen maps - **48,214** of them under `/servers/` (shards **47,971**, priority **243**; the remote map's **15** rows are not server paths).

Against the 03:00 MST capture, raw fell **58** entries by URL-form churn in the shards while every per-map distinct count held except `servers/17`, which moved **882** to **881**. The locale- and fragment-normalised key set read **32,881** against **32,882**: **0 additions and 1 removal**. The removed key is `https://mcpservers.org/servers/app-comparinger-com-ai`, which had been in the previous capture, is absent from every map on a raw-text search for `comparinger` (0 hits), and has never been catalogued or named in any sweep ledger.

A `lastmod` scan across the nineteen maps returned **149** rows at or after the **10:03Z** cutoff over **149** distinct slugs, all already in the capture - restamps, not arrivals - with the newest stamp **2026-12-16T12:57:27Z**. A scan cut at **04:00Z** returned **374** rows over **312** slugs, showing the restamping began just after the night capture.

## The feed: seven new cards, all held

mcp.so `/feed` answered **200** at **158,947 bytes** with **37** card links over **37** distinct slugs (33 `/servers/` and 4 `/agents/`) and **30** stamps. Against the stored 10:03Z night capture, **7** slugs are new and **7** left the page; **7** stamps fall at or after the cutoff, the newest **12/16/2026, 03:46 PM** UTC.

The seven arrivals were held with the shelf named: **Field Ascend** (`/agents/field-ascend`, the field-service management shelf, also queue #9982), **0x Cloud** (`/servers/0x-cloud`, cloud VPS for agents, the VPS and hosting shelf), **AI News Today MCP: AI Release Radar** (`/servers/ai-news-today-mcp-ai-release-radar`, the AI release-intelligence shelf carried by Havoptic), **Caspian** (`/servers/caspian`, agent access and governance gateway, the governance shelf beside ContextGate), **CleanTalk MCP server** (`/servers/cleantalk-mcp-server-3a3f12`, the anti-spam and email-verification shelf), **iRender GPU Cloud** (`/servers/irender-gpu-cloud-ff7016`, the GPU cloud shelf) and **wayposts** (`/servers/wayposts`, live status pages, the status and uptime shelf).

## The queue: thirty-nine filings

The queue ran **#9971 to #10009**, **39** filings with no gaps, bodies read in one authenticated call. Two produced ships (**PackOpt #9980**, **AgenticHydroMate #10001**); the other **37** were held with the shelf named below.

**Held, with the shelf named:** **YC Jobs** (#9971, Apify actor), **BeatAPI Opus 5.6** (#9972, LLM API reseller), **YouCanSeeEverything** (#9973, social reading via the user's browser session), **ead-factory** (#9974), **ead-enterprise-suite** (#9977) and **gocertius** (#9978) (e-signature shelf), **FreeAIFloorPlan** (#9975, residential floor-plan shelf), **Inkforge** (#9976, tattoo stencil shelf), **telegram-cn-search-mcp** (#9979, messaging search shelf), **Tiiny Host** (#9981, site publishing shelf), **Field Ascend** (#9982, field-service management shelf), **X-Ray Onchain** (#9983, crypto wallet-analytics shelf), **SpecPack** (#9984, developer tooling), **Kloakd** (#9985, web scraping shelf), **SproutGigs** (#9986, micro-job marketplace shelf), **Tapely** (#9987, transcription shelf), **Vesper by SypherScore** (#9988, crypto funding-rate shelf), **Immowelt** (#9989, Apify actor), **b2b-intel-mcp** (#9990, the SEC filings shelf and the tender shelf), **web-intel-cli** (#9991, web-audit shelf), **Gelbe Seiten Scraper** (#9992, Apify actor), **TestMu Embody** (#9993, device-farm shelf), **HypePaper** (#9994, ML research shelf, the fair-eo-mcp precedent), **MCPShield** (#9995, MCP security shelf), **GetBrazilVisa** (#9996, immigration-service shelf), **JYOTISH.info** (#9997, astrology shelf), **Videofy** (#9998, video generation shelf), **Moordeck** (#9999, browser automation shelf), **SatuMotion** (#10002, video generation shelf), **YoodaAI** (#10003, interview-prep shelf), **Soul Yatri** (#10004, astrology shelf), **FeedMCP** (#10005, social and ad-library shelf), **Rankglass** (#10006, ASO shelf carried by sonar-aso-mcp and ASOClimb), **mazelu-hx-mcp** (#10007, empty issue body and no endpoint, industrial-equipment shelf), **TurnShift** (#10008, on-call scheduling shelf) and **Map2Minecraft** (#10009, consumer gaming novelty shelf).

## Shipped: PackOpt, 3D cartonization and DIM-weight quotes with no key

[PackOpt MCP](/hermes/mcp/servers/external/packopt-mcp/) answered `initialize` **200** keylessly, stateless, as **packopt-mcp 2.2.0** on protocol **2025-03-26**, and `tools/list` returned **8** keyless tools. Driven: `pack_order` on two mugs and a soy candle (US zone 5) chose the US-100806 carton at **$8.15** USPS Ground Advantage and **$9.43** all-in landed, **11/11** invariants passed, "already optimal"; `compare_carrier_dim` on 300x200x150 mm at **800 g** returned USPS Ground Advantage **$7.12** against UPS Ground Commercial **$28.33** (DIM-139 triggered, **5 lb** billed on 1.76 lb actual) and FedEx Home **$28.97**; `calculate_pallet_tihi` on 400x300x250 mm cartons at 5 kg returned **ti 10 x hi 6 = 60**, area **96.9%**, cube **86.3%**, CoG **842.6 mm**; `lookup_sku_dimensions` on `vitamin c serum` matched a **46 x 46 x 118 mm** **135 g** prior; `optimize_box_fleet` on its benchmark returned **K=3** and a die-cut worth **$29,576** a year; `audit_ppwr_compliance` on a one-mug EU order returned **85.0%** empty baseline and **64.0%** optimal, both non-compliant, **4.2 L** of void air removed; `audit_order_batch` on three orders returned **$4.38** (**17.3%**) at a **666.67** monthly multiplier; `pack_mixed_pallet` on 44 cartons returned one US GMA pallet at **47.0%** fill and **192.0 kg**, physics and LIFO verified.

## Shipped: AgenticHydroMate, hydrology behind OAuth

[AgenticHydroMate MCP](/hermes/mcp/servers/external/agentic-hydromate-mcp/) answered a keyless `initialize` with **HTTP 401** and `WWW-Authenticate: Bearer realm="AgenticHydroMate MCP"`. Its OAuth discovery is complete at the bare routes: the protected-resource document (200) names `https://hydro.ai4wa.com/api/mcp` and `scopes_supported` `openid`, `profile`, `email`; the `/api/mcp`-suffixed well-known route is 404; the authorization-server metadata (200) carries an `authorization_code` grant and a `registration_endpoint` (`/api/mcp/oauth/register`). The vendor's developer page and `llms.txt` state **92 MCP tools** in ten categories over **nine datasets** (CAMELS-US, LamaH-CE, seven Caravan subsets), an OGC API - Features endpoint at `/api/ogc`, and **85 of 92 tools read-only**. No tool was called; `tools/list` needs a token, so the counts are the vendor's own.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** LISTED under both forms in the canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`); **mcp.so** `/servers/corpusiq-docs` **200** at **857,063 bytes** titled *Corpusiq Docs MCP Server: Tools, Setup & Config*; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at **190,794 bytes**; **smithery.ai** registry query returned **500** as a query-surface error and both server page forms **404** (recorded as page routing, not a delisting; not resubmitted); **Anthropic** watcher exit **0** (1,311 pages, listed false).

## External catalog

Two guides added at this pass, taking the external catalog to **1,460** guide directories and the `hermes/mcp` Markdown total to **2,021**.
