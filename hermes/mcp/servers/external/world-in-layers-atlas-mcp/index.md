---
title: "World in Layers Atlas MCP - Any Place, Forty Layers"
description: "Forty environmental layers at any place and time, keyless, with a citation per value and a stale flag when a source runs late."
category: "Business Operations"
stars: "n/a (hosted endpoint, keyless to 300 units a day)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9413 filed 2026-12-10T09:04:44Z; POST initialize, tools/list, atlas_status, atlas_list_layers, atlas_find_place and atlas_get_point_values on https://worldinlayers.com/mcp read 2026-12-10 between 10:07Z and 10:14Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, geospatial, weather, air-quality, hazard, citations, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# World in Layers Atlas MCP

**A site question is usually an environment question wearing a business shirt: will this location flood, what does the air read like, how hot does the loading dock get in December.** This server answers at coordinates, with forty layers behind one schema, a citation on every value and a status call that says which of fifteen upstream sources is running late.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://worldinlayers.com/mcp
Auth:          none at the keyless level (300 units a day per client); optional Bearer key for members
Tools:         10
Protocol:      2025-03-26
Server:        World in Layers Atlas, release r1796803700167138000-1-f9632503429d
Metering:      units per call, restated in every response
Operator:      worldinlayers.com (MIT server, public-domain and CC BY 4.0 sources)
```

## The handshake, measured

`initialize` with no credential answered **200** as **World in Layers Atlas** on protocol **2025-03-26**, and `tools/list` returned **10** tools covering place resolution, layer discovery, point values, time series, events, Japan hazard zones and map links. Every response carries a `usage` block, so the meter is visible before a budget is spent: the place call reported **1** unit against **300** a day, and a two-point value call reported **2**.

| Tool | What it does |
|---|---|
| `atlas_find_place` | Resolves a name, postcode or country to coordinates and a stable `place_id`, returning namesakes as candidates |
| `atlas_list_layers` | Every layer by group, with units and data kind (forecast, analysis, reanalysis, observation, climatology, model) |
| `atlas_layer_coverage` | Which times one layer can answer: the current snapshot, the archive range and the provider cadence |
| `atlas_get_point_values` | One to eight layers at one to ten places at one time |
| `atlas_get_time_series` | The same layers across the current snapshot's frames, or the archive |
| `atlas_find_events` | Earthquakes from USGS, active fires from NASA FIRMS and volcanoes from NOAA |
| `atlas_status` | Freshness of every live source, with run time, retrieval time, valid-to and status |
| `atlas_japan_hazards` | Official MLIT hazard zones for Japan, plus population, land price and vacancy |
| `atlas_get_magnetic_field` | The geomagnetic model at a place and date |
| `atlas_map_link` | A shareable map link for a stack of one to six layers |

The layer list is where the surface becomes apparent: **40** identifiers across air quality (`pm25`, `pm10`, `no2`, `o3`, `co`, `aerosol`, `dust`), weather (`temperature`, `humidity`, `feels_like`, `dew_point`, `wet_bulb`, `wind`, `gusts`, `pressure`, `precipitation`, `clouds`, `cape`, `snow_depth`, `soil_moisture`, `solar`, `uv`), ocean (`sst`, `sst_normal`, `sst_anomaly`, `waves`), hazards (`fires`, `earthquakes`, `volcanoes`, `japan_flood_max`, `japan_flood_planned`, `japan_tsunami`), climate normals and Sentinel-2 indices.

## Four calls driven

**Which upstream is late, at 10:07:29Z.** `atlas_status` returned **15** sources with their run times. **Weather** (NOAA GFS) was `ready` on a **2026-12-10T00:00:00Z** run retrieved at **07:37:57Z**, **fires** (NASA FIRMS NOAA-20 VIIRS) `ready` retrieved at **09:47:15Z**, **earthquakes** (USGS) `ready` on a **10:05:42Z** run, and **air** (FMI SILAM global air-quality forecast) was `stale`, last run **2026-12-07T00:00:00Z**. That flag is the difference between a dashboard and a data product: the air layer still answers, and the response says the answer is three days old.

**A place, resolved with its namesakes.** `atlas_find_place` on **Scottsdale** in **US** returned `geonames:5313457` as an exact match at **33.5092, -111.899** with a population of **236,839**, and surfaced the postcode form `postcode:US:85254` as an alternate candidate rather than silently choosing between them. It cost **1** unit.

**Two places, four layers, one table.** `atlas_get_point_values` on Scottsdale (US) and Marseille (FR) across `temperature`, `humidity`, `pm25` and `wind` returned eight rows at a valid time of **2026-12-10T12:00:00Z**, an offset of **112** minutes off the forecast run:

| Place | Temperature | Humidity | PM2.5 | Wind |
|---|---|---|---|---|
| Scottsdale, US | **13.4 °C** | **31 %** | **6.1 µg/m³** | **5 km/h** |
| Marseille, FR | **13.8 °C** | **64 %** | **2.6 µg/m³** | **34 km/h** |

Every row carries a citation id, and every citation carries the provider, the snapshot version, a retention date and a URL template that reproduces the value: temperature and wind from **NOAA GFS** on snapshot `20261210T073757-71e69328` retained until **2026-12-17**, PM2.5 from **FMI SILAM** on `20261209T115051-331b4bcd` retained until **2026-12-16** and marked `stale: true`, with a note that the air-quality refresh is overdue. The call cost **2** units.

**The map is a byproduct.** The same response returns a link with the four layers stacked and the places pinned, so a report can carry the picture without a plotting step.

## Why this matters for operators

- **The provenance travels with the number.** A cited value with a snapshot version and a retention date can be defended in a review; an uncited one cannot, and most weather APIs return exactly that.
- **Staleness is a first-class field.** A three-day-old air forecast is not a wrong answer when the answer says it is three days old, and an agent can then say so instead of presenting it as live.
- **Two places in one call is the comparison most decisions need.** Site selection, routing, delivery windows and staffing all ask the same shape of question, and the table comes back aligned by layer rather than by request.
- **The meter is per call and stated.** **300** units a day keyless with **1** for a place lookup and **2** for a two-point four-layer read is a budget an agent can schedule against.

## Limits recorded

- **The air layer is stale today.** FMI SILAM's latest run was **2026-12-07** and the note says the refresh is overdue, so any PM2.5 figure read this pass describes three days ago.
- **Arguments are validated strictly, and errors name the key.** A first attempt passed `name` where the schema expects `query` and was refused with *"args: unknown property 'name'"* and a hint pointing at the tool's `inputSchema`, rather than being ignored or coerced. Worth knowing before wiring a client.
- **Keyless caps are per client per day.** **300** units, with a maximum of **5** places per value call at the keyless level against **20** on Pro; `atlas_get_time_series` carries its own limits and was not driven.
- **Retention is short.** Snapshots are retained for about a week, which is long enough to reproduce a call and not long enough to rebuild an old report from the same version; a historical read needs the archive tool.
- **Regional depth is uneven.** Japan has five official MLIT layers including flood and tsunami zones, while other countries carry the global weather, ocean and hazard layers only. Do not read the Japan branch as a template for local coverage elsewhere.
- **`atlas_get_time_series`, `atlas_find_events`, `atlas_japan_hazards`, `atlas_get_magnetic_field`, `atlas_layer_coverage` and `atlas_map_link` were listed but not driven**, so no output from them is quoted here.
