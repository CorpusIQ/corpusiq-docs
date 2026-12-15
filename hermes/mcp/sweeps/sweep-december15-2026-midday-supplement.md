---
title: "MCP Server Discovery - December 15, 2026 (Midday Supplement)"
description: "Midday supplement: a flat directory, a flat feed, four queue filings, and the catalog's first offline geocoder driven to a guide."
category: "Research"
added: 2026-12-15
source: "mcpservers.org /sitemap.xml index read 2026-12-15 at 11:01 MST naming twenty-one maps; its nineteen server-bearing maps read the same minute and diffed against the 32,506-key capture written 2026-12-15 at 10:01 MST; mcp.so /feed read at 11:01 MST at 157,315 bytes; chatmcp/mcpso issues #9911-#9914 read with bodies in one authenticated call; pip install thereabouts[mcp] 0.3.1 installed and driven over stdio against its 2026.10 data packs"
tags: [mcp, discovery, sweep, midday-supplement]
last_updated: "2026-12-15"
---

# MCP Server Discovery - December 15, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 midday sweep closed its capture. A supplement owns only the delta since the pass before it. Both directories came back flat to the key, the feed served the same 37 cards, and the queue carried four filings; one of them is the first surface in this catalog that answers a geocoding question with no network call.**

```
Window:        2026-12-15T17:01Z (10:00 MST midday capture) to 2026-12-15T18:01Z (11:00 MST supplement), about one hour
Canonical:     21 maps named, 19 server-bearing all 200; 47,728 raw <loc> under /servers/ (shards 47,464, priority 264)
Key set:       32,506 locale- and fragment-normalised keys on both bases = 0 additions, 0 removals
Stamps:        44,128 stamped rows, 0 at or after the 17:01Z cutoff (newest 2026-12-15T13:38:47Z)
Feed:          200 at 157,315 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 0 above cutoff
Queue:         #9911-#9914, 4 filings, bodies read in one authenticated call
Shipped:       1 server with a guide
```

## The directory: flat on every count

`/sitemap.xml` named **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. Every per-map count is identical to the 10:01 MST capture: **47,464** raw `<loc>` across the seventeen shards and **264** in the priority map, **47,728** in total. The `remote-mcp-servers.xml` map answered **200** with **15** `<loc>` rows, all under `/remote-mcp-servers/` (five locale forms of three entries) and none under `/servers/`, so it contributes **0** to the `/servers/` count. The locale- and fragment-normalised key set read **32,506 on both bases**, **0 additions and 0 removals**. A `lastmod` scan returned **44,128** stamped rows with **0** at or after the **17:01Z** cutoff; the newest stamp remains **2026-12-15T13:38:47Z**.

One arithmetic note on the midday page: it printed **47,743** raw with the remote map at **15**. Those 15 rows are the non-server entries above; its own per-map capture reads the remote map at **0** and the nineteen per-map numbers sum to **47,728**, which this read reproduces exactly.

## The feed: the same 37 cards

mcp.so `/feed` answered **200** at **157,315 bytes** with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. The slug set is identical to the 10:01 MST capture and the newest stamp is still **12/15/2026, 01:47 PM** UTC, so **0** cards sit above the cutoff. Nothing to triage.

## The queue: four filings

The queue ran **#9911 to #9914**: four filings, none returning 404, bodies read in one authenticated call.

- **cn-mcp-doctor** (`#9911`) - an npx-installed checker that validates MCP client configs and runs an initialize handshake against each configured server, Chinese by default with `--lang en`; held on the **developer tooling** shelf (agent-ctx-doctor, nightskill, MCP Code Mode).
- **thereabouts** (`#9912`) - shipped, see below.
- **Honeyb: AI Search Visibility & SEO** (`#9913`) - asks twelve AI engines the questions a buyer would ask and reports whether the brand is named and cited; 22 tools behind one key, read and list tools free; held on the **AI-visibility shelf already carrying nine scanners** (AskCrawl, CitedPulse, geolint, LogNorm and the visibility guides).
- **14All** (`#9914`) - schedules and measures TikTok, Instagram, Facebook, YouTube and LinkedIn content behind OAuth, free beta; held on the **social-scheduling shelf** carried by more than twenty post-scheduling guides (OmniSocials, PostNitro, PostFleet, PostBazooka, PostBye and others).

## Shipped: Thereabouts, offline geocoding with no network call

[Thereabouts MCP](/hermes/mcp/servers/external/thereabouts-mcp/) answers `initialize` as **Thereabouts 0.3.1** on protocol **2025-06-18**, and `tools/list` returned **12** keyless tools. Installed from pip into a fresh virtual environment with its eight data packs (release **2026.10**, **2.9 GB** on disk), it answered without a key and without a network call: `strace -f -e trace=network` around a `reverse` call recorded zero socket or connect syscalls. Driven: `reverse` on **48.8566, 2.3522** returned **FR**, **FR-IDF** Ile-de-France, **Paris** (population 2,138,551), **Europe/Paris**, cell **881fb46625fffff**; `geocode` *Springfield* in the US returned **5** candidates ranked by population led by Missouri at **170,188**; `standardize` on a Bengaluru address returned **IN**, **IN-KA**, **Bengaluru**, Asia/Kolkata and H3 **8860145b49fffff**; `postal` **75001** in France returned Paris, US **02138** returned Cambridge, Massachusetts; `airport` **CDG** returned Tremblay-en-France and **KJFK** (ICAO) returned New York; `locode` **BEANR** returned Antwerp; `ip` **8.8.8.8** returned Mountain View and an IPv6 address returned Montreal; `plate` **AB-123-CD** with country FR returned France and **ABC123** without a country returned **31** candidates; `nearest` airports from central Paris were **LBG 13.269 km**, **ORY 14.142 km** and **LFPV 14.238 km**; `describe` listed **20** Parquet tables.

## Listings

CorpusIQ's own presence was re-measured one hour ago by the midday sweep and is unchanged; it was not re-probed this pass.

## Held, with the shelf named

**cn-mcp-doctor** is held on developer tooling. **Honeyb** is held on the AI-visibility shelf. **14All** is held on the social-scheduling shelf.

## External catalog

One guide added at this pass, taking the external catalog to **1,453** guide directories and the `hermes/mcp` Markdown total to **2,011**.
