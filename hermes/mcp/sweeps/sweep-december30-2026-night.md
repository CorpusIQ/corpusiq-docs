---
title: "MCP Server Discovery - December 30, 2026 (Night)"
description: "Night sweep: a byte-identical sitemap index with all 20 shards reflowed, two feed cards held, ten queue filings, one new guide (TeleQ TV)."
category: "Research"
added: 2026-12-30
source: "mcpservers.org /sitemap.xml index read 2026-12-30 at 10:00Z (03:00 MST Dec 30) naming twenty-four maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the 04:01Z evening capture; mcp.so /feed read at the same hour at 129,204 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #11031-#11041 read with bodies in one authenticated call; two mcp.so detail pages (data-hub-mcp-bazhuayu-data-hub-mcp-server, sitechecker); OAuth chain walked end to end on relay.teleq.online (POST initialize 401, both well-known documents and the authorization-server document 200, POST /register 201, browser code pairing against the browser demo screen, POST /token 200); initialize, tools/list, prompts/list, resources/list and eighteen tools/call driven on teleq-tv web-2; keyless initialize probes on chronovm.com/mcp, mcp.getopengeo.com/mcp, howtoplanatrip.app/api/mcp, agent-mail.shanyelvyou.workers.dev/mcp and mcp.flashduty.com/mcp; npm outprinted 2026.12.13 unpacked and driven over stdio; npm teleq-mcp 1.3.0 and official registry io.github.max4et/teleq read the same hour; GitHub teleq-tv/teleq-ai read the same hour"
tags: [mcp, discovery, sweep, night, tv, display, presentations, dashboards, oauth, queue]
last_updated: "2026-12-30"
---

# MCP Server Discovery - December 30, 2026 (Night)

**The 03:00 MST tick owns the delta since the 21:00 MST evening capture at 04:01Z, about six hours. The sitemap index and three maps came back byte-identical while all twenty shards and the priority map reflowed, every per-shard distinct count held, and the union is 0 additions and 0 removals. The feed replaced two cards, the queue ran ten filings, and one of them earned a guide: TeleQ TV, an OAuth server that puts slides, text, HTML and maps on an Android TV or browser screen and reads a snapshot back.**

```
Window:        2026-12-30T04:01Z (21:00 MST Dec 29 evening read) to 2026-12-30T10:00Z (03:00 MST Dec 30 read), about 6 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote), all 200; index, static, skills and remote cmp-identical
Raw:           54,812 shard <loc> rows (against 54,423) plus priority 268 over 34 keys and remote 15 over 15 keys
Union:         38,854 keys against 38,854 = 0 additions, 0 removals
Stamps:        51,555 lastmod rows, 36,500 distinct stamps; 21 rows at or after the 04:01Z cutoff over 21 keys, all restamps; newest 2026-12-30T06:57:59Z
Feed:          200 at 129,204 bytes against 128,815, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 2 in, 2 out
Queue:         #11031-#11041, 10 filings (#11038 absent)
Shipped:       1 server with a guide
```

## The directory: every shard reflowed, the key set identical

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**. The sitemap index itself and three maps (`static.xml`, `skills.xml`, `remote-mcp-servers.xml`) compared **byte-identical** (`cmp`) to the 04:01Z capture; all **twenty** shards and `priority-servers.xml` differ.

The twenty shards hold **54,812** raw `<loc>` rows against **54,423** (+389). Per-shard raw moved both ways while every distinct count held: `servers/1` 4,160 to 4,172, `/2` 2,514 to 2,511, `/3` 2,962 to 2,957, `/4` 3,139 to 3,116, `/5` 3,330 on both, `/6` 2,877 to 2,883, `/7` 5,917 to 5,935, `/8` 2,688 to 2,693, `/9` 2,578 to 2,587, `/10` 2,540 to 2,558, `/11` 2,506 to 2,566, `/12` 2,412 to 2,470, `/13` 2,413 to 2,461, `/14` 2,394 to 2,414, `/15` 2,298 to 2,306, `/16` 2,083 to 2,109, `/17` 2,348 to 2,453, `/18` 2,162 to 2,173, `/19` 2,143 to 2,150, `/20` 959 to 968. The distinct counts are unchanged on every shard: `/1` **1,986**, `/2` **1,990**, `/3` **1,994**, `/4` **1,999**, `/5` **1,996**, `/6` **1,999**, `/7` to `/19` **2,000** each, `/20` **861**. `priority-servers.xml` holds **268** rows over **34** keys (267 over 34 at 04:01Z) and `remote-mcp-servers.xml` **15** rows over **15** keys.

