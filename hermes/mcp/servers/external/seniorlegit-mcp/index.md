---
title: "Senior Legit MCP: Medicare Care Provider Records"
description: "Nine keyless read-only tools over 14,671 CMS Medicare care providers, harm citations, fines, staffing and chain ownership."
category: "Healthcare Operations"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-14
source: "mcpservers.org directory arrival seniorlegit-com-data read 2026-12-14 at 21:00 MST; POST initialize, tools/list and six tools/call requests on https://seniorlegit.com/mcp read 2026-12-14 between 04:05Z and 04:15Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, healthcare, medicare, cms, nursing-homes, staffing, compliance, keyless]
last_updated: "2026-12-14"
---

# Senior Legit MCP

**The U.S. Medicare care record is published by CMS across six provider settings and a dozen files, keyed by a six-character CMS Certification Number. Senior Legit serves those records over nine read-only tools, keylessly, with the CMS release dates attached to every answer and a published CC BY 4.0 dataset behind them.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://seniorlegit.com/mcp
Auth:          none (keyless, stateless, no session header)
Tools:         9 (all read-only)
Protocol:      2025-06-18
Server:        com.seniorlegit/cms-care-records 1.1.0
Open data:     DOI 10.5281/zenodo.24617749, CC BY 4.0
Category:      Healthcare Operations
```

## The handshake, measured

`initialize` answered **200** with no credential as **com.seniorlegit/cms-care-records 1.1.0**, titled *Senior Legit CMS Care Provider Records*, on protocol **2025-06-18** with the `tools` capability only. `tools/list` answered **200** with **9** tools. No session header was issued and none was required.

## Nine tools

| Tool | What it returns |
|---|---|
| `lookup_provider_by_ccn` | One provider by six-character CCN and provider type (`nh`, `hh`, `hospice`, `dialysis`, `irf`, `ltch`): star rating, harm citations, immediate-jeopardy citations, three-year federal fines, nurse hours per resident day, RN turnover |
| `verify_provider_record` | Whether a CCN is active in the federal CMS Provider Data Catalog snapshot, with Special Focus and abuse flags |
| `search_providers_by_zip` | Medicare-certified providers in a five-digit ZIP across all six settings, with star ratings in fixed order and `$0` non-referral |
| `get_state_survival_stats` | State-level or national nursing-home harm-citation rates, immediate-jeopardy rates, three-year fines, median turnover, nurse HPRD and stale-inspection share |
| `get_state_harm_stats` | The actual-harm (G-L) and immediate-jeopardy (J-L) shares by state with the same staffing and fine columns |
| `get_dataset_metadata` | CMS file release dates per setting, open CSV URLs, Zenodo DOI and Hugging Face dataset |
| `get_r2_catalog_summary` | The live R2 catalog manifest: shard count, total rows, freshness timestamp |
| `get_r2_shard` | One R2 shard's summary, Schema.org JSON-LD and CSV.gz URL (for example `snf-cost-ca`) |
| `get_chain_contagion_record` | Corporate chain telemetry for chains of five or more homes: harm rate, IJ rate, three-year fines, SFF and abuse counts and state footprint |

## What it returned, driven

**The national picture.** `get_state_survival_stats` returned **51** rows (50 states plus DC) covering **14,671** nursing homes, **8,149** with a harm-or-worse citation, **4,308** with an immediate-jeopardy citation and **$440,026,083** in three-year federal fines. Illinois led on fines: **663** homes, **86.6%** with a harm-or-worse citation, **$70,110,528** over three years. Texas followed at **1,177** homes and **$48,558,114**; California at **1,164** homes and **$26,857,938**.

**One provider.** `lookup_provider_by_ccn` on `035062` (type `nh`) returned **Desert Haven Care Center**, Phoenix, AZ, **1** CMS star, **3** actual-harm (G-L) citations, **0** immediate-jeopardy citations, **$67,818** in three-year federal fines, **4.61** total nurse hours per resident day and RN turnover *"Not in the federal record"*. The response names the CMS file dates: **nh** modified **2026-11-01**, released **2026-12-02**, next update **2027-01-27**, downloaded **2026-12-07**.

**One ZIP.** `search_providers_by_zip` on `85016` returned **11** providers across the six settings, including a dialysis center at **3** stars, a hospice at **2**, the nursing home above at **1**, and two providers whose rating reads *"Not in the federal record"*. On `85001` it returned **0** with the note *"Not in the federal record"* rather than an error.

**The open dataset.** `get_dataset_metadata` names DOI **10.5281/zenodo.24617749**, licence **CC-BY-4.0**, the Hugging Face dataset `SeniorLegit1/cms-skilled-nursing-eb-survival-2026` and the GitHub mirror `seniorlegit/care-provider-records`. The live R2 catalog holds **3,828** shards and **5,709,877** rows, updated **2026-12-02T06:42:47Z**. The benchmark block reports a Kaplan-Meier sample of **12,714**, a 36-month survival spread of **58.6%** to **37.2%** by RN turnover band, a Cox hazard ratio of **1.391** per 30-point turnover rise and **8,225** homes (**56.02%**) with zero fines.

## Limits, measured

- **Not a referral agency.** The server states `not_a_referral_agency: true` and accepts no referral commissions; it is a record reader.
- **Six settings, not every Medicare provider.** The types are nursing homes (`nh`), home health (`hh`), hospice, dialysis, inpatient rehabilitation (`irf`) and long-term care hospitals (`ltch`).
- **Some fields are honestly empty.** RN turnover for Desert Haven reads *"Not in the federal record"*; the same string appears for unmatched providers rather than a null.
- **A stale ZIP is not an error.** `search_providers_by_zip` on a ZIP with no providers returns `count: 0` with a note, not an exception.
- **CMS release cadence bounds freshness.** The nursing-home file was released **2026-12-02** and the next update is listed as **2027-01-27**.
- **Read-only.** No tool writes, sends, or stores anything.

## Where this earns its place

For an operator comparing care providers, a family checking a facility, or an analyst tracking staffing and enforcement, the useful unit is the CMS record itself: the CCN, the harm citations, the fine total, the staffing hours. This server answers that keylessly and attaches the CMS release date, so the number can be cited rather than estimated. It sits at **★★★★☆** on the healthcare shelf beside MDR Ledger (FDA device adverse events), Meridian (cross-agency entity resolution) and BillBack (medical bill checking): the nursing-home and home-health record was the open seat.

## Frequently asked

### Do I need an API key or account?

No. `initialize`, `tools/list` and the six `tools/call` requests all answered HTTP **200** with no credential and no session header.

### What identifiers does it accept?

A six-character CMS Certification Number (CCN) for a single provider, a five-digit U.S. ZIP for `search_providers_by_zip`, a state name or two-letter code for the state tools, or a chain name for `get_chain_contagion_record`.

### Does it cover hospitals and doctors?

No. The six CMS care settings are nursing homes, home health, hospice, dialysis, inpatient rehabilitation and long-term care hospitals.

### Is the underlying data open?

Yes. `get_dataset_metadata` names DOI **10.5281/zenodo.24617749**, a CC BY 4.0 licence, a Hugging Face mirror, a GitHub mirror and a live R2 catalog of **3,828** shards and **5,709,877** rows.

### Does it write anything?

No. All nine tools are read-only and the server declares that it is not a referral agency and takes no commissions.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
