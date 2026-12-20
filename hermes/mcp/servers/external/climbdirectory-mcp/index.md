---
title: "ClimbDirectory MCP - 860 Climbing Gyms in DACH"
description: "Keyless directory of 860 climbing and bouldering gyms in Germany, Austria and Switzerland with prices, hours and facilities."
category: "Location Data"
stars: "mcp.so submission #10321, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10321 (ClimbDirectory, December 20, 2026 night sweep); https://climbdirectory.com/mcp initialized, listed and driven keyless on 2026-12-20; registry record com.climbdirectory/climbdirectory 1.0.0 published 2026-12-20T09:13:39Z; https://climbdirectory.com/mcp-server/ read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, location-data, climbing, bouldering, dach, keyless, remote]
last_updated: "2026-12-20"
---

# ClimbDirectory MCP

**Three keyless tools search 860 climbing gyms, bouldering halls and high ropes parks in Germany, Austria and Switzerland, with day-pass prices, opening hours, facilities and a dated lastUpdated stamp on every venue.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://climbdirectory.com/mcp
Auth:          None
Tools:         3 (search_locations, get_location, find_nearby)
Registry:      com.climbdirectory/climbdirectory 1.0.0 isLatest
Category:      Location Data
Data license:  CC BY 4.0, attribution "ClimbDirectory"
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `climbdirectory` version **1.0.0**, titled ClimbDirectory, with website URL https://climbdirectory.com/mcp-server/. The instructions describe an independent directory of climbing gyms (Kletterhallen), bouldering gyms (Boulderhallen) and high ropes parks (Kletterwälder) in Germany, Austria and Switzerland, and ask a citing client to link each venue's canonical `url` and mention its `lastUpdated` date.

The same `initialize` sent with a Python `urllib` default user agent was refused with **HTTP 403** and a Cloudflare `error 1010` body; re-sent with a browser user agent it answered **HTTP 200**. Send a normal browser user agent.

`tools/list` answered **HTTP 200** with **3** tools: `search_locations`, `get_location` and `find_nearby`.

## Tools

| Tool | Arguments | What it returns |
|---|---|---|
| `search_locations` | `query`, `city`, `state`, `country` (DE, AT, CH or a country name), `type` (enum of 6: kletterhalle, boulderhalle, kletterwald, indoor-kletterwald, funclimbing, outdoor-kletteranlage), `limit` (default 10, max 25) | `total` plus matching venues: name, slug, types, status, city, state, country, dayPass, currency, canonical url, lastUpdated |
| `get_location` | `slug` (a slug or a full climbdirectory.com location URL) | the full venue record: both language summaries, description, prices by category, opening hours, facilities, contact |
| `find_nearby` | `lat` + `lon`, or `city`; `radius_km` (default 25, max 200); `type`; `limit` | the venues inside the radius, nearest first, each with `distanceKm` |

## Driven: a city search, a venue record and a radius

- `search_locations` with `city: "Berlin"` returned `total: 22`, led by BergWerk.Berlin (dayPass null), Berta Block (14.50 EUR) and Bouldergarten (13.50 EUR), each row carrying `lastUpdated` 2026-12-18 or 2026-12-19.
- `search_locations` with no arguments returned `total: 860` for the whole directory; `country: "AT"` returned `total: 194`; `country: "AT", type: "kletterwald"` returned `total: 30`; `city: "München"` returned `total: 10`.
- `get_location` on `boulderwelt-muenchen-ost` returned 6,117 characters: a German and an English summary, an adult day pass of **14.90 EUR**, a child day pass of **21.90 EUR**, a **69 EUR** monthly membership, weekday hours 06:00 to 23:00 and weekend hours 07:00 to 23:00, and facilities listed as bouldering, outdoor area, kids area, courses, gear rental, café and shop.
- `find_nearby` from 48.1372, 11.5756 returned `total: 18` inside the default 25 km, nearest Heavens Gate at **2.7 km** (19.90 EUR) and Boulderwelt München Ost at **2.9 km** (14.90 EUR).
- `find_nearby` with `city: "Zürich"` centred itself on the mean of the 5 Zürich venues (47.39336, 8.50821) and returned `total: 21` inside 25 km, led by Mitō Bouldering at **1.4 km** (CHF, dayPass null).
- `find_nearby` from 47.3769, 8.5417 with `radius_km: 5` returned `total: 4`.
- `get_location` on an unknown slug returned `isError: true` with "No venue with slug ... Use search_locations to find the slug."

## Limits, measured

- Day-pass prices can be `null` (BergWerk.Berlin, Mitō Bouldering): a missing field, not zero.
- Swiss venues quote **CHF**, German and Austrian venues **EUR**; a caller mixing countries must read `currency`.
- Defaults and ceilings: 10 results and 25 km by default, 25 rows and 200 km maximum.
- One `get_location` record ran 6,117 characters, so fetch it once per venue.
- The edge refused a default Python user agent with **403 error 1010** and answered a browser user agent with 200.
- No rate limit is stated in the instructions; every call in this pass answered.

## Where this earns its place

No climbing, bouldering or high-ropes directory existed in the guide tree before this pass (a grep for "climb", "kletter" and "boulder" returned zero). The nearest neighbour is [Gaja Map MCP](/hermes/mcp/servers/external/gajamap-mcp/), which covers Korean places, addresses and transit. ClimbDirectory is a three-country vertical with prices, hours and a dated stamp per venue, and the directory data is CC BY 4.0 with attribution.

## Verification

- `initialize`, `tools/list`, 3 `search_locations`, 2 `get_location` and 4 `find_nearby` calls answered **HTTP 200** on 2026-12-20 at https://climbdirectory.com/mcp with a browser user agent; `serverInfo` `climbdirectory` 1.0.0, protocol 2025-06-18.
- Official MCP Registry search `climbdirectory`: `com.climbdirectory/climbdirectory` 1.0.0, published 2026-12-20T09:13:39Z, status active.
- No account was created; no key was sent.

## Frequently asked

### Do I need an API key for ClimbDirectory?
No. `initialize`, `tools/list` and all three tools answered with no credential.

### Which countries does ClimbDirectory cover?
Germany, Austria and Switzerland: `country` accepted DE, AT and CH, with measured totals of 860 for an empty search, 194 for Austria and 30 for Austrian high-ropes parks.

### Does ClimbDirectory show prices and opening hours?
Yes. `get_location` returned an adult day pass of 14.90 EUR, a child pass of 21.90 EUR, a 69 EUR monthly membership and weekday hours of 06:00 to 23:00 for one Munich gym; some venues carry a null day pass.

### Can I find gyms near a point?
Yes. `find_nearby` takes `lat` and `lon` or a `city`, a `radius_km` up to 200 and a type filter, and returns each venue with `distanceKm`.

### What licence applies to the data?
CC BY 4.0 with attribution to ClimbDirectory, per the server instructions, and every venue carries a canonical URL to cite.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Night)](/hermes/mcp/sweeps/sweep-december20-2026-night)
- [Gaja Map MCP - Korean Places, Addresses and Transit](/hermes/mcp/servers/external/gajamap-mcp/)
