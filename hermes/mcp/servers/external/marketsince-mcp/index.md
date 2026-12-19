---
title: "MarketSince MCP - US Economic History and Inflation"
description: "Reads 575 US economic series, 6,215 SEC company records and 1928 to 1961 NYSE prices with primary-source citations."
category: "Finance"
stars: "mcpservers.org canonical addition, December 19, 2026"
added: 2026-12-19
source: "mcpservers.org canonical addition (servers/17, 2026-12-19) and https://marketsince.com/mcp initialized, listed and driven on 2026-12-19; marketsince.com read the same day; Official MCP Registry com.marketsince/marketsince 1.0.0 isLatest"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, economics, inflation, cpi, sec, history, stocks, remote]
last_updated: "2026-12-19"
---

# MarketSince MCP

**Answer US price, rate and company-history questions from primary sources: 575 economic series, 6,215 SEC-reporting companies, and monthly NYSE stock prices for 1928 to 1961. Five read-only tools, no API key and a stated rate limit of 120 requests an hour per IP.**

```
Server type:   Remote, Streamable HTTP, read-only
Endpoint:      https://marketsince.com/mcp
Auth:          None (no API key; metered per IP)
Tools:         5 (search, inflation converter, series reader, company lookup, historical stock)
Registry:      com.marketsince/marketsince 1.0.0 (Official MCP Registry, isLatest)
Category:      Finance
```

## The handshake, measured

`initialize` at `https://marketsince.com/mcp` answered **HTTP 200** on protocol **2025-03-26** as `marketsince` **1.0.0**. The `instructions` string says every number is served with its original source and canonical URL to cite, and that the 1928 to 1961 NYSE prices are nominal as-printed per-share prices, not split-adjusted. `tools/list` answered **HTTP 200** with **5** tools, each marked read-only.

## Five tools

| Tool | What it does |
|---|---|
| `search_marketsince` | Search across 575 US government and World Bank series, 125 historical NYSE stocks and 6,215 SEC-reporting companies; filter by kind and limit |
| `convert_inflation` | Convert a USD amount between any two years from 1774 to the latest BLS CPI month |
| `get_series` | Read an economic series by id or slug with start and end year and up to 200 points |
| `lookup_company` | Resolve a ticker or company name to an SEC-reporting company record |
| `get_historical_stock` | Monthly prices for a 1928 to 1961 NYSE stock with yearly close, high and low and the source issue citation |

## Driven: inflation, a company and a 1950 stock price

- `search_marketsince` for `inflation` returned the CPI-U annual series (`cpi_all_nsa_bls_a`, 1913 to 2025, BLS), the monthly CPI-U to 2026-11, the seasonally adjusted CPI from 1947, a BLS Handbook estimate for 1800 to 1912 (index 1967=100) and core CPI from 1957.
- `convert_inflation` for **$100 from 1913 to 2025** returned **$3,251.95**, a multiplier of **32.5195** and cumulative inflation of **3,151.95%**, citing the BLS Consumer Price Index (CPI-U, NSA) with a canonical URL of `https://marketsince.com/inflation/1913/`.
- `lookup_company` for `AAPL` returned one match: Apple Inc., described as Electronic computers, on SEC EDGAR XBRL filings from 2009 onward.
- `get_historical_stock` for `IBM` with `start_year: 1950` and `end_year: 1951` returned the 1928 to 1957 span and 256 verified months. For 1950: close **216**, high **240**, low **191**, 7 months, issue Jan 1951 p. 22. For 1951: close **204**, high **223**, low **199.5**, 8 months, issue Dec 1951 p. 22. The record repeats that the figures are as-printed nominal USD per share on the NYSE, not split-adjusted or dividend-adjusted, and that IBM split repeatedly in the period.

The website on the same day showed the kind of question the data answers: gold in 1980 at $607.83 an ounce, mortgage rates in 1981 at 16.63%, $100 from 1950 equal to $1,394 in November 2026 dollars, and Apple revenue of $478.8B in fiscal 2026.

## Where this earns its place

The catalog carries modern market and filing data ([SEC EDGAR MCP](/hermes/mcp/servers/external/sec-edgar-mcp/)) and statutory reference data ([CompBond MCP](/hermes/mcp/servers/external/compbond-mcp/)). MarketSince is the historical spine: CPI back to 1774, an inflation converter that spans three CPI regimes, and pre-SEC NYSE prices with the page of the source cited. Every answer names its source and canonical URL, which makes it a citable source for operator briefings, board slides and questions about what a number used to mean.

## Plans and pricing

- The MCP server is free and read-only, with no API key for metered lookups and a rate limit stated at 120 requests an hour per IP.
- Per-series CSV downloads are free with an email signup on the website.
- Each response carries the terms URL.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://marketsince.com/mcp`; `serverInfo` `marketsince` 1.0.0, protocol 2025-03-26, **5** tools.
- `search_marketsince`, `convert_inflation`, `lookup_company` and `get_historical_stock` each answered **HTTP 200**; figures quoted above, `isError: false`.
- Official MCP Registry `com.marketsince/marketsince` 1.0.0 `isLatest`.
- No account was created and no API key was used.

## Frequently asked

### Is an API key required?

No. The MCP endpoint answered every call without a key; the stated limit is 120 requests an hour per IP.

### How far back does the data go?

The inflator reaches 1774 through the Warren-Pearson wholesale index for 1774 to 1799, the BLS Handbook estimate for 1800 to 1912 and CPI-U from 1913. The stock-price dataset covers 1928 to 1961.

### Are the 1928 to 1961 stock prices comparable to today's?

No. They are as-printed nominal prices per share, not adjusted for splits or dividends, so they are only comparable on their own terms.

### Can I quote a price without a citation?

The server's own instructions ask for the original source and the canonical URL returned with each value; every response carries both.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Night)](/hermes/mcp/sweeps/sweep-december19-2026-night)
- [SEC EDGAR MCP](/hermes/mcp/servers/external/sec-edgar-mcp/)
- [CompBond MCP](/hermes/mcp/servers/external/compbond-mcp/)
- [American Spend MCP](/hermes/mcp/servers/external/americanspend-mcp/)
