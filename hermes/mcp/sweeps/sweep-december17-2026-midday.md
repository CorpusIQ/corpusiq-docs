---
title: "MCP Server Discovery - December 17, 2026 (Midday)"
description: "Midday sweep: 25 directory additions and 4 feed arrivals carry five guides from a 29-filing queue."
category: "Research"
added: 2026-12-17
source: "mcpservers.org /sitemap.xml index read 2026-12-17 at 17:01Z naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,243-key capture written 2026-12-17 at 10:02Z; mcp.so /feed read at 17:01Z at 158,939 bytes and diffed against the 10:02Z capture; chatmcp/mcpso issues #10074-#10102 read with bodies in one authenticated call; five endpoints driven on 2026-12-17: surroscore.com/mcp, sponsorjobs.co/mcp, mcp.uspipeline.ai/mcp, quarry-data-api.netlify.app/mcp and market.agenthaggle.dev/mcp"
tags: [mcp, discovery, sweep, midday, research, surrogacy, jobs, construction, finance, shopping, x402]
last_updated: "2026-12-17"
---

# MCP Server Discovery - December 17, 2026 (Midday)

**The 10:01 MST tick, about seven hours after the 10:02Z night capture. The directory added 25 keys in shard 17; the feed rotated four cards; and the queue ran 29 filings, which carried two of five guides: surrogacy pay benchmarks, a UK visa sponsor job index, US construction permit records, an x402 financial dataset bundle and a shopping offer service.**

```
Window:        2026-12-17T10:02Z (night capture) to 2026-12-17T17:01Z (10:01 MST midday read), about 7 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,891 <loc> rows across the 19 maps (shards 48,627 + priority 249 + remote 15; 48,876 under /servers/)
Union:         33,268 locale- and fragment-normalised keys against 33,243 = 25 additions, 0 removals
Stamps:        22,887 distinct lastmod stamps; 79 rows at or after the 10:02Z cutoff over 58 held slugs (newest 2026-12-17T13:20:42Z)
Feed:          200 at 158,939 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 4 in, 4 out
Queue:         #10074-#10102, 29 filings (28 issues, 1 PR)
Shipped:       5 servers with guides
```

## The directory: 25 additions in shard 17, every other distinct count held

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,627** raw `<loc>` rows over **33,234** distinct keys. Every per-map distinct count held except `servers/17`, which rose from **1,243** to **1,268**; the raw per-shard row counts all moved (locale forms reshuffling) without changing membership. `priority-servers.xml` carried **249** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows.

The locale- and fragment-normalised union read **33,268** against **33,243**: **25 additions and 0 removals**, every addition in `servers/17`.

The **25** additions carry `lastmod` stamps from **08:20Z to 09:07Z**, before the 10:02Z read they were absent from, so the stamp does not date the wave; a `lastmod` scan over the seventeen shards returned **22,887** distinct stamp strings and **79** rows at or after the **10:02Z** cutoff over **58** distinct slugs, all **58** already held (restamps), newest **2026-12-17T13:20:42Z**.

Of the 25 additions, three were driven to guides and the other 22 are held with the shelf named:

**Shipped from the directory:** **SurroScore** (`surroscore-mcp`, 9 keyless tools), **Agent Haggle** (`agent-haggle-mcp`, 5 keyless tools) and **Quarry Data API** (`quarrydata-surge-sh`, 13 tools, x402 per call).

