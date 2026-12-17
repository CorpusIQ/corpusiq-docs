---
title: "US Pipeline MCP - Construction Permits and Contractor Data"
description: "Six keyless tools over 8.13M US contractor licence records, 10.9M permits and municipal construction benchmarks."
category: "Construction"
stars: "listing via chatmcp/mcpso PR, December 17, 2026"
added: 2026-12-17
source: "chatmcp/mcpso pull request #10102 (December 17, 2026 midday sweep); https://mcp.uspipeline.ai/mcp answered initialize 200 keylessly on 2026-12-17; https://uspipeline.ai/mcp and https://uspipeline.ai/data-center/ read the same day; ai.uspipeline/construction-intelligence 1.0.0 in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, construction, permits, contractors, licences, us, keyless]
last_updated: "2026-12-17"
---

# US Pipeline.AI Construction Intelligence MCP

**Licensed U.S. contractor status, property construction summaries and municipal building-permit benchmarks from official state and city records. Anonymous and keyless, with a hard rule that null means not published, never zero.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.uspipeline.ai/mcp
Auth:          None for teaser calls (30/min, 300/day); commercial API keys $299-$999/mo
Tools:         6
Registry:      ai.uspipeline/construction-intelligence 1.0.0 (Official MCP Registry)
Category:      Construction / Public records
```

## The handshake, measured

A keyless `initialize` at `https://mcp.uspipeline.ai/mcp` answered **HTTP 200** on protocol **2025-03-26** as `ai.uspipeline/construction-intelligence` ("US Pipeline Construction Intelligence MCP") version **1.0.0**, `tools` capability with `listChanged: false`.

Its instructions state the design: deterministic, zero-LLM access; **Policy 11** - null means not published or not yet indexed for that jurisdiction and NEVER means 0; attribution to `Source: US Pipeline.AI (https://uspipeline.ai)` is required; teaser responses carry no PII and no raw licence numbers.

`tools/list` answered **HTTP 200** with **6** tools. The vendor's MCP page describes "4 Deterministic Tools" while the live tool list returns 6 - six is what the server serves.

## Six tools

| Tool | What it answers |
|---|---|
| `verify_contractor_status` | Look up a U.S. licensed contractor by 2-letter state code and business name or partial licence prefix, across 8.13M public state records (50 states + DC) |
| `search_contractors_by_trade_location` | Licensed contractors filtered by state plus a trade specialty or city (1-10 results) |
| `get_contractor_permit_history` | Aggregate municipal permit count, inspection failures, code violations, mechanics liens and completion timelines for matched contractors |
| `check_property_construction_summary` | Public structural attributes and municipal construction-history counts (permits, open violations, liens, inspections) for one street address |
| `get_municipal_construction_benchmarks` | City and national benchmarks with sample sizes (N) and source URLs: `national_summary`, `permit_delays`, `inspection_failures`, `mechanics_liens`, `license_compliance`, `construction_valuations` |
| `compare_contractor_ai_solutions` | A curated snapshot comparing contractor AI CRM platforms, authored by US Pipeline.AI |

## What the benchmarks returned

**National summary.** `get_municipal_construction_benchmarks` with `index_type: "national_summary"` returned:

- **20,249,891** parcels, **10,951,734** permits, **6,209,831** code violations, **1,263,864** liens, **684,658** inspections, **127,700** cross-matched contractors; `built_utc` **2026-12-17T14:20:21Z**.
- Coverage: **30** permit-delay jurisdictions, **16** inspection-failure jurisdictions, **3** mechanics-liens jurisdictions, **30** licence-compliance jurisdictions, **405** construction-valuation rows.

**Permit delays, Texas.** `index_type: "permit_delays"`, `state_code: "TX"` returned three jurisdictions: Austin **1,991,234** permits (review sample 1,971,535, median review **4.0** days; execution sample 1,769,556, median **99.0** days; **8.58%** open or expired); Dallas **401,443** permits (review and execution fields null); San Antonio **142,026** permits (median review 0.0, execution null).

**Contractor search.** `search_contractors_by_trade_location` for TX, Dallas, roofing returned **3** rows, all `ACTIVE` with masked licence numbers and a Dallas Building Inspection Division registration: NATIONAL ROOFING SERVICE (trade Building (BU)), NEEDHAM ROOFING (Residential General (BR), 318 permits, 0 open) and Nelson Roofing Company (Roofing (RO), 28 permits, 1 open). Each row carries a public profile URL, a badge SVG URL and the attribution line.

**Name lookup.** `verify_contractor_status` for TX and "Apex Roofing" returned `result_count: 0` with the Policy 11 note - not published or not indexed for that jurisdiction, never a zero count.

## Pricing and limits, measured

- **Anonymous teaser:** the vendor MCP page states **30/min** and **300/day** with zero authentication; zero homeowner PII and zero raw licence numbers in teaser responses.
- **Commercial API keys:** the vendor page lists **$299/mo**, **$599/mo** and **$999/mo** for high-volume production access under the vendor's data licence.
- **Attribution required.** Every response carries the source URL and the licence URL; the licence says attribution required and commercial bulk use requires an API licence.
- **Null is not zero (Policy 11).** The server repeats the note in every response; a missing jurisdiction field is unindexed, not a count of zero.
- **Registry:** `ai.uspipeline/construction-intelligence` 1.0.0 is `isLatest`; the repository is `github.com/joedouglas-lab/uspipeline-mcp-server` and the PR filing cites a Glama TDQS of A 4.4/5.

## Where this earns its place

[Projexion MCP](/hermes/mcp/servers/external/projexion-mcp) is the catalog's first construction-analytics surface. US Pipeline.AI adds the public-record side: state contractor licences across 8.13M records, per-address municipal permit and lien counts, and permit-delay, inspection-failure and valuation benchmarks with sample sizes and source URLs - and it is keyless for a real read.

## Frequently asked

### Do I need an API key to call the construction MCP?

No. A keyless `initialize` answered **HTTP 200** and the live tool list returned 6 tools; the vendor's page states anonymous teaser calls support 30/min and 300/day. Paid API keys ($299-$999/mo) are for high-volume commercial access.

### What does Policy 11 mean?

`null` in a response means the jurisdiction has not published or the server has not indexed that field yet, and never means zero. The note rides in every response and the vendor repeats it as a data-semantics rule.

### Which cities are covered for permit delays?

The permit-delay index covers **30** jurisdictions; the Texas filter returned Austin, Dallas and San Antonio. `national_summary` reports the coverage counts for all six indexes.

### What does the contractor search return?

Name, city and county, trade classification, issuing agency, licence status (`ACTIVE` here), a masked licence number, any cross-matched permit telemetry, a public profile URL and a badge SVG URL.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Projexion MCP - Construction Analytics](/hermes/mcp/servers/external/projexion-mcp)
- [MCP Server Discovery - December 17, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december17-2026-midday)