The locale- and fragment-normalised union over shards, priority and remote reads **38,854** against **38,854**: **0 additions and 0 removals**. A raw rise with an identical key set is a locale re-shard, not an arrival.

**Stamps.** **51,555** `lastmod` rows over **36,500** distinct stamps (against 51,133 rows and 36,497 distinct). **21** rows carry a stamp at or after the **04:01Z** cutoff over **21** keys, all of them restamps of slugs already in the catalogue: `0xkaka/vps-guide`, `aiproductlabs/instant-mcp`, `daugf2527/maiyulao-cad`, `flowwallai/flowwall-mcp`, `grayslawson/exile-mcp`, `itenki/baize-memory-mcp`, `jynxapp/jynx`, `kavelaai/kavela-mcp`, `lazarus426666/toolshield-audit`, `mvp2o-ai/alongmyroute-mcp`, `pirateking44/angel-mail`, `quindart-com/opencode-chromium`, `rahilp/second-brain-cloudflare`, `replenishradar/mcp`, `sajaddp/sonjoo-seo-audit`, `uniqueopensource/twinfork`, `vassiliylakhonin/agenda-intelligence-md`, `vassiliylakhonin/central-asia-caspian-hybrid-intelligence-skill`, `vietcodexcom/vietcodex-mcp`, `xerj-org/xerj`, `yushui2022/moltskin-browser`. **0 new slugs**; newest stamp **2026-12-30T06:57:59.000Z**.

## The feed: two in, two out, both arrivals held

mcp.so `/feed` answered **200** at **129,204 bytes** against **128,815** in the stored 04:01Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired stamps on both sides. Compared card-for-card:

- **In:** `/servers/data-hub-mcp-bazhuayu-data-hub-mcp-server` (12/30/2026, 07:55 AM), `/servers/sitechecker` (12/28/2026, 11:27 AM).
- **Out:** `/servers/aron-dental-tools`, `/servers/aws-diagnostics-mcp-138ff2`.

Neither arrival is new to the pass. The two detail pages were read the same hour.

- **Bazhuayu Data Hub MCP** (`mcp.so/servers/data-hub-mcp-bazhuayu-data-hub-mcp-server`, 200 at 134,971 bytes): the Chinese 八爪鱼 Data Hub server, endpoint `https://mcp-v2.bazhuayu.com`, Streamable HTTP with OAuth, category Data and Analytics, filed by BethChen, last updated 2026-12-30. It finds and runs Data Apps, tracks task progress, and returns structured web data such as product reviews; sign-in is a Bazhuayu account and running an app may incur charges. Held: the web-scraping and data-extraction shelf (the Apify actor shelf and its Octoparse-class siblings).
- **Sitechecker MCP** (`mcp.so/servers/sitechecker`, 200 at 91,901 bytes): endpoint `https://mcp.sitechecker.pro/mcp`, Streamable HTTP with OAuth, author Sitechecker. A hosted read-only SEO server: daily keyword positions, crawl issues, page changes, Search Console and GA4 metrics, and brand mentions in Google AI Overviews, ChatGPT and Gemini; the vendor says MCP use is included in every paid plan with no per-call fees. The canonical union already carries a `sitechecker-pro-seo-mcp-server` slug (noted moving from `servers/19` to `servers/18` on December 25). Held: the SEO shelf (aeo-engine, aio-geo, openseo and the rest) and the same product already present in the sitemaps.

## The queue: ten filings, one shipped

The queue ran **#11001** to **#11041** in one authenticated call; the evening pass owned #11001-#11030, so this window is **#11031** to **#11041**, **10** filings with #11038 absent, all of them submissions.

- **#11039 TeleQ TV** (`max4et`, 2026-12-30T07:55:31Z) - shipped, see below.

**Held, with the shelf named.**

