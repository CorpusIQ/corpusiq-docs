---
title: "Aurgus MCP - ASC 606 and ASC 842 Figures With Citations"
description: "Keyless ASC 606, 340-40 and 842 calculators return step-by-step math and ASC paragraph citations; the close on your own files needs an account."
category: "Finance"
stars: "mcp.so submission #10265, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10265; https://mcp.aurgus.com/api/mcp initialized, listed and driven keyless on 2026-12-19; registry record com.aurgus/aurgus 1.0.1; https://aurgus.com/connect/claude/ and https://aurgus.com/pricing read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, accounting, asc606, asc842, revenue, lease, keyless, remote]
last_updated: "2026-12-19"
---

# Aurgus MCP

**Keyless ASC 606, 705-20, 340-40 and 842 calculators that show the step-by-step math and the ASC paragraph behind every step. The close on your own files sits behind an Aurgus account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.aurgus.com/api/mcp
Auth:          None for the four public tools; an Aurgus account for the close on your own files
Tools:         5 (help, explain, request_real_run, calculate, aurgus)
Registry:      com.aurgus/aurgus 1.0.1 isLatest
Category:      Finance
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `aurgus` version **1.0.2** (build `a73994b`), titled "Aurgus - Rebate, Revenue & Lease Close (ASC 606 / 705-20 / 842)". `tools/list` answered **HTTP 200** with **5** tools: `calculate`, `explain`, `help`, `request_real_run` and `aurgus`. The instructions say figures are computed under ASC 606, 705-20, 340-40 and 842 (lessee), no account is needed for a single calculation, and a person certifies the terms and the column mapping in the browser because no tool can certify.

The official MCP registry carries **com.aurgus/aurgus 1.0.1** `isLatest`, published **2026-12-19T19:29:14Z** (1.0.0 on 2026-11-01), described as "Governed rebate, billback and lease closes (ASC 606, 705-20, 340-40, 842), every figure traced." The vendor page at https://aurgus.com/connect/claude/ lists the free tools and the connect flow; the pricing page prices the self-serve Pro plan at **$600 a month with the first governed close free**, and Enterprise as one platform fee keyed to annual rebate volume.

## The four free calculators

`calculate` takes a `scenario` plus the figures and returns the math with its citation. The help text lists four scenarios:

- `revenue_606`: allocate a transaction price across performance obligations by standalone selling price.
- `lease_842`: measure a lessee right-of-use asset and lease liability with the period schedule.
- `commission_340_40`: capitalize and amortize a cost to obtain a contract.
- `trade_spend_606`: split a co-op, MDF or slotting payment between expense and revenue reduction.

## Driven: an ASC 842 lease, to the cent

`calculate` with `scenario: "lease_842"`, **36** monthly payments of **$3,000** in arrears and a **6%** annual discount rate returned:

| Field | Value |
|---|---|
| `leaseLiabilityUsd` | 98,613.05 |
| `rouAssetUsd` | 98,613.05 |
| `periods` | 36 |
| `classification` | operating |
| Period 1 interest | 493.07 |
| Period 1 ROU amortization | 2,506.93 |
| Period 1 closing liability | 96,106.12 |
| `status` | computed (`ready: true`) |

The payload cites **ASC 842-20-30-1 / 842-20-30-5 / 842-20-25-5/-6** and includes the full 36-period schedule. The $98,613.05 liability reproduces the present value by hand: $3,000 a month for 36 months at 0.5% a month. Because no classification was supplied, the response says it treated the lease as **operating** (the common real-estate case) and asks the caller to confirm or supply the **ASC 842-10-25-2** criteria.

## Driven: ASC 606 allocation, trade spend and a rebate treatment

