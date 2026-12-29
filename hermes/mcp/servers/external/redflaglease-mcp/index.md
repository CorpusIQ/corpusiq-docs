---
title: "RedFlagLease MCP - Lease Red Flags and State Tenant Law"
description: "Keyless MCP for US residential leases: verified state tenant rules with statute citations, and a red-flag scan of lease text by severity."
category: "Legal"
stars: "n/a (hosted remote Streamable HTTP; no sign-in; read-only tools)"
added: 2026-12-28
source: "mcpservers.org servers/20 refill arrival redflaglease-com-use-with-ai, lastmod 2026-12-29T00:41:42.127Z; POST initialize, tools/list and three tools/call requests on https://redflaglease.com/api/leasecheck/mcp read 2026-12-29 between 04:15Z and 05:05Z (21:00 MST Dec 28 tick); official registry record com.redflaglease/lease-checker 1.0.0 (published 2026-10-19T21:56:39Z) read the same hour; https://redflaglease.com/use-with-ai read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, legal, tenant-law, residential-lease, lease-review, state-law, statutes, keyless]
last_updated: "2026-12-28"
---

# RedFlagLease MCP

**Checks a US residential lease against the state's tenant statute and hands back the flagged clauses with citations: California's 24-hour entry rule, the 21-day deposit return, the 10% rent-increase threshold, and a list of clauses the statute voids. Two read-only tools, no sign-in, statute links on every rule.**

```
Server type:   Hosted remote (Streamable HTTP)
Endpoint:      https://redflaglease.com/api/leasecheck/mcp
serverInfo:    redflaglease 1.0.0, protocol 2025-06-18
Auth:          none, no sign-in; read-only
Tools:         2 (tenant_law, check_lease)
Registry:      com.redflaglease/lease-checker 1.0.0 (published 2026-10-19T21:56:39Z)
Vendor:        https://redflaglease.com/use-with-ai (descriptor /.well-known/mcp.json)
Disclaimer:    information, not legal advice
```

## The handshake, measured

`POST initialize` to `https://redflaglease.com/api/leasecheck/mcp` answered **200** as **redflaglease** **1.0.0** on protocol **2025-06-18**. Its instructions read: *"Use RedFlagLease for US residential leases and tenant law. tenant_law returns verified state rules (deposit caps and return deadlines, late fees, landlord entry, notice periods, unenforceable clauses)..."* `tools/list` answered **200** with **2** tools.

| Tool | Required input | What it answers |
|---|---|---|
| `tenant_law` | `state` (two-letter code) | Verified rules for one state: deposit cap and return deadline, late fees, entry notice, month-to-month termination, rent-increase notice, repairs, retaliation and commonly unenforceable clauses, each with a citation and statute link |
| `check_lease` | `state`, `lease_text` (200+ characters) | Scans lease text for risky or likely unenforceable clauses, each with severity, reason and rule, plus a report link (up to about 45 seconds) |

## Calls driven

**`tenant_law` for CA** answered `verified: true` with page `https://redflaglease.com/laws/california` and main statute *Cal. Civ. Code 1940-1954.06*. Key rules returned:

- **Security deposit:** max **1 month's rent** for most landlords since **July 1, 2024 (AB 12)**, **2 months** for small landlords; return deadline **21 days**; deposits can never be labelled non-refundable (Cal. Civ. Code 1950.5).
- **Landlord entry:** **24 hours'** written notice presumed reasonable (**6 days** if mailed), entry only for listed purposes and normally during business hours (Cal. Civ. Code 1954).
- **Rent increases:** **30 days'** notice for increases of **10% or less**, **90 days** above 10%; statewide cap **5% + local CPI, max 10%** (Cal. Civ. Code 827, 1947.12).
- **Repairs:** repair-and-deduct up to **one month's rent**, at most twice in 12 months; from **Jan 1, 2026 (AB 628)** a working stove and refrigerator are part of habitability (Cal. Civ. Code 1941.1, 1942, 1942.1).
- **Retaliation:** prohibited within **180 days** of a tenant exercising legal rights (Cal. Civ. Code 1942.5).
- **Commonly unenforceable clauses** returned as five items, including a non-refundable deposit (1950.5(n)) and entry "at any time without notice" (1954).

**`tenant_law` for TX** answered `verified: true` with *Tex. Prop. Code ch. 92*. It returned **no statutory cap** on a deposit with a **30-day** return deadline (92.103, 92.104, 92.107); late fees only after rent is **2 full days** late with a safe harbor of **12%** of monthly rent for buildings of 4 units or fewer and **10%** for larger ones (92.019); **no statute** on landlord entry (*"entry rules come from the lease"*); **1 month** month-to-month notice (91.001); repair-and-deduct up to the greater of **one month's rent or $500** (92.052, 92.056, 92.0561); retaliation protection for **6 months** (92.331); and rent control preempted except in declared disasters (Local Gov't Code 214.902).

**`check_lease` for CA on an eight-sentence lease** returned `status: done` after **16.4 seconds** with counts **high 5, medium 1, low 0, missing 5**. The six flags cited the statute behind each one: *Illegal entry clause* (Cal. Civ. Code 1954), *Excessive and likely illegal late fee* (1671(c)-(d)) for a $150-per-day fee, *Illegal security deposit terms* (1950.5) for a three-month non-refundable deposit, *Waiver of habitability and repair rights* (1941.1, 1942.1), *No-notice rent increase* (827, 1947.12) and *One-sided attorney fees and jury waiver* (1717, 1953). The response carried a report link at `https://redflaglease.com/report?id=...`.

## Recorded defects and limits

- **The missing-protections list is behind the report link.** `check_lease` returned `counts.missing: 5` in the structured payload but no list of the missing items; the response exposes only the counts, the six flags, and a `report_url` for the full report.
- **`check_lease` took 16.4 seconds** on a short lease; the tool description warns of up to about 45 seconds.
- **`tenant_law` returns nulls where no statute exists.** For TX, `landlord_entry.citation` and `url` are null with the note *"No statute; entry rules come from the lease."* Read a null as no statutory rule, not as an error.
- **Information, not legal advice.** The site and the tool instructions state this; results should be checked against the issuing authority and the statute links returned.
- **Residential tenancy only.** The tool description scopes it to US residential leases; commercial leases are out of scope.

## FAQ

### Is RedFlagLease free to use?
Yes at this pass: `initialize`, `tools/list` and both tools answered **200** with no key and no sign-in on `https://redflaglease.com/api/leasecheck/mcp`.

### Which states does `tenant_law` cover?
Any two-letter US state code is accepted; this pass verified **CA** and **TX**, both returned with `verified: true`, a state page (`/laws/california`) and statute links to the official code sites.

### How does `check_lease` grade a lease?
It returns each flagged clause with a severity (high, medium, low) and the state rule and citation behind it, plus counts by severity and a count of missing protections. A $150-per-day late fee and a three-month non-refundable deposit both came back **high** under California law.

### Does it work on a lease without a full state code lookup?
`check_lease` takes the state code and the lease text together; the returned flags cite the same rules `tenant_law` lists for that state, so the two tools can be used one after the other.

## Related guides

- [Tenantback MCP - CAM Reconciliation Audit](/hermes/mcp/servers/external/tenantback-mcp)
- [LeaseProof MCP: IFRS 16, ASC 842 and FRS 102 Leases](/hermes/mcp/servers/external/leaseproof-mcp)
- [Workers' Rights MCP - Employment Rulings and Records](/hermes/mcp/servers/external/workers-rights-mcp)
- [Coverage Rights MCP - Insurer Denial Rates and Appeals](/hermes/mcp/servers/external/coverage-rights-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
