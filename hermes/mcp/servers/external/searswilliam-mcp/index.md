---
title: "Sears William MCP: US Healthcare Cost Lookups"
description: "Thirteen keyless tools for US drug prices, Medicare costs, state coverage rules, 4,449 hospitals and price files."
category: "Healthcare / Cost Data"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-14
source: "mcp.so feed card sears-william-u-s-healthcare-costs read 2026-12-14 at 21:00 MST; POST initialize, tools/list and seven tools/call requests on https://searswilliam.com/mcp read 2026-12-14 between 04:05Z and 04:20Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, healthcare, drug-prices, medicare, hospitals, state-health, keyless]
last_updated: "2026-12-14"
---

# Sears William MCP

**The price of a prescription, what Medicare pays for a procedure, which hospitals are in a Marketplace network and what a state's insurance complaint route is: five different federal and state datasets that a U.S. patient or employer usually reads one website at a time. Sears William serves them over thirteen keyless read-only tools, each answer carrying its source, date and a link to the full page.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://searswilliam.com/mcp
Auth:          none (keyless, read-only)
Tools:         13 (all read-only)
Protocol:      2025-06-18
Server:        searswilliam-healthcare-costs 2.0.0
Category:      Healthcare / Cost Data
```

## The handshake, measured

`initialize` answered **200** with no credential as **searswilliam-healthcare-costs 2.0.0**, titled *Sears William: U.S. Healthcare Costs*, on protocol **2025-06-18** with the `tools` capability only. The instructions are explicit that answers are read-only figures copied from `searswilliam.com` and are averages or Medicare amounts, not quotes. `tools/list` answered **200** with **13** tools.

## Thirteen tools

| Tool | What it answers |
|---|---|
| `lookup_medication_price` | CMS NADAC pharmacy cost, Mark Cuban Cost Plus Drugs cash price and the Medicare negotiated price for one drug |
| `lookup_medicare_cost` | 2026 Medicare approved amount and the typical 20% patient share for 65 procedures, with CPT or MS-DRG code |
| `lookup_state_healthcare` | Marketplace, Medicaid agency and expansion status, CHIP, balance-billing rating, regulator and complaint route for any state or DC |
| `find_healthcare_tool` | The most relevant free tool or guide on the site for a healthcare question |
| `lookup_hospital` | Any of **4,449** U.S. hospitals: address, phone, ownership, CMS stars, beds, yearly inpatient stays, ER time, charity-care limit, price-file status |
| `lookup_hospital_bill_check` | A hospital's list price against what Medicare paid for common inpatient stays, with local and U.S. median markups |
| `lookup_hospital_price_file_status` | Monthly price-transparency file check: Works, Outdated, Not in CMS format, Broken, Not found, Exempt |
| `lookup_drug_price_changes` | Weekly generic drug price changes from CMS NADAC: biggest increases and drops, brand list-price changes |
| `lookup_medicare_negotiated_prices` | Medicare maximum fair prices for a 30-day supply in 2026, 2027 and 2028 |
| `lookup_medicare_advantage_denial_rates` | By state: 2027 Medicare Advantage contracts, 2025 prior-authorization denial shares, 2027 CMS star ratings |
| `lookup_hospital_marketplace_plans` | Which 2027 HealthCare.gov Marketplace plans list a hospital in their network |
| `lookup_ai_answer_check` | Monthly check of how Grok and Gemini answer 25 common U.S. health-cost questions |
| `search_site` | Full-text search across every page of the site |

## What it returned, driven

**A drug price.** `lookup_medication_price` on `metformin` returned: pharmacies pay as little as **$0.01** per 500 mg tablet, about **$0.44** for 30, before fees (CMS NADAC survey, **Dec 9, 2026**); at Mark Cuban Cost Plus Drugs a 30-count of 500 mg costs **$5.31** including the **$5** pharmacy fee plus shipping; and Metformin was filled about **34,375,334** times in Medicare Part D in 2024. Page last reviewed **2026-12-08**.

**A procedure.** `lookup_medicare_cost` on `knee replacement` returned MS-DRG **470** Hip or Knee Replacement at a **$14,453.05** hospital base payment (FY 2027) plus the **$1,736** Part A deductible, and knee arthroscopy (CPT **29881**) at a **$3,858.58** approved amount with an estimated **$771.72** 20% patient share.

**A state.** `lookup_state_healthcare` on `Texas` returned the Federally Facilitated Marketplace (HealthCare.gov), **Texas Health and Human Services** with Medicaid expansion *Not Adopted*, **Texas CHIP**, a **2021** balance-billing protection rating of **C**, the **Texas Department of Insurance** at **(512) 676-6000** and the complaint-page URL.

**A hospital.** `lookup_hospital` on `Cleveland Clinic` (OH) returned CCN **360180**, **4 out of 5** CMS stars (Nov 2026 release), **1,318** beds, **53,780** inpatient stays a year, a typical ER visit of **194** minutes against the national **162**, free care up to **250% FPL**, and price-file status *Works* (checked **Dec 13, 2026**).

**A bill check.** `lookup_hospital_bill_check` on the same hospital for hip or knee replacement returned a list price of **$73,325** against **$19,467** paid by Medicare: a **3.8×** markup at that hospital versus **4.4×** for the Cleveland area median and **4.9×** nationally, on **136** Medicare stays in 2024.

**A negotiated price.** `lookup_medicare_negotiated_prices` on `Eliquis` returned **$231** for 2026, **$237.25** for 2027 and **$245.23** for 2028, checked **Dec 8, 2026** against the CMS file updated **Nov 25, 2026**.

## Limits, measured

- **Averages, not quotes.** The server says figures are averages or Medicare amounts; what a patient pays depends on plan and pharmacy.
- **The Medicare cost lookup is US-only.** The procedures are 65 common U.S. items with CPT or MS-DRG codes and national averages; state amounts live on the page.
- **Two fields can be null.** The knee replacement record returned `medicare_approved_amount_2026: null` with the hospital base payment given in the summary instead.
- **A hospital lookup needs a real hospital name or CCN.** Passing an unknown argument returned an empty result with no error; the schema names `hospital`, `ccn`, `city`, `state`.
- **Snapshot dates are explicit.** Each answer carries `page_last_reviewed`, `page_updated` or a CMS `data_date` (for example the NADAC survey at **Dec 9, 2026**).
- **Read-only.** No tool writes, sends or stores.

## Where this earns its place

For an employer planning a benefits conversation, a patient checking a bill, or an analyst comparing a hospital's chargemaster, the question is always the same: what is the published number and where does it come from. This server answers from CMS, NADAC and the site's own profiles with the date attached. It sits at **★★★★☆** on the healthcare shelf beside BillBack (medical bill review), Senior Legit (CMS provider records) and MedCP (PubMed and clinical trials): the drug-price, state-rule and hospital-profile surface was the open seat.

## Frequently asked

### Do I need an API key?

No. `initialize`, `tools/list` and seven `tools/call` requests all answered HTTP **200** keylessly.

### Where do the drug prices come from?

From the CMS NADAC weekly survey (the page cites **Dec 9, 2026**), the Mark Cuban Cost Plus Drugs cash price and Medicare Part D spending.

### How many hospitals are covered?

**4,449** U.S. hospitals, from CMS Care Compare, CMS cost reports and IRS filings.

### What does the AI answer check do?

It scores how Grok and Gemini answer 25 common U.S. health-cost questions against official sources, monthly.

### Does it write anything?

No. Every tool is read-only.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