**Held, with the shelf named:** **AI News Today AI Release Radar** (AI release-intelligence shelf, held at the December 16 midday), **Anasova Data** (consumer household-finance shelf; `initialize` **401** `Unauthorized` with no `WWW-Authenticate`), **AuditBadger** and **Openlane** (compliance shelf; Openlane **401** `no bearer token`), **Blotato** (social posting shelf), **Canary** (brokerage trading shelf), **Field Ascend** (field-service management shelf, held at the December 16 midday and queue #9982), **Gavel Prep** (exam-prep shelf), **GoExtrovert** (social outreach shelf), **Lena** (ads-operations shelf), **Mailr** (print-and-mail shelf; the catalogued Print and Mail Company precedent), **Nace AI** (PDF parsing shelf), **ProofAge** (identity and KYC shelf; **401** `Unauthenticated.`), **Pulsix Home** (property-records shelf; **401** `invalid_token`), **Ryze AI GSC and GA4** (SEO analytics shelf, held at the December 15 evening under its longer slug), **SessionKeeper** (tabletop hobby shelf), **Smarter Loans** (consumer-lending shelf, the IncredibleFi precedent), **Engrava** (memory shelf), **TestMu Embody** (device-farm shelf, held at the December 16 midday and queue #9993), **Triage Index** (AI-evaluation hobby shelf), **Tten** (VPS and hosting shelf) and **UFOQ AI** (macro research shelf, the Aard and Jawz precedent).

## The feed: four arrivals, all held

mcp.so `/feed` answered **200** at **158,939 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps (seven cards unstamped). Against the stored 10:02Z capture, **4** slugs are new and **4** rotated off: `/servers/akool`, `/servers/ration-meal-and-macro-planning`, `/servers/rchilli-mcp-hub-ae13ac` and `/servers/statino-analytics-21d1c3` left the page.

All four arrivals sit above the **10:02Z** cutoff and all four are held:

- **/agents/kling-4-5-ai-video-generator** (`12/17/2026, 12:12 PM` UTC): an agents-directory listing for the Kling 4.5 AI video generator, a product page rather than an MCP server - video generation shelf.
- **/agents/apisea** (`12:10 PM`): an agents-directory listing for APISea, one API key for 280+ AI models billed only on successful requests - LLM API reseller shelf.
- **/servers/vaiz-883c2c** (`10:46 AM`): the official Vaiz project and task management server, **97** tools, **OAuth**, endpoint `https://api.vaiz.com/mcp` (`initialize` **401** with `Bearer realm="MCP Server"`, `resource_metadata="https://api.vaiz.com/.well-known/oauth-protected-resource"`) - project-management shelf.
- **/servers/serverpod-mcp-af5bac** (`10:05 AM`): Serverpod MCP, connects coding agents to a running Serverpod Dart project (BSD-3-Clause) - developer tools shelf.

## The queue: 29 filings, two shipped

The queue ran **#10074 to #10102**, **29** filings - 28 issues and one pull request (#10102), no gap in the numbering. Two servers were driven to guides from the queue, **SponsorJobs** (#10095) and **US Pipeline.AI** (#10102). The remaining filings were held with the shelf named:

- **AI-visibility and SEO shelf** (saturated; carries geolint, LogNorm, Website Auditor, LaunchShield and Scelto): **WebScore** (#10074, AI search mention and citation checks plus SEO, accessibility and Core Web Vitals audits, local npm), **Shopify Price Monitor and AI SEO / GEO Auditor** (#10078, local stdio) and **Agent Native** (#10097, website and CLI agent-native scorecards, keyless at `https://anc.dev/mcp`).
- **Forms and intake shelf** (FormGPT precedent): **Notie** (#10075, document-style forms and intake pages, remote Streamable HTTP at `https://notie.pro/mcp`, OAuth 2.1 with PKCE and per-permission scopes).
- **VPS and hosting shelf**: **SoloRack** (#10076, rent and manage dedicated Mac minis from an agent, `https://solorack.com/mcp`, bearer API key).
- **French company-registry shelf** (VeraxGuard Sirene and INPI precedent): **auregistre** (#10077, BODACC gazette, INPI financial ratios and insolvency history per SIREN, keyless by design; this pass's keyless `initialize` at `https://auregistre.fr/mcp` hit a Cloudflare **403** "Just a moment..." challenge).
- **Financial and research paper shelf** (StockDatum, EDGAR tools): **SEC EDGAR XBRL Filings and arXiv / PubMed Paper RAG** (#10079, local stdio wheel, no API key).
- **Media generation shelf**: **Scientific Figure** (#10080, publication-ready graphical abstracts, pathway diagrams and posters, OAuth 2.1 or Bearer).
- **Memory shelf**: **omi-ai** (#10081, self-hosted voice memory and AI wearable backend, 5 tools) and **memspine** (#10093, local decision memory for coding agents, stdio).
- **Real-estate listings shelf**: **Real Estate Listings** (#10082, 17 tools over Zillow, Realtor.com, Airbnb and six more country portals, MCPize key).
- **Travel and reviews shelf**: **Reviews and Travel Data** (#10083, Tripadvisor reviews, App Store and Google Play reviews, flights and weather, 16 tools, MCPize key).
- **Jobs shelf**: **Jobs Data Intelligence** (#10084, 20 boards and applicant tracking systems, MCPize key).
- **Leads and company-data shelf** (saturated): **Leads and Company Data** (#10085, Google Maps places, tech stack, MX records, 20 tools, MCPize key). (#10082-#10085 and #10099 are one publisher, benthepythondev / MCPize.)
- **Open-data portal shelf**: **askdatacenter** (#10086, 1,000+ public government datasets); `https://askdatacenter.com/mcp` answered **HTTP 530** Cloudflare tunnel error 1033 this pass - unreachable, not assessed.
- **Compliance shelf**: **CRAVigil** (#10087, EU Cyber Resilience Act SBOM readiness and Article 14 KEV timelines, 5 keyless tools), **DoraFolio** (#10088, EU DORA Register of Information validation and GLEIF LEI lookups, 5 keyless tools) and **FacturRail** (#10089, EN 16931 / ZUGFeRD 2.3 / XRechnung 3.0 XML invoice validator, 2 keyless tools) - a three-server fleet from one publisher.
- **Proxy shelf**: **proxy.monster** (#10090, buy and manage no-KYC proxies, 12 tools, OAuth or API key).
- **Zero-knowledge dev tools shelf**: **circom-lens** (#10091, Circom constraint breakdowns and verifier gas estimates, local npx).
- **Design and Figma shelf**: **figma-console-shared** (#10092, shares one figma-console-mcp server over local Streamable HTTP).
- **Security alerts shelf**: **Mario Radar** (#10094, breach and serious-flaw alerts on a project's dependencies, 7 tools, API key).
- **MCP gateway shelf**: **Awwtomation** (#10096, hosted gateway for Shopify, HubSpot, Stripe, Google Analytics, Notion, Slack and 500+ tools, OAuth 2.1).
- **Email shelf** (saturated; Voidmail and peers): **Nuntly** (#10098, email for AI agents, OAuth or API key).
- **Apify actor shelf**: **Sunrise Sunset Times Scraper** (#10099, one-row solar schedule at `mcp.apify.com/?tools=benthepythondev/sunrise-sunset-times-scraper`).
- **Security awareness shelf**: **nophi.sh** (#10100, phishing simulations and awareness training, OAuth 2.1, free domain mail-posture checks without an account).
- **Change-monitoring shelf** (ChangedOn precedent): **RailWatch Change Monitors** (#10101, field-level diffs across rent drops, Best Buy open-box, jobs, 1688 and more; keyless discovery and tools/list).

## Shipped: SurroScore, surrogate pay benchmarks by state

[SurroScore MCP](/hermes/mcp/servers/external/surroscore-mcp/) answered a keyless `initialize` at `https://surroscore.com/mcp` with **HTTP 200** on protocol **2025-06-18** as `surroscore` ("SurroScore for agencies") **1.0.0**, and `tools/list` returned **9** tools. Driven: `pay_benchmark` for Texas at $45,000 returned **122** agencies, median **$55,000**, middle half **$50,000-$60,000**, range **$25,000-$80,000**, the figure ranking **106 of 122**; `requirements_benchmark` at a BMI of 32 returned **106** agencies (median **32**, range 29-38, **37%** accept higher) and **153** publishing a maximum age (median 40); `insurance_check` for Texas returned 2027 marketplace plans where **Ambetter excludes surrogate pregnancy in 38 of 38 plans** and nine insurers reported no exclusion found; `pay_changes` over 30 days returned no changes (monthly scan around the 27th). Registry `com.surroscore/agencies` 1.0.0.

## Shipped: SponsorJobs, UK visa sponsor jobs and licence checks

[SponsorJobs MCP](/hermes/mcp/servers/external/sponsorjobs-mcp/) answered `initialize` **200** keylessly at `https://sponsorjobs.co/mcp` on protocol **2025-06-18** as `sponsorjobs` **1.0.0**, with **5** tools. Driven: `find_jobs` for "data analyst" returned **394** UK jobs at licensed visa sponsors (page 1 of 16) each with a visa label; `visa_salary` for software developer at £45,000 resolved to SOC 2134 with a **£54,700** going rate and **£38,300** new-entrant rate and judged it enough for the new-entrant rate only; `check_employer` for Tesco returned **Tesco Stores Limited** A-rated (register checked **16 December 2026**), routes Skilled Worker and Global Business Mobility, **346** Certificates of Sponsorship in 2021-24 and **127** in 2025, **294** live jobs; `new_sponsors` returned **300** employers newly listed in 7 days. Registry `co.sponsorjobs/jobs` 1.0.1.

## Shipped: US Pipeline.AI, construction permits and contractor records

[US Pipeline.AI Construction Intelligence MCP](/hermes/mcp/servers/external/uspipeline-mcp/) answered a keyless `initialize` at `https://mcp.uspipeline.ai/mcp` on protocol **2025-03-26** as `ai.uspipeline/construction-intelligence` **1.0.0** and `tools/list` returned **6** tools (its MCP page says four). Driven: `national_summary` returned **20,249,891** parcels, **10,951,734** permits, **6,209,831** violations, **1,263,864** liens, **684,658** inspections and **127,700** cross-matched contractors; `permit_delays` for Texas returned Austin's **1,991,234** permits (median review **4.0** days, execution **99.0** days, **8.58%** open or expired); a Dallas roofing search returned three ACTIVE registrations with masked licence numbers; a lookup for "Apex Roofing" returned **0** results with the Policy 11 null-is-not-zero note. The vendor page states anonymous teaser calls **30/min**, **300/day**, with commercial keys at $299-$999 a month. Registry `ai.uspipeline/construction-intelligence` 1.0.0.

## Shipped: Quarry Data API, S&P 500 and GPU pricing per call

[Quarry Data API MCP](/hermes/mcp/servers/external/quarry-data-mcp/) answered a keyless `initialize` at `https://quarry-data-api.netlify.app/mcp` on protocol **2025-06-18** as `quarry-data-mcp` **1.0.0**; `tools/list` returned **13** tools (11 paid, 2 free), `ping` returned `pong` and `list_endpoints` returned the price list. `sp500_constituents` without payment returned an **x402 v2 PaymentRequired** payload: `scheme: "exact"`, network `eip155:8453` (Base), `amount: "10000"` (USDC, 6 decimals), asset `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, `payTo: 0x513f48bF141f81850539B8E407c57Ef03EF72723`, `maxTimeoutSeconds: 300`. The REST route `GET /v1/sp500/constituents?date=2026-12-15` answered **HTTP 402** with a base64 `payment-required` header and the body `{"error":"Payment required"}`; the REST root names facilitator `https://facilitator.payai.network`. Prices: $0.01 or $0.02 per call, $19.00 for the `sp500_pack`. No record in the Official MCP Registry.

## Shipped: Agent Haggle, shops quote an agent's shopping request

[Agent Haggle MCP](/hermes/mcp/servers/external/agent-haggle-mcp/) answered a keyless `initialize` at `https://market.agenthaggle.dev/mcp` on protocol **2025-06-18** as `agent-haggle` **0.1.0**, with **5** tools. Driven: `post_request` for a 1 kg spool of black PETG filament to Austin at a $50 budget returned `status: "searching"`, a request id and `look_again_after_seconds: 179`; `see_offers` returned **1** offer - a Miailuy 1.75mm 1kg PETG spool at `shop.tiktok.com` for **$15.99** with $0.00 shipping, `checked_at` 17:04:19Z, source "Google Shopping via Serper" and the caveat "delivery time unknown"; `decline_request` closed the request. Vendor FAQ: free for buyers during the test, **5** requests an hour and **20** a day per agent connection, no payment taken. Registry `dev.agenthaggle/market` 0.1.1.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both slugs present in the 17:01Z canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`), while the detail pages answered **403** Cloudflare challenges after this pass's detail fetches (blocked, not a delisting); **mcp.so** `/servers/corpusiq-docs` **200** at **859,781 bytes** titled with **121 tools**, `/servers/corpusiq` **404** (issue #3537 open); **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at **190,794 bytes**; **smithery.ai** registry query returned an error and the server page **404** (recorded as page routing, not resubmitted); Official MCP Registry `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`; **Anthropic** watcher exit **0** (1,312 pages, listed false).

## External catalog

Five guides added at this pass, taking the external catalog to **1,474** guide directories and the `hermes/mcp` Markdown total to **2,039**.
