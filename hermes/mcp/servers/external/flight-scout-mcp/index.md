---
title: "Flight Scout MCP - Hidden-City and Live Flight Search"
description: "Five tools for live fares, fare calendars, destination exploration and hidden-city itineraries across ten markets, with a keyless daily trial."
category: "Travel / Flights"
stars: "n/a (hosted vendor server; repository EBOLABOY/flight-scout-mcp)"
added: 2026-12-20
source: "chatmcp/mcpso issue #10367 read 2026-12-21; https://www.flightscout.fly/mcp answered keyless initialize 200 on protocol 2025-06-18 as flight-scout 1.1.0; tools/list returned 5 tools; eleven calls driven on 2026-12-21; registry de.izlx/flight-scout 1.1.0 published 2026-12-20T06:11:55Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, travel, flights, fares, hidden-city, keyless-trial, remote-mcp]
last_updated: "2026-12-20"
---

# Flight Scout MCP

**Five flight tools on one endpoint: live airline and OTA fares with booking links, a ranked fare calendar, destination exploration, and a hidden-city scan that guards the carry-on rule.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.flightscout.fly/mcp
Auth:          Keyless anonymous trial; a free API key adds a monthly allowance
Tools:         5
Registry:      de.izlx/flight-scout 1.1.0 (Official MCP Registry)
Category:      Travel / Flights
Repo:          github.com/EBOLABOY/flight-scout-mcp
```

## The handshake, measured

A keyless `initialize` at `https://www.flightscout.fly/mcp` answered **HTTP 200** on protocol **2025-06-18** as `flight-scout` version **1.1.0**. `tools/list` answered **HTTP 200** with **5** tools. The instructions describe the anonymous trial: up to **20** uncached calls or **60** Flight Units per IP per UTC day, cached hits at **0** units, a free API key worth **100** Flight Units a month at `/register`, and an `X-API-Key` or Bearer header as the alternative.

## Five tools

| Tool | Required arguments | What it returns |
|---|---|---|
| `search_airports` | `query` | Airport or city lookup by name or IATA prefix, with country |
| `search_flights` | `origin`, `destination`, `date` | Live offers sorted by price, best, fastest or departure, with legs, carriers, durations and booking options |
| `search_fare_calendar` | `origin`, `destination`, `date_start`, `date_end` | A ranked list of cheapest dates and prices over the window |
| `explore_destinations` | `origin`, `date` | Cheapest destinations from an origin with themes and points of interest |
| `search_hidden_city_flights` | `origin`, `destination`, `date` | A hidden-city scan comparing beyond-hub candidates with the direct fare, carry-on only by default |

All tools accept optional `passengers` (1 to 9), `cabin_class` (economy, business, first), `locale`, `market` (US, GB, EU, CN, HK, JP, SG, AU, CA, KR) and `currency`. `search_flights` adds `sort_by` and `baggage_filter`; `search_fare_calendar` covers `window_days` of 30; `explore_destinations` adds `scope`, `theme`, `max_price` and `limit`.

## What the keyless trial returned

**A fare search.** `search_flights` for JFK to LHR on **2026-12-28** returned a cheapest offer of **417.26 USD**, one stop via Boston: BA 4652 JFK to BOS at 20:00 (arrives 21:31), a 1,299-minute layover, then BA 1540 BOS to LHR at 19:10 the next day arriving 2026-12-30 07:00; total duration **1,800** minutes. The booking summary attached one option at the same 417.26 USD.

**A fare calendar.** `search_fare_calendar` for JFK to LHR, **2026-12-26** to **2027-01-05**, returned `window_days: 30` and a cheapest date of **2026-12-31** at **382.00 USD**: 2026-12-31 and 2027-01-01 both 382, 2026-12-30 and 2027-01-04 383, 2026-12-29 388, 2026-12-28 394, 2027-01-02 424, 2026-12-26 449, 2026-12-27 452, 2027-01-03 457. The call reported `_trial.units_used: 3` and 56 units left for the day.

**Destination exploration.** `explore_destinations` from JFK on **2026-12-28** normalised the origin to NYC and listed Boston at **118 USD** (78 minutes), Washington D.C. at **131.83 USD** (92 minutes) and Toronto at **151.80 USD** (international), each with theme codes and points of interest.

