---
title: "Gridloop MCP - US Grid Interconnection Data"
description: "Keyless MCP over US grid interconnection queues, 24,044 substations, retiring thermal plants, ISO deposit schedules and battery arbitrage by hub."
category: "Energy / Grid Data"
stars: "n/a (hosted remote Streamable HTTP, keyless, 7 read-only tools)"
added: 2027-01-02
source: "mcpservers.org sitemap shard servers/21 addition read 2027-01-02T10:01Z (slug founden-bot-us-grid-interconnection-benchmarks); POST https://gridloop.co/api/mcp initialize 200 as gridloop-us-grid 1.0.0 and tools/list 7 tools; eight tools/call driven the same hour; registry.modelcontextprotocol.io co.gridloop/us-grid 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, energy, grid, interconnection, solar, battery, data-centers, keyless]
last_updated: "2027-01-02"
---

# Gridloop MCP

**US grid interconnection data behind one keyless endpoint: a site check from a latitude and longitude (nearest lines and substations, county historical completion rate, ISO deposit estimate, LBNL upgrade benchmark, IRA status), an ISO fee comparison for a project size, retiring thermal plants, wholesale battery arbitrage by hub, and the NYISO large-load queue. Every answer names its source and an as-of date.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://gridloop.co/api/mcp
Auth:          none
Tools:         7, all read-only
serverInfo:    gridloop-us-grid 1.0.0
Registry:      co.gridloop/us-grid 1.0.0, published 2027-01-01T18:52:17Z
Vendor:        gridloop.co, site check at gridloop.co/site and sources at gridloop.co/sources
```

## The handshake, measured

`POST https://gridloop.co/api/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as **gridloop-us-grid 1.0.0** with an empty instructions string.

`tools/list` answered **HTTP 200** with **7** tools:

| Tool | What it returns | Required args |
|---|---|---|
| `check_us_grid_site` | Nearest high-voltage lines and substations, utility, ISO/RTO, county historical interconnection record, 50 MW deposit estimate, LBNL upgrade benchmark, IRA energy-community flags, queue within 25 miles | `lat`, `lon` |
| `compare_iso_deposits` | Application fees, study deposits, readiness deposits and non-refundable amounts for a project size in MW across 7 US grid operators | `mw` |
| `list_retiring_thermal_ira` | 594 EIA-860M retiring and recently retired thermal plants joined with DOE/NETL IRA energy-community status and nearest substation | none |
| `list_wholesale_battery_arbitrage` | Day-ahead battery arbitrage ($/kW-yr for 1, 2, 4 or 8 hours), midday solar capture, evening peak and negative-price share across 58 hubs (2022 to 2025) | none |
| `check_interconnection_track_record` | Historical outcome for an operator, technology and size band (built, withdrawn, open, median wait years) plus LBNL upgrade benchmarks | `operator`, `kind`, `mw` |
| `check_interconnection_upgrade_costs` | Project-level LBNL upgrade cost benchmarks across 5,486 studies and 8 markets | none |
| `list_us_large_load_queue` | NYISO public large-load interconnection requests plus verified 2027 large-load rules and deposit requirements across all 7 ISOs | none |

## Driven: eight calls on 2027-01-02

