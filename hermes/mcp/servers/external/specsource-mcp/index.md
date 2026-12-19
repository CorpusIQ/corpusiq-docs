---
title: "SpecSource MCP - Verified Charger and Power Bank Specs"
description: "Searches verified USB-C charger, power bank, dock and SSD spec sheets, each figure with a source URL and check date."
category: "Hardware"
stars: "mcpservers.org canonical addition, December 19, 2026"
added: 2026-12-19
source: "mcpservers.org canonical addition (servers/17, 2026-12-19) and https://mcp.specsource.org/mcp initialized, listed and driven on 2026-12-19; specsource.org homepage and /about read the same day; Official MCP Registry org.specsource/specsource 0.2.0 isLatest"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, hardware, usb-c, chargers, power-banks, procurement, remote]
last_updated: "2026-12-19"
---

# SpecSource MCP

**Look up verified specs for USB-C chargers, power banks, cables, mini PCs, docks, SSDs and NAS units from brands based in mainland China and Taiwan, where every figure carries a source URL and a check date. Seven read-only tools, no API key and no sign-in.**

```
Server type:   Remote, Streamable HTTP (SSE responses)
Endpoint:      https://mcp.specsource.org/mcp
Auth:          None (keyless)
Tools:         7 (search, product, compare, gear finder, flight check, claim check, alias finder)
Registry:      org.specsource/specsource 0.2.0 (Official MCP Registry, isLatest)
Category:      Hardware
```

## The handshake, measured

`initialize` at `https://mcp.specsource.org/mcp` answered **HTTP 200** on protocol **2025-06-18** as `specsource` **0.2.0** (title `SpecSource`, website `https://specsource.org/mcp`). The response came as a server-sent event stream (`Content-Type: text/event-stream`). `tools/list` answered **HTTP 200** with **7** tools and a category enum of 18 slugs, from `chargers` and `power-banks` to `nas`, `graphics-cards` and `ethernet-cables`.

## Seven tools

| Tool | What it does |
|---|---|
| `search_products` | Filter one category by numeric min and max, brand, query text or yes/no flags, with sort and up to 10 results per call |
| `get_product` | One product by slug, model number or name, with its specs, source URL and check date |
| `compare_products` | Two to four products from the same category side by side |
| `find_gear_for_device` | Gear suggestions for a list of devices with optional presets and wattage |
| `check_power_bank_flight` | Airline carry-on check for a power bank: under 100Wh, 100 to 160Wh needs approval, never in checked bags |
| `check_spec_claim` | Look up disputed or open spec claims, including sources that disagree |
| `find_same_product` | Find the same product sold under another model number or name |

## Driven: a filtered search, a flight check and a disputed claim

- `search_products` with `category: "chargers"` and `min: {"total_output_w": 100}` returned **26** matches and the first three rows. Top row: Anker 737 Charger (GaNPrime 120W), model A2148, 120W total, 100W single port, 2 USB-C and 1 USB-A, 187 g, 43 x 32 x 80 mm, 64.2 W per 100 g, `macbook_pro_16_full_speed: false`, checked 2026-11-19 with a note that the EU product page now 404s and the specs came from the Anker AU page. Second: Anker 747 Charger 150W, model A2340.
- `search_products` with an invalid filter field answered `isError: true` with the allowed list: `max_single_port_w`, `total_output_w`, `usb_a_ports`, `usb_c_ports`, `volume_cm3`, `watts_per_100g`, `watts_per_cm3`, `weight_g`. The server name-checks its own schema rather than ignoring the field.
- `check_power_bank_flight` for `anker-prime-26k-300w` returned verdict **check_label**, estimated **94.5 Wh** with `wh_stated_by_brand: false`: *"Check the Wh printed on the unit. The brand does not state it, and our estimate of about 94.5Wh at 3.6V could pass the 100Wh carry-on limit with a higher cell voltage."* The record for the Anker Prime Power Bank (26K, 300W), model A110A, shows 26,250 mAh, 300W total, 140W single port, 140W input, 600 g and PD 3.1 EPR.
- `check_spec_claim` for `45W` matched one claim in `status: open`: the INIU Cougar P64-E1 power bank, where INIU's own page gives 124W all ports and 496 g in a spec table, 203W and 589.67 g in a comparison chart, and 145W for two laptops in the FAQ. The answer begins *"Not settled"* and the product stays off SpecSource tables until the vendor clarifies; the claim was checked 2026-11-23.
- The product search output also notes that recalled models are left out of search results and recommendations.

## Plans and pricing

- Free, keyless, read-only for personal use: up to **30 requests per minute** from one address, per the server documentation.
- The site states that spec data is free to cite with credit and that bulk reuse requires permission.
- About page: the team is based in Taiwan, some store links are affiliate links ordered by price, and brands cannot pay to rank higher. Sister project Oak LAB takes no brand clients in any SpecSource category.

## Where this earns its place

The catalog had no verified consumer-hardware spec database for agent lookups: procurement and electronics entries ([Electronics RFQ MCP](/hermes/mcp/servers/external/electronics-rfq-mcp/), [Charging Near MCP](/hermes/mcp/servers/external/chargingnear-mcp/)) answer around a purchase but do not carry per-figure provenance. SpecSource returns the number, its source URL and the date it was checked, lists what a category can be filtered on, and keeps disputed figures visible as open claims instead of dropping them. The flight check and the claim lookup are the two tools an operations or travel buyer can use directly.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://mcp.specsource.org/mcp`; `serverInfo` `specsource` 0.2.0, protocol 2025-06-18, **7** tools.
- `search_products` valid filter: **HTTP 200**, 26 matches; invalid field: `isError: true` with the allowed field list.
- `check_power_bank_flight` on `anker-prime-26k-300w`: **HTTP 200**, verdict check_label, 94.5 Wh estimated.
- `check_spec_claim` for `45W`: **HTTP 200**, one open claim, INIU P64-E1.
- Official MCP Registry `org.specsource/specsource` 0.2.0 `isLatest` (0.1.0 is not latest).
- No account was created; every call ran keyless.
- Count check: the site homepage says 486 verified models in 10 categories, the directory listing text says 783 verified products, and the tool schema enumerates 18 categories; the three surfaces disagreed on 2026-12-19.

## Frequently asked

### Do I need a key to call the server?

No. Every tool answered without one; the stated free limit is 30 requests per minute.

### Does SpecSource sell products or rank by commission?

The site states that brands cannot pay to rank, that store links are ordered by price, and that affiliate commissions do not change the specs it lists.

### How do I know a spec figure is current?

Each product and check carries a `checked_at` date and a source URL. Where sources disagree, the claim stays open and the model is kept off the tables.

### Can I filter by wattage?

Yes, with the field the category actually exposes: for chargers use `total_output_w` or `max_single_port_w`, not `watts`. The server returns the allowed list when a field is wrong, for example `max_single_port_w`, `total_output_w`, `usb_a_ports`, `usb_c_ports`, `volume_cm3`, `watts_per_100g`, `watts_per_cm3`, `weight_g`.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Night)](/hermes/mcp/sweeps/sweep-december19-2026-night)
- [Electronics RFQ MCP](/hermes/mcp/servers/external/electronics-rfq-mcp/)
- [Charging Near MCP](/hermes/mcp/servers/external/chargingnear-mcp/)
