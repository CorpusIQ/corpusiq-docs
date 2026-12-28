---
title: "MORVS MCP - 159 Tools Over US Public Records"
description: "Keyless MCP over 229 US public-record datasets: 159 read-only tools covering SEC filings, FDA, sanctions, courts, lobbying and federal money."
category: "Research"
stars: "n/a (hosted remote; free, no account and no key)"
added: 2026-12-27
source: "chatmcp/mcpso issue #10890 (2026-12-28T01:48:36Z); keyless initialize, tools/list and five tools/call on https://api.morvs.ai/mcp read 2026-12-28 between 04:02Z and 04:10Z; https://morvs.ai and https://morvs.ai/pricing/ read the same hour; official registry record io.github.morvs-ai/morvs 0.1.30 (isLatest) against serverInfo 0.1.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, public-records, sec, fda, sanctions, lobbying, compliance, keyless]
last_updated: "2026-12-27"
---

# MORVS MCP

**229 US public-record datasets, 70 million indexed rows and 159 read-only tools behind one keyless endpoint. MORVS joins SEC filings, FDA clearances and recalls, sanctions lists, federal court dockets, lobbying, federal contracts, CFPB complaints, NHTSA, EPA and a long tail of agency registers into one BM25 search with the source URL on every row.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://api.morvs.ai/mcp
serverInfo:    morvs 0.1.0, protocol 2025-06-18
Auth:          none; no account and no key
Tools:         159 (read-only)
Registry:      io.github.morvs-ai/morvs 0.1.30 (isLatest, published 2026-12-25T13:57:48Z)
Repo:          github.com/morvs-ai/morvs-plugins
Vendor:        morvs.ai (the same site sells a robotics control product)
Filed:         chatmcp/mcpso #10890, 2026-12-28T01:48:36Z
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **morvs** **0.1.0**, titled **MORVS**, declaring the `tools` capability. No instructions string, no session header required. A keyless `POST tools/list` answered **200** with **159** tools.

The tool list is wide rather than deep. Five families sit inside it:

- **SEC and ownership:** `company_profile`, `company_risk_flags`, `company_insider_pulse`, `cluster_buys`, `cluster_sells`, `upcoming_sales_pressure`, `fund_holdings`, `estimate_filing_dates`, `short_interest_squeeze`, `short_volume_most_shorted`.
- **Regulators and enforcers:** `fda_firm_dossier`, `drug_label`, `clinical_trials_recent`, `courts_recent`, `courts_by_party`, `sanctions_check`, `cfpb_by_company`, `nhtsa_by_manufacturer`, `doj_by_company`, `kev_by_vendor`, `epa_facilities`, `fcc_grantee_search`, `bsee_search`.
- **Money and influence:** `lobbying_by_client`, `lobbying_by_issue`, `foreign_agents_summary`, `super_pac_donors_donor`, `pay_to_play_contractor`, `media_money_summary`, `arms_sales_summary`, `ukraine_money_totals`, `forfeiture_agency`, `judgment_fund_payments`.
- **The unusual tail:** `what_your_pension_owns`, `bought_by_your_police`, `who_gets_your_data_lookup`, `data_broker_check`, `plate_reader_decisions`, `breach_notices`, `drone_company_check`, `pfas_system_lookup`, `election_voting_systems`, `migrant_programs_summary`, `agent_access_check_url`.
- **Cross-cutting:** `search` (BM25 across parsed section bodies), `dossier`, `resolve`, `compare_entities`, `entity_timeline`, `entity_relationships`, `common_owner_rollup`, `influence_chain`, `screen_batch`, `debarments_check`, `dataset_freshness`.

## Calls driven

| Call | Arguments | Result |
|---|---|---|
| `search` | `q` Siemens AG, `limit` 3 | `company_matches`: SIEMENS AG, CIK 0000940418, last filing 2026-05-15; results include FDA 510(k) K253690 *LungMaps* and K262011 *MAGNETOM Free.XL*, both Siemens Healthineers AG |
| `company_profile` | `ticker_or_cik` AAPL | CIK 0000320193, SIC 3571 Electronic Computers, exchange Nasdaq, state of incorporation CA, fiscal year end 0926, first filing 2026-05-12, last filing 2026-09-10; recent filings 8-K 2026-11-09, 424B2 2026-11-06, FWP 2026-11-06 |
| `dataset_freshness` | none | `total_datasets` **229**, summary FRESH **183**, AGING **5**, STALE **28**, UNKNOWN **13**; `datasets_with_source_observations` **170** |
| `agent_access_check_url` | `url` https://corpusiq.io | returned a payload whose own `uncertainty` field says the latest cycle ended 2026-10-30T13:18:14Z, **58 days** before the answer and past its 9-day limit |
| `sanctions_check` | (see limits) | schema requires `name`; a call missing it returned `isError` with the expected-arguments line |

