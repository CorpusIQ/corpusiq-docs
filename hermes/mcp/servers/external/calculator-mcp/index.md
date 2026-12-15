---
title: "Calculator MCP: US Tax, Paycheck and Loan Calculators"
description: "Ten keyless US calculators for sales tax, paychecks, debt yield, roofing and boat shipping, each returning its source."
category: "Finance"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-14
source: "queue #9819 read 2026-12-14 at 21:00 MST; POST initialize, tools/list and six tools/call requests on https://calculatormcp.store/mcp read 2026-12-14 between 04:10Z and 04:20Z; every figure quoted from a returned payload"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, calculator, sales-tax, paycheck, debt-yield, roofing, finance, keyless]
last_updated: "2026-12-14"
---

# Calculator MCP

**A calculator an agent can call is only useful if it says which rate it used, on what date, and where that rate came from. Calculator MCP wraps ten US calculators behind one keyless endpoint and returns a citation block with every answer: the tool's page URL, the calculation version, the last-verified date and the source list behind the rate.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://calculatormcp.store/mcp
Auth:          none (keyless, stateless)
Tools:         10 (all read-only)
Protocol:      2025-06-18
Server:        calculator-mcp 0.6.0
Category:      Finance
```

## The handshake, measured

`initialize` answered **200** with no credential as **calculator-mcp 0.6.0**, titled *Calculator MCP*, on protocol **2025-06-18** with `tools`, `prompts` and `resources` capabilities. The instructions set the house style: *"Never guess a tax location, rate or boat profile. USD amounts are numbers without symbols. Percentages use 5 for 5%. Lead with the summary, then explain relevant assumptions."* `tools/list` answered **200** with **10** tools, every one declaring `readOnlyHint: true` and an output schema with a citation block.

## Ten tools

| Tool | Required arguments | What it computes |
|---|---|---|
| `debt_yield` | `net_operating_income`, `loan_amount` | Commercial loan debt yield, with optional LTV, loan sizing and DSCR |
| `blended_rate` | `loans` (2 to 10) | Balance-weighted annual rate across loans, optional refinance comparison |
| `square_foot_price` | none | Price per square foot from area or total price, sq ft or sq m |
| `roof_square_footage` | `length_ft`, `width_ft` | Roof area, roofing squares and shingle bundles with pitch and waste |
| `ohio_sales_tax` | `amount` | Ohio sales tax by ZIP or county, with the Q4 2026 rate table |
| `ohio_sales_tax_reverse` | `total` | Tax extracted from a tax-included receipt total |
| `lease_vs_buy_car` | car price, lease payment, term, APR, residual | Total cost comparison including excess miles and fees |
| `boat_shipping_estimate` | `season` | Published carrier-trailer road estimates by route and boat profile |
| `maryland_paycheck` | `gross_pay`, `pay_frequency`, `county` | 2026 Maryland take-home pay up to $200,000 |
| `kentucky_paycheck` | `gross_pay`, `pay_frequency` | 2026 Kentucky take-home pay up to $200,000 |

## What it returned, driven

**Debt yield.** `debt_yield` on **$120,000** annual NOI and a **$1,500,000** loan returned *"8% debt yield."* with `last_verified: 2026-12-14`, `calculation_version: 0.6.0` and the citation `calculatormcp.store/tools/debt-yield` - the example the queue filing quoted.

**Ohio sales tax.** `ohio_sales_tax` on **$100** at ZIP **43215** for **2026-12-14** resolved Franklin County and returned an **8%** combined rate: **5.75%** state, **2.25%** local, **$8.00** tax and **$108.00** total. The response lists `data_effective_date: 2026-10-01`, `data_source: Ohio Department of Taxation` and the Q4 2026 rate-table URL, and warns that the county comes from a 2020 Census ZIP area and should be checked against Ohio's Finder.

**Maryland paycheck.** `maryland_paycheck` on a **$6,000** monthly gross in Montgomery County, single, returned **$72,000** annual gross, **$7,010** federal, **$4,464** Social Security, **$1,044** Medicare, **$3,206** Maryland, **$2,195.20** county, **$54,080.80** net annual and **$4,506.73** net per month at an effective rate of **24.89%**, with `famli: 0` for 2026.

**Roofing.** `roof_square_footage` on a **40** by **30** ft footprint at a **6/12** pitch returned a pitch factor of **1.118034**, roof area **1,341.64** sq ft, **13.4164** roofing squares, **14.758** with 10% waste and **45** bundles at 3 per square.

**The error path.** Calling `ohio_sales_tax` with a `subtotal` key returned `isError: true` with *"Invalid input: expected number, received undefined at amount"* and *"Unrecognized key: subtotal"*. The schemas use exact argument names and `additionalProperties: false`.

## Limits, measured

- **`gross_pay` is read in `income_frequency`, which defaults to annual.** A call with `gross_pay: 6000` and `pay_frequency: monthly` but no `income_frequency` was treated as **$6,000 a year** and returned **$448.65** a month; setting `income_frequency: monthly` returned **$4,506.73** on the same input.
- **State coverage is narrow by design.** Only Ohio sales tax (by ZIP or county), Maryland paycheck and Kentucky paycheck carry 2026 state rules; there is no 50-state income-tax calculator.
- **Planning estimates.** Every response says *"Planning estimate. Confirm inputs before relying on the result."*
- **Counties are estimated from ZIP.** Ohio's own assumption line says the county is inferred from a 2020 Census ZIP area and can be cross-checked at the state's Finder.
- **One scenario per call.** Comparisons (lease vs buy excepted) ask for repeated calls with matching units.
- **Read-only.** All ten tools are calculators; nothing is stored or written.

## Where this earns its place

A business operator asking an assistant for a debt-yield check, a county sales-tax rate or a take-home estimate usually gets an arithmetic answer with no authority behind it. Here the answer arrives with the rate table, its effective date and its source, so the number can be audited. It sits at **★★★☆☆** on the finance shelf beside Octura Site Tools (ERP and tax calculators), Alsaba Cloud (Saudi contract penalties) and Calcula Impostos (Brazil's 2027 tax reform): the US sales-tax, paycheck and property-loan trio was the open seat.

## Frequently asked

### Do I need an API key?

No. `initialize`, `tools/list` and all six `tools/call` requests answered HTTP **200** with no credential.

### Which states have paycheck calculators?

Maryland and Kentucky, both for 2026 and both capped at **$200,000** of regular wages. Ohio has sales tax and reverse sales tax.

### Why did a monthly paycheck come back tiny?

Because `gross_pay` is in `income_frequency` and that field defaults to annual. Pass `"income_frequency": "monthly"` to have $6,000 read as a monthly gross.

### How fresh is the Ohio tax rate?

The response carried `data_effective_date: 2026-10-01`, `data_updated: 2026-12-14`, and linked the Ohio Department of Taxation Q4 2026 county rate table.

### Does it write anything?

No. Every tool is a read-only calculator with an output schema; no tool stores or sends data.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
