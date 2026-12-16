---
title: "MCP Server Discovery - December 16, 2026 (Night)"
description: "Night sweep: a flat directory and a flat feed at a six-hour gap, two feed cards and 18 queue filings, two keyless data surfaces driven to guides."
category: "Research"
added: 2026-12-16
source: "mcpservers.org /sitemap.xml index read 2026-12-16 at 03:00 MST naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 32,882-key capture written 2026-12-15 at 21:00 MST; mcp.so /feed read at 03:00 MST at 158,115 bytes; chatmcp/mcpso issues #9953-#9970 read with bodies in one authenticated call; POST initialize, tools/list and tools/call requests against https://api.gajamap.com/mcp and https://sopdag.se/mcp"
tags: [mcp, discovery, sweep, night, korea, transit, sweden, waste, keyless]
last_updated: "2026-12-16"
---

# MCP Server Discovery - December 16, 2026 (Night)

**The 03:00 MST tick, six hours after the 21:00 MST evening capture closed. The directory was flat on every count and the feed turned over two cards, both held; the 18 queue filings were the only new material, and two of them were keyless data surfaces driven to guides: South Korean places and addresses, and Swedish household waste collection.**

```
Window:        2026-12-16T04:00Z (21:00 MST evening capture) to 2026-12-16T10:03Z (03:00 MST night sweep), about six hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,272 <loc> under /servers/ (shards 48,028 + priority 244 + remote 0)
Union:         32,882 locale- and fragment-normalised keys on both captures
               0 additions, 0 removals
Stamps:        44,657 stamped rows, 0 at or after the 04:00Z cutoff
               newest stamp 2026-12-16T01:43:27Z
Feed:          200 at 158,115 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps
               2 slugs new since the 21:00 MST capture (ai-studios, contextgate), 2 gone, both held
Queue:         #9953-#9970, 18 filings
Shipped:       2 servers with guides
```

## The directory: flat on every count

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200** for **48,272** raw `<loc>` rows under `/servers/` (shards **48,028**, priority **244**, remote **0**). Every per-map distinct count matched the 21:00 MST capture, the locale- and fragment-normalised union read **32,882 on both bases**: **0 additions and 0 removals**. A `lastmod` scan across the server maps returned **44,657** stamped rows with **0** at or after the **04:00Z** cutoff; the newest is **2026-12-16T01:43:27Z**.

## The feed: two new cards, both held

mcp.so `/feed` answered **200** at **158,115 bytes** with **37** card links over **37** distinct slugs (33 `/servers/` and 4 `/agents/`) and **30** stamps. Against the stored 21:00 MST capture, **2** slugs are new and **2** left the page.

The two arrivals were held with the shelf named: **AI STUDIOS** (`/servers/ai-studios`, **OAuth** at `https://mcp.aistudios.com/mcp`, no public tool list, the media-generation shelf) and **ContextGate** (`/servers/contextgate`, **OAuth** at `https://api.contextgate.ai/mcp`, an MCP governance gateway, the security and governance shelf).

## The queue: eighteen filings

The queue ran **#9953 to #9970**, **18** filings, bodies read in one authenticated call. Two produced ships (**Gaja Map #9956**, **Sopdag #9962**); the other **16** were held with the shelf named below.

## Shipped: Gaja Map, Korean places, addresses and transit with no key

[Gaja Map MCP](/hermes/mcp/servers/external/gajamap-mcp/) answered `initialize` **200** keylessly as **gajamap 0.1.0** on protocol **2025-06-18**, and `tools/list` returned **7** keyless tools. Driven: `geocode` on `서울특별시 중구 세종대로 110` returned `exact: true`, building **서울특별시청**, **37.566488, 126.978075**, postcode **04524**, and **14** places at the address; `search_places` for `카페` near `서울시청` returned **5** places led by **아이레커피** at **26 m**; `get_place` on id **2722598** returned the cafe licence dated **2020-04-07**, status **영업**, building kind **업무시설** and zip **04516**; `nearby` for `약국` returned **3** pharmacies within **500 m** led by **5층사랑약국** at **83 m** with hours `Mo-Fr 08:30-18:30`; `directions` from `서울시청` to `롯데월드타워` on `transit` returned **41 minutes** via **서울2호선 시청역→잠실역**, **15** stops and **742 m** walking; `reverse_geocode` at **37.4979, 127.0276** returned **서초동**, nearest address **34 m**, nearest station **강남역** **37 m**. The name resolver returned **서울시청 직장어린이집** for the bare string `서울시청`, and `nearby` without `near` was refused with the expected shape.

## Shipped: Sopdag, Swedish bin collection days and sorting rules

[Sopdag MCP](/hermes/mcp/servers/external/sopdag-mcp/) answered `initialize` **200** keylessly as **se.sopdag/sopdag 1.0.2** on **2025-06-18** with **4** keyless tools. Driven: `search_address` on `Storgatan 1, Växjö` returned municipality **0780** and `supported: true` for **Storgatan 10, Växjö** (source `ssam`); `get_collection_schedule` returned operator **SSAM Södra Smålands Avfall & Miljö**, `today` **2026-12-16**, three bins (**600 L** and **800 L** residual, **190 L** food), and dates **2026-12-16**, **2026-12-22** moved from **2026-12-23**, **2026-12-29** moved from **2026-12-30**, and **2027-01-06** flagged estimated for **Trettondedag jul**; `sorting_guide` on `pizzakartong` returned destination **Paper packaging** and on `batteries` **Batteries**; `recycling_centres` for **Stockholm** returned **11** centres under **Stockholm Vatten och Avfall** with the holiday table (**2026-12-24** closed, **2026-12-26** 9-17, **2027-01-01** closed).

## Held, with the shelf named

From the queue: **China Cable Factory** (`#9953`, single-vendor factory catalogue, the cigo240920 precedent), **DeFiAgent** (`#9954`, token launchpad, the Kosmo Protocol hold), **EPA ECHO Facilities** (`#9955`, Apify actor distribution), **Oxyok Platform** (`#9957`, Polish KSeF invoicing; the listing states a Claude connector is still in preparation, not a connect-by-URL entry, accounting shelf), **SaveYourClicks Google Analytics 4** (`#9958`, OAuth, web-analytics shelf), **Ferry** (`#9959`, OAuth notes app, notes shelf), **Deviantly** (`#9960`, TikTok Shop product research, OAuth trial, e-commerce data shelf), **LetsBot** (`#9961`, WhatsApp Business, OAuth, messaging shelf), **Scenepond** (`#9963`, media generation behind a bearer key), **Statify** (`#9964`, App Store and Play analytics, OAuth, app-store shelf), **Lentima** (`#9965`, local stdio, finance research shelf), **AI Song Checker** (`#9966`, local stdio, audio metadata shelf), **Kodex MCP** (`#9967`, self-hosted coding agent repository), **stata-code** (`#9968`, local stdio, requires a local Stata licence), **CadRoam** (`#9969`, local stdio, API key required) and **Sleeng** (`#9970`, agent-to-agent marketplace, the agent-communication shelf).

From the feed: **AI STUDIOS** (media generation, OAuth) and **ContextGate** (MCP governance gateway, OAuth).

## Listings

CorpusIQ's own presence was re-measured at the midday sweep on December 15 and is unchanged; it was not re-probed this pass.

## External catalog

Two guides added at this pass, taking the external catalog to **1,458** guide directories and the `hermes/mcp` Markdown total to **2,018**.
