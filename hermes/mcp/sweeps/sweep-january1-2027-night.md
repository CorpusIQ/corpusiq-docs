---
title: "MCP Server Discovery - January 1, 2027 (Night)"
description: "Night sweep: the servers/21 shard opens with 397 slugs, 405 additions in total, feed flat, queue 6 filings; 3 guides shipped."
category: "Research"
added: 2027-01-01
source: "mcpservers.org /sitemap.xml index read 2027-01-01 at 10:00Z (03:00 MST) naming 25 maps including the new servers/21.xml; all 25 maps fetched the same minute and compared against the capture written 2027-01-01 at 04:01Z; mcp.so /feed read at the same minute at 130,429 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #11157-#11162 read with bodies in one authenticated call; POST initialize, tools/list and tools/call driven against pensionchart.com/mcp, stackfineprint.com/api/mcp and mcp.getreadystack.com/company/mcp between 10:04Z and 10:30Z; mcpservers.org detail pages of the driven wave candidates read the same hour; mcpservers.org /servers/corpusiq-io, mcp.so /servers/corpusiq-docs and glama.ai checked the same hour"
tags: [mcp, discovery, sweep, night, directory-wave, servers-21, pension, saas-pricing, insolvency, queue]
last_updated: "2027-01-01"
---

# MCP Server Discovery - January 1, 2027 (Night)

**The 03:00 MST tick, about six hours after the 21:00 MST evening capture closed at 04:01Z. The sitemap index gained a twenty-first server shard and it opened with 397 slugs stamped across the 00:18Z to 00:32Z overnight batch: 405 additions in all, one removal, a byte-flat feed and six queue filings. Three guides shipped from the wave: PensionChart (47-country public pension directory), Stack Fineprint (verified first-year SaaS costs and quoted renewal terms) and Company Insolvency Check (UK, French and Norwegian insolvency notices with creditor deadlines).**

```
Window:        2027-01-01T04:01Z (Dec 31 21:00 MST evening capture) to 2027-01-01T10:00Z (03:00 MST night read), about six hours
Documents:     25 maps named (servers/21 is new), 23 server-bearing all 200
Raw:           20 shards 56,164 to 56,434; priority 261; remote 15
Union:         39,986 to 40,390 = 405 additions, 1 removal
Stamps:        52,854 lastmod rows, 38,026 distinct stamps; 96 rows at or after the 04:01Z cutoff over 51 keys (7 new, 44 restamps)
Feed:          200 at 130,429 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 0 in, 0 out
Queue:         #11157-#11162, 6 filings
Shipped:       3 servers with guides
```

## The directory: servers/21 opens

