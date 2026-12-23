---
title: "Beagle 401(k) MCP - Form 5500 Plan Lookup"
description: "Keyless MCP server answering employer 401(k) questions from public Form 5500 filings: login link, contributions, fees."
category: "Finance / Retirement"
stars: "0 (remote Streamable HTTP, keyless; four tools, all four driven)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10508 (Beagle 401(k), December 22, 2026 evening sweep); https://mcp.meetbeagle.com/mcp driven 2026-12-22 over a keyless 2025-06-18 initialize, tools/list (four tools) and thirty tools/call requests including Microsoft plan 87240, Walmart plan 72206, an EIN search, two provider lookups and a missing-plan refusal; meetbeagle.com and the official registry read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, retirement, 401k, form-5500, finance, keyless, remote]
last_updated: "2026-12-22"
---

# Beagle 401(k) MCP

**Ask an assistant where to log in to a former employer's 401(k) and it will usually invent a portal. This server answers from the plan's own Form 5500 filing: the recordkeeper and its login link, whether the plan is still active, what the employer put in, what it cost per account and how many people were in it.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.meetbeagle.com/mcp
Server:        beagle-401k, version 1.0.0, title "Beagle 401(k)"
Protocol:      2025-06-18
Auth:          none (no key, no account, no OAuth)
Tools:         4
Website:       https://meetbeagle.com
Registry:      com.meetbeagle/401k-plans 1.0.1 isLatest (1.0.0 published 2026-12-20, 1.0.1 on 2026-12-22)
Listed on:     the mcp.so submission queue as #10508
```

## The handshake, measured

`initialize` answered **200** with no credential and no `WWW-Authenticate` header, on protocol **2025-06-18**, as **beagle-401k** version **1.0.0**, with `tools` capability only. `tools/list` returned **4** tools. The instructions string names its source and its guardrail: answers come from public Form 5500 filings, start with `search_401k_plans`, confirm the plan when several match, and "never ask for a Social Security number, account number or password."

The server is stateless between calls. Every response ends with a **Source:** line naming a page on meetbeagle.com and, for plan lookups, the filing form and the date the Department of Labor received it.

## The four tools

| Tool | Required | What it returns |
|---|---|---|
| `search_401k_plans` | `employer` | Plans matching an employer name, EIN or former name, with plan_id, city, state, participant count, status and provider |
| `get_401k_plan` | `plan_id` | Login link, status, participants, former employees with a balance, assets, average balance, employer contributions, administrative expenses, features and the filing date |
| `get_401k_provider` | none | One recordkeeper's login link, former names, plan count and largest plans; empty lists all 35 providers |
| `find_my_old_401k` | none | What most likely happened to a former plan's money and how to locate it, with the plan's provider and free public search routes |

## Driven: four employer searches and two plans in depth

- `search_401k_plans` **Microsoft** returned **2** plans: **87240** MICROSOFT CORPORATION SAVINGS PLUS 401K PLAN in Redmond WA with **183,509** participants, active, provider Fidelity NetBenefits; and **2103192** a Redmond Communications plan with 18 participants.
- `search_401k_plans` **Walmart**, state AR, returned **3**: **72206** WALMART 401(K) PLAN in Bentonville AR with **1,970,230** participants and provider Merrill Benefits OnLine; **1761979** Walmart Puerto Rico with 12,657; **1761980** Walmart/ModCloth with 415, marked terminated, provider Fidelity NetBenefits.
- `search_401k_plans` with EIN **911144442** returned plan **87240** alone. `limit: 1` was honoured.
- `get_401k_plan` **87240**: EIN 911144442, plan 001, active, latest filing plan year **2025**, filed **July 24, 2026**; **183,509** participants, **68,203** of them former employees with a balance; **$77.9 billion** in assets; average balance **$435,921**; employer contributions **$1.2 billion** (**25%** of all contributions); administrative expenses about **$241** per account; features listed include a default investment, a brokerage window, profit sharing and company stock; login at `https://nb.fidelity.com/public/nb/default/home`.
- `get_401k_plan` **72206**: EIN 710415188, plan 003, active, plan year 2025; **1,970,230** participants, **294,853** former employees with a balance; **$59.1 billion** in assets; average balance **$49,323**; employer contributions **$1.9 billion** (**40%** of all contributions); **$38** per account; login at `https://www.benefits.ml.com/login/login`.
- `get_401k_provider` **Fidelity** returned Fidelity NetBenefits, login link, **14,701** plans and its five largest active plans: Microsoft, Bank of America, IBM, AT&T and Northrop Grumman. **Guideline** returned **39,858** plans with Anduril, Rippling, Applied Intuition, Scale AI and CareEvolution named as its largest. Empty input listed **35** providers; their stated plan counts sum to **104,129**. The top four are Guideline, Fidelity NetBenefits, Empower (**11,569**) and Principal (**7,702**).
- `find_my_old_401k` with plan 87240 opened with "The plan is still active, so a balance left there is most likely still in it", named Fidelity NetBenefits and the login link, and cited the **$7,000** cash-out threshold (**$5,000** before 2024), the DOL Retirement Savings Lost and Found database and missingmoney.com.
- `get_401k_plan` with plan_id **999999999** returned an `isError` result: "No plan with plan_id 999999999. Use search_401k_plans to find the plan_id."

