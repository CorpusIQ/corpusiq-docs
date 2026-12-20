---
title: "InterestRateHistory MCP - U.S. Mortgage and Treasury Rates"
description: "Ten tools over independent U.S. rate history: mortgage rates, Treasury curves, FOMC decisions, SOFR and CPI-U, plus a mortgage calculator."
category: "Finance / Reference Rates"
stars: "mcpservers.org servers/17 arrival, December 20, 2026"
added: 2026-12-20
source: "mcpservers.org servers/17 and servers/18 arrival, December 20, 2026 midday sweep; https://www.interestratehistory.com/mcp answered keyless initialize 200 on 2026-12-20 and nine calls were driven; registry com.interestratehistory/interestratehistory 1.0.0 published 2026-12-18T02:19:52Z; https://www.interestratehistory.com/llms.txt read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, finance, interest-rates, treasury, mortgage, fomc, keyless]
last_updated: "2026-12-20"
---

# InterestRateHistory MCP

**The U.S. rate archive behind one keyless endpoint: 30 and 15 year mortgage benchmarks, the Treasury par and TIPS curves, FOMC decisions back to 2022, SOFR and EFFR, CPI-U and the real-rate arithmetic over them.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.interestratehistory.com/mcp
Auth:          None for 8 tools; 2 metered tools take x402 USDC on Base or a Bearer key
Tools:         10 (8 free, 2 metered)
Registry:      com.interestratehistory/interestratehistory 1.0.0 (Official MCP Registry)
Category:      Finance / Reference Rates
License:       MIT (github.com/ticklayer/interestratehistory)
```

## The handshake, measured

A keyless `initialize` at `https://www.interestratehistory.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `interestratehistory` version **1.0.0**. `tools/list` answered **HTTP 200** with **10** tools.

## Ten tools

| Tool | Free or metered | What it returns |
|---|---|---|
| `get_live_interest_rates` | Free | Latest readings for the series: mortgage benchmarks, Treasury yields, fed funds, SOFR and TIPS real yield, with previous value, change in basis points and a Fisher real rate |
| `get_rates_by_date` | Free | As-of rates for a date, each with its observation date, source and a `carriedForward` flag, plus CPI and Fisher adjustments |
| `get_treasury_yield_curve` | Free | Nominal and TIPS curves for the latest date with slopes in basis points |
| `get_yield_spreads` | Free | History for one spread: 10y-2y, 10y-3m, mortgage-10y or the 10y breakeven, with summary statistics and a chart array |
| `get_fomc_rate_history` | Free | FOMC decisions, most recent first, with target range, change, action and chair |
| `calculate_mortgage_payment` | Free | Fixed-rate principal and interest for a loan, optionally at the current PMMS benchmark |
| `get_all_time_rate_extremes` | Free | All-time high and low per series with the date and the distance from today |
| `calculate_real_interest_rate` | Free | Fisher, linear and after-tax real rates, optionally using the archive CPI |
| `get_rate_history_series` | Metered | A date-ranged daily or monthly series for one benchmark (0.02 USDC) |
| `batch_rates_by_dates` | Metered | Up to 250 dated readings in one call (0.05 USDC) |

## What the free tools returned

**Live readings.** `get_live_interest_rates` answered `generatedAtUtc: 2026-12-20T04:14:14Z`, `asOfDate: 2026-12-18`: 30-year mortgage **7.15** (2026-12-17, prev **7.23**, **-8** bps, source `fred_v1`, basis `pmms_survey`), 15-year mortgage **6.55**, 10-year Treasury **4.98**, 2-year **4.81**, 30-year **5.37**, 3-month **4.42**, each with `changeBps` and a `realFisherRate`.

**The curve.** `get_treasury_yield_curve` with no argument returned the **2026-12-18** curve: 1m **4.31**, 3m **4.42**, 6m **4.61**, 1y **4.74**, 2y **4.81**, 5y **4.82**, 10y **4.98**, 20y **5.41**, 30y **5.37**; the TIPS real curve 5y **2.69**, 10y **2.84**, 30y **3.22**; spreads 10y-2y **17** bps, 10y-3m **56**, 30y-5y **55**, mortgage-10y **217**, 10y breakeven **2.14**; neither 2s10s nor 3m10y inverted.

**A spread history.** `get_yield_spreads` for `10y-2y-yield-curve` returned **12,634** observations since **1976-06-01**, mean **84.2** bps, median **77**, min **-241** (1980-03-20), max **291**, p10 **-26**, p90 **218.7**, latest **17** on **2026-12-18**.

**FOMC.** `get_fomc_rate_history` with no arguments returned **8** decisions for 2026 and 40 across four years: **2026-12-09** hike **25** bps to **4.00-4.25** (chair **Warsh**), 2026-09-16 hike 25, the other six holds; the 2025 run closed on three 25 bp cuts. The 2026 cycle slug reads `post-peak-recalibration`.