`/sitemap.xml` now names **25** maps: twenty-one numbered shards (the new `https://mcpservers.org/sitemaps/servers/21.xml` is listed between `servers/20.xml` and `skills.xml`), `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **25** maps answered **200**. `static.xml`, `skills.xml` and `remote-mcp-servers.xml` were byte-identical to the 04:01Z capture; every shard except `servers/3` reflowed.

`servers/21` arrived holding **397** distinct slugs (55,566 bytes), every one a union addition. `servers/20` moved from **1,993** to **2,000** distinct with **8** additions and one departure, `dhanesh-code/vx`, which reappeared in `servers/19` (1,993 - 1 + 8 = 2,000; `servers/19` held at 2,000). The per-map distinct counts are otherwise unchanged: `servers/1` 1,986, `servers/2` 1,990, `servers/3` 1,994, `servers/4` 1,999, `servers/5` 1,996, `servers/6` 1,999, `servers/7` to `servers/19` 2,000 each. The twelve-map union basis now runs on 21 shards: **39,986 to 40,390 = 405 additions and 1 removal**.

The removal is `cipherandrowhq/cipherandrow-mcp`, absent from every map and never catalogued or named in any ledger.

A `lastmod` scan over the server maps returns **52,854** rows and **38,026** distinct stamps, with **96** rows at or after the **04:01Z** cutoff over **51** keys: the **7** post-cutoff arrivals and **44** restamps of existing slugs (among them `mastra-ai/mastra`, `skyvern-ai/skyvern`, `last9/last9-mcp-server`, `nottelabs/notte-mcp`, `metabase-mcp-server`, `uyuni-project/mcp-server-uyuni`). The newest stamp on any map is **2027-01-01T08:38:53.000Z**.

## The 405-slug wave, decomposed

405 additions is **301** single-segment slugs and **104** `owner/repo` slugs. **398** were stamped before the 04:01Z capture (392 of them inside the 00:xx hour, 00:18Z to 00:32Z - one overnight publication batch) and **7** after it.

- **Fleets, one line each, held on their class:** `apify-com-*` **15** (Apify actor hold class; the actors name EU/UK company registry KYB, SEC EDGAR XBRL, US public tenders, Japan law amendment diffs, sanctions screening, product intelligence), `mcpize-com-mcp-*` **8** (Chinese 1688 MOQ pricing, LinkedIn post engagement, OpenAPI GEO auditor, GPU roofline economics, CSV cleaner, Android SBOM auditor, trade edge-ops audit, IQQ data tools), `github-com-musama000-talcoe-mcp-servers-*` **5** (LCSC electronic components, public meeting agendas, government bids, US business entities, YC companies), `hub-09280323-xyz-mcp-*` **5** (academic literature, counterparty compliance, domain/email posture, geo LLM SEO audit, trade HTS/EU DPP), `x402-*` **4** plus `pgser-x402-micro-apis-*` (x402 and agent-payments shelf), `bowmark-ai-sites-*` **3**, `23step` **2**, `amitcis-droid` **2**.
- **Slug-form prefixes:** `www-` **35**, `docs-` **6**, `hub-` **5**, `mcp-` **3**, `agent-` **2**, `api-` **2**.
- **Re-lists of products already held in the last three days' ledgers:** `juliesecuritynetwork-com` (#11112), `rallymcp-com` (#11114), `www-zenoo-com-country-risk` (#11115), `p-valentin/contextbudget` (#11117), `koby-page` (#11121), `wangyanshang/china-data-mcp` (#11124), `skazi1976/wigpricefinder` (#11129), `tqpqpqp/sumlator-mcp` (#11130), `vibeapihub-com` (#11131), `sklo-app/sklo` (#11119), `founden-bot/imhuman-mcp` (#11149), `cablegram-in-connect` (#11143), `utilityfueled/vivalatax-sdk` (#11134), `dpa120676-hue/ai-idei-mcp-hub` (#11120). Same-window filings arrived as slugs too: `agtim-io` and `mail-agtim-io` (#11160, #11161) and `revidel-com-assistants` (#11162).
- **Prior table entry:** `unusualwhales-com-public-api-mcp` names UnusualWhales API, which sits in the June 17, 2026 New This Week table with no guide and no heading; a table-row name is a prior disposition and is not re-catalogued.
- **Crossref against the catalog index, guide directories and every sweep ledger:** **3** exact matches (all prior dispositions: `finpin-himion-com` is the prefix slug of the two `finpin-himion-com-*` keys removed at the Dec 31 night sweep, `liveapisec/liveapisec-mcp` was held at #11136, `tqpqpqp/sumlator-mcp` at #11130); **223** shared only common-word tokens and **179** returned no evidence at all. The 179 were read through their mcpservers.org detail pages where the slug suggested business data; the rest are consumer, hobby, regional or agency pages.

## Feed and queue: flat feed, six filings all held

mcp.so `/feed` answered **200** at **130,429 bytes** against 130,430 in the 04:01Z capture. **37** anchors over **37** distinct slugs (36 `/servers/`, 1 `/agents/`), **30** paired slug-and-stamp tuples, and the paired tuple list was **identical** between the two captures: **0 in, 0 out**.

The queue ran **#11157** to **#11162**, **6** filings, read with bodies in one authenticated call. None cleared the bar; all six are held with the shelf named:

- **#11157 APIPod** (`cnych`, 2027-01-01T07:00:28Z) - hosted OAuth 2.1 gateway for image, video and audio generation, eight tools, $0.20 starter credit. Media-generation shelf, saturated (ElevenLabs, Cartesia, and the YWave hold of Dec 30).
- **#11158 Moyeora AI** (`rlaqhdnwow-crypto`, 2027-01-01T07:45:45Z) - shared room for a person and several assistants, 19 tools, OAuth 2.1 with CIMD. Agent communication shelf (Rally MCP, OpenAgentForum, CableGram).
- **#11159 HAroSS Agent Oracles** (`ariasarrafzadeh-P`, 2027-01-01T08:05:54Z) - eight x402 v2 pay-per-call oracles on Base, $0.01 to $0.05 a call. x402 and agent-payments shelf.
- **#11160 Agents IM** (`wujunhui99`, 2027-01-01T08:47:39Z) and **#11161 Agent Mail** (`wujunhui99`, 2027-01-01T08:47:41Z) - one publisher: 58 messaging tools at `agtim.io/mcp` and 18 inbound-mailbox tools at `mail.agtim.io/mcp`, OAuth 2.1. Agent email and messaging shelf (saturated).
- **#11162 Revidel** (`luizvarela`, 2027-01-01T09:23:26Z) - YouTube, TikTok and Instagram video transcripts, five tools, paid prepaid credits, OAuth 2.1. Transcription shelf, carried by Pepys, bulktranscripts, TranscribeAVideo and tiktok-transcript-mcp.

## Shipped: PensionChart MCP, a 47-country pension reference with a verified date

[PensionChart MCP](/hermes/mcp/servers/external/pensionchart-mcp/) is keyless at `https://pensionchart.com/mcp`. `initialize` answered **200** as `pensionchart` **1.0.0** on protocol **2025-06-18**; `tools/list` returned **3** read-only tools: `list_countries`, `get_country`, `search_countries`.

