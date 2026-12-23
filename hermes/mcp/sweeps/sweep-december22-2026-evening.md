---
title: "MCP Server Discovery - December 22, 2026 (Evening)"
description: "Evening sweep: one listing removed, one feed card, three guides - a 401(k) plan lookup, a genogram symbol reference and an Australian campsite server."
category: "Research"
added: 2026-12-22
source: "mcpservers.org /sitemap.xml index read 2026-12-22 at 21:01 MST (2026-12-23T04:01Z) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,263-key capture written 2026-12-22 at 18:01Z; mcp.so /feed read at 04:01Z at 145,802 bytes and diffed against the 18:00Z capture; chatmcp/mcpso issues #10488-#10519 read with bodies in one authenticated call; https://mcp.meetbeagle.com/mcp, https://opengenogram.com/mcp and https://mcp.campingaustralia.com.au/mcp driven on 2026-12-22 over keyless initialize, tools/list and tools/call; meetbeagle.com, opengenogram.com/notation, campingaustralia.com.au/apps/campsite-explorer and the official registry read the same day"
tags: [mcp, discovery, sweep, evening, retirement, 401k, genogram, social-work, camping, australia, travel, weather, campervan, keyless, queue]
last_updated: "2026-12-22"
---

# MCP Server Discovery - December 22, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:01 MST midday supplement capture. The directory came back flat with one listing removed, the feed rotated one card in and one out, and the queue ran 32 filings. Three guides came out of the window: a keyless 401(k) plan lookup over Form 5500 filings, a keyless genogram symbol reference, and a keyless Australian campsite server that carries weather, the public toilet map and live campervan prices.**

```
Window:        2026-12-22T18:01Z (11:01 MST midday supplement capture) to 2026-12-23T04:01Z (21:01 MST evening read), about 10 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,606 shard <loc> rows plus priority 231 and remote 15
Union:         35,262 locale- and fragment-normalised keys against 35,263 = 0 additions, 1 removal
Stamps:        50,606 lastmod rows, 24,859 distinct stamps; 153 rows at or after the 18:01Z cutoff over 136 keys (all restamps); newest 2026-12-22T22:26:45Z
Feed:          200 at 145,802 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 1 in, 1 out
Queue:         #10488-#10519, 32 filings (all issues)
Shipped:       3 servers with guides
```

## The directory: flat on keys, one listing removed

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,606** raw `<loc>` rows against **50,615** at the 18:01Z capture, `priority-servers.xml` **231** rows and `remote-mcp-servers.xml` **15** rows over **1** key.

Per-map distinct counts held except `servers/6` **2,000 to 1,999** and `servers/18` **1,263 to 1,262**; `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/7` to `servers/17` **2,000** each. The locale- and fragment-normalised union is **35,262 against 35,263**, **0 additions and 1 removal**: `servers/tailkits-com-ui` (the sibling `tailkits-com-mcp` remains). `servers/6` carries a fragment duplicate in the raw shard, so its normalised count is one below its raw distinct count. The seven `%23` fragment forms present at 18:01Z are gone from the raw shards this read.

A `lastmod` scan over the eighteen server maps returned **50,606** rows and **24,859** distinct stamps, with **153** rows at or after the **18:01Z** cutoff over **136** keys; every one of those keys was already in the baseline, so the window produced **0 arrivals** and 136 restamps. Newest stamp: **2026-12-22T22:26:45Z**.

## The feed: one card in, one out

mcp.so `/feed` answered **200** at **145,802 bytes** (was 146,134), with **37** card links over **37** distinct slugs (**32** `/servers/` and **5** `/agents/`) and **30** stamps. Against the stored 18:00Z capture, one slug is new and one rotated off.

- **`/servers/camping-australia`** (stamp `12/23/2026, 02:50 AM` UTC): shipped, see below.
- Rotated off: `/servers/zinn-hub`.

## The queue: 32 filings, two shipped

The queue ran **#10488-#10519**, **32** filings, read with bodies in one authenticated call. Two were driven to guides: **#10506 OpenGenogram Symbols** and **#10508 Beagle 401(k)**.

