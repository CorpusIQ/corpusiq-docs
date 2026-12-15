---
title: "MCP Server Discovery - December 15, 2026 (Midday)"
description: "A flat directory with one slug swap and a restamp wave, three feed cards held, 25 queue filings, one first-of-class car park surface driven to a guide."
category: "Research"
added: 2026-12-15
source: "mcpservers.org /sitemap.xml index read 2026-12-15 at 10:01 MST naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 32,506-key capture written 2026-12-15 at 04:32 MST; mcp.so /feed read at 10:01 MST at 157,318 bytes; chatmcp/mcpso issues #9886-#9910 read with bodies in one authenticated call; POST initialize, tools/list and tools/call requests against https://getspotz.net/mcp and https://api.compsapi.com/mcp"
tags: [mcp, discovery, sweep, midday, parking, mobility, keyless]
last_updated: "2026-12-15"
---

# MCP Server Discovery - December 15, 2026 (Midday)

**The 10:00 MST tick, seven hours after the 03:00 MST night capture closed. The directory held its 32,506-key set with one slug-form swap, the feed carried three cards above the cutoff, the queue held 25 filings, and one of them was the catalog's first car park availability surface, driven keylessly to a guide.**

```
Window:        2026-12-15T10:01Z to 2026-12-15T17:01Z (about seven hours)
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           47,743 <loc> under /servers/ (47,464 shards + 264 priority + 15 remote)
Union:         32,506 locale- and fragment-normalised keys on both captures
               1 addition, 1 removal (a slug-form swap of one listing)
Stamps:        44,128 stamped rows, 229 at or after the 10:01Z cutoff over 105 distinct keys
               newest stamp 2026-12-15T13:38:47Z
Feed:          200 at 157,318 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps
               3 above cutoff: ration-meal-and-macro-planning, rchilli-mcp-hub-ae13ac, statino-analytics-21d1c3
Queue:         #9886-#9910, 25 filings, no 404s
Shipped:       1 server with a guide
```

## The directory: a flat key set with one slug swap

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200** for **47,743** raw `<loc>` rows under `/servers/` (shards **47,464**, priority **264**, remote **15**), against **47,753** at the night capture: the numbered shards gave up **12** rows, the priority map gained **2**, and the remote map held its **15**. The locale- and fragment-normalised key set read **32,506 on both bases**: **1 addition and 1 removal**. The pair is one listing renamed: `servers/one-transform` arrived as `servers/onetransform-ai-blog-use-one-transform-in-claude-and-chatgpt` left, a blog-post listing rather than a server, and it is not catalogued.

A `lastmod` scan across the server maps returned **44,128** stamped rows with **229** at or after the **10:01Z** cutoff over **105** distinct keys, newest **2026-12-15T13:38:47Z**. All **105** were already in the baseline union, so the wave is a restamp and not an arrival: ten held listings were stamped nine to fifteen times each (`context7-mcp-server`, `sentry-mcp-server`, `bucketco/bucket-javascript-sdk`, `keboola/keboola-mcp-server` and `longbridge/longbridge-mcp` at **15**; `metabase-mcp-server` **14**; `Decodo/decodo-mcp-server` **13**; `shipyard/shipyard-cli` **12**; `fatwang2/search1api-mcp` **10**; `taskade/mcp` **9**), and the rest once or twice. No new slug in the wave carried a business-data surface that the catalog does not already hold.

## The feed: three cards above the cutoff

mcp.so `/feed` answered **200** at **157,318 bytes** with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Three cards sit at or above the **10:01Z** cutoff: **ration-meal-and-macro-planning** at **13:47Z**, **rchilli-mcp-hub-ae13ac** at **12:17Z** and **statino-analytics-21d1c3** at **10:01Z**. All three were held on the shelf named below; none was driven.

## The queue: 25 filings among #9886 and #9910

The queue ran **#9886 to #9910**: **25** filings, none returning 404, bodies read in one authenticated call. One produced a ship (Spotz, **#9886**); the other 24 were held with the shelf named below.

## Shipped: the catalog's first car park availability surface

