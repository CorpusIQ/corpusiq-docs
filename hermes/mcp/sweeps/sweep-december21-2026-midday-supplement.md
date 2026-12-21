---
title: "MCP Server Discovery - December 21, 2026 (Midday Supplement)"
description: "Midday supplement: flat directory, one feed card and three filings, and a YouTube thumbnail A/B testing guide for ThumbnailTest."
category: "Research"
added: 2026-12-21
source: "mcpservers.org /sitemap.xml index read 2026-12-21 at 18:01Z (11:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 34,843-key capture written 2026-12-21 at 17:01Z; mcp.so /feed read at 18:01Z at 143,266 bytes and diffed against the 17:01Z capture; chatmcp/mcpso issues #10419-#10421 read with bodies in one authenticated call; https://api.thumbnailtest.com/mcp and its OAuth documents and /openapi read 2026-12-21; dataflow-l2-mcp 0.1.1 installed from PyPI and driven over stdio; https://mcp.ganttpro.com/mcp probed"
tags: [mcp, discovery, sweep, midday-supplement, youtube, thumbnails, ab-testing, oauth, queue]
last_updated: "2026-12-21"
---

# MCP Server Discovery - December 21, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. The directory came back flat on every count, the feed rotated one card in and one out, and the three queue filings carried one guide: a YouTube thumbnail and title A/B testing service behind OAuth 2.1.**

```
Window:        2026-12-21T17:01Z (10:01 MST midday capture) to 2026-12-21T18:01Z (11:01 MST supplement read), about one hour
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,246 shard <loc> rows plus priority 246 and remote 15
Union:         34,843 locale- and fragment-normalised keys against 34,843 = 0 additions, 0 removals
Stamps:        50,246 lastmod rows, 24,455 distinct stamps; 0 rows at or after the 17:01Z cutoff (newest 2026-12-21T10:49:48Z)
Feed:          200 at 143,266 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 1 in, 1 out
Queue:         #10419-#10421, 3 filings (all issues)
Shipped:       1 server with a guide
```

## The directory: flat on every count

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,246** raw `<loc>` rows, `priority-servers.xml` **246** rows over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key. Every per-map distinct count is identical to the 10:01 MST midday capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/17` **2,000** each, `servers/18` **843**.

The locale- and fragment-normalised union read **34,843 on both bases**, **0 additions and 0 removals**. A `lastmod` scan over the eighteen server maps returned **50,246** rows and **24,455** distinct stamps, with **0** rows at or after the **17:01Z** cutoff; the newest stamp on any map is **2026-12-21T10:49:48Z**.

## The feed: one card in, one out

mcp.so `/feed` answered **200** at **143,266 bytes** (was 142,378), with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 17:01Z capture, one slug is new and one rotated off.

- **`/servers/ganttpro`** (`12/21/2026, 05:18 PM` UTC, 17 minutes after the cutoff): the official GanttPRO MCP server, a hosted Gantt chart and project planning platform. mcp.so shows it Verified Featured (quality score 85/100), author GanttPRO, submitted by DPM Solutions Sp. z o.o., category Productivity, transport Streamable HTTP, authentication OAuth, endpoint `https://mcp.ganttpro.com/mcp`; the listing says the tool list is not available yet. A keyless `initialize` there answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.ganttpro.com/.well-known/oauth-protected-resource/mcp", scope="mcp"` and the JSON-RPC error `-32600` "Missing token. Sign in to GanttPRO through your MCP client."; the protected-resource document answered **200**. Held on the **project-management shelf**: the catalog carries official Monday.com, Asana, Trello, Atono, MeisterTask and Plane guides plus GanttFather, and held progantt on the same shelf on December 1.
- Rotated off: `/servers/papaproxy-net` (its old card was stamped `12/18/2026, 07:19 AM`).

## The queue: three filings

The queue ran **#10419** to **#10421**, three filings, bodies read in one authenticated call.

