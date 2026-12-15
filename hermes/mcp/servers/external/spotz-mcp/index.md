---
title: "Spotz MCP - Live Car Park Availability"
description: "Five keyless tools over live car park occupancy in 224 cities, with reading age, feed health and a per-car-park forecast."
category: "Business Operations"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9886 (Spotz, December 15, 2026 midday sweep); POST initialize, tools/list and seven tools/call requests on https://getspotz.net/mcp read 2026-12-15 between 17:02Z and 17:15Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, parking, mobility, open-data, keyless]
last_updated: "2026-12-15"
---

# Spotz MCP

**A parking answer is only useful if it is current and says how current it is.** Spotz serves live free-space counts for public car parks in **224 cities** across **25 countries**, read from city and operator open data, through **five keyless tools** that return the reading age, the feed health and the operator behind every record. A feed that is down or frozen is withheld rather than shown as live.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://getspotz.net/mcp
Auth:          none (no key, no account, no OAuth)
Tools:         5 (all keyless, read-only)
Protocol:      2025-03-26 at initialize (server card declares 2025-06-18)
Server:        getspotz 1.0.0, titled "GetSpotz live car park availability"
Category:      Business Operations
```

## The handshake, measured

`initialize` answered **200** with no credential as **getspotz 1.0.0**, titled *GetSpotz live car park availability*, on protocol **2025-03-26**. No session id is issued and none is needed. The instructions name the four calls to start from: `find_parking_near` for where can I park near a place, `get_city_parking_status` for a city overview, `predict_parking_availability` for a forecast, and `list_covered_cities` for coverage. The server card at `https://getspotz.net/.well-known/mcp/server-card.json` answered **200** at **6,611 bytes** and declares protocol **2025-06-18**, a version the live endpoint does not echo back. `tools/list` answered **200** with **5** tools.

## Five tools, all keyless

| Tool | What it answers |
|---|---|
| `list_covered_cities` | Every covered city with its country, car-park count, bike-share and EV-charger flags; optional `country` filter |
| `find_parking_near` | Nearest car parks to a place, with walking time, live free spaces, data age and an optional `arrival_minutes` projection |
| `get_city_parking_status` | One city: counts by status, total free spaces, five most available car parks, feed health and newest reading time |
| `get_parking` | One car park: free spaces, capacity, address, coordinates, plus hourly price, opening hours, height limit, EV, accessible, motorbike and bicycle spaces when published |
| `predict_parking_availability` | Expected free spaces for one car park at a later time, from its usual weekly profile, with saturation risk, basis and confidence |

Every response carries `source: GetSpotz`, the city operator attribution, and a `getspotz.net` deep link tagged `utm_source=mcp`.

## Coverage, measured

`list_covered_cities` returned **224** cities holding **6,326** car parks across **25** countries. By country: **Germany 67** cities, **Netherlands 46**, **France 22**, **Italy 15**, **Spain 14**, **Switzerland 9**, **Czechia 8**, **Luxembourg 6**, **United States 5**, **Poland 5**, **Taiwan 5**, **Australia 3**, **Finland 3**, **Austria 2**, **Canada 2**, **Denmark 2**, **Norway 2**, and one city each in Ireland, Belgium, Hong Kong, Slovenia, Macao, Monaco, Croatia and Singapore. Some cities also flag bike-share or EV chargers: Amsterdam lists **30** car parks with chargers, Bordeaux **53** car parks, Dresden **36**, Cologne **32**, Lyon **31**.

The `country` filter was driven on `US` and returned five cities: **Ann Arbor** (8 car parks), **Madison** (6), **Dublin, Ohio** (5), **Montgomery County, Maryland** (4) and **Lakeland** (2).

## What it returned, driven

**One city.** `get_city_parking_status` on `lyon` returned **31** car parks and **7,859** free spaces, health **ok**, newest reading **3 minutes** old. Status split: **22** free, **6** low, **1** almost full, **1** full and **1** frozen. The five most available: Aéroport Lyon Saint Exupéry P1 at **1,079/1,948**, Cité Internationale P2 at **883/1,142**, Tony Garnier at **531/802**, Marché Gare - La Confluence at **476/806** and Cité Internationale P0 at **455/934**. Attribution: *Métropole de Lyon (LPA)*.

