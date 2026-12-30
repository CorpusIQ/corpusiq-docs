---
title: "MCP Server Discovery - December 30, 2026 (Midday Supplement)"
description: "Midday supplement: all 24 sitemaps byte-identical, one feed card swapped and one queue filing shipped as a live meeting guide."
category: "Research"
added: 2026-12-30
source: "mcpservers.org /sitemap.xml index read 2026-12-30 at 18:00Z (11:00 MST) naming 24 maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the capture written 2026-12-30 at 17:00Z; mcp.so /feed read at the same hour at 128,873 bytes and compared card-for-card against the 17:00Z capture; chatmcp/mcpso issues #11062-#11066 read with bodies in one authenticated call; POST https://meeting.coach/mcp initialized and driven keylessly 2026-12-30 18:05Z to 18:25Z (initialize, tools/list, create_room, get_room, start_poll choice and yesno and scale, close_poll, collect_topics, start_timer, spin items and people, wrap_up, get_summary, close_room, plus wrong-key, bad-code, bad-enum, missing-argument and wrong-type calls); meeting.coach/assistants.html read the same hour; official registry searches for coach.meeting, warerushai, matjido and ywave read the same hour; mcp.so /servers/listing-f33f39 detail page and https://mcp.daedongmap.com/mcp tools read the same hour"
tags: [mcp, discovery, sweep, midday-supplement, meetings, facilitation, polls, topics, timers, directory-flat, queue]
last_updated: "2026-12-30"
---

# MCP Server Discovery - December 30, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. All 24 sitemaps came back byte-identical, the feed swapped one card for another, the queue grew by five filings, and one of those filings is the guide: meeting.coach, a keyless server that turns a shared screen into a live meeting with polls, ranked topics, a timer and a spinner.**

```
Window:        2026-12-30T17:00Z (10:00 MST midday read) to 2026-12-30T18:01Z (11:00 MST supplement read), about one hour
Documents:     24 maps named, 22 server-bearing all 200 (20 shards, priority, remote)
Raw:           20 shards 55,169 raw <loc> rows plus priority 255 and remote 15
Union:         38,857 keys against 38,857 = 0 additions, 0 removals (byte-identical files)
Stamps:        51,747 lastmod rows, 36,504 distinct stamps; 0 rows at or after the 17:00Z cutoff (newest 2026-12-30T16:03:02.766Z)
Feed:          200 at 128,873 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 1 in, 1 out
Queue:         #11062-#11066, 5 filings
Shipped:       1 server with a guide
```

## The directory: all 24 maps byte-identical

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**, and the index plus all **24** maps came back **byte-identical** (`cmp`) to the 17:00Z capture the midday sweep wrote: 25 files compared, 25 identical.

The twenty shards hold **55,169** raw `<loc>` rows, `priority-servers.xml` **255** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count is the midday figure: `servers/1` **1,986**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/19` **2,000** each, `servers/20` **864**. The locale- and fragment-normalised union reads **38,857 on both bases**: **0 additions and 0 removals**.

A `lastmod` scan over the server maps returns **51,747** rows and **36,504** distinct stamps with **0** rows at or after the **17:00Z** cutoff. The newest stamp on any map is **2026-12-30T16:03:02.766Z**, from the midday window the previous pass already counted.

## The feed: one in, one out

mcp.so `/feed` answered **200** at **128,873 bytes** against **128,585** in the stored 17:00Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired slug-and-stamp tuples:

- **In:** `/servers/listing-f33f39`, stamped **12/30/2026, 04:15 PM** UTC, shown as "Submitted 2 hours ago" at read. The detail page names **Matjido** (맛지도): recorded restaurant menu prices and minimum order amounts in **Yeosu, South Korea**, comparing delivery-app prices. Its endpoint `https://mcp.daedongmap.com/mcp` answered `initialize` **200** keylessly as `matjido` **1.1.1** on protocol 2025-06-18 with **2** tools (`matjido_search_menu`, `matjido_store_menu`); a 치킨 search in 여수시 returned **11** matches with a price snapshot dated **2026-12-30T14:17:33Z**, the first row `원조 옛날통닭` at **13,000 KRW** on 쿠팡이츠 flagged `olderThan30Days: true` (price checked 2026-08-30); no city answered `needs_city`, and 서울 answered `unsupported_city` ("현재 맛지도는 여수시만 지원합니다"). Registry `com.daedongmap.mcp/matjido` **1.1.1** isLatest. **Held**: geo-niche restaurant price shelf (DelivApp restaurant ordering, Marea Alcalina restaurant storefront); single-city coverage and two read-only tools.
- **Out:** `/servers/mail-the-block` (stamped 5 days ago).