## Argument shapes are strict and self-documenting

A wrong argument name is refused with the argument list in the message: `search` asked for `q` and answered `Invalid arguments for search: q must be a non-empty string (got missing) Expected arguments: limit?: integer (default 25), q: string, topic?: string {sec|fda|register|weather|climate}.` The same shape came back for `sanctions_check` (`name: string`). Each tool's JSON Schema carries its own limits; `search` also documents the topic enum.

## Pricing, read on 2026-12-28

| Plan | Price | What it opens |
|---|---|---|
| Public | **$0** forever | Every public register, the API with no key, 159 read-only tools, source named on every result |
| Data API | **$49/mo**, "when it opens" | Own key, up to 5,000 rows a request, screen 1,000 names a batch, bulk CSV and NDJSON, early access |
| Watchlist | **$199/mo**, team **$499/mo** | Seven federal sources for named companies, webhook changes, hash-checked evidence files, 25 companies |
| Full corpus | **$1,500/mo** and up, by agreement | 229 datasets, 70M+ rows, Parquet or SQLite, commercial licence |
| One-off | $499 company check in 48 hours; $99 dossier; $349 sector scorecard; $79 late-filer data pack | Priced ancillary products on the same page |

## Recorded defects and limits

- **Version drift.** The official registry's `isLatest` record is `io.github.morvs-ai/morvs` **0.1.30** (published 2026-12-25T13:57:48Z) while the endpoint reports serverInfo **0.1.0**.
- **One dataset's cycle is 58 days old.** `agent_access_check_url` answered with its own `uncertainty` note that the latest cycle ended **2026-10-30T13:18:14Z**, 58 days before the call and past the 9-day limit it declares. The rest of the freshness board was current: 183 of 229 datasets FRESH.
- **28 STALE and 13 UNKNOWN datasets** on the vendor's own freshness board, read at the call.
- **Sanctions tool argued by name only.** `sanctions_check` takes `name: string`; no list selection, no date filter.
- **Resolves near names to the strongest match.** A query for `Siemens AG` returned `Siemens Energy AG` as the resolved legal name, LEI 5299004MG7BJU2QS6Q75, jurisdiction CH - the tool answers with a resolved entity, so read the resolved name before relying on it.
- **The vendor site sells a robotics product beside the records.** The data surface and the paid monitoring and licensing lanes are the same company.

## FAQ

### Do I need an account or an API key?

No. Keyless `initialize` answered **200** as **morvs 0.1.0** on **2025-06-18** and keyless `tools/list` returned all **159** tools. The pricing page states the Public plan is $0 forever with the API and 159 read-only tools and no key needed.

### What is on the 159-tool list that a filings API does not have?

Four kinds of tool stand out: federal money flows (`ukraine_money_totals`, `arms_sales_summary`, `media_money_summary`, `pay_to_play_contractor`, `judgment_fund_payments`), personal-data and surveillance registers (`plate_reader_decisions`, `who_gets_your_data_lookup`, `data_broker_check`), facility and safety registers (`pfas_system_lookup`, `bsee_search`, `chemical_accident_search`), and cross-entity joins (`influence_chain`, `common_owner_rollup`, `entity_relationships`).

### How fresh is the data?

The server publishes its own board: `dataset_freshness` returned **229** datasets, **183** FRESH, **5** AGING, **28** STALE, **13** UNKNOWN, with **170** carrying source observations. One tool's payload volunteered that its cycle ended 2026-10-30, so freshness is per dataset and belongs in the answer.

### How does this compare with the other public-records guides here?

[ARC Public Record MCP](/hermes/mcp/servers/external/arc-public-record-mcp) and [CourtListener MCP](/hermes/mcp/servers/external/courtlistener-mcp) read narrower slices. MORVS puts 229 datasets behind one search with BM25 ranking and a source URL per row, and its distinct value is the cross-topic join: `dossier` and `entity_timeline` answer about one entity across SEC, FDA, contracts and Federal Register mentions in one call.

## Related guides

- [ARC Public Record MCP - 24 Keyless Governance Tools](/hermes/mcp/servers/external/arc-public-record-mcp)
- [CourtListener MCP - US Legal Research for Agents](/hermes/mcp/servers/external/courtlistener-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