**Held, with the shelf named (30):** **#10488 Shortmaker** (AI video generation shelf), **#10489 WhatKit** (WhatsApp shelf, Meta Cloud API), **#10490 LoanGlass** (finance-rate shelf: keyless 200 with 3 tools, mortgage and lender rates, carried by InterestRateHistory and the rate archive), **#10491 DroidXRay** (platform-bound: needs an Android device and adb), **#10492 Family Trees** (OAuth 2.1 genealogy, not driven, no class owner in the tree), **#10493 GameSlop** (game-launch and SEO shelf), **#10494 Postie** (social scheduling shelf), **#10495 StudioMeyer RAG** (document RAG shelf), **#10496 Origin MCP** (platform-bound: Windows plus a licensed Origin desktop app), **#10497 freemeansfree** (link-in-bio shelf, LinkScale precedent; keyless with 6 tools), **#10498 Roam Virtual Office** (virtual-office and meeting shelf, OAuth 2.1), **#10499 Geordy** (SEO shelf), **#10500 Zillow Property Details**, **#10501 PadMapper Rentals**, **#10502 Instagram Comments** and **#10503 Meta Ad Library** (one RapidAPI publisher fleet, one tool each behind an API key; RapidAPI scraper shelf), **#10504 Skytropic Sky** (agent memory shelf), **#10505 Thor NBA and NFL** (sports-data shelf), **#10507 LeadCut** (local-leads shelf), **#10509 Astrology API** (astrology shelf), **#10510 GeocodingAPI.dev** (geocoding shelf, key-gated), **#10511 ToolResolve** (developer-utilities shelf), **#10512 Reducer** (podcast shelf), **#10513 Sidechair** (trading shelf), **#10514 CF-10 DB-Stream** (developer tooling shelf), **#10515 Bifolo** (translation shelf), **#10516 MCP Tool Watch** (x402 and monitoring shelf), **#10517 WorkEmailFinder** (email-infrastructure shelf), **#10518 kdev** (developer tooling shelf), **#10519 Aurum Transfers** (travel shelf).

## Shipped: Beagle 401(k), OpenGenogram Symbols and Camping Australia

### Beagle 401(k) - Form 5500 plan lookup

`https://mcp.meetbeagle.com/mcp` answered keyless **200** on **2025-06-18** as **beagle-401k** **1.0.0**, with **4** tools. `search_401k_plans` **Microsoft** returned **2** plans (**87240** MICROSOFT CORPORATION SAVINGS PLUS 401K PLAN, 183,509 participants, Fidelity NetBenefits) and **Walmart** in AR returned **3** (**72206** WALMART 401(K) PLAN, 1,970,230 participants, Merrill Benefits OnLine). `get_401k_plan` 87240 gave EIN 911144442, plan 001, active, plan year 2025, filed **July 24, 2026**, **$77.9 billion** in assets, average balance **$435,921**, employer contributions **$1.2 billion** (**25%**), administrative expenses about **$241** per account, and the Fidelity login link. `get_401k_provider` with an empty argument listed **35** providers whose plan counts sum to **104,129** (Guideline **39,858**, Fidelity NetBenefits **14,701**, Empower **11,569**, Principal **7,702**). `find_my_old_401k` on plan 87240 named the login, the **$7,000** cash-out threshold and the DOL Lost and Found database. A plan_id of 999999999 returned a clean `isError`. Three defects recorded: loose token matching on an employer name that has no exact hit ("Acme Widgets" returned five unrelated plans), the caller's User-Agent embedded in every Source URL as `utm_medium`, and an average balance that does not reproduce from the printed assets over participants (denominator not stated). Registry `com.meetbeagle/401k-plans` **1.0.1** isLatest. First guide in the tree for 401(k) plan lookup.

### OpenGenogram Symbols - 177 genogram symbols