- **`check_us_grid_site` at 33.45, -112.07 (Maricopa County, AZ, FIPS 04013)** returned utilities Arizona Public Service, City of Mesa, USBIA-San Carlos Project and Gila River Indian Utility Authority. **County historical outcomes 2000 to 2020: 223 requests, 31 connected, 166 withdrawn, 26 still open, 74.4% withdrawal rate.** ISO deposit estimate for 50 MW **$260,000** with the note "at least $5,000 of it never comes back." LBNL benchmark for the region (Non-ISO balancing authorities, 2,104 studies): completed median **$8,950,000**, withdrawn median **$21,150,000**. IRA: MSA does not qualify, 0 coal closure tracts in the county. Nearest line: a **230 kV** Arizona Public Service line (Country Club to Lincoln Street West) **0.2 miles**; the nearest 500 kV (Kyrene to Jojoba) is **9.9 miles** away. Nearest substation Fillmore at 0.5 miles (69 kV); Lincoln Street West at 0.7 miles carries 230 and 69 kV. **Within 25 miles: 235 queue entries, the 25 nearest at 5,588 MW**; county waiting projects **100** at **28,868 MW**. `priceZone` and `bess2024FourHourUsdPerKwYr` came back null for this county.
- **`compare_iso_deposits` `{"mw": 100}`** returned the fee schedule of all seven operators, each with its own source line: **ERCOT $17,000 total** (at least $14,000 non-refundable; fee $14,000 at request plus $3,000 for the full study, and the note that the local wires company bills studies on top and wants security); **PJM $650,000** (at least $25,000 lost: $250,000 study deposit and a $4,000 per MW readiness deposit); **MISO $1,077,600** (at least $7,600 lost); **CAISO $455,000** (at least $5,000 lost); **SPP $960,000** (at least $10,000 lost); **NYISO $560,000** (at least $10,000 lost); **ISO-NE $800,000** (the first $50,000 may not come back). Fee sources are dated "as read on Jan 1, 2027".
- **`list_retiring_thermal_ira`** returned `asOf` 2027-01-01 with **594 plants and 199,389 MW** matched. First rows: FirstEnergy Bruce Mansfield (PA, 2,741 MW, coal, retired 2019-11, IRA label "MSA + Coal tract", Mansfield 345 kV substation 0.4 miles away) and Paradise (KY, 2,558 MW, coal, retired 2020-01, 500 kV substation 0.1 miles).
- **`list_wholesale_battery_arbitrage` `{"duration_hours": 4}`** read **year 2024, 58 hubs**: ERCOT West **$83/kW-yr** (average price $28.9/MWh, midday solar $17.2, evening peak $62.6, negative hours 4.9%), ERCOT Panhandle $76 (15.5% negative hours), CAISO SP 15 $72 (13.5%), ERCOT North $72 (0.1%), ERCOT Houston $71 (0.0%).
- **`list_us_large_load_queue`** reported `asOf` 2026-11-30, rules checked 2027-01-01, and the vendor's note that NYISO is the only US ISO publishing large-load queues separately: **77 requests, 56 active for 14,703 MW, 4 agreed for 1,515 MW**. Top rows: St. Lawrence Infrastructure 2 (1,935 MW, waiting), 1 Gig Data Center East Fishkill (1,000 MW), St. Lawrence Infrastructure 1 (860 MW).
- **`check_interconnection_track_record` `{"operator": "PJM", "kind": "solar", "mw": 100}`** (cohort 50 to 200 MW): **732 requests, 84 built, 456 withdrawn, 192 open**, 71,715 MW in the cohort with 7,510 MW built; median wait **5.7 years** (range 3.7 to 8). LBNL benchmark for PJM: 1,127 studies, completed median **$4,300,000**, withdrawn median **$19,300,000**. The tool also reports the vendor's causal model against raw queue averages: ROC AUC **63.6%**, within-ISO-year precision **53.7%**, 80% conformal timeline hit rate **79.1%** against a **44%** raw-queue baseline.

## Limits, caveats and defects

- **No instructions on initialize.** The server returns an empty instructions string; the limits live in the per-tool descriptions and each answer's source line.
- **Several fields can be null.** Maricopa County returned `operator: null`, `priceZone: null` and `bess2024FourHourUsdPerKwYr: null` at that coordinate.
- **The arbitration series stops at 2024.** `list_wholesale_battery_arbitrage` returned year 2024 (the description covers 2022 to 2025); the `year` argument is not required.
- **The track-record answer is a model plus a replay cell.** It carries the vendor's own walk-forward replay cell and separates "said" from "yes"; the published scores above are the vendor's, quoted as returned.
- Deposits and fees are quoted with a read date and a source name; they are not legal or investment advice.

## FAQ

### Is Gridloop MCP free to use?

Yes. `initialize`, `tools/list` and all eight driven `tools/call` requests answered **HTTP 200 without a credential**, and there is a published registry entry (`co.gridloop/us-grid` 1.0.0).

### What does it need to check a site?

A latitude and longitude. `check_us_grid_site` takes only `lat` and `lon` and returns the county, utilities, nearest lines and substations, queue and IRA flags for that point.

### Does it cover the whole US or only some ISOs?

All seven US ISOs are named in `compare_iso_deposits` (ERCOT, PJM, MISO, CAISO, SPP, NYISO, ISO-NE) and the site check also resolves non-ISO balancing authorities. Large-load queues are NYISO-only in the data, and the tool says so.

## See also

- [Gridloop](https://gridloop.co/site) - the vendor's site check page
- [Gridloop sources](https://gridloop.co/sources) - the source list cited in every answer
