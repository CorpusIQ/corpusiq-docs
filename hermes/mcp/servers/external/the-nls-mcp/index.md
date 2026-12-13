---
title: "The NLS MCP: Spain's MLS With Sold-Price Benchmarks"
description: "Twenty-three keyless tools over 4,500 live Spanish listings: sold-price benchmarks, notarial buyer mix, purchase taxes and a comparable-market valuation."
category: "Data & Analytics"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-13
source: "chatmcp/mcpso filing #9615 read 2026-12-13 at 10:12Z; POST initialize, tools/list and nine tools/call requests on https://thenls.com/mcp read 2026-12-13 between 10:15Z and 10:40Z; Marbella, Estepona, one Marbella East villa and a EUR 450,000 Andalucia purchase driven"
relevance: "★★★☆"
tags: [mcp, discovery, sweep, night, real-estate, spain, mls, property-valuation, market-data, keyless]
last_updated: "2026-12-13"
---

# The NLS MCP

**A property decision is made with three numbers that usually come from three places.** What is for sale here, what did the last comparable actually sell for, and what does the purchase cost on top of the price. The NLS is Spain's multiple listing service for the Costa del Sol, Costa Blanca and Mallorca, and its MCP server puts all three in one keyless endpoint, each with the source that produced it.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://thenls.com/mcp
Auth:          none (keyless, no account)
Tools:         23 (search, valuation, market intelligence, buyer demand, agents, mortgage, costs)
Protocol:      2025-06-18
Server:        The NLS - the MLS for Spain 2.0.0
Coverage:      1,100+ verified agents, 4,500+ live properties across three Spanish coasts
```

## The handshake, measured

`initialize` answered **200** in **964 ms** with no credential as **The NLS - the MLS for Spain 2.0.0** on protocol **2025-06-18**. `tools/list` answered **200** in **51 ms** with **23** tools. Nine calls were driven, and the slowest was the CMA at **7,073 ms** - which is the right order of magnitude for a computation over comparables rather than a lookup.

## What it returned, driven

**Inventory with counts that reconcile.** `list_areas` returned **388** areas in one page of five: Marbella **847** properties, Estepona **477**, Benahavis **317**, Mijas Costa **143**, San Pedro de Alcantara **130**, with `total_pages: 78` and `has_more: true`.

**A brief read back before it is answered.** `search_properties` on *"3 bed villa with sea views"* in Marbella under **€1,500,000** returned *"9 properties for sale ... Read the brief as: villa · 3+ beds · with Sea views"* and three named listings with reference, price, beds, size, agency and a live URL - the first at **€1,395,000**, 4 bed, 195 m². The read-back line is the difference between a search and a guess: the caller can see exactly how the sentence was parsed.

**A sold-price benchmark that is not an asking price.** `get_market_intelligence` for Marbella villas returned a **sold-price benchmark of €5,044/m²** on a sample of **3,954** observations, flat year-over-year at **+11.9%**, beside a live asking inventory of **358** properties at a **median asking price of €3,990,000**, a **median 179 days on market**, and land-registry activity of **8,241** sales in **2026Q3**, down **4.8%** year over year. The response separates sold from asking in its own `basis` field and states the limitation in plain words: *"Benchmarks are aggregate canonical index observations and are not valuations."*

**Two counts, both labelled.** The same call reports **358** properties while `compare_areas` reports **870** live listings for Marbella in the same minute. Neither is wrong: market intelligence counts *eligible asking inventory* and says so, compare_areas counts *live listings*. The difference is the kind of thing a reader would call a contradiction, and the server lets it stand only because each number carries its own scope.

**Two trends, two sources.** Market intelligence shows Marbella at **+11.9%** on the NLS sold-price index; `compare_areas` shows **+15.6%** with `trend_scope: municipality` and the note *"Year-on-year change in appraised €/m² for Marbella (2026Q2 vs 2025Q2, MITMA)"*. Two honest numbers from two methodologies, both attributed, which is more useful than a single blended figure.

**The cost of buying, both transaction types.** `get_buying_costs` on **€450,000**: as a resale it returned ITP at **8%** (**€36,000**) plus notary **€600**, registry **€400**, legal **€4,500** and gestoría **€350**, for **€41,850** of costs and **€491,850** of cash, **9.3%** over price. Forced to `new_build: true` with `region: Andalucia` - which resolved as recognised - the tax changed shape entirely: **IVA 10%** (**€45,000**) plus **AJD 1.2%** (**€5,400**), **€56,250** of costs and **€506,250** of cash, **12.5%** over price. Both figures are reproducible by hand from the percentages printed in the response.

**A mortgage with affordability attached.** `estimate_mortgage` on **€450,000** with a **€90,000** deposit at **3.1%** over **25** years returned **€1,726** a month, **€517,783** total repaid and **€157,783** of interest, then scored it against an optional **€70,000** income: **29.6%** payment-to-income, inside the *"typical 35%"* cap, with a recommended ceiling of **€2,042**. The limit is stated too: *"Spain typically lends up to ~80% of value to residents and ~70% to non-residents."*

**An empty result that stays empty.** `get_area_demand` for Marbella villas returned `active_wants: 0` with null medians. No padding, no proxy metrics invented to fill the shape.

## Defects and limits, measured

- **The valuation is the slow call.** The CMA took **7.1 s** against **0.5-1.1 s** for everything else. That is fine in a chat and wrong for a page that renders a list of properties, and nothing in the tool description warns about the difference.
- **The EEA output is public-by-design, which caps it.** The tool descriptions repeat that no contacts, CRM fields, buyer identities or coordinates are returned. That is the right privacy posture and it also means an agent cannot use this server to reach a buyer or a vendor - it stops at the listing.
- **Trend fields are not comparable across tools.** `+11.9%` and `+15.6%` for the same town in the same minute will be read as an error by anyone who does not open the `trend_scope` field. A single canonical trend per area would be easier to trust than two attributed ones, even if the two are more honest.
- **Three coasts, not Spain.** Costa del Sol, Costa Blanca and Mallorca. Madrid, Barcelona and the north are outside the listing service, and a search there returns nothing rather than a nearest match.

## Where this earns its place

The catalog holds US MLS coverage ([Austin MLS MCP](/hermes/mcp/servers/external/austin-mls-mcp/)) and a Dutch property context surface. This is the first Spanish entry, and it is the only one of the three that pairs a listing feed with a sold-price benchmark, a notarial buyer-mix read, purchase-tax arithmetic for both transaction types and a mortgage estimate in the same endpoint - the four numbers a foreign buyer asks for before an offer, each carrying its source and its limitation.

For an operator with property exposure on the Spanish coast, or a business serving the buyers who have it, the keyless surface is the useful part: no account, no key, one chat, and figures that survive re-checking by hand.

## Frequently asked

### Is this an official government register?

No. It is a private multiple listing service fed by 1,100+ verified estate agencies. Its sold-price benchmark comes from its own index and its activity volume from Spanish land-registry statistics (Registradores), and both are attributed in the response with the limitation that a benchmark is not a valuation.

### Can I use it outside the Costa del Sol, Costa Blanca and Mallorca?

Not for listings. The service covers those three coasts; a search in Madrid or Barcelona returns nothing rather than a nearest match.

## See also

- [Austin MLS MCP](/hermes/mcp/servers/external/austin-mls-mcp/) - the US listing counterpart.
- [Dutch Property Context](/hermes/mcp/servers/external/dutch-property-context/) - the Netherlands, with the same public-data discipline.
- [Hercules Property MCP](/hermes/mcp/servers/external/hercules-property-mcp/) - property records rather than listings.
