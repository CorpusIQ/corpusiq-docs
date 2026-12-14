---
title: "MCP Server Discovery - December 14, 2026 (Midday)"
description: "Three first appearances, each driven to a guide: a workers' comp and surety dataset, lease accounting and geothermal siting data."
category: "Research"
added: 2026-12-14
source: "mcpservers.org /sitemap.xml index read 2026-12-14 at 10:00 MST naming twenty maps; its sixteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same hour and diffed against the 30,883-key baseline written 2026-12-14 at 03:01 MST; mcp.so /feed read at 10:00 MST at 156,708 bytes; POST initialize, tools/list and tools/call requests against compbond.com, leaseproof.pages.dev and zemanium.com read between 17:05Z and 17:30Z"
tags: [mcp, discovery, sweep, midday, insurance, workers-compensation, surety, lease-accounting, geothermal, energy]
last_updated: "2026-12-14"
---

# MCP Server Discovery - December 14, 2026 (Midday)

**A directory wave of 427 new keys with no departures, a restamp behind it, four feed cards above the cutoff, and three servers driven to guides: a US workers' comp and surety dataset, a lease accounting calculator and a geothermal siting server.**

```text
Window:     2026-12-14T10:05Z to 2026-12-14T17:00Z, seven hours
Documents:  18 server-bearing, all 200 (sixteen numbered shards, priority, remote)
Raw:        46,483 <loc> under /servers/ (46,224 shards + 259 priority;
            the remote map carries 15 rows outside /servers/)
Union:      31,310 locale- and fragment-normalised keys
            427 additions, 0 removals
Stamps:     42,738 stamped rows of 46,224 shard rows, 40 at or after the cutoff
            resolving to 27 distinct slugs, all 27 already held (a restamp)
Feed:       200 at 156,708 bytes, 40 anchors over 33 distinct slugs, 30 stamped
            newest stamp 12/14/2026 04:36 PM
Queue:      #9760-#9809, 50 filings (the night pass left no queue record)
Shipped:    3 servers with guides
```

## The directory: 427 additions, no removals, every one unstamped

`/sitemap.xml` names **twenty** maps. Eighteen are server-bearing: sixteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The shards carried **46,224** raw `<loc>` rows against **45,698** at the 03:01 MST capture, priority held **259** and remote **15**, for **46,483** under `/servers/`. The locale- and fragment-normalised union read **31,310** keys against the **30,883** baseline: **427 additions and 0 removals**.

The wave is mostly one vendor's page fleet and owner/repo pages, not a product wave. **137** are `usefulapi-io-*` per-application pages from the UsefulAPI aggregator (the standing aggregator ruling covers it), **91** are owner/repo paths, **33** are documentation routes, **11** are `apify-com-*` actors on the Apify-actor class, **9** are GitHub tree paths and the remaining **145** are single-segment vendor pages. Only **91** of the 427 carry a business-function token in the slug.

None of the 427 is stamped. `lastmod` stamped **42,738** of the **46,224** shard rows, with **40** at or after the **10:05Z** cutoff, collapsing to **27** distinct slugs, and all **27** sit in the baseline. The newest stamp is **2026-12-14T11:31:27Z** on `usame794/snapchat-ads-mcp`. The window is therefore a wave of creations the directory never stamped, beside a small restamp of held pages.

## The feed: four cards above the cutoff

`/feed` answered **200**, decompressed at **156,708 bytes**, with **40** anchor occurrences over **33** distinct slugs and **30** stamps. The parser returned **26** server rows. Four cards sit above the **10:05Z** cutoff: `llm-prices` at **16:36Z** (a hosted LLM API price list), `dynatrace-managed-mcp-171c19` at **13:04Z** (self-hosted Dynatrace), `optiway-delivery-route-optimization` at **10:14Z** (courier route optimisation) and `zenith-code` at **10:07Z** (US and Japanese stock data). All four were held on named shelves: pricing data for developer tools, observability, delivery routing and stock research. Every other card had already been dispositioned by the December 13 and December 14 night passes.

## The queue: 50 filings, and the night gap noted

The queue ran **#9760** to **#9809**, **50** filings. The December 14 night pass published five guides and a sweep page but left no TASK_HISTORY row, no gate-log row and no root `.last-sweep` stamp; its last queue record was the December 13 evening pass at **#9759**, so this pass reads from **#9760**. Three ships came out of these fifty filings and three more came out of the directory.

## Ships

