---
title: "MCP Server Discovery - December 24, 2026 (Night)"
description: "Night sweep: all twenty-one directory maps byte-identical to the evening capture, no feed rotation, six queue filings and two guides."
category: "Research"
added: 2026-12-24
source: "mcpservers.org /sitemap.xml index read 2026-12-24 at 03:00 MST (10:01Z) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and cmp'd against the capture written 2026-12-24 at 21:00 MST (04:01Z); mcp.so /feed read at 2026-12-24T10:03Z at 145,858 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #10599-#10604 read with bodies in one authenticated call; https://mcp.exhibitview.net/public/mcp and https://mcp.seamtrip.com/mcp driven on 2026-12-24 over keyless initialize, tools/list and seven tools/call each; the official MCP registry read for io.github.exhibitview-net/legaltech-intelligence, com.seamtrip/mcp, ai.saveslot/saveslot and io.github.zzhjjd100-dot/video-lite"
tags: [mcp, discovery, sweep, night, legaltech, funding, acquisitions, conferences, travel, calendars, timetables, ferries]
last_updated: "2026-12-24"
---

# MCP Server Discovery - December 24, 2026 (Night)

**The 03:00 MST tick, six hours after the 21:00 MST evening capture. All twenty-one server-bearing sitemaps came back byte-identical to the 04:01Z read: zero additions, zero removals, zero `lastmod` rows after the cutoff. The feed served the same 30 card stamps, the queue grew by six filings, and two guides came out of the pass: a sourced legaltech deals database and an Asia trip planner with real timetables.**

```
Window:        2026-12-24T04:01Z (21:00 MST evening read) to 2026-12-24T10:01Z (03:00 MST night read), about 6 hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           51,375 shard <loc> rows plus priority 236 and remote 15
Union:         36,228 keys against 36,228 = 0 additions, 0 removals
Stamps:        48,111 lastmod rows, newest 2026-12-24T03:18:04Z, 0 rows at or after the 04:01Z cutoff
Feed:          200 at 145,858 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 0 in, 0 out
Queue:         #10599-#10604, six filings
Shipped:       2 servers with guides
```

## The directory: byte-identical to the evening capture

`/sitemap.xml` still names **23** maps: nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, plus `static.xml` and `skills.xml`. The **21** server-bearing maps all answered **200**, and every one of them is **byte-identical** (`cmp`) to the file the 04:01Z evening pass left on disk.