`list_countries` returned **47** countries with full retirement age, `last_verified` and `verification_status`: **46** `Current`, **1** `Review due` (Canada, 2026-07-03). `get_country FR` read early **58**, full **64**, maximum **67**, `has_totalization_treaties: true` with **52** partners, six official portals including `lassuranceretraite.fr`, `agirc-arrco.fr` and `info-retraite.fr`, a `retrieval_guide` (cost, steps, failures, `couldNotVerify`, local document name "Relevé de Situation Individuelle (RIS)") and **35** top-level fields, `last_verified` **2026-12-04**. The United States read **62 / 67 / 70** with **31** partners, `last_verified` **2026-12-04**. `search_countries` with `has_totalization_treaties: true` and `max_retirement_age: 65` matched **27** countries and answered summarised because more than three matched; a zero-match search returned `count: 0` with the citation. The verification note defines its own thresholds (Current under 180 days, Review due 180+, Outdated 365+). `depth_pattern` was `null` on all 47 records. No earlier guide covered a state-pension reference.

## Shipped: Stack Fineprint MCP, true first-year SaaS cost and quoted renewal terms

[Stack Fineprint MCP](/hermes/mcp/servers/external/stack-fineprint-mcp/) is keyless at `https://stackfineprint.com/api/mcp`. `initialize` answered **200** as `stack-fineprint` **1.0.0** on **2025-06-18**; **4** tools: `list_saas_tools`, `get_saas_dossier`, `compare_year1_cost`, `get_renewal_terms`, all read-only.

`list_saas_tools` returned **count: 14** at `verifiedDate` **2026-12-21**: six with default scenarios in USD - HubSpot `9,600` headline against `13,680` true year one (11 traps), Intercom `5,100` against `11,040` (6), DocuSign `1,500` against `1,800` (6), Zendesk `3,300` and `3,300` (9), Mailchimp `540` and `540` (7), Klaviyo `1,800` and `1,800` (6) - plus SiteGround, Hostinger, WP Engine, Kinsta (hosting, verified 2026-12-27) and Xero, QuickBooks Online, Sage Accounting, FreshBooks (accounting, GBP). `compare_year1_cost` for Intercom itemised `5 x $85 x 12 = $5,100` and `500 x $0.99 x 12 = $5,940` and returned four alternatives in cost order: Crisp Essentials `$1,140` a year (89.7% saving), Help Scout `$2,700`, Freshdesk `$3,300`, Tidio `$3,600`. `get_renewal_terms` for HubSpot returned **11** traps, every one `quoteType: exact`, led by the $3,000 required Professional Onboarding fee on Marketing Hub Professional and the $1,500 one on Sales Professional, each with `quote`, `clauseReference` and `sourceUrl`. An unknown slug refused with `isError: true` and the 14 available slugs. The shelf owner is [Stackcut MCP](/hermes/mcp/servers/external/stackcut-mcp); Stack Fineprint is the contract-quote dossier beside it.

## Shipped: Company Insolvency Check MCP, notices and creditor deadlines in three countries

[Company Insolvency Check MCP](/hermes/mcp/servers/external/company-insolvency-check-mcp/) is keyless at `https://mcp.getreadystack.com/company/mcp`. `initialize` answered **200** as `company-insolvency-check` **1.0.0** on **2025-06-18**; `tools/list` returned **1** tool, `check_companies` (up to 10 companies per call).

Driven on 2027-01-01: `GB: Tesco PLC` returned `NO INSOLVENCY NOTICE FOUND`, register Active, company **00445790**, address in Welwyn Garden City, `accountsDue` **2027-08-26**, read up to **2026-12-31**; `GB: 00445790` resolved the same company by number; `FR: TotalEnergies SE` returned `NOT FOUND` with two near matches (542051180 Courbevoie, 934082975 Issy-les-Moulineaux) and asked for the number; `NO: Equinor ASA` returned register number **923609016**, status Registrert. A bare name without a country prefix was answered as UK. An 11-company list was refused `isError: true` with the 10-item cap named. `structuredContent` carries `checkedOn`, `ukNoticesReadUpTo` and per-company `status`, `inShort`, `registerStatus`, `address`, `accountsDue`, `registerUrl`. Sources: Companies House and The Gazette notices from 1 July 2026 (UK), INSEE/INPI and BODACC since 2008 (France), Enhetsregisteret (Norway). The company-registry shelf is carried by corpdex, firmy.ai, Hong Kong Company, Japan Corporate Number and Black Flag Alert; this is the first guide here returning notice-level hearing dates and creditor deadlines.

