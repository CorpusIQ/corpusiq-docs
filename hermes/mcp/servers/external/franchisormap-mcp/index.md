---
title: "FranchisorMap MCP - US Franchise FDD and SBA Loan Data"
description: "Search 1,989 US franchise FDD filings, SBA loan outcomes and ZIP-level market fit through six keyless tools."
category: "Business Intelligence"
stars: "mcpservers.org canonical addition, December 19, 2026"
added: 2026-12-19
source: "mcpservers.org canonical addition (servers/17, 2026-12-19) and https://franchisormap.com/mcp initialized, listed and driven on 2026-12-19; franchisormap.com pricing and methodology text read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, franchise, fdd, sba, lending, market-data, remote]
last_updated: "2026-12-19"
---

# FranchisorMap MCP

**Compare opening costs, royalties, outlet growth, SBA loan outcomes and ZIP-level market fit across 1,989 US franchise records from public state FDD filings and federal SBA data. Six tools, no account and no API key.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://franchisormap.com/mcp
Auth:          None (keyless)
Tools:         6 (brand search, brand compare, ZIP territory score, whitespace, SBA lenders, Q&A)
Registry:      no Official MCP Registry record found for this server on 2026-12-19
Category:      Business Intelligence
```

## The handshake, measured

`initialize` at `https://franchisormap.com/mcp` answered **HTTP 200** on protocol **2025-03-26** as `franchisormap` **1.0.0**. The response carried no `instructions` string. `tools/list` answered **HTTP 200** with **6** tools.

## Six tools

| Tool | What it does |
|---|---|
| `search_franchises` | Filter the 1,989-brand corpus by query, budget ceiling, Item 19 disclosure, SBA availability or absentee eligibility |
| `compare_brands` | Side-by-side record for two brand slugs: investment range, fees, units, growth, risk score, SBA loans and top lender |
| `score_zip_territory` | 5D market data for a 5-digit US ZIP: demographics, daytime employment, business growth, venues, mapped franchises and whitespace specialties |
| `find_franchisor_whitespace` | Markets where a brand has room, with optional state, household-income floor and a tilt toward daytime, remote-work, growth or anchor density |
| `find_sba_lenders` | SBA 7(a) and 504 lender outcomes by state, loan count, volume, median loan and charge-off rate |
| `ask_registry` | Natural-language question over brands, clauses, changes, earnings, lenders, markets, co-tenancy, risk audit and Item 8 supply scopes |

## A compare driven: McDonald's against Dunkin'

`compare_brands` with `mcdonald-s-mn-10` and `dunkin-mn-5407` answered **HTTP 200**:

| Field | McDonald's | Dunkin' |
|---|---|---|
| Risk score | 66.8 | 79.2 |
| Bankability (of 6) | 5 | 6 |
| Franchised / total units | 12,772 / 13,457 | 8,744 / 8,780 |
| Net unit growth, 1 year | 0.06% | 3.3% |
| Closure turnover, 3 years | 1.46% | 1.61% |
| Opening investment (Item 7) | $1,470,500 to $2,642,000 | $532,400 to $1,832,500 |
| Initial fee | $2,500 | $22,500 |
| Item 19 disclosed | yes (gross profit) | yes |
| SBA loans / total volume | 8 / $16,157,300 | 128 / $118,736,800 |
| Top SBA lender | Fifth Third Bank, 25% share | Byline Bank, 9.4% share |

Each brand record carries its primary source URL (a Minnesota CARDS franchise registration document for both of these), the latest fiscal year (2023) and latest FDD year (2024) where known.

## SBA lenders and a ZIP territory driven

`find_sba_lenders` with `limit: 5` returned The Huntington National Bank first: **3,250** loans, **440** distinct brands, **45** states, **$1,038,530,500** total volume, median loan **$188,450**, charge-off **4.83%** (0.75 points below the national rate), latest fiscal year 2026. Its top brands: Subway 111 loans, X-GOLF 97, Mighty Dog Roofing 96, Ellie Mental Health 83, HOTWORX 71, Ace Hardware 58 at a 10.3% charge-off. The second lender, United Midwest Savings Bank, carried **1,919** loans at a **15.11%** charge-off (9.53 points above national).

`score_zip_territory` for ZIP `85254` (Scottsdale, AZ) returned population **45,558**, median household income **$123,203**, median home value **$785,700**, median rent **$2,156**, college-educated **62.4%**, children **25.1%**, remote workers **29.3%**, job ratio **1.71**, tier **Employment Hub**, **339** venues and mapped outlets, and whitespace specialties including dog training, Mexican and Tex-Mex, and pretzels.

