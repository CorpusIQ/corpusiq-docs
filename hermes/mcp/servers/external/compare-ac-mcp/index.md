---
title: "compare.ac MCP: Retail Prices That Carry the Day They Were"
description: "13 keyless tools over US air conditioners, heat pumps, heaters, purifiers and dehumidifiers, where every price names its store and the date it was checked, and the sizing and tax-credit maths come attached."
category: "Commerce & Product Data"
stars: "n/a (hosted; keyless, read-only)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9586 and the mcp.so feed card of 2026-12-11; POST initialize, tools/list and four tools/call requests on https://compare.ac/api/mcp?client=mcpso read 2026-12-11 between 23:45Z and 23:59Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, commerce, pricing, hvac, product-data, energy-star, tax-credit, keyless, read-only, remote-mcp]
last_updated: "2026-12-11"
---

# compare.ac MCP

**A price without a date is a rumour.** Ask an assistant what a heat pump costs and it will answer from training data that was stale before it was published. compare.ac reads US retailer feeds daily and returns each price with the store that charges it and the day it was verified, plus the room-sizing arithmetic and the tax-credit status that decide which unit is actually the right purchase.

```text
Server type:   Remote, Streamable HTTP (stateless JSON-RPC)
Endpoint:      https://compare.ac/api/mcp?client=mcpso
Auth:          none (free, public, read-only)
Tools:         13
Protocol:      2025-06-18
Server:        compare-ac 1.1.0
Scope:         US retail only: ACs, mini-splits, heat pumps, space heaters,
               air purifiers, humidifiers, dehumidifiers, filters
```

## The handshake, measured

`initialize` answered **200** with no credential as **compare-ac 1.1.0**, and the server's own instructions set the frame before any tool call: prices are read daily from the stores' own feeds, and room sizing follows the ENERGY STAR chart. `tools/list` returned **13** tools, all read-only.

## What it returned, driven

**A room, sized and shopped in one call.** `find_air_conditioners` with `room_sq_ft: 350` returned **164** matching units, `recommended_btu: 8000`, and a cheapest-first list where the first row is a TCL H8W24W 8,000 BTU window unit at **USD 199.97** from **Electronic Express**, `price_checked: "2026-12-11"`, `fits_room: "yes"`, with the product page attached. Second is an LG LW8024RSM 8,000 BTU window unit at the same capacity. The answer to "what should I buy for this room" arrives as a size and a price on the same day, not as a brand opinion.

**A category search, priced at the store.** `search_hvac_prices` on `"heat pump"` returned **95** matches, led by a Keystone KSTAW08INV-HC 8,000 BTU window unit with heat at **USD 599.99** and a Pioneer Diamante Essenza 11,500 BTU mini-split at **USD 664.00**, both from Sylvane and both stamped **2026-12-11**. The response also hands back the calculator routes for mini-split sizing, the 25C credit and crawlspace dehumidification, so the next question is a link rather than a guess.

**A tax credit, refused honestly.** `check_25c_tax_credit` on an **USD 8,000** project installed in **2026** returned `federal_25c_eligible: false` and `federal_25c_credit_usd: 0`, with the reason stated in full: under Public Law **119-21** (OBBBA, signed July 4, 2025) the federal Section 25C credit terminated for heat pumps placed in service after **December 31, 2025**, while state and utility rebates remain active. It then priced the remaining programme: an estimated state rebate of **USD 500** on a **USD 7,500** net cost, and confirmed the unit clears the high-efficiency threshold of **SEER2 >= 16.0** and **HSPF2 >= 8.5**. Most sources in wide circulation still quote 25C as live. This one does not.

**A model it does not carry, said plainly.** `get_air_conditioner` on `LW1022RD` returned `found: false` with the note that compare.ac holds no US unit by that model number or name, and two next steps: the number printed on the unit or its box, or `find_air_conditioners`. A clean miss with a route forward is worth more than a plausible guess.

## The rest of the surface

`size_air_conditioner` and `btu_mini_split_sizing_calculator` do the BTU arithmetic from floor area, ceiling height, US climate zone, insulation grade and room count; `find_space_heaters`, `find_air_purifiers`, `find_humidifiers` and `find_dehumidifiers` filter by the specification that matters for each appliance (tip-over shutoff and voltage for heaters, True HEPA and ozone risk for purifiers, pints per day and ENERGY STAR for dehumidifiers, pump or no pump); `get_appliance` looks up any of them by model or brand and name; `get_air_conditioner` does the same for cooling; and `find_replacement_filter` looks up OEM filters and humidifier wicks by appliance model or part number.

## Why it is in this catalog

It is a small, complete example of the shape that business data is taking: a vertical nobody would call exciting (room air conditioning), covered with the two fields that make a price usable, the store and the date, plus the regulatory status that changes the total. The same pattern, applied to a supplier catalogue or a competitor's product feed, is what a business operator is actually asking an assistant for when they ask what something costs today. The `checked` field is the design decision worth copying.

## Limits

US retail, household appliances only, one vertical. Prices are the tracked stores' own feed prices, so a marketplace seller outside that set will not appear. The 25C answer is rule logic and not tax advice, and the state rebate figures are marked estimates. Model-number lookup depends on the number being printed on the unit or its box, and a miss is returned as a miss rather than a nearest match.
