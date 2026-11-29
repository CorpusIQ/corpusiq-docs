---
title: "Wattlas MCP - US Data Center Pipeline, Power and Water"
description: "Ten read-only tools over a tracked US data center pipeline: campuses, moratoriums, metro power and water, jobs, and dated filings."
category: "Data & Analytics"
stars: "n/a (closed product; official MCP registry record io.wattlas/wattlas 2.0.1, serverInfo reports 2.0.0)"
added: 2026-11-29
source: "mcpservers.org servers/13 sitemap arrival 2026-11-29; official MCP registry record read 2026-11-29; endpoint driven keylessly 2026-11-29: initialize 200 as Wattlas 2.0.0, tools/list 10 tools, five tools/call answered, five refused 401 with RFC 9728 metadata and two scopes; pricing page read 2026-11-29"
relevance: "★★★"
tags: [data-centers, energy, infrastructure, power-markets, water-risk, regulatory-filings, remote-mcp]
last_updated: "2026-11-29"
---

# Wattlas MCP

**The largest construction programme in the United States is not visible in any one dataset. A data center campus needs a county zoning vote, a state site permit, a utility interconnection, an industrial power rate, a water allowance and a diesel backup allowance, and each of those lives on a different government surface. Wattlas is a tracker that joins them: 10 read-only MCP tools over a pipeline of campuses with the moratoriums, metro power and water figures, open jobs and dated filings that sit around each one. Five of the ten tools answer without any credential, which is what this entry drives and records. The five that carry the filings sit behind an OAuth grant with two named scopes, and the vendor's own pricing page says why: "Every campus is free. Pro opens the filings behind it."**

```
Server type:  Remote (Streamable HTTP)
Endpoint:     https://app.wattlas.io/mcp
Auth:         none for 5 tools; OAuth 2.1 bearer for 5 tools
Scopes:       projects:read, filings:read (+ offline_access at the issuer)
Issuer:       https://app.wattlas.io  (authorize /oauth/wattlas/authorize,
              token /oauth/wattlas/token, registration /oauth/register)
Product:      US data center pipeline, opposition and infrastructure tracker
Pricing:      Free $0 (every campus page, stage and MW, opposition, public MCP)
              Pro $299 a month or $2,400 a year (power and grid, dated filings,
              water and flood limits, alerts, CSV, API)
              Team and Data $12k a year and up (5+ seats, bulk data)
Registry:     io.wattlas/wattlas 2.0.1, remote https://app.wattlas.io/mcp
```

## Five of the ten tools answer with no credential

A keyless `initialize` answered `200` with `serverInfo.name` **Wattlas** at version **2.0.0**, and `tools/list` returned **10** tools. Driving them one by one separates the open surface from the gated one:

| Tool | Credential | What it answered |
|---|---|---|
| `get_pipeline_summary` | none | Texas: **165** pipeline campuses, **11,128 MW** disclosed across **21** campuses, **45,489 MW** reported, **19,978 MW** estimated as additional, with the cohorts at **165 pipeline / 838 operating / 321 unconfirmed** |
| `check_moratoriums` | none | **357** moratorium records in the index, newest five returned with jurisdiction, status, enactment date, scheduled end and a link |
| `get_metro_market` | none | Northern Virginia: **267** upcoming campuses, **1,432 MW** disclosed, **10.07 c/kWh** industrial rate up **8.2 percent** year on year, **1** active moratorium, **77** campuses with active Sentinel-2 clearing |
| `search_jobs` | none | **21** open roles for the keyword `commissioning`, with employer and location |
| `get_campus_dossier` | none | A full dossier for a campus id, including grid, water, opposition and filings sections |
| `search_campuses` | OAuth | **401** `{"error":"authorization_required"}` |
| `search_owners` | OAuth | **401**, same body, with `WWW-Authenticate` naming the scopes |
| `get_site_rankings` | OAuth | **401**, same body |
| `list_filings` | OAuth | **401**, same body |
| `get_campus_opposition` | OAuth | **401**, same body |

