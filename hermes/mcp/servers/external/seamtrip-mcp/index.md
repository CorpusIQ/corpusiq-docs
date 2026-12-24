---
title: "SeamTrip MCP - Asia Trip Planner With Timetables"
description: "Seven keyless tools that plan door-to-door trips in 17 Asian countries: timetables, prices, connection checks and partner booking links."
category: "Business Operations / Travel"
stars: "0 (hosted service; seven keyless tools, all driven; registry com.seamtrip/mcp 1.2.0)"
added: 2026-12-24
source: "chatmcp/mcpso issue #10604 (Seamtrip, December 24, 2026 night sweep); https://mcp.seamtrip.com/mcp driven on 2026-12-24 over keyless initialize, tools/list and seven tools/call; registry com.seamtrip/mcp 1.2.0 read the same day; https://github.com/Seamtrip/seamtrip-plugins answered 200"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, travel, asia, trip-planner, timetables, ferries, trains, keyless]
last_updated: "2026-12-24"
---

# SeamTrip: Asia Trip Planner MCP

**A landing at 14:30 and a ferry that left hours ago is the question every multi-stop trip runs into. This server answers it: door-to-door routes between Asian destinations with typical times and prices from operator timetables, a connection checker that says whether the onward trip still works after your flight lands, stay areas with nightly prices, and partner booking links that stop short of payment.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://mcp.seamtrip.com/mcp
serverInfo:    seamtrip 1.2.0, title "SeamTrip: Asia trip planner", protocol 2025-06-18
Auth:          none (no account, read-only)
Tools:         7
Registry:      com.seamtrip/mcp 1.2.0 (published 2026-12-24T09:17:42Z)
Site:          https://seamtrip.com/mcp
Repository:    https://github.com/Seamtrip/seamtrip-plugins
Filing:        chatmcp/mcpso #10604 (2026-12-24T09:19:33Z)
Coverage:      17 countries, 104 destinations (Thailand 21, Vietnam 10, Japan 10, Indonesia 8, Philippines 8, Taiwan 7, Laos 6, Sri Lanka 6, South Korea 6, Maldives 4, Nepal 4, Cambodia 4, Malaysia 3, Bhutan 3, Hong Kong 2, Singapore 1, Macau 1)
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-06-18** as `seamtrip` **1.2.0**. `tools/list` returned **7** tools: `plan_trip`, `get_route_options`, `check_connection`, `destination_guide`, `list_destinations`, `list_countries`, `booking_links`. Its instructions string reads: "Read-only tools that plan trips in 17 Asian countries from SeamTrip travel data ... Nothing is booked."

`list_countries` returned **17** countries with a `coming_soon` note ("India and China, announced on seamtrip.com as coming soon; not planned yet") and their destination counts summing to **104**. Every response carries `credit: "Planned with SeamTrip (seamtrip.com)"`, `open_on_seamtrip_url` with `ref=mcp-ai`, and a `data_note` that states the times are typical and not yet confirmed live with every operator.

## The seven tools

| Tool | What it returns | Driven result |
|---|---|---|
| `plan_trip` | Whole multi-stop trip: nights per place, a stay area with nightly price, things to do and every ride between stops | 9-night Bangkok + Koh Tao plan, 10,374 chars |
| `get_route_options` | Every known way between two places on a date, door to door | Bangkok to Koh Tao: 5 options |
| `check_connection` | Whether the onward trip works after a flight's local landing time | BKK 14:30 to Koh Tao: not today |
| `destination_guide` | Place guide: best time, rough weather, top things to do with hours and fees | Chiang Mai guide |
| `list_destinations` | Places in one country with regions and seasonality | Japan: 10 destinations |
| `list_countries` | The 17 countries with destination counts and time zones | 17 countries |
| `booking_links` | Dated partner links for stays, rides, airport pickups and tours | 2-stop booking set |

## Driven: seven tools

- `get_route_options` with `from: Bangkok`, `to: Koh Tao`, `date: 2027-01-15` returned **`options_found: 5`**, best value first: **06:00 to 15:20** (9 h 20 min, **1,330 THB** per person) on a Lomprayah bus + boat ticket from the Khaosan office to Mae Haad Pier plus an estimated 20-minute Grab; **21:30 to 08:35** overnight (11 h 5 min, **930 THB**, cheapest); **08:03 to 18:20** flight + ferry (**3,280 THB**); **07:49 to 16:20** flight + speedboat (**5,320 THB**, fastest); and an 08:03 flight + ferry (**2,980 THB**) marked `connection: tight`. Every option carries `times_confirmed_with_operator: false` and a `book_url` through `seamtrip.com/go/12go`.
- `check_connection` with `airport: BKK`, `date: 2027-01-15`, `landing_time: 14:30`, `to: Koh Tao` returned `verdict: not_today` - "No sensible way on to Koh Tao after this landing today: plan a night near the airport and go on the next morning." It allowed **2 h** for immigration and bags (ready 16:30), counted **0** onward ways today, and offered a plan B for the next morning: **06:00 to 11:15**, BKK to Samui (USM) then a Songserm speedboat and a Grab, **4,950 THB**. With a one-hour delay the count stayed at **0**.
- `plan_trip` for **2027-01-15 to 2027-01-24**, 2 travelers, Bangkok (3 nights) then Koh Tao (4 nights) returned a **9-night** plan with a stay area per stop (Bangkok: Thong Lo, typical **1,900 THB** per room per night), things to do, the ride on 2027-01-18 with its steps, and airport pickup options from partner ELARO (sedan from **980 THB**, SUV 1,080, van 1,480 per car). It also returned a warning: "Nights add up to 7 but the dates cover 9 nights." - see caveats.
- `destination_guide` for Chiang Mai returned best time **11-01 to 02-14**, a rough-weather window **02-15 to 04-15** for the smoky season, and things to do with hours and fees (Wat Phra That Doi Suthep 06:00-18:00, **30 THB** entry, checked 2026-10-24, with the note that some 2026 reports say 50 THB).
- `list_destinations` for Japan with `limit: 3` returned `total: 10` and a `next_cursor` of `3`, listing Beppu (onsen, typical 3 nights) and Fukuoka among others.
- `booking_links` for the same 2 stops returned a dated stay link (`stay22.com` through `seamtrip.com/go/stay22`, check-in 2027-01-15, check-out 2027-01-18, 2 adults), a Trip.com compare link that opens undated with instructions to enter dates, tour links from Viator, and an `open_plan_url` that adds the whole trip to a calendar.
- `list_countries` returned all **17** countries with destination counts and best months, e.g. Thailand 21 destinations, best months November to February, currency THB.

