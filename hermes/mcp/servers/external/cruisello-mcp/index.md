---
title: "Cruisello MCP - Cruise Fares With a Price History"
description: "Fourteen keyless tools over 8,964 sailings, with fare history per cabin class and entry rules per passport."
category: "Data & Analytics"
stars: "n/a (closed product, no public repository; the endpoint reports com.cruisello/pilotfish 1.2.0 and the registry record is com.cruisello/pilotfish)"
added: 2026-11-30
source: "mcp.so queue filing #8449 (2026-11-30T13:07Z) and the official registry record com.cruisello/pilotfish; keyless initialize, tools/list and eight tools driven on https://cruisello.com/mcp 2026-11-30; fare history, itinerary, entry rules and line ratings all read the same day"
relevance: "★★★"
tags: [travel, cruise, fares, price-history, itinerary, visa, remote-mcp]
last_updated: "2026-11-30"
---

# Cruisello MCP

**Most travel MCP servers search inventory and stop at a price. Cruisello keeps the price over time. The server carries 8,964 sailings across the major lines, returns fares per cabin class with the timestamp of the last check, and exposes a price-history series per cabin that starts as far back as July 2026. It answered keylessly, so the numbers below are what the endpoint returned, not what a brochure says.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://cruisello.com/mcp
Server:        com.cruisello/pilotfish 1.2.0, protocol 2025-06-18
Auth:          none (read-only, no sign-in)
Tools:         14 (search, detail, price history, deals, comparisons,
               port guides, entry requirements, back-to-back, feedback)
