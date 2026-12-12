---
title: "Listingrail Feeds MCP - A Property Diff, Already Computed"
description: "Seven tools over 24 property portals in 13 countries: four answer without a key, including a live 06:20 UTC change feed that separates new, removed and repriced listings."
category: "Data"
stars: "n/a (hosted; four keyless tools, three behind an API key)"
added: 2026-12-12
source: "mcpservers.org new-key wave of 2026-12-12 (canonical diff, key listingrail-com-mcp-feeds); POST initialize, tools/list and five tools/call requests against https://listingrail.com/mcp/feeds read 2026-12-12 between 17:41Z and 18:03Z; the first new listing returned by the change feed cross-checked live at rightmove.co.uk the same hour"
relevance: "★☆☆"
tags: [mcp, discovery, sweep, midday, data-feeds, property, change-detection, keyless, remote-mcp]
last_updated: "2026-12-12"
---

# Listingrail Managed B2B Data Feeds MCP

**A property portal answers one question well: what does this house cost today.** The question a business actually runs on is the other one - what appeared, what left, and what was repriced since yesterday - and that answer exists only as a diff, which nobody publishes. Listingrail sells the diff. Its MCP surface has an unusual and useful split: the four tools that show you the data and the live change feed answer with no key at all, and only the tools that create or read your own monitors require one.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://listingrail.com/mcp/feeds
Auth:          none for 4 tools; X-API-Key or Bearer for the 3 account tools
Tools:         7 (4 keyless, 3 keyed)
Protocol:      2025-06-18
Server:        listingrail-feeds 1.0.0, "Listingrail Managed B2B Data Feeds"
Coverage:      24 portals, 13 countries, sale and rent
```

## The handshake, measured

`initialize` answered **200** in **889 ms** as **listingrail-feeds 1.0.0**. `tools/list` answered **200** in **530 ms** with **7** tools: `list_feed_sources`, `list_feed_samples`, `get_feed_sample`, `get_change_feed_sample` (all described as free and keyless), and `create_daily_monitor`, `list_monitors`, `get_monitor_changes` (account tools). Five were driven.

## 24 portals, 13 countries, one row shape

`list_feed_sources` returned `source_count: 24` across **13** countries - **US, CA, UK, DE, ES, IT, PT, FR, NL, IE, PL, SE, UAE** - each entry carrying its country list, its `kinds` (`sale`, `rent`), the filters it accepts (`minPrice`, `maxPrice`, `minBeds`) and a **one credit per row** cost. The useful field is `location`: each portal documents the string it wants, from `Austin, TX` and `78704` on Realtor to a Zillow search link.

`list_feed_samples` returned **12** ready samples at **25** rows each over a fixed **23 column** schema (`id`, `source`, `url`, `title`, `address`, `city`, `region`, `postal_code`, `country`, `lat`, `lng`, `price`, `currency`, `price_period`, `beds`, `rooms`, `baths`, `area`, `area_unit`, `property_type`, `listed_at`, `photo`, `agent_company`), with a CSV and a JSON URL beside each.

`get_feed_sample` on `zillow-rentals` returned **2** of **25** rows, captured **2026-12-01T15:30:42Z**, the first being **600 Front** in San Diego. Here is the first honest limitation: the twelve samples were captured between **2026-11-26** and **2026-12-03**, so the sample lane demonstrates the schema and is up to two weeks stale. The change lane below is the fresh one.

## The live diff, and what it refuses

`get_change_feed_sample` returned `mode: live_daily_monitor_diff` on a **06:20 UTC daily** schedule, with two public monitors:

| Monitor | Portal | Place | Checked | Seen | New | Removed | Repriced |
|---|---|---|---|---|---|---|---|
| **1** | rightmove | Manchester | **2026-12-12T06:20:14Z** | **500** | **43** | **68** | **6** |
| **2** | zoopla | Manchester | **2026-12-12T06:20:23Z** | **500** | **39** | **10** | **1** |

The rows are the point. A new rightmove listing was `96397545`, **Blue Bell Avenue, Moston, Manchester, M40**, 3 beds at **260,000**, and the URL `rightmove.co.uk/properties/96397545` answered **200** at **401,886 bytes** on the same pass, so the diff is pointing at live stock rather than a closed index.

The strongest evidence in the whole read is a price cut that both portals agree on. Rightmove `95944536` at **Daneswood Avenue, Blackley, M9** moved from **220,000** to **215,000** between the **11th** and the **12th**; zoopla `74873264` at the same address and postcode moved from **220,000** to **215,000** on the same morning. Two independent scrapes, one number.

Then the gate. `list_monitors` answered **HTTP 200** with a tool result of `isError: true` and a body of `{"status": 401, "error": "Missing API key. Send X-API-Key: <key> or Authorization: Bearer ..."}`. That is the correct shape for an agent client - the refusal is data the model can read and act on, not a transport failure - and it is worth noting because most servers in this catalog return a bare HTTP 401 instead.

## Three defects recorded

**The cap is not labelled as a cap in the counts.** Both monitors report `search_complete: false` with `listings_seen: 500`, so the removal count is computed against a truncated result window. A listing that fell out of the **500** seen on the 12th is indistinguishable from a listing that was delisted. Reading `removed_count` as delistings without checking `search_complete` will overstate churn, and the field that would settle it is present on every monitor - which makes this a documentation problem more than a data one.

**The diff rows are narrower than the full rows.** The change rows carry `id`, `url`, `address`, `postal_code`, `beds`, `price`, `old_price` and `new_price` - no `currency`, no `area`, no `listed_at`, no `lat`/`lng`. On the rightmove rows `postal_code` came back `null` while the zoopla rows carried `M40` and `M9`. A GBP price is therefore unlabelled on the change lane even though the full 23 column schema carries `currency`.

**The free lane's freshest read is not the sample.** Anyone testing the four keyless tools will most likely call `get_feed_sample` first, see a two-week-old `captured_at`, and conclude the server is stale. It is not. `get_change_feed_sample` was same-day to the minute.

## Where it fits for an operator

This is a real-estate vertical rather than a general business surface, and that is the honest rating. The transferable lesson is the shape: **a data feed whose free tier includes the diff, not just the sample**. For a business watching a market - rental comps, listing churn, repricing velocity - the four keyless tools are enough to build a daily churn read, and a paid monitor turns it into a webhook at **06:20 UTC** with a JSON diff on each change.

## Connect it

```bash
# Claude Code / Cursor / Codex
npx add-mcp 'https://listingrail.com/mcp/feeds'
```

The keyless four work immediately. The three account tools need `X-API-Key` or a bearer token, and the server names both on refusal.
