---
title: "SOC 2 Cost MCP - Audit and Platform TCO"
description: "Price a SOC 2 audit before you commit: Year 1 cash, all-in with engineering hours, Year 2 renewal and a two-year total across six platforms."
category: "Compliance"
stars: "n/a (local deterministic calculator, no account and no key)"
added: 2026-12-09
source: "chatmcp/mcpso issue #9312 filed 2026-12-09T09:03:34Z; npx github:schrodinger01/costofsoc2-mcp 1.0.0 driven over stdio JSON-RPC on 2026-12-09 at 10:07Z; homepage costofsoc2.com and its benchmarks endpoint named in the tool descriptions"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, soc2, compliance, pricing, tco, audit, calculator, keyless, stdio]
last_updated: "2026-12-09"
---

# SOC 2 Cost MCP

**Most teams learn what a SOC 2 costs after they have chosen the platform, signed the auditor and started the clock.** This is the same arithmetic up front: Year 1 out of pocket, Year 1 including the engineering hours nobody budgets, the Year 2 renewal, and a two-year total for six compliance platforms and three auditor tiers.

```text
Server type:   Local, stdio
Install:       npx -y github:schrodinger01/costofsoc2-mcp
Package:       costofsoc2-mcp 1.0.0 (MIT), homepage costofsoc2.com
Tools:         4
Protocol:      2025-06-18
Inputs:        headcount 1-200, audit type, observation window, platform, auditor tier, cloud shape, pentest, insurance, hourly rate
Cost:          none; a deterministic calculator with no account and no key
```

## The handshake, measured

`initialize` with no credential answered as **costofsoc2-mcp** version **1.0.0** on protocol **2025-06-18** with the tools capability, and `tools/list` returned **4** tools. Every number comes from a band table held in the package, with an optional live fetch of the public benchmark file, so the same inputs give the same answer twice.

| Tool | What it does |
|---|---|
| `estimate_soc2_cost` | The full estimate: Year 1 cash, Year 1 all-in with engineering hours, Year 2 renewal, two-year total, and the platform, audit and pentest breakdown |
| `compare_soc2_platforms` | Two-year cash TCO ranked across Vanta, Drata, Sprinto, Delve, Secureframe, Thoropass or DIY on identical inputs |
| `get_vendor_pricing` | One vendor's pricing bands by headcount, audit bundling status, renewal uplift and the source notes behind each band |
| `get_2026_benchmarks` | The live 2026 benchmark JSON from `costofsoc2.com/api/benchmarks.json`, with a bundled snapshot as the offline fallback |

The enumerations are closed and they tell you what the model covers. Audit type is `type1`, `type2` or `type1_then_type2`; observation window is **3**, **6** or **12** months; the platform is one of six products plus `manual`; the auditor tier is `boutique-cpa`, `midmarket-cpa` or `big4-cpa`; the cloud environment is `single`, `multi` or `hybrid`; pentest is on by default, cyber insurance off, internal hours on at **$125** an hour.

## Three calls driven

**A forty-person Type II with a boutique auditor lands in a defined range.** `estimate_soc2_cost` at `headcount 40`, `auditType type2`, `observationMonths 3`, `platform vanta` returned **Year 1 cash $32,200 to $62,640** (median **$47,420**), **Year 1 all-in $40,325 to $78,890** (median **$59,608**) on **65 to 130** engineering hours, **Year 2 cash renewal $35,416 to $74,983** (median **$55,200**) and a **two-year cash total of $67,616 to $137,623** (median **$102,620**). The breakdown is itemised: platform **$12,000 to $20,000** (median $16,000), audit **$11,200 to $24,640** (median $17,920), pentest **$9,000** and up, and the provenance line reads `community_range (verified 2026-12-09)`.

**The comparison ranks on two years, not on the sticker.** `compare_soc2_platforms` with `vanta`, `drata` and `sprinto` at the same 40 headcount put **Sprinto** first on the two-year cash median at **$93,920** (Year 1 platform **$9,500 to $15,500**, median **$12,500**; Year 1 cash median **$43,920**; Year 2 median **$50,000**) with a renewal uplift band of **5 to 15 percent**. The scenario block echoes the assumptions back, including `engineeringHoursIncluded: false`, so a reader can see that the comparison is cash only.