`https://opengenogram.com/mcp` answered keyless **200** on **2025-06-18** as **opengenogram** **1.0.0**, with **5** tools. All five were driven. `search_symbols` **divorce** returned **3**, **cut off** **2**, **zigzag** **6**, **adoption** **2**; `explain_symbol` resolved by name and by id and returned meaning, when to use, what it tells the reader, the common mistake, an SVG and four similar symbols; `drawing_rules` returned **8** rules with reasons; `printable_sheets` returned **7** PDFs (the cheat sheet answered **200** at **155,819** bytes); `cite_notation` returned five formats naming GenogramAI, Open Genogram Notation **1.0.3**, Zenodo DOI **10.5281/zenodo.24801618**, dated 3 December 2026. Recorded defects: `explain_symbol` on an unknown string silently returns a different symbol ("Distant" for "not-a-symbol-xyz"), and a one-character query returns zero results without a message. Registry `com.opengenogram/symbols` **1.0.0** isLatest, published 2026-12-22. First guide in the tree for genograms.

### Camping Australia - campsites, weather, public toilets, campervans

`https://mcp.campingaustralia.com.au/mcp` answered keyless **200** on **2025-06-18** as **camping-australia** **1.6.1**, with **22** tools: **11 keyless, all 11 driven**, and **11 sign-in gated** (7 booking, 4 ride routes), three of which were probed and answered **401** `-32001` "Sign-in required". `get_regions` returned **72** regions in all eight states and territories summing to **7,473** entity counts (North Coast of NSW **372** largest). `search_campsites` returned Jervis Bay Holiday Park (**4073**, Woollamia NSW), a free-camp filter returned two free camps, and a US search returned Yellowstone campgrounds. `get_weather_forecast` resolved by campsite name to 14 days (2026-12-23: thunderstorm with slight hail, **32.2 / 17.7** C, **100%** rain, **11.8** mm, UV **8.6**). `find_nearest_toilets` returned three Hyams Beach sites at 0.22, 0.25 and 0.59 km from the **National Public Toilet Map (CC BY 3.0 AU)**. `search_products` returned Vango and Instahut prices with stock; `search_campervans` for Melbourne returned **98** offers from **AUD 312** over 5 rental days. Recorded defects: `get_features` returns unsanitised user-entered feature strings and an `AMENITY` filter returns an empty list, `recommend_gear` led with an upright freezer for a caravan park, `entity_type` is empty on every result, and ratings are null. Registry `au.com.trip-planner/camping-australia` **1.6.1** isLatest. First guide for Australian camping, beside the American Adventurer Camps guide.

## Listings

Re-measured at this pass: mcp.so `/servers/corpusiq-docs` **200** at **858,647** bytes; glama.ai `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at **192,595** bytes; the official registry holds `io.corpusiq/multi-source-mcp` records 1.0.0 to **1.0.3**, 1.0.3 isLatest; mcpservers.org `/sitemap.xml` answered **200**.

## Verification

- `/sitemap.xml` names 22 maps, 20 server-bearing, all 200; 18 shards 50,606 raw `<loc>` rows, priority 231, remote 15 over 1 key.
- Per-map distinct: servers/1 1987, /2 1990, /3 1994, /4 1999, /5 1996, /6 1999, /7 to /17 2000 each, /18 1262; normalised union 35,262 against 35,263 = 0 additions, 1 removal (`servers/tailkits-com-ui`); the 7 `%23` fragment forms from 18:01Z are gone from the raw shards.
- `lastmod`: 50,606 rows, 24,859 distinct stamps, 153 rows at or after the 18:01Z cutoff over 136 keys, all baseline restamps; newest 2026-12-22T22:26:45Z.
- mcp.so `/feed` 200 at 145,802 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 1 in (`/servers/camping-australia`), 1 out (`/servers/zinn-hub`).
- chatmcp/mcpso issues #10488-#10519 read with bodies in one authenticated call; 32 filings; 2 shipped, 30 held with shelves named.
- Three endpoints driven on 2026-12-22: `mcp.meetbeagle.com/mcp` (keyless 200, 4 tools, all 4 driven), `opengenogram.com/mcp` (keyless 200, 5 tools, all 5 driven), `mcp.campingaustralia.com.au/mcp` (keyless 200, 22 tools, 11 keyless all driven, 3 sign-in tools refused at 401).
- No account was created, no OAuth token was held and no message was sent.

## External catalog

Three guides added at this pass, taking the external catalog to **1,536** guide directories and the `hermes/mcp` Markdown total to **2,120**.