## The queue: five filings, one shipped

The queue ran **#11062** to **#11066**, **5** filings. The midday pass owned up to #11061.

- **#11063 meeting.coach** (`joehunt`, 2026-12-30T17:06:58Z) - shipped, see below.

**Held, with the shelf named.**

- **#11062 ziwei-pure-mcp** (`kevennod9511`; stdio via `npx -y github:kevennod9511/ziwei-12base-trainer`, MIT, zero-dependency, **4** tools for Ziwei Doushu natal charts, palace and star drilldown, and a Taiji perspective converter, no key). The astrology and Eastern metaphysics shelf, carried by Eastern Fate BaZi, Karma Jyotisha, Astrology API, Master and Yarrow Eastern Metaphysics.
- **#11064 YWave Global Studio** (`yuanweizhang94-crypto`; `https://studio.imzyw.com/api/mcp`): `initialize` **200** keylessly as `ywave-global-canvas-mcp` **2.0.0** on protocol 2025-03-26 with **16** tools (`ywave_list_models`, `ywave_create_workflow`, `ywave_upload_media`, `ywave_submit_node_tasks`, `ywave_export_capcut_draft` and others), then every `tools/call` answered **HTTP 401** JSON-RPC `-32001` "Invalid or missing YWave Access Key". Discovery-open, execution-gated. The AI video generation shelf, saturated by HyperFrames, Nano Banana 3 and Veo 3.1, Impractical Motion and sparkray; the vendor also names 40+ video and image models.
- **#11065 WareRushAI** (`gastom1987-pro`; `https://app.warerushai.com/mcp`): `initialize` **401** `{"error":"invalid_token"}` with no `WWW-Authenticate` and no protected-resource pointer; registry `com.warerushai/warerushai` **0.3.0** isLatest describes a read-only server for catalog, warehouses, inventory and listing issues. The e-commerce operations and inventory shelf (Master e-commerce operations, Spark Inventory, DPX Inventory Sandbox).
- **#11066 Video and Podcast Transcripts by Aemon** (`georgeUt`; remote through the Apify MCP endpoint `https://mcp.apify.com?tools=...` with Apify OAuth or a Bearer token; repo `aemon-cz/video-transcripts-mcp`): four Apify actor tools for TikTok, YouTube, Instagram Reels, X, Facebook videos and podcasts, priced per item on the user's own Apify account. The transcription shelf, saturated by Pepys, bulktranscripts, TranscribeAVideo and tiktok-transcript-mcp.

## Shipped: meeting.coach, a live meeting on the shared screen

[meeting.coach MCP](/hermes/mcp/servers/external/meeting-coach-mcp/) answered `initialize` **200** keylessly on `https://meeting.coach/mcp`, with no session id and no `WWW-Authenticate`, as **meeting-coach** **1.0.0** on protocol **2025-06-18**. `tools/list` returned **11** tools: `create_room`, `get_room`, `show`, `start_poll`, `close_poll`, `collect_topics`, `start_timer`, `spin`, `wrap_up`, `get_summary` and `close_room`.

