---
title: "HOF Migration MCP - Visa Route Costs and CRS Points"
description: "Keyless MCP from a Dubai migration consultancy: visa route pages, total move costs in AED, Canada CRS and Australia points, and licence numbers."
category: "Legal"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only except one consultation request)"
added: 2026-12-25
source: "chatmcp/mcpso issue #10703 (2026-12-25T13:08:09Z); POST initialize, tools/list and seven tools/call requests on https://www.hofmigration.com/mcp read 2026-12-25 between 17:03Z and 17:35Z; the pages https://www.hofmigration.com/integrations and https://www.hofmigration.com/canada-pr-cost-from-dubai read the same hour; official registry com.hofmigration.www/immigration 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, immigration, visa, canada, australia, usa, cost-calculator, dubai, keyless]
last_updated: "2026-12-25"
---

# HOF Migration MCP

**A migration quote usually arrives as a phone call. HOF Migration publishes its fee, the government fees beside it, the licensed adviser's registration number, and a points calculator set to the grid in force on the date it was last updated.**

```text
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.hofmigration.com/mcp
serverInfo:    com.hofmigration.www/immigration 1.0.0, protocol 2025-06-18
Auth:          None (keyless, no account)
Tools:         9 (8 read-only, 1 consultation request)
Registry:      com.hofmigration.www/immigration 1.0.0
Website:       https://www.hofmigration.com/integrations
Listed via:    chatmcp/mcpso issue #10703 (2026-12-25T13:08:09Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **com.hofmigration.www/immigration** **1.0.0**, titled **HOF Migration**, `websiteUrl: https://www.hofmigration.com/integrations`. Responses are framed as server-sent events (`event: message` then a `data:` line) even when the request accepts JSON. A keyless `POST tools/list` answered **200** with **9** tools, and the `instructions` string names the company as HOF Migration (H O F MIGRATION DOCUMENT CLEARING SERVICE L.L.C), a migration consultancy in Business Bay, Dubai, serving clients since 2020 and rated 4.6 on Google from 605 reviews.

## The nine tools

| Tool | Required | What it answers |
|---|---|---|
| `search_programs` | `query` | Up to six matching visa routes and guides with a short answer and slug, covering the USA, Canada, Australia, Spain, the UK and Europe |
| `get_program` | `slug` | One route page in full as Markdown, with the date it was last updated |
| `get_company_facts` | none | Fees, office, phone, email and the licensed advisers with their licence numbers and register links |
| `estimate_total_cost` | `route` (`canada-pr`, `australia-189`, `australia-190`, `australia-491`, `usa-eb-2-niw`), `adults` (1 or 2) | HOF's fee plus government fees, in the original currencies and in UAE dirhams |
| `calculate_canada_points` | age, education, English (`scale` plus four parts) and optional experience/French | CRS score out of 1,270 and Federal Skilled Worker points out of 100 against the grid in force since 3 November 2026 |
| `calculate_australia_points` | visa, age, English, overseas work, education | Points on today's test and on the test for applications from 1 July 2027 |
| `check_eb2_niw` | education, same_field, endeavour, impact, waiver_reasons | Which EB-2 NIW prongs are covered and what is usually missing |
| `get_booking_link` | none | The consultation form link with the route pre-selected; sends nothing |
| `request_consultation` | contact and background | Sends a consultation request to the company; the only write tool |

## What a call returns

Seven calls were driven keyless on 2026-12-25, every one **HTTP 200**.

