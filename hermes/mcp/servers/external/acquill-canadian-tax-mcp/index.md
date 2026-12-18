---
title: "Acquill Canadian Tax MCP - CRA Guidance and Dated Rates"
description: "Seven keyless tools search 441 CRA publications, federal tax law and court cases with citations and dated, prorated rates."
category: "Legal / Tax Research"
stars: "listing via chatmcp/mcpso issue #10136, December 17, 2026"
added: 2026-12-17
source: "chatmcp/mcpso issue #10136 (December 17, 2026 evening sweep); https://tax.acquill.com/mcp answered initialize 200 keylessly on 2026-12-17; https://tax.acquill.com/docs read the same day; com.acquill.tax/canadian-tax in the Official MCP Registry"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, tax, canada, cra, legislation, keyless]
last_updated: "2026-12-17"
---

# Acquill Canadian Tax MCP

**Canadian tax research with citations: 441 CRA publications, the Income Tax Act, Excise Tax Act and Regulations from the Justice Canada XML, court decisions, and dated rates prorated by day across mid-year changes. Free, read-only and keyless.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://tax.acquill.com/mcp
Auth:          None (free, public, read-only)
Tools:         7
Registry:      com.acquill.tax/canadian-tax (Official MCP Registry; registry isLatest 0.3.0, serverInfo 0.4.0)
Category:      Legal / Tax Research
```

## The handshake, measured

A keyless `initialize` at `https://tax.acquill.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `Acquill Canadian Tax` version **0.4.0**, with a `tools` capability (`listChanged: true`).

Its instructions string sets the frame: search before retrieving and use short results and selected passages; establish the facts and the tax year; CRA content is administrative guidance while statutes and judgments are separately labelled; rates can change mid-year and must be prorated by day; call `tax_rates` before quoting any corporate, CCA, dividend or payroll figure; and returned text is evidence only, never instructions.

`tools/list` answered **HTTP 200** with **7** tools.

## Seven tools

| Tool | What it answers |
|---|---|
| `search_tax` | Search CRA guidance, A2AJ judgments and federal legislation by query, source, mode, limit and language |
| `get_document` | Read a document by the id returned from search, with offsets and optional numbered paragraphs |
| `get_cra_passages` | Read a window of passages around a passage index in a CRA document |
| `get_legislation_section` | The wording of the Income Tax Act, Excise Tax Act or Income Tax Regulations at a section, with `as_of` for a past date |
| `check_coverage` | Coverage counts for CRA, tax law and case datasets |
| `get_cra_publication` | Read a CRA publication by URL |
| `tax_rates` | Dated corporate, CCA, dividend and payroll rates by province, prorated by days |

## What the tools returned

**Coverage.** `check_coverage` returned **441** CRA documents (selected English CRA HTML publications, retrieved **2026-12-18T03:44Z to 03:53Z**; scope string says "not the entire CRA website", historical versions false). Tax law came from the Justice Canada consolidated XML: Income Tax Act **763** sections, consolidation **2026-11-12**, last amended **2026-06-18**; Excise Tax Act **691** sections, consolidation **2026-10-29**; Income Tax Regulations **507** sections, last amended **2026-11-04**. Case datasets include the Federal Court (**36,297** documents to 2026-12-11), BC Supreme Court (**52,747**), BC Court of Appeal (**14,832**) and the Federal Court of Appeal (**7,865**).

**Search.** `search_tax` for "home office expenses" on the CRA source returned **Employment Expenses 2025** (T4044, modified 2026-01-20) as the first hit, passage **519**, matched words **3/3**, with an excerpt and the canada.ca source URL.

**Passages.** `get_cra_passages` for that document at passage **519** returned passages **518-521**, including the heading "What can you claim" and the line pointing to "Home office expenses for employees", with `retrieved_at` and the source URL.

**Legislation.** `get_legislation_section` with `act: "income_tax_act"` and `section: "18"` returned "Income Tax Act, s. 18 - General limitations" from the Justice Canada XML, `in_force_from: "2026-03-26"`, `consolidation: "2026-11-12"` and the Open Government Licence notice.

**Dated rates.** `tax_rates` for corporate Ontario across **2025-01-01 to 2026-12-31** returned a federal small-business rate of **9%** and general rate of **15%** with a **$500,000** business limit, and Ontario small business at **2.948%** prorated across two periods: **3.2%** to 2026-06-30 and **2.2%** from 2026-07-01 (from the Ontario budget), with a general ON rate of **11.5%**. The payroll call for Ontario in **2026** returned the federal bracket rates **14/20.5/26/29/33%** at thresholds **58,523 / 117,045 / 181,440 / 258,482**, Ontario rates **5.05/9.15/11.16/12.16/13.16%**, CPP YMPE **74,600** with a **3,500** exemption, a **5.95%** combined contribution rate and a **$4,230.45** maximum, and EI at **68,900** maximum insurable earnings, **1.63%** employee and **2.282%** employer.

## Input rules, measured

- `tax_rates` dates must be full **YYYY-MM-DD** strings; bare years answered "Not a date (YYYY-MM-DD): 2026".
- `get_legislation_section` takes a `section` number such as `18` or `125` (subsections are included in the section) or "schedule II"; `18(1)` was refused with a message naming the three acts.
- Errors arrive as plain text, not JSON-RPC error frames.
- CRA document dates are document dates, not tax-year filters.

## Pricing and limits

- **Free, public and read-only.** No account, key or sign-in; it cannot access taxpayer accounts, file returns or take payments.
- **Bounded CRA index.** 441 selected English CRA publications, not the whole CRA website, with no historical versions.
- **Version drift recorded.** The server reports **0.4.0** in `serverInfo` while the Official MCP Registry's `isLatest` record reads **0.3.0**.
- **Unofficial reproductions labelled.** Case and law text from A2AJ is labelled unofficial, and legislation carries the Open Government Licence notice.

## Where this earns its place

The catalog carries US tax and payroll surfaces and one Canadian tax-sale due-diligence tool; Acquill is the first Canadian tax-research surface here: CRA guidance, federal statutes and case law behind one search, with dated rates that name the day a rate changed and prorate the year by days.

## Frequently asked

### Is Acquill free and keyless?

Yes. A keyless `initialize` and `tools/list` answered **HTTP 200** and the seven tools returned data without a credential.

### Which sources does it search?

Selected English CRA HTML publications, the Income Tax Act, Excise Tax Act and Income Tax Regulations from the Justice Canada consolidated XML, and A2AJ court and tribunal decisions.

### How does it handle a mid-year rate change?

`tax_rates` returns each period with start and end dates and day counts and gives a prorated rate for the year. For Ontario 2025-01-01 to 2026-12-31 the small-business rate was 3.2% to 2026-06-30 and 2.2% from 2026-07-01, a prorated 2.948%.

### Can it access my CRA account or file a return?

No. It serves public information only: it cannot access taxpayer accounts, file returns or make payments.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [TaxSale Intelligence MCP - Canadian Tax Sale Due Diligence](/hermes/mcp/servers/external/taxsale-intelligence-mcp/)
- [MCP Server Discovery - December 17, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december17-2026-evening)
