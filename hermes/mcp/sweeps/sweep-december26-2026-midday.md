---
title: "MCP Server Discovery - December 26, 2026 (Midday)"
description: "Midday sweep: flat canonical with one removal, 2 probe feed cards, 24 queue filings, four guides: World Train Map, China Trip Team, WedAdvisor, Exato Digital."
category: "Research"
added: 2026-12-26
source: "mcpservers.org /sitemap.xml index read 2026-12-26 at 10:02 MST (2026-12-26T17:02Z) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared key-for-key against the 10:01Z capture written 2026-12-26; mcp.so /feed read at the same minute at 142,869 bytes and compared card-for-card against the 10:01Z capture; chatmcp/mcpso issues #10760-#10783 read with bodies in one authenticated call; https://worldtrainmap.com/mcp, https://chinatripteam.com/mcp, https://mcp.wedadvisor.com/mcp and https://mcp.exato.digital/public probed keylessly from 17:05Z to 17:20Z (initialize, tools/list and five to eleven tools/call each); the official registry records com.worldtrainmap/atlas 1.2.1, com.chinatripteam/china-travel-planner 1.0.0, com.wedadvisor/wedding-planning 0.1.0 and digital.exato/mcp-exato 0.3.0 read the same hour; the WedAdvisor protected-resource document read at https://mcp.wedadvisor.com/.well-known/oauth-protected-resource; the mcp.so detail pages for rt-probe-server and rt-stdio-probe read the same hour; listing surfaces re-measured: mcpservers.org canonical carries corpusiq-io and corpusiq/corpusiq-docs, mcp.so /servers/corpusiq-docs 200 at 858,972 bytes, glama.ai/mcp/servers/CorpusIQ/corpusiq-docs 200 at 223,761 bytes, smithery page 404 on the www host and registry.smithery.ai did not resolve from this egress; scripts/anthropic_directory_watch.py exit 0 (scanned 1,316 pages, listed False)"
tags: [mcp, discovery, sweep, midday, travel, rail, china, visa, wedding, brazil, cnpj, keyless]
last_updated: "2026-12-26"
---

# MCP Server Discovery - December 26, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:00 MST night capture. The directory was flat with one removal, the feed's two arrivals are probe fixtures, the queue carried twenty-four filings, and four of them earned guides: World Train Map, China Trip Team, WedAdvisor and Exato Digital.**

```
Window:        2026-12-26T10:01Z (03:00 MST night read) to 2026-12-26T17:02Z (10:00 MST midday read), about 7 hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           52,748 shard <loc> rows plus priority 258 and remote 15
Union:         37,258 keys against 37,259 = 0 additions, 1 removal
Stamps:        49,234 lastmod rows, 34,879 distinct stamps; 233 rows at or after the 10:01Z cutoff over 203 keys (0 new, 203 restamps, newest 2026-12-26T14:57:36Z)
Feed:          200 at 142,869 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 2 in, 2 out
Queue:         #10760-#10783, 24 filings
Shipped:       4 servers with guides
```

## The directory: flat key set, one removal, raw churn inside the shards

