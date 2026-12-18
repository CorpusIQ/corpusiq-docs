---
title: "ExchangeRateHistory MCP - Official FX Rates Since 1971"
description: "Seven free tools over ECB and Fed H.10 reference rates from 1971, with dated conversions, USD indexes and pre-euro rates."
category: "Finance / Reference Rates"
stars: "listing via chatmcp/mcpso issue #10133, December 17, 2026"
added: 2026-12-17
source: "chatmcp/mcpso issue #10133 (December 17, 2026 evening sweep); https://www.exchangeratehistory.com/mcp answered initialize 200 keylessly on 2026-12-17; https://www.exchangeratehistory.com read the same day; com.exchangeratehistory/exchangeratehistory 1.0.0 in the Official MCP Registry"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, finance, exchange-rates, ecb, federal-reserve, x402, keyless]
last_updated: "2026-12-17"
---

# ExchangeRateHistory MCP

**Official ECB and Federal Reserve H.10 reference rates back to 1971, with exact-date lookups, carry-back rules, USD trade-weighted indexes and pre-euro legacy currency rates. Seven of the nine tools are free and keyless.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.exchangeratehistory.com/mcp
Auth:          None for 7 tools; 2 metered tools take x402 USDC on Base or a Bearer erhapi_v1 key
Tools:         9 (7 free, 2 metered)
Registry:      com.exchangeratehistory/exchangeratehistory 1.0.0 (Official MCP Registry)
Category:      Finance / Reference Rates
```

## The handshake, measured

A keyless `initialize` at `https://www.exchangeratehistory.com/mcp` answered **HTTP 200** on protocol **2025-03-26** as `exchangeratehistory` version **1.0.0**, with a `tools` capability (`listChanged: false`). Its instructions string reads: "Official ECB and Federal Reserve H.10 reference rates. Two tools are metered (x402 USDC on Base or a Bearer erhapi_v1 key)."

`tools/list` answered **HTTP 200** with **9** tools.

## Nine tools

| Tool | Free or metered | What it returns |
|---|---|---|
| `get_latest_exchange_rates` | Free | Latest official cross rates for up to 33 currencies against a base, with a per-currency provenance block |
| `get_exchange_rate_by_date` | Free | One pair's official reference rate on a date, carried back at most 5 days |
| `convert_historical_currency` | Free | Converts an amount on a date, with a certificate block naming the method and exclusions |
| `get_ecb_reference_table` | Free | The full ECB EUR-based reference table for a date |
| `get_pair_all_time_extremes` | Free | All-time high and low for a pair with the date each was set |
| `get_us_dollar_index` | Free | Federal Reserve USD index series: broad, advanced foreign economies, emerging markets |
| `get_legacy_euro_rate` | Free | Pre-euro legacy currency rates (DEM, FRF, ITL, ESP, NLG) |
| `get_pair_history_series` | Metered | A date-ranged history series for one pair |
| `batch_fx_rates_by_dates` | Metered | Up to 250 dated pair lookups in one call |

## What the free tools returned

**Latest cross rates.** `get_latest_exchange_rates` with `base: "USD"` and targets EUR, GBP, JPY and CAD answered `asOfDate: "2026-12-17"`: EUR **0.93362**, GBP **0.78282**, JPY **161.19**, CAD **1.4438**, each provenance-tagged `sourceId: "frankfurter_ecb"`, `rateBasis: "ecb_1600_cet"`.

**A dated pair.** `get_exchange_rate_by_date` for USD to EUR on **2026-12-15** returned rate **0.93171** and inverse **1.0732953**, `obsDate: "2026-12-15"`, `carriedBack: false`. The date rule is in the response: nearest prior fixing within 5 calendar days, never forward.

**A dated conversion.** `convert_historical_currency` for **1,000 USD** on **2024-01-15** returned rate **0.91366** and `converted: 913.66`, with a `certificate` naming the method as a USD-pivot cross of official reference rates and excluding retail bank spreads, card markups and transfer fees.

