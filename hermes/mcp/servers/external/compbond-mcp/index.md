---
title: "CompBond MCP: Workers' Comp and Surety Bond Data"
description: "Keyless US workers' comp class codes, state bond limits, settlement caps and BLS injury data across seven read-only tools."
category: "Compliance"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-14
source: "queue #9804 read 2026-12-14 at 10:00 MST; POST initialize, tools/list and seven tools/call requests on https://compbond.com/api/mcp read 2026-12-14 between 17:05Z and 17:25Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, workers-compensation, surety-bonds, insurance, bls, compliance, keyless]
last_updated: "2026-12-14"
---

# CompBond MCP

**Workers' compensation class codes, statutory surety limits, settlement caps and injury rates are normally four different reference tables in four different formats, and an agent asked "what does roofing cost to insure in Texas" has to find all four. CompBond puts them behind seven keyless read-only tools with the source, the verification date and the provenance tier attached to every record.**

## The handshake, measured

`initialize` answered **200** as **com.compbond/us-wc-surety 1.0.0** on protocol **2025-06-18**, titled *CompBond US Workers' Compensation, Commercial Surety Bond, BLS QCEW/SOII, and 50-State Statutory Settlement data server*, with the CC BY 4.0 Zenodo DOI **10.5281/zenodo.24745495** in its instructions. `tools/list` answered **200** with **7** tools. No session header was issued and none was needed, and every record carries the source banner **CompBond Open Data v2026.12.7**.

## What it returned, driven

**A class code with a state adjustment.** `lookup_class_code` on `roofing` in state `TX` matched one record: code **5551** *Roofing, All Kinds & Drivers*, risk tier **Very High**, a published rate range of **9.8 to 34.5** per 100 payroll with a **22.15** benchmark midpoint, California WCIRB equivalents **5552/5553**, New York **5551**, Pennsylvania **0659**, and `split_eligible: true`. Texas carried a `rate_multiplier` of **0.79** against NCCI / TDI and an `estimated_state_mid_per_100` of **17.5**, or **USD 17,499** a year per **100,000** of payroll. The same query without a state returned the same record with `state_adjustment: null`. The record's own audit trap: *"Highest-scrutiny code in workers' comp. California splits roofing by hourly wage threshold (5552 low-wage vs. 5553 high-wage); missing subcontractor COIs get audited at full 5551 rates."*

**A state's rating regime.** `lookup_state_wc` on `Texas` returned bureau **NCCI / TDI**, agency *Texas Dept. of Insurance (Division of WC)*, statute *Tex. Lab. Code Title 5 (§ 406.033 Non-Subscriber)*, the **#1 non-subscriber state** exemption rule, **Form DWC-005** required annually if the employer has **5 or more** staff, ghost policy *Not Needed / Optional* at **$700 to $1,150 a year**, Oregon DCBS CY 2024 rank **40** at index **0.78** and **72%** of the median, and the penalty that a non-subscriber loses common-law defenses in uncapped civil suits. `last_verified_iso 2026-12-02`.

**A state's statutory bond limits.** `lookup_state_bond` on `California` returned a **$25,000** CSLB contractor bond raised from **$15,000** under SB 607, an auto dealer bond of **$50,000** retail or **$10,000** wholesale and motorcycle, a bonded title at **1x** fair market value held **3 years** by the DMV, a **$15,000** notary bond over a **4-year** term (est. flat bond cost **$38 to $55**, filing fee **$40**), the notarial fee rising from **$15 to $20** per signature on **January 1, 2027** under AB 1597, RON status *SB 696 Phased Rollout (≤2030)*, and the probate small-estate cap of **$208,850** for 2025 to 2028.

**A state's settlement caps and schedule.** `lookup_state_settlement` on `New York` returned the **2026-07-01 to 2027-06-30** rate period, a **66.67%** gross-average-weekly-wage replacement rate, a maximum weekly TTD and PPD of **$1,282.00** (exact **$1,281.50**), a **7-day** waiting period, and scheduled loss-of-use weeks of **312** for an arm, **288** leg, **244** hand, **205** foot, **160** eye, **75** thumb, **46** index finger and **150** both ears. The scheduled maximums come back to the cent: arm **$399,828**, leg **$369,072**, hand **$312,686**. Notice deadline **30 days** written notice to the employer, filing limitation **2 years**.