- **#11031 AgentBox** (`shanyelvyou-a11y`): keyless `initialize` **200** as `agent-mail`, title AgentBox, **1.1.0**, protocol 2025-06-18 on `agent-mail.shanyelvyou.workers.dev/mcp`; 7 tools; Cloudflare Workers and KV, MIT, self-hosted, inbox creation operator-only. The agent mailbox shelf, saturated since Voidmail.
- **#11032 Shopify and WooCommerce CSV Preflight Auditor** (`ww1049282751`, the same author as the EU EPR guide shipped last pass and the US Tariff filing): local stdio via `npx -y github:ww1049282751/shopify-csv-preflight-mcp`, one read-only tool. The file-validation shelf (Feedguard, Meta Event Preflight, Ads Data Preflight, sheet-music-transpose-preflight).
- **#11033 OpenGEO** (`cooleryu`): keyless `initialize` **200** (SSE) as `opengeo`, title OpenGEO Page Check, **1.1.0**, two tools `check_ai_search` and `compare_ai_search` over robots.txt rules, raw HTML and JSON-LD, endpoint `https://mcp.getopengeo.com/mcp`. The SEO shelf (aeo-engine, aio-geo, creavores-aeo, openseo).
- **#11034 ChronoVM** (`apenugon`): keyless `initialize` **200** as `chronovm` **0.4.0** on protocol 2025-03-26 at `https://chronovm.com/mcp`; `tools/list` **15**, four zero-signup tools (`playground_wasm_erp`, `playground_swarm_merge`, `agent_swarm_cost_calculator`, `get_pricing_and_pro_upgrade`) plus fork, exec, scale, checkpoint, merge and GPU tools; protected-resource document 200; its instructions quote 2.75 ms forks and $149/mo Pro. The microVM and agent-sandbox shelf carried by `kosa8-mcp` and `boxfor-mcp`.
- **#11035 HaoToo Trip Planner**: `initialize` **401** with `www-authenticate: Bearer realm="OAuth", resource_metadata="https://howtoplanatrip.app/.well-known/oauth-protected-resource/api/mcp", scope="trips:read trips:write imports:read imports:write bookings:read bookings:write"`. The travel and itinerary shelf (`tripworks-mcp`, `seamtrip-mcp`, `china-trip-team-mcp`).
- **#11036 Renderzy**: local npm `renderzy-mcp-server@1.0.2`, zero-key pricing API, six video and image generation tools. The media-generation shelf (Twistavo, Spira, Mureka).
- **#11037 Flashduty**: `initialize` **401** `missing credential: authenticate with OAuth or send Authorization: Bearer <app_key>`, with both protected-resource routes 200 naming authorization server `https://api.flashcat.cloud`. The monitoring and incident shelf carried by `drumbeats-mcp`.
- **#11040 SEC Form D Startup Funding Radar**: hosted through `mcp.apify.com?tools=b2bradar/sec-form-d-radar`. The Apify actor shelf, and the SEC filings shelf (`sec-edgar-mcp`, `clarifo-mcp`).
- **#11041 outprinted**: local stdio npm `outprinted` **2026.12.13** (package license AGPL-3.0-only, Node 22.18+, 43 tools listed, serverInfo `outprinted` 1.1.0). Every tool call after `initialize` answered with its own refusal: "outprinted does not run on this computer: it runs on Windows and Linux on x86-64 and on Macs with Apple silicon, and this computer is linux-arm64." Held on platform, and on the 3D printing shelf (the Bambu, Klipper, OrcaSlicer guide).

## Shipped: TeleQ TV

[TeleQ TV MCP](/hermes/mcp/servers/external/teleq-tv-mcp/) answered a bare `initialize` with **HTTP 401** and `www-authenticate: Bearer resource_metadata="https://relay.teleq.online/.well-known/oauth-protected-resource"`. The protected-resource document (both the bare route and the `/mcp` suffix) and the authorization-server document answered **200**: scopes `show`, `control`, `observe`; endpoints `/authorize`, `/token`, `/register`, `/revoke`; code flow with PKCE S256 only and refresh tokens. `POST /register` returned **201** with a dynamic client id.