**All-time extremes.** `get_all_time_rate_extremes` returned the 30-year mortgage high **18.63** on **1981-10-09** and low **2.65** on **2021-01-07**; the 10-year Treasury high **15.84** on **1981-09-30** and low **0.52** on **2020-08-04**; fed funds high **22.36** on **1981-07-22** and low **0.04** on **2011-12-30**; SOFR high **5.4** on **2023-12-28** and low **0.01** on **2020-03-24**; the 10-year TIPS real yield high **3.15** on **2008-11-21** and low **-1.19** on **2021-08-03**.

**A mortgage.** `calculate_mortgage_payment` for **400,000 USD** over **30** years with no rate passed took the current PMMS **7.15** (2026-12-17) and returned monthly principal and interest **2,701.63**, total paid **972,585.73**, total interest **572,585.73**, first-month interest **2,383.33** and principal **318.29**, with an annual schedule.

**A real rate.** `calculate_real_interest_rate` for a nominal **4.0%** with a **22%** tax rate returned `cpiYoYPct` **3.73** (month **2026-11**), `realRatePct` **0.2603**, `linearPct` **0.27** and after tax **-0.588**.

**As-of lookups.** `get_rates_by_date` for **2026-12-18** returned the daily Treasury values with `carriedForward: false`, the two weekly mortgage benchmarks with `carriedForward: true` from **2026-12-17**, nulls for fed funds and SOFR, and the CPI index at **337.196**.

## The two metered tools, measured

- `get_rate_history_series` answered **HTTP 402** with an x402 v2 offer in the `PAYMENT-REQUIRED` header and the JSON-RPC error body: USDC on Base (`eip155:8453`), amount **20000** atomic units (**0.02 USDC**), USDC contract `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, `maxTimeoutSeconds: 300`, plus a Bearer key alternative (`bearer: true`).
- `batch_rates_by_dates` answered the same **402**; its tool description prices it at **0.05 USDC** for up to 250 dates in ten distinct years.
- The series description adds the shape rule: daily and monthly queries must fit inside one calendar year.

## Limits and quirks, measured

- An out-of-enum `spread` argument returned **HTTP 400** with JSON-RPC `-32602` "Invalid tool arguments" and the vendor's disclaimer, rather than a silent default.
- Weekly mortgage benchmarks carry the Thursday observation date inside a Friday-dated snapshot; the response's `carriedForward` flag says so.
- Every response carries the same disclaimer naming the sources and excluding lender fees, discount points and closing costs.
- The site publishes `llms.txt`, an OpenAPI schema, an MCP server card, an RFC 9727 API catalog, an x402 payment manifest and a `SKILL.md` at predictable paths.

## Where this earns its place

The catalog's finance shelf carried [ExchangeRateHistory MCP](/hermes/mcp/servers/external/exchangeratehistory-mcp/) (FX reference rates since 1971) and market-data quote servers; this is the first U.S. rate-history archive in the tree: Treasury par and TIPS curves, FOMC decisions with the chair, mortgage benchmarks, SOFR and EFFR, CPI-U and the real-rate arithmetic, all from one keyless endpoint with per-reading provenance. It is the sibling of ExchangeRateHistory from the same publisher.

## Verification

- `initialize` at `https://www.interestratehistory.com/mcp` answered HTTP 200 on protocol 2025-06-18 as `interestratehistory` 1.0.0; `tools/list` returned 10 tools.
- Nine keyless calls answered (eight tools plus one error path): live rates, curve, spreads, FOMC, extremes, mortgage payment, real rate, rates by date; the metered series returned 402.
- Official MCP Registry `com.interestratehistory/interestratehistory` 1.0.0, published 2026-12-18T02:19:52Z, isLatest.
- No account was created and no key was set.

## Frequently asked

### Do I need an API key or an account?

No for eight of the ten tools. `get_live_interest_rates`, `get_rates_by_date`, `get_treasury_yield_curve`, `get_yield_spreads`, `get_fomc_rate_history`, `calculate_mortgage_payment`, `get_all_time_rate_extremes` and `calculate_real_interest_rate` answered without a credential.

### Where do the rates come from?

Each reading names its source in the response: `fred_v1` for the mortgage benchmarks and FOMC series, `treasury_gov` for par and TIPS yields, `bls_v2` for CPI. The site describes itself as an independent historical reference and excludes lender fees and closing costs.

### What do the two metered tools cost?

`get_rate_history_series` asked 0.02 USDC on Base and `batch_rates_by_dates` is described at 0.05 USDC for up to 250 dates; a Bearer key is the alternative.

### Can it price a mortgage at today's rate?

Yes. `calculate_mortgage_payment` with only `loanUsd` and `termYears` uses the current PMMS benchmark and returns the monthly payment, total interest and an annual amortisation schedule.

### Does it cover the Fed's policy decisions?

`get_fomc_rate_history` returns every decision with the target range, the change in basis points, the action (hike, cut, hold) and the chair, filterable by year.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december20-2026-midday)
- [ExchangeRateHistory MCP - Official FX Rates Since 1971](/hermes/mcp/servers/external/exchangeratehistory-mcp/)
