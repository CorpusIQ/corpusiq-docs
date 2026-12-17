---
title: "Stymie Golf MCP - 26,837 Courses, Scorecards and Deals"
description: "Twelve keyless tools over 26,837 golf courses: scorecards, nearby course search, trip planning, equipment specs and fresh deals."
category: "Data & Analytics"
stars: "listing via chatmcp/mcpso issue #10041 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #10041 (Stymie Golf, December 16, 2026 evening sweep); https://mcp-production-680d.up.railway.app/mcp initialized and driven keylessly on 2026-12-16 with tools/list and twelve tools/call requests"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, golf, sports, travel, data, keyless]
last_updated: "2026-12-16"
---

# Stymie Golf MCP

**Golf course data is scattered across club sites, tee-sheet providers and scorecard PDFs. Stymie Golf puts a structured catalog of 26,837 courses behind twelve keyless tools: course search by place, hole-by-hole scorecards, architects, a state leaderboard, equipment specs, deals and an ordered trip builder.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp-production-680d.up.railway.app/mcp
Auth:          none, read-only and keyless
Tools:         12 (search_courses, get_course, get_scorecard, get_architect, get_leaderboard, search_tee_times, search_stymie, search_equipment, find_nearby_courses, build_golf_trip, get_deals, get_data_coverage)
Protocol:      2025-06-18 at initialize
Server:        stymie-golf 2.1.7 (title Stymie Golf)
Category:      Data & Analytics
```

## The handshake, measured

`initialize` answered **200** keylessly and stateless, with no session id, as **stymie-golf 2.1.7** on protocol **2025-06-18**. `tools/list` returned **12** tools with JSON schemas. The server instructions name nine countries (US, UK, Canada, Australia, New Zealand, Ireland, Portugal, Mexico and the Dominican Republic) and 26,000+ courses, and ask the caller to cite the returned canonical Stymie URLs.

## Twelve tools

| Tool | What it needs | What it answers |
|---|---|---|
| `get_data_coverage` | none | Live counts for courses, scorecards, logos, architects, equipment and current deals |
| `search_courses` | optional `query`, `state`, `city`, `zip`, `location`, `country`, `distance_miles`, `type`, `holes`, `page`, `limit` | Named courses or a filtered directory |
| `find_nearby_courses` | `location` (optional coordinates, radius, access, holes) | Courses ranked by straight-line distance with matched tee data |
| `build_golf_trip` | optional `location`, `access`, `holes`, `number_of_courses`, `distance_miles` | An ordered trip of 1 to 4 courses |
| `get_course` | `slug` | Full course record |
| `get_scorecard` | `slug` | Every tee set with hole-by-hole par, yardage and stroke index |
| `get_architect` | `name` or `slug` | Bio, Wikipedia link and every course they designed |
| `get_leaderboard` | `state` (optional `category`, `limit`) | Hardest or easiest courses by slope |
| `search_tee_times` | `slug` (optional `date`, `players`) | Direct club booking link, or a not-available status |
| `search_stymie` | `query` | Cross-search over courses, equipment, architects and site tools |
| `search_equipment` | `query` (optional `category`, `limit`) | Current golf balls, drivers, putters, rangefinders and launch monitors |
| `get_deals` | optional `category`, `limit` | Sale offers checked in the last 48 hours |

## What it returned, driven

**Coverage.** `get_data_coverage` at **2026-12-17T04:05:34.249Z** returned **26,837** courses, **17,714** scorecards, **5,476** courses with logos, **3,430** architects, **110** golf balls, **42** drivers, **119** putters, **40** rangefinders, **38** launch monitors and **4** current deals.

**Nearby and trips.** `find_nearby_courses` on `Scottsdale, AZ` at 10 miles returned Starfire Golf Club **1.1** miles away (public, 18 holes, par **62**, executive, 4,134 to **4,500** yards, architect Arnold Palmer, 1953, max slope **109**, booking URL on file) and McDowell Mountain Golf Club **2.2** miles away (par **72**, regulation, 4,024 to **6,941** yards, max slope **133**). `build_golf_trip` on the same place with `number_of_courses: 2` and `distance_miles: "20"` returned the two courses in visit order with a `distance_miles` enum error when given the integer **15** instead.

**A scorecard.** `get_scorecard` on the Starfire slug returned `scorecard_complete: true` with two tee sets: Palmer (men, course rating **62.7**, slope **109**, **4,500** yards, par **62**) and White (women, **63.3**, **110**, **4,134** yards, par **62**), each with all **18** holes carrying par, yardage and stroke index (hole 7, stroke index 1, par 4, 369 yards; hole 16, index 18, par 3, 105 yards).

**Lists and lookups.** `get_leaderboard` for Arizona `hardest` returned Ridge Canyon Course at La Paloma Country Club (Tucson, resort, slope **151**), Desert Mountain Renegade Golf Course (Scottsdale, private, **150**) and Desert Forest Golf Club (Carefree, private, **149**). `search_courses` on `Pebble Beach` returned Pebble Beach Golf Course and the Peter Hay Par Three Course. `search_stymie` on `pebble` returned three courses. `get_architect` on `Arnold Palmer` returned **70** courses across **27** states, the 1929 to 2016 biography and a Wikipedia image. `search_tee_times` on Starfire returned `status: "not_available"` with `direct_booking_available: true` and the course's own booking URL: Stymie states it does not check live tee-time slot inventory.

**Equipment and deals.** `search_equipment` on `Cobra` returned the KING TEC Mini at **$479** MSRP and the OPTM LS at **$599**. `get_deals` returned two Cobra drivers at **$399** against a **$599** list price (**33.4%**) checked `2026-12-16T09:17:31Z`, with a commission disclosure and a 48-hour freshness rule. A `driver` query without a brand returned no products, and the `category` filter alone is rejected because `query` is required.

## Limits, measured

- **Tee times are a link, not an inventory.** `search_tee_times` returned `not_available`; the server holds the course's booking URL and says it does not check live slots.
- **Equipment search needs a brand or model word.** `search_equipment` on `driver` returned zero products while the coverage count names **42** drivers; `Cobra` returned two. The schema requires `query`, so a category-only call is refused.
- **The trip radius is an enum.** `distance_miles` accepts 5, 10, 20, 25 or 50 only; **15** was rejected by input validation.
- **Only four deals were live at the read.** The deals tool returned 4 offers, all checked within 48 hours, with affiliate links and a commission disclosure.
- **Read-only.** All 12 tools are lookups. `build_golf_trip` computes an ordered list; it books nothing.
- **Scorecard coverage is partial.** **17,714** scorecards against **26,837** courses (about two in three); some courses answer `scorecard_available: false`.

## Where this earns its place

The catalog carries [Golf Intelligence MCP](/hermes/mcp/servers/external/golf-intelligence-mcp/), a credential-metered server (client credentials, credits per lookup, Personal **$49**, Starter **$399** a month) over a proprietary course-mapping dataset. Stymie Golf is the second golf guide and the keyless one: twelve tools covering course search, **17,714** scorecards, a state slope leaderboard, equipment specs, deals and a trip builder, with no key, no account and no credit meter. The gap is named in the tools themselves: no live tee-time inventory, and equipment search wants a brand or model word.

## Frequently asked

### Is it free and keyless?

Yes. `initialize`, `tools/list` and every tool call in this pass answered **200** with no key, account or OAuth step; the submission describes it as public, read-only, keyless and free.

### Does it return live tee times?

No. `search_tee_times` returns `not_available` and a direct link to the course's own booking page; Stymie states it does not check live slot inventory or take a booking fee.

### How many courses and scorecards does it cover?

**26,837** courses and **17,714** scorecards at the read, across nine countries, plus **3,430** architects, **5,476** course logos and **349** equipment records (110 balls, 42 drivers, 119 putters, 40 rangefinders, 38 launch monitors).

### Why did an equipment search return nothing?

`search_equipment` matches brand and model text and requires a `query`. `driver` returned zero products; `Cobra` returned two drivers. Use the model or brand name.

### How do I connect it?

```json
{
  "mcpServers": {
    "stymie-golf": {
      "url": "https://mcp-production-680d.up.railway.app/mcp"
    }
  }
}
```

No header, key or OAuth step is required. The submission also names `https://stymie.golf/mcp` as a docs reference.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Golf Intelligence MCP - Golf Course Data for AI Agents](/hermes/mcp/servers/external/golf-intelligence-mcp/)
- [MCP Server Discovery - December 16, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december16-2026-evening)
