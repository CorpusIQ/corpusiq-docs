---
title: "Meridian by Mountain Wave MCP: One Company, Seventeen"
description: "120 keyless tools over 574M public records: a cross-agency dossier that puts SEC, USAspending, OFAC, USPTO, FDA and county data on one entity key."
category: "Business Intelligence"
stars: "n/a (hosted; keyless discovery, 120 tools)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9581 and the mcp.so feed card of 2026-12-11; POST initialize, tools/list and six tools/call requests on https://meridian.mountainwave.ai/mcp read 2026-12-11 between 23:20Z and 23:55Z"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, business-intelligence, public-data, govcon, sec-edgar, ofac, fda, county-data, entity-resolution, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# Meridian by Mountain Wave MCP

**The hardest question in business data is not where to find a number. It is which company the number belongs to.** A contractor is a UEI at USAspending, a CIK at the SEC, a CRD at the investment adviser register, a patent assignee at USPTO and a defendant in a federal court, and each of those systems spells the name slightly differently. Meridian holds 574M public records across 17 verticals and resolves them onto one entity key, so a single call returns every agency's view of the same company, with the provenance of each one printed beside it.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://meridian.mountainwave.ai/mcp
Auth:          none for discovery and these reads; rate limited, sandbox key for more
Tools:         120 (read-only over public records)
Protocol:      2025-06-18
Server:        meridian-by-mountain-wave 1.8.0
Data:          574M+ records, 328+ pre-indexed agency feeds, 465+ open-data sources
Provenance:    17 U.S.C. section 105 federal public domain; zero personal PII
Tier:          commercial_resellable, resale_permitted true
```

## The handshake, measured

`initialize` answered **200** with no credential, as **meridian-by-mountain-wave 1.8.0** on protocol **2025-06-18**. `tools/list` returned **120** tools. That count is not a marketing number: the list is the surface, from `search_unified_meridian_entities` at 15 ms to `get_unified_cross_agency_entity_dossier`, `screen_govcon_federal_contractors`, `search_public_company_xbrl_financials`, `search_ofac_sanctions_entities_and_programs`, `search_geospatial_assets`, `screen_investment_advisers`, `analyze_fdic_banking_and_irs_zip_wealth`, `analyze_us_county_intelligence` and the FDA regulatory set.

Every response carries the same four fields before the data: `connected`, `commercial_tier`, `resale_permitted` and `provenance`, plus a disclaimer naming what the figures are not. That is unusual enough to record. Most public-data servers ship the number and leave the licence to the website.

## One entity, resolved across agencies

`get_unified_cross_agency_entity_dossier` on `"Apple"` with `ticker: "AAPL"` returned **84,793 bytes** in **245 ms** of tool time, and the payload is the argument for the server:

| Field | Returned |
|---|---|
| Identity | Apple Inc., CIK **0000320193**, CRD **142298**, UEI **HJAKCN4NEU95**, CA |
| Domains matched | **12** of 17 |
| Composite score | **88.83** |
| Agency systems stitched | **15** (CPSC, DOL H-1B, EU EUDAMED, FDA 510(k), FDA 483, FJC, JP PMDA, NY Lobbying, SEC adviser, SEC XBRL, USAspending, USPTO and more) |
| Bridges | **34** deterministic links across 11 families |
| Scale footprint | **USD 416,161,000,000** |

The five-axis radar is where the tool says something a filing pack cannot. Scale scores **100.0** against a peer median of **51.1**, financial strength **96.6** against **58.9**, cross-agency reach **100.0** against **39.6**, growth and innovation **69.4** against **55.9**, and compliance hygiene **72.7** against a peer median of **93.4**. One axis below the median, on a company with four CPSC recalls, four FDA Form 483 citations, 821 federal civil cases and 58 product-liability cases in the same dossier. The number is traceable to the rows that produced it, which is the only reason it is worth quoting.

The stitched metrics read like a due-diligence file assembled by hand over a week: **52,722** USPTO patents, **USD 34.55B** of R&D, **USD 35,236,406.47** of federal obligations across **2,811** awards, **21,238** H-1B and PERM filings, **USD 1,082,153** of NY lobbying, 9 Japan PMDA approvals, 1 EU EUDAMED actor, and a predicted 12-month recall probability of **1.67%**.

## The same question asked four ways

**A contractor, ranked by obligations.** `screen_govcon_federal_contractors` with `mode: "contractors"` and `q: "Booz Allen"` returned **25** matching recipients in **6.4 ms**. The first is UEI **JCBMLGPE6Z71**, **USD 87,588,559,422.52** obligated across **126,914** awards, **39** agencies at an agency HHI of **3189**, banded as `Moderately Concentrated`, primary NAICS **541330**, FY2026 **USD 6,283,727,293.95** and a 3-year CAGR of **6.23%**. The second is a separate UEI in New Jersey at **USD 4,803,864,203.88**, one agency (Veterans Affairs), HHI **10000**, banded `Single-Agency Concentrated`. Two legal entities, one brand, and a concentration risk visible only because the register kept them apart.

**Public companies, screened by revenue.** `search_public_company_xbrl_financials` with `mode: "companies"` returned the top **20** of **10,601** companies sorted by revenue in **21.6 ms**: Amazon at **USD 716.924B** revenue, **USD 77.67B** net income, **USD 818.042B** assets, **12.38%** year-over-year and **11.73%** three-year revenue CAGR, with the SEC EDGAR URL attached to the row.

**Sanctions, screened on the same key.** `search_ofac_sanctions_entities_and_programs` on `"Gazprom"` returned **84** matching entities out of **12,329** searchable corporate, vessel and aircraft records across **75** programs, with `personal_pii_excluded: true` and the Treasury source URL on each hit.

**A county, in one dossier.** `analyze_us_county_intelligence` on FIPS **04013** returned Maricopa County at **4,689,558** people, **3.8%** unemployment, a two-bedroom fair market rent of **USD 1,839** at **25.48%** rent-to-income, house prices up **25.38%** over five years and **111.77%** over ten, **639** bank branches, **53** hospitals at 3.21 average stars, **2,460.7 MW** of solar and **413** registered investment advisers holding **USD 470,333,434,964**.

## What it got wrong, measured

Three defects are worth naming before anyone builds on it.

- **The mode enums are not discoverable from the schema.** `screen_govcon_federal_contractors` with `mode: "search"` returned JSON-RPC **-32602**, `Invalid value 'search' for 'mode'`, with the allowed values in the message (`contractors, detail, sbir, naics, agencies, summary`). The same happened on `search_public_company_xbrl_financials` with `mode: "screen"` (allowed: `companies, detail, credit_unions, housing_hpi, summary`). The error is honest and self-correcting, but the schema alone does not tell you which word to use.
- **Two tools disagree on Apple's patent count.** The dossier's super-entity summary says **52,722**; the corporate alpha block says **52,792**. Twenty patents is a rounding-sized difference on 52,000, and it is still two answers to one question.
- **Two tools disagree on Apple's home state and its federal-systems count.** The identity block says primary state **CA** and **15** agency systems; the alpha block says **NY** and `federal_systems_count: 10`. The dossier is a synthesis, and the synthesis has seams. Treat the composite as an index that points at rows, not as a verdict.

## What it costs

The vendor's filing describes three lanes: public discovery keyless at low rate limits, a free instant sandbox key of **500 calls a month with no credit card** from `POST https://meridian.mountainwave.ai/api/v1/keys/sandbox`, Stripe Pro and Team tiers with an `X-API-Key` header, and pay-per-call in **x402 v2 USDC on Base**. The reads above ran on the keyless lane and were not throttled at this volume. Every response also prints `commercial_tier` and `resale_permitted`, which tells you in the payload whether the record can be carried into a customer-facing product. Apple's dossier came back `commercial_resellable` and `resale_permitted: true`.

## Why it belongs in this catalog

CorpusIQ exists because one business question returns different numbers depending on which system answers it. Meridian is the same problem solved as an engineering task rather than a chat: it does not merge the answers into one number, it returns every agency's answer attached to one entity key and lets the reader see where they disagree. The `commercial_resellable` flag and the federal-public-domain provenance make it a data source that can legally be carried forward, which most aggregators in this catalog cannot say.

## Limits

US federal, state and municipal records, plus the named international authorities (EU EUDAMED, Japan PMDA, UK MHRA, Health Canada, EMA). No private-company financials, no customer-level data, no live prices. Discovery is keyless; sustained volume needs a key. The composite scores are the vendor's model, printed with a disclaimer that they are not investment, legal, credit or underwriting advice, and the three defects above are the reason that disclaimer matters.
