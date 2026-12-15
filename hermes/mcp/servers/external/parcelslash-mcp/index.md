---
title: "ParcelSlash MCP: County Property Tax Benchmarks"
description: "Nine keyless tools over 3,222 county property-tax benchmarks, 25 protest deadlines and statutory homestead cap math."
category: "Real Estate"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-14
source: "mcpservers.org directory arrival parcelslash-com-data read 2026-12-14 at 21:00 MST; POST initialize, tools/list and seven tools/call requests on https://parcelslash.com/mcp read 2026-12-14 between 04:05Z and 04:15Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, property-tax, real-estate, county-data, protest-deadlines, homestead-cap, keyless]
last_updated: "2026-12-14"
---

# ParcelSlash MCP

**A property-tax appeal starts with three numbers: what the county assessed, what the statutory cap allows, and when the protest window closes. ParcelSlash serves those numbers over nine keyless read-only tools, from an open CC BY 4.0 dataset of county appraisal-roll aggregates and a 25-jurisdiction deadline calendar with the statute cited on every line.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://parcelslash.com/mcp
Auth:          none (keyless, no session header)
Tools:         9 (all read-only)
Protocol:      2025-12-11
Server:        com.parcelslash/property-tax-data 1.2.0
Open data:     DOI 10.5281/zenodo.24617742, CC BY 4.0
Category:      Real Estate
```

## The handshake, measured

`initialize` answered **200** with no credential as **com.parcelslash/property-tax-data 1.2.0**, titled *ParcelSlash US Property Tax Data*, on protocol **2025-12-11** with the `tools` capability only. `tools/list` answered **200** with **9** tools. The instructions state the pricing plainly: **$79** Core, **$129** Plus, **$29/yr** Watchdog, **$137** three-year total, **0%** contingency.

## Nine tools

| Tool | What it returns |
|---|---|
| `get_county_benchmarks` | County appraisal-roll benchmarks: effective tax rate, roll year, protest deadline, statute, over-assessed share, median reduction, sample $/sq ft |
| `get_protest_deadlines` | 2026 protest and appeal filing deadlines with statute citations, official forms and assessor portal URLs |
| `compare_flat_fee_vs_contingency` | Flat-fee tier versus a 35% contingency firm on one saving: year-one tax saving and the fee difference |
| `calculate_homestead_cap` | Statutory homestead cap ceiling and excess assessment for TX (10%, Tex. Tax Code s. 23.23), FL (3%), CA (2%) and others |
| `get_dataset_provenance` | Publisher, DOI, Hugging Face mirror, licence, the R2 live-source catalog and the k>=10 privacy floor |
| `search_r2_shards` | The 3,112 live R2 shards: total rows, matching shards and CSV.gz sizes |
| `get_r2_shard` | One R2 shard's summary statistics and Schema.org Dataset JSON-LD |
| `lookup_parcel_equity` | Public appraisal-roll parcel previews by address prefix or slug, or county statutory equity benchmarks |
| `get_protest_brief_quote` | County timezone, statutory window state (`open`, `urgent_t7`, `next_cycle_reserve`), flat tiers and the next deadline |

## What it returned, driven

**Harris County, Texas.** `get_county_benchmarks` returned Harris County with agency **HCAD**, effective tax rate **0.023**, roll year **2026**, a **2026-05-15** deadline rolling to **2027-05-17**, the statute **Tex. Tax Code § 41.43(b)(3)**, **1,482,000** residential parcels, **46%** over-assessed, a median reduction of **$1,290**, a median **$208.63** per sq ft against a comparable median of **$205.35**, and **14 of 26** sampled parcels over-assessed by an average of **$55,028** (average estimated saving **$1,266**).

**The deadline calendar.** `get_protest_deadlines` returned **25** jurisdictions. Texas counties (Harris, Dallas, Tarrant, Travis) share a **2026-05-15** deadline under the same statute; Cook County (IL) runs a rolling Board of Review closing **2026-12-30**; Maricopa (AZ) shows a **2026-12-15** Tax Court filing while the administrative form reopens in **Feb-Apr 2027**; Fulton (GA) is **2026-07-31** under O.C.G.A. § 48-5-311; King (WA) cites RCW 84.40.038.

**The cap arithmetic.** `calculate_homestead_cap` with a prior capped value of **$400,000** and a **$460,000** proposed value under the Texas statute returned a maximum legal capped value of **$440,000**, an excess assessment of **$20,000**, an estimated annual overpayment of **$440** at a **2.2%** effective rate.

**Flat fee versus contingency.** `compare_flat_fee_vs_contingency` on a **$50,000** reduction (**$1,100** year-one saving at 2.2%) priced a **35%** contingency firm at **$385** against ParcelSlash Core's **$79** and Plus's **$129**: **$306** and **$256** cheaper in year one respectively.

**The dataset.** `get_dataset_provenance` names DOI **10.5281/zenodo.24617742**, licence **CC-BY-4.0**, the Hugging Face dataset `ParcelSlash/us-county-property-tax-appraisal-roll-2026` and a **k>=10** minimum cell size with zero homeowner PII. `search_r2_shards` reports **3,112** live shards and **4,098,556** rows; the Texas statewide shard `tx-all-254-counties-acs5` carries **254** county records.

## Limits, measured

- **Benchmarks, not a valuation.** Rows are privacy-protected aggregates with a k>=10 minimum cell size; there is no owner name, address-level value or parcel identifier.
- **Twenty-five deadline jurisdictions with a deadlined window.** The protest tool returns 25 rows; the county dataset covers far more states than the deadline calendar does.
- **The tax saving is an estimate.** `calculate_homestead_cap` projects an annual overpayment at the county effective rate; the actual reduction depends on the appraisal review.
- **A fee calculator, not a filing.** `compare_flat_fee_vs_contingency` and `get_protest_brief_quote` are read-only quotes; no tool files a protest.
- **One protocol ahead of the pack.** The server negotiates **2025-12-11**; clients pinned to an older protocol date may need to accept the newer one.
- **Read-only.** Nothing writes, sends or stores.

## Where this earns its place

For a homeowner, a property manager or an assessor-watching analyst, the three questions are the same: is the value above the cap, what would an appeal save, and when does the window close. ParcelSlash answers all three from one keyless endpoint and cites the statute on the deadline. It sits at **★★★★☆** on the real-estate shelf beside SavePropTax (California Proposition 8 appeals, one state, filing path) and The NLS (Spanish listings): the multi-state county benchmark roll and the statutory cap calculator were the open seats.

## Frequently asked

### Do I need an API key?

No. `initialize`, `tools/list` and seven `tools/call` requests all answered HTTP **200** keylessly.

### Which states are covered?

`search_r2_shards` names Texas (**254** counties), Florida (**67**), New York, North Carolina, Washington, Colorado, Ohio and Indiana in the statutory roll coverage; the deadline calendar holds **25** jurisdictions, led by the four big Texas counties.

### How is the saving calculated?

From the county effective tax rate on the excess assessment. On a **$20,000** excess at **2.2%**, the tool returned an estimated **$440** a year. The contingency comparison assumes a **35%** firm fee on the year-one saving.

### Does it expose homeowner data?

No. The provenance tool declares a **k>=10** minimum cell size and zero homeowner PII.

### Does it file a protest?

No. Every tool is read-only; it returns the evidence, deadline and quote, not a filing.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