**BLS injury rates by industry.** `lookup_bls_injury_rate` on `roofing` mapped NAICS **238160** Roofing Contractors (Construction) to CompBond class **5551** and returned five official SOII years: TRC **3.6** (2021), **3.9** (2022), **3.2** (2023), **2.4** (2024), **3.1** (2025) per 100 FTE, with DART **2.7 / 2.5 / 2.0 / 1.7 / 2.3** and DAFW **1.8 / 1.9 / 1.5 / 1.1 / 1.6**. `synced_at_iso 2026-12-04`, series ids included.

**Wage adequacy.** `lookup_bls_wage_adequacy` on `California` returned the **2026 Q2** BLS QCEW average weekly wage of **$1,875** (up **$118**, **6.7%**), covered employment **18,391,631**, a statutory maximum TTD of **$1,764.11**, and a cap-to-wage ratio of **94.1%**. The longitudinal series starts at **$1,372** in 2019 and reads **$1,865** for 2025, with both an annual and a Q2 2026 row in the same array.

**The open datasets.** `list_open_datasets` returned **11** CC BY 4.0 datasets under concept DOI **10.5281/zenodo.24745495** (version DOI **10.5281/zenodo.24917465**) with JSON and CSV URLs, an OpenAPI 3.1 spec at `compbond.com/openapi.json` and a Markdown mirror at `compbond.com/md`: class codes, state WC, state bonds, state settlement, federal and international statutes, BLS SAWW, panel QCEW 2019 to 2026, Oregon DCBS ranking, BLS SOII injury rates, compliance enforcement and a NAICS to class-code bridge.

## Limits, measured

- **A benchmark range, not a filed loss cost.** Class-code rates carry `provenance_tier: public_benchmark_range`, `last_verified_iso 2026-12-02`. Statutory fields are labelled `statutory_exact` and come back to the cent; the rate is a range with a midpoint.
- **Seventy class codes.** The tool description says **50** Zenodo core codes plus **20** extended bureau codes, not the full NCCI classification table.
- **The state figure is an estimate.** The state-adjusted midpoint is the national midpoint times a published `rate_multiplier` (Texas **0.79**, **17.5** against **22.15**), labelled `estimated_state_mid_per_100`.
- **BLS readings are annual.** Injury rates run to **2025** and were synced **2026-12-04**; the QCEW series mixes an annual and a quarterly row for 2026.
- **One code or state per call.** No bulk enumeration tool; bulk access is the 11 open datasets behind `list_open_datasets`.
- **Read-only.** Every tool reads a public reference table and none writes, sends or stores anything.

## Where this earns its place

For a business that buys workers' compensation, the numbers that move a quote are the class code, the state multiplier, the payroll base, the injury rate and the statutory cap. All five answer from one keyless server with the verification date and the source citation attached, so a quote or a budgeting question can be checked rather than guessed. It sits at **★★★★☆** on the compliance shelf: narrow to US workers' compensation and surety bonds, exact where it is narrow, and fully open for a reader to re-perform from the Zenodo datasets.

## Frequently asked

### Do I need an API key?

No. All **7** tools answered `initialize`, `tools/list` and `tools/call` at HTTP **200** with no credentials and no session header.

### What is a workers' comp class code?

A four-digit code that sets a business's workers' compensation rate band. `lookup_class_code` on `roofing` returned **5551** with a **9.8 to 34.5** rate range per 100 payroll, a **22.15** midpoint, and California's separate **5552/5553** split by hourly wage.

### Does it quote bond prices?

It returns statutory bond amounts (California contractor **$25,000**, dealer **$50,000** retail, notary **$15,000**) rather than insurance premiums. The one pricing hint is the California notary's `est_flat_bond_cost_usd` of **$38 to $55**.

### How fresh is the data?

Every response names the build: **CompBond Open Data v2026.12.7**, class records verified **2026-12-02**, BLS synced **2026-12-04**, with the newest injury year **2025**.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