**Measured.** `create_room` with `setup: "standup"` returned a 5-letter code, a `host_key`, the join, big-screen and host-controls links, and theme `sprint` (`quick-decision` gave `boardroom`; no arguments gave `midnight`). `get_room` showed `on_screen: "lobby (QR code)"`, `people_joined: 0`, `limit: 50` and a timer object. A 4-option `choice` poll, a `yesno` poll (options `["Yes","No"]`) and a `scale` poll (options `1` to `5`, accepting `labels: ["Rough","Great"]`) each returned the question, options, `open: true` and zero counts. `collect_topics` with `votes_per_person: 3` switched the screen to `topics`. `start_timer` with `minutes: 5` reported `running: true` and `seconds_left: 300`. `spin` with `mode: "items"` and three items returned `last_pick: "Gamma"`; `mode: "people"` with nobody joined was refused. `wrap_up` returned `summary_ready: true` and a markdown summary under `untrusted_participant_text`; `get_summary` returned the same markdown. `close_room` refused without `confirm` ("Closing ends the meeting for everyone. Ask the human first, then call with confirm=true.") and, with `confirm: true`, returned `closed: true` and the summary.

**Defects recorded.** `get_room` with an empty arguments object and `start_poll` with `labels` sent as an object instead of an array both answered **HTTP 500** `{"message":"Internal Server Error"}` rather than a JSON-RPC error; and `create_room` with `setup: "not-a-setup"` created a room silently, though the schema restricts `setup` to ten values. Wrong or missing `host_key` answered `isError: true` "Wrong host key for this room"; an unknown room code answered "Room not found or closed"; an invalid `screen` answered "Unknown helper".

**Vendor page.** The assistants page lists the same eleven free tools, puts Pro planning tools at `https://meeting.coach/mcp/pro` (email sign-in code or Pro key), states a room is deleted on close or automatically within 24 hours and a limit of about 20 new rooms a day per connection, and says the assistant never sees names or who voted. Registry `coach.meeting/meeting-coach` **1.0.0** isLatest.

## The shelf reading

The meeting shelf held no guide about running a meeting live: Granola, Plaud and ParrotNotes cover meeting notes and transcripts, and AgendaForge covers event operations. meeting.coach is the first live-facilitation guide in the tree, covering the room, the poll, the ranked topics, the timer and the spinner on one shared screen.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## Verification

- `/sitemap.xml`: **24** maps named, **22** server-bearing, all **200**; index plus all **24** maps `cmp`-identical to the 17:00Z capture (25 files compared, 25 identical).
- 20 shards **55,169** raw `<loc>` rows; priority **255** over **34** keys; remote **15** over **15** keys; union **38,857** on both bases = **0 additions, 0 removals**; lastmod **51,747** rows, **36,504** distinct stamps, **0** rows at or after the **17:00Z** cutoff, newest **2026-12-30T16:03:02.766Z**.
- mcp.so `/feed` **200** at **128,873 bytes** against 128,585, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 paired stamps: **1 in** (`listing-f33f39`, Matjido), **1 out** (`mail-the-block`).
- chatmcp/mcpso issues **#11062-#11066**, **5** filings, read with bodies in one authenticated call.
- meeting.coach: keyless `initialize` 200 as `meeting-coach` 1.0.0 on 2025-06-18; 11 tools; create_room, get_room, choice, yesno and scale polls, close_poll, collect_topics, timer, spinner (items and people), wrap_up, get_summary, close_room driven; wrong-key, bad-code, bad-enum, missing-argument and wrong-type refusals recorded; registry `coach.meeting/meeting-coach` 1.0.0 isLatest.
- Probes: YWave keyless initialize 200 with 16 tools and 401 on tools/call; WareRushAI 401 `invalid_token`; Matjido keyless 200 as `matjido` 1.1.1 with 2 tools, search driven in 여수시 (11 matches) and refused for 서울.

## Outcome

**One guide and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The directory carried zero additions and zero removals, the feed carried one held card, and the five queue filings carry their dispositions.
