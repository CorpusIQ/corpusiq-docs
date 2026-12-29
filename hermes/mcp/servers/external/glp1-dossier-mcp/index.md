---
title: "GLP-1 Dossier MCP - Telehealth Prices and Price History"
description: "Keyless read-only MCP over 126 US GLP-1 telehealth providers: current monthly prices, comparisons and dated price changes under CC BY 4.0."
category: "Healthcare"
stars: "n/a (hosted remote Streamable HTTP; keyless, read-only; CC BY 4.0 data, Zenodo archive)"
added: 2026-12-28
source: "mcpservers.org servers/20 refill arrival glp1dossier-com-data, lastmod 2026-12-29T00:39:16.085Z; POST initialize, tools/list and four tools/call requests on https://glp1dossier.com/api/mcp and two calls on https://glp1dossier.com/mcp read 2026-12-29 between 04:15Z and 04:55Z (21:00 MST Dec 28 tick); official registry record com.glp1dossier/glp1-prices 1.0.0 (published 2026-12-28T20:03:13Z) read the same hour; https://glp1dossier.com/data read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, glp-1, telehealth, healthcare, pricing, price-history, keyless, cc-by, zenodo]
last_updated: "2026-12-28"
---

# GLP-1 Dossier MCP

**A dated price table for US cash-pay GLP-1 telehealth: 126 providers, every monthly price stamped with the day it was read, a change log of 143 recorded moves, and four read-only tools with no key. The same numbers are open under CC BY 4.0 as CSV and JSON.**

```
Server type:   Hosted remote (Streamable HTTP), two endpoints
Endpoint:      https://glp1dossier.com/api/mcp (4 tools) and https://glp1dossier.com/mcp (4 different tools)
serverInfo:    glp1dossier-mcp 1.0.0 on /api/mcp; glp1dossier v35.110 on /mcp
Protocol:      2025-06-18
Auth:          none, read-only
Tools:         list_providers, get_provider_pricing, compare_glp1_prices, get_recent_price_changes on /api/mcp
Registry:      com.glp1dossier/glp1-prices 1.0.0 (published 2026-12-28T20:03:13Z)
Vendor:        https://glp1dossier.com/data
Data licence:  CC BY 4.0 (cite GLP-1 Dossier Editorial Desk, glp1dossier.com); Zenodo DOI 10.5281/zenodo.25256324
```

## The handshake, measured

`POST initialize` to `https://glp1dossier.com/api/mcp` answered **200** in plain JSON (not SSE) as **glp1dossier-mcp** **1.0.0** on protocol **2025-06-18**, title *GLP-1 Dossier Pricing & Provider MCP*. Its instructions read: *"Read-only GLP-1 telehealth provider pricing, comparisons, and recent price changes from GLP-1 Dossier (https://glp1dossier.com). Prices only, not medical advice. Data licence: CC BY 4.0, attribute..."* `tools/list` answered **200** with **4** tools. A second endpoint, `https://glp1dossier.com/mcp`, answers with a different identity, **glp1dossier** **v35.110**, and a different tool set (`get_prices`, `get_price_history`, `cheapest`, `recent_changes`).

| Tool | Required input | What it answers |
|---|---|---|
| `list_providers` | none (`medication`, `limit`) | Providers with current monthly prices for semaglutide and tirzepatide, the read date, fees, last verified date and canonical page |
| `get_provider_pricing` | `provider` | One provider's full price record |
| `compare_glp1_prices` | none (`medication`, `maxMonthlyUsd`, `limit`) | Providers for one molecule sorted by monthly price, with the form and the read date |
| `get_recent_price_changes` | none (`limit`, `provider`) | The dated change log: old price, new price, delta, direction, source |

## Calls driven

**`list_providers` with no filters** returned **126** providers. Narrowed to semaglutide, **total 45**; to tirzepatide, **total 40**.