**The vendor record says how opaque the vendor is.** `get_vendor_pricing` on `vanta` returned `pricing_transparency: "opaque_demo_only"`, `audit_bundled: false`, `last_verified_at: "2026-12-09"`, a renewal uplift of **10 to 25 percent** with the reason written out (*"First-year startup or accelerator discounts frequently step down at Year 2 renewal, and adding headcount tiers, Trust Center add-ons, or ISO 27001 can lift Year 2 contract value"*), and headcount bands starting at **$7,500 to $12,000** a year for 1 to 20 people, `source_type: community_range` aggregated from founder reports and procurement benchmarks, with the CPA audit fee explicitly excluded.

## Why this matters for operators

The SOC 2 decision is usually made on a sales call, and the second-year number is the one that hurts. This tool makes the second year a first-class output.

- **The renewal is priced at the same time as the purchase.** A band for Year 2 with a documented uplift sits next to Year 1, which is what turns a cheap first-year offer into a visible two-year commitment.
- **Engineering time is a line, not a footnote.** Sixty-five to a hundred and thirty hours at a stated rate is included in the all-in figure and switchable off.
- **Comparisons run on identical assumptions.** The auditor tier, observation window, pentest and headcount are held constant across platforms, so the ranking is like for like.
- **The source tier travels with the number.** Every band carries `community_range` or a vendor-specific provenance note, so nobody mistakes a community range for a quote.

## Limits recorded

- **It is a model, not a quote.** Bands come from aggregated founder reports and procurement benchmarks, verified on **2026-12-09**, and the vendor's own pricing page is the only thing that binds. Two vendors are flagged `opaque_demo_only`, which means no public price exists to check against.
- **One framework.** SOC 2 only; ISO 27001 or a HIPAA add-on changes the answer and is named as an uplift driver rather than modelled.
- **Headcount capped at 200.** The band tables stop there, so an enterprise estimate is out of scope.
- **`get_2026_benchmarks` was not driven in this pass.** It fetches a live endpoint when online and falls back to the bundled snapshot offline, so the numbers above are the local band tables and the comparison, not the remote dataset.
- **US-shaped inputs.** Dollars, US CPA audit tiers and US pentest bands; a European auditor is priced separately and is not an input.

## FAQ

### Does SOC 2 Cost MCP need an account or an API key?

No. `initialize`, `tools/list`, `estimate_soc2_cost`, `compare_soc2_platforms` and `get_vendor_pricing` all answered locally with no credential and no network call on 2026-12-09.

### What does a SOC 2 Type II cost for a 40-person company?

At 40 headcount with a boutique CPA firm and a three-month observation window, Year 1 cash came back at **$32,200 to $62,640** with a **$47,420** median, and the two-year cash total at **$67,616 to $137,623** with a **$102,620** median. Adding 65 to 130 engineering hours at $125 lifted Year 1 all-in to a **$59,608** median.

### Does it compare Vanta, Drata and Sprinto?

Yes, on the same scenario. At 40 headcount, Type II, boutique auditor, Sprinto ranked first on the two-year cash median at **$93,920** against the comparison set, with the assumptions echoed back in the response.

### Where do the numbers come from?

From band tables inside the package with a provenance field on each band - `community_range` for aggregated 2025-2026 founder and procurement reports - plus an optional live benchmark fetch from `costofsoc2.com/api/benchmarks.json`. The vendor's own pricing page remains the source of truth.

## See Also

- [The Art of Service MCP - Compliance Framework Crosswalks](/hermes/mcp/servers/external/theartofservice-compliance-mcp/) - which control a framework demands, rather than what it costs
- [Tiana Seller Compliance MCP](/hermes/mcp/servers/external/tiana-seller-compliance-mcp/) - marketplace compliance obligations before they are enforced
- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - the entity record a compliance file starts from