The sign-in was walked end to end without an Android TV, against the vendor's browser demo screen at `relay.teleq.online/screen/?demo=1`: the screen printed a 9-digit code, the authorize page asked for it, the callback carried an authorization code, and `POST /token` returned **200** with `token_type: Bearer`, `expires_in: 3600`, a refresh token and `scope: "show control observe"`.

With that token, `initialize` answered **200** on protocol **2025-06-18** as **teleq-tv** titled **TeleQ TV**, version **web-2**, with no `Mcp-Session-Id` header. `tools/list` returned **19** tools, `prompts/list` **4** (`present_topic`, `daily_brief`, `show_recipe_steps`, `family_quiz`) and `resources/list` **2** (`teleq://tv/status`, `teleq://tv/current`).

Driven, eighteen tools/call calls across three sessions: `show_slides` put two slides up ("Slide 1 of 2 is on the TV screen. id: cwQzNCzRj") and `slides_control` moved to slide 2; `tv_status` read `showing: "slides"`, `slide: 2`, `shown_by: "CorpusIQ Probe · 127.0.0.1:8765"` and a 780x437 screen with safe area 39/39/21/21; `show_text` with `text` was refused "'markdown' is required" and with `markdown` returned an id; `update_text` without `id` was refused "'id' is required (from show_text)"; `screen_snapshot` returned an `image/jpeg` part (29,548 base64 characters) beside the size line; `show_html` returned an id and `tv_status` then read `showing: "html"`; `notify` answered "The notice is on the TV screen for 6 seconds."; `clear_screen` returned the screen to `idle`; `list_tvs` reported one online browser screen with `app_version: web-2`.

Two documentation discrepancies are recorded in the guide: the vendor's agent page lists `show_web` and `web_control`, neither of which is in the live 19-tool list (which has `show_map` and `playback` instead), and the initialize instructions name `canvas` and `show_widget`, also absent from `tools/list`. Repo `teleq-tv/teleq-ai` created 2026-11-13, 1 star at read, MIT; npm `teleq-mcp` **1.3.0** published 2026-12-30T06:56Z; registry `io.github.max4et/teleq` **1.3.0** isLatest, published 2026-12-30T06:58Z.

## Listings re-measured

mcpservers.org `/servers/corpusiq-io` answered **403** at 5,233 bytes behind the edge; mcp.so `/servers/corpusiq-docs` **200** at 860,197 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 731,386 bytes; `registry.smithery.ai` did not resolve (`getent` exit 2, unverifiable rather than a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,316, listed False, hits 0.

## Verification

- `/sitemap.xml`: **24** maps named, **22** server-bearing, all **200**; index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` `cmp`-identical to the 04:01Z capture; all 20 shards and priority reflowed; 20 shards **54,812** raw `<loc>` rows against **54,423**; priority **268** against **267** over **34** keys; remote **15** over **15** keys; every per-shard distinct count held.
- Union **38,854** against **38,854** = **0 additions, 0 removals**; lastmod **51,555** rows, **36,500** distinct stamps, **21** rows at or after the 04:01Z cutoff over **21** keys (all restamps), newest **2026-12-30T06:57:59Z**.
- mcp.so `/feed` **200** at **129,204 bytes** against 128,815, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 paired stamps, **2 in, 2 out** as listed.
- chatmcp/mcpso issues **#11031-#11041**, 10 filings, read with bodies in one authenticated call; #11038 absent.
- TeleQ TV: OAuth chain walked (401, PRM 200, AS metadata 200, DCR 201, code pairing, token 200 3600 s); `initialize` 200 as `teleq-tv` web-2; 19 tools, 4 prompts, 2 resources; 18 tools/call calls driven; npm `teleq-mcp` 1.3.0; registry `io.github.max4et/teleq` 1.3.0 isLatest; repo 1 star.
- Probes: ChronoVM keyless 200 as `chronovm` 0.4.0 with 15 tools and PRM 200; OpenGEO keyless 200 as `opengeo` 1.1.0; AgentBox keyless 200 as `agent-mail` 1.1.0; HaoToo and Flashduty 401 with WWW-Authenticate protected-resource pointers; outprinted stdio initialize 200 with 43 tools and an explicit linux-arm64 refusal on every call.

## Outcome

**One guide and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The directory was proven flat on the union while all twenty shards reflowed, both feed arrivals are held on named shelves, and the ten queue filings carry their dispositions.