**`list_providers` for semaglutide, limit 8** returned 8 of 45. The first, **Alloy**, showed semaglutide at **$169/month** (read **2026-11-11**), tirzepatide at **$199/month** (read 2026-11-11), a promo price of **$119**, last verified **2026-12-23**, and a `membershipFee` note: a **$99/month** mandatory Alloy Weight Care membership ($49 first month with code STARTGLP1) with medication billed separately from **$70/month** compounded semaglutide, **$169/month** combined ongoing floor, or **$299/month** branded Zepbound ($398/month combined).

**`compare_glp1_prices` for tirzepatide, limit 8** returned **total 40**, sorted by monthly price: **Wellmedr** compounded **$65** (read 2026-12-27), **Belle** **$89** (read 2026-12-27), **Embody** **$99** (read 2026-12-27). Each row carries `kind`, `form` and a `canonicalUrl` such as `https://glp1dossier.com/is-belle-legit`.

**`get_recent_price_changes`, limit 10** returned **totalRecorded 143**. The newest day, **2026-12-27**, carried **Belle $49 to $46**, **bmiMD $99 to $89** and **FitRx $151 to $106** (a $45 drop), each with the previous reading date and a source link.

**`get_provider_pricing` for `alloy`** repeated the provider record with `drugs` and the canonical page, so the two tools share one source record.

**`/mcp` endpoint probe.** `initialize` succeeded as **glp1dossier** **v35.110** (title *GLP-1 Dossier price data*) and `tools/list` returned the four simpler tools (`get_prices`, `get_price_history`, `cheapest`, `recent_changes`); the `/api/mcp` endpoint above is the fuller record.

## Recorded defects and limits

- **Two endpoints, two server identities.** `/api/mcp` answers as `glp1dossier-mcp` 1.0.0 with four rich provider tools; `/mcp` answers as `glp1dossier` v35.110 with four simpler tools (`get_prices`, `get_price_history`, `cheapest`, `recent_changes`). A client adding the bare host root will get the second set.
- **`readOn` and `lastVerified` are different dates.** Alloy's semaglutide price carries `semaglutideReadOn` **2026-11-11** beside `lastVerified` **2026-12-23**, and Belle's compare row pairs `readOn` **2026-12-27** with `lastVerified` **2026-11-11**. Quote the read date.
- **A reading is the lowest advertised monthly figure.** The data page states this includes a running promotion, so a move in the change log can be a promotion starting or ending rather than a list-price change.
- **Prices only, not medical advice.** The instructions and licence page state the limit; the site also publishes a methodology page.
- **Zenodo archive version lags.** The README cites the archived snapshot at version **2026.12.15** (DOI 10.5281/zenodo.25256324) while the live files were last updated **27 December 2026**.

## FAQ

### Do I need an API key?

No. `POST initialize` and `tools/list` answered **200** with no key on `https://glp1dossier.com/api/mcp`, and the tools are marked read-only.

### What does a monthly price mean?

Each row is the lowest monthly figure the provider advertised on its own site on the read date, with a running promotion included, as the data page states. The response carries the read date and the provider's own page, so a quote can be checked against its source.

### How many providers are covered?

`list_providers` reported **126** providers in total, **45** with a semaglutide price and **40** with a tirzepatide price on this read.

### Can I download the data instead of calling the tool?

Yes. `https://glp1dossier.com/data` lists CSV and JSON files (current prices, price history, change log, monthly index, providers) under CC BY 4.0, with attribution to GLP-1 Dossier Editorial Desk.

## Related guides

- [Coverage Rights MCP - Insurer Denial Rates and Appeals](/hermes/mcp/servers/external/coverage-rights-mcp)
- [LabTestInsight MCP - Self-Pay Lab Test Cash Prices](/hermes/mcp/servers/external/labtestinsight-mcp)
- [LabSlope MCP - Blood Lab Calculators and Panels](/hermes/mcp/servers/external/labslope-mcp)
- [StackRates MCP - VPS Prices Across Every Provider](/hermes/mcp/servers/external/stackrates-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
