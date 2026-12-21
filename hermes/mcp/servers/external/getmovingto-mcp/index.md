---
title: "GetMovingTO MCP - Toronto Drop-in Recreation and Child Care"
description: "Keyless City of Toronto open data: drop-in swim, skate and fitness sessions, recreation centres, licensed child care and EarlyON centres."
category: "Local Services / Civic Data"
stars: "n/a (hosted vendor server, 7 keyless tools, serverInfo getmovingto-mcp 0.4.0)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10390 read 2026-12-21; https://mcp.getmoving.to/mcp answered keyless initialize 200 on 2025-06-18 as getmovingto-mcp 0.4.0; tools/list returned 7 tools; six tools driven 2026-12-21; docs getmoving.to/connect; Official MCP Registry to.getmoving/getmovingto"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, toronto, recreation, child-care, open-data, keyless]
last_updated: "2026-12-21"
---

# GetMovingTO MCP

**A keyless City of Toronto surface: drop-in swim, skate and fitness sessions by time window and distance, recreation centres, licensed child care and EarlyON centre hours, all from the City's own open data.**

```
Server type:   Remote, Streamable HTTP, read-only
Endpoint:      https://mcp.getmoving.to/mcp
Auth:          None
Tools:         7 (location resolve, classes, centres, child care, EarlyON)
Transport:     Streamable HTTP, stateless (no session id)
Category:      Local Services / Civic Data
Docs:          https://getmoving.to/connect
Registry:      to.getmoving/getmovingto (Official MCP Registry)
```

## The handshake, measured

A keyless `initialize` at `https://mcp.getmoving.to/mcp` answered **HTTP 200** on protocol **2025-06-18** as `getmovingto-mcp` version **0.4.0**, title "GetMovingTO MCP", with no session id. `tools/list` returned **7** tools. The server instructions state that the City runs tens of thousands of drop-in sessions and that many cost nothing, and direct the caller to `free_only: true` whenever the question is about free or no-cost options. Typical flow named by the server: `resolve_location`, then `find_nearby_classes`. No account was created and no key was set.

## Seven tools

| Tool | What it does |
|---|---|
| `resolve_location` | Turn a Toronto address, postal code, intersection or neighbourhood into latitude and longitude, and report how precisely it was pinned down. |
| `find_nearby_classes` | Drop-in recreation classes near a latitude and longitude. `radius_km` default 5 (0.5-25), `when` in tonight / today / tomorrow / weekend / week, `free_only` filter. |
| `search_classes` | Citywide keyword search with no location. Everyday words are mapped to the City's own terms (the tool description names "swimming" to lane swim and "ping pong" to table tennis). |
| `list_locations` | Recreation centres and facilities, a name substring filter and a `free_only` filter for City-designated free centres. |
| `get_centre` | One centre: address, transit, accessibility, free-centre flag and its upcoming drop-in schedule grouped by day. Accepts `location_id` or a name; an ambiguous name returns the match list instead of guessing. |
| `find_child_care` | Licensed child care centres nearest first, with licensed spaces by age group, CWELCC flag, fee-subsidy flag, operator type and a City vacancy link per centre. |
| `find_earlyon` | EarlyON child and family centres nearest first, with the drop-in hours each publishes for the requested day. |

## What the keyless calls returned

Driven on 2026-12-21 with no key:

- `resolve_location` for postal code **M6H 1P2** returned latitude **43.6583283**, longitude **-79.4438418**, formatted address "Toronto, ON M6H 1P2, Canada", precision `address`, `resolved: true`.
- `search_classes` for **swim**, `when: week`, `free_only: true` returned **25** classes (truncated), every one in the `Swim - Drop-In` section and every one marked `free: true`. The first was **Lane Swim** at Dennis R. Timbrell Resource Centre, 12:15 to 14:15, dates **2026-12-21** and **2026-12-23**, age from 7, "Fully Accessible", `free_reason: free_centre`. Another was Leisure Swim: Preschool at Agincourt Community Recreation Centre with `free_reason: free_citywide`.
- `find_nearby_classes` at the M6H 1P2 coordinates, **3 km**, `when: week`, `free_only: true` returned **20** classes (not truncated); the first was **Shinny: Child** at Campbell Avenue Park, 16:00 to 17:30, four dates.
- `search_classes` for **yoga** returned **25** classes, 4 of them free; **ping pong** resolved to **Table Tennis** at Wellesley Community Centre, 15:00 to 18:00, age 13 to 23, free.
- `list_locations` with `query: Regent`, `limit: 5` returned 5 locations; Regent Park Community Centre (`location_id` **3502**, 402 Shuter St) carries `is_free_centre: true`.
- `get_centre` with the name "Regent Park" answered `ambiguous: true` with **5** matching locations and their ids rather than guessing; called again with `location_id: 3502` it returned the centre record and a schedule from **2026-12-21** to **2026-12-23** with **19** classes, **19** free.
- `find_child_care` at 43.6629, -79.436, radius **2 km** returned **10** centres with **48** in range. The nearest, **PLASP Pauline Junior Public School**, 0.3 km away, showed 13 kindergarten and 15 school-age licensed spaces (28 total), `cwelcc: true`, `fee_subsidy: true`, and a City vacancy URL.
- `find_earlyon` at the same point, radius **3 km**, returned **10** centres with **32** in range and **24** with a drop-in that day; the nearest (0.1 km) publishes **9:00 a.m. to 1:00 p.m.** on Monday.

Every response carries a `fee_note`: items marked free are free per the City of Toronto, anything else is not confirmed free; the note quotes the current drop-in fees (**$4.39** for a drop-in sport or indoor lane swim, **$10.64** for a fitness class, half price for youth 13-18 and adults 60+), and says the City sets and changes these.

## The evidence tier

Live, keyless, driven: the **200** `initialize` on protocol 2025-06-18 as `getmovingto-mcp` **0.4.0**, the **7-tool** `tools/list`, and **eight** `tools/call` responses across all seven tools except `find_nearby_classes`'s sibling filters. The filing is chatmcp/mcpso issue **#10390** (created 2026-12-21T10:21:26Z), and the Official MCP Registry record is `to.getmoving/getmovingto`.

## Where it earns its place

The catalog's open-data shelf carries [Gaja Map MCP](/hermes/mcp/servers/external/gajamap-mcp/) (keyless Korean places, addresses and transit) and the local-business directory shelf is carried by [Quilco Marketplace](/hermes/mcp/servers/external/quilco-marketplace-mcp/) and [Kirah Local Services](/hermes/mcp/servers/external/kirah-local-services-mcp/). GetMovingTO is the first surface in the tree for **municipal drop-in recreation and licensed child care**: a City's own register, queried by distance and time window, with the fee rule quoted in every answer.

## Verification

- `initialize` at `https://mcp.getmoving.to/mcp` answered HTTP 200, protocol 2025-06-18, serverInfo `getmovingto-mcp` 0.4.0.
- `tools/list` returned 7 tools: resolve_location, find_nearby_classes, search_classes, list_locations, get_centre, find_child_care, find_earlyon.
- Eight `tools/call` requests answered 200 with structured content on 2026-12-21.
- Issue #10390 in chatmcp/mcpso, and registry `to.getmoving/getmovingto`.
- No account was created and no key was held.

## Frequently asked

### Do I need an API key?

No. The server answered every call keylessly; no `WWW-Authenticate` header was returned.

### Which City data does it read?

The filing states City of Toronto open data, refreshed daily, read-only: drop-in recreation sessions, recreation centres, licensed child care centres and EarlyON child and family centres.

### Can it book a spot?

No. It has no booking tool; it returns schedules, centres and vacancy links, and points at the City for enrolment.

### Does it cover other cities?

No. Every tool is scoped to Toronto: addresses outside it are not resolved by `resolve_location`.

### How are fees described?

Every response carries a fee note naming the current drop-in fees ($4.39 for a drop-in sport or indoor lane swim, $10.64 for a fitness class, half price for youth 13-18 and adults 60+) and stating that only items marked free are confirmed free.
