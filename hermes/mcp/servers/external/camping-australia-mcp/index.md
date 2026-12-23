---
title: "Camping Australia MCP - Campsites, Weather, Toilets"
description: "Keyless MCP server over Australian campsites: 22 tools for search, weather, public toilets, campervan prices and the gear shop."
category: "Travel / Outdoor"
stars: "0 (remote Streamable HTTP, keyless; 11 keyless tools, all 11 driven, 3 sign-in tools probed)"
added: 2026-12-22
source: "the mcp.so feed card /servers/camping-australia (stamp 12/23/2026, 02:50 AM UTC) on the December 22, 2026 evening sweep; https://mcp.campingaustralia.com.au/mcp driven 2026-12-22 over a keyless 2025-06-18 initialize, tools/list (22 tools) and twenty-five tools/call requests covering all eleven keyless tools and three sign-in refusals; campingaustralia.com.au/apps/campsite-explorer and the official registry au.com.trip-planner/camping-australia read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, camping, australia, travel, weather, campervan, toilets, keyless, remote]
last_updated: "2026-12-22"
---

# Camping Australia MCP

**Campsite directories are usually a web page and a map. This server puts the directory, the 14-day forecast, the public toilet map, live campervan hire prices and the gear shop behind 22 MCP tools, with the read side open to any client and no key.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.campingaustralia.com.au/mcp
Server:        camping-australia, version 1.6.1, title "Camping Australia"
Protocol:      2025-06-18
Auth:          none for 11 tools; OAuth sign-in for 11 booking and ride-route tools
Tools:         22
Website:       https://campingaustralia.com.au/apps/campsite-explorer
Registry:      au.com.trip-planner/camping-australia 1.6.1 isLatest (1.3.0 and 1.4.0 July, 1.6.0 Nov 21, 1.6.1 Nov 22)
Listed on:     the mcp.so feed card /servers/camping-australia
```

## The handshake, measured

`initialize` answered **200** keyless on protocol **2025-06-18** as **camping-australia** version **1.6.1**. `tools/list` returned **22** tools. The server description names the coverage and the rule: campsites, caravan parks and free camps across Australia, the United States (federal, BLM and national-forest campgrounds), Canada, New Zealand, Argentina and Chile, and "Pass country='US', 'CA', 'NZ', 'AR', 'CL' or 'AU' to search_campsites; results never mix countries."

**Eleven tools are keyless** and were all eleven driven. **Eleven are sign-in gated**: seven booking tools (`bk_search_operators`, `bk_operator_availability`, `bk_cart_add`, `bk_cart_checkout`, `bk_cart_guest`, `bk_cart_promo`, `bk_search_content`) and four ride-route tools (`list_ride_routes`, `get_ride_route`, `import_ride_route`, `delete_ride_route`). Three of the gated tools were called and each returned **HTTP 401** with JSON-RPC `-32001`: "Sign-in required: this tool needs a Camping Australia account. Start the OAuth sign-in flow and retry the call."

## The 22 tools

| Group | Tools | Access |
|---|---|---|
| Campsites | `search_campsites`, `get_campsite_details`, `get_regions`, `get_features`, `get_accommodation_types` | keyless |
| Weather and toilets | `get_weather_forecast`, `find_nearest_toilets` | keyless |
| Campervans | `search_campervans`, `get_campervan_booking_link` | keyless |
| Gear shop | `search_products`, `recommend_gear` | keyless |
| Booking | `bk_search_operators`, `bk_operator_availability`, `bk_cart_add`, `bk_cart_checkout`, `bk_cart_guest`, `bk_cart_promo`, `bk_search_content` | sign-in |
| Ride routes | `list_ride_routes`, `get_ride_route`, `import_ride_route`, `delete_ride_route` | sign-in |

## Driven: all eleven keyless tools

- `get_regions` returned **72** regions across all eight states and territories, with per-region entity counts that sum to **7,473**; the largest is North Coast of NSW at **372**. The website's app page says "5,000+ campsites", so the 7,473 is a sum of region assignments rather than a distinct listing count.
- `search_campsites` **Jervis Bay**, state NSW, returned **1** listing: **Jervis Bay Holiday Park**, id **4073**, Woollamia NSW, 27 features, with a booking URL. **Kangaroo Island** returned three results that included a tour operator, a motel and a wool mill, so the index is a tourism directory rather than campsites only. **country: US**, query **Yellowstone**, returned **2** of **17**, including Yellowstone Group Campground (a recreation.gov image) tagged UT. Features filter **["Free Camping"]** returned Coleambally Club Free Camping (NSW) and Whitewell Tank Free Camping Area (SA).
- `get_campsite_details` **4073** returned the full record: 785 Woollamia Road, Woollamia NSW 2540, phone (02) 4441 5046, coordinates **-35.02319, 150.660767**, 27 features, a gallery and a Bookeasy booking link.
- `get_accommodation_types` **4073** returned an empty list, although the same listing's features include Cabins, Caravans and Tent Site.
- `get_weather_forecast` by **campsite name** resolved to **-35.02319, 150.660767**, timezone Australia/Sydney, and **14** daily rows. For **2026-12-23**: Thunderstorm with slight hail, max **32.2** C, min **17.7** C, rain chance **100%**, **11.8** mm, wind **24.7** km/h, UV **8.6**, sunrise 05:40, sunset 20:11. **2026-12-24**: thunderstorm, **20.6 / 15.1** C, **17.3** mm. **2026-12-28**: mainly clear, **25.2 / 17.6** C, **2%** rain.
- `find_nearest_toilets` at **-35.0985, 150.6910** within **3** km returned **3** sites from the **National Public Toilet Map (CC BY 3.0 AU)**: Hyams Beach Playground at **0.22** km (6am-8pm, wheelchair accessible, baby change, sanitary disposal, unisex), Hyams Beach Boat Ramp at **0.25** km (24 hours) and Hyams Beach South at **0.59** km. Each carries a walking or driving directions link, and the response notes distances are straight-line.
- `search_products` **tent**, limit 3, returned **3** of **3**: a Vango Heddon 100 at **$318.99** (compare-at **$399.00**, 10 in stock), and two Instahut gazebos at **$120.90** and **$117.90**. `recommend_gear` for the Jervis Bay listing returned a 60L upright freezer at **$290.90** first, then a poncho and a rib rack.
- `search_campervans` **Melbourne**, 2027-02-01 to 2027-02-05, returned **98** offers, `cheapest_aud` **312**, `rental_days` **5**; the first offer is Jucy Rentals Crib Plus, sleeps 4, seats 5, four_wd true, with a DriveAway booking link. Sydney 2027-01-15 to 01-22 returned offers from **AUD 581** over 8 rental days.
- `get_campervan_booking_link` returned a DriveAway quote URL for the city and dates without a search, defaulting `driver_age` to 35 and `passengers` to 2.

## Recorded defects

- **`get_features` returns dirty user-entered strings.** The feature list is dominated by CUSTOM entries such as an empty name, a lone `"` character, `"ChIldren's play facility"` and `"Gate isn't locked. It just looks like it."` A `feature_type` of `AMENITY` returned an empty list, so the documented category filter does not match the vocabulary the tool emits.
- **`recommend_gear` is loosely tied to the listing.** For a caravan park with swimming, boat ramp and camp kitchen, the first suggestion was an upright freezer.
- **`entity_type` is empty on every result**, so the listing type has to be inferred from features and descriptions.
- **Ratings are null on every listing read.**

