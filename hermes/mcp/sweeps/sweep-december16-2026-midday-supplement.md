---
title: "MCP Server Discovery - December 16, 2026 (Midday Supplement)"
description: "Midday supplement: a flat directory, two new feed cards both held, one queue filing, and the catalog's first air waybill guide driven keyless."
category: "Research"
added: 2026-12-16
source: "mcpservers.org /sitemap.xml index read 2026-12-16 at 11:01 MST naming twenty-one maps; its nineteen server-bearing maps read the same minute and diffed against the 32,881-key capture written 2026-12-16 at 10:02 MST; mcp.so /feed read at 11:01 MST at 158,425 bytes; chatmcp/mcpso issue #10010 read with its body in one authenticated call; https://airwaybilltracker.com/mcp initialized and driven keylessly on 2026-12-16"
tags: [mcp, discovery, sweep, midday-supplement, air-cargo, logistics, keyless]
last_updated: "2026-12-16"
---

# MCP Server Discovery - December 16, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 midday sweep closed its capture. A supplement owns only the delta since the pass before it. The directory came back flat to the key, the feed turned over two cards, both held, and the single queue filing carried a keyless air waybill lookup driven to a guide.**

```
Window:        2026-12-16T17:02Z (10:00 MST midday capture) to 2026-12-16T18:01Z (11:00 MST supplement), about one hour
Canonical:     21 maps named, 19 server-bearing all 200; 48,229 raw <loc> (shards 47,971 + priority 243 + remote 15; 48,214 under /servers/)
Key set:       32,881 locale- and fragment-normalised keys on both bases = 0 additions, 0 removals
Stamps:        0 lastmod rows at or after the 17:02Z cutoff (newest 2026-12-16T12:18:27Z)
Feed:          200 at 158,425 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 2 in, 2 out
Queue:         #10010, 1 filing, body read in one authenticated call
Shipped:       1 server with a guide
```

## The directory: flat on every count

`/sitemap.xml` named **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. Every per-map count is identical to the 10:02 MST midday capture: **47,971** raw `<loc>` across the seventeen shards, **243** in the priority map and **15** in the remote map, **48,229** total with **48,214** under `/servers/` (the remote map's 15 rows are not server paths). The locale- and fragment-normalised key set read **32,881 on both bases**, **0 additions and 0 removals**. A `lastmod` scan returned **0** rows at or after the **17:02Z** cutoff; the newest stamp is **2026-12-16T12:18:27Z**.

## The feed: two new cards, twin brands, both held

mcp.so `/feed` answered **200** at **158,425 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 10:02 MST capture, **2** slugs are new and **2** rotated off: `/servers/openclips-mcp-server` and `/agents/seedance-3-0` left the page. The two arrivals are **Labour Hire Solutions** (`/servers/labour-hire-solutions`, `12/16/2026, 05:39 PM` UTC) and **Multi Trades Recruitment** (`/servers/multi-trades-recruitment`, `05:33 PM`).

They answer one nine-tool UK staffing-agency template on two brands: `initialize` answered **200** keylessly with a session id on both, as **1.0.5**, and `tools/list` returned the same nine tools (`find_staffing_agency`, `request_workers`, `find_available_workers`, `check_trade_coverage`, `notify_me_when_available`, `about_company`, `search`, `fetch`, `search_jobs`). Read-only calls answered from one shared candidate count (**5,083** people on the database, **323** registered in the last 90 days), the same Bolton office address (Eagley House, Deakins Business Park, Egerton) and one template; the companies differ (Labour Hire Solutions Ltd, company no. 11909331; Multi Trades Recruitment Ltd, company no. 08102215). `request_workers` and `notify_me_when_available` send a lead to the agency's consultants. Both are held on the **recruiting shelf** as a twin-brand lead-capture fleet.

## The queue: one filing

The queue ran **#10010**: one filing, body read in one authenticated call.

- **Air Waybill Tracker** (`#10010`, `sharpstuff1`, 2026-12-16T17:34:41Z) - shipped, see below.

## Shipped: Air Waybill Tracker, air cargo waybills without a key

[Air Waybill Tracker MCP](/hermes/mcp/servers/external/airwaybill-tracker-mcp/) answered `initialize` **200** keylessly, stateless, with no session id, as **airwaybilltracker 1.1.0** on protocol **2025-06-18**; `tools/list` returned **4** tools. Driven: `validate_awb` on **176-12345675** returned `check_digit: ok` and **Emirates SkyCargo** (prefix **176**), while **176-12345674** returned `check_digit: bad`; `find_carrier` on `176` and `Emirates` each returned the same one row, and `DHL` returned **6** prefix rows; `track_awb` returned `open_url` `https://airwaybilltracker.com/track/view.html?awb=176-12345675` with `carrier_url: null` keyless, recognised **FedEx** `123456789012` and **UPS** `1Z999AA10123456784` as courier numbers, and returned an in-band error for the DHL **JD0146000038895** form; `awb_to_onerecord` built a `cargo:Waybill` JSON-LD (cargo ontology **3.3.0**) with **LHR-DXB**, **3** pieces, **120.5 kg**, reference **PO-42** and a `DLV` expected event at **2026-12-20T00:00:00Z**. The live `/api/v1/carriers` endpoint returned **176** prefix records over **168** distinct carrier names; the vendor's llms.txt states **164** unique carriers across **176** prefix records.

## Listings

CorpusIQ's own presence was re-measured one hour ago by the midday sweep and is unchanged; it was not re-probed this pass.

## External catalog

One guide added at this pass, taking the external catalog to **1,461** guide directories and the `hermes/mcp` Markdown total to **2,023**.
