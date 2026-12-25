---
title: "Cantelle Follow-up Calculators MCP - Missed Revenue by Trade"
description: "Keyless MCP server with 23 trade-specific calculators for missed follow-up revenue, plus a follow-up guide with call scripts for each."
category: "Sales"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-24
source: "chatmcp/mcpso issue #10649 (2026-12-25T00:03:07Z); POST initialize, tools/list and five tools/call requests on https://cantelle.app/mcp read 2026-12-25 between 04:04Z and 04:07Z; the vendor page https://cantelle.app/ai-assistants and the public homepage read the same hour; official registry app.cantelle/follow-up-calculators 1.6.2"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, calculators, follow-up, service-business, no-shows, revenue, keyless]
last_updated: "2026-12-24"
---

# Cantelle Follow-up Calculators MCP

**Missed follow-ups are the quiet revenue leak of a service business: the estimate nobody called back, the no-show at 7 PM, the invoice at 60 days. Cantelle puts one calculator per trade into the assistant so the owner gets the number from their own figures, then a follow-up guide for the trade with when to call, what to say and the calling rules.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://cantelle.app/mcp
serverInfo:    cantelle 1.6.2, protocol 2025-06-18
Auth:          None (read-only calculators and guides, no account, nothing to sign in)
Tools:         24 (23 calculators, one per industry, plus get_follow_up_guide)
Registry:      app.cantelle/follow-up-calculators 1.6.2 (isLatest)
Vendor page:   https://cantelle.app/ai-assistants
Listed via:    chatmcp/mcpso issue #10649 (2026-12-25T00:03:07Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **cantelle** **1.6.2**, `title: "Cantelle Follow-up Calculators"`, `websiteUrl: https://cantelle.app`. A keyless `POST tools/list` answered **200** with **24** tools, every one read-only.

The `instructions` string tells the model how to be useful with it: send business totals only, never a customer's, patient's or tenant's details; when a result marks an input as an example or says a part was not counted, say so and ask for the user's number; and report each figure with its own period, because some cover a year, others a month, a season or what is open today.

## The 24 tools

One calculator per industry, each named for the leak it prices:

| Trade | Tool | What it prices |
|---|---|---|
| Hotels | `estimate_hotel_no_show_cost` | guest no-shows net of rooms resold and fees collected |
| Restaurants | `estimate_restaurant_no_show_cost` | reservation no-shows and short parties, net of refilled seats |
| Property management | `estimate_late_rent_cost` | rent past due a month, staff time and write-offs |
| Law firms | `estimate_law_firm_uncollected_fees` | billed fees not collected, in dollars and billable hours |
| Private schools | `estimate_past_due_tuition` | tuition past due and the share likely never collected |
| Daycares | `estimate_daycare_open_spot_cost` | tuition lost while open spots wait to be filled |
| Insurance agencies | `estimate_insurance_policy_lapse_cost` | commission lost to policies lapsing for nonpayment |
| Deal sourcing | `estimate_deal_sourcing_funnel` | owners to contact to close a target number of deals |
| Dental practices | `estimate_dental_unscheduled_treatment` | diagnosed treatment patients never booked in 30 days |
| Optometry | `estimate_optometry_recall_cost` | recall patients who did not come back |
| Physical therapy | `estimate_physical_therapy_dropout_cost` | patients who stop before the planned visits end |
| Pharmacies | `estimate_pharmacy_return_to_stock_cost` | filled prescriptions never picked up |
| Veterinary | `estimate_vet_missed_reminder_cost` | pets due for a visit and not seen in time |
| Auto repair | `estimate_auto_repair_declined_work` | recommended work declined and never returned for |
| HVAC | `estimate_hvac_unsold_estimates` | replacement estimates that do not close |
| Plumbing | `estimate_plumbing_membership_lapses` | service plan members who let the plan lapse |
| Electrical | `estimate_electrical_open_estimates` | unsigned panel, EV charger and generator estimates |
| Roofing | `estimate_roofing_claim_pipeline` | insurance claim jobs waiting on homeowners |
| Landscaping | `estimate_landscaping_lost_renewals` | maintenance agreements not renewed |
| Moving companies | `estimate_moving_cancellation_cost` | late cancellations and no-shows, net of refilled dates |
| Cleaning companies | `estimate_cleaning_recurring_conversion` | first-year revenue per extra 1% booking recurring service |
| Pool services | `estimate_pool_unapproved_repairs` | repair estimates not approved within a month |
| Appliance repair | `estimate_appliance_missed_return_visits` | revenue never billed when parts return visits do not happen |
| All 23 | `get_follow_up_guide` | the follow-up guide for one industry, by name |

`get_follow_up_guide` takes an `industry` enum carrying the same 23 slugs and an optional `section`. Every schema omits `required`, which is deliberate: an omitted input falls back to a labelled example rather than an error.

## What a call returns

Four calculators were driven keyless on 2026-12-25, each answered **HTTP 200** with the same shape: a one-line `result`, a `figures` object, a `notes` array, the `inputs` echoed back and a `calculator_url` back to the site with the numbers pre-filled.

