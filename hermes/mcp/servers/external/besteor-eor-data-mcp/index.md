---
title: "BestEOR MCP - Employer Costs in 139 Countries"
description: "Employer of record pricing and statutory employment costs for 139 countries, every fee, contribution rate and leave rule carrying a primary-source link."
category: "Compliance"
stars: "n/a (hosted vendor endpoint, no account and no key; requires a browser client behind a challenge edge)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9467 filed 2026-12-10T20:10:56Z; POST initialize, tools/list and six tools/call requests on https://besteor.co/api/mcp read 2026-12-11 between 05:20Z and 05:55Z from a real Chromium session; registry record co.besteor/eor-data v1.0.2; fee table last verified 2026-11-24 per the list_eor_providers response"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, employer-of-record, eor, employment-costs, payroll, international-hiring, hr, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# BestEOR MCP

**The cost of employing one person in a given country, broken into the salary, the statutory employer contributions, the leave the law owes them and the fee the intermediary charges, with a source link behind every number.** Seven tools over 93 employer-of-record providers and the employment law of 139 countries, and no account is needed.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://besteor.co/api/mcp
Auth:          none
Tools:         7
Protocol:      2025-06-18, capabilities: tools
Registry:      co.besteor/eor-data, latest 1.0.2
Operator:      BestEOR.co (dataset also published as an open repo under CC BY 4.0)
Edge:          a bot challenge answers 429 to a plain HTTP client; a browser fetch answers 200
```

## The handshake, measured

`initialize` with no credential answered **200** as **besteor-eor-data** version **1.0.0**. The `instructions` string states the dataset before any tool is called: cited data on employer-of-record providers and the cost of employing people in **139** countries, and it names the intended order of use - list or rank providers, read one provider, compare two or three side by side, then price a country and an annual budget.

| Tool | What it does |
|---|---|
| `list_eor_providers` | Filter the **93** tracked providers by monthly fee ceiling, country coverage, delivery model or published-price-only; sort by `fee`, `coverage` or `name` |
| `get_eor_provider` | One provider in full: fee, coverage, owned-entity footprint, founded year, best-for tags |
| `compare_eor_providers` | Two or three providers side by side |
| `get_country_employment_costs` | Employer contributions, minimum wage, annual leave, public holidays, sick, maternity and paternity leave, each with a source URL |
| `match_eor_providers` | Providers that fit a country, hire type, team size and visa need |
| `estimate_eor_cost` | Annual and monthly cost for a salary, headcount and optional provider fee |
| `compare_entity_vs_eor` | The EOR-versus-local-subsidiary decision with a break-even headcount |

## Four calls driven

**Provider pricing is a published list price with a verification date.** `list_eor_providers` with `published_price_only: true` matched **56** of the **93** providers and returned **8**, headed by **Native Teams** at **$99 per employee per month** over **95+** owned-entity countries, founded **2020**, and **RecruitGo (Emerhub Group)** at **$99** over **40+** countries on a hybrid model whose fee is the higher of **$99** or **15% of monthly payroll** in South-East Asia, South Asia and the Middle East. The response carries a single `fees_last_verified` date of **2026-11-24** and a per-row `fee_verified_on`, so a reader can see how fresh the table is.

**Country cost is decomposed and cited.** `get_country_employment_costs` on **Portugal** returned an employer cost of **23.75% Social Security** on gross remuneration with **no ceiling**, the note that **13th and 14th month salaries** sit on top plus labour-accident insurance and the wage-guarantee fund, a minimum wage of **€920 a month paid 14 times a year**, **22 working days** of annual leave, **13 mandatory public holidays**, statutory sick pay of **55-75% from day four for up to 1,095 days**, maternity leave of **120 days at 100% or 150 at 80%** and paternity leave of **35 days at 100%** (28 compulsory, 7 optional). Every one of those rows carries a `source_url` - PwC tax summaries, the DGERT minimum-wage page, the Portuguese labour code on Diário da República - and a `verified_on` date in October 2026.

**The estimate does the arithmetic and then refuses to overclaim it.** `estimate_eor_cost` on Portugal at a **$60,000** salary for **2** employees returned **$14,250** of employer contributions per employee, a **$74,250** annual total per employee, **$6,187.50** a month and **$148,500** for the team, with three notes attached: the rate applied is Portugal's representative 23.75% figure, **no EOR fee is included** unless a provider or a fee is passed, and the illustration applies the rate to the full salary **without contribution caps, local-currency thresholds or employee eligibility rules, so it is not a payroll quote.** The same answer hands back a CFO brief as **PDF** and **CSV** and a calculator URL.

**The entity decision is a number, not an opinion.** `compare_entity_vs_eor` on Portugal at **2** people over the default **3**-year horizon priced EOR fees at **$14,328** against a local company at **$49,500**, a net saving of **$35,172** for EOR, with a recommended path of **eor** and a break-even headcount of **7** both across the horizon and at steady state. The statutory side is quoted too: no minimum share capital, a **€360** registration fee on Company on the Spot, **under an hour** to register, no resident-director requirement, and the obligation to report each new employee to Social Security **before** the contract starts - each with its Portuguese source.

## Limits recorded

- A plain Python or curl request to the endpoint answers **429** with `{"error":{"code":"challenge"}}` on every attempt; a fetch from a real browser session answered **200** on the first call. The server sits behind a bot-challenge edge, so an agent runtime that cannot render a browser needs the vendor's own hosted client or an interactive session.
- `list_eor_providers` with `sort_by: "fee_asc"` was refused with JSON-RPC **-32602** and the enum spelled out (`fee`, `coverage`, `name`) - a teaching refusal rather than a silent default.
- Provider profile and alternative links carry `utm_source=mcp`, so the vendor can attribute MCP traffic.

## Why this matters for operators

Hiring the first person in another country is usually a spreadsheet exercise assembled from blog posts, and the two decisions that matter - the true employer cost and whether to use an EOR or open an entity - are exactly the two the spreadsheet models worst. This server answers both with the working shown: the contribution rate and its source, the leave the law requires, the provider fee with its verification date, and the break-even headcount where a subsidiary stops being more expensive. For an operator comparing a **$99** flat EOR fee against **$199** a month plus **$6,000** of setup and **$14,500** a year of compliance, the answer on a two-person team is not close, and now it can be checked line by line.

## See also

- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - statutory registry data for due diligence in one jurisdiction
- [Japan Corporate Number and Invoice Check - KYB Against the NTA Register](/hermes/mcp/servers/external/japan-corporate-number-mcp/) - the invoice and registry check that clears a counterparty

## Practical notes

Add the server as a remote HTTP endpoint with no headers:

```json
{"mcpServers": {"besteor": {"type": "http", "url": "https://besteor.co/api/mcp"}}}
```

Ask for a country and a salary rather than a provider first: the country tools price the obligation, and the provider tools price the intermediary. Pass a provider name into `estimate_eor_cost` when the fee should be included, because the default estimate deliberately leaves it out. Treat every figure as a planning input: the server's own notes say the illustration is not a payroll quote, and the statutory rules still have to be applied with a local accountant.
