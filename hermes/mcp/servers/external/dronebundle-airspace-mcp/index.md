---
title: "DroneBundle Airspace MCP - Can I Fly My Drone Here?"
description: "One keyless tool checks whether a drone can fly at a place in the US, UK, Japan, Taiwan, Australia, New Zealand and 21 European countries."
category: "Compliance"
stars: "listing via chatmcp/mcpso issue #10162, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10162 and the Official MCP Registry entry com.dronebundle/airspace 1.0.1; https://api.dronebundle.com/v1/airspace/mcp answered keyless initialize 200 on 2026-12-18; six check_airspace calls and one refused call driven the same day; repo github.com/DroneBundle/dronebundle-airspace-mcp (MIT)"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, drone, airspace, aviation, compliance, geospatial, keyless]
last_updated: "2026-12-18"
---

# DroneBundle Airspace MCP

**One question, answered from an airspace map: can a drone fly at this spot, and how high? One keyless tool returns the verdict, the altitude limit, the zones that matter, LAANC and the nearest airports across 27 countries.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.dronebundle.com/v1/airspace/mcp
Auth:          None (keyless)
Tools:         1 (check_airspace)
Registry:      com.dronebundle/airspace 1.0.1 (Official MCP Registry)
Homepage:      https://dronebundle.com/drone-airspace-map
Category:      Compliance
```

## The handshake, measured

A keyless `initialize` at `https://api.dronebundle.com/v1/airspace/mcp` answered **HTTP 200** on protocol **2025-06-18** as `dronebundle-airspace` (title `DroneBundle Airspace`) version **1.0.0**. `tools/list` answered **HTTP 200** with **1** tool.

The server's own instructions state the coverage: **the US, the UK, Japan, Taiwan, Australia, New Zealand and 21 European countries**; call it with `lat` and `lng` or with `place` for a name or address; and it asks the client to include the map link from the result and to say it is a planning aid, with the pilot checking NOTAMs and the national authority before flying.

## The tool and its arguments

| Argument | What it takes |
|---|---|
| `lat`, `lng` | Decimal degrees, -90 to 90 and -180 to 180 |
| `place` | A place name or address to look up instead of coordinates, such as "Golden Gate Bridge, San Francisco" |
| `at` | When the flight is planned, from 24 hours ago to 30 days ahead (ISO 8601; a date alone means noon local time) |

`check_airspace` returns a short human-readable text block plus a `structuredContent` object: the resolved location, the verdict (`level`, `headline`, `permission`, `maxAltitudeFt`, `maxAltitudeM`, `airspaceClass`, `laanc`), the zones with floor/ceiling, the nearest airports and heliports, the obstacles within 800 m, and a map link.

## What the data returned

**Golden Gate Bridge, San Francisco** - verdict `caution` ("Fly with care"), **400 ft (122 m)** above ground. Zones: a `Drone operations` caution area active until **Sat, Nov 6, 2027, 16:59 PDT** ("Other drones fly here, some beyond visual line of sight") and the San Francisco **Class B (Area G)** airspace as an advisory ("Starts above the ground here, so it may not affect low flights"). Nearest heliport: San Francisco VA Medical Center, 4747 m SW. **2** mapped obstacles within 800 m, tallest **757 ft (231 m)**. The verdict reports `airspaceClass: Class G`.

**Austin, TX** - `caution`, 400 ft (122 m). Zones: a `Drone operations` area; the **Darrell K. Royal-Texas Memorial Stadium** 3 NM caution ("No drone flights within 3 NM from 1 hour before to 1 hour after major events"); the Austin **Class C** airspace as an advisory. Nearest heliports: Brackenridge Hospital 1085 m NE, Dell Seton Medical Center 1282 m NE. **46** obstacles within 800 m, tallest **1034 ft (315 m)**, and **3 high-voltage power lines** within 800 m.

**London, UK** - verdict `prohibited` ("No-fly zone"), **0 ft**, permission "Special approval". Zones: **Hyde Park** restricted area (ceiling 1400 ft MSL), the London/City **Class D** control zone advisory ("flights above the usual height limit must be notified to NATS at least 14 days ahead") and the City of Westminster built-up area advisory. **32** obstacles within 800 m, tallest **464 ft (141 m)**.

**Tokyo, Japan** - verdict `authorization` ("Authorization required"): a **Densely inhabited district** from the 2020 census, needing MLIT permission through **DIPS 2.0**; **Tokyo Haneda International Airport (RJTT)** airport surroundings as a caution; three heliports within 2.9 km, the nearest 1477 m N.

**Amsterdam, Netherlands** - `caution`, **394 ft (120 m)**: the **Schiphol CTR 1** airport zone ("Open category flights are not allowed") and two `4 May Remembrance` no-fly advisory areas that apply only on 4 May.

**Heathrow, by coordinates** - `lat: 51.47, lng: -0.4543` resolved to Hounslow, England and returned `authorization` ("Authorization required"), permission "Airport": the **London Heathrow flight restriction zone**, the London CTR Class D advisory and the Hillingdon built-up area advisory. Nearest airport London Heathrow 974 m NW; **13** obstacles within 800 m, tallest **180 ft (55 m)**.

**The error path** - calling with `location` instead of `place` returned `isError: true` and the text "Give lat and lng, or a place name or address as place, such as \"Golden Gate Bridge, San Francisco\"".

## Countries and the registry record

`com.dronebundle/airspace` **1.0.1** is the newest record in the Official MCP Registry, with repository `github.com/DroneBundle/dronebundle-airspace-mcp` (MIT, pushed 2026-12-18) and website `https://dronebundle.com/docs/api-reference/airspace/airspace-mcp-server`.

The vendor ships a companion server on the same host for operations data - see [DroneBundle MCP](/hermes/mcp/servers/external/dronebundle-mcp/).

## Where this earns its place

Drone airspace is a compliance question that until now sat only in a web map: where can a flight happen, how high, and what permission is needed. One keyless tool answers it for a spot in 27 countries with zones, floors, ceilings, obstacles and a map link attached, and states its own limit: a planning aid, not a flight authorization.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18 on protocol 2025-06-18.
- Driven keyless: `check_airspace` six times (Golden Gate Bridge, Austin, London, Tokyo, Amsterdam, Heathrow coordinates) and once with a wrong argument name for the error path.
- Issued from chatmcp/mcpso issue **#10162**, filed 2026-12-18.

## Frequently asked

### Do I need an API key for DroneBundle Airspace?

No. A keyless `initialize`, `tools/list` and all six `check_airspace` calls answered HTTP 200.

### Which countries does check_airspace cover?

The server instructions name the US, the UK, Japan, Taiwan, Australia, New Zealand and 21 European countries. A test on London, Tokyo, Amsterdam and Heathrow each returned `covered: true`.

### What does the verdict mean?

There are four levels seen in the responses: `prohibited` (no-fly zone, 0 ft), `authorization` (permission required, such as an airport flight restriction zone or a Japanese DID), `caution` (fly with care, altitude limit and zones listed) and `clear`. Each verdict carries the permission to ask for and the maximum altitude in feet and metres.

### Is the result a flight authorization?

No. Every response ends with the same note: "A planning aid, not a flight authorization. Check NOTAMs and the national aviation authority before every flight."

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december18-2026-midday)
- [DroneBundle MCP - Drone Operations in Chat](/hermes/mcp/servers/external/dronebundle-mcp/)
