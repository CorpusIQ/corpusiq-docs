---
title: "KR Data Hub MCP - Korean DART Financials in English"
description: "Eight tools over 350 Korean listed companies: English DART financials and 90-day disclosures, three free sample tickers, x402 paid."
category: "Finance"
stars: "mcp.so submission #10276, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10276 (Korean DART English Financials, December 20, 2026 night sweep); https://krdata-dart-api.krdata.workers.dev/mcp initialized, listed and driven keyless on 2026-12-20; registry record io.github.zenithse1211/korea-dart-english-financials 1.0.0 published 2026-12-20T04:49:56Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, finance, korea, dart, financials, disclosures, x402, remote]
last_updated: "2026-12-20"
---

# KR Data Hub MCP - Korean DART Financials in English

**Eight tools put standardized English financial statements and 90-day disclosure events for 350 Korean listed companies in reach, with three free sample tools and five x402-paid calls at $0.01 to $0.05.**

```
Server type:   Remote, Streamable HTTP, stateless JSON-RPC 2.0
Endpoint:      https://krdata-dart-api.krdata.workers.dev/mcp
Auth:          None for the three sample tools; x402 USDC on Base for the five paid tools
Tools:         8 (5 paid, 3 free sample)
Registry:      io.github.zenithse1211/korea-dart-english-financials 1.0.0 isLatest
Category:      Finance
Snapshot:      2026-12-19 KST, schema dart-en-v1
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `krdata-dart-api` **1.0.0**, titled "KR Data Hub: Korean DART English Financials & Disclosures API". The instructions state the scope: 350 Korean listed companies (KOSPI 200 + KOSDAQ 150), free sample tools for 10 tickers, and x402 paid tools at $0.01 to $0.05 USDC on Base per call, where `tools/call` never moves funds and returns the live payment requirements instead.

`tools/list` answered **HTTP 200** with **8** tools:

| Tool | Price | What it returns |
|---|---|---|
| `get_company_financials` | $0.02 | annual standardized statement, 33 items over up to 3 fiscal years (FY2025, FY2024, FY2023), computed ratios and filing numbers |
| `get_quarterly_financials` | $0.02 | 2025 Q1 to Q4 3-month and year-to-date figures with prior-year comparatives and margins |
| `get_recent_disclosures` | $0.01 | 90-day filing events with English title, event type, tags, one-sentence summary, amendment flag, receipt number and viewer links |
| `get_company_profile` | $0.01 | ticker, DART corp_code, English and Korean name, market, index membership, industry code, CEO, establishment date, website, address |
| `get_company_snapshot` | $0.05 | profile, 3 years of annual financials, 4 quarters of 2025 and 90 days of disclosures in one call |
| `list_sample_companies` | free | the 10 sample tickers with profiles and a 90-day disclosure count |
| `get_sample_financials` | free | FY2023 to FY2025 annual and 2025 Q1 to Q4 financials for a sample ticker |
| `get_sample_disclosures` | free | 90-day tagged disclosure events for a sample ticker |

The three free tools are rate-limited at **30 requests per 60 seconds per IP**, cached for 3,600 seconds, per their own descriptions.

## Driven keyless: Samsung Electronics, FY2025 to FY2023

`list_sample_companies` returned 10 tickers: 005930 Samsung Electronics, 000660 SK hynix, 005380 Hyundai Motor, 035420 NAVER, 105560 KB Financial Group, 247540 ECOPRO BM (KOSDAQ), 068270 Celltrion, 012330 Hyundai Mobis, 373220 LG Energy Solution and 000810 Samsung Fire & Marine Insurance.

`get_sample_financials` for **005930** returned three annual statements and four quarters:

| Fiscal year | Revenue (KRW) | Operating income | Net income | Total assets | Total equity | Operating cash flow |
|---|---|---|---|---|---|---|
| FY2025 | 333,605,938,000,000 | 43,601,051,000,000 | 45,206,805,000,000 | 566,942,110,000,000 | 436,320,337,000,000 | 85,315,148,000,000 |
| FY2024 | 300,870,903,000,000 | 32,725,961,000,000 | 34,451,351,000,000 | 514,531,948,000,000 | 402,192,070,000,000 | 72,982,621,000,000 |
| FY2023 | 258,935,494,000,000 | 6,566,976,000,000 | 15,487,100,000,000 | 455,905,980,000,000 | 363,677,865,000,000 | 44,137,427,000,000 |

The computed ratios on the FY2025 statement: operating margin **13.0696%**, net margin **13.551%**, gross margin **39.3789%**, revenue year over year **10.8801%**, operating income year over year **33.2308%**, net income year over year **31.2193%**, ROE **10.7826%**, ROA **8.3602%**, debt to equity **29.9371%**, current ratio **232.7615%** and free cash flow **37,792,969,000,000**. The arithmetic checks by hand: 43,601,051 / 333,605,938 = 13.07%, and 333,605,938 / 300,870,903 - 1 = 10.88%.

The quarterly block carries 2025Q1 to 2025Q4. The 2025Q4 row is flagged `is_derived: true` and `reported_in: "FY2025"` (Q2 = H1 minus Q1 and Q4 = FY minus 9M, per the response's own note), and reports **93,837,371,000,000** revenue for the quarter against 333,605,938,000,000 for the year.

## Driven keyless: 90-day disclosures

`get_sample_disclosures` for **005930** returned **147** events in the window **2026-09-21 to 2026-12-19**: `insider_holding_report` 106, `related_party_transaction` 15, `other_disclosure` 8, `largest_shareholder_change` 5, `earnings_release` 3, `merger_acquisition` 2, `ir_event` 2, `treasury_stock_disposal` 2, `capital_increase` 1, `periodic_report` 1, `dividend` 1 and `treasury_stock_acquisition` 1 (sum 147). Each event carries the English title, a one-sentence summary, `rcept_no`, and English and Korean viewer links.

For **000660** SK hynix the same call returned **36** events, led by the same two types (insider holding and other disclosure, 11 each).

## The paid boundary, measured

A `get_company_financials` call on a sample ticker answered HTTP **200** with `ok: false`, `error: PAYMENT_REQUIRED` and a JSON body naming the GET endpoint (`/v1/x402/company-financials?ticker=...&years=3`), the price **0.02 USDC**, asset **0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913**, x402 version 1 or 2 and the `X-PAYMENT` / `PAYMENT-SIGNATURE` headers. `get_recent_disclosures` quoted **0.01 USDC** and `get_company_snapshot` quoted **0.05 USDC**.

An out-of-coverage ticker (`123456`) returned the same PAYMENT_REQUIRED response, so the 350-company coverage is not validated before payment; read the schema's "one of the 350 covered companies" note before spending.

## Limits, measured

- Coverage is 350 companies (KOSPI 200 + KOSDAQ 150); the free sample is 10 tickers only.
- The snapshot is **2026-12-19 KST** and the response labels itself `free_sample: true`, `live: false`, "not investment, legal, or tax advice" and "as filed" from the FSS Open DART English API.
- Annual lines are CFS basis for Samsung; `sector_schema` differs by company (non_financial, insurance, financial).
- Q2 and Q4 are derived arithmetic (H1 minus Q1, FY minus 9M) and are flagged `is_derived: true`.
- The server is stateless JSON-RPC; no `Mcp-Session-Id` was needed.

## Where this earns its place

The catalog already carries two Korean data servers, [Gaja Map MCP](/hermes/mcp/servers/external/gajamap-mcp/) (places and transit) and [PAROS Work Calculator MCP](/hermes/mcp/servers/external/paros-workcalc-mcp/) (payroll and severance), but no source of Korean listed-company financials. English-normalized DART statements with the receipt number on every figure fill that gap, and the free sample tier makes evaluation possible before any payment.

## Verification

- `initialize`, `tools/list`, `list_sample_companies`, `get_sample_financials` (005930) twice, `get_sample_disclosures` (005930 and 000660), and 5 paid-tool `tools/call` probes: all answered **HTTP 200** on 2026-12-20 at https://krdata-dart-api.krdata.workers.dev/mcp; protocol 2025-06-18.
- Official MCP Registry search `zenithse1211`: `io.github.zenithse1211/korea-dart-english-financials` 1.0.0, published 2026-12-20T04:49:56Z, remote streamable-http on the same endpoint.
- No account was created; no payment was made.

## Frequently asked

### Do I need an account to use the Korean DART tools?
No. `initialize` and `tools/list` are keyless, and three sample tools answer freely for 10 tickers. The five paid tools require an x402 payment in USDC on Base.

### Which Korean companies are covered?
350 listed companies (KOSPI 200 plus KOSDAQ 150). The free sample belongs to 10 tickers including Samsung Electronics, SK hynix and Hyundai Motor.

### What does the free sample return for Samsung?
FY2023 to FY2025 annual statements, 2025 quarters, and 147 disclosure events for 005930, with revenue of 333,605,938,000,000 KRW for FY2025 and an operating margin of 13.0696%.

### Are the quarterly numbers as filed?
Q1 and Q3 come from interim reports; Q2 and Q4 are derived (H1 minus Q1, FY minus 9M) and labelled `is_derived: true`.

### Is this investment advice?
No. The response carries a disclaimer: factual historical data as filed from the FSS Open DART English API, with no recommendations, ratings, forecasts or trading signals.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Night)](/hermes/mcp/sweeps/sweep-december20-2026-night)
- [Gaja Map MCP - Korean Places, Addresses and Transit](/hermes/mcp/servers/external/gajamap-mcp/)
- [PAROS Work Calculator MCP - Korean Payroll and Severance](/hermes/mcp/servers/external/paros-workcalc-mcp/)