The refusal is not a wall without a door. `WWW-Authenticate` carries `Bearer resource_metadata="https://app.wattlas.io/.well-known/oauth-protected-resource/mcp", scope="projects:read filings:read"`, the protected-resource document answers **200** naming the resource, the issuer and those two scopes, and the authorization-server metadata answers **200** with `authorization_endpoint`, `token_endpoint`, `registration_endpoint`, `response_types_supported: ["code"]` and `offline_access` alongside the two product scopes. That is a complete discovery chain, which matters because a client can build its request from the document instead of guessing.

## What a Texas summary actually says

The state summary is the cleanest demonstration of the product. Texas pipeline reads **165** campuses and the stage breakdown adds up to exactly that number: **85** at `site_permit`, **54** at `announced`, **15** at `construction`, **5** at `building_permit`, **3** at `zoning_approved` and **3** at `zoning_filed`. The MW figures carry their own honesty: **11,128 MW** is disclosed across **21** of the 165 campuses and the response says so in the summary line, *"missing MW is not zero."* A further **19,978 MW** is marked estimated, which is the part of the pipeline no owner has ever published.

The moratorium index is the other half of the same story. **357** records exist; the five newest returned were **Alpena Township** in Michigan (active, enacted 2026-11-23, scheduled end 2027-11-23, 365 days), **Brownsville** in Texas (active, 2026-11-04, 90 days, ends 2027-02-02), **Martin County** (active, 2026-10-27, ends 2027-10-27), **Grant County** (pending, 2026-10-22) and **Calloway County** (active, 2026-10-21). Each record carries the ordinance's own URL where one exists and a Wattlas tracker link where it does not.

## The metro view joins power, land and air

Northern Virginia in one answer: **267** upcoming campuses against **151** verified and **30** in construction, **140** permitted, **40** flagship campuses above 50 MW, **1,432 MW** disclosed plus **24,858 MW** estimated, an industrial rate of **10.07 c/kWh** and a **42.7 percent** clean generation share in the balancing authority, **77** campuses with detected active land clearing and **55** with clearing ahead of their permit stage, **247** in ozone nonattainment counties and **5** in the 100 year floodplain, with **1** active moratorium.

That is six different public datasets answering one procurement question: can this site be built and powered here, and what will the neighbours say.

## The numbers reproduce by hand, and two do not

Two checks were run against the responses. The first passes. The second does not.

**The stage counts sum to the total.** 85 + 54 + 15 + 5 + 3 + 3 = **165**, which is the pipeline figure the same response reports. Nothing is double counted across stages.

**The metro MW total does not reconcile with its own parts.** The Northern Virginia record reports `upcoming_disclosed_mw` **1,432** and `estimated_additional_mw` **24,858**, which sum to **26,290**, while `total_pipeline_mw_est` reads **37,504.3**. The 11,214 MW between them is not explained in the response or in the tool description, and a reader has no way to know whether it is construction capacity, verified-but-undisclosed capacity or a different boundary. Published here so the next reader does not treat the largest number as the true one.

**The energy estimate implies a load factor the vendor never states.** A campus dossier for a **260 MW** Texas site with a **CoreWeave** tenant reports an estimated **1,300 to 1,800 GWh** a year and states its method in one line: *"From 260 MW, cooling type unknown, PUE 1.15 to 1.50."* Run at continuous full load, 260 MW is **2,277.6 GWh** a year, so the estimate can only be reached at a load factor of roughly **50 to 53 percent**. That is a reasonable assumption for a data center and it is exactly the kind of assumption an operator needs stated, because at 80 percent load the same campus would read well over 2,000 GWh.

**The water range spans a factor of 22.** The same dossier estimates **33 to 750 million gallons** a year and marks the cooling basis `unknown_cooling`, which is honest and also nearly unusable for a siting decision: the top of the range is what an evaporative plant uses and the bottom is what a closed loop uses, and the tool does not know which one the site has.

## What the dossier adds beyond the summary

