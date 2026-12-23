---
title: "MCP Server Discovery - December 23, 2026 (Night)"
description: "Night sweep: 498 directory additions from a shard refill, two feed cards and two guides - bare metal server price search and a voice cutoff scanner."
category: "Research"
added: 2026-12-23
source: "mcpservers.org /sitemap.xml index read 2026-12-23 at 03:01 MST (2026-12-23T10:01Z) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,261-key capture written 2026-12-22 at 21:01 MST (2026-12-23T04:01Z); mcp.so /feed read at 10:01Z at 144,954 bytes and diffed against the 04:01Z capture; chatmcp/mcpso issues #10520-#10541 read with bodies in one authenticated call; https://infracircle.dev/mcp and https://aivoicedb.com/mcp driven on 2026-12-23 over keyless initialize, tools/list and tools/call; infracircle.dev/docs/mcp, aivoicedb.com and ElevenLabs' Default voices help page read the same day"
tags: [mcp, discovery, sweep, night, hosting, bare-metal, voice, elevenlabs, tts, casting, keyless, queue]
last_updated: "2026-12-23"
---

# MCP Server Discovery - December 23, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:01 MST evening capture. The directory came back with a shard refill: `servers/18` grew from 1,262 to 1,752 distinct keys and carried 498 server additions, 491 of them stamped inside the previous window. The feed rotated two cards in and two out, the queue ran 22 filings, and two guides came out of the queue: a keyless bare metal server price search and a keyless ElevenLabs voice casting and December 31 cutoff scanner.**

```
Window:        2026-12-23T04:01Z (21:01 MST evening read) to 2026-12-23T10:01Z (03:01 MST night read), about 6 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           51,167 shard <loc> rows plus priority 236 and remote 15
Union:         35,753 locale- and fragment-normalised keys against 35,261 = 499 additions, 7 removals
Stamps:        47,665 lastmod rows, 33,347 distinct stamps; 68 rows at or after the 04:01Z cutoff over 68 keys (all restamps); newest 2026-12-23T06:23:35Z
Feed:          200 at 144,954 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 2 in, 2 out
Queue:         #10520-#10541, 22 filings
Shipped:       2 servers with guides
```

## The directory: a shard refill carried 498 servers

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **51,167** raw `<loc>` rows against **50,606** at the 04:01Z capture, `priority-servers.xml` **236** rows and `remote-mcp-servers.xml` **15** rows.

Every per-map distinct count held except `servers/18`, which read **1,752** distinct keys against **1,262**. `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/17` **2,000** each. The locale- and fragment-normalised union is **35,753 against 35,261**, **499 additions and 7 removals**.

Of the **499** additions, one is the remote map's key `remote-mcp-servers/clockwise` (the stored baseline carried no remote-map line), leaving **498** servers: **491** in `servers/18`, 2 each in `servers/6` and `servers/17`, and 1 each in `servers/7`, `servers/13` and `servers/16`. They are **31** `apify-com-*` listings, **355** other single-slug pages and **112** namespaced listings. Their `lastmod` stamps sit in the previous window: **488** at `2026-12-23T00:xxZ` (17:xx MST on December 22), 2 at `01:xxZ` and 1 at `03:xxZ`, with 7 older singles. They are the evening window's listings arriving late through the `servers/18` refill.

Of the **7** removals, six are fragment-form flips, where the same slug is now served under a `%23` anchor (`actimateai/actimate-plugin`, `ahmedkhaleel2004/gitdiagram`, `ai-shopping-feeds/ai-shopping-feeds-mcp`, `openllmsh/npm`, `podop29/shotpipe-mcp`, `rsjii/touchdown`), and one is a genuine removal: `servers/descovo-com-docs`, absent from all twenty maps.

A `lastmod` scan over the eighteen server maps returned **47,665** rows and **33,347** distinct stamps, with **68** rows at or after the **04:01Z** cutoff over **68** keys; every one of those keys was already in the baseline, so the window produced **0** further arrivals and 68 restamps. Newest stamp: **2026-12-23T06:23:35Z**.

