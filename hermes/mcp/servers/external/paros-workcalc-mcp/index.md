---
title: "PAROS Work Calculator MCP - Korean Payroll and Severance"
description: "Five keyless Korean calculators for VAT and withholding, net salary, severance, unemployment benefit and freelance rates."
category: "HR / Payroll"
stars: "listing via chatmcp/mcpso issue #10129, December 17, 2026"
added: 2026-12-17
source: "chatmcp/mcpso issues #10129 and #10130 (December 17, 2026 evening sweep); https://mcp.parosmediahub.com/mcp answered initialize 200 keylessly on 2026-12-17; https://mcp.parosmediahub.com/docs read the same day; dev.pages.paros-workcalc-mcp/paros-workcalc 1.0.1 in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, korea, payroll, tax, severance, calculators, keyless]
last_updated: "2026-12-17"
---

# PAROS Work Calculator MCP

**Five Korean payroll and settlement calculators that return the arithmetic and the statute behind it: VAT and withholding on an invoice, monthly net salary from an annual figure, severance pay, unemployment benefit and a freelancer's required hourly rate. Free and keyless.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.parosmediahub.com/mcp
Auth:          None (free, no API key, read-only)
Tools:         5
Registry:      dev.pages.paros-workcalc-mcp/paros-workcalc 1.0.1 (Official MCP Registry)
Category:      HR / Payroll
```

## The handshake, measured

A keyless `initialize` at `https://mcp.parosmediahub.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `paros-workcalc` (title "PAROS 일·정산 계산기") version **1.0.0**, with a `tools` capability (`listChanged: false`).

`tools/list` answered **HTTP 200** with **5** tools. A sibling server, PAROS TextFit (Korean character and byte counting, issue #10130), runs on the same host at `/textfit/mcp` with 5 tools.

## Five tools

| Tool | What it computes |
|---|---|
| `calc_vat_withholding` | Korean VAT (10%) and withholding (3.3% business or 8.8% other) on an invoice, from a supply price or a VAT-inclusive total |
| `calc_net_salary` | Monthly net salary from an annual gross salary using 2026 employee-side rates, with optional non-taxable allowance, dependents and children |
| `calc_severance` | Statutory severance pay from start date, last working date and last 3 months' wages, with optional bonus and leave pay |
| `calc_unemployment` | Job-seeking allowance from separation date, age, insured years and last 3 months' wages |
| `calc_freelance_rate` | Hourly rate a freelancer needs for a target monthly take-home at a given number of billable hours |

## What the tools returned

**Invoice.** `calc_vat_withholding` with `amount: 1000000`, `mode: "supply-to-total"` and `withholding: "business"` returned supply price **1,000,000 KRW**, VAT **100,000**, total **1,100,000**, withholding **33,000** (income tax **30,000** plus local income tax **3,000**) and a payout of **1,067,000 KRW**. The response cites the Value-Added Tax Act and the Income Tax Act and notes that withholding is applied to the supply price.

**Net salary.** `calc_net_salary` with `annualSalary: 50000000` returned monthly gross pay **4,166,666 KRW** and deductions: national pension **197,880**, health insurance **149,790**, long-term care **19,680**, employment insurance **37,490**, income tax **215,310**, local income tax **21,530**; total deductions **641,680** and net pay **3,524,986 KRW** a month (**42,299,832** a year). Stated rates: national pension 4.75% (with the 2026 floor and ceiling), health insurance 3.595%, long-term care 0.9448/7.19, employment insurance 0.9%.

**Severance.** `calc_severance` with `startDate: "2023-01-01"`, `lastWorkDate: "2026-12-31"` and `wages3m: 9000000` returned **1,461** days of service, a **92**-day 3-month period, an average daily wage of **97,826 KRW** and pre-tax severance of **11,747,170 KRW** (daily average x 30 x days / 365), citing the Guarantee of Workers' Retirement Benefits Act article 8.

**Unemployment benefit.** `calc_unemployment` with `separationDate: "2026-12-31"`, `age: 35`, `insuredYears: 3` and `wages3m: 9000000` returned a daily benefit of **66,048 KRW** (the 2026 floor), **180** benefit days and an estimated total of **11,888,640 KRW**. The 2026 band was named: ceiling **68,100** and floor **66,048** KRW a day.

**Freelance rate.** `calc_freelance_rate` with `targetMonthlyNet: 4000000` and `billableHours: 120` returned required monthly pre-tax revenue **4,717,392 KRW**, an hourly rate of **39,312 KRW**, an 8-hour day at **314,496**, a 10-hour project at **393,120**, a VAT-inclusive hourly rate of **43,243** and an estimated annual income tax of **8,608,694 KRW**.

## Input notes, measured

- `calc_vat_withholding` needs `amount` (integer KRW), `mode` (`supply-to-total` or `total-to-supply`) and `withholding` (`none`, `business`, `other`).
- `calc_severance` and `calc_unemployment` take `YYYY-MM-DD` dates and three months' total wages in KRW.
- Dates are inclusive of the last working date; the response reports the retirement date as the following day.
- Responses are Korean Markdown tables and each carries the calculator's own page link.

## Pricing and limits

- **Free, no key, read-only.** No account, API key or stored data.
- **Estimates, not advice.** Every response says results are estimates and not tax or labour-law advice.
- **Registry.** `dev.pages.paros-workcalc-mcp/paros-workcalc` **1.0.1** is `isLatest` (1.0.0 also listed) with remote `https://mcp.parosmediahub.com/mcp`; source at `github.com/dongnelifeplus/paros-workcalc-mcp`.
- **A direct endpoint also exists.** `https://paros-workcalc-mcp.pages.dev/mcp` answers too, per the filing.

## Where this earns its place

The catalog already carries Japanese payroll (jp-payroll-mcp) and Korean business-register lookups; this is its first Korean payroll and settlement calculator: invoice VAT and withholding, net salary, severance, unemployment benefit and freelance rate, each with the statute named in the answer.

## Frequently asked

### Do I need a key to use the Korean calculators?

No. A keyless `initialize`, `tools/list` and all five tool calls answered without a credential.

### Are the rates for 2026?

Yes for the calls made: the salary response names 2026 employee-side rates (pension 4.75%, health 3.595%), the unemployment answer names the 2026 daily floor of 66,048 and ceiling of 68,100 KRW, and the withholding response cites the 3.3% business-rate split.

### Does it handle VAT and withholding on the same invoice?

Yes. `calc_vat_withholding` takes a supply price or a VAT-inclusive total and a withholding type, and returns supply price, VAT, total, withheld tax, local tax and a payout.

### What if I only have a target monthly take-home?

`calc_freelance_rate` works backwards from a target monthly net and billable hours and returns the monthly pre-tax revenue, hourly rate, day rate and a VAT-inclusive rate.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 17, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december17-2026-evening)
