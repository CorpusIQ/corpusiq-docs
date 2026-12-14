---
title: "LeaseProof MCP: IFRS 16, ASC 842 and FRS 102 Leases"
description: "Keyless lease accounting: classification, amortisation schedule and journal entries for IFRS 16, ASC 842 and FRS 102."
category: "Finance"
stars: "n/a (hosted; classify and calculate keyless, three tools credit-gated)"
added: 2026-12-14
source: "mcpservers.org arrival mvdi/leaseproof-mcp read 2026-12-14 at 10:00 MST; registry dev.pages.leaseproof/mcp 1.0.0 read the same hour; POST initialize, tools/list and five tools/call requests on https://leaseproof.pages.dev/mcp read 2026-12-14 between 17:10Z and 17:30Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, lease-accounting, ifrs16, asc842, frs102, accounting, keyless]
last_updated: "2026-12-14"
---

# LeaseProof MCP

**A lease is not one calculation but three: does it sit on the balance sheet, what does the liability do over its life, and what is the journal entry that records it. LeaseProof answers all three for IFRS 16, ASC 842 and the revised FRS 102 Section 20 through five tools, two of them keyless, and reconciles the schedule to the cent with explicit rounding checks.**

## The handshake, measured

`initialize` answered **200** as **leaseproof 0.1.0** on protocol **2025-06-18**, titled *LeaseProof*. Its instructions read: *"Lease accounting calculations under FRS 102 (2026), IFRS 16 and ASC 842. Results are informational, not an accounting determination. Ask the user for missing lease terms instead of guessing."* `tools/list` answered **200** with **5** tools: `lease_classify`, `lease_calculate`, `lease_transition_frs102`, `lease_remeasure` and `lease_workpaper_export`.

The official MCP registry carries the same server as **dev.pages.leaseproof/mcp 1.0.0**, published **2026-12-13T01:31:55Z**, website `leaseproof.pages.dev`, repository `github.com/Mvdi/leaseproof-mcp`, and the mcpservers.org index picked it up as `mvdi/leaseproof-mcp` in this pass's key set. The version the endpoint reports (**0.1.0**) is behind the registry record (**1.0.0**).

## What it returned, driven

**Classification, all three standards.** `lease_classify` on **ASC 842** with a **60-month** term, **pvOfPayments 100,000**, **fairValue 120,000** and an **84-month** economic life returned `operating`: term is **71.4%** of remaining life against the **75%** guideline, present value is **83.3%** of fair value against the **90%** guideline, and none of the five criteria in **ASC 842-10-25-2** is met. On **IFRS 16** with a **6-month** term it returned an on-balance-sheet lease with the **short_term** exemption available and the single lessee model cited to **IFRS 16.22** and **5-8**. On **FRS 102** with a **24-month** term and an `assetValueWhenNew` of **3,000** for IT equipment it returned the **low_value** exemption, noting that revised Section 20 (effective for periods beginning on or after **1 January 2026**) removes the operating and finance distinction for lessees (**20.45**, **20.5**).

**The calculation, to the cent.** `lease_calculate` on an **IFRS 16** lease starting **2026-01-01**, **60** monthly payments of **2,500** in advance, **6%** nominal annual rate, **3%** annual escalation and **1,200** initial direct costs in USD returned an initial lease liability of **USD 137,508.55**, a liability after the day-one payment of **135,008.55**, a right-of-use asset of **138,708.55**, total payments of **159,274.08**, total interest of **21,765.53**, total depreciation of **138,708.55** and a total cost of **160,474.08**. The **60-row** schedule opens on **2026-01-01** with interest of **675.04**, closing liability **135,683.59** and depreciation **2,311.81**, and closes on **2030-12-01** at a **0.00** liability and a **0.00** ROU. **61 journal entries** were produced, and all **4** checks passed: liability ends at zero; opening plus interest equals payments (**137,508.55 + 21,765.53 = 159,274.08**); journals balance on every entry; ROU fully depreciated over the schedule. The maturity table runs from **30,000** in year one to **33,765.24** in year five of undiscounted payments.

**Three tools answered an account requirement.** `lease_transition_frs102` (with a **2026-01-01** initial application date and **48** remaining periods at **5%** effective), `lease_remeasure` (a 12-period index change) and `lease_workpaper_export` each answered HTTP **200** with `isError: true` and the same text: *"This tool needs a LeaseProof account with credits (3 credits per call). You are not signed in."* The workpaper export is the higher-priced tool at **5 credits per call**. None of those three results was measured.

## Limits, measured

- **Two of five tools answer keyless.** `lease_classify` and `lease_calculate` completed without an account; the transition, remeasurement and workpaper export tools require a signed-in LeaseProof account with credits.
- **Not an accounting determination.** The vendor's own instruction says the results are informational and to confirm term, discount rate and classification with an accountant or auditor.
- **One lease per call.** There is no batch tool; a lease term is capped at **1,200** periods and the schedule and journal are returned inline.
- **Registry and endpoint versions disagree.** The registry lists **1.0.0**; the server reports **0.1.0**.
- **ASC 842 classification defaults to operating.** `lease_calculate` takes a `classification` of `operating` or `finance` for that standard only; IFRS 16 and FRS 102 lessees use one model.

## Where this earns its place

Lease accounting is where a spreadsheet error survives into an audit file: the liability amortises one way, the ROU depreciates another, and the last period has to absorb the rounding. The keyless pair answers the two questions that come first (how is it classified, and what are the opening numbers) and returns a full schedule with the checks printed beside it. It sits at **★★★★☆** on the finance shelf. The transition, remeasurement and workpaper tools are real features, but they sit behind an account, so this pass documents them at the contract level and not the output level.

## Frequently asked

### Do I need an account?

Not for `lease_classify` or `lease_calculate`: both answered keyless at HTTP **200**. `lease_transition_frs102`, `lease_remeasure` and `lease_workpaper_export` answered an account-and-credits requirement (**3**, **3** and **5** credits per call).

### Which standards are covered?

FRS 102 Section 20 as revised for periods beginning on or after **1 January 2026**, IFRS 16 and ASC 842.

### Does it build the journal entries?

Yes. `lease_calculate` returned **61** journal entries for a **60-period** lease and reported all **4** reconciliation checks passed, including that debits equal credits on every entry.

### Is the output an accounting opinion?

No. The server's own instruction says the results are informational, not an accounting determination.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