## The feed: two cards in, two out

mcp.so `/feed` answered **200** at **144,954 bytes** (was 145,802), with **37** card links over **37** distinct slugs (**32** `/servers/` and **5** `/agents/`) and **30** stamps. Against the stored 04:01Z capture, two slugs are new and two rotated off.

- **`/servers/slimsnap`** (stamp `12/23/2026, 09:58 AM` UTC): a Mac and Windows desktop capture reader over stdio, held as platform-bound.
- **`/servers/quick-sop`** (stamp `12/23/2026, 04:28 AM` UTC): an OAuth remote at `https://app.quicksophq.com/mcp`, held on the SOP shelf.
- Rotated off: `/servers/pbn-ltd` and `/servers/zinn-digital`.

## The queue: 22 filings, two shipped

The queue ran **#10520-#10541**, **22** filings, read with bodies in one authenticated call. Two were driven to guides: **#10526 infracircle** and **#10530 AIVoiceDB**.

**Held, with the shelf named (20):** **#10520 MeetMyAgent** (AI-employee and agent-discovery shelf, a prior disposition from October 25), **#10521 @ihyeon/qa-mcp** (agent QA and Playwright testing shelf), **#10522 Google Lens OCR**, **#10523 India Jobs** and **#10524 China Jobs** (three getascraper listings on the Apify scraper shelf), **#10525 motionprompt-mcp** (AI video prompt shelf), **#10527 Elora Grid** (electrical equipment CAD shelf), **#10528 Kesy** (phone-receptionist shelf; its seven keyless tools are product brochures), **#10529 Adamant OS** (vendor knowledge-base shelf: two keyless tools and five resources about its own OS), **#10531 Nano Banana 3 and Veo 3.1** (AI image and video generation shelf), **#10532-#10534 ead-factory, gocertius, ead-enterprise-suite** (e-signature shelf, a second wave from g-digital by Garrigues after #9974-#9978 and #8291-#8299), **#10535 Fizzdoc** (document-utility shelf, prior disposition from October 19), **#10536 Pipedream to n8n Migration** (workflow migration shelf), **#10537 US Regulatory and Recall Monitor** (recall and regulatory shelf owned by RecallsAPI, with Federal Register Intelligence held at #10017), **#10538 agent-memory-mini** (agent memory shelf), **#10539 veerswap-mcp-http** (crypto swap shelf), **#10540 DepthFeed** (prediction-market shelf beside `kalshi-mcp` and PolyEdge), and **#10541 Truenoon BaZi** (BaZi and Chinese calendar shelf beside BaziTools and White Whale Bazi).

