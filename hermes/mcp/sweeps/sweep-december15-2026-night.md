---
title: "MCP Server Discovery - December 15, 2026 (Night)"
description: "A flat directory and a flat feed at a six-hour gap; 23 queue filings, two keyless data surfaces driven to guides."
category: "Research"
added: 2026-12-15
source: "mcpservers.org /sitemap.xml index read 2026-12-15 at 03:00 MST naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 32,507-key capture written 2026-12-15 at 04:03Z; mcp.so /feed read at 03:00 MST at 156,668 bytes; chatmcp/mcpso issues #9862-#9885 read with bodies in one authenticated call; POST initialize, tools/list and tools/call requests against https://mineralsterminal.com/mcp and https://eodata.bvlabs.ai/mcp"
tags: [mcp, discovery, sweep, night, critical-minerals, export-controls, earth-observation, benchmark, keyless]
last_updated: "2026-12-15"
---

# MCP Server Discovery - December 15, 2026 (Night)

**The 03:00 MST tick, six hours after the 21:00 MST evening capture closed. The directory was flat on all three counts and the feed carried no card above the cutoff; the 23 queue filings were the only new material, and two of them were keyless data surfaces driven to guides: a mineral export-control register and an Earth-observation benchmark catalogue.**

```
Window:        2026-12-15T04:03Z to 2026-12-15T10:01Z (about six hours)
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           47,753 <loc> under /servers/ (47,476 shards + 262 priority + 15 remote)
Union:         32,507 locale- and fragment-normalised keys on both captures
               0 additions, 0 removals
Stamps:        44,186 stamped rows, 0 at or after the 04:03Z cutoff
               newest stamp 2026-12-15T01:10:30Z
Feed:          200 at 156,668 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps
               0 above cutoff; newest stamp 12/15/2026, 01:02 AM UTC (akool, already held)
Queue:         #9862-#9885, 23 filings (#9863 returns 404)
Shipped:       2 servers with guides
```

## The directory: flat on three counts

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200** for **47,753** raw `<loc>` rows under `/servers/` (shards **47,476**, priority **262**, remote **15**). Every per-map distinct count matched the 04:03Z capture, the locale- and fragment-normalised union read **32,507** on both bases, and a `lastmod` scan across the server maps returned **44,186** stamped rows with **0** at or after the **04:03Z** cutoff (newest **2026-12-15T01:10:30Z**).

## The feed: no card above the cutoff

mcp.so `/feed` answered **200** at **156,668 bytes** with **37** card links over **37** distinct slugs (33 `/servers/` and 4 `/agents/`) and **30** stamps. The newest stamp is **akool** at **12/15/2026, 01:02 AM** UTC, which sits before the **04:03Z** cutoff and was held on the media-generation shelf by the evening pass. No card arrived in the window.

## The queue: 23 filings among #9862 and #9885

The queue ran **#9862 to #9885**. **#9863** returns **404**; the remaining **23** filings were read with their bodies in one authenticated call. Two produced ships (Critical Minerals **#9866**, FAIR-EO Hub **#9884**); the other 21 were held with the shelf named below.

## Shipped: two keyless data surfaces

**[Critical Minerals MCP](/hermes/mcp/servers/external/critical-minerals-mcp/)** (queue `#9866`) answers `initialize` **200** keyless as **critical-minerals 1.0.0** on **2025-06-18**, `tools/list` **200** with **8** tools (**6** keyless, **2** Pro-gated). Measured: `list_minerals` returned **7** minerals at `as_of` **2026-12-14** (cobalt **1** restriction, copper **1**, graphite **4**, lithium **2**, manganese **2**, nickel **2**, rare-earths **6**; event and supply counts **0** on all seven); `search_restrictions` returned **13** records (**9** export-licence, **2** import-restriction, **1** export-ban, **1** other; **6** in-force, **6** suspended, **1** revoked; **11** CN, **1** EU, **1** US); `get_restriction` on `cn-medium-heavy-rare-earths-2025-57` returned status **suspended** with the **8 November 2025** start, Announcement No. 70 of 2025 suspending it from **7 November 2025** and Announcement No. 58 of 2026 continuing the suspension from **11 November 2026 to 10 January 2027**, **10** products listed (HS **28053019** on the metals); a graphite record in force since **2024-12-01**; `get_mineral_supply` and `list_events` returned **0** with an explicit note; `get_restriction_history` and `export_restrictions` answered **401** `invalid_token` at `tools/call`.