## Where this earns its place

The catalog holds one camping guide, [American Adventurer Camps](/hermes/mcp/servers/external/american-adventurer-camps-mcp/), which covers **19,286** United States public-land camp records. This is the first guide for **Australia**, and the first that combines the campsite directory with the weather forecast, the national public toilet map, live campervan hire pricing and a gear shop in one endpoint. The registry carries four releases since July 2026, the newest **1.6.1** on **22 November 2026**, and the server description names six countries.

Trip planning in Australia is a real operator problem: distances between stops are long, free camps are the majority of inland sites, and a toilet map and a forecast decide whether a stop is usable.

## Limits

- **Eleven of 22 tools need an account.** The live-booking cart and the saved ride routes are behind OAuth sign-in; the three gated tools probed returned 401.
- **Data quality.** Feature strings are user-submitted and unsanitised; ratings are null; accommodation types came back empty for a caravan park.
- **Shop-coupled.** `search_products` and `recommend_gear` return Camping Australia store inventory with prices and stock, so the gear half is a storefront.
- **Coverage beyond Australia.** The US, Canada, NZ, Argentina and Chile searches return campsite directories; the toilet map and weather resolve for Australian coordinates.

## FAQ

### Do I need an API key to search campsites?

No. All eleven read tools, including campsite search, weather, toilets, campervans and product search, answered keyless.

### Which countries does it cover?

Australia is the home market; `search_campsites` accepts country **US**, **CA**, **NZ**, **AR**, **CL** or **AU**, and results do not mix countries.

### Can an agent book a campsite or campervan?

Not without an account. The booking tools are sign-in gated with OAuth. The keyless campervan tools return live prices and a booking link, and the campsite detail records carry a booking URL.

## Related guides

- [American Adventurer Camps MCP - 19,286 Public-Land Camps](/hermes/mcp/servers/external/american-adventurer-camps-mcp/)