`/sitemap.xml` still names **23** maps - nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml` - and all **21** server-bearing maps answered **200**. The nineteen shards hold **52,748** raw `<loc>` rows against **52,702** at the 10:01Z capture (+46 spread across twelve shards), `priority-servers.xml` **258** rows over **34** keys against 257, and `remote-mcp-servers.xml` **15** rows over **15** keys; `static.xml` (814 rows, 424 keys) and `skills.xml` (13,124 rows, 13,124 keys) are unchanged.

Every per-map distinct count held except `servers/19`, **1,260** to **1,259**: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each. The locale- and fragment-normalised union reads **37,258 keys against 37,259** - **0 additions and 1 removal**.

- **The one removal is `/servers/bannerproof-app-mcp`** (was in `servers/9`). It carried one spelling only and was present in both the 10:01Z and the prior 21:00 MST captures, so this is a delisting rather than a duplicate-form flip.
- **The raw rise of 46 across twelve shards is churn, not arrivals.** The key set did not grow on any shard; the per-map distinct counts hold and the one fall is in `servers/19`.
- `servers/19` stayed at the ~1,260 level the night refill brought it to (1,260 to 1,259 keys, raw 1,351 to 1,377); no new wave appeared.

A `lastmod` scan over the twenty server maps returned **49,234** rows and **34,879** distinct stamps, with **233** rows at or after the **10:01Z** cutoff over **203** keys - **0** of them new and **203** restamps. Newest stamp **2026-12-26T14:57:36Z**.

## The feed: two probe fixture arrivals

mcp.so `/feed` answered **200** at **142,869 bytes** against the stored 10:01Z capture's 143,435. The document holds **37** anchors over **37** distinct slugs (**35** `/servers/`, **2** `/agents/`) and **30** paired slug-and-stamp tuples, the same stamp count as the capture.

- **In:** `/servers/rt-probe-server` stamped `12/26/2026, 09:06 AM` UTC and `/servers/rt-stdio-probe` stamped `12/26/2026, 09:15 AM` UTC.
- **Out:** `/agents/sparkray` and `/servers/stackwatch`.

Both arrivals are **probe fixture listings**, not products: the `rt-probe-server` mcp.so page (200 at 101,442 bytes) describes "RT Probe Server is a remote MCP server", and the `rt-stdio-probe` page (200 at 90,265 bytes) carries the Model Context Protocol Python SDK description. Recorded, not catalogued.

## The queue: twenty-four filings, four shipped

The queue ran **#10760-#10783**, twenty-four filings inside the window, read with bodies in one authenticated call. Four were catalogued; twenty were held with the shelf named.

### Shipped

- **[World Train Map MCP](/hermes/mcp/servers/external/worldtrain-map-mcp/)** (#10782) - keyless `initialize` **200** on **2025-06-18** as `worldtrainmap` **1.2.1**, **7** tools. `atlas_stats` returned **1,602** routes, **120** countries, `totalRouteKm` **541,582**, `lineKm` **359,700**, **670** city-pair guides; `get_route` Glacier Express **291** km, top **90** km/h, opened **1930**, **250,000** passengers a year, the 291-bridges highlight; `night_trains` total **140**; `routes_in_country` Switzerland **71**; `city_pair` Lyon to Paris **1h 56m** direct. Registry `com.worldtrainmap/atlas` **1.2.1** published **2026-12-26T15:52:00Z**. First passenger-rail atlas in the catalog.
- **[China Trip Team MCP](/hermes/mcp/servers/external/china-trip-team-mcp/)** (#10761) - keyless `initialize` **200** on **2025-06-18** as `china-trip-team` **1.0.0**, **3** tools, no instructions string. `check_china_visa_entry` France: unilateral 30-day visa-free to **31 December 2028** (`last_verified` **2026-12-01**); Singapore: mutual exemption since **9 February 2024**; United States: **240-hour visa-free transit only**, 65 ports in 24 provinces. `build_china_itinerary` Beijing 4n to Xi'an 2n to Chengdu 3n = **10 days, 9 nights**, rail legs **4h 10m** and **3h 5m**; a call without `stops` returned `isError: true` listing the eight cities. `lookup_china_travel_guide` Alipay and halal guides `verified_at` **2026-11-04**. Registry `com.chinatripteam/china-travel-planner` **1.0.0** published **2026-12-26T10:16:37Z**.
- **[WedAdvisor MCP](/hermes/mcp/servers/external/wedadvisor-mcp/)** (#10766) - keyless `initialize` **200** on **2025-06-18** as `wedadvisor` **0.1.0**, **68** tools, `websiteUrl: https://www.wedadvisor.com/mcp`. Public tools keyless: `get_locations` Sydney to `sydney/nsw/au`; `wedding_search_vendors` photographer returned **20** vendors page 1; `wedding_get_vendor_details` Lightheart Photo And Video profile. Owner tools returned **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.wedadvisor.com/.well-known/oauth-protected-resource"` and body `{"error":"Sign in to use this tool."}`; the protected-resource document answered **200**, naming a Supabase authorization server, bearer header auth and `scopes_supported: ["openid"]`. Registry `com.wedadvisor/wedding-planning` **0.1.0** published **2026-12-25T20:09:21Z**. First wedding entry in the catalog; links to EasyRegistry (#10765, held beside it).
- **[Exato Digital MCP](/hermes/mcp/servers/external/exato-digital-mcp/)** (#10772) - keyless `initialize` **200** on **2025-06-18** as `exato` **0.3.0**, **4** tools. `exato_flashcheck_cnpj` on Petrobras `33000167000101`: overall **red**, Financeiro e Trabalhista red, the other four neutral, share capital **R$ 205,431,960,490.52**, **670** establishments, **8** partners, data updated **2026-12-01**; Banco do Brasil `00000000000191`: all five **neutral**, **7,906** establishments, **41** partners. `exato_search_docs` FlashCheck returned 2 pages; `exato_read_doc` returned the 18,496-character FlashCheck page. Registry `digital.exato/mcp-exato` **0.3.0** published **2026-12-26T01:48:49Z**. First Brazilian CNPJ check in the catalog (`cnpj` appeared zero times in the external index).

### Held, with the shelf named

- \#10762 Zoid Software Data Tools - Apify actor shelf.
- \#10763 CBAM Calculator - carbon-border class owned by [CBAM Data](/hermes/mcp/servers/external/cbam-data-mcp/).
- \#10764 Elegant Support - helpdesk shelf.
- \#10765 EasyRegistry - gift-registry shelf beside WedAdvisor, same publisher stack (#10765 and #10766 filed eleven seconds apart).
- \#10767 sports-schedule-mcp - sports-data shelf (Sports DataFeeds).
- \#10768 spain-daily-mcp - regional public-data shelf.
- \#10769 SMS MCP - messaging shelf.
- \#10770 Stepthrough AI tools directory - directory-submission shelf.
- \#10771 Vaultra MCP - agent-memory shelf, saturated.
- \#10773 Cross-Border Legal Playbooks - legal shelf, saturated.
- \#10774 NodusFallDB - gaming reference shelf.
- \#10775 QuantSet - stock market data shelf, saturated.
- \#10776 Logiover Edge APIs - RapidAPI-key aggregator shelf.
- \#10777 Matrix MCP - self-hosted chat shelf.
- \#10778 TxGuard and #10779 SwapRail - Web3 wallet-security and swap shelf (same submitter, one stack).
- \#10780 Business Checkup by Dostal Technology - paid-report commerce funnel.
- \#10781 Transcripts for AI - Apify transcript shelf, saturated.
- \#10783 PricePulse - competitive-pricing shelf ([SaaS Pricing](/hermes/mcp/servers/external/saas-pricing-mcp) class).

## CorpusIQ listing surfaces, re-measured

- **mcpservers.org:** the fresh canonical carries `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`; the detail page answered **403** with the Cloudflare interstitial (edge policy, not a 404).
- **mcp.so:** `https://mcp.so/servers/corpusiq-docs` answered **200** at **858,972 bytes** with 49 corpusiq occurrences.
- **glama.ai:** `https://glama.ai/mcp/servers/CorpusIQ/corpusiq-docs` answered **200** at **223,761 bytes**.
- **smithery.ai:** the server page followed to `www.smithery.ai` answered **404** (34,920 bytes) and `registry.smithery.ai` did not resolve from this egress (curl exit 6); recorded as unverifiable this pass, not as a delisting.
- **Anthropic Claude connectors directory:** `scripts/anthropic_directory_watch.py` exited **0**: scanned 1,316 pages, `listed=False`, `hits=0`. Status unchanged.

## Records

PR squash merged; `deploy_docs.py` DEPLOY COMPLETE; `build-info.json` checked on docs origin and www proxy; live pages checked cache-busted on both hosts. Files in this pass: four `hermes/mcp/servers/external/*/index.md` guides, `hermes/mcp/servers/external/index.md`, this sweep page, `hermes/mcp/sweeps/index.md`, `PROGRESS.md` and four `.last-sweep` ledgers.