- `calculate` with `scenario: "revenue_606"`, a **$100,000** transaction price and two items with SSP **$60,000** and **$40,000** allocated **$60,000** and **$40,000**. The response flags one open item: it assumed the two promises are distinct under **ASC 606-10-25-19** and asks you to confirm before signing.
- `calculate` with `scenario: "trade_spend_606"`, a **$5,000** payment against a **$3,000** fair value for a distinct good or service, returned `purchaseExpenseUsd` **3,000** and `revenueReductionUsd` **2,000**, citing **ASC 606-10-32-26 / 705-20-25-2**.
- `explain` for a customer rebate returned `option: reduction_of_revenue`, `roleLabel: Reduction of Revenue`, `ascCitation: ASC 606-10-32-25`, `postingSide: debit`, a grounding verdict `SUPPORTED`, and three citations back to the vendor's answer and glossary pages.
- `calculate` with `scenario: "commission_340_40"` and a **$12,000** commission stopped at `status: needs_input`, asking whether the cost is expected to be recovered before it would capitalize and amortize.

## The account boundary

`request_real_run` answered with `runOnYourNumbers: https://mcp.aurgus.com/connect` and `captured: false`. The `aurgus` greeting returned `authenticated: false`, `nextTool: open_engagement` and the same connect URL, and offers a free sample close. The help text names the scope: payroll, income and sales tax, bookkeeping and audit opinions are out of scope, and nothing is posted to a general ledger. The close on a company's own files runs through the Aurgus account and the paid plan; no account was created in this pass.

## Limits, measured

- The free calculators are stateless: `free: true`, `stateless: true`, `posted: false` in the structured result.
- **Not accounting advice.** The instructions and the responses say figures are computed from the inputs given, not estimated, and that a person certifies.
- `calculate` asked a follow-up for `commission_340_40` instead of assuming recovery; adding `expectedToBeRecovered` is a second call.
- The registry lists **1.0.1** while the server reports **1.0.2** (build `a73994b`).
- Four scenarios only; general ledger, payroll and tax are out of scope by the vendor's own statement.

## Where this earns its place

Lease accounting has a catalogued keyless counterpart in [LeaseProof MCP](/hermes/mcp/servers/external/leaseproof-mcp/) (IFRS 16, ASC 842 and FRS 102). Aurgus is the first ASC 606 revenue-side calculator in the catalog: it splits a co-op payment, allocates a transaction price, cites the paragraph for a customer rebate and returns a full ASC 842 lease schedule whose arithmetic reproduces by hand. The finite scope is stated in the server's own instructions, and the line between free calculation and the governed close is explicit.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at https://mcp.aurgus.com/api/mcp; serverInfo `aurgus` 1.0.2, protocol 2025-06-18, **5** tools.
- `calculate` lease_842, revenue_606, trade_spend_606 and commission_340_40, plus `explain` customer_rebate, `help`, `request_real_run` and `aurgus`: all answered **HTTP 200**; figures quoted above.
- Official MCP Registry search `com.aurgus/aurgus`: 1.0.1 `isLatest`, published 2026-12-19T19:29:14Z.
- No account was created; no OAuth sign-in was started.

## Frequently asked

### Do I need an account to use Aurgus?

No for `calculate`, `explain` and `help`: all answered keyless. The close on your own files needs an Aurgus account through https://mcp.aurgus.com/connect.

### Which standards does Aurgus cover?

ASC 606, ASC 705-20, ASC 340-40 and ASC 842 (lessee). Its help text says payroll, income and sales tax, bookkeeping and audit opinions are out of scope.

### Does the calculator show its math?

Yes. Each answer carries the steps and the ASC paragraph cited (for example ASC 606-10-32-26 / 705-20-25-2 for the trade-spend split, and ASC 842-20-30-1 for the lease measure), and the lease call returns the full 36-period schedule.

### Can I check the lease number myself?

Yes. $3,000 a month for 36 months at a 6% annual rate (0.5% a month) discounts to $98,613.05, and period-1 interest of 0.5% of that balance is $493.07, the figures the server returned.

### Does Aurgus post to my general ledger?

No. The instruction text says it computes beside the ERP and never posts to the general ledger; the structured results carry `posted: false`.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december19-2026-evening)
- [LeaseProof MCP - IFRS 16, ASC 842 and FRS 102 Leases](/hermes/mcp/servers/external/leaseproof-mcp/)
