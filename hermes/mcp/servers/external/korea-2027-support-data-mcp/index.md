---
title: "Korea 2027 Support Data MCP - Grants and Youth Policies"
description: "Free sample rows from four Korean government datasets: 139 support notices, 103 startup deadlines, youth policies and 2027 payroll rates."
category: "Data & Analytics"
stars: "mcp.so submission #10322, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10322 (korea-2027-support-data, December 20, 2026 night sweep); repository github.com/GeunwooH/korea-2027-support-data cloned and mcp/server/index.js driven over stdio on 2026-12-20 (initialize, tools/list, six tools/call requests); registry record io.github.GeunwooH/korea-2027-support-data 1.1.0 published 2026-12-20T10:01:20Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, korea, government-grants, startup, youth-policies, payroll, stdio, local]
last_updated: "2026-12-20"
---

# Korea 2027 Support Data MCP

**Three local tools list seven Korean government datasets, return free sample rows with a keyword filter, and show the account-less x402 purchase request for the full file. Fresh samples, dated 2026-12-20, in Korean and English.**

```
Server type:   Local, stdio (node 18+, no dependencies)
Run:           node mcp/server/index.js (repo GeunwooH/korea-2027-support-data, mcp/ package 1.1.0)
Auth:          None
Tools:         3 (list_datasets, get_sample, how_to_buy)
Registry:      io.github.GeunwooH/korea-2027-support-data 1.1.0 isLatest
Category:      Data & Analytics
License:       MIT server, CC BY 4.0 samples; full file personal and commercial use, no resale
```

## The handshake, measured

`node mcp/server/index.js` started a stdio server; `initialize` answered on protocol **2025-06-18** as `korea-2027-support-data` version **1.1.0** with instructions: "Korea 2027 support programs, startup deadlines and youth policies. Free sample rows; full files on WURK." `tools/list` returned **3** tools:

| Tool | Arguments | What it returns |
|---|---|---|
| `list_datasets` | none | 7 datasets with row counts, columns, formats, source, `dataAsOf`, licence, sample URLs, buy URL and product id |
| `get_sample` | `dataset`, optional `keyword`, `limit` | free sample rows of one dataset (12 to 15 rows), with the full row count |
| `how_to_buy` | `dataset` | the WURK store page, price and the x402 purchase request body (the server never pays) |

An unknown dataset name returned `isError: true` and the list of known datasets: youth-policies-en, youth-policies-ko, support-programs-en, support-programs-ko, startup-deadlines-en, startup-deadlines-ko, payroll-rates-2027.

## The seven datasets, measured

`list_datasets` returned `updated: 2026-12-20` and these counts:

| Dataset | Language | Rows | Formats |
|---|---|---|---|
| `youth-policies-en` | en | 255 | xlsx, csv |
| `youth-policies-ko` | ko | 720 | xlsx, csv |
| `support-programs-en` | en | 139 | xlsx, csv |
| `support-programs-ko` | ko | 139 | xlsx, csv |
| `startup-deadlines-en` | en | 103 (103 calendar events) | ics, xlsx, csv |
| `startup-deadlines-ko` | ko | 103 (103 calendar events) | ics, xlsx, csv |
| `payroll-rates-2027` | ko + en | 15 | xlsx, csv |

Sources named in the payload: bizinfo.go.kr for the support notices, k-startup.go.kr for the startup deadlines, youthcenter.go.kr for the youth policies, and moel.go.kr, mohw.go.kr and nps.or.kr for the payroll rates.

## Driven: samples from three datasets

