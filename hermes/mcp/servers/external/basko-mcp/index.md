---
title: "Basko MCP - Grocery Prices Across Five Countries"
description: "Compare grocery, pharmacy and household prices across Uzbekistan, Kazakhstan, Russia, the US and the UK, with a basket total for each store."
category: "E-Commerce / Price Intelligence"
stars: "n/a (hosted endpoint, keyless and read-only)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9426 filed 2026-12-10T11:28:21Z; POST initialize, tools/list and seven tools/call requests on https://mcp.basko.app/mcp read 2026-12-10 between 17:42Z and 18:06Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday-supplement, price-comparison, grocery, pharmacy, e-commerce, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# Basko MCP

**A price comparison is only useful if it prices the whole basket, not one product at a time.** Basko answers the shopper's real question, which store is cheapest for these items today, across groceries, pharmacy and household goods in five countries, and it does so without an account and without a key. This server hands an agent the catalogue, the per-store basket total, the current deals and a swap finder that looks for the bigger pack that costs less.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.basko.app/mcp
Auth:          none (read-only; a session id is issued on initialize)
Tools:         6
Protocol:      2025-06-18
Server:        app.basko/basko 1.1.0
Countries:     UZ, KZ, RU, US, GB/UK
Language:      lang sets the language of texts and amounts (en, ru, uz, kk and others)
Operator:      basko.app (monetised through store links, disclosed on every response)
```

## The handshake, measured

`initialize` with no credential answered **200** as **app.basko/basko** version **1.1.0** on protocol **2025-06-18** and issued a session id. `tools/list` returned **6** tools in one pass, every one annotated read-only. The instructions string states the rule the whole surface turns on: every tool needs a `country`, and `lang` sets the language of both the texts and the formatted amounts. The six tools split by job:

| Tool | What it does |
|---|---|
| `search_products` | Search the price database for products sold in one country and return each product's price, category and store |
| `get_product` | One product's current price at every store in the country that sells it, cheapest first, with delivery |
| `compare_basket` | Price a list of items at every store in the country, with each store's total for the items it carries |
| `find_swaps` | For a list of items, find products that do the same job for less, such as a bigger pack that costs less |
| `get_deals` | Current deals in a country: products well below their usual price or clearly lower at one store |
| `find_stores` | The stores covered in a country, their kind, whether their prices are compared now, and where their price data comes from |

## Four calls driven

**A US staple, and where its price comes from.** `search_products` for `coffee` in the US returned **3** products from **2** stores, the first at **$18.99** at Whole Foods Market. `search_products` for `olive oil` returned Patio De Viana Extra Virgin Olive Oil at **$27.99** at Whole Foods, and every price row carries its provenance: the credit reads **Open Prices by Open Food Facts (ODbL)**, `priceFrom` is `priceTag`, and `seenOn` is **2026-11-18**. The row also carries a deal verdict, *Lowest price Basko has seen*, at a **75** score with `verdict` **buyNow** and `change7dPercent` **0**. `find_stores` in the US returned Safeway and Whole Foods as `live`, each described as *Prices shoppers recorded in Open Prices* with `branches` **0** and `pricesCompared` **true**, which tells the reader plainly that the US grocery data is community-recorded rather than read from each store's own site.

**A real basket total, priced by store.** `compare_basket` in Uzbekistan for **2** litres of milk and **10** eggs returned one store carrying both items: **Yandex Lavka** at **209,880 so'm** for **2 of 2** items, delivery **0 so'm** published. The line detail is the useful part: milk 1% Musaffo Sut 1L at **16,990 so'm** each, twice, for a line total of **33,980 so'm**, and the eggs line at **175,900 so'm**. The stores that do not carry every item are not given a fake total; only a store that stocks the list is priced against it.

**Deals, and the price they fell from.** `get_deals` in Uzbekistan returned **3** deals and **3** price drops that week, the lead being a TZMO S.A. child's solid soap at **10,000 so'm** at GoPharm, `priceFrom` **website** rather than a community record. Here the data is scraped from the store's own site, which is the stronger provenance tier the US rows did not reach.

**A swap query that came back empty.** `find_swaps` in Uzbekistan for a single litre of milk answered *no cheaper swaps for these 1 items*, with a `swaps` array of length zero. A swap engine that returns nothing for a common staple is telling the caller the coverage is thin, and it says so rather than inventing a match.

## Why this matters for operators

- **The basket is the unit of saving, not the product.** A store that is cheapest on milk can be dearest on eggs. `compare_basket` returns a per-store total so the answer is the one a shopper can act on, and it names the store that wins the whole list.
- **The provenance is on every row.** A `priceFrom` of `website` and a `priceFrom` of `priceTag` are different claims: one is the store's own listing, the other is a shopper's recorded price with a `seenOn` date. An agent that quotes a price without its `priceFrom` and `seenOn` is quoting a number of unknown age.
- **The five-country spread is the point.** Grocery and pharmacy inflation is a local fact, and comparing Uzbekistan, Kazakhstan, Russia, the US and the UK in one schema, with `lang` controlling the formatted amount, is what makes a regional price question answerable without five separate scrapers.
- **The affiliate is disclosed inside the answer.** Store links route through `basko.app`, the response states that Basko may earn a commission and that it never changes the order, so a result is checkable rather than a paid placement dressed as a ranking.

## Limits recorded

- **Freshness and source differ by country.** US grocery rows are community-sourced from Open Prices with `seenOn` dates in the past (2026-11-18 and 2026-11-27 in this pass), while the Uzbekistan deals were read from store websites (`priceFrom` `website`). A US price can therefore be older than a Uzbekistan price on the same day, and the guide quotes `seenOn` rather than implying a live read.
- **`find_swaps` coverage is partial.** It returned an empty set for a single litre of milk in Uzbekistan, so the swap finder is a bonus surface rather than a guarantee that a cheaper equivalent exists.
- **A basket total needs a store that carries the list.** `compare_basket` priced **2 of 2** items at **1** store; stores missing an item are not scored, so a long, niche list can leave few comparable stores.
- **Read-only, no account, no writes.** All six tools are read-only and keyless; there is no cart, no checkout and no price-watch registration on this surface.
- **The commission link is the business model.** Store links route through basko.app and carry a commission disclosure; the price is unaffected, but the link target is Basko's redirector rather than the store directly.

## Frequently asked questions

### Does Basko need an account or a key?

No. `initialize` and every tool answered with no credential and issued only a session id, so a price check can be run from any MCP client without sign-up.

### Which countries does Basko cover?

Uzbekistan, Kazakhstan, Russia, the United States, and Great Britain (GB or UK) are the enumerated country values, with groceries, pharmacy and household products, plus electronics.

### Can an agent trust the price it reports?

Only with the provenance attached. Every row carries `priceFrom` (the store's `website` or a shopper's `priceTag`) and, for recorded prices, a `seenOn` date, so a reported price should be quoted with both to state how old it is and where it came from.

### Is the cheapest total the cheapest shop?

Not always. `compare_basket` prices each store for the items it stocks, so the cheapest single store and the cheapest realistic split can differ; the response carries both the per-store total and a best-split view for the cases where splitting the list wins.
