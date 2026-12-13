---
title: "Alsaba Cloud MCP: Saudi Tender Math, Capped by Law"
description: "Four keyless calculators for Saudi construction contracts: statutory delay-penalty caps, an IPC with retention and VAT, and a rebar budget."
category: "Business Operations"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-13
source: "chatmcp/mcpso filing #9712 read 2026-12-13 at 09:45Z; POST initialize, tools/list and six tools/call requests on https://alsaba.cloud/mcp read 2026-12-13 between 09:50Z and 10:25Z; every figure reproduced by hand from the published formula and the statutory cap in the server's own legal_basis string"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, construction, saudi-arabia, tenders, contracts, keyless]
last_updated: "2026-12-13"
---

# Alsaba Cloud MCP

**A construction contract carries a number nobody computes until the project runs late: the penalty you can legally charge, and the ceiling the law puts on it.** Most answers to that question come out of a spreadsheet that has never read the law. Alsaba Cloud serves four keyless calculators that return the penalty, the cap it is held under, the certified amount for a payment certificate, and a concrete and rebar budget, each with the article of the Saudi regulation it applies.

## The handshake, measured

`initialize` answered **200** with no credential and no session header, as **alsaba-cloud 1.0.0**. `tools/list` answered **200** with **4** tools, none of them named as write or destructive:

- `saudi_delay_penalty_calculator`
- `saudi_ipc_vat_calculator`
- `saudi_concrete_rebar_estimator`
- `list_alsaba_platform_tools`

The schema is strict rather than permissive: `additionalProperties: false`, bounds on every number (`contract_value_sar` above zero and at or below one trillion), and `contract_days` required unless a `daily_rate_pct` is supplied instead. A wrong argument is refused rather than coerced, which is the behaviour a calculator that feeds a contract should have.

## What it returned, driven

**Delay penalty, under the cap.** A contract of **SAR 1,000,000** over **180** days, 30 days late: the daily average came back at **5,555.56**, an effective daily rate of **0.556%**, an uncapped penalty of **166,666.67**, the statutory cap at **20%** worth **SAR 200,000**, and `final_payable_penalty_sar` at **166,666.67** with `cap_applied: false`. The arithmetic reproduces by hand: 1,000,000 / 180 = 5,555.56, times 30 days = 166,666.67, which sits under a fifth of the contract value.

**Delay penalty, past the cap.** The same contract 200 days late returned an uncapped **1,111,111.11** against the same **SAR 200,000** ceiling, and the answer came back at **200,000** with `cap_applied: true`. The cap is the point of the tool. A spreadsheet that multiplies days by a rate gives a number more than five times the value the law allows to be charged.

**The cap changes with the contract type.** A **supply** contract at **SAR 1,000,000** over **90** days, 60 days late: daily average **11,111.11**, uncapped **666,666.67**, a cap of **6%** worth **SAR 60,000**, and a final figure of **60,000**. Construction returns 20%, supply returns 6%, and the response states both in `legal_basis`, citing Royal Decree M/128 of 13/11/1440H Article 72 and Implementing Regulations Article 120, with the 10% FIDIC and private default named as the third case.

**Interim payment certificate.** Gross work to date **SAR 500,000** against **200,000** previously certified returned a current gross of **300,000**, advance recovery at **10%** of **30,000**, retention at **10%** of **30,000**, a net before VAT of **240,000**, VAT at **15%** of **36,000**, and a net payable of **SAR 276,000**. Four lines, each one checkable: 300,000 - 30,000 - 30,000 = 240,000; 240,000 x 1.15 = 276,000.

**Concrete and rebar budget.** A slab of **10 m** by **5 m** by **0.2 m** returned a net volume of **10 m3**, **10.5 m3** with the 5% waste allowance, a rebar ratio of **110 kg/m3** for a slab, and **1,100 kg** or **1.1 tonnes** indicative. The ratio changes by element: slab 110, beam 160, column 190.

## Defects and limits, measured

- **The default daily rate is the daily average, not a contractual rate.** The response says so in `daily_rate_basis`: Implementing Regulations Article 120 permits a graduated contractual percentage, and the tool derives its default from contract value divided by contract duration. A contract that states its own rate has to pass `daily_rate_pct`, or the figure will not match the contract.
- **The rebar number is a budget ratio, not a design quantity.** The server states this itself, naming the Saudi Building Code SBC 304 and asking for verification against approved structural drawings. It is useful for a preliminaries budget and not for a bar bending schedule.
- **The legal basis is a quoted string, not a link.** The article is named and the caps are correct to the capability described, but a reader still has to check the current text of the regulation. No revision date is published beside the citation.
- **Contract duration is required unless a rate is given.** A penalty question asked without the contract duration is refused, which is correct and worth knowing before wiring the tool into an assistant prompt.
- **SAR only.** Every amount is returned in Saudi Riyals with no currency argument.

## Where this earns its place

The catalog holds procurement data surfaces - [Marches du Maroc](/hermes/mcp/servers/external/marches-du-maroc-mcp/), [tenderkit](/hermes/mcp/servers/external/tenderkit/), qlows - which answer *what was awarded and for how much*. Alsaba answers the question that comes after the award: *what is the contract worth when it runs late, and what can be certified and paid this month*. That is a different shelf, and it is the shelf a contractor actually argues about.

The number it returns is a legal ceiling, and the useful part is not the multiplication but the cap. A model without this tool will happily multiply a daily rate by 200 days and hand back a penalty more than five times what the regulation permits. That is the failure mode this surface removes.

## Frequently asked

### What is the delay-penalty cap on a Saudi government construction contract?

**20%** of the contract value under Government Tenders and Procurement Law Article 72. Supply contracts cap at **6%**, and the 10% figure that appears in many contract forms is the FIDIC and private-sector default rather than the statutory ceiling.

### Does the certificate calculator include VAT?

Yes, at **15%** by default, applied after advance recovery and retention, with each of the four lines returned separately so the deduction can be checked against the contract.

### Is the rebar tonnage a quantity I can order against?

No. It is an indicative budgeting ratio by element type, returned with a disclaimer naming SBC 304 and asking for verification against approved drawings.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Marchés du Maroc MCP - Moroccan Public Tenders](/hermes/mcp/servers/external/marches-du-maroc-mcp/)
- [Projexion MCP - Construction Analytics for Agents](/hermes/mcp/servers/external/projexion-mcp/)