- **HVAC** with `estimates: 40`, `close: 35`, `ticket: 12000`, `margin: 45`: "Replacement estimates that don't close come to about **$3,744,000** a year", per month **$312,000**, gross profit **$1,684,800** a year, **26** unsold systems a month, and the what-if "if up to 5 more of every 100 estimates closed: **$129,600** a year". The note reads "You present about 2.9 estimates for every system you sell."
- **Hotel** with `rooms: 80`, `rate: 180`, `occupancy: 70`, `noshow: 6`, `resold: 70`, `fee: 100` returned "No-shows cost you about **$0** a year" and **102** no-show room-nights a month; the same call with `fee: 0` returned **$66,189** a year, **$5,516** a month and the what-if **$6,619**. A 100% fee collected leaves nothing to count, and the tool says so instead of returning a plausible number.
- **Law firm** with `billed: 120000`, `collection: 88`, `hourly: 350`: "Billed fees not collected: **$172,800** a year", **$14,400** a month, **494** billable hours a year and the what-if **$43,200**.
- **Empty arguments** to `estimate_hvac_unsold_estimates` returned "Made-up example business: no number was given" with every input flagged example (50 estimates, 40% close, $11,000 ticket, 40% margin) and the note "Placeholders, not industry averages: estimates, close, ticket, margin. Ask the user for their own."
- `get_follow_up_guide` with `industry: "hvac"` returned "How to follow up on unsold HVAC estimates" in structured `title` and `text`: sort homeowners by situation, set the next contact date at the kitchen table and call within two days, then time calls to the weather and the season, and close every file with a reason.
- An out-of-enum `industry: "salon"` came back `isError: true` with `-32602 Input validation error` listing the 23 valid values.

## Why this earns its place

The catalog holds calculators, but they price a tax, a payroll or a loan. This is the first guide here that prices **the revenue a business loses to a missed follow-up** and gives the owner the follow-up playbook in the same connection. Two things separate it from another cost-of-inaction tool:

- **Per-trade inputs, not a generic template.** Each calculator asks for the numbers that trade actually keeps (estimates presented and close rate for HVAC, rooms, ADR and no-show fee for a hotel, billed fees and collection rate for a law firm) and returns the "what-if" for a small move on the same page.
- **The guide beside the number.** `get_follow_up_guide` carries the playbook for the trade: when to make contact, call scripts and calling rules, so the answer is the number and the next step.
- **Honest defaults.** Omitted inputs come back marked as examples, nothing is called a forecast, and every payload carries "An estimate from the numbers entered. Not a forecast, and not financial advice."

For an operator the first questions are concrete: "what do no-shows cost my hotel a year", "what are our unsold HVAC estimates worth", "what is our collection rate costing the firm", "how should we follow up on these estimates".

## Recorded defects and caveats

- **No `required` field on any schema.** That is a design choice - a missing number becomes a labelled example - but a client that validates before calling will not warn the user that a figure is missing; the example marking is only visible in the response text.
- **The hotel calculator answers $0 when the no-show fee is 100%.** Correct arithmetic (the fee recovers the room), but a casual read of "costs you about $0 a year" can be mistaken for a broken tool. The `fee` input is the lever.
- **US service businesses only.** `get_follow_up_guide` is written for US trades and the figures are in dollars; no other currency or tax treatment was observed.
- **Vendor privacy claim not independently measured.** The vendor page states the numbers entered and the answer are not kept and that only the tool used is logged. That is the vendor's statement; this pass did not test it.
- **ChatGPT directory absent.** The vendor's own page says Cantelle is not in ChatGPT's directory yet and works as a custom MCP connector with no sign-in.
- **Registry and serverInfo agree.** `app.cantelle/follow-up-calculators` returned four records (1.5.0, 1.6.0, 1.6.1, 1.6.2 isLatest) and `serverInfo.version` reads 1.6.2. No repository is published for the server.

## FAQ

### Do I need an account or an API key?

No. `initialize`, `tools/list` and `tools/call` all answered keyless, and the vendor page says it is free with no Cantelle account.

### What happens if I leave a number out?

The calculator uses a placeholder and labels it: the result says "Made-up example business: no number was given" and the inputs carry an `(example)` mark, with the fields listed in `example_inputs`. It does not present the example as an industry average.

### Can it change anything?

No. All 24 tools are read-only calculators and guide lookups. The vendor states it cannot change anything in an account or its files.

### Which industries does the follow-up guide cover?

The same 23 as the calculators, passed as the `industry` enum: hotels, restaurants, property_management, law_firms, private_schools, daycares, insurance_agencies, deal_sourcing, dental_practices, optometry, physical_therapy, pharmacies, veterinary, auto_repair, hvac, plumbing, electrical_contractors, roofing, landscaping, moving_companies, cleaning_companies, pool_services and appliance_repair. Any other value is refused with `-32602` listing the valid set.

### Where does the calculator send the answer?

Each payload carries a `calculator_url` back to the matching calculator page on cantelle.app with the inputs in the fragment, so the operator can open the same numbers in the browser.

## Related guides

- [Calculator MCP: US Tax, Paycheck and Loan Calculators](/hermes/mcp/servers/external/calculator-mcp/)
- [CalcBloc MCP - Payroll Numbers With a Source Attached](/hermes/mcp/servers/external/calcbloc-mcp/)
- [Invoice and Receipt QA MCP - Decimal Invoice Audit](/hermes/mcp/servers/external/invoice-receipt-qa-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