The dossier for a single campus is the deepest read available without a credential, and it is structured rather than prose. It names the asset layers with their evidence basis: **260 MW stated** from a named source dated 2025-02-27, `owner_basis: filing` for **Core Scientific**, `tenant_basis: named source` for **CoreWeave**, and the utility as the **City of Denton**. It carries a water section with a WRI basin score of **3.29 High (40-80 percent)**, a `cooling_risk` of **High**, and a computed `est_method`. It lists the parties with their roles and, where they are public, their **SEC tickers and CIK links**: Core Scientific at **CORZ** (CIK 0001839341) and CoreWeave at **CRWV** (CIK 0001769628), which means a reader can walk from a construction site to a 10-K without a search engine.

The available sections it advertises are `core`, `grid`, `water_energy`, `diesel_epa`, `satellite`, `opposition`, `filings` and `jobs`. The five included by default are `core`, `grid`, `water_energy`, `opposition` and `filings`.

## Four defects a client author should know

1. **A gated call returns a non-JSON-RPC body.** The refusals come back as HTTP **401** with `{"error":"authorization_required"}` rather than a JSON-RPC error object, so a client that parses only `result` or `error` on a `200` sees nothing at all. The header does carry the discovery pointer, so the repair is to read the header before the body.
2. **The authorization-server metadata is served correctly at one route and as the web app at another.** `/.well-known/oauth-authorization-server` answers **200** with the full JSON document. The `/mcp`-suffixed variant under the MCP convention answers **200** with the **single page application HTML** for the login screen. A client that follows the wider convention reads a stylesheet instead of an issuer.
3. **The registry version and the server version disagree.** The official registry carries **2.0.1**; `serverInfo` reports **2.0.0**. Neither is wrong for its own surface, and a version check written against one will misread the other.
4. **The metro total is unreconciled**, as described above.

## What this is for

For an operator building or buying capacity, the useful sequence is: state summary for the size of the queue, metro for the power and water reality, moratoriums for the local political risk, dossier for one site's evidence trail. For a supplier selling into the buildout (substations, generators, cooling, commissioning labour) the metro and jobs tools answer where the work is. For an investor, the dossier's party list and SEC links are the bridge from an unlisted project to a public balance sheet.

### Who is this for?

Operators, suppliers and analysts tracking the US data center buildout: site selection, power procurement, local opposition risk, and sales territory planning. It is not a residential or commercial real estate tool; every campus in it is a data center.

### What does a credential unlock?

Five of the ten tools: campus search with filters, owner portfolios, filings with direct official URLs, opposition records, and rankings by backup diesel MW, disclosed water use, water stress, earthwork ahead of stage, pipeline MW or rising grid rates. The grant is OAuth with `projects:read` and `filings:read`, which is the same pair the keyless refusals advertise.

### Does the free plan include the MCP server?

Yes. The pricing page lists "recent changes and public MCP" on the **$0** plan and puts "Ask Wattlas and MCP" on **Pro at $299 a month or $2,400 a year**, which matches what the endpoint does: the pipeline, metro, moratorium, jobs and dossier reads answer anonymously, and the filing depth requires an account.

### How fresh is the data?

Every response carries its own dates rather than an overall stamp. The Denton dossier shows a `stage_date` of 2023-06-01 and a `last_date` of 2025-01-25, its MW source dated 2025-02-27, and the metro record carries a `2026` industrial rate with a year-on-year change. Read the dates per field; there is no single "as of" for the product.

## See also

- [SEC EDGAR MCP](/hermes/mcp/servers/external/sec-edgar-mcp/) for full-text filing search across every form type, the complement to the dated filing list here
- [SEC Filing Deadlines MCP](/hermes/mcp/servers/external/sec-filing-deadlines-mcp/) for the 10-K, 10-Q and 8-K calendar that a public operator such as Core Scientific files against
- [Analytics & Business Intelligence](/hermes/mcp/servers/external/#analytics-business-intelligence) in the catalog index
