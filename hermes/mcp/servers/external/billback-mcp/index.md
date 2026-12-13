---
title: "BillBack MCP: A Medical Bill Checked Before It Is Paid"
description: "Four keyless tools that read a US medical bill and an EOB for duplicates, balance billing, denials and financial aid, then return the letter."
category: "Finance"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-13
source: "chatmcp/mcpso filing #9647 read 2026-12-13 at 10:12Z; POST initialize, tools/list and eight tools/call requests on https://usebillback.com/mcp read 2026-12-13 between 10:15Z and 10:31Z; four constructed bill-and-EOB scenarios driven, one of them with matching provider names so the EOB comparison runs"
relevance: "★★★☆"
tags: [mcp, discovery, sweep, night, finance, healthcare, medical-billing, insurance, keyless]
last_updated: "2026-12-13"
---

# BillBack MCP

**A medical bill is the one invoice a business owner pays without ever checking it.** The numbers arrive from a hospital, an insurer and a collections agency in three different formats, none of them reconciled against each other, and the person paying is the least equipped to spot the error. BillBack is a hosted server that takes the fields printed on those documents and returns what is wrong with them, which protection applies, and the letter that states it.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://usebillback.com/mcp
Auth:          none (keyless, no account)
Tools:         4 (check_medical_bill, read_guide, list_letter_templates, get_letter_template)
Protocol:      2025-06-18
Server:        billback 1.0.0
Hosting:       Google frontend (server: BillBack, HSTS, DENY framing)
```

## The handshake, measured

`initialize` answered **200** in **695 ms** with no credential as **billback 1.0.0** on protocol **2025-06-18**. `tools/list` answered **200** in **51 ms** with four tools. Eight calls were driven across four scenarios, and every one returned `isError: false` with a `structuredContent` object rather than prose.

The `instructions` string is written like a procedure for the model rather than a feature list: *"When someone shares a medical bill or EOB, read it yourself, then call check_medical_bill with only the billing fields (provider, dates, codes, descriptions, amounts as printed) - never invent a code or a date."* That last clause is the useful one, because the failure mode here is a model filling gaps in a bill with plausible CPT codes.

## What it returned, driven

**A duplicate, priced.** A constructed hospital bill with `99284` printed twice on the same date for **$2,840.00** each came back with `level: likely`, title *"Charged 2 times: code 99284 on 10/02/2026"*, and `amount: 2840.0`. The finding carries the letter to send (`billing_dispute`) and its URL, and the response totals the exposure as `money_found: 2840.0`. A duplicate is the one error a reader can verify by eye, and the server states the check instead of asking the user to trust a score.

**A balance above the EOB, when the provider names match.** The first scenario used `Memorial Regional Hospital` on the bill and `BlueShield PPO` on the EOB, and the server refused to compare them: *"We couldn't match your insurance statement (EOB) to this bill by provider, so we didn't compare the amounts."* That refusal is the correct behaviour, and it is worth measuring **because it is easy to defeat**: with both documents naming `BlueShield PPO network hospital`, the same call returned *"asks for $350.00 more than your insurer says you owe - Bill: $600.00. Insurance statement (EOB): $250.00."* The difference is arithmetic anyone can re-check, and the rule cited is balance billing for in-network care.

**An eligibility screen the user did not ask for.** Every scenario where `household_size` and `yearly_income` were supplied returned a financial-assistance finding with the ratio computed: **176%** of the federal poverty line at **$58,000** for a household of **4**, **194%** at **$42,000** for **2**. The rule cited is IRS 501(r) and the window is stated as *"usually at least 240 days after the first bill"*, which is the number a collections call tries to run past.

**A denial, read as appealable.** An EOB carrying reason code `CO-50` (*"Not deemed a medical necessity by the payer"*) returned `level: right` with the appeal path and its deadlines - **180 days** for many plans, **60** for some Medicare and Medicaid plans - and the `insurance_appeal` letter attached. The server treats a denial as a position to be contested, not a final answer.

**A clean bill, answered with nothing.** An uninsured self-pay doctor bill of **$207.00** across three itemized lines returned `money_found: 0` and one finding: the same financial-assistance screen. No invented error, no padding. That empty result is the one that makes the other three believable.

**The letters, as text.** `list_letter_templates` returns the set - itemized-bill request, billing dispute, pause collections, bill my insurance, and a No Surprises Act complaint - each with a `when` clause. `get_letter_template` on `hold_request` returned the full letter with `[placeholders]`, and it cites **26 CFR 1.501(r)-6** and the **120-day** bar on extraordinary collection actions by a nonprofit hospital. `read_guide` on `medical-bill-errors` and `no-surprises-act` returned sourced guides with the federal help-desk number **1-800-985-3059** and the honest scope note that ground ambulances sit outside the federal law.

## Defects and limits, measured

- **`is_itemized: true` is not honoured.** A bill declared itemized with a single coded line still returned *"Ask ... for an itemized bill - This bill shows totals but not every charge line with its code."* With three coded lines the same flag produced no such finding, so the check appears keyed on line count rather than on the flag the caller sets. Harmless in practice, wrong in principle.
- **The EOB comparison depends on a string match.** Two names for the same hospital and the server declines to compare. That is defensible, but nothing in the response tells the model how to fix it, so a user with a bill from `Mercy Health - Springfield` and an EOB from `Mercy Health Plan` will see the comparison silently skipped.
- **One provider's own scenario, one answer.** Everything here is computed from the fields passed in. A bill with no line detail and no EOB yields little beyond the eligibility screen, which is the correct limit but reads as thin to anyone expecting the RAG narrative of a review site.
- **US only.** CPT, HCPCS, EOB, No Surprises Act, 501(r). For a business operating outside the United States the whole surface is inert.

## Where this earns its place

Every US operator with employees, a health plan, or a family pays medical bills that nobody reconciles. The work is arithmetic and letter-writing, both of which a model does badly by hand and correctly when the tool supplies the rules and the template. Four keyless tools, no account, no storage - the `check_medical_bill` description states the data is processed in memory and nothing is retained - and an answer that separates *likely error* from *your right* from *ask the provider*.

The envelope is narrow on purpose: this is not a medical-claims clearinghouse and it does not talk to an insurer. It reads what is printed and returns what the printed numbers imply. That is enough to turn a 40-minute phone call into a letter with a deadline.

## Frequently asked

### Does BillBack store the bill I send?

The `check_medical_bill` description states the fields are processed in memory and nothing is retained. Saving a case with deadlines and filled-in letters is a separate, opt-in step at the `save_and_track` link the response returns.

### Does it work outside the United States?

No. The whole surface is US-specific - CPT and HCPCS codes, the insurer's EOB, the No Surprises Act, IRS 501(r) - and a non-US bill has no meaningful mapping onto it.

## See also

- [After All Taxes MCP](/hermes/mcp/servers/external/afteralltaxes-mcp/) - the other side of the same envelope: what a paycheck actually nets.
- [Open5500 MCP](/hermes/mcp/servers/external/open5500-mcp/) - employer benefit filings, for the plan side of the same question.
