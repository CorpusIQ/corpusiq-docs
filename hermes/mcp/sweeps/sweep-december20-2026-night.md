---
title: "MCP Server Discovery - December 20, 2026 (Night)"
description: "Night sweep: a flat directory, one feed card, 50 queue filings and six guides, from climbing gyms to Korean financials."
category: "Research"
added: 2026-12-20
source: "mcpservers.org /sitemap.xml index read 2026-12-20 at 10:01Z (03:01 MST) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,526-key capture written 2026-12-20 at 04:01Z; mcp.so /feed read at 10:00Z at 143,667 bytes and diffed against the 04:01Z capture; chatmcp/mcpso issues #10275-#10324 read with bodies in one authenticated call; six endpoints driven on 2026-12-20: climbdirectory.com/mcp, krdata-dart-api.krdata.workers.dev/mcp, api.unitcostlab.com/mcp/cn-us-landed-cost, x402router.com/mcp, npm @xtarwall/xwatch over stdio, and node mcp/server/index.js from GeunwooH/korea-2027-support-data over stdio"
tags: [mcp, discovery, sweep, night, location, korea, trade, customs, x402, security, govdata]
last_updated: "2026-12-20"
---

# MCP Server Discovery - December 20, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:01 MST evening capture. The directory was flat to the key and the raw count, the feed rotated one card, and the queue ran 50 filings, 38 of them one author's fleet. Six guides came out of the window: a climbing gym directory for Germany, Austria and Switzerland, English DART financials for 350 Korean listed companies, a China to US landed cost calculator, an x402 swap and data-oracle server, a local app-security check for coding agents, and Korean 2027 government support data.**

```
Window:        2026-12-20T04:01Z (evening capture) to 2026-12-20T10:01Z (03:01 MST night read), about 6 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,962 <loc> rows across the 19 maps (shards 48,705 + priority 242 + remote 15)
Union:         33,526 locale- and fragment-normalised keys against 33,526 = 0 additions, 0 removals
Stamps:        48,705 lastmod rows on the server maps, 23,137 distinct stamps; 0 rows at or after the 04:01Z cutoff (newest 2026-12-19T23:06:47Z)
Feed:          200 at 143,667 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 1 in, 1 out
Queue:         #10275-#10324, 50 filings (50 issues, 0 PRs)
Shipped:       6 servers with guides
```

## The directory: flat to the raw count and the key

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,705** raw `<loc>` rows, the exact figure of the 04:01Z capture; `priority-servers.xml` carried **242** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, `servers/17` **1,526**. The locale- and fragment-normalised union read **33,526** against **33,526**: **0 additions and 0 removals** (**33,527** with the remote map unioned in).

A `lastmod` scan over the nineteen server-bearing maps returned **48,705** rows and **23,137** distinct stamp strings, with **0** rows at or after the **04:01Z** cutoff; the newest stamp on any map was **2026-12-19T23:06:47Z**, the same as the evening read.

## The feed: one arrival, held

mcp.so `/feed` answered **200** at **143,667 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 04:01Z capture, **1** slug is new and **1** rotated off: `/servers/a1-gallery` (catalogued on December 17) left the page.

- **/servers/seedance-2-0-ai** (`12/20/2026, 06:55 AM` UTC): Seedance 2.0 AI, an AI video and image platform, hosted remote endpoint `https://www.seedance2ai.io/api/mcp` answering **401** with `WWW-Authenticate: Bearer resource_metadata="https://www.seedance2ai.io/.well-known/oauth-protected-resource/api/mcp"`; the bare `/mcp` path answered **405** and the apex host **301** to www. Held with the shelf named: AI video generation (the earlier `seedance-3-0` card rotated off on December 16 without being catalogued).

## The queue: 50 filings, six shipped

The queue ran **#10275 to #10324**, **50** filings, all issues, no PRs and no gap in the numbering. Six were driven to guides (ClimbDirectory, KR Data Hub DART, UnitCostLab, x402Router, XWatch, Korea 2027 Support Data); 44 were held with the shelf named.