`ask_registry` with a franchisee-persona question returned a synthesized answer with numbered citations to brand records, a scope count of **706** brands and a caveat that Item 19 figures are historical filing cohorts, not net profit or future results.

## Two limits recorded

- **The budget filter is not strict.** `search_franchises` with `query: "coffee"`, `max_investment_usd: 500000` and `require_item19: true` returned 5 rows, one of them Cabin Coffee Co. with `invest_low_usd` **$350,000** and `invest_high_usd` **$2,000,000**, an upper bound four times the ceiling, while the site's methodology says a budget filter includes only complete ranges at or below the ceiling. Two of the five rows returned **$0 to $0** where the range is unknown.
- **An Item 19 flag can arrive without a number.** McDonald's `has_item19: true` with `item19_metric_type: gross_profit`, while `item19_median_usd`, `item19_coverage_pct` and `item19_mean_median_ratio` were all null.

## Plans and pricing

Read on `https://franchisormap.com/` on 2026-12-19:

- The brand index and risk scores are browsable free.
- **$49 one-time** Buyer Dossier PDF for any of the 1,989 brands.
- **$149/mo** Lender Pack: unlimited PDFs across 1,989 brands plus CSV and JSON API exports.
- **$999/mo** PE Data Feed: 10 seats and the full FDD, SBA and ZIP bulk feed.
- The site states it takes no franchisor referral fees, broker commissions or pay-to-rank placements, and that the data is public state FDD and federal SBA FOIA filings, not legal, lending or investment advice.

## Where this earns its place

The catalog had no US franchise-disclosure record before this entry: no prior guide mentions FDD or franchise disclosure data, and the franchise mentions elsewhere are only operator personas ([Small Business Intelligence](/hermes/mcp/servers/external/small-business-intelligence-mcp/), [Zip Codes MCP](/hermes/mcp/servers/external/zip-codes-mcp/), [LLC Formation MCP](/hermes/mcp/servers/external/llcformation-mcp/)). FranchisorMap puts the Item 7 cost range, Item 19 earnings flag, unit growth, SBA loan performance and ZIP-level demand in one read-only server, which is the evidence an operator or lender assembles by hand from state registries and the SBA file. It pairs naturally with [CompBond MCP](/hermes/mcp/servers/external/compbond-mcp/) on the insurance side and [LLC Formation MCP](/hermes/mcp/servers/external/llcformation-mcp/) on entity formation.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://franchisormap.com/mcp`; `serverInfo` `franchisormap` 1.0.0, protocol 2025-03-26, **6** tools.
- `compare_brands`, `search_franchises`, `find_sba_lenders`, `score_zip_territory` and `ask_registry` each answered **HTTP 200** with the figures quoted above.
- Official MCP Registry search for `franchisormap` returned no record; a search for `franchise` returned other servers.
- No account was created; every call ran keyless.

## Frequently asked

### Do I need an account or API key?

No. The MCP server answered every tool call without an account or key. The paid products on the website are PDF dossiers, bulk exports and the API.

### What is an Item 19 disclosure?

Item 19 of a Franchise Disclosure Document is the franchisor's financial performance representation. FranchisorMap records whether a brand discloses one and which metric type it uses, plus a caveat per record.

### Where do the numbers come from?

Public state FDD filings and federal SBA FOIA filings. A brand record carries its primary source URL; the compare output quoted Minnesota CARDS registration documents. The site labels missing figures as unknown and disclaims legal, lending or investment advice.

### Does the budget filter work exactly as described?

Not quite on the test: a `max_investment_usd` ceiling of 500,000 returned a brand whose upper bound is $2,000,000, and unknown ranges came back as $0 to $0. Check the returned high bound rather than trusting the filter.

### Can I pull the raw data?

The site offers a paid PE Data Feed with the full FDD, SBA and ZIP bulk feed, while the server's own tools are read-only lookups.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Night)](/hermes/mcp/sweeps/sweep-december19-2026-night)
- [CompBond MCP](/hermes/mcp/servers/external/compbond-mcp/)
- [Small Business Intelligence MCP](/hermes/mcp/servers/external/small-business-intelligence-mcp/)
- [Zip Codes MCP](/hermes/mcp/servers/external/zip-codes-mcp/)
- [LLC Formation MCP](/hermes/mcp/servers/external/llcformation-mcp/)