**The wave**: 498 server slug additions, 31 `apify-com-*` actor listings (getascraper, boundlesswhimsy, citearray, cliqtomedia, thienphucnt and worthfulravioli), 355 other single-slug pages and 112 namespaced listings, left on their class shelves. The arrivals include a handful already dispositioned recently (`xuehua-s/droidxray` #10491, `williamhsu/familytrees-mcp` #10492, `cancelyoursaas/leadcut-mcp` #10507, `kstling/nuclearsim-physics-mcp` from December 22 night) and the rest are the long tail of listing pages, docs pages and single-product sites.

## Shipped: Infracircle and AIVoiceDB

### Infracircle - bare metal server price search

`https://infracircle.dev/mcp` answered keyless **200** on **2025-06-18** as **infracircle** **1.0.0**, with **2** tools. `find_servers` with 8 cores, 32 GB, under $100 and country DE returned **1** server: Unihost OVE-R2, Xeon E-2388G, **$93.97** a month plus **$69.38** setup, value **2.89** against a usual price of $271.57, provider rating 4.5 from 160 reviews. At $80 the same query returned **0**, with `held_back` naming ECC and 1 Gbps. A 16-core, 64 GB, under-$200 query returned **11** rows (OVHcloud RISE-5 at $192.41, Unihost at $149.55, BelHost at $159.28 rating 4.8). `recommended: false` at $50 returned **471** rows from $5.00. `get_provider` Hetzner returned rating **3.0** from **3,804** reviews, **115** servers in stock, cheapest $65.96; an unknown provider returned a clean `isError`. Recorded defects: the default applies fourteen silent filters (one filter set echoed only in the response), `total` counts after the one-per-provider rule while `by_size` sums to **61,648** against `total` 62,393 with the rule off, and the registry lists **1.0.2** against a serverInfo **1.0.0**. First guide for bare metal server price search; filing #10526.

### AIVoiceDB - ElevenLabs voice casting and Dec 31 cutoff scanner

`https://aivoicedb.com/mcp` answered keyless **200** on **2025-03-26** as **aivoicedb** **1.2.0**, with **7** tools, all seven driven. `browse_voices` returned **17** voices (Tim Hook 215 WPM, 4,482 library adds); `match_voices` for a dental-clinic support agent returned Joseph, Marcus and Logan; `get_voice` marcus gave 206 WPM and settings for `eleven_v4`; `check_deprecated_voice_ids` flagged George (`JBFqnCBsd6RMkjVDRZzb`) as `critical_dec31` with replacement Eldrin (`6WwXjDDEMyNmFG95zycZ`) while ignoring a second ID; `get_dec31_replacement` mapped Brian to Sawyer (`8dEUmyPMdDdK91vboYih`) and Adam to `default_unlisted`; `estimate_script_duration` timed a 15-word script at 6 to 7 seconds; `plan_voice_integration` returned a Vapi option with model and voice ID. ElevenLabs' own help page confirms the 19-row replacement table and the December 31, 2026 expiry. Caveats: the server discloses it earns rewards on some catalog voices, `preview_audio_url` is null on the rows checked, and the catalog's own last-verified date is 2026-12-07. First guide for ElevenLabs voice casting and the December 31 cutoff; filing #10530.

## Listings

Re-measured at this pass: mcp.so `/servers/corpusiq-docs` **200**; the official registry holds `io.corpusiq/multi-source-mcp` records 1.0.0 to **1.0.3** with 1.0.3 isLatest; mcpservers.org `/sitemap.xml` answered **200** naming 22 maps.

## Verification

- `/sitemap.xml` names 22 maps, 20 server-bearing, all 200; 18 shards 51,167 raw `<loc>` rows, priority 236, remote 15.
- Per-map distinct: servers/1 1987, /2 1990, /3 1994, /4 1999, /5 1996, /6 1999, /7 to /17 2000 each, /18 1752 (was 1262); normalised union 35,753 against 35,261 = 499 additions, 7 removals (6 fragment-form flips, 1 genuine: `servers/descovo-com-docs`).
- `lastmod`: 47,665 rows, 33,347 distinct stamps, 68 rows at or after the 04:01Z cutoff over 68 keys, all baseline restamps; newest 2026-12-23T06:23:35Z.
- mcp.so `/feed` 200 at 144,954 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 2 in (`/servers/slimsnap`, `/servers/quick-sop`), 2 out (`/servers/pbn-ltd`, `/servers/zinn-digital`).
- chatmcp/mcpso issues #10520-#10541 read with bodies in one authenticated call; 22 filings; 2 shipped, 20 held with shelves named.
- Two endpoints driven on 2026-12-23: `infracircle.dev/mcp` (keyless 200, 2 tools, sixteen calls) and `aivoicedb.com/mcp` (keyless 200, 7 tools, nine calls); ElevenLabs' Default voices help page read the same day.
- No account was created, no OAuth token was held and no message was sent.

## External catalog

Two guides added at this pass, taking the external catalog to **1,538** guide directories and the `hermes/mcp` Markdown total to **2,123**.
