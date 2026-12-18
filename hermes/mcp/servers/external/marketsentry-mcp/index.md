---
title: "MarketSentry MCP - Self-Storage Pricing and Comp Benchmarks"
description: "24 keyless tools over 40,749 US self-storage facilities: pricing, all-in effective rates, fake-anchor audits, supply pipeline."
category: "Real Estate / Market Data"
stars: "listing via mcp.so feed, December 17, 2026"
added: 2026-12-17
source: "mcp.so /feed (December 17, 2026 evening sweep) and chatmcp/mcpso issue #10117; https://marketsentry.vanwestpartners.com/api/v1/mcp answered initialize 200 keylessly on 2026-12-17; https://marketsentry.vanwestpartners.com/developers read the same day; com.vanwestpartners/marketsentry 1.0.0 in the Official MCP Registry"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, self-storage, real-estate, pricing, benchmarks, keyless]
last_updated: "2026-12-17"
---

# MarketSentry MCP

**US self-storage market intelligence read from operators' own public listings: 40,749 facilities, 782 million daily price observations since 2016, an all-in effective-rate calculator and a fake-anchor audit. Public reads need no key.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://marketsentry.vanwestpartners.com/api/v1/mcp
Auth:          None (public zero-auth reads; optional X-API-Key for higher limits)
Tools:         24
Registry:      com.vanwestpartners/marketsentry 1.0.0 (Official MCP Registry)
Category:      Real Estate / Market Data
```

## The handshake, measured

A keyless `initialize` at `https://marketsentry.vanwestpartners.com/api/v1/mcp` answered **HTTP 200** on protocol **2025-03-26** as `MarketSentry by VanWest` (title `MarketSentry`) version **1.0.0**, with a `tools` capability (`listChanged: false`) and `resources` (`subscribe: false`).

`tools/list` answered **HTTP 200** with **24** tools. The Official MCP Registry description says 29 tools; the live list is 24, which is the count recorded here.

## Twenty-four tools

| Tool | What it answers |
|---|---|
| `get_market_overview` | National pricing KPIs, dataset coverage counts, showcase metros and brand benchmarks |
| `list_states` | All 51 state rollups: facility counts, average online and site prices, 10x10 climate-controlled average, promo and sold-out share, implied occupancy |
| `list_cbsas` | Search and rank 935 metros and micro markets: cbsa code, facility count, average prices, demographics, NRSF saturation |
| `get_cbsa_intelligence` | One metro's full dossier |
| `search_facilities` | Facilities by state, metro, brand, name or radius |
| `get_facility_proof` | One facility's price evidence |
| `analyze_comp_set` | A comp workbench around a latitude and longitude |
| `calculate_all_in_rate` | All-in effective monthly rate over 3, 6 and 12 months from a web rate, street rate, admin fee and protection plan |
| `audit_fake_anchors` | Facilities whose online/strikethrough ratio is mechanically constant across 5 or more units |
| `get_scarcity_occupancy_index` | Scarcity score and implied occupancy by metro, calibrated to REIT same-store occupancy |
| `get_recent_price_changes` | Recent price changes with before/after online, site price and promotions |
| `get_brand_velocity` | Brand-level repricing table |
| `get_promo_taxonomy` | Promotion categories for a metro or brand |
| `get_supply_pipeline` | Development pipeline from government filings: stage, NRSF, valuation |
| `get_nrsf_saturation` | NRSF per capita and facilities per 100k by metro or state |
| `get_reit_benchmarks` | SEC EDGAR public REIT filings benchmarks |
| `get_demand_drivers` | Census and BLS demand series by metro, county or state |
| `get_operator_tech_stack` | Operator website, PMS and GTM technology |
| `get_technology_market_share` | Technology layer market share |
| `get_technology_deltas` | Technology changes |
| `get_ownership_transfers` | Ownership and rebrand events |
| `get_facility_operator_intel` | Operator intel for one facility |
| `get_portfolio_exceptions` | Portfolio-level exception report |
| `get_budget_market_assumptions` | Budget market assumptions for a portfolio |

## What the data returned

**Coverage.** `get_market_overview` returned `as_of: "2026-12-18T01:05:47Z"` and **782,050,845** historical unit observations, **96,503,151** price change events, **10,562,207** latest unit snapshots, **128,052** listings active in 30 days over **40,749** physical facilities, **160,536** facilities tracked historically, **11,872** operator brands and **935** CBSAs across **51** states. History runs **2016-01-16** to **2026-12-17** (10.9 years). Enrichment counts: **23,405** verified building footprints, **14,125** supply pipeline projects, **138** REIT filing benchmarks across **5** public REITs, **1,040,315** demand-driver rows.

**State pricing.** `list_states` returned **51** rows. Texas led with **4,472** facilities: average online price **$122.14**, average site price **$154.35**, a 10x10 climate-controlled average of **$93.04**, an online-versus-site spread of **-20.87%**, year-over-year change **-11.52%**, promo share **43.75%**, sold-out share **30.42%**, implied occupancy **93.6%**, scarcity score **65.3** and **747,445** price changes in 30 days. California followed with **3,043** facilities and an average online price of **$197.92** (spread **-20.13%**), then Florida (**2,924**, **$146.16**), North Carolina (**1,692**, **$129.81**) and Georgia (**1,684**, **$118.98**).