**Airport lookup.** `search_airports` for `Zurich` returned ZRH (Zurich, Switzerland); `JFK` returned JFK (New York, United States).

## Hidden-city search, measured

`search_hidden_city_flights` for JFK to LAX on **2026-12-28** with `max_destinations: 5` returned `search_status: complete`, `total_offers: 136`, `hidden_city_eligible: true` and `hidden_city_count: 0` for this domestic route. The direct reference was **303.77 USD** on JetBlue (B6 223, nonstop, 379 minutes). The candidate generator ran a prefilter pool of 18 airports (Honolulu scored 0.9492 via LAX; Tokyo 0.9378) and scanned 5 with no candidates returned. `filters_applied` shows `carry_on_only: true`; the schema notes that checked luggage must set it false, which returns a 0-unit advisory to use `search_flights` with `baggage_filter: checked_included`.

A later call hit the cache (`cache_hit: true`, 0 units) and the trial counter read 40 units and 16 calls remaining for the day.

## Limits and quirks, measured

- Missing required arguments return an `{"error": "validation_error", "message": "Invalid search arguments. Check tools/list for required fields."}` payload at **HTTP 200**, not a transport error.
- The anonymous trial is per IP per UTC day: 20 uncached calls and 60 Flight Units. Cached hits cost 0 units. Registration for a free key offers 100 Flight Units a month.
- Hidden-city results are guarded: `carry_on_only` defaults to true, the scan reports `hidden_city_eligible`, and `with_booking_summary` enrichment is capped by `booking_summary_limit` (default 1).
- The `search_flights` booking option names the provider `Booking Partner` with `is_official: false` and a `flightscout.fly/go/` deep link, so it is a partner redirect rather than an airline checkout.
- `search_airports` costs 0 units and sits outside the trial quota per the server instructions, subject to a per-IP rate limit.

## Where this earns its place

The catalog already carried [Google Flights MCP](/hermes/mcp/servers/external/google-flights-mcp/) (two fare-search tools behind a RapidAPI key). Flight Scout adds a keyless daily trial, ten markets and currencies, a ranked fare calendar, destination exploration and a hidden-city scan with its carry-on guard surface, all on five keyless-discoverable tools from one endpoint.

## Verification

- `initialize` at `https://www.flightscout.fly/mcp` answered HTTP 200 on protocol 2025-06-18 as `flight-scout` 1.1.0; `tools/list` returned 5 tools.
- Eleven calls were driven: `search_airports` twice, `search_flights` twice, `search_fare_calendar` twice, `explore_destinations` twice and `search_hidden_city_flights` three times (three of the early calls carried invalid arguments and returned the validation error payload).
- Official MCP Registry `de.izlx/flight-scout` 1.1.0, published 2026-12-20T06:11:55Z, isLatest; the record history shows eight versions from 1.0.0 on 2026-12-06.
- No account was created and no key was set.

## Frequently asked

### Do I need an API key?

No for the anonymous trial: up to 20 uncached calls and 60 Flight Units per IP per UTC day, with cached hits at zero units. A free key adds 100 Flight Units a month.

### What is a hidden-city itinerary?

A fare where the passenger gets off at a layover rather than the ticketed destination. `search_hidden_city_flights` scans beyond-hub candidates against the direct fare, reports `hidden_city_eligible`, and defaults to `carry_on_only: true` because checked bags would be checked through.

### How many markets and currencies does it cover?

Ten market codes (US, GB, EU, CN, HK, JP, SG, AU, CA, KR) and the matching currencies (USD, GBP, EUR, CNY, HKD, JPY, SGD, AUD, CAD, KRW), selected per call.

### Does the fare search include booking links?

Yes: `search_flights` attaches a `booking_summary` with provider options and deep links, defaulting to one enriched option.

### What does the fare calendar return?

A cheapest date inside the 30-day window plus a ranked list of dated prices; the JFK to LHR window for late December 2026 ran from 382 USD on 2026-12-31 to 457 USD on 2027-01-03.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december20-2026-evening)
- [Google Flights MCP](/hermes/mcp/servers/external/google-flights-mcp/)