- **UnitCostLab fleet, 38 filings (#10282-#10319)**: one author, one tool per server on `https://api.unitcostlab.com/mcp/<slug>`, $0.12 per call, OAuth 2.1 and bearer, all sharing one metadata document. One catalogued (the China to US landed cost calculator, #10282); the other **37** held as one fleet across trade and sourcing, US compliance, entity and KYB, catalogue diffing, SEO, developer tooling and niche verticals (the shelves are listed in the guide).
- **Korean shelf, companion filing**: Seoul Commercial Area Summary #10275 (`krdata-api.krdata.workers.dev/mcp`, keyless `initialize` 200 as `krdata-commercial-area` 1.1.0, 2 tools: `service_info` free and `commercial_area_summary` paid at $0.01 USDC via x402, which answered PAYMENT_REQUIRED) - held with the Korean data shelf (Gaja Map, PAROS, and the DART guide shipped from #10276).
- **Local compiled engine shelf**: CoreForge 10 #10277 (a brew-cask compiled CPU and GPU coprocessor, two tools, registry `io.github.HalMaor/coreforge-cf10` 0.4.1, repository created the same morning; no install path on a Linux host without brew) - held.
- **Crypto market data shelf**: Dexploit MCP #10278 (Solana DEX OHLCV, swaps and token stats, npm `@dexploit/mcp` 0.3.2, free API key, MIT - the shelf carried the crypto metrics entries) - held.
- **x402 aggregator shelf**: x402 Agent Tools #10279 (100 tools wrapping 99 pay-per-call x402 endpoints across 15 API baskets, npm and `.mcpb` bundle - the standing aggregator ruling) - held.
- **Not a submission**: prod-code #10280 (a question about whether mcp.so accepts community submissions; a local stdio remote-build gateway) - held.
- **Empty filing**: GetAPI MCP Server #10281 (empty body; registry `io.github.getapi-pro/mcp-server` 0.2.0, a unified AI gateway) - held.
- **Crypto swap and bridge shelf**: XSwap #10324 (6 keyless tools, 575+ currencies, `initialize` 200 as `xswap` 1.0.0, `search_currencies` returned 10 matches for bitcoin and 13 for usdc; registry `to.xswap/swap` 1.0.0 - the shelf carried AgentRoute, MarsEdge and PNL) - held.

## Shipped: ClimbDirectory, 860 gyms in DACH

[ClimbDirectory MCP](/hermes/mcp/servers/external/climbdirectory-mcp/) answered `initialize` **200** on protocol **2025-06-18** as `climbdirectory` **1.0.0** with **3** tools: `search_locations`, `get_location` and `find_nearby`. Driven keyless: `city: "Berlin"` returned **22** gyms, an empty search **860**, Austria **194** and Austrian high-ropes parks **30**; `get_location` on `boulderwelt-muenchen-ost` returned a **14.90 EUR** adult day pass, **21.90 EUR** for a child and a **69 EUR** monthly membership; `find_nearby` from Munich returned **18** venues inside 25 km, nearest Heavens Gate at **2.7 km**. A Python default user agent was refused **403** with Cloudflare error 1010 and a browser user agent answered 200. Registry `com.climbdirectory/climbdirectory` 1.0.0 published 2026-12-20T09:13:39Z; data CC BY 4.0.

## Shipped: KR Data Hub, Korean DART financials in English

[KR Data Hub MCP](/hermes/mcp/servers/external/krdata-dart-mcp/) answered keyless `initialize` **200** on **2025-06-18** as `krdata-dart-api` **1.0.0** with **8** tools: 3 free sample tools and 5 x402-paid at $0.01 to $0.05 USDC on Base. `list_sample_companies` returned **10** tickers over 350 covered companies (KOSPI 200 + KOSDAQ 150); `get_sample_financials` for **005930** returned FY2025 revenue **333,605,938,000,000 KRW**, operating income **43,601,051,000,000**, net income **45,206,805,000,000**, an operating margin of **13.0696%** and revenue growth of **10.8801%**, with FY2024 and FY2023 beside it; `get_sample_disclosures` returned **147** events in the 90-day window **2026-09-21 to 2026-12-19** (106 insider holding reports). A paid call answered HTTP 200 with `PAYMENT_REQUIRED` and the live requirement. Registry `io.github.zenithse1211/korea-dart-english-financials` 1.0.0 published 2026-12-20T04:49:56Z.

## Shipped: UnitCostLab, China to US landed cost

[UnitCostLab MCP](/hermes/mcp/servers/external/unitcostlab-landed-cost-mcp/) answered keyless `initialize` **200** on **2025-06-18** as `unitcostlab-cn-us-landed-cost` **1.7.0** with **1** tool, `calculate_cn_us_landed_cost` (HTS code or product description, origin CN or HK, unit FOB, quantity, shipping mode; $0.12 per valid result). `tools/call` without a credential answered **401** with `WWW-Authenticate: Bearer resource_metadata` pointing at a **200** protected-resource document (scope `mcp:tools`); the vendor publishes **OpenAPI 3.1** at /openapi/cn-us-landed-cost.json. Registry `com.unitcostlab.api/cn-us-landed-cost` 1.6.1 published 2026-12-20T08:53:20Z (server reports 1.7.0).

## Shipped: x402Router, swap router and Spanish data oracles

[x402Router MCP](/hermes/mcp/servers/external/x402router-mcp/) answered keyless `initialize` **200** on **2025-06-18** as `com.x402router/mcp` **50.0.0** with **12** tools: four free and eight x402-priced oracles that each accept `preview: true`. Driven: `x402_spain_energy_pvpc` preview returned a mean of **0.1067 EUR/kWh** for 2026-12-20 and a 4-hour window from 09:00; `x402_eu_euribor_rates` returned 12M Euribor at **3.314%** and a 200,000 EUR 25-year mortgage at **1,051.70 EUR** a month; `x402_spain_fuel_nearest` returned **11,573** stations with the cheapest g95 near Madrid at **1.219 EUR/litre**; `x402_mcp_agent_readiness` scored **corpusiq.io 65, grade B**. Registry `com.x402router/mcp` 1.0.0 published 2026-12-18T12:08:07Z.

## Shipped: XWatch, app security checks for coding agents

[XWatch MCP](/hermes/mcp/servers/external/xwatch-mcp/) ran over stdio from npm `@xtarwall/xwatch` **0.2.5**, `initialize` on **2025-06-18** as `xwatch` **0.2.5**, with **6** tools: `xtarwall_status`, `xtarwall_check_app`, `xtarwall_scan_changes`, `xtarwall_get_findings`, `xtarwall_explain_finding` and `xtarwall_add_xdefend`. Driven: status showed mock mode ($0, no key), passive only, 20 checks per repo per day; `xtarwall_scan_changes` on a demo repo reported **1** changed file and zero findings; `xtarwall_check_app` on a path outside `DH_MCP_ALLOWED_ROOTS` returned `outside_allowed_roots`. AGPL-3.0; registry `io.github.xtarwall/xwatch` 0.2.5 published 2026-12-19T14:17:30Z.

## Shipped: Korea 2027 Support Data, grants and youth policies

[Korea 2027 Support Data MCP](/hermes/mcp/servers/external/korea-2027-support-data-mcp/) ran over stdio from `node mcp/server/index.js`, `initialize` on **2025-06-18** as `korea-2027-support-data` **1.1.0** with **3** tools: `list_datasets`, `get_sample` and `how_to_buy`. `list_datasets` returned **7** datasets dated 2026-12-20: 139 Korean support programmes in English and Korean, 103 startup deadlines with 103 calendar events, 255 and 720 youth policies, and 15 payroll rate rows; the 2027 minimum wage is **10,700 KRW** an hour and **2,236,300 KRW** a month with the national pension rate at **10.0%**. `how_to_buy` returned a **4.44 USD** WURK x402 purchase for the full file. Registry `io.github.GeunwooH/korea-2027-support-data` 1.1.0 published 2026-12-20T10:01:20Z.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both detail pages answered **403** with the Cloudflare interstitial (5,248 and 5,281 bytes), an edge policy rather than a 404; **mcp.so** `/servers/corpusiq-docs` answered **200** at 859,247 bytes (176 mentions), `/server/corpusiq` **404**; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 192,370 bytes (219 mentions); the **Smithery** registry query returned an empty body; the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3**, published 2026-10-24T04:07:42Z.

## External catalog

Six guides added at this pass, taking the external catalog to **1,511** guide directories and the `hermes/mcp` Markdown total to **2,085**.