**A metro.** `list_cbsas` for Denver returned **1** row: `cbsa_code 19740`, Denver-Aurora-Centennial, **340** facilities, **16,502** unit observations in 30 days, average online **$140.24**, average site **$185.76**, 10x10 climate-controlled **$109.15**, spread **-24.5%**, year-over-year **-4.39%**, promo share **46.76%**, sold-out **28.53%**, scarcity **64.1**, implied occupancy **93.5%**. Demographics: population **3,002,721**, median household income **$105,762**, renter share **35.95%**. NRSF saturation: **7.45** sq ft per capita, **15.45** facilities per 100k, band "balanced", confidence "footprint_verified".

**Facility search.** `search_facilities` for Colorado returned `total: 889`. The first row was A Storage Place (ASP) at 3601 S Bryant St, Englewood CO 80110: **84** units, minimum online price **$60**, maximum **$975**, average **$236.30**, last crawl success 2026-12-17.

**All-in rate.** `calculate_all_in_rate` with `web_rate: 99`, `street_rate: 129`, `unit_size: "10x10"`, `admin_fee: 25`, `protection_plan_monthly: 12` and `promo_type: "50pct_first_month"` returned move-in cash **$136.00**, an effective monthly rate of **$119.33** over 3 months, **$115.17** over 6 months and **$113.08** over 12 months, and total outlays of **$358**, **$691** and **$1,357**. The promo string was classified `promo_category: "other_promo"` rather than a known taxonomy entry.

**Fake anchors.** `audit_fake_anchors` for Colorado returned a national fake-anchor prevalence of **9.48%** and **153** flagged facilities in the state. The first row, Guardian Storage Greeley 29th, showed a 10x10 web rate of **$95** against a **$114** strikethrough street rate (inflation spread **20.0%**, ratio **0.8328**, standard deviation **0.00214**, confidence "high"). Channel pattern counts across the national sample included **16,234** equal rates, **9,431** organic channel spreads and **3,803** mechanical strikethrough anchors.

**Scarcity and occupancy.** `get_scarcity_occupancy_index` for Colorado, calibrated to SEC EDGAR public REIT same-store occupancy at a **91.43%** baseline, put Montrose highest with a scarcity score of **71.2**, implied occupancy **94.6%** and a 10x10 climate-controlled average of **$225.00**; Canon City scored **67.8** (**94.0%**) and Grand Junction **65.7** (**93.7%**, **$169.20**).

**Recent moves.** `get_recent_price_changes` for Colorado returned a Public Storage 10x20 unit in Thornton up **86.49%**, from **$74** to **$138** online with the promotion changed from "$1 First Month" to "2nd Month Free", and a U-Haul 10x20 unit in Longmont down **60.61%**, from **$198** to **$78**.

**Supply pipeline.** `get_supply_pipeline` for Colorado returned **394** projects against a national **14,125** (estimated **701,002,912** NRSF, $12.67B). National stages: COMPLETED **6,509**, UNDER_CONSTRUCTION **2,303**, EXPANSION **1,718**, PERMITTED **1,768**, PLANNING **1,350**, PROSPECTIVE **413** and DEFERRED **64**.

## Pricing and limits

- **Public reads are zero-auth.** The vendor describes every tool as a public zero-auth read, with advertised online rates rather than private rent rolls.
- **Anonymous row limits.** `list_cbsas` clamps anonymous results at **25** rows (an optional `X-API-Key` allows up to 100).
- **Optional telemetry only.** `context` and `run_id` are optional telemetry notes with 30-day retention and never filter results.
- **Registry record matches.** `com.vanwestpartners/marketsentry` **1.0.0** is `isLatest` with remote `https://marketsentry.vanwestpartners.com/api/v1/mcp`.

## Where this earns its place

The catalog has no other self-storage surface. MarketSentry combines published facility pricing, an all-in effective-rate calculator, a stated methodology for spotting mechanical strikethrough anchors, a REIT-calibrated occupancy and scarcity index, and a government-filing supply pipeline in one zero-auth server. Every answer carries a canonical URL and a latency field.

## Frequently asked

### Do I need an API key to call MarketSentry?

No. A keyless `initialize` and `tools/list` answered **HTTP 200** and the tools returned data without a credential.

### What is a fake anchor?

The methodology in the response flags facilities whose online-to-strikethrough price ratio stays mechanically constant across 5 or more units (ratio 0.85 or below, population standard deviation under 0.008) without a matching time-limited promotion.

### How current is the data?

The overview reported `as_of 2026-12-18T01:05:47Z` with history ending 2026-12-17; facility rows include a last crawl success date.

### What does `calculate_all_in_rate` include?

It combines the web rate, street rate, admin fee, monthly protection plan and promo type into effective monthly rates over 3, 6 and 12 months, plus move-in cash and total outlay.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 17, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december17-2026-evening)