## Recorded defects

- **Loose employer matching with no exact hit.** `search_401k_plans` for **"Acme Widgets"** returned five plans, none of them an Acme Widgets: Acme Wire Products (two entities), Western Widgets CNC, Project Widgets and Acme Window Cleaners. The tool does not flag that no exact name matched.
- **The caller's user agent is embedded in every source link.** Each `Source:` URL carries `utm_medium=Mozilla%2F5.0...` built from the request's User-Agent header and truncated inside the link; `find_my_old_401k` also appends the employer name as `utm_campaign`. Citation links therefore differ per client.
- **The average balance does not reproduce from the printed figures.** $77.9 billion over 183,509 participants is about $424,506, not the printed $435,921 (Walmart: $59.1 billion over 1,970,230 is about $30,000 against a printed $49,323). The tool does not state its denominator, so the two figures are recorded side by side rather than called an error.

## Where this earns its place

This is the first guide in the tree for **401(k) plan lookup**. A search of the catalog index for `401k` and `form 5500` returns nothing, and the only retirement entries are generic calculators.

The data is public and fixed: Form 5500 filings reported to the Department of Labor, plan-level and never account-level. An operator gets three useful answers in one flow: which recordkeeper holds a company's plan and where participants sign in, whether the plan is active or was terminated, and what the plan costs per account. The tool covers every U.S. private-sector 401(k) plan that has filed since **2015**, including PEO and pooled plans (ADP TotalSource, Paychex, TriNet, Justworks).

## Limits

- **Plan data, not personal data.** Nothing here reads an individual balance, contribution or loan, and the instructions forbid asking for a Social Security number, account number or password.
- **Filing lag.** The Microsoft plan's latest record is plan year 2025, filed July 2026.
- **The paid product is separate.** meetbeagle.com sells finding old 401(k) accounts and rollover help; the MCP tools are free and link to that service from `find_my_old_401k`.
- **35 providers in the list.** Providers too small to reach the filing threshold are marked "not named on the filing".

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all four tools answered keyless over Streamable HTTP.

### Can the server find my own old 401(k) balance?

No. It explains what most likely happened to the money and how to locate it, and links to the DOL Lost and Found database and state unclaimed property search. Beagle's own search service is a separate paid step.

### What does it cost to run?

Nothing is charged by the MCP server; the website is a separate commercial product.

## Related guides

- [InterestRateHistory MCP - U.S. Mortgage and Treasury Rates](/hermes/mcp/servers/external/interestratehistory-mcp/)
