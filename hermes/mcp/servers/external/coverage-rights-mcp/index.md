---
title: "Coverage Rights MCP - Insurer Denial Rates and Appeals"
description: "Keyless MCP over U.S. health-insurance denial data: CMS-0057-F prior-auth metrics, 42,749 California review outcomes and appeal routes."
category: "Healthcare"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-26
source: "mcpservers.org servers/19 refill (www-coverage-rights-com-mcp, lastmod 2026-12-26T00:16:58Z); POST initialize, tools/list and eight tools/call requests on https://www.coverage-rights.com/api/mcp read 2026-12-26 between 10:05Z and 10:25Z; official registry record com.coverage-rights/coverage-rights 1.4.1 published 2026-11-10T20:19Z; vendor methodology https://www.coverage-rights.com/data and the California DMHC independent medical review dataset at data.chhs.ca.gov read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, health, insurance, prior-authorization, appeals, medical-review, keyless]
last_updated: "2026-12-26"
---

# Coverage Rights MCP

**Whether an insurer denies a treatment and whether an independent reviewer overturns that denial are two different measurements over two different denominators. Coverage Rights returns both with their scope: 15 insurers' own CMS-0057-F prior-authorization metrics, and 42,749 published California independent medical review decisions from 2001 to 2026.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.coverage-rights.com/api/mcp
serverInfo:    coverage-rights 1.4.1, protocol 2025-06-18
Auth:          None (free, read-only, no account)
Tools:         10
Registry:      com.coverage-rights/coverage-rights 1.4.1
Vendor page:   https://www.coverage-rights.com/mcp
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-26T00:16:58Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **coverage-rights** **1.4.1**, `title: "Coverage Rights" with the description "health-insurance denial data"`, `websiteUrl: https://www.coverage-rights.com`. A keyless `POST tools/list` answered **200** with **10** tools.

## The ten tools

| Tool | Required | What it answers |
|---|---|---|
| `list_insurers` | none | Tracked U.S. health insurers and whether verified CMS-0057-F prior-authorization metrics exist |
| `get_insurer_metrics` | `slug` | An insurer's CY2025 prior-authorization metrics (denial rate, appeal overturn rate, decision times) from its own CMS-0057-F disclosure, plus contract-level rows |
| `rank_denial_rates` | none | Insurer prior-authorization denial rates ranked within compatible reporting cohorts, each with its scope, method and source link |
| `get_treatment_outcomes` | `slug` | How often insurer denials of a treatment or drug were overturned by independent reviewers in the published California decisions |
| `get_condition_outcomes` | `slug` | The same outcomes for a condition, with the most-fought treatments for it |
| `search_outcomes` | `query` | Treatments and conditions by the names used in the published data |
| `get_appeal_rights` | `program`, `denial_reason` | The governing appeal route, missing facts, filing recipient, deadlines and external review status |
| `get_drug_playbook` | `drug` | Curated medication background, common denial patterns and historical California outcomes for covered GLP-1 and IBD drugs |
| `prepare_knee_injection_evidence` | none required | A category-level evidence checklist for a knee osteoarthritis hyaluronic-acid injection denial |
| `get_state_external_review` | `state` | How a state's external review process works: deadline, regulator contact and key facts (11 states verified) |

## What a call returns

- **`list_insurers`** returned **15** insurers, every one with `has_verified_metrics: true`, each with its reporting cohort and source scope (UnitedHealthcare, Humana, Aetna, Elevance Health, Kaiser Permanente, Centene and nine more).
- **`rank_denial_rates`** returned **15** ranked rows across three reporting cohorts (`multi-line`, `medicare-advantage`, `marketplace`), with the standing note that ranks restart within each cohort and must not be compared across them. Cohort leaders: **Centene** **9.8%** denial and **69%** appeal overturn, **Kaiser Permanente** **9.1%** and **44.3%**, **Humana** **6.8%** and **53.2%**.
- **`get_insurer_metrics` on `unitedhealthcare`** returned the 2025 rollup: **8,593,632** prior-authorization requests, denial rate **12.9%**, appeal overturn rate **57.7%**, built from **63** posted Medicare Advantage contract disclosures. The payload's own note says UnitedHealthcare separately publishes a **91.7%** approved headline on a different reporting basis, and the two must not be compared.
- **`search_outcomes` on `wegovy`** returned **675** decisions at an **88.7%** overturn rate against a corpus of **42,749** decisions and an overall **52.5%** overturn rate; source California DMHC Independent Medical Review outcomes (CHHS Open Data), covering 2001 to 2026.
- **`get_treatment_outcomes` on `wegovy`** split it: obesity **633** decisions, **89.4%** overturned; pre-diabetes **23** and **100%**; hyperlipidemia **22** and **95.5%**.
- **`get_condition_outcomes` on `back-pain`** returned **337** decisions, **20.5%** overturned, with physical therapy **18** and **22.2%** and IDET **13** and **0%** as the most-fought treatments.
- **`get_drug_playbook` on `ozempic`** returned the brand and generic (semaglutide), the FDA indication (type 2 diabetes), three common denial patterns (indication mismatch, step therapy, quantity and refill) and appeal angles.
- **`get_state_external_review` on `MA`** returned the Office of Patient Protection process, a **4 calendar month** filing deadline from receipt of the written notice, the phone line and three primary sources, all verified 2026-12-08.
- **`get_appeal_rights` on `Original Medicare` with `medical-necessity`** returned the route "Original Medicare Part A or Part B claim appeal", `route_confidence: "needs-input"`, and the two facts it still needs (appeal stage, current status).

