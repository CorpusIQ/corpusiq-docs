---
title: "Gaja Map MCP - Korean Places, Addresses and Transit"
description: "Seven keyless tools for South Korean places, road addresses, pharmacies and public transit directions from open data."
category: "Location Data"
stars: "listing via chatmcp/mcpso issue #9956 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #9956 (Gaja Map, December 16, 2026 night sweep); https://api.gajamap.com/mcp initialized and driven keylessly on 2026-12-16 with tools/list and eight tools/call requests"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, korea, location-data, transit, keyless]
last_updated: "2026-12-16"
---

# Gaja Map MCP

**A question about Korea has three parts a general map tool gets wrong at once: the road address, the registered place, and the direction between two points. Gaja Map answers all three from open Korean data, with a geocoder that reads road and lot addresses, a place lookup that knows a pharmacy's opening hours and a shop's licence status, and a transit planner built on the national timetable.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.gajamap.com/mcp
Auth:          none at the endpoint (the listing states a daily anonymous limit with
               optional free bearer keys at gajamap.com/developers)
Tools:         7 keyless (search_places, get_place, nearby, directions, geocode,
               reverse_geocode, map_link)
Protocol:      2025-06-18 at initialize
Server:        gajamap 0.1.0 (title Gaja Map)
Category:      Location Data
```

## The handshake, measured

`initialize` answered **200** keylessly, stateless, with no session id, as **gajamap 0.1.0** on protocol **2025-06-18**. `tools/list` returned **7** tools with JSON schemas. The instructions name the four data beds the answers come from: the national business registry, the HIRA clinics and pharmacies register, OpenStreetMap, and the KTDB national transit timetable.

## Seven tools, all keyless

| Tool | What it answers |
|---|---|
| `search_places` | Places, businesses and landmarks by name or kind, optionally near a point or a named place |
| `get_place` | Everything known about one place: addresses, phone, licence, building details |
| `nearby` | What is around a point or a named place, nearest first |
| `directions` | A route by public transit, walking or driving |
| `geocode` | A Korean road address, lot address or place name to coordinates and full address |
| `reverse_geocode` | The address, nearest place and nearest station at a point |
| `map_link` | A gajamap.com share URL for a place, a pin or a route, with an OSM fallback |

## What it returned, driven

**Road address geocode.** `geocode` on `서울특별시 중구 세종대로 110` returned one result, `exact: true`: building **서울특별시청**, latitude **37.566488**, longitude **126.978075**, postcode **04524**, English road line **110, Sejong-daero, Jung-gu, Seoul**, and **14** registered places at the address.

**Places near a landmark.** `search_places` for `카페` near `서울시청` returned **5** results; the closest was **아이레커피** at **26 m**, address `서울특별시 중구 서소문로11길 19`. `get_place` on its id **2722598** returned the licence as **카페**, licensed **2020-04-07**, status **영업**, status date **2025-08-12**, unit **12호**, zip **04516**, building kind **업무시설**, and the English road line **19, Seosomun-ro 11-gil, Jung-gu, Seoul**.

**Pharmacies with hours.** `nearby` on `서울시청` with category `약국` returned **3** places inside a **500 m** radius: **5층사랑약국** at **83 m** with hours `Mo-Fr 08:30-18:30` and `open_now: false`, **한일약국** at **100 m** and **13층약국** at **172 m**, all sourced **HIRA**.

**Transit route.** `directions` from `서울시청` to `롯데월드타워` on `transit` returned a first option of **41 minutes**, departing **19:07** and arriving **19:48** on **2026-12-16**, on **서울2호선 시청역→잠실역**, **15** stops, **0** transfers and **742 m** of walking; the next option was **40 minutes**.

**Reverse geocode.** `reverse_geocode` at **37.4979, 127.0276** returned **서울특별시 서초구 서초동**; the nearest address was **34 m** away at `5, Seocho-daero 78-gil, Seocho-gu, Seoul` (road `서울특별시 서초구 서초대로78길 5`, lot `서울특별시 서초구 서초동 1319-5`), the nearest place **하나은행** at **34 m**, and the nearest station **강남역** at **37 m**.

**Share link.** `map_link` at **37.5663, 126.9779** labelled `서울시청` returned a gajamap.com pin URL and an OpenStreetMap fallback URL.

## Limits, measured

- **A named place resolves to a registered place, not necessarily the tourist landmark.** `near` set to `서울시청` resolved to **서울시청 직장어린이집** at **37.563761, 126.972572** (place id **3351685**), the nearest registry match for that string, rather than the City Hall building the address geocode returned. Coordinates or the full road address resolve the intended building.
- **Required arguments are enforced in-band.** `nearby` called without `near` returned `isError: true` with `near is required: 'lat,lng' or a place name`.
- **Transit times are a timetable, not live arrivals.** The directions response states scheduled times from the national timetable for a typical weekday (KTDB, base year 2025), that weekend, holiday and late-night service can differ, and that there are no live arrivals and no fares yet.
- **Address coordinates are the mean of the places at the address.** The geocode response says so in its own notes, so a large building returns a point near the building rather than its entrance. `reverse_geocode` is approximate from the nearest registered place; the official road-name address data is not connected yet.
- **Business registry rows can lag.** The notes state 상가정보 entries can be out of date by a few months and that a place may have closed or moved; `hours: null` means the hours are unknown, not that the place is closed.
- **Sources are attached to each response.** The returned source lines named 소상공인시장진흥공단 상가(상권)정보 2026-09, 건강보험심사평가원 전국 병의원 및 약국 현황 2026-09 (KOGL type 1), OpenStreetMap contributors (ODbL) extract of 2026-12-09, and the road-name building database 2026-11.
- **South Korea only.** Every tool and example is scoped to Korean addresses, places and transit.

## Where this earns its place

The catalog already carried Korean business-verification guides - [Korea Business Verify](/hermes/mcp/servers/external/korea-business-verify) and [Korea Ground-Truth](/hermes/mcp/servers/external/korea-groundtruth-mcp/) - and nothing that answered a places, hours or directions question. Gaja Map is the first guide covering South Korean road addresses, pharmacy and clinic lookups, and public transit routing from open data. It sits at **★★★★☆** on the Location Data shelf beside [Thereabouts](/hermes/mcp/servers/external/thereabouts-mcp/) and [PlaceRoot](/hermes/mcp/servers/external/placeroot-mcp/).

## Frequently asked

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all eight tool calls in this pass answered **200** with no credential, no account and no OAuth. The listing states a daily limit for anonymous use and offers free bearer keys for more.

### Which addresses does `geocode` accept?

Road addresses (`서울특별시 중구 세종대로 110`), lot addresses and place names, and it returns both the Korean road line and an English translation with postcode and coordinates.

### Can it tell me when bins, buses or trains run?

Only the transit planner is schedule-based: `directions` returns subway, bus, train, intercity coach, ferry and domestic-flight legs with departure and arrival times from the national timetable. It states there are no live arrivals and no fares yet.

### Does it write anything?

No. All seven tools are read-only lookup tools.

### How do I connect it?

```json
{
  "mcpServers": {
    "gajamap": {
      "url": "https://api.gajamap.com/mcp"
    }
  }
}
```

No header, key or OAuth step is required.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Korea Ground-Truth MCP - Official Korean Data for Agents](/hermes/mcp/servers/external/korea-groundtruth-mcp/)
- [MCP Server Discovery - December 16, 2026 (Night)](/hermes/mcp/sweeps/sweep-december16-2026-night)
