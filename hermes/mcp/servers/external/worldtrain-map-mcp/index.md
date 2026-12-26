---
title: "World Train Map MCP - Rail Atlas and Route Facts"
description: "Keyless MCP over 1,602 passenger train routes in 120 countries: route facts, night trains, country lists and European city-pair times."
category: "Travel"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-26
source: "mcp.so submission queue issue #10782 (World Train Map, com.worldtrainmap/atlas); POST initialize, tools/list and 11 tools/call requests on https://worldtrainmap.com/mcp read 2026-12-26 between 17:05Z and 17:15Z; vendor page https://worldtrainmap.com/mcp-server/ answered 200 at 53,097 bytes; the bare homepage answered 403 to a curl user agent; official registry com.worldtrainmap/atlas 1.2.1 published 2026-12-26T15:52:00Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, travel, rail, train, atlas, keyless]
last_updated: "2026-12-26"
---

# World Train Map MCP

**A train-route question for an agent is an atlas lookup, not a timetable. World Train Map returns 1,602 passenger routes in 120 countries with distance, fastest time, top speed, operator, rolling stock and opening year, plus night-train lists, per-country lists and 670 European city-pair journey times.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://worldtrainmap.com/mcp
serverInfo:    worldtrainmap 1.2.1, title "World Train Map", protocol 2025-06-18
Auth:          None (free, no sign-in)
Tools:         7
Registry:      com.worldtrainmap/atlas 1.2.1 (published 2026-12-26T15:52:00Z)
Vendor page:   https://worldtrainmap.com/mcp-server/
Listed via:    mcp.so submission queue issue #10782
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **worldtrainmap** **1.2.1**, `title: "World Train Map"`, `websiteUrl: https://worldtrainmap.com/mcp-server/`. A keyless `POST tools/list` answered **200** with **7** tools. The official registry record `com.worldtrainmap/atlas` **1.2.1** is active, published **2026-12-26T15:52:00Z**, with the remote at the same endpoint.

## The seven tools

| Tool | Required | What it answers |
|---|---|---|
| `search_routes` | `query` | Free-text match over route name, cities, train name, operator, country and the one-line summary |
| `get_route` | `id` | The full record for one route: distance, fastest time, top speed, operator, rolling stock, opening year, ridership, story, highlight and sights |
| `famous_routes` | none (`limit` optional) | The most famous journeys in renown order (rank 1 Trans-Siberian, 2 Glacier Express, 3 Orient Express) |
| `routes_in_country` | `country` | Routes crossing one country, sorted by renown (25 by default, with the total count) |
| `night_trains` | none (`city`, `limit` optional) | Sleeper routes from the whole atlas or from one city, renown order, 25 by default |
| `city_pair` | `from`, `to` | Journey facts between two European cities: fastest and typical duration, direct or not, fewest changes, operators and guide link |
| `atlas_stats` | none | One-call totals: routes, countries, kilometres, categories, city-pair count and the site's browse pages |

## What a call returns

- **`atlas_stats`** reported **1,602** routes, **120** countries, `totalRouteKm` **541,582**, `lineKm` **359,700**, **7** categories (high-speed, classic, night, scenic, heritage, mountain, luxury) and `cityPairGuides` **670**, with browse links for the map, all routes, Europe, USA, night trains, scenic, luxury and by country.
- **`search_routes` on `Trans-Siberian`** returned **5** matches, led by **Trans-Siberian Railway** Moscow to Vladivostok, **9,289** km, **≈ 7 days**, operator RZD, `fameRank` **1**, with its route URL.
- **`routes_in_country` for `Switzerland`** returned `total` **71** and the top three: **Glacier Express** Zermatt to St. Moritz, **291** km, ≈ 8 h, RhB · MGB, rank **2**; **Venice Simplon-Orient-Express** Paris to Venice, **1,270** km, ≈ 21 h, Belmond, rank **3**, crossing five countries.
- **`night_trains`** returned `total` **140**, led by Trans-Siberian (1), **Trans-Mongolian** Ulaanbaatar to Beijing, **1,553** km, ≈ 31 h, UBTZ · CR, rank **10**, and The Canadian.
- **`city_pair` Lyon to Paris** returned stations **LYON-PART-DIEU → Gare de Lyon**, fastest **1h 56m**, typical **2h 04m**, `direct: true`, `fewestChanges: 0`, operators listing SNCF, Trenitalia and RER, and the `lyon-to-paris` guide URL.
- **`get_route` on `glacier-express`** returned the full record: **291** km, top speed **90** km/h, ≈ 8 h, opened **1930**, **250,000** passengers a year, the highlight "291 bridges, 91 tunnels and the 2,033 m Oberalp Pass at an average of 36 km/h", the story text and six sights.
- **`famous_routes` with `limit: 3`** returned ranks 1 to 3 (Trans-Siberian, Glacier Express, Venice Simplon-Orient-Express) with distances, durations and operators.
- **`get_route` with an unknown id** returned `{"error": "No route with id \"no-such-route\"", "suggestions": []}` with HTTP **200** and no `isError` flag.

## Where the answers come from

The server's own instructions say the atlas holds routes **that run today**, that **all figures are approximate published values, not live timetables**, and ask that facts be cited with the route's `worldtrainmap.com` URL. The site is published in English, German and Japanese at the same paths under `/de` and `/ja`; the `lang` argument (`de`, `ja`) localises names and page links, while a route's story, highlight and sights are English. Everything is read-only.

## Why this earns its place

The travel shelf carries [SeamTrip](/hermes/mcp/servers/external/seamtrip-mcp/) for Asian trip planning, [TripWorks](/hermes/mcp/servers/external/tripworks-mcp/) and [Maqami Travel](/hermes/mcp/servers/external/maqami-travel), and the directory lists flight-data servers, but **no passenger rail atlas**. A question about the Trans-Siberian's length, which scenic routes cross Switzerland, or whether Paris to Lyon runs direct lands on measured facts here instead of a made-up paragraph.

## Recorded defects and caveats

- **The homepage answers 403 to a curl user agent.** `https://worldtrainmap.com/` returned **403** at 5,069 bytes while `https://worldtrainmap.com/mcp-server/` returned **200** at 53,097 bytes; the MCP endpoint itself is unaffected.
- **Figures are published values, not live timetables.** The instructions say so; do not present departure times as real-time data.
- **An unknown route id is not an error flag.** `get_route` returns HTTP 200 with an `error` field and no `isError`; check the `error` key.
- **Route texts are English only.** Only names and page links localise through `lang`.
- **List defaults cap at 25.** `routes_in_country` and `night_trains` return 25 rows by default with the total; pass `limit` for more.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and eleven `tools/call` requests answered keyless on 2026-12-26. The server is read-only and free.

### How many routes does the atlas cover?

**1,602** routes in **120** countries, **541,582** route kilometres in total and **359,700** line kilometres, with **670** European city-pair journey guides, as returned by `atlas_stats` on 2026-12-26.

### Does it give live departure times?

No. The instructions state the figures are approximate published values, not live timetables. The tools describe routes, their facts and European city-pair journey times.

### What does the atlas say about the Glacier Express?

**291** km, Zermatt to St. Moritz, ≈ 8 h, top speed **90** km/h, opened **1930**, about **250,000** passengers a year, across **291** bridges and **91** tunnels with the **2,033 m** Oberalp Pass, ranked **2** by renown.

### Can I ask it about night trains from one city?

Yes. `night_trains` accepts an optional `city` argument; without it, it lists the atlas's **140** sleeper routes by renown, 25 at a time.