- **`search_programs`** with `"Canada PR without a job offer"` returned six matches, led by `canada-pr-cost-from-dubai` (about **AED 16,300** for one person, **AED 20,600** for a couple, **AED 22,000** for a family of four), then `canada-express-entry`, `crs-calculator`, `fsw-points-calculator`, `canada-category-based-express-entry` and `canada-pnp`.
- **`estimate_total_cost`** for `canada-pr`, 1 adult returned about **AED 16,300**: HOF fee **AED 12,000** fixed, processing and right-of-permanent-residence fee **CAD 1,590** (about AED 4,070), biometrics **CAD 85** (about AED 218), with the rate stated as **CAD 1 = AED 2.56** checked on **2026-12-25**, and language tests, credential assessment, medicals, police certificates and proof of funds excluded.
- **`calculate_canada_points`** at age **32**, **master**, **CLB 9** in all four skills, **5** years foreign work returned a **CRS of 453 of 1,270** (age 94, education 135, English 124, skill transferability 100) and **Federal Skilled Worker 72 of 100**, a pass with 67 required.
- **`calculate_australia_points`** for subclass **189**, age **32**, **superior** English, **5** years overseas work, **bachelor** returned **85 points** for applications to 30 June 2027 (minimum 65) and **132 points** on the test for applications from 1 July 2027, whose pass mark is not announced.
- **`check_eb2_niw`** with a master's, work in the same field, a clear endeavour, national impact and strong waiver reasons returned "**early, at least one part is not covered yet**" - EB-2 category covered, merit and national importance covered, waiver reason covered, well positioned not covered yet - followed by the usual missing evidence list, noting USCIS has no points and nobody can guarantee the result.
- **`get_company_facts`** returned the office at 1408 Opal Tower, Burj Khalifa Boulevard, Business Bay, Dubai, phones and email, and three licensed advisers with their register entries: Sumbal Anees (RCIC-IRB, CICC licence **R533601**), Edwin Lourdes Joseph (MARN **1795939**) and Marilia Carvalho Baltar (California Bar **354455**), plus an independent former USCIS officer (2013 to 2025). Fees: first consultation free; Canada or Australia PR **AED 12,000** fixed; US programs from **USD 8,000**; a US attorney **USD 3,000** under separate agreement.
- **`get_program`** on `canada-pr-cost-from-dubai` returned the page marked last updated **2026-12-25** with its fee table: HOF fee same AED 12,000 for a single applicant or a family; government fees per adult CAD 1,590 plus CAD 85 biometrics and CAD 270 per child; proof of funds CAD 15,263 for one person (shown, not paid); totals about AED 16,300 single, 20,600 couple, 22,000 family of four.

## Where the answers come from

Each page carries the date it was last updated, and the cost answers carry the currency rate with the date it was checked. The licence numbers link to the public registers in Canada, Australia and California so an adviser's standing can be checked independently. The points tools state that the score needed changes with every draw and that the result is an estimate from the official points tables.

## Why this earns its place

- **A migration quote with its arithmetic shown.** Every fee, the government fee beside it, the exchange rate's date and the licensed adviser behind the case are in the same answer.
- **First immigration-consultancy entry here.** Visamundi answers whether a person can enter a country; this answers what a skilled move costs and scores.
- **Points calculators tied to a date.** The CRS grid in force since 3 November 2026 and the Australian test from 1 July 2027 are both named, so the answer is checkable against the official tables.
- **Read-only with one explicit write.** Everything is read-only except `request_consultation`, which the tool description states shares the person's details with the company and should only run when the person confirms.

## Recorded defects and caveats

- **SSE framing on a JSON request.** Responses arrive as `event: message` plus `data:` lines even when the request accepts JSON; a client that parses only a JSON body will read empty.
- **Input validation failures are only as specific as the failing field.** A call missing the `english` object returned an error naming `education` and `english` but not a full example; `check_eb2_niw` needs the `waiver_reasons` enum (`strong`, `some`, `none`). A model must read the tool schema to send valid arguments.
- **A consultancy's own marketing pages.** The guide content comes from the firm's own published pages and fees; the licence numbers are checkable on the public registers it links, and the disclaimer says nobody can guarantee a visa.
- **One contact form is a real outbound action.** `request_consultation` shares name, phone, email and background with the company; it was not driven.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and seven read-only `tools/call` requests answered keyless on 2026-12-25.

### Which Canada CRS grid does the calculator use?

The IRCC grid in force since 3 November 2026, including the new points for Canadian work and high-wage job offers, and the Federal Skilled Worker 67-point test beside it.

### Are the fees live or quoted?

They carry the date they were checked on (2026-12-25) and the exchange rate used (CAD 1 = AED 2.56), and the page says which items are excluded.

### Does it guarantee a visa?

No. The points answers say they are estimates from the official tables, only the government decides, and nobody can guarantee a visa.

## Related guides

- [Visamundi MCP](/hermes/mcp/servers/external/visamundi-mcp/)
- [SponsorJobs MCP](/hermes/mcp/servers/external/sponsorjobs-mcp/)
- [Nursing Jobs MCP](/hermes/mcp/servers/external/nursingjobs-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