**The ECB table.** `get_ecb_reference_table` for **2026-12-15** returned the EUR-based table: USD **1.0732953**, GBP **0.83684838**, CAD **1.5489798**, MXN **21.231928**, JPY **173.91678**, CHF **0.9320926**, CNY **7.1895762**, KRW **1439.8794**, with nulls for currencies the ECB does not publish that day.

**All-time extremes.** `get_pair_all_time_extremes` for USD to EUR gave a high of **1.2118** on **2000-10-26** and a low of **0.62539** on **2008-07-15**.

**The dollar index.** `get_us_dollar_index` with `series: "all"` returned the broad index `DTWEXBGS` latest **125.1602** on **2026-12-11**, an all-time high of **148.1244** on **1985-02-25** and a low of **79.2173** on **1995-04-19**, plus sub-index annual series.

**Pre-euro currency.** `get_legacy_euro_rate` for **DEM to USD** on **1998-12-31** returned `asOfDate: "1998-12-01"`, rate **0.598874**, **100 DEM = 59.887 USD**, `sourceId: "fed_h10_fred"` and `rateBasis: "fed_g5_monthly_avg"` (a monthly average, not a daily fixing).

## The two metered tools, measured

Both metered calls answered **HTTP 402** with an x402 v1 payload:

- `get_pair_history_series` asked USDC **20000** atomic units (0.02 USDC) on `eip155:8453` (Base).
- `batch_fx_rates_by_dates` asked USDC **50000** atomic units (0.05 USDC) on the same network.
- Asset: USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`; `payTo: 0xbABcc59dF7c564d5aB36A245E94f74A4126a30f6`; `maxTimeoutSeconds: 60`. The response also names a Bearer `erhapi_v1` key as the alternative.

## Schema quirks, measured

- `get_us_dollar_index` takes `series`, not `date`; a call with `date` returned `-32602 "unexpected argument date"`.
- `get_legacy_euro_rate` takes `from`, not `currency`; a call with `currency` returned `-32602 "unexpected argument currency"`.
- `get_pair_history_series` takes `startDate` and `endDate` (camelCase).
- Every response carries a disclaimer naming the official sources and excluding retail bank spreads, card markups and transfer fees.

## Pricing and limits

- **Seven free tools, no sign-in.** All seven answered keylessly in this pass.
- **Two metered tools.** x402 exact USDC on Base at 0.02 and 0.05 USDC per call, or a Bearer `erhapi_v1` key.
- **Registry matches.** `com.exchangeratehistory/exchangeratehistory` **1.0.0** is `isLatest` with remote `https://www.exchangeratehistory.com/mcp` and repository `github.com/ticklayer/exchangeratehistory`.

## Where this earns its place

The catalog's finance entries cover market data and exchange rates from trading surfaces; this is its first dated official central-bank reference archive, with explicit provenance per rate, a stated carry-back rule and pre-euro legacy series that a plain market API does not keep.

## Frequently asked

### Do I need a key or an account?

No for seven of the nine tools. `get_latest_exchange_rates`, `get_exchange_rate_by_date`, `convert_historical_currency`, `get_ecb_reference_table`, `get_pair_all_time_extremes`, `get_us_dollar_index` and `get_legacy_euro_rate` answered without a credential.

### Which rates does it serve?

ECB reference rates via Frankfurter and Federal Reserve H.10 series via FRED, per the tools' own `sources` and `provenance` blocks. The archive starts in 1971.

### What happens when a requested date is a holiday or weekend?

`get_exchange_rate_by_date` carries back to the nearest prior fixing within 5 calendar days and never forward; the response says whether it carried back.

### Why did a rate lookup for a pre-euro currency return a monthly date?

`get_legacy_euro_rate` serves Fed H.10 monthly averages for DEM, FRF, ITL, ESP and NLG, so `asOfDate` is the month start (1998-12-01 for a 1998-12-31 request).

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 17, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december17-2026-evening)
