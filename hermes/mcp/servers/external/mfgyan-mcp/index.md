---
title: "MF Gyan MCP: An Indian Fund, Priced by Its Own History"
description: "Three keyless tools over AMFI daily NAVs: past returns, rolling windows with worst and best tenths, the worst fall and its recovery, and renamed schemes."
category: "Finance"
stars: "n/a (hosted; keyless, read-only)"
added: 2026-12-12
source: "mcp.so submission queue filing #9607 read 2026-12-12 and the vendor methodology page at mfgyan.com/methodology; POST initialize, tools/list and six tools/call requests on https://mfgyan.com/mcp read 2026-12-12 between 10:05Z and 10:22Z; NAV for scheme 118989 and 120503 cross-checked against portal.amfiindia.com/spages/NAVAll.txt the same morning"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, finance, mutual-funds, india, amfi, keyless, read-only, remote-mcp]
last_updated: "2026-12-12"
---

# MF Gyan MCP

**A fund's one-year return is the least useful number a fund page publishes, and it is the number every fund page leads with.** Three-year CAGR is better and still one path through one history. What a person deciding actually needs is the distribution: how the same fund behaved from every start date, not just from today's. MF Gyan computes that from AMFI's own daily NAVs and hands it back with no account, no key and no opinion about whether to buy.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mfgyan.com/mcp
Auth:          none
Tools:         3, all read-only
Full renamed:  https://mfgyan.com/funds/renamed
Server:        mfgyan 1.0.0, "MF Gyan: Indian mutual fund data"
```

## The handshake, measured

`initialize` answered **200** in **882 ms** with no credential as **mfgyan 1.0.0**. `tools/list` answered **200** in **838 ms** with **3** tools: `search_funds` (query, optional limit 1 to 20, default 10), `get_fund` (AMFI scheme code), and `list_renamed_funds` (optional query). Six calls were driven. The two handshake timings are the slowest of the night's pass, which is the honest cost of a cold upstream.

## What it returned, driven

**A search that separates the plans.** `search_funds` on `hdfc mid cap` returned **8** rows, and the eight are the point: the same fund appears as Direct Growth **118989**, Direct IDCW **118988**, Regular Growth **105758** and Regular IDCW **105757**, with HDFC Large & Mid Cap beside it as **130498**, **130499**, **130496** and **130497**. Each row carries `formerly: "HDFC Mid Cap Opportunities Fund"`, `still_priced: true` and its own page. A search that returned one code would be guessing which plan the person meant.

**A five-year number, and the history under it.** `get_fund` on **118989** returned the AMFI name `HDFC Mid Cap Fund - Direct Plan - Growth Option`, ISIN **INF179K01XQ0**, latest NAV **232.817** dated **10-12-2026**, first NAV **01-01-2013**, and returns of **5.28%** over one year, **14.11%** three-year CAGR, **18.56%** five-year and **19.79%** since launch. Then the rolling table, which is the reason to call this server instead of reading a fund page: over **3,184** one-year start dates the median was **16.58%**, the worst tenth was **-3.68%**, the best tenth **66.81%**, and **86.6%** of starts were positive; over **2,692** three-year starts the median was **22.79%** with **96%** positive; over **2,199** five-year starts the median **18.34%** with a worst tenth of **9.84%** and **100%** positive; over **967** ten-year starts the median **19.57%** inside a **17.83%** to **23.13%** band.

**The fall, dated.** `worst_fall` returned **39.5%** from a peak on **08-01-2018** to a low on **23-03-2020**, recovering on **20-11-2020**, **35** weeks from the low. That is the same number a chart shows and a fund page does not, because the page's own window starts after the fall.

**A rename, with the fund house's document behind it.** `get_fund` on **120503** returned `Axis ELSS- Tax Saver Fund` with `formerly: "Axis Long Term Equity Fund"`, renamed **8 Dec 2023**, and the source as an axismf.com factsheet link, plus NAV **119.1465** on **10-12-2026**, ISIN **INF846K01EW2**, and **9.22%** one year against **11.47%** three-year and **7.64%** five-year CAGR.

**A cross-check against the source of record.** The NAV file at `portal.amfiindia.com/spages/NAVAll.txt`, read the same morning, carries **118989** at **233.351** and **120503** at **119.8303**, both dated **11-Dec-2026**, against the same two ISINs. So the identity is exact and the server's latest value is one publication day behind AMFI at the moment of reading.

**Every rename in one call.** `list_renamed_funds` with no argument returned **44** rows with `total: 44` and a pointer to the full list, each row carrying `former_name`, `current_name`, `fund_house`, `renamed` and the fund house's own source document. Filtering by `hdfc` returned **2**.

## Two things to know before wiring it in

- **The schema has no `limit` on the rename list.** Passing `limit: 5` returns all **44** rows, because the tool declares only `query` and ignores the unknown argument rather than rejecting it. A caller that expects to page this list gets the whole thing every time.
- **The NAV lags AMFI by a publication day.** The vendor page says nightly refresh; at **10:10Z** on 12 December the newest NAV it held was **10-12-2026** while AMFI already served **11-Dec-2026**. For a research question that is immaterial. For anything that must match a statement, read AMFI directly and use this server for the derived statistics.

## Where this earns its place

The rolling-return table is the shape of answer a model cannot produce and a fund page will not publish: a median, both tails and the share of starts that cleared a threshold, over a stated count of start dates. That is the difference between a claim about a fund and a description of it.

It is also a clean statement of what the server does not do. Every response ends with the same note - past data from AMFI daily NAVs, not a forecast, not investment advice, and MF Gyan is not SEBI-registered - and the methodology page states that returns are computed from NAVs rather than from index or benchmark figures. The coverage is Indian mutual funds only; nothing here answers about a US fund, an ETF or a bond.