- `get_sample` on `support-programs-en` with keyword `startup` returned 12 sample rows of 139. Row one: the **2027 Overseas Shared Logistics Center Program**, deadline **2026-12-20**, run by KOTRA for the Ministry of Trade, Industry and Energy, open to Korean SMEs exporting, supporting up to **KRW 13 million** per trade office, with both a bizinfo.go.kr and an original KOTRA link.
- `get_sample` on `startup-deadlines-en` returned 15 sample rows of 103. Row one: Korea Aerospace University Business Incubation Center new tenant recruitment, deadline **2026-12-20**, region Gyeonggi-do, pre-founders or startups under 5 years.
- `get_sample` on `payroll-rates-2027` returned 5 sample rows of 15: the 2027 minimum wage is **10,700 KRW** an hour against 10,320 in 2026 (+380, +3.7%), a **2,236,300 KRW** monthly figure for 40 hours a week against 2,156,880 in 2026, and the national pension contribution rate rises to **10.0%** (employee 5.0%, employer 5.0%) from 9.5%. The arithmetic checks: 209 hours x 10,700 = 2,236,300. Each row carries its legal basis and a source link.

## Driven: the purchase path

`how_to_buy` on `support-programs-en` returned the WURK store page, the product name ("Korea 2027 government support programs in English: 139 official notices for foreign founders (Excel + CSV)"), a price of **4.44 USD**, and the x402 request: POST https://api.wurk.fun/store/purchase with `productId`, `network: "base"` and an idempotency key, `accountRequired: false`, paid in USDC on Base, with the server never paying or signing.

## Limits, measured

- The free sample is 12 to 15 rows per dataset, not the full file; the full file is a separate x402 purchase at 4.44 USD for the 139-row English support programmes.
- The server is a storefront around local sample data: no live government API call happens at query time, so freshness is the `dataAsOf: 2026-12-20` stamp.
- Both the repository (created 2026-12-20) and version 1.1.0 (published 2026-12-20T10:01:20Z) are hours old at first sight; 1.0.1 landed earlier the same morning.
- No npm package exists: the install path is the GitHub repository, Node 18 or later, no dependencies.
- `get_sample` fields are dataset-specific; read the column list from `list_datasets` first.

## Where this earns its place

Two Korean entries sit in the catalog already, [PAROS Work Calculator MCP](/hermes/mcp/servers/external/paros-workcalc-mcp/) for payroll arithmetic and [Gaja Map MCP](/hermes/mcp/servers/external/gajamap-mcp/) for places. This adds the first Korean government-support dataset: live 2027 notices and deadlines in English with the source link on every row, free samples to judge coverage, and a machine-payable path to the full file for a foreign founder or an agent working on Korean market entry.

## Verification

- `node mcp/server/index.js` from the cloned repository: stdio `initialize` answered on protocol 2025-06-18 as `korea-2027-support-data` 1.1.0; `tools/list` returned **3** tools.
- Six `tools/call` requests answered: `list_datasets`, four `get_sample` (one a refusal listing the known datasets), one `how_to_buy`; figures quoted above.
- Official MCP Registry search `korea-2027-support-data`: `io.github.GeunwooH/korea-2027-support-data` 1.1.0, published 2026-12-20T10:01:20Z, and 1.0.1 at 2026-12-20T09:34:35Z, status active.
- No account was created; no payment was made.

## Frequently asked

### Does the server need an API key?
No. It runs locally over stdio with Node 18 or later and no dependencies.

### Are the samples complete datasets?
No. `get_sample` returns 12 to 15 rows and the full row count (139 support notices, 103 deadlines, 15 payroll rows); the full files are bought through WURK with x402 USDC.

### What is the 2027 Korean minimum wage?
10,700 KRW an hour and 2,236,300 KRW a month for 40 hours a week, up 3.7% from 2026, alongside a 10.0% national pension contribution rate.

### Can the server buy the full file by itself?
No. `how_to_buy` returns the x402 request body and the instruction says the server never pays or signs; the caller pays.

### What licence covers the data?
The server is MIT; the samples are CC BY 4.0; the full file licence allows personal and commercial use including AI grounding but not resale of the file as is.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Night)](/hermes/mcp/sweeps/sweep-december20-2026-night)
- [PAROS Work Calculator MCP - Korean Payroll and Severance](/hermes/mcp/servers/external/paros-workcalc-mcp/)
- [Gaja Map MCP - Korean Places, Addresses and Transit](/hermes/mcp/servers/external/gajamap-mcp/)
