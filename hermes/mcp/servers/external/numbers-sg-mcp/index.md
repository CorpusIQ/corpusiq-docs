---
title: "Numbers.sg - Singapore Data With Its Source and Date"
description: "Thirty-eight sourced Singapore datasets behind eight keyless tools: SORA, T-bills, COE, CPF, IRAS stamp duty and CPF take-home pay, each answered with the agency it came from and the day it was read."
category: "Finance & Analytics"
stars: "n/a (hosted, keyless, free)"
added: 2026-12-04
source: "https://numbers.sg/api/mcp probed keylessly on 2026-12-04 at 03:20 MST with initialize, tools/list and six tool calls; https://numbers.sg/developers/ read the same hour; chatmcp/mcpso filing #8827"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, finance, singapore, tax, cpf, property, interest-rates, keyless, remote-mcp]
last_updated: "2026-12-04"
---

# Numbers.sg

**Numbers about Singapore are published by five different agencies in five different shapes. This server puts thirty-eight of those series behind one keyless endpoint, and every answer carries the agency that published it and the hour it was last read.** An assistant that quotes SORA, a COE premium or a CPF rate has usually guessed or remembered; here the figure arrives with `source`, `checked_at` and a `stale` flag attached.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://numbers.sg/api/mcp
Auth:          none (free, read-only, no key)
Registry:      io.github.numbers-sg/data
Announced as:  numbers-sg 1.3.0, protocol 2025-06-18
Tools:         8 (tools/list answered 16,356 bytes)
Datasets:      38, counted from list_datasets
Also listed:   Glama connector for io.github.numbers-sg/data
```

## The handshake, measured

A keyless `initialize` answers **200** as `{"name": "numbers-sg", "title": "Numbers.sg data", "version": "1.3.0", "websiteUrl": "https://numbers.sg/developers/"}` on protocol **2025-06-18**. A keyless `tools/list` answers **200** with **8** tools in **16,356 bytes**. No session header is issued, so the endpoint is stateless and a client can call any tool as its first request.

## The eight tools

| Tool | What it does |
|---|---|
| `list_datasets` | all **38** datasets, each with its question, `checked_at`, `stale` flag, `reuse` licence and page URL |
| `get_dataset` | the rows of one dataset, with field meanings and a `meta` block carrying sources, freshness and the credit line |
| `get_value` | one figure, ready to quote, with its row and its `as_of` date |
| `calculate_stamp_duty` | Buyer's Stamp Duty tier by tier plus ABSD for the kind of buyer, with any remission |
| `calculate_take_home_pay` | what reaches the bank after the employee's CPF shares and income tax |
| `calculate_income_tax` | resident tax from pay, bonus and other income, with the reliefs the site counts |
| `calculate_ssb_returns` | every interest payment on a Savings Bond to maturity or early redemption |
| `calculate_cpf_contribution` | the employee and employer shares for a month's pay and bonus at the age band's rate |

The dataset list is the part that changes what an operator can ask. It covers **SORA and Compounded SORA** daily, **T-bill auctions** and **Singapore Savings Bond issues**, **COE results** back to 2010 and back to 1990, seven CPF series (contribution rates, contribution tables, interest rates, retirement sums, wage ceilings), **ABSD changes and rates since 2011**, **BSD rates since 2013**, **income tax rates**, **inflation**, **electricity tariff**, **MAS exchange rates** and thirteen **SGD FX pairs** including monthly series.

## Driven, not described

**A single figure.** `get_value` on `sora` / `sora_pct` returned **1.4287** percent a year with `as_of` **2026-12-03**, alongside the same day's index at **1.1275484151**, compounded SORA at **1.5779** (1 month), **1.3966** (3 months) and **1.2982** (6 months), volume **S$2,566 million** and the day's range **1.65 / 0.75**. The row's source reads *MAS Domestic Interest Rates; compiled by Numbers.sg*.

**A pay calculation, reproduced by hand.** `calculate_take_home_pay` on **S$6,000 a month at age 30** returned CPF employee **S$1,200** (20 percent), employer **S$1,020** (17 percent), **S$4,800** into the bank, monthly tax to set aside **S$142.67** and **S$4,657.33** left after tax. The CPF split reads OA **S$1,380.18**, SA **S$359.86**, MA **S$479.96**. The annual view reads pay **S$72,000**, in bank **S$57,600**, income tax **S$1,712**, employer cost **S$84,375**. Every one of those numbers reproduces from the published rates, and the tool states the year it applied: *tax for YA 2027 on 2026's pay*, with the 2026 CPF rate table checked **2026-10-26** and the IRAS rates checked **2026-11-02**.

**A property purchase, tier by tier.** `calculate_stamp_duty` on **S$1,500,000** for a Singapore citizen's first home returned **S$44,600** total, all of it BSD and none of it ABSD, payable by **2026-12-18**. The tiers read **180,000 at 1 percent = 1,800**, **180,000 at 2 percent = 3,600**, **640,000 at 3 percent = 19,200** and **500,000 at 4 percent = 20,000**, summing to 44,600, and the tool also answers the marginal question: the next **S$10,000** adds **S$500**.

**A live market series.** `get_dataset` on `coe-results` returned ten rows for **November 2026 round 1, closed 2026-11-04**: category A **S$139,001** on 1,189 successful bids from 2,018, B **S$132,334**, C **S$92,000** on 310 of 451, D **S$10,689** and E **S$135,998**. The `meta` block names **LTA via data.gov.sg** and **SingStat** as sources, dates the check **2026-12-04T08:50:00+08:00**, sets `next_check_due` **2026-12-05T08:50:00+08:00** and marks `stale: false`.

## The reuse terms are in the payload

Each dataset carries a `reuse` field, and the server states what it means: **open** is free to republish under CC BY 4.0, **facts-only** means quote the figures but read the source's own terms before republishing a whole series. `get_dataset` also returns the credit line to carry, for example *Source: Land Transport Authority, via data.gov.sg and Department of Statistics*. AGAI-class citation rules are satisfied by passing that field through rather than by inventing an attribution.

## Limits recorded

- **Singapore only.** Nothing here answers a US, UK or EU question; the fx datasets are SGD pairs from the Singapore side.
- **Read-only data, and calculators that state their year.** The tax figures are the YA 2027 rates applied to 2026's pay, and the take-home answer assumes one salary month repeated twelve times with no bonus unless one is passed: it is not a payroll engine.
- **No write path at all**, which is the point, but it also means nothing is saved, so a client should keep the `checked_at` if it stores a figure.
- **Freshness is per dataset, not per server.** The four ABSD and BSD rate tables were last checked **2026-10-26** while the fx series were read that morning, so a single `stale: false` on the whole call is not the same as a recent check on one dataset.
- **The vendor's own count drifts.** The filing advertises **8 tools** and tags the server Finance; the endpoint serves **38 datasets**. Both are recorded.

## Connect it

```
claude mcp add --transport http numbers-sg https://numbers.sg/api/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "numbers-sg": {
      "type": "http",
      "url": "https://numbers.sg/api/mcp"
    }
  }
}
```

**See also:** [After All Taxes MCP - 2026 US Take-Home Pay](/hermes/mcp/servers/external/afteralltaxes-mcp/), [MuniSpot MCP - Municipal Financial Statements](/hermes/mcp/servers/external/munispot-mcp/)
