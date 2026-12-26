---
title: "China Trip Team MCP - Visa-Free Entry and Itinerary"
description: "Keyless MCP for China travel: visa-free and 240-hour transit rules by passport, 12306 rail-paced itineraries and source-checked travel guides."
category: "Travel"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-26
source: "mcp.so submission queue issue #10761 (China Trip Team, com.chinatripteam/china-travel-planner); POST initialize, tools/list and 8 tools/call requests on https://chinatripteam.com/mcp read 2026-12-26 between 17:05Z and 17:20Z; vendor site https://chinatripteam.com/ answered 200 at 49,922 bytes; official registry com.chinatripteam/china-travel-planner 1.0.0 published 2026-12-26T10:16:37Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, travel, china, visa, visa-free, transit, rail, keyless]
last_updated: "2026-12-26"
---

# China Trip Team MCP

**China's entry rules change by policy notice, not by timetable. China Trip Team answers whether a passport enters mainland China visa-free or by the 240-hour transit rule, builds multi-city rail itineraries against 12306 fastest times, and returns source-checked travel guides with the date each was verified.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://chinatripteam.com/mcp
serverInfo:    china-trip-team 1.0.0, title "China Trip Team", protocol 2025-06-18
Auth:          None (free, no sign-in)
Tools:         3
Registry:      com.chinatripteam/china-travel-planner 1.0.0 (published 2026-12-26T10:16:37Z)
Vendor site:   https://chinatripteam.com/
Listed via:    mcp.so submission queue issue #10761
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **china-trip-team** **1.0.0**, `title: "China Trip Team"`, with no instructions string. A keyless `POST tools/list` answered **200** with **3** tools. The official registry record `com.chinatripteam/china-travel-planner` **1.0.0** is active, published **2026-12-26T10:16:37Z**, with the remote at the same endpoint.

## The three tools

| Tool | Required | What it answers |
|---|---|---|
| `check_china_visa_entry` | `passport` | Whether an ordinary passport gets the mutual or unilateral 30-day visa-free entry, or only the 240-hour visa-free transit, with the conditions and the date verified |
| `build_china_itinerary` | `stops` | A day-by-day multi-city route over eight supported cities with 12306 fastest rail legs and moving-day pacing |
| `lookup_china_travel_guide` | `query` | Source-checked guides on payments, halal food, layovers and regional routes, each with its verification date |

## What a call returns

- **`check_china_visa_entry` on `France`** returned "can enter mainland China visa-free for up to 30 days per visit, under China's unilateral visa-free policy", running **to 31 December 2028**, allowed purposes (business, tourism, family visits, exchange visits, transit) and the arrival-card rule; `last_verified` **2026-12-01**.
- **`check_china_visa_entry` on `Singapore`** returned **Mutual visa exemption**, in force since **9 February 2024**, up to 30 days.
- **`check_china_visa_entry` on `United States`** returned **240-hour visa-free transit only**, with four conditions: ordinary passport valid 3 months, confirmed onward ticket to a third country within **240** hours, entry at one of **65** designated ports across **24** provinces and municipalities, and stay inside the permitted area. The clock starts at **0:00** on the day after entry.
- **`build_china_itinerary`** with stops Beijing 4 nights, Xi'an 2 nights, Chengdu 3 nights returned "10 days (9 nights, 3 cities, 2 moving days (1 long))", a day-by-day list, and rail legs **Beijing → Xi'an 4 h 10 min** (direct) and **Xi'an → Chengdu 3 h 5 min** (direct).
- **`build_china_itinerary` without `stops`** returned `isError: true` naming the required shape and the eight supported cities: beijing, shanghai, xian, chengdu, chongqing, hangzhou, guilin, zhangjiajie.
- **`lookup_china_travel_guide` on `Alipay`** returned the payments guide: foreign cards linkable to Alipay and Weixin Pay, Southeast Asian wallets (Touch 'n Go, GCash, TrueMoney, DBS PayLah!, OCBC), the 1 February 2026 rule on renminbi cash, `verified_at` **2026-11-04**.
- **`lookup_china_travel_guide` on `halal`** returned the China halal itinerary guide (Beijing Niujie, Xi'an Muslim Quarter, Ramadan 2027 expected 8 February), `verified_at` **2026-11-04**.

## Where the answers come from

The submission and site cite official **MFA/NIA** immigration notices and **China Railway 12306** rail times; each guide carries a `verified_at` date and a URL on `chinatripteam.com/guides/`. The server's `limitations` field says the rules apply to **ordinary passports for mainland China only** (Hong Kong, Macao and Taiwan excluded) and tells the caller to confirm with the Chinese embassy because policies can change.

## Why this earns its place

The catalog has [HOF Migration](/hermes/mcp/servers/external/hof-migration-mcp/) for migration route costs and [SeamTrip](/hermes/mcp/servers/external/seamtrip-mcp/) for door-to-door Asian routes, and China-specific data servers for A-share filings and supplier checks, but **no China entry-rules checker**. The 240-hour transit conditions, the 30-day unilateral policy end date and the passport-by-passport category are the facts a traveller or business visitor asks an assistant, and the server answers them with a verification date.

## Recorded defects and caveats

- **No server instructions string.** `initialize` carries no `instructions`; callers rely on tool descriptions.
- **`build_china_itinerary` needs a `stops` array** of `{city, nights}`; a call with other keys returns a helpful `direct_answer` and `isError: true` rather than guessing.
- **Only eight cities are supported** and the tool says so when the input fails.
- **Mainland China only.** The tool excludes Hong Kong, Macao and Taiwan and says policies can change.
- **Guide verification dates are November 2026.** `verified_at` was `2026-11-04` on the two guides driven; the visa `last_verified` was `2026-12-01`.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and eight `tools/call` requests answered keyless on 2026-12-26. The server is read-only.

### Can a US passport enter China visa-free?

Only by the **240-hour visa-free transit**, which needs a confirmed onward ticket to a third country, entry at one of **65** designated ports and a stay inside the permitted area. The tool answers by passport.

### How long is the visa-free stay for France and Singapore?

**30 days** per visit for both: France under the unilateral policy running to **31 December 2028**, Singapore under the mutual exemption in force since **9 February 2024**.

### Does the itinerary builder use live train times?

It uses **China Railway 12306** fastest rail times as rail legs (Beijing to Xi'an **4 h 10 min**, Xi'an to Chengdu **3 h 5 min** on 2026-12-26) and flags moving days; it is planning guidance, not a booking system.

### What travel guides does it carry?

Payments (Alipay, Weixin Pay), the halal food itinerary, airport layovers and regional routes, each with a `verified_at` date and a link.
