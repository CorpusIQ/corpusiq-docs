---
title: "LabTestInsight MCP - Self-Pay Lab Test Cash Prices"
description: "Five local tools compare self-pay Quest and Labcorp lab test cash prices with per-order fees added."
category: "Healthcare"
stars: "mcp.so /feed arrival, December 18, 2026"
added: 2026-12-18
source: "mcp.so /feed arrival 2026-12-18 at 11:42 PM UTC and the mcp.so detail page; the Official MCP Registry entry io.github.bronette/labtestinsight-mcp 1.0.2 isLatest; the npm package labtestinsight-mcp 1.0.2 driven over stdio on 2026-12-18; labtestinsight.com price index and methodology pages"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, healthcare, lab-tests, price-transparency, cash-prices, npm, stdio, local]
last_updated: "2026-12-18"
---

# LabTestInsight MCP

**Compare self-pay Quest Diagnostics and Labcorp lab test cash prices across 16 direct-to-consumer providers, with each provider's mandatory per-order fee added at checkout. Five local tools over a CC BY 4.0 open price index.**

```
Server type:   Local, stdio (npm package)
Install:       npx -y labtestinsight-mcp  (or npx -y github:bronette/labtestinsight-mcp)
Auth:          None; read-only, no API key
Tools:         5 (plus 2 resources)
Registry:      io.github.bronette/labtestinsight-mcp 1.0.2 (Official MCP Registry)
Category:      Healthcare
```

## The handshake, measured

`initialize` on the installed npm package `labtestinsight-mcp` **1.0.2** answered on protocol **2025-06-18** as `labtestinsight-mcp` version **1.0.2**, with tools and resources capabilities. `tools/list` returned **5** tools and the package exposes two resources, `labtestinsight://price-index` and `labtestinsight://providers`. The npm package and the registry record are both version 1.0.2 (registry `isLatest`, published 2026-12-18T23:31:35Z); the repository is `github.com/bronette/labtestinsight-mcp`, MIT, 0 stars, created 2026-12-18.

## Five tools

| Tool | What it does |
|---|---|
| `search_lab_tests` | Searches the index by test name, biomarker or alias (`a1c`, `thyroid`, `testosterone`, `apob`, `std`, `cbc`, `liver`) with an optional tier filter |
| `get_lab_test_prices` | Every provider's verified cash price, per-order fee, all-in checkout total, audit date and source URL for one test |
| `compare_lab_cart` | Combined checkout totals for a basket of two or more tests, applying each provider's per-order fee once and separating full from partial coverage |
| `list_lab_providers` | The 16 tracked providers with disclosed per-order fees, tests tracked, affiliate status and review links |
| `get_dataset_info` | Dataset version, audit dates, record counts, CC BY 4.0 attribution terms, methodology links and URLs |

## The dataset, measured

`get_dataset_info` returned dataset version **2026-12-18** (core index date 2026-11-02, supplemental guides 2026-12-18): **61** tests (25 core price index, 36 specialty guides), **349** price records (292 from provider pages, 44 provider price feeds, 13 from a comparison feed), **16** providers, records dated **2026-09-04** to **2026-12-18**. The license is CC BY 4.0 with a required attribution to the LabTestInsight price index.

The 16 providers and their disclosed per-order fees from `list_lab_providers`: Walk-In Lab $6, HealthLabs $0, TestWell $6, Ulta Lab Tests $12.95, JustLabs $18, RequestATest $4, Personalabs not disclosed, CalaDX $0, DiscountedLabs $0, Labcorp OnDemand $0, Quest Health $6, Jason Health $18, Own Your Labs not disclosed, Everlywell $15, Marek Diagnostics $10, STDcheck.com $0. Each record is flagged `affiliate_partner` true or false.

## Driven calls, measured