**One place.** `find_parking_near` on *Place de la Comédie, Montpellier* with `limit: 3` and `arrival_minutes: 30` geocoded the square at **43.6086925, 3.8799233** and returned: **Comédie** **19 m** away (**1** min walk), **246 free of 835**, status **low**, read **3 min** ago, about **261** free in 30 minutes; **Triangle** **166 m** (**2** min), **183/594**, **free**, about **186** in 30 minutes; **Foch Préfecture** **354 m** (**4** min), **446/564**, **free**, about **447** in 30 minutes. Each row came back with `saturation_risk: low`, `confidence: high` and `projection_basis: usual`. Attribution: *Montpellier Méditerranée Métropole*, source dataset `data.montpellier3m.fr`.

**One car park.** `get_parking` on `lyon` / `Tony Garnier` returned **531 free of 802**, status **free**, read **3 min** ago, address **12 rue Jonas Salk** (45.729445, 4.822946), **3.4 EUR/hour**, open **24/7**, max height **1.9 m**, **20 EV** spaces, **17 accessible** spaces, **18 motorbike** and **18 bicycle** spaces, with the operator page URL.

**One forecast.** `predict_parking_availability` on the same car park with `minutes_ahead: 90` returned about **579 of 802** free at **2026-12-15T18:33:29.110Z** (**28%** expected occupancy), saturation risk **low**, basis **usual**, confidence **medium**, against **531** free now.

**Two failure paths.** `get_city_parking_status` on `zzzz-not-a-city` answered `isError: true` with *Unknown city "zzzz-not-a-city". Call list_covered_cities.* `find_parking_near` on a nonsense place returned `status: place_not_found` with *Could not locate "zzzz not a place"* rather than a guessed car park.

## Limits, measured

- **Coverage is mostly Europe:** 209 of 224 cities are in Germany, the Netherlands, France, Italy, Spain, Switzerland, Czechia and Luxembourg; the United States has 5 cities and Asia-Pacific 10.
- **One reading source of truth per city:** a city with a frozen or down feed shows the affected car parks as `frozen` and withholds a live figure, so a city total can sit below its capacity.
- **Forecasts are usual-pattern, not event-aware:** the 90-minute projection was labelled `confidence: medium` and `basis: usual`.
- **Fields vary by operator:** price, height limit, EV and accessible counts came back for Lyon and may be absent where the city does not publish them.
- **Protocol version mismatch:** `initialize` served **2025-03-26** while the published server card declares **2025-06-18**.
- **Read-only.** No tool writes, reserves or books a space.

## Where this earns its place

Parking is the one urban dataset the catalog did not hold: no guide in the external catalog covered car-park occupancy before this pass. For a delivery route planner, a retail site analyst, a hotel or venue operations team, or an assistant answering where can I park near a venue, the difference is a live count with its age and its operator attached rather than a directory listing. It sits at **★★★★☆** on the business operations shelf beside the mobility and local-services guides (parking map, county signals).

## Frequently asked

### Do I need an API key or an account?

No. `initialize`, `tools/list` and every `tools/call` used in this pass answered **200** with no credential, no account and no OAuth.

### How fresh is the data?

Each row carries `data_age_min` and the city carries `newest_reading`. At the probe the Lyon and Montpellier readings were **3 minutes** old and the Lyon feed health read **ok**. The instructions state the open data is read every **10 minutes**.

### How many cities are covered?

**224** cities across **25** countries holding **6,326** car parks, enumerated by `list_covered_cities`; the `country` argument filters that list (driven on `US`, five cities).

### Does it predict future availability?

Yes, `predict_parking_availability` projects expected free spaces from the car park's usual weekly profile: Tony Garnier moved from **531** to about **579** free in **90** minutes at low risk and medium confidence.

### Does it write anything?

No. All five tools are read-only; the single write-shaped field is the `utm_source=mcp` tag on the outbound `getspotz.net` links.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 15, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december15-2026-midday/)