**[CompBond MCP: Workers' Comp and Surety Bond Data](/hermes/mcp/servers/external/compbond-mcp/)** (queue #9804) is the US workers' compensation and surety shelf. Keyless and read-only as **com.compbond/us-wc-surety 1.0.0** on **2025-06-18**, seven tools. Measured: `lookup_class_code` on `roofing` with state `TX` returned code **5551** at a **9.8 to 34.5** rate range, midpoint **22.15**, a Texas **0.79** multiplier and an estimated **17.5** per 100 payroll; `lookup_state_wc` on Texas returned NCCI / TDI, the #1 non-subscriber rule, **Form DWC-005** at five or more staff and a ghost policy at **$700 to $1,150** a year; `lookup_state_bond` on California returned the **$25,000** CSLB contractor bond, **$50,000** dealer bond, **$15,000** notary bond and the **$20** notarial fee from **January 1, 2027**; `lookup_state_settlement` on New York returned a **$1,281.50** weekly cap, **312** arm weeks and a **$399,828** arm maximum; `lookup_bls_injury_rate` on roofing returned five SOII years with TRC **3.1** in 2025; `lookup_bls_wage_adequacy` on California returned a **$1,875** average weekly wage and a **94.1%** cap ratio; `list_open_datasets` returned **11** CC BY 4.0 datasets. Five limits recorded, led by the rate being a public benchmark range rather than a filed loss cost.

**[LeaseProof MCP: IFRS 16, ASC 842 and FRS 102 Leases](/hermes/mcp/servers/external/leaseproof-mcp/)** (directory arrival `mvdi/leaseproof-mcp`) is the lease accounting shelf. Keyless as **leaseproof 0.1.0** on **2025-06-18**, five tools of which two answer without an account. Measured: `lease_classify` on ASC 842 returned `operating` with the term at **71.4%** of economic life and the present value at **83.3%** of fair value; on IFRS 16 with a **6-month** term it returned the short-term exemption; on FRS 102 with **3,000** of new IT equipment it returned the low-value exemption under the revised Section 20; `lease_calculate` on an IFRS 16 lease of **60** monthly payments of **2,500** at **6%** with **3%** escalation and **1,200** initial direct costs returned a liability of **137,508.55**, a right-of-use asset of **138,708.55**, total interest of **21,765.53**, **61** balanced journal entries and **4 of 4** checks passed. Three tools (`lease_transition_frs102`, `lease_remeasure`, `lease_workpaper_export`) answered an account-and-credits requirement of **3**, **3** and **5** credits, and the registry version **1.0.0** is ahead of the **0.1.0** the endpoint reports.

**[Zemanium MCP: Geothermal Depth, Casing and Cost Data](/hermes/mcp/servers/external/zemanium-mcp/)** (queue #9794) is the geothermal siting shelf. Keyless as **zemanium 1.1.0** on **2025-03-26**, eleven tools. Measured: `get_depth_to_temperature` at **39.5, -119.5** returned median depths of **3.01 km** to 150 °C and **8.73 km** to 400 °C from a cell of **161** measured heat-flow sites; `get_superhot_rock_sites` led with a **250 mW/m²** site at **84.5%** chance and **$133.87** per kW-heat; `calculate_casing_thermal_stress` returned **950 MPa** at peak against **424 MPa** minimum yield and a simulated failure chance of **1**; `get_geothermal_cost_cases` returned **25** simulated cases from **$48.05** to **$374.75** per MWh; `get_nevada_plant_output` returned **5,031,338 MWh** for the state in 2025; `get_project_red_record` returned two reported months at **242 °F** and **316 °F**; `get_superhot_wells_record` returned **21** wells. Four tools listed and not driven; the cost filter for **250 °C** returned zero cases because the 25 sit at 200 and 240.

## Held with the shelf named

`TellTheAI` (#9764) on the local business directory shelf carried by Quilco Marketplace and Kirah Local Services; `Shoulu` (#9807) on the saturated SEO diagnostics shelf; `Tensorust Restricted Parties` (#9801) on the KYB and sanctions shelf; `AdBanana` (#9803) on the ads shelf; `Alta` (#9793) on the OAuth sales CRM shelf; the ead pair (#9788, #9792) on e-signature; `ClawCall` (#9762) on telephony; `Picorn`, `One Dollar Logo Maker`, `WarpPix` peers on design and media; `AutoShort`, `StoryShort`, `ZapCap`, `Agent Reels`, `FacefxLive`, `GeoBroll`, `WryPix`, `Dot` on media generation and editing; `BeatAPI` filings again on media generation; `meettako` on social scheduling; `Open Sunsama` and `Dommy` on personal planners and habits; `Skybox Mail`, `OmniMail` on inbox clients; `Vodka GTA` on gaming; `Matimo`, `deskhatch`, `Paritrix`, `PQBlocks`, `live-voice-control-mcp`, `FullStacked Cloud` and `truthlens-openaudit` on developer tooling; `STAS` and `Outliyr` on health and fitness; `Kituno`, `Work4Bots`, `Novair` on workspace builders, bot relay and agency services; `Tradeeon` on trading; `Apify Scrapers` and `Package and MCP Install Check` on the Apify-actor class; `Omkar Cloud` on scrapers; `On Munseo` on regional documents.

## Listings re-measured

mcpservers.org carries both CorpusIQ slugs in the canonical union (`corpusiq-io`, `corpusiq/corpusiq-docs`). mcp.so `/servers/corpusiq-docs` **200** at **856,031 bytes**, `/servers/corpusiq` **404** with filing **#3537** open. Glama connector `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **550,234 bytes** and `/mcp/servers/corpusiq-io` **200** at **42,330 bytes**. Smithery registry search API **500** recorded unmeasured. Official registry `io.corpusiq/multi-source-mcp` **1.0.3** isLatest. Anthropic watcher exit **0** over **1,303** pages, listed **False**.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Ecosystem Sweeps](/hermes/mcp/sweeps/)