- **`search_lab_tests`** on `a1c`: 51 matches; the top result **Hemoglobin A1c** compared **9** providers, checkout range **$19 to $45**, cash range $6.80 to $50, lowest checkout CalaDX $19.
- **`get_lab_test_prices`** on `hemoglobin-a1c`: 8 providers counted in the checkout range ($19 to $45), Personalabs excluded because its fee is not disclosed. Ranked by all-in checkout: **CalaDX $19** (fee $0), **JustLabs $24.80** ($6.80 + $18), **TestWell $24.99** ($18.99 + $6), **HealthLabs $29**, **Ulta Lab Tests $37.90** ($24.95 + $12.95), **Walk-In Lab $41** ($35 + $6), **RequestATest $43** ($39 + $4), **DiscountedLabs $45**; Personalabs listed at $50 with the fee not disclosed and `checkout_total_usd: null`. Every row carries `date_recorded` (2026-12-16 for CalaDX, 2026-12-15 for JustLabs, 2026-11-02 for the rest) and a source URL.
- **`compare_lab_cart`** on `["hemoglobin-a1c","vitamin-d-test"]`: CalaDX **$48** ($19 + $29, fee $0), JustLabs **$48.30** ($30.30 + $18), TestWell $61.98, Ulta Lab Tests $84.85, HealthLabs $88, Walk-In Lab $100, DiscountedLabs $102, RequestATest $112. The tool applies the per-order fee once across the basket.
- **`list_lab_providers`** and **`get_dataset_info`** returned the tables above.

## Limits and attribution

Prices are advertised cash list prices with disclosed checkout, physician or draw fees added; a provider whose fee is not published returns a null checkout total rather than a guessed one. The dataset requires attribution: cite LabTestInsight and link the canonical `labtestinsight.com/price-index/` page or the per-test guide URL. The server description says strictly read-only: no accounts, no PII, no writes. `get_dataset_info` names the price index, a CSV download, a JSON API, a multi-test cart calculator, a blood test picker and a state availability guide; every price record carries its own canonical URL.

## Where this earns its place

The catalog's health-cost shelf carries [Sears William](/hermes/mcp/servers/external/searswilliam-mcp/) for drug prices, Medicare and hospital costs, and [BillBack](/hermes/mcp/servers/external/billback-mcp/) for checking a medical bill and an EOB. LabTestInsight is the first self-pay lab test price index in the tree: 61 blood tests across 16 direct-to-consumer providers, with per-order fees levelled into an all-in checkout total so the cheapest listed cash price is not the cheapest in reality. For an operator comparing a benefits stipend, a wellness program or a personal annual panel, the cart tool prices the whole basket in one call.

## Verification

- `initialize` and `tools/list` on npm `labtestinsight-mcp` 1.0.2 over stdio on 2026-12-18: protocol 2025-06-18, **5** tools, 2 resources.
- Five `tools/call` invocations answered: search, prices, cart, providers, dataset info.
- Official MCP Registry `io.github.bronette/labtestinsight-mcp` 1.0.2 `isLatest`, published 2026-12-18T23:31:35Z.
- Repository `github.com/bronette/labtestinsight-mcp`, MIT, 0 stars, created 2026-12-18T21:25:07Z.
- mcpservers.org and mcp.so listings: the mcp.so feed card carried the slug `labtestinsight-mcp` on 2026-12-18 at 11:42 PM UTC. No account was created; no key was used.

## Frequently asked

### Do I need an API key?

No. The server is a local stdio process over an open JSON price index; `npx -y labtestinsight-mcp` installs and runs it with no account.

### Why is the cheapest listed price not shown as the cheapest total?

Because each provider adds a per-order fee at checkout; `get_lab_test_prices` adds the fee to the cash price and ranks by all-in total. Hemoglobin A1c ranged $6.80 to $50 in cash but $19 to $45 at checkout.

### What happens when a provider does not publish its fee?

The row is returned with `checkout_total_usd: null` and the provider is excluded from the checkout range; Personalabs was excluded from the Hemoglobin A1c range for that reason.

### Can I combine several tests in one order?

Yes. `compare_lab_cart` takes two or more test slugs and applies each provider's per-order fee once across the basket, separating full from partial coverage.

### Can I republish the prices?

Under CC BY 4.0 with attribution to LabTestInsight and a link to the canonical price index or guide URL; the tool returns the attribution sentence to include.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december18-2026-evening)
- [Sears William MCP](/hermes/mcp/servers/external/searswilliam-mcp/)
- [BillBack MCP](/hermes/mcp/servers/external/billback-mcp/)