Currency:      EUR by default, USD and other currencies on request
Freshness:     every fare carries pricesCheckedAt
Note:          GET /mcp answers 405; the route speaks POST and only POST
```

## What the server answered without a key

A keyless `initialize` returned **200** on protocol **2025-06-18** naming `com.cruisello/pilotfish`, version **1.2.0**, with an instructions string that sets the expectation correctly: *"pricesCheckedAt gives when each fare was last checked. Prices are per person for the stated guest count (default 2)"*.

A keyless `tools/list` returned **14** tools. The set is a complete research loop rather than a search box: `search_cruises`, `get_cruise_details`, `get_price_history`, `find_deals`, `compare_cruises`, `compare_cruise_lines`, `compare_ships`, `get_port_guide`, `get_port_calls`, `get_entry_requirements`, `find_back_to_back_cruises`, `find_my_cruise`, `list_search_options` and `send_feedback`.

## Search, and what a fare actually contains

A bare `search_cruises` with `limit: 3` returned **8,964 matching routes** and three sailings, each with fare, cabins and a check timestamp. Narrowing to Alaska with a June to August 2027 departure window returned `totalCount: 84` and a structured page with a `resultsPageUrl`, so a result can be handed back as a link a person can open.

One sailing in that set is **`PCL-KP-20270821-7`**, *Thundering Ice Walls - Skagway & Glacier Bay*, Princess Cruises on Crown Princess, **2027-08-21 to 2027-08-28, 7 nights**, Whittier to Vancouver, calling at Hubbard Glacier, Glacier Bay, Skagway, Juneau and Ketchikan. The fare came back at **658 EUR per person inside** for two guests, which is **94 EUR a night**, with a USD alternate of **669 EUR-equivalent** stated separately (`fares: [{EUR 658}, {USD 669}]`), and a booking URL that carries the attribution parameters.

`get_cruise_details` adds the operational layer an agent needs to answer a real question: a day-by-day itinerary with arrival, departure and **all-aboard** times, where all-aboard is stated as departure minus **30 minutes**. Day 1 Whittier departs 20:30, all aboard 20:00; Day 4 Skagway arrives 05:30 and departs 20:45 with all aboard 20:15; Day 8 Vancouver arrives 07:30. It also returns the ship: Crown Princess, built **2006**, up to **3,080 guests** on 18 decks, **11 restaurants**, 7 of them included.

## The price history is the differentiator

`get_price_history` for the same sailing returned a series per cabin class, tracked since **2026-07-26**.

| Cabin | Current | Lowest | Highest | Change since first seen |
|---|---|---|---|---|
| Inside | 658 EUR | 658 on 2026-11-25 | 765 on 2026-08-20 | -11.9% |
| Oceanview | 899 EUR | 650 on 2026-09-02 | 911 on 2026-11-10 | +17.1% |

That table is the argument for the server. The two cabin classes moved in **opposite directions** over the same four months: inside fell about 12 percent while oceanview rose about 17 percent, and the oceanview low of 650 sits well under today's 899. A single "from" price captures neither. The inside series shows ten dated points, from 747 in July through 765 in August, 722 in September, 765 again on 2026-11-10, and 658 on the last two reads.

`find_deals` ranks drops the server recomputes hourly. A Caribbean call returned **`RCL-JEWEL-20270415-4`**, *Quick Salsa - Cozumel & Riviera Maya*, Jewel of the Seas, 4 nights from Tampa, at **284 EUR** against a **previousLowPricePerPerson of 378**, a drop of **94 EUR or 24.9 percent**, with `pricesCheckedAt: 2026-11-30T12:10Z`. The three figures agree with each other: 378 - 94 = 284, and 94/378 = 24.9 percent.

## Comparisons that carry their method

`compare_cruise_lines` returned a **rating out of 10** with factor scores attached, not just a star. Royal Caribbean scored **7.9** at **rank 5 of 14 rated lines**, with factors `panel 0.625, space 0.5436, water 1, ashore 0.4, awards 0.6127, hygiene 0.7895, condition 0.6953, inclusions 0`. The same record carried **31 ships**, **3,235 upcoming sailings**, headquarters Miami and its newest and largest ships both at **248,663 gross tonnage**. Carnival scored **7.5** on the same scale. A reader can see that "inclusions 0" and "ashore 0.2" are what hold a line back, which is more useful than a rank alone.

`compare_ships` returns restaurant counts split by what costs extra: Norwegian Breakaway carries **15 restaurants, 7 included and 8 at extra cost**, with the names and the suite-only flag on each. `get_entry_requirements` takes a passport and a sailing and returns per-country status with the official source. A US passport on that Alaska sailing returned the United States as `home` and Canada as **`visa_free`, maxDays 180**, sourced to the Canadian immigration page and the US State Department advisory, with a `checkedAt` of **2026-02-18**.

The most confidence-building behaviour was a refusal. `get_port_guide` for Cozumel returned a planning basis of *"typical 9 h call"* with the instruction *"Do not state an all-aboard time; ask for the ship's arrival and departure."* A server that tells a model not to invent a deadline is doing the work that matters.

## Where the evidence is thinner than it looks

**`context` is declared required and is not enforced.** `search_cruises`, `list_search_options` and every other tool list `context` in `required`, yet calls without it answered **200** with full results. Either the field is optional in fact or it defaults silently; a client that validates against the schema and a client that ignores it behave differently against the same server.

**One entry-rules timestamp is nine months old.** The Canada status carried `checkedAt: 2026-02-18` while the fares were checked the same morning. Visa rules change; that field is the one to re-read before a booking decision, not the price.

**Currency defaults to EUR.** The instructions say the guest count defaults to two, and the prices came back in EUR with a USD alternate on the sailing record. A reader comparing to a US site should pass the currency rather than convert after the fact.

**A booking URL is not a purchase.** The `bookingUrl` carries an affiliate parameter and the server is explicit that it returns fares, not availability locks. Nothing here reserves a cabin.

## Where this fits for an operator

The catalog carries travel surfaces (flight data, hotel booking) and, until this entry, no cruise surface at all: a search for "cruise" across the catalog index returned nothing. That gap is the point, because cruise pricing is the corner of travel where the same cabin resells at four different prices in a quarter. For a travel agent, a concierge operator or a group-travel planner, the useful sequence is `search_cruises` for a window, `get_price_history` on the two or three candidates, `get_entry_requirements` per passport, then `get_port_guide` for the day ashore. The server supports all four steps keylessly, which means the answer can be assembled before anyone logs in anywhere.

### Can I trust the fare at the moment I read it?

You can date it. Every fare carries `pricesCheckedAt`, and the Alaska and Caribbean reads on 2026-11-30 both stamped the same day, 14:00 UTC and 12:10 UTC respectively. The history then tells you whether today's number is high or low for that cabin.

### Does it know what a passport needs?

It knows what it last checked. `get_entry_requirements` returns a status per country with the official source links and its own `checkedAt`, which on the Canada record read 2026-02-18. Treat the status as a lead and the timestamp as the reason to confirm.

### Is anything behind a paywall?

No. All 14 tools listed keylessly and eight were driven on 2026-11-30 with no account. The commercial layer is the booking link, not the data.