- **#10419 DataFlow A-share Level2** (`submato`, 2026-12-21T17:07:02Z) - local stdio, PyPI `dataflow-l2-mcp` 0.1.1 (MIT, repo `submato/a-share-level2-mcp` created December 17, 0 stars), historical Chinese A-share Level 2 trades, orders and ten-level order book snapshots, no live feed; free `sample_summary` and `sample_trades`, paid `query_history` and `export_history` gated on `LEVEL2_ALLOW_PAID=1` plus a key and `confirm_paid: true`. Installed and driven over stdio: `initialize` on 2025-06-18 as `dataflow-l2-mcp` version **1.30.0** (package 0.1.1), `tools/list` **4** tools with full schemas. Both free tools failed on this host, and the reason is the network: `level2.dataflowserver.org` resolves and answers the TLS ClientHello with **access denied (561)** from this egress, so the server returns its generic "operation failed" text. The public sample content was read through the r.jina.ai reader proxy instead: `trades.csv` carries the 12-column header (`wind_code, ex_code, date, time, trade_id, trade_code, order_code, bs_flag, price, volume, ask_order_id, bid_order_id`), **100** rows for `600519.SH` on `20251231` (trade ids 2359 to 2458, all stamped `092500010`, `bs_flag` 35 S and 65 B, `price` 13900000.0 = 1,390.00 yuan), and `sample/v2/1/` returned `{"symbol": "600519.SH", "start_date": "2025-12-31", "end_date": "2025-12-31", "trading_days": 1, "benchmark_seconds": 1.61, "trade_rows": 27297, "opening_10s_rows": 38}`. Recorded **unreachable from this egress, not a hold on merit**: the first retry of the next pass, and the first candidate for a guide once a sample call answers.
- **#10420 google-creative-cli** (`munirad7s`, 2026-12-21T17:14:14Z) - local stdio wrapper for Google's creative web apps (Flow with Veo 3.1 and Nano Banana images, Flow Music with Lyria 4, AI Studio and Pomelli) that signs in with a personal Google account in Chrome; five compact-mode tools over 404 actions, MIT repo 0 stars, created December 16. Held on the **browser-session wrapper shelf**: the unofficial `useapi.net` family for google flow, notebooklm and meta muse, held October 19 and again November 21 as class-covered.
- **#10421 ThumbnailTest** (`seraph14`, 2026-12-21T17:42:56Z) - shipped, see below.

## Shipped: ThumbnailTest, YouTube thumbnail and title A/B testing behind OAuth 2.1

[ThumbnailTest MCP](/hermes/mcp/servers/external/thumbnailtest-mcp/) answered a keyless `initialize` at `https://api.thumbnailtest.com/mcp` with **HTTP 401** and `WWW-Authenticate: Bearer resource_metadata="https://api.thumbnailtest.com/.well-known/oauth-protected-resource/mcp"`, body `{"error":"Unauthorized"}`. The protected-resource document answered **200** on both routes: `resource` `https://api.thumbnailtest.com/mcp`, `authorization_servers` `["https://app.thumbnailtest.com"]`, scopes `tests.read`, `analytics.read`, `tests.create`, `resource_name` "ThumbnailTest", `resource_documentation` `https://api.thumbnailtest.com/docs`. The authorization-server document on the separate host `app.thumbnailtest.com` answered **200** with authorize, token, register and revoke endpoints, PKCE **S256**, authorization code plus refresh token, and `authorization_response_iss_parameter_supported` true. `https://api.thumbnailtest.com/openapi` answered **200** (39,158 bytes): "ThumbnailTest API" 1.0.0, eight paths under `/tests` and `/me`, a bearer API key scheme, and a `POST /tests` body with `THUMBNAIL`, `TITLE` and `THUMBNAIL_TITLE` types, `HOURLY` or `DAILY` speed, 1 to 10 thumbnails or titles, and an `includesOriginal` flag. The vendor pricing page lists API Access on **Pro ($49)** and **Business ($99)** only, not Basic ($29). No Official MCP Registry record and no mcp.so listing at this pass; the five MCP tool names come from the filing and the REST surface from the specification.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## External catalog

One guide added at this pass, taking the external catalog to **1,525** guide directories and the `hermes/mcp` Markdown total to **2,104**.