## Where the answers come from

Two datasets with different scopes, and the payload keeps them apart. Insurer metrics come from each insurer's own **CMS-0057-F** prior-authorization disclosure, rolled up to the insurer with the contract rows listed. Treatment and condition outcomes come from California's published **DMHC independent medical review** decisions (CHHS Open Data, 42,749 records, 2001 to 2026). The methodology page is https://www.coverage-rights.com/data. Every result carries its source links and a not-medical-advice note.

## Why this earns its place

The catalog holds [BillBack](/hermes/mcp/servers/external/billback-mcp/) for a medical bill checked before payment, [Sears William](/hermes/mcp/servers/external/searswilliam-mcp/) for healthcare cost lookups and [Senior Legit](/hermes/mcp/servers/external/seniorlegit-mcp/) for Medicare provider records, but nothing that returns insurer prior-authorization denial rates from CMS-0057-F with the cohort they can be compared in, or independent-review overturn rates by treatment, condition and year. For a benefits advisor, a patient advocate or a provider billing office, the ranking cohort and the appeal route are the two facts the tool refuses to hand over without qualification, which is why they are usable.

## Recorded defects and caveats

- **The argument values are hyphenated.** `get_appeal_rights` with `denial_reason: "not_medically_necessary"` returns a validation error listing the seven valid options: `medical-necessity`, `experimental-investigational`, `prior-authorization`, `out-of-network`, `not-covered-benefit`, `coding-billing-error`, `prescription-drug`. A model that writes snake_case hits the refusal, which does list the valid values.
- **A route starts as `needs-input`.** With only program and reason, the answer names the filing recipient and the documents to gather but asks for the appeal stage and current status before it will resolve the external review track.
- **State external review detail covers 11 states.** MA, CA, TX, FL, NY, PA, IL, OH, GA, NC and MI are verified; other states return the covered list.
- **Ranks are per cohort.** The payload states ranks must not be compared across the three reporting cohorts.
- **Two measurements, two scopes.** The insurer denial rate combines standard and expedited requests as the rollup note describes, and the California review outcomes are California only.
- **Not legal or medical advice.** The payload says so on every result.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and eight `tools/call` requests answered keyless on 2026-12-26. Results are read-only.

### Where do the insurer numbers come from?

Each insurer's own CMS-0057-F prior-authorization disclosure, rolled up with the contract rows and source URLs attached. The payload warns that an insurer's own published headline can use a different basis: UnitedHealthcare's separate 91.7% approved figure is not comparable with the 12.9% denial rate.

### What does the 42,749-decision corpus cover?

Published California DMHC independent medical review decisions from 2001 to 2026. It is the state's own published data and is not a national sample; the payload states the jurisdiction as California on every outcome result.

### Which denial reasons does the appeal-route tool accept?

Seven: `medical-necessity`, `experimental-investigational`, `prior-authorization`, `out-of-network`, `not-covered-benefit`, `coding-billing-error` and `prescription-drug`.

## Related guides

- [BillBack MCP - A Medical Bill Checked Before It Is Paid](/hermes/mcp/servers/external/billback-mcp/)
- [Sears William MCP - US Healthcare Cost Lookups](/hermes/mcp/servers/external/searswilliam-mcp/)
- [Senior Legit MCP - Medicare Care Provider Records](/hermes/mcp/servers/external/seniorlegit-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