**[FAIR-EO MCP](/hermes/mcp/servers/external/fair-eo-mcp/)** (queue `#9884`) answers `initialize` **200** keyless as **fair-eo-mcp 1.0.0** on **2025-06-18** with a session id, `tools/list` **200** with **9** read-only tools. Measured: `get_catalog_stats` returned **278** datasets, **150** models and **1,240** experiments (generated **2026-12-15T09:00:33.726Z**; SemanticSegmentation **124**, MulticlassClassification **63**, ObjectDetection **47**, ChangeDetection **29**, MultilabelClassification **13**; **48** licence buckets, **57** CC BY 4.0 and **84** unknown); `search_datasets` on `flood` returned **16** datasets led by `california_flood` and `etci2021floods`; `get_dataset` on `pastis_hd` returned **4,226** training samples, **20** classes, **10** bands and the arXiv **2404.08351** citation; `benchmark_leaderboard` on `pastis_hd` returned **20** runs over **10** models on IOU mean with SegFormer **0.2235** first; `runtime_leaderboard` put MANet first at **542.914** seconds.

## Held, with the shelf named

From the queue: **Quanhu Drinkware** (`#9862`, single-vendor factory catalogue, the single-vendor catalogue shelf per the cigo240920 precedent), **Tokenify** (`#9864`, media generation), **ApexFetch Google Ads Transparency & LinkedIn Ad Library** (`#9865`, Apify actor), **Clarvu** (`#9867`, marketing automation, **403** `REQUEST_ORIGIN_INVALID` at probe), **Siftctx** (`#9868`, local context-compression proxy, developer tooling), **Vynqlo** (`#9869`, gift cards and AI-subscription resale, the InstantCore Store resale hold), **Universal Netlist** (`#9870`, EDA and PCB, the blackstar-router hardware and EDA hold), **Plaintext** (`#9871`, local password manager, security shelf), **Apify B2B Lead and RAG suite** (`#9872`, Apify distribution), **Pubfly** (`#9873`, app-store releases, the App Store Connect shelf), **ApexFetch Agent Tools** (`#9874`, Apify distribution), **Marka** (`#9875`, second-hand marketplace), **SeedVR2** (`#9876`, media generation; two keyless estimation tools, OAuth for jobs), **FindWorkEmails** (`#9877`, email finder and verifier; one keyless estimation tool), **DepthCarve** (`#9878`, CNC and laser relief depth maps, the machining shelf; two keyless estimation tools), **computer-use-mini** (`#9879`, browser and desktop automation), **TikTok LIVE MCP** (`#9880`, social data behind a tik.tools key), **PickTime** (`#9881`, appointment scheduling, Cloudflare **403** at probe), **Praxloop** (`#9882`, developer workflow harness), **Gurify** (`#9883`, job search and resume, jobs shelf, Cloudflare **403** at probe) and **PWBULL Machinery Catalog** (`#9885`, single-vendor machinery catalogue, the single-vendor catalogue shelf).

From the feed: nothing arrived above the cutoff; `akool` stays held on the media-generation shelf.

## Listings re-measured

mcpservers.org carries both CorpusIQ slugs in the canonical union (`servers/corpusiq-io`, `servers/corpusiq/corpusiq-docs`). mcp.so `/servers/corpusiq-docs` **200** at **856,793 bytes** and `/servers/corpusiq` **404** (filing **#3537** open since 2026-08-12). Glama connector `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **549,341 bytes**. The Smithery, official-registry and Anthropic legs were measured by the listing audit and are not re-measured here.

## External catalog

Two guides added at this pass, taking the external catalog to **1,451** guide directories and the `hermes/mcp` Markdown total to **2,007**.