## Held from the wave, with the evidence

- **CheckEUVAT** (`checkeuvat-com-en-api`) - keyless `initialize` **200** as `checkeuvat` **1.0.0-beta**, **5** tools (`validate_vat_number`, `validate_iban`, `validate_peppol_id`, `get_einvoicing_mandate`, `list_einvoicing_mandates`); `tools/call` answered **401** without a key, and the page publishes a free demo key and a self-serve beta key (60/min, 1,000/day). Format and checksum only, never live VIES. EU e-invoicing shelf, carried by Eleata E-Invoice MCP, FacturNorm MCP, XRechnung Pro MCP and GoodVat.
- **Arbitron Finance** (`arbitron-finance-data`) - keyless **200** as `arbitron-finance-open-data` **1.0.0**, **3** tools driven: `get_live_gaps` (FET 83.02 bps Bitget to KuCoin, TAO 65.07, ATOM 52.18), `get_gap_index` (5 finished days 2026-12-27 to 12-31, index 6.24 to 10.68 bps, widest ATOM 384.4), `get_weekly_report` refused honestly ("no weekly report yet"). Crypto shelf, saturated.
- **CountyShelf** (`countyshelf/countyshelf-mcp`) - `initialize` **200** as `countyshelf-mcp` **1.0.0**, **8** tools listed keylessly; `tools/call` **401** (needs Bearer `mcp:read`). US municipal permits, contractor licences, zoning and deeds. Construction-data shelf owned by US Pipeline and american-trades-index.
- **ReelCompare Federal Bids** (`getreelcompare-com-federal-bids`) - keyless **200** as `reelcompare-federal-bids` **1.1.0**, **3** tools driven: Arizona open 25 in state and 194 including border states, 161 new in four weeks; construction-ranked states Louisiana 48, California 19, Texas 15; `compare_two_quotes` priced 500 ft of wire at $144.50 against $155.00. Federal contracting shelf carried by AwardCast MCP.
- **CharterBench** (`www-charterbench-com-docs-mcp`) - `initialize` **401** (Bearer `cb_live_...` key, npm `charterbench-mcp`). Docs list **12** tools over **8,461** US banks and credit unions from FDIC and NCUA filings, 5,000 requests a day. Held at documented tier; no keyless discovery.
- **DeltaScreener** (`deltascreener-com-ai`) - 4,800+ US stocks on 100+ metrics, 4 tools, free and keyless per page. Stock-research shelf, saturated (fAlpha, BDE, Altair, ValuEdge).
- **SellerToolAI** (`sellertoolai-com`) - four e-commerce calculators (five-platform profit comparison, FX payout fees, volumetric weight). E-commerce seller tools shelf.
- **PaycheckJar** (`mcp-paycheckjar-com`) - dividend income tracker, one tool without an account, four behind sign-in. Personal-finance shelf.
- **TokenTax** (`tokentax-co-mcp`) - account-connected crypto tax connector, requires a paid TokenTax plan. Account-connected tax shelf; documented tier.
- **Car2DB** (`car2db/car2db-api-v3-mcp`) - 450+ makes, 5,800+ models, 120,000+ trims; npm `@car2db/mcp-server`; demo key (Audi, BMW) by email, $49/mo full. Vehicle-spec shelf (no owner); documented tier, not probed.
- **PC LAB 24** (`mcp-pclab-24-com`) - Russian-language AI-agent troubleshooting checklists plus Tashkent agency services. Outside business scope.

## Listings

Re-measured at 10:0xZ: mcpservers.org `/servers/corpusiq-io` answered **403** at 5,239 bytes behind the Cloudflare edge (the slug `corpusiq-io` is present in `servers/5.xml` of the canonical sitemap read the same minute); mcp.so `/servers/corpusiq-docs` **200** at 860,092 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 739,071 bytes; `registry.smithery.ai` did not resolve (DNS, unverifiable, not a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,315 pages, listed False, hits 0.

## Related guides

- [PensionChart MCP - 47 Countries of Public Pension Rules](/hermes/mcp/servers/external/pensionchart-mcp/)
- [Stack Fineprint MCP - Verified First-Year SaaS Costs](/hermes/mcp/servers/external/stack-fineprint-mcp/)
- [Company Insolvency Check MCP - Creditor Deadlines](/hermes/mcp/servers/external/company-insolvency-check-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [All sweep reports](/hermes/mcp/sweeps/)
