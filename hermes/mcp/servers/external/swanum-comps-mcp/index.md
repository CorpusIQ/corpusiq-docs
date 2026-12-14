---
title: "Comps MCP: What Items Actually Sold For on Vinted"
description: "Keyless confirmed-sale counts and price ranges from Vinted in eight countries, with the median locked behind a paid unlock."
category: "Business Operations"
stars: "n/a (hosted; keyless, free tier with a paid unlock)"
added: 2026-12-13
source: "mcp.so /feed card stamped 2026-12-13T21:25Z read 2026-12-13 at 21:05 MST; POST initialize, tools/list and eight tools/call requests on https://swanum.com/comps/mcp read 2026-12-14 between 04:10Z and 04:50Z; every figure quoted from a returned payload"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, resale, vinted, ecommerce, pricing, comps, keyless]
last_updated: "2026-12-13"
---

# Comps MCP

**Asking price is not a price. The number a reseller needs is what the item actually closed at, and how many times.** Comps serves confirmed Vinted sold data in **eight countries** through two keyless tools: a per-country sold-price lookup and a country comparison. The free tier returns the sale count, the range and recent sale titles; the median, the percentiles and the time to sell are locked behind a **$2.99/day** unlock with a per-query URL.

## The handshake, measured

`https://swanum.com/comps/mcp` answered `initialize` **200** keyless as `swanum-comps 1.1.0`, whose server title reads *Comps, Vinted sold prices*, with `websiteUrl https://swanum.com/comps`. No session header is issued and none is needed. `tools/list` answered **200** with **2** tools:

- `vinted_sold_prices`, required `query` (2 to 200 characters), plus `country` (`UK`, `FR`, `DE`, `IT`, `ES`, `NL`, `PL`, `US`), `condition` (`any`, `new`, `used`, default `any`) and `days` (7 to 365, default **90**)
- `vinted_compare_countries`, required `query`, optional `home_country`

Both schemas are closed with `additionalProperties: false`. The `country` argument carries a practical default note: *"Pick the user's market; if unknown, FR has the most sales."*

## What it returned, driven

**Levi's 501 jeans, UK.** **1,027** confirmed sales in the last 90 days, range **£2 to £42**, with three sample sale titles returned. The median, the 25th and 75th percentiles, the median days to sell and the share sold within 7 days all came back `null` with `locked: true`.

**Adidas Samba in two markets, same day.** UK: **1,383** sales, **£3 to £82**. Germany: **487** sales, **€4 to €100**. The counts and the range are free; *which market pays more* is one of the locked fields, and the tool says so instead of guessing.

**A thin product with a real answer.** Zara Golden Decade 80ml in Spain: **5** confirmed sales, **€24 to €30**. A five-sale sample is still a measured answer, and the count is the honest signal that the median would be noisy even if it were unlocked.

**Country comparison.** `nike air force 1` across all eight markets over 90 days: **UK 922**, FR **833**, PL **733**, ES **546**, IT **316**, DE **300**, NL **233**, US **0**.

**The window and the condition filter work.** The same query with `days: 30` and `condition: new` returned **135** sales at **£17 to £105**; with `days: 365` and no condition it returned **941** sales at **£2.50 to £90**. Asking for **400** days came back as **365** in the echoed `days` field, so the maximum is a clamp rather than a refusal.

## Defects and limits, measured

- **The median is the answer and the median is locked.** For every call the five numeric fields that answer *what should I list at* came back `null`: `median`, `p25`, `p75`, `median_days_to_sell`, `sold_within_7_days_pct`, alongside `examples` and `other_countries`. The response returns `locked_fields` and a per-query `unlock_url` at **$2.99/day**, so the free tier prices a range and a sample, not an estimate.
- **The range is not a distribution.** £2 to £42 across 1,027 sales says the item trades and says nothing about where it trades. Two sellers reading the same free payload can reasonably list 3x apart.
- **A zero is "not collected yet", not "no market".** The United States returned **0** sales for `levis 501 jeans` and for `nike air force 1` while the UK returned 922 for the same query, and the server attaches its own note: unlocking *"collects its past sales, usually within an hour"*. Treat a US zero as a collection gap.
- **The sample titles are seller-typed.** The Germany sample for Adidas Samba returned French titles (*"Baskets Adidas Originals samba, taille 42"*), consistent with Vinted's cross-border inventory. Anything read off the titles (sizes, colours, model variants) inherits the seller's spelling.
- **Gross versus net is not stated.** The payload returns `min` and `max` in the local currency with no statement about buyer protection fees or shipping, so a reseller has to decide what the range includes.
- **Two tools, one marketplace.** There is no eBay, Depop or Vinted Pro surface and no bulk query, so multi-item pricing is one call per item.

## Where this earns its place

The catalog holds resale surface at two other points: [Secondhand MCP](/hermes/mcp/servers/external/secondhand-mcp/) searches live resale listings and returns the asking side with citable links. Comps answers the side that actually clears: confirmed sales with a count attached. For a reseller pricing inventory, or an operator checking whether a product holds value in the secondary market, the useful pair is asking price from one and sold count from the other, and the sale count is the number that cannot be gamed by a hopeful listing.

## Frequently asked

### What is free and what costs money?

Free: the confirmed sale count, the minimum and maximum price, the currency, the look-back window and up to three sample sale titles. Paid at **$2.99/day**: the median, the 25th and 75th percentiles, median days to sell, the share sold within 7 days, more examples and the other countries.

### Which countries are covered?

**UK, FR, DE, IT, ES, NL, PL and US**, with FR named by the server as the market with the most sales when the user's country is unknown.

### Why did the United States return zero sales?

The response for a popular item returned **0** in the US against **922** in the UK, with a note that unlocking collects past sales usually within an hour. Read a zero as not-yet-collected before reading it as no market.

### Can I change the look-back window?

Yes, from **7** to **365** days, default **90**. A request above 365 is clamped to 365 and the echoed `days` field shows the value actually served.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Secondhand MCP - Resale Listings for Agents](/hermes/mcp/servers/external/secondhand-mcp/)
- [Dataddo MCP - Data to AI](/hermes/mcp/servers/external/dataddo-data-to-ai-mcp/)