## Recorded defects and caveats

- **Dates and nights disagreed and the server said so.** `plan_trip` was given 2027-01-15 to 2027-01-24 (9 nights) with 3 + 4 nights of stops; it returned `warnings: ["Nights add up to 7 but the dates cover 9 nights."]` and still produced the plan. Read the warnings array.
- **Times are typical, not live.** Every option carries `times_confirmed_with_operator: false`, and the `data_note` says the partner page shows live times, seats and price before anything is paid.
- **The server earns commission.** The `data_note` states SeamTrip may earn a commission from partner links at no extra cost to the traveler; every `book_url` carries `ref=mcp-ai` and routes through `seamtrip.com/go/<partner>` (12go, stay22, tripcom, viator, elaro).
- **No booking and no payment.** Nothing is booked through the server; `booking_links` only builds partner URLs.
- **`check_connection` defaults to a 60-minute delay allowance** (schema min 15, max 360). The verdict is for that allowance; pass `delay_minutes` to test a different lateness.
- **Two countries are announced but not planned.** India and China appear only in the `coming_soon` field; the tool says "not planned yet".

## Where this earns its place

The catalog has flight search ([Flight Scout MCP](/hermes/mcp/servers/external/flight-scout-mcp/), [Google Flights MCP](/hermes/mcp/servers/external/google-flights-mcp/)), a tour operator's booking back office ([TripWorks MCP](/hermes/mcp/servers/external/tripworks-mcp/)) and guided-tour seat listings ([See Sight Tours MCP](/hermes/mcp/servers/external/see-sight-tours-mcp/)). None of them answers the multi-modal ground question: every bus, train, ferry and speedboat between two Asian stops with typical times, prices, and whether the connection survives a 14:30 landing. This is the first guide in the tree for that class: an Asia-wide trip planner with timetables.

An operator planning a multi-country itinerary, a travel agency checking a connection, or anyone comparing ferry against flight time and cost can ask once and get the options with the numbers beside them.

## Limits

- **Asia only.** 17 countries; India and China are listed as coming soon, not planned.
- **Read-only.** Seven read tools; nothing books, pays or changes an account.
- **39 output languages** are exposed on the place tools (`lang` enum from en to bg), default English.
- **No API key and no account** were needed for any of the seven tools.

## FAQ

### Do I need an API key to call SeamTrip?

No. All seven tools answered with no credential on protocol **2025-06-18**; the endpoint has no authentication challenge.

### Will it tell me whether I can still catch a ferry after my flight lands?

Yes - that is `check_connection`. It takes the airport, landing date and local landing time, adds 2 h for immigration and bags, and returns a verdict (`not_today` in a BKK 14:30 to Koh Tao test), how many onward ways remain, the effect of a delay, and a next-morning plan B. The default delay allowance is 60 minutes.

### How many countries and destinations are covered?

**17** countries and **104** destinations: Thailand 21, Vietnam 10, Japan 10, Indonesia 8, Philippines 8, Taiwan 7, Laos 6, Sri Lanka 6, South Korea 6, Maldives 4, Nepal 4, Cambodia 4, Malaysia 3, Bhutan 3, Hong Kong 2, Singapore 1, Macau 1.

### Does it book or take payment?

No. `booking_links` and `plan_trip` return partner URLs (12go, stay22, tripcom, viator, elaro) prefilled with dates; the server states it does not sell or take payment and may earn a commission from the partner at no extra cost.

### Are the prices live?

No. The response marks every option `times_confirmed_with_operator: false` and the data note says these are typical schedules and prices, each time local where it happens; the partner page shows live times, seats and price before payment.

## Related guides

- [Flight Scout MCP - Hidden-City and Live Flight Search](/hermes/mcp/servers/external/flight-scout-mcp/)
- [Google Flights MCP - Real-Time Fare Search](/hermes/mcp/servers/external/google-flights-mcp/)
- [TripWorks MCP - Tour Operator Bookings and Manifests](/hermes/mcp/servers/external/tripworks-mcp/)
- [See Sight Tours MCP - Guided Tours With Live Seats](/hermes/mcp/servers/external/see-sight-tours-mcp/)
