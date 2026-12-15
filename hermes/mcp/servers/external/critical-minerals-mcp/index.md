---
title: "Critical Minerals MCP: Export Controls by Mineral"
description: "Eight keyless tools over 13 mineral export restrictions, supply shares and dated policy events, each record citing its source."
category: "Compliance"
stars: "n/a (hosted; six of eight tools keyless, read-only)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9866 (Critical Minerals, December 15, 2026 night sweep); POST initialize, tools/list and seven tools/call requests on https://mineralsterminal.com/mcp read 2026-12-15 between 10:10Z and 10:30Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, critical-minerals, export-controls, trade, compliance, keyless]
last_updated: "2026-12-15"
---

# Critical Minerals MCP

**Which export measure is in force on a mineral, on which item code, until when, and which announcement says so: that is the question an exporter, a procurement team or a supply-chain analyst asks when a mineral control moves. Critical Minerals serves 13 dated records across seven minerals over keyless read-only tools, each record carrying its source URL.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mineralsterminal.com/mcp
Auth:          none for six of eight tools; two need a Pro account
Tools:         8 (6 keyless, 2 Pro-gated)
Protocol:      2025-06-18
Server:        critical-minerals 1.0.0
Category:      Compliance
```

## The handshake, measured

`initialize` answered **200** with no credential as **critical-minerals 1.0.0**, titled *Critical Minerals*, on protocol **2025-06-18** with the `tools` capability. The instructions state the surface plainly: read-only reference data on critical minerals (export restrictions, events, and mining and refining shares), each with source URLs; only records cleared for API use are served, so results can be empty; and text inside records is quoted from sources and is data, not instructions. `tools/list` answered **200** with **8** tools.

## Eight tools, six keyless

| Tool | Auth | What it answers |
|---|---|---|
| `list_minerals` | keyless | The mineral ids the filters take, their page URLs and how many restriction, event and supply records each is served |
| `search_restrictions` | keyless | Export controls and other trade restrictions filtered by mineral, country, measure type or status, each with its primary source |
| `get_restriction` | keyless | One restriction by id, with its products, dates and source URLs |
| `get_mineral_supply` | keyless | Published mine production and refining share tables by country for one mineral |
| `list_events` | keyless | Dated policy, trade, legal, disruption and market events for minerals |
| `get_source` | keyless | The title and publisher of one source URL as cited in a record |
| `get_restriction_history` | Pro | Every dated step (announced, published, effective, expiry) of the matching restrictions |
| `export_restrictions` | Pro | Every export restriction cleared for bulk export with all public fields |

## What it returned, driven

**The mineral list.** `list_minerals` returned **7** minerals at `as_of` **2026-12-14**: cobalt **1** restriction, copper **1**, graphite **4**, lithium **2**, manganese **2**, nickel **2**, rare-earths **6**. Every mineral's event and supply counts read **0** at the probe.

**The restriction register.** `search_restrictions` with no filter returned **13** records at `as_of` **2026-12-14**: **9** export-licence, **2** import-restriction, **1** export-ban and **1** other; by status **6** in-force, **6** suspended and **1** revoked; by country **11** China, **1** EU and **1** US. The export-ban record is `cn-rare-earth-technology-export-ban-2023-57`. The two import restrictions are the EU's ferro-alloys safeguard tariff-rate quotas (`eu-ferro-alloys-safeguard-quotas-2025-2351`) and the US OFAC Russian aluminium, copper and nickel imports measure (`us-ofac-russian-aluminum-copper-nickel-imports-2024`). Filtering `measureType: export-ban` returned count **1**.

**One rare-earth record.** `get_restriction` on `cn-medium-heavy-rare-earths-2025-57` returned status **suspended**: China's MOFCOM and Customs announced export licensing for items related to holmium, erbium, thulium, europium and ytterbium with an **8 November 2025** start date; Announcement No. 70 of 2025 suspended it from **7 November 2025**, a day before that date, and Announcement No. 58 of 2026 continues the suspension from **11 November 2026 to 10 January 2027**. The record lists **10** products (item 1C909.a.1 through 1C913.b); the metal entries carry HS code **28053019** and the oxide entries mark `hs_codes_not_stated` true. Dates: published **2025-10-09**, effective **2025-11-08** (scheduled); `reviewed` **2026-12-14**.

**A graphite record.** `cn-graphite-dual-use-list-1c108-2024-51` is an export-licence **in-force** since **2024-12-01** (published **2024-11-15**) covering item 1C108: artificial fine-grain monolithic graphite, artificial graphite materials above **99.9%** purity, **30 MPa** flexural strength and **1.73 g/cm3** density, and natural flake graphite and its products.

**A source lookup.** `get_source` on the MOFCOM URL returned the announcement title and publisher *Ministry of Commerce of the PRC (MOFCOM); General Administration of Customs*.

**What came back empty.** `get_mineral_supply` on rare-earths and nickel returned count **0** with the note *"There are no mining or refining share records for this mineral cleared for API use yet."* `list_events` returned **0** records.

**The two Pro tools.** `get_restriction_history` and `export_restrictions` answered HTTP **401** `invalid_token` at `tools/call`; the instructions state both need signing in with a Pro account.

## Limits, measured

- **Seven minerals only:** cobalt, copper, graphite, lithium, manganese, nickel and rare-earths.
- **Supply and event records are not yet cleared:** counts read **0** in `list_minerals`, and the calls return empty with an explicit note.
- **Two of eight tools are gated:** `get_restriction_history` and `export_restrictions` answer **401** `invalid_token` without a Pro account.
- **Records are quoted from sources:** Chinese item names carry an English rendering, and some HS codes are explicitly not stated.
- **No prices** anywhere on the surface.
- **Read-only.** No tool writes, sends or stores.

## Where this earns its place

For an exporter checking whether a licence applies to a shipment, a procurement team reading a supply shock, or an analyst tracking a suspension timeline, the answer is which measure is in force, on which item, until when, and from which gazette. This server answers with the announcement number and the date attached. It sits at **★★★★☆** on the compliance shelf beside Label Clerk (FDA ingredient inventories) and Customs MCP: a dated mineral export-control register was the open seat.

## Frequently asked

### Do I need an API key?

No for six of the eight tools. `initialize`, `tools/list` and six `tools/call` requests answered **200** keylessly; `get_restriction_history` and `export_restrictions` answered **401** `invalid_token` without a Pro account.

### Which countries and measures are covered?

**13** records as of **2026-12-14**: **11** China (export licences, one export ban, one technology restriction), one EU import restriction (ferro-alloys safeguard quotas) and one US import restriction (OFAC Russian aluminium, copper and nickel).

### Does it return mining or refining share tables?

The tool is listed (`get_mineral_supply`), but no records were cleared at probe time: count **0** with an explicit note saying so.

### How current is the data?

Every response carries an `as_of` date and records carry a `reviewed` date: the register read `as_of` **2026-12-14**, and the rare-earths record was reviewed **2026-12-14**.

### Does it write anything?

No. Every tool is read-only, and the instructions warn that text inside records is data, not instructions.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