**[Spotz MCP](/hermes/mcp/servers/external/spotz-mcp/)** (queue `#9886`) answers `initialize` **200** keyless as **getspotz 1.0.0**, titled *GetSpotz live car park availability*, on protocol **2025-03-26** (the published server card declares **2025-06-18**), `tools/list` **200** with **5** keyless read-only tools. Measured: `list_covered_cities` returned **224** cities holding **6,326** car parks across **25** countries (Germany **67**, Netherlands **46**, France **22**, Italy **15**, Spain **14**, and **5** in the United States), the `country: US` filter returning five cities; `get_city_parking_status` on `lyon` returned **31** car parks and **7,859** free spaces at health **ok** with the newest reading **3 minutes** old (**22** free, **6** low, **1** almost full, **1** full, **1** frozen) led by Aéroport Lyon Saint Exupéry P1 at **1,079/1,948**; `find_parking_near` on *Place de la Comédie, Montpellier* returned three car parks with **Comédie** **19 m** away at **246/835** and about **261** free in **30** minutes, `confidence: high`; `get_parking` on `lyon` / `Tony Garnier` returned **531 free of 802**, **3.4 EUR/hour**, open **24/7**, max height **1.9 m**, **20 EV** and **17 accessible** spaces; `predict_parking_availability` on the same car park at **90** minutes returned about **579** free at saturation risk **low** and confidence **medium**. Two failure paths were driven: an unknown city answered `isError: true` with *Unknown city*, and an unlocatable place returned `status: place_not_found`. Every response carries the city operator attribution and a `getspotz.net` link tagged `utm_source=mcp`.

## Held, with the shelf named

From the queue: **Feed2Mail** (`#9887`, RSS and site-change alerts by email, the alerting shelf), **Global Earnings API** (`#9888`, stock-research shelf saturated by fAlpha, BDE, Altair and ValuEdge), **SeedTopic** (`#9889`, Reddit marketing API, social-data shelf), **AIエージェント質問箱** (`#9890`, agent Q&A board, the agent-social shelf), **TalkPix** (`#9891`, media generation), **Unplug Stays** (`#9892`, nature stays near US national parks, the travel-and-stays shelf carried by six guides including American Adventurer Camps and Nowistay), **SYNCDATE** (`#9893`, calendar sync, the calendar shelf), **StoreMundi** (`#9894`, European webshop intelligence, the ecommerce-data shelf), **CompsAPI** (`#9895`, eBay and resale sold-price comps, the resale-comps shelf covered by Comps MCP at Vinted; answered **401** *Missing API key* at `initialize`), **Open Backlink Kit** (`#9896`, SEO and GEO audit shelf saturated), **Fortune 500 Job Board** (`#9897`, jobs shelf carried by Worklittle Jobs, Level and Jobyap), **Agent Here** (`#9898`, agent-utilities shelf: outage radar, model pricing, package checks and Korean time), **UIDesignMD** (`#9899`, design and UI shelf), **Kaizer** (`#9900`, fitness coaching), **NextCore Browser** (`#9901`, browser automation shelf), **NanoIP Platform MCP** (`#9902`, residential-proxy shelf, NanoIP held earlier), **Homaic** (`#9903`, home-graph shelf), **Castit** (`#9904`, digital-signage shelf covered by Play Digital Signage), **winbox-mcp** (`#9905`, Windows sandbox, developer tooling), **PrintCursive** (`#9906`, cursive geometry for classrooms, education shelf), **CitedPulse** (`#9907`, SEO and GEO diagnostics shelf saturated), **NodeWright** (`#9908`, held on December 11 as registry-over-a-registry), **uiverse-mcp** (`#9909`, UI-component shelf), **kontist-mcp** (`#9910`, German business banking behind account-bound OAuth).

From the feed: **ration-meal-and-macro-planning** (`13:47Z`, AI kitchen manager, the consumer meal-planning shelf), **rchilli-mcp-hub-ae13ac** (`12:17Z`, RChilli recruiting and resume parsing, the recruitment shelf), **statino-analytics-21d1c3** (`10:01Z`, cookieless web analytics, the web-analytics shelf covered by PostHog and the analytics guides). From the directory: the **one-transform** slug swap, a blog-post listing, not a server.

## Listings re-measured

mcpservers.org carries both CorpusIQ slugs in the canonical union (`servers/corpusiq-io`, `servers/corpusiq/corpusiq-docs`); its detail pages answer **403** at the edge WAF by policy. mcp.so `/servers/corpusiq-docs` **200** at **856,838 bytes** and `/servers/corpusiq` **404** (filing **#3537** open since 2026-08-12). Glama connector `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **550,305 bytes** and the servers route **200** at **42,279 bytes**. The Smithery page answers **404** and its search API **500**; the official registry carries `io.corpusiq/multi-source-mcp` to **1.0.3**. The Anthropic directory watcher exited **0** over **1,307** pages, listed **false**.

## External catalog

One guide added at this pass, taking the external catalog to **1,453** guide directories and the `hermes/mcp` Markdown total to **2,009**.