- Shard `<loc>` rows: **51,375** (`priority-servers.xml` **236**, `remote-mcp-servers.xml` **15**).
- Per-map distinct keys, unchanged: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **229**.
- Union on the evening basis (19 shards plus priority, the remote map's 15 locale forms of `clockwise` excluded as before): **36,228 keys on both captures** - **0 additions, 0 removals** after `%23` fragment and locale-prefix normalisation.
- `lastmod`: **48,111** rows, newest **2026-12-24T03:18:04Z** (the same stamp the evening pass read), **0** rows at or after the **04:01Z** cutoff.

A flat capture proved three ways: byte-identical map files, an identical key set, and zero stamps after the cutoff.

## The feed: zero rotation

mcp.so `/feed` answered **200** at **145,858 bytes**. It carries **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps; the **30** slug-plus-stamp pairs are identical to the stored 04:01Z capture - **0** in, **0** out. Newest card: `pslscore-a46597` at `12/24/2026, 02:27 AM` UTC, the one card the evening pass already dispositioned (held, appearance-scoring shelf).

## The queue: six filings, two shipped

The queue ran **#10599-#10604**, **six** filings, read with bodies in one authenticated call. Two were driven to guides: **#10599 ExhibitView Legaltech Intelligence** and **#10604 SeamTrip**.

**Held, with the shelf named (4):** **#10600 LiveFaceSwapAI** (consumer webcam face-swap; keyless `initialize` **200**, **4** tools, consumer entertainment shelf), **#10601 GuardVibe** (a *listing update request* to mcp.so for an existing product with no catalogue entry - a listing correction, not a submission), **#10602 video-lite** (local stdio Node file using ffmpeg/ffprobe, registry `io.github.zzhjjd100-dot/video-lite` 0.1.0; video-processing shelf beside Muxara, and the same author's `agent-memory-lite` and `spanpaw-lite` were held on the previous pass - single-author fleet), **#10603 SaveSlot** (structured agent database, Apache-2.0, npm CLI; OAuth **401** with `WWW-Authenticate: Bearer resource_metadata="https://api.saveslot.ai/.well-known/oauth-protected-resource/mcp"` and a **200** protected-resource document listing five `saveslot.*` scopes; agent memory and structured-state shelf, saturated).

## Shipped: two guides

### ExhibitView Legaltech Intelligence MCP - legaltech deals with sources

`chatmcp/mcpso` filing **#10599**; endpoint `https://mcp.exhibitview.net/public/mcp`, keyless **initialize 200** on protocol **2025-06-18** as `exhibitview-legaltech-deals` **0.3.0**, **7** tools, **5** prompts, registry `io.github.exhibitview-net/legaltech-intelligence` **0.3.0**, code MIT and data CC BY 4.0. `search_transactions` for "AI contract review startups acquired" returned `total_matches: 1` (Legly, acquired by Oneflow AB, 2026-12-17; price about SEK 19.6M in the milestone notes while the structured `amount` stays null); `resolve_company` on `harvey.ai` returned Harvey with **8** transaction ids (three reviewed funding rounds as target, five acquisitions as buyer, four pending); `get_company_history` returned **4** reviewed and `pending_records_hidden: 4`, first a $200,000,000 Growth round co-led by GIC and Sequoia; `summarize_activity` returned **1** unique transaction with `disclosed_amount_subtotals` empty; `search_events` returned **77** matches with 8 undated hidden; `get_event` returned a DRI 2027 conference record with `review_status: supplied_unverified` and `evidence_status: organizer_supported`. Deals dataset `2026-12-22.6` covers 2026-01-01 to 2026-12-22 and says `exhaustive: false`; events `events-2026-12-22.4` covers 2026-10-10 to 2027-12-31. `prompts/list` returned the five prompts the filing claims. A wrong argument name (`query` instead of `name`) came back as a clean validation error. Guide: `/hermes/mcp/servers/external/exhibitview-legaltech-intelligence-mcp/`.

### SeamTrip MCP - Asia trip planner with timetables

`chatmcp/mcpso` filing **#10604**; endpoint `https://mcp.seamtrip.com/mcp`, keyless **initialize 200** on **2025-06-18** as `seamtrip` **1.2.0**, **7** tools, registry `com.seamtrip/mcp` **1.2.0** (published 2026-12-24T09:17:42Z), repository `Seamtrip/seamtrip-plugins`. `list_countries` returned **17** countries and **104** destinations (Thailand 21, Vietnam 10, Japan 10, …), with India and China in `coming_soon`. `get_route_options` Bangkok to Koh Tao on 2027-01-15 returned **5** options: 06:00 to 15:20 ferry-plus-Grab at **1,330 THB**, 21:30 to 08:35 overnight at **930 THB**, and three flight combinations up to **5,320 THB** (one marked `connection: tight`); each carries `times_confirmed_with_operator: false`. `check_connection` for a 14:30 landing at BKK returned `verdict: not_today`, 2 h for immigration and bags, **0** onward ways today, and a next-morning plan B via Samui at **4,950 THB**. `plan_trip` returned a 9-night two-stop plan with Bangkok's Thong Lo stay area at **1,900 THB** per room per night, ELARO airport pickups from **980 THB**, and a `warnings` entry that the stops add to 7 nights while the dates cover 9. `destination_guide`, `list_destinations` and `booking_links` also driven; the data note states partner commission and that SeamTrip does not book or take payment. Guide: `/hermes/mcp/servers/external/seamtrip-mcp/`.

## Listings

Re-measured at this pass: mcp.so `/servers/corpusiq-docs` **200** (860,523 bytes) and `/server/corpusiq` **404** (23,231 bytes); glama `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** (593,379 bytes); the mcpservers.org sitemap union still carries both `servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`, its `/servers/corpusiq-io` detail route answered **403** to curl (Cloudflare edge block, as before); the official registry holds `io.corpusiq/multi-source-mcp` 1.0.0 through **1.0.3**. Smithery not re-measured.

## Verification

- `/sitemap.xml` names **23** maps, **21** server-bearing, all 200; all 21 byte-identical (`cmp`) to the 04:01Z capture.
- 19 shards **51,375** raw `<loc>` rows, priority **236**, remote **15**; per-map distinct unchanged (1 1987, 2 1990, 3 1994, 4 1999, 5 1996, 6 1999, 7 to 18 2000 each, 19 229).
- Union **36,228** keys against **36,228** = **0 additions, 0 removals**; `lastmod` 48,111 rows, newest 2026-12-24T03:18:04Z, **0** rows at or after the 04:01Z cutoff.
- mcp.so `/feed` 200 at 145,858 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 30 paired slug-plus-stamp tuples identical to the stored capture: 0 in, 0 out.
- chatmcp/mcpso issues #10599-#10604 read with bodies in one authenticated call; 6 filings; 2 shipped, 4 held with shelves named.
- ExhibitView: 7 of 7 tools driven keyless, 5 prompts listed; SeamTrip: 7 of 7 tools driven keyless. No account was created, no OAuth token held and no message sent.

## External catalog

Two guides added at this pass, taking the external catalog to **1,546** guide directories and the `hermes/mcp` Markdown total to **2,134**.
