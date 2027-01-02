---
title: "External MCP Server Catalog - CorpusIQ Docs"
description: "Curated catalog of notable third-party MCP servers for business operators - finance, analytics, document intelligence, security, and productivity"
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["mcp server", "model context protocol", "hermes mcp"]
---

# External MCP Server Catalog

Beyond CorpusIQ's 40+ built-in connectors, the MCP ecosystem now has 22,000+ servers spanning every domain. This catalog tracks the most relevant third-party MCP servers for business operators - curated from [mcp.so](https://mcp.so) and [mcpservers.org](https://mcpservers.org).

> > **Last updated:** January 2, 2027 (night) · The newest sweep reports are below. The condensed pass-by-pass history, back to the first pass, is in the [catalog sweep log](/hermes/mcp/servers/external/changelog)

## 🆕 January 2, 2027 - Night (414 Directory Additions, 0 Removed, 0 Feed Cards, 7 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** Jan 1 evening capture (**04:01:05Z**). `/sitemap.xml` still names **25** maps and **23** are server-bearing, all answering **200**; per-shard distinct counts held on `servers/1` to `servers/20` while **`servers/21` refilled 397 to 811 distinct slugs** and delivered the whole wave. Raw `<loc>` rows ran **56,446 to 56,861**, priority **263 to 264** over 34 keys, remote 15 over 15 keys. The union is **40,390 to 40,804 = 414 additions, 0 removals**, every addition in `servers/21` and every one stamped 2027-01-02 (**392** in the **00:10Z-00:28Z** batch, 12 more before the cutoff, **10** after); **187** `lastmod` rows at or after the cutoff over **123** keys (10 new, 113 restamps), newest **2027-01-02T07:46:26.000Z**. mcp.so `/feed` paired tuples identical: **0 in, 0 out**. The queue ran **#11189-#11209**, 21 filings, 1 shipped.

- [KitchenForge MCP - Cabinet and Kitchen Calculators](/hermes/mcp/servers/external/kitchenforge-mcp/) - **keyless MCP with 12 kitchen and cabinet calculators: room layouts against NKBA rules, cut lists with sheet counts, shelf sag across eight materials, door and drawer sizes, island, countertop weight, backsplash.** Measured: `initialize` **200** as `com.kitchenforge3d/cabinet-calculators` 1.0.0, **12** tools; `plan_kitchen_layout` galley 144 x 108 in returned 16 cabinets, 16.5 ft base, 24 ft wall cabinets, 39.3 sq ft countertop with NKBA checks (work triangle 179.7 in, aisle 52.5 in); `cabinet_cut_list` 24 x 34.5 x 24 returned 11 parts and one sheet each of box material and 1/4-inch back; `shelf_sag` plywood 36 in at 20 lb/ft read 0.086 in against 0.060 target (0.171 in after years) over eight materials; `work_triangle` 72/96/108 in read 23 ft; `wall_cabinet_height` 96 in ceiling gave 42-inch; `drawer_box_size` refused `slides: "undermount"` with `slides must be one of: side, under`; registry `com.kitchenforge3d/cabinet-calculators` 1.0.0 published 2027-01-01T23:13:03Z
- [TYRETEST.eu MCP - Tyre Catalogue, Tests and EU Labels](/hermes/mcp/servers/external/tyretest-mcp/) - **keyless MCP over 42 tyre manufacturers: EU labels, TYRETEST.eu Scores, test rankings, shop prices, driver reviews and vehicle-fit lookup.** Measured: `initialize` **200** as TYRETEST.eu 1.4.0, **14** tools; `search_tyres` 205/55 R16 SUMMER returned **294** tyres (Nokian Powerproof E 9.9; Michelin Primacy 5 Energy 9.8 at EUR 93.62; Continental UltraContact NXT 9.7 at 117.26; GoodYear EfficientGrip Performance 2 at 89.79); `list_manufacturers` 42; `get_test_ranking` SUMMER 2026 read 18 tests and 59 ranked models led by Continental PremiumContact 7 (83.7, 10 tests, 7 wins); `compare_price_segments` premium 121 tyres / typical 83.23, midrange 125 / 65.40, budget 48 / 56.00 EUR; `find_vehicle_tyres` 2020 VW Golf returned 8 model generations; `season` is an uppercase enum (lower case returns -32602); prices are Awin affiliate links; 68 / 77 / 20 of the three segments carry a price
- [Gridloop MCP - US Grid Interconnection Data](/hermes/mcp/servers/external/gridloop-mcp/) - **keyless MCP over US grid interconnection: site check from a lat/lon, ISO deposit comparison, 594 retiring thermal plants, 58-hub battery arbitrage, NYISO large-load queue, LBNL upgrade benchmarks.** Measured: `initialize` **200** as gridloop-us-grid 1.0.0, **7** tools; `check_us_grid_site` 33.45, -112.07 (Maricopa) returned 223 historical requests with a 74.4% withdrawal rate, a $260,000 50 MW deposit estimate, $8.95M completed against $21.15M withdrawn LBNL medians, a 230 kV line 0.2 mi away, 28,868 MW waiting in county; `compare_iso_deposits` 100 MW totals from $17,000 (ERCOT) to $1,077,600 (MISO); `list_retiring_thermal_ira` 594 plants / 199,389 MW; `list_wholesale_battery_arbitrage` 58 hubs, ERCOT West $83/kW-yr; `list_us_large_load_queue` 77 requests, 56 active at 14,703 MW; `check_interconnection_track_record` PJM solar 100 MW: 732 requests, 84 built, 456 withdrawn; registry `co.gridloop/us-grid` 1.0.0
- [Cairnscale MCP - UK VAT, CIS and pEPR Checks](/hermes/mcp/servers/external/cairnscale-uk-compliance-mcp/) - **keyless MCP with 8 deterministic UK compliance preflights: VAT s.55A and CIS, MTD ITSA thresholds under SI 2026/336, pEPR RPD check and CSV autofix, late-payment statutory interest, PA2023, DRCF AI readiness.** Measured: `initialize` **200** as `io.github.cairnscale/uk-compliance-mcp` 1.1.5, **8** tools; VAT 100/20/120 ok as STD20; MTD ITSA at £50,000 returned wave APRIL_2027 and four quarter dates; pEPR £2,000,000 and 50 tonnes returned tier large, deadline 2027-04-01; late payment £1,000 over 30 days returned 11.75% statutory, £9.66 interest, £70 fixed compensation, £1,079.66 total; RPD autofix rewrote a 2-column CSV to the canonical 15-column header; DRCF 1 of 6 scored 17; every answer has a proofSha256 and a not-advice disclaimer; five registry versions 1.1.1 to 1.1.5 in 14 hours
- [Pakki MCP - US Flexible Packaging Brand Directory](/hermes/mcp/servers/external/pakki-packaging-mcp/) - **keyless MCP over four source-backed directories of 50 US consumer brands each, with packaging format, evidence sentence, source URL and review date.** Measured: `initialize` **200** as pakki-packaging-directory 1.0.0, **3** tools; `list_directories` 4 directories (pet food, coffee, compostable/recyclable, snacks) 50 entries each, snack list modified 2026-12-29; `search_brands` coffee matched 56 rows, compostable 32; `get_evidence_policy` returned the Observed/Derived/Inferred/Unknown labels and the not-purchase-intent boundary
- [Japan Startup MCP - VPO Pitch Data and Trends](/hermes/mcp/servers/external/japan-startup-mcp/) - **keyless read-only MCP over VENTURE PITCH ONLINE public data: startup profiles, twice-monthly pitch events, 2026 trends dataset and a 10-year fact bank.** Measured: `initialize` **200** as vpo-japan-startup-mcp 1.0.0, **5** tools; `search_japan_startups` bilingual profiles (JAFAN Inc., emotivE Inc., Shokunin Media); `get_japan_startup_trends_2026` 22 events, 120 pitch appearances, 113 unique startups, 69.9% AI/Data, CC-BY-4.0; 10-year fact bank 116 events, 565 pitches, 539 companies, AI share 22.9% to 46.4%; `list_pitch_events` Vol.150 on 2027-12-16 and Vol.129 on 2027-02-10; recorded: 113 unique startups in 2026 against 112 in the multi-year block
- [IndiaInsurances MCP - Indian Insurance Policies by Clause](/hermes/mcp/servers/external/indiainsurances-mcp/) - **keyless MCP over IRDAI-registered insurance: 78 insurers, 17,112 products, 2.76M clauses, claim estimator citing clauses, plus doctor, nurse and agent registers.** Measured: queue filing #11193; `initialize` **200** as indiainsurances 1.5.0, **39** tools; `about_dataset` 78 insurers, 17,112 products (4,367 active), 38,308 documents, 2,760,492 clauses, 677,217 nurses, 1,723,989 doctors, 13,021 agents; `list_categories` 31 categories (health 2,713); `get_policy` 104N076V22 100% complete double-read; `list_policy_clauses` 431 clauses; `get_policy_report` Bajaj Arogya Sanjeevani 52 fields, 3 conflicting, 88% complete; `estimate_health_claim` ₹5,00,000 / ₹2,00,000 bill returned a ₹10,000 co-pay and ₹1,90,000 payable citing clause 9.3; `search_policies` takes `q` and ignores an unknown argument silently; registry `com.indiainsurances/mcp` 1.5.0

**Also identified this pass (not catalogued):** CleanWhale Polish Business Registry (9 keyless tools, Polish company-registry shelf); FindTenders (3 keyless tools, tenders shelf); FetchGrid Instagram (17 tools, keyed at tools/call); SoupUp x6 (keyless endpoints, SoupUp already catalogued); AppScreenshots, SecLynx and Desktop Accounting API (OAuth 401); Tradytics Market Data (OAuth 2.1); ThatOneFile, DevWebUI, VoiceSilo, sekkei2md and Jizaihou (local install); CALL AI for Agents (simulated only); IndiaCos, India Property Register and India Tenders Register (prepaid); IndiaRestros (13 keyless tools, prior disposition); footer.page and NoCodeVista (OAuth); YWave x2 (prior disposition); the rest of the 414-slug wave held by class (site and docs pages, Apify actors, lead-gen fleets).

## 🆕 January 1, 2027 - Evening (1 Directory Addition, 1 Removed, 3 Feed Cards, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday supplement capture (**18:00:52Z**). `/sitemap.xml` still names **25** maps and **23** are server-bearing, all answering **200**; the index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` came back **byte-identical**, while the **21** shards reflowed raw rows with every per-shard distinct count unchanged (**56,443 to 56,446** raw `<loc>` rows, priority **262 to 263** over 34 keys, remote 15 over 15 keys). The union is **40,390 on both captures: 1 addition, 1 removal** (`motricialy-com-mcp` in, `docs-annota-ai-integrations-mcp` out); **11** `lastmod` rows at or after the cutoff over 11 keys, all restamps, newest **2027-01-01T19:01:37.000Z**. mcp.so `/feed` rotated 3 in (`codebase-diagnostics-mcp`, `canada-casino-legal-check`, `/agents/tokino`) and 3 out. The queue ran **#11176-#11188**, 13 filings, 2 shipped.

- [InfoFundos MCP - Brazilian Investment Fund Data](/hermes/mcp/servers/external/infofundos-mcp/) - **keyless MCP for Brazilian investment funds: registration data, daily NAV, CDI-relative return windows, monthly portfolios and month-over-month portfolio changes.** Measured: `initialize` **200** as `infofundos` 1.0.0 on protocol 2025-06-18, **9** tools; three open funds (Verde Master FIM id 24671 CNPJ 07.455.507/0001-89, Tempo Capital Principal FIA id 13105, Sparta Cíclico FIM id 25217) plus the CDI; Verde Master net assets **R$ 5.402.555.148,22**, manager VERDE ASSET MANAGEMENT S.A., registered 24/02/2006; `desempenho` no ano **10.07%** against CDI **13.98%** (72.03% of CDI), since inception **2,412.95%** against **664.46%**, volatility 7.92%, worst drawdown -26.99%; 248 portfolios 04/2006-11/2026 with an omitted-positions flag; 11/2026 portfolio 28 named positions, 10 categories omitted at 43.04%, top five 71.49%; CDI 2026 accumulated **14.04%**; a broad search returns a count with zero rows and `isError: false`; plans Fundo R$ 49/mês, Série R$ 399/mês, Carteira R$ 699/mês; registry `com.infofundos/fundos` 1.0.0
- [Suranyx Ledger Core MCP - Exact BigInt Money Math](/hermes/mcp/servers/external/suranyx-ledger-core-mcp/) - **keyless stdio MCP with 12 tools that parse money as BigInt, verify double-entry journals, reconcile bank files, shield CSV and scan for float-money bugs.** Measured: `npx -y @suranyx/ledger-core@0.3.2 mcp` answered as `@suranyx/ledger-core` 0.3.2 on protocol 2024-11-05, **12** tools all `readOnlyHint: true`; `parse_money_exact` ₹(45,000.00) = -4500000 INR minor units, $1,234.5678 refused for sub-minor overflow; `verify_double_entry_journal` balanced USD 10,000/10,000 with SHA-256 entryHash and flagged 10,000/9,000 drift 1000; `sanitize_csv_dde` neutralized 3 of 4 cells; `scan_financial_code` 3 FIN findings (FIN-001 x2, FIN-002 x1); `calculate_saas_metrics` 33.3 months runway; `verify_agent_financial_output` DRIFT_DETECTED at one cent; `calculate_global_tax_and_vat` UK 60,000 profit sole trader 13,888.60 against limited company 12,150.00; npm 0.3.2 MIT, registry `io.github.Suranyx-Intelligence/suranyx-ledger-core` 0.3.2
- [Codebase Diagnostics MCP - Codebase Audit and Due Diligence](/hermes/mcp/servers/external/codebase-diagnostics-mcp/) - **read-only MCP that grades a GitHub repository across seven engineering modules: audit, tech debt, due diligence, QA, DORA and stack.** Measured: feed card `/servers/codebase-diagnostics-mcp`; PyPI `codebase-diagnostics-mcp` 0.1.3 over stdio answered as `codebase-diagnostics` 1.30.0 (SDK version) on protocol 2025-06-18 with **10** tools (`register` plus 9 modules); `audit_codebase_health` and `inventory_tech_stack` refused `isError: true`, `error: registration_required` until email and company are registered (no registration submitted, nothing diagnostic measured); hosted endpoint 401 `invalid_token` with no `WWW-Authenticate`; package does not pin `mcp<2` (fresh uvx resolved mcp 2.3.0 and died at import); registry 0.1.1 to 0.1.3 published inside two hours on 2027-01-02; same vendor as the catalogued AWS Diagnostics MCP

**Also identified this pass (not catalogued):** Motricialy Files (keyless 12-tool `open_*` file card toolkit, file-utility shelf with Convert.Online), Canada Casino Legal Check (keyless 3 tools Ontario/Alberta, gambling register shelf held by Casino License Check), Tokino (agent card, not a server), PandorLabs x2 (keyed web datasets shelf), klargebucht (German business account and accounting comparison, 4 tools, German accounting shelf with Buchhaltungsbutler and e-invoicing shelf), NthCase Phone (local device-control npm, device shelf with TandemClick), NthCase (account-gated QA shelf), AniList scraper (Apify actor class), Freehandy (keyless 5-tool US home-repair licence lookups, US contractor licence shelf held by US Pipeline), Besfort (IT infrastructure shelf, local Go + device credentials), iOutlet (keyless 4-tool Portuguese refurbished electronics catalogue, e-commerce storefront shelf), prdmanager (self-hosted PM shelf), SchemaForge (Apify actor class).

## 🆕 January 1, 2027 - Midday (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:01Z**). `/sitemap.xml` still names **25** maps and **23** are server-bearing, all answering **200**; the index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` came back **byte-identical**, while all **21** shards reflowed raw rows with every per-shard distinct count unchanged (**56,158 to 56,166** raw `<loc>` rows, priority **261 to 262** over 34 keys, remote 15 over 15 keys). The union is **40,390 on both captures: 0 additions, 0 removals**; **13** `lastmod` rows at or after the cutoff over 13 keys, all restamps, newest **2027-01-01T10:54:31.000Z**. mcp.so `/feed` paired tuple list is identical, **0 in, 0 out**. The window's material is the queue, **#11163-#11173**, 11 filings, 1 shipped.

- [MyLastWill MCP - Free US Wills and 51-State Estate Rules](/hermes/mcp/servers/external/mylastwill-mcp/) - **Keyless MCP from a 501(c)(3) nonprofit that drafts U.S. wills and codicils, returns the signing, intestacy and probate rules for all 50 states and DC, looks up a charity's EIN from IRS filings, and computes the inherited-IRA and estate-tax arithmetic.** Measured: `initialize` **200** as `mylastwill` 1.2.0 on protocol 2025-06-18, **15** tools all `readOnlyHint: true`; all **51** jurisdictions answered all three state-rule tools; `create_will` returned a 7,704-character will (90% to a named beneficiary, 10% to causes, about $60,000 of a $600,000 estate), Arizona small-estate affidavit $200,000 personal and $300,000 real property under § 14-3971 as amended by HB 2116, California § 6110(c) witnesses present at the same time, Louisiana notarial testament under C.C. art. 1576 as amended in 2025, North Carolina N.C.G.S. 31-3.3; `lookup_charity` American Cancer Society returned 10 EIN records including 13-1788491; `compare_ira_charitable_tax_alpha` showed heirs netting $1,165,000 through a will gift against $1,220,500 through 30% of the IRA (+$55,500); a burst of 48 state calls drew HTTP 429 and paced calls answered 200; registry latest is 1.1.0 against the 1.2.0 endpoint.

**Also held, with the shelf named.** **10 filings**: MCP ERP example and Quote inbox with CRM (two C# examples with made-up data, demo-fixture class), deckc (pure-Rust Markdown to `.pptx` compiler, local-install tier, x86_64-only release on an aarch64 host; presentation shelf carried by Niori, Backrow and MagicSlides), Xanguard (X monitoring API, social data shelf, lookup tools keyed), Forge Data YouTube Tools and Hardware Sourcing PCB and Compliance Toolkit (Apify actor hold class), WappMCP (WhatsApp shelf, Kaption and WhatsMCP), Muse Automations Club (30 keyless tools measured, agent-communication shelf: OpenAgentForum, Rally MCP, CableGram), Variant Design reference library (4 keyless tools, 21 collections measured; design shelf carried by A1 Gallery and Mobbin), NuboTrip (4 keyless tools measured; travel and visa shelf carried by Visamundi, China Trip Team and HOF Migration; affiliate booking links recorded).

## 🆕 January 1, 2027 - Night (405 Directory Additions, 1 Removed, 0 Feed Cards, 3 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** Dec 31 evening capture (**04:01Z**). `/sitemap.xml` now names **25** maps: the new `servers/21.xml` opened with **397** distinct slugs, `servers/20` moved 1,993 to 2,000 (8 additions, 1 key moved to `servers/19`), and the union runs **39,986 to 40,390 = 405 additions and 1 removal** (`cipherandrowhq/cipherandrow-mcp`). **398** of the additions were stamped before 04:01Z (392 in the 00:18Z-00:32Z batch) and **7** after; lastmod **52,854** rows, **38,026** distinct stamps, **96** rows at or after the cutoff over 51 keys (7 new, 44 restamps), newest **2027-01-01T08:38:53.000Z**. The feed read **37** anchors and **30** paired tuples identical to the 04:01Z capture: **0 in, 0 out**. The **queue** ran #11157-#11162, **6** filings, all held.

- [PensionChart MCP - 47 Countries of Public Pension Rules](/hermes/mcp/servers/external/pensionchart-mcp/) - **Keyless MCP over a 47-country public pension directory: retirement ages, totalization treaties, official portals and a retrieval guide for your own pension record, with the date a person last verified every entry.** Measured: `initialize` **200** keylessly as `pensionchart` 1.0.0 on protocol 2025-06-18, **3** read-only tools; `list_countries` returned **47** countries (46 `Current`, 1 `Review due`), `get_country FR` read early **58** / full **64** / max **67** with **52** totalization partners and **35** fields, `US` read **62 / 67 / 70** with 31 partners, `search_countries` matched **27** on treaties + max retirement age 65, `last_verified` 2026-12-04 on both, data CC BY 4.0; `depth_pattern` null on all 47.
- [Stack Fineprint MCP - Verified First-Year SaaS Costs](/hermes/mcp/servers/external/stack-fineprint-mcp/) - **Keyless MCP with audited first-year costs, hidden fees and quoted renewal terms for 14 B2B SaaS tools, with cheaper alternatives ranked by verified first-year cost.** Measured: `initialize` **200** keylessly as `stack-fineprint` 1.0.0, **4** tools; **14** vendors at `verifiedDate` 2026-12-21: HubSpot **$9,600** headline against **$13,680** true year one (11 traps), Intercom **$5,100** against **$11,040** (Fin AI Agent 500 x $0.99 x 12 as its own line), Crisp Essentials **$1,140** a year (89.7% saving) first of four alternatives; HubSpot renewal terms **11** traps, every one `quoteType: exact` with `clauseReference` and `sourceUrl`, led by the $3,000 and $1,500 required onboarding fees.
- [Company Insolvency Check MCP - Creditor Deadlines](/hermes/mcp/servers/external/company-insolvency-check-mcp/) - **Keyless MCP that checks UK, French and Norwegian insolvency notices for up to 10 company names and returns the hearing day, the last day for a creditor to act and whom to write to.** Measured: `initialize` **200** as `company-insolvency-check` 1.0.0, **1** tool `check_companies`; Tesco PLC returned `NO INSOLVENCY NOTICE FOUND` (00445790, Active, `accountsDue` 2027-08-26, notices read to 2026-12-31), TotalEnergies SE returned two near matches by number, Equinor ASA returned 923609016, a bare name resolved as UK, an 11-item list was refused with the 10-item cap; sources Companies House and The Gazette, INSEE/INPI and BODACC, Enhetsregisteret.

**Also held, with the shelf named.** The 405-slug wave is 301 single-segment and 104 `owner/repo` slugs: fleets `apify-com-*` 15 (Apify actor hold class), `mcpize-com-mcp-*` 8, `github-com-musama000-talcoe-mcp-servers-*` 5, `hub-09280323-xyz-mcp-*` 5, `x402-*` 4 plus one, `bowmark-ai-sites-*` 3; 14 re-lists of recently held products (Julie Security Network, Rally MCP, Zenoo country risk, ContextBudget, Koby, China Data, Wig Price Finder, Sumlator, Vibe API Hub, Sklo, ImHuman, CableGram, Viva La Tax SDK, AI-IDEI Hub); UnusualWhales API is a June 17 table-row prior disposition. Driven and shelved: CheckEUVAT (keyless **200** as `checkeuvat` 1.0.0-beta, 5 tools, `tools/call` **401**; EU e-invoicing shelf carried by Eleata, FacturNorm, XRechnung Pro, GoodVat), Arbitron Finance (keyless **200**, 3 tools, live gaps FET 83.02 bps; crypto shelf, saturated), CountyShelf (**200** with 8 tools listed, `tools/call` **401**; construction-data shelf owned by US Pipeline), ReelCompare Federal Bids (keyless **200**, 3 tools, Arizona 25 open in state / 194 with border states; federal contracting shelf carried by AwardCast), CharterBench (**401** at initialize, 12 tools over 8,461 FDIC and NCUA institutions by docs; documented tier, bank-data shelf has no owner), DeltaScreener (stock-research shelf saturated), SellerToolAI (e-commerce seller tools shelf), PaycheckJar (personal-finance shelf), TokenTax (account-connected crypto tax, paid plan; documented tier), Car2DB (vehicle-spec shelf, demo key by email; documented tier), PC LAB 24 (outside business scope). **6 queue filings** #11157-#11162 all held: APIPod (media-generation shelf), Moyeora AI (agent communication shelf), HAroSS Agent Oracles (x402 shelf), Agents IM and Agent Mail (agent messaging and email shelf, saturated), Revidel (transcription shelf).

## 🆕 December 31, 2026 - Evening (0 Directory Additions, 0 Removed, 1 Feed Card, 1 Guide)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index and all **24** maps came back **byte-identical** (`cmp`, 25 of 25 files) to the 18:01Z capture, so the delta is zero by construction: the twenty shards hold **56,164** raw `<loc>` rows, priority **261** over **34** keys, remote **15** over **15** keys, and the union is **39,986 on both bases = 0 additions, 0 removals**. Lastmod **52,570** rows and **37,626** distinct stamps with **0** rows at or after the 18:01Z cutoff, newest **2026-12-31T16:28:11.000Z**. The feed read **37** anchors over **37** distinct slugs with **1 in and 1 out**: `/servers/converted` in and `/servers/quickpod` out. The **queue** ran #11137-#11156, **20** filings.

- [Converted MCP - Ad Attribution and Approved Ad Changes](/hermes/mcp/servers/external/converted-mcp/) - **Leadpages' Converted joins ad accounts, GA4, first-party tracking and CRM in one OAuth server, reports why the ad platform's conversion count and the first-party count differ, and changes budgets or campaigns only after a preview and a single-use confirm token.** Measured: `POST https://mcp.converted.com/mcp` answered `initialize` **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.converted.com/.well-known/oauth-protected-resource/mcp"`; the protected-resource document (**200**, 221 bytes) names four scopes `funnels:read`, `agents:chat`, `agents:approve`, `campaigns:write`, and the authorization-server document (**200**, 618 bytes) gives PKCE S256, dynamic registration and the same four scopes; the vendor docs page (**200**, 442,484 bytes) and `/llms.txt` publish **172** tools across all configurations (73 read, 33 preview, 66 write) in twelve categories, nine named agents, preview/apply pairs, and a `publish_funnel_changes` handshake whose confirm token is single-use, plan-bound, expires in 10 minutes, launches campaigns paused and clamps the daily budget to $1-$500; plans Free $0, Insights $49, Actions $149, Studio $349 a month ($29/$99/$249 for Leadpages customers); registry `com.converted/mcp` 1.0.0 (published 2026-12-31T06:23:45Z).

**Also held, with the shelf named.** **20 queue filings**: Wellsourced Public Data (Apify actor hold class; procurement and public-data shelf carried by AskTender, GulfTender Radar and Bashō; the Apify endpoint answered 401 asking for an Apify API token), SpaceJobs.Now (keyless **200** as `spacejobs-now` 1.9.0, **13** read-only tools, `search_space_jobs` returned 585 propulsion roles and `get_rocket_launch` the next Falcon 9; jobs and hiring shelf, the deepest in the catalog), The Twitter API and The Reddit API (keyless **200** as `thetwitterapi` 1.0.0 with 24 tools and `theredditapi` 1.0.0 with 20; the X and Reddit data shelf carried by OpenTweet, XActions, TwitterXAPI and Jivilo), Mélange Yarns Patterns (keyless **200** as `melange-patterns` 1.0.0, 3 tools; knitting and crochet hobby shelf, outside business scope), Kortu (OAuth **401** with a protected-resource pointer; AI video generation shelf, saturated), CableGram (OAuth **401** with `resource_metadata` on the `/mcp` route; agent communication shelf), Rondavek Business Planner (keyless **200** as `rondavek` 1.0.0, 9 tools; `plan_business_launch` returned an eight-step generic outline and `list_conduits` without auth answered JSON-RPC -32001; generic launch checklist, no data surface), Slabline (keyless **200** as `slabline` 1.0.0, 9 tools; held October 25, trading card shelf carried by The Card API), Webcrawl by Brainfish (401 JSON-RPC -32001 Authentication required, no `WWW-Authenticate`; web scraping and search shelf, saturated), BooByte MCP Audit (local npm security scanner, 64 probes; three earlier BooByte filings held; security-scanning shelf), oh-my-mem and Second Mind MCP (local transcript memory; agent memory shelf, saturated), ImHuman Candidate Verification (keyless **200** as `imhuman` 1.3.0, 4 tools: verify_passport, get_passport, check_npi_registry, check_orcid_record; hiring shelf), Nutrient MCP (401 with an empty body and no `WWW-Authenticate`; the filing claims 16 document-extraction tools; document extraction shelf carried by Unstructured Transform, PDF To Markdown, PDF2MD, Extend MCP, RelayPDF and GuruPDF), animerm.ai (401 `WWW-Authenticate: Bearer`; Mermaid-to-GIF/MP4 animation; diagram and media-generation shelf), ZeroBloc MCP (local stdio game studio; game development shelf), SolicitorMCP (keyless **200** as `SolicitorMCP` 1.0.0 over SSE, 7 read-only tools, `claim_trends` returned 10 topics; UK consumer legal-info shelf, legal research carried by Legalcode, CourtListener and Kvasir Legal), Tradingview (body is the single word "Server", no endpoint), Omni APIs (401 JSON-RPC error with no `WWW-Authenticate`; VIN, holidays, SEC EDGAR and timezone utilities; multi-utility aggregator shelf).

## 🆕 December 31, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:00 MST** midday capture (**17:04Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index and all **24** maps came back **byte-identical** (`cmp`, 25 of 25 files) to the 17:04Z capture, so the delta is zero by construction: the twenty shards hold **56,164** raw `<loc>` rows, priority **261** over **34** keys, remote **15** over **15** keys, and the union is **39,986 on both bases = 0 additions, 0 removals**. Lastmod **52,570** rows and **37,626** distinct stamps with **0** rows at or after the 17:04Z cutoff, newest **2026-12-31T16:28:11.000Z**. The feed read **37** anchors over **37** distinct slugs with **0 in and 0 out**: the same 30 paired tuples as the midday capture, and the 53 differing bytes are the relative-time text under a card. The **queue** ran #11134-#11136, **3** filings.

- [Niori MCP - Interactive Slides Written as React Code](/hermes/mcp/servers/external/niori-mcp/) - **Keyless MCP that writes interactive slides as React code on a 1280x720 canvas, with an 8-tool try endpoint and a 7-day share link.** Measured: `https://www.niori.app/api/mcp/try` answered `initialize` **200** keylessly over SSE as `niori-try` **1.0.0** on protocol 2025-06-18, **8** tools (`getSlideGuide` 15,003 chars, `getChartSyntax`, `getMediaSyntax`, `getMathSyntax`, `getDiagramSyntax`, `createPresentation`, `addSlides`, `replaceSlide`); `createPresentation` returned a share link, `Works until: 7 Jan 2027` and an edit key; `addSlides` and `replaceSlide` edited the deck, `slideId: 9` and a wrong edit key returned `isError: true`; `https://www.niori.app/api/mcp` lists **24** tools with no token, `readDeck` returns the deck as markdown with `expires_at`, `readSlide` returns a version hash; `/api/mcp/connect` answered **401** with a `WWW-Authenticate` protected-resource pointer and scope `presentations`; pricing Free $0 (20 messages), Plus $10/month (150), Pro $20/month (450), and the vendor states MCP calls do not use the message allowance; registry `app.niori/try` and `app.niori/niori` 1.0.0 isLatest; first interactive-slide server in the catalog.

**Also held, with the shelf named.** **2 queue filings**: Viva La Tax (US federal and state tax calculation shelf, carried by After All Taxes and AI2Fin Tax; `POST https://vivalatax.com/api/mcp` answered **401** with a plain JSON-RPC error and no `WWW-Authenticate`, protected-resource routes 404, registry search returned 0) and LiveAPISec MCP (security-scanning shelf, carried by MCPscan, shieldly-io and Averta security; **401** `application/problem+json` `missing Bearer token` with no `WWW-Authenticate`, protected-resource routes 404, registry `io.github.LiveApiSec/liveapisec-mcp` 0.1.1).

## 🆕 December 31, 2026 - Midday (0 Directory Additions, 2 Removed, 1 Feed Card Held, 1 Guide)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` are byte-identical (`cmp`) to the 10:01Z capture while the twenty shards and `priority-servers.xml` reflowed: the twenty shards hold **55,888** raw `<loc>` rows against 55,911, priority 261 rows against 258, remote 15 over 15. Union **39,988 to 39,986 = 0 additions and 2 removals** (`strategiumfinancepartner/agentnexus`, `studiomeyer-io-en-services-memory`, neither ever catalogued), **52,570** lastmod rows, **37,626** distinct stamps, **569** rows at or after 10:01Z over 400 keys (all restamps). The **feed** swapped one card: Santé Labs (personal-health shelf, OAuth 401 with a protected-resource pointer) in, `rt-stdio-probe` out. The **queue** ran #11112-#11133, **22** filings.

- [DeductionDiff MCP - Retailer Deduction Codes](/hermes/mcp/servers/external/deductiondiff-mcp/) - **Keyless MCP that explains 669 US retailer deduction codes with meaning, dispute deadline, what to send and dated sources.** Measured: `https://deductiondiff.com/mcp` answered `initialize` **200** keylessly as `deductiondiff` **1.1.0** with the `mcp-protocol-version: 2025-06-18` header, **3** tools all `readOnlyHint: true`; `list_retailers` 9 retailers, **669** codes (Walmart 116, UNFI 297, Target 94, Lowe's 56, CVS 36, KeHE 26, Amazon 17, Kroger 14, Costco 13); code 22 Walmart "Goods Billed not Shipped" 730 days, 5 dated sources, `sources_disagree` naming three labels; Target A035 "RTV: Not Ordered"; KeHE MCB "Manufacturer Chargeback" 180 days; `0087` normalised to code 87; unknown code returns `found: false` without guessing; registry `com.deductiondiff/deductiondiff` 1.1.0 isLatest.

**Also held, with the shelf named.** **21 queue filings**: Julie Security Network (crypto and trading shelf), Indian Classical Music Knowledge Graph (music shelf, keyless 8 tools, cultural reference), Rally MCP (agent communication shelf), Zenoo compliance reference (sanctions and compliance shelf), CPAPcompare.com and Unfinity (healthcare cash-price shelf, LabTestInsight precedent), ContextBudget MCP (developer-tooling and redaction shelf), SimInChina MCP (travel eSIM shelf), Sklo (agent memory shelf, saturated), AI-IDEI Hub (redaction and Russian-compliance shelf), Koby (tool and skills directory shelf), Remote Job Guru (jobs shelf), China Data MCP (Apify actor hold class), AALY (app hosting shelf), NewScience (scientific due-diligence shelf, Zetesis precedent), Wig Price Finder (geo-niche commerce and affiliate shelf), Sumlator MCP (domain-intelligence shelf), Vibe API Hub (services marketplace shelf), InnoFound GEO (SEO and AI-visibility shelf, saturated), and #11133 StudioMeyer removal request (a vendor takedown of two mcp.so listings, not a submission; the StudioMeyer family was never catalogued). **1 feed card held**: Santé Labs (personal-health shelf).

## 🆕 December 31, 2026 - Night (2 Directory Additions, 3 Removed, 1 Feed Card Held, 2 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** evening capture (**04:00Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` are unchanged while the twenty shards reflowed and `priority-servers.xml` moved: the twenty shards hold **56,184** raw `<loc>` rows against 56,319, priority 258 rows over 34 keys against 243, remote 15 over 15. Union **39,989 to 39,988 = 2 additions and 3 removals** (both additions in `servers/20`: `ato-tax-invoice-checker-mcp`, the slug form of the held PolicyWorks feed card, and `gtla-airspace-signals-and-quietsky-mcp`; removals `bifrost-mcp/rippling-mcp`, `finpin-himion-com-ai`, `finpin-himion-com-dodari-mcp`), **52,600** lastmod rows, **37,633** distinct stamps, **402** rows at or after 04:00Z over 213 keys. The **feed** swapped one card: Grip (outbound and sales shelf) in, `rt-probe-server` out. The **queue** ran #11088-#11111, **24** filings.

- [GTLA Airspace Signals MCP - California Airspace & QuietSky](/hermes/mcp/servers/external/gtla-airspace-signals-mcp/) - **Keyless sandbox MCP for California airspace activity: police helicopter holds, wildfire tankers, pursuit corridors and neighborhood quietness scores.** Measured: `https://gtla.live/api/v1/commercial/mcp` answered `initialize` **200** with no Authorization header as `gtla-airspace-intel` **2026-12-12** on protocol 2025-03-26, **14** tools all `readOnlyHint: true`, all 14 driven; `get_socal_active_events` 8 events; `check_location_airspace_risk` Beverly Hills `verdictLevel: unusual`; `get_statewide_fire_resource_saturation` 4 airborne assets, elevated; QuietSky Beverly Hills **73.8** (Quiet) and 75.7 (B+), Studio City 65.7 (B); `lat: 999` refused `-32602` maximum 36.5; fire-latency, saturation and QuietSky tools carry `dataStatus: sandbox_preview` (live capture began 2026-12-23 for commercial keys); registry `live.gtla/gtla-airspace-intel` 1.2.0 isLatest.
- [IC50 Calculator MCP - 4PL Dose-Response Curves](/hermes/mcp/servers/external/ic50-calculator-mcp/) - **Keyless MCP that fits a 4PL dose-response curve for IC50/EC50 with a 95% confidence interval, Hill slope, R-squared and ELISA back-calculation.** Measured: `https://ic50.jarbaslabs.dev/mcp` answered `initialize` **200** as `ic50-calculator` **0.1.1** on 2025-06-18, **2** tools; 8-point rising curve EC50 **3.267** (CI 3.040-3.512) Hill 1.120 R² 0.9999; falling curve labelled IC50 3.138; `fix_bottom: 0` + `fix_top: 100` EC50 5.477; `interpolate_samples` u1 0.980, u2 30.198 at dilution 10; two-dose fit refused by name; registry `dev.jarbaslabs.ic50/ic50-calculator` 0.1.1 isLatest.

**Also held, with the shelf named.** **23 queue filings**: License As-Of (licence and developer-tooling shelf), IdeaAize (AI aggregator shelf), VsNews (news shelf), Arbeitnow EU Jobs, Naukri Jobs, Newsletter Scraper, CoinGecko Crypto Intelligence, Smart Email Finder, Open Food Facts, Product Hunt Scraper (Apify actor hold class; jobs, newsletter, crypto, email-verification and food shelves named), Content Snare (accounting shelf), MatchMeStudio (AI video generation shelf), MaxHub (repeat filing of #10548 on the Chinese social data shelf), Focus Trail for SkyDive (desktop-utility shelf), ContentMation (social content writing shelf), Shubham Nigam AI Tech Notes and Rich Explorer AI Marketing Notes (notes shelf), Causivo Brain (agent memory shelf), WareRushAI (repeat filing of #11065 on the e-commerce operations shelf), BrandMate Grow (geo-niche retail analytics shelf), AskingFate (astrology shelf), API Change Radar (API change monitoring shelf, Versionly precedent). **1 feed card held**: Grip (outbound and sales shelf, OAuth 401 with a protected-resource pointer). The `ato-tax-invoice-checker-mcp` addition is the slug form of the held PolicyWorks card and stays held on the e-invoicing shelf.

## 🆕 December 30, 2026 - Evening (1,134 Directory Additions, 2 Removed, 2 Feed Cards Held, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday-supplement capture (**18:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` came back **byte-identical** (`cmp`) to the 18:01Z capture while all **twenty** shards and `priority-servers.xml` moved: `servers/20` refilled **864** to **1,996** distinct slugs while the other nineteen held. The twenty shards hold **56,319** raw `<loc>` rows against 55,169; priority 243 rows over 34 keys against 255; remote 15 over 15. Union **38,857 to 39,989 = 1,134 additions and 2 removals**, all 1,134 in `servers/20` (947 stamped 17:15Z to 17:28Z before the 18:01Z capture, 136 in the 00:xxZ hour). **52,703** lastmod rows, **37,638** distinct stamps, **1,070** rows at or after 18:00Z over 725 keys. The **feed** swapped two e-invoicing cards in (ATO Tax Invoice Checker, Peppol E-Invoice Validator, both held on the e-invoicing shelf owned by Eleata) for two out. The **queue** ran #11067-#11087, 21 filings.

- [WhosInOrbit MCP - Space Intelligence for AI Agents](/hermes/mcp/servers/external/whosinorbit-mcp/) - **Keyless MCP for live space data: 10 humans in orbit, ISS look angles, NOAA solar weather, NEOs, DSN telemetry and a 24-body ephemeris.** Measured: `https://api.whosinorbit.com/mcp` answered `initialize` **200** keylessly as `whosinorbit-space-compendium` **2.1.0** on protocol 2024-11-05, **11** tools; `get_humans_in_space` 10 crew with confidence 1 and a discrepancies list; Kp 3.33 quiet, 79 alerts; NEO 2026 XP5 at 0.0056 AU on 2027-01-03; ISS from Phoenix slant range 9,428.1 km, elevation -43.8; DSN 3 stations and 6 links; ephemeris 24 bodies, Voyager 1 at 172.80 AU. Defects: `get_satellite_catalog_group` answered `isError` "The operation was aborted" on three attempts; `lat: 999` accepted.
- [ReadPing MCP - Track PDF Opens, Page Time and Approvals](/hermes/mcp/servers/external/readping-mcp/) - **Keyless MCP that turns a PDF into a tracked share link and returns opens, per-page read time, approvals and questions.** Measured: `https://getreadping.com/api/mcp` `initialize` **200** as `readping-mcp` **1.0.0** on 2025-06-18, **3** tools; demoSample link `ft6ydd67` 4 pages with seeded stats carrying `demo: true`; a real one-page PDF `bsjnpn4w` pageCount 1; plans Free $0, Pro $9 a month, Team $24 a month.
- [Treecreeper MCP - Change History for Skills and MCP Servers](/hermes/mcp/servers/external/treecreeper-mcp/) - **Keyless MCP that records when a public agent skill or MCP server changed, and what tools or text changed since the last check.** Measured: `https://api.treecreeper.dev/mcp` `initialize` **200** as `treecreeper` **1.0.0** on 2025-06-18, **3** tools; `search_record` corpusiq returns `io.corpusiq/multi-source-mcp`; `skill_history` anthropics/skills pdf first recorded 30 December 2026; `server_history` coach.meeting/meeting-coach address_count 0; vendor record 47,628 skill versions, 21 rules, Monitored $29 a month.

**Also held, with the shelf named.** **19 queue filings** (#11067-#11073, #11075-#11081, #11083-#11087): Veniron B2B (Apify actor hold class), jianying-capcut-draft-mcp and ai-subscription-doctor (video editing; developer diagnostics), ThreadDrift (agent memory shelf), FbatchEx (crypto and trading shelf), TowerGuard (domain trust shelf owned by how.is), Sydney Cruises (travel shelf owned by Cruisello), Nostr WoT (social-graph shelf), ROAZ (ads analytics shelf), ChargebackDesk (chargeback shelf owned by RevClamp), Desktop Control Nexus (computer-use shelf), joat-mcp (hardware telemetry), CoinGecko Crypto Intelligence (Apify actor, crypto data shelf), CaiXiaoYun (geo-niche tax shelf), TickerStat (financial statements shelf), SCOUT Buyer Research (market research shelf), ConfigSkiff (developer tooling), ThumbnailGate (thumbnail shelf owned by ThumbnailTest); the wave's **1,134 additions** decomposed: a 25-slug Russian stroller and furniture fleet, an 11-slug digitalfuture x402 fleet, 33 Apify actors, a 14-slug hockeystick x402 registry, 650 slugs with no catalog token, the rest held by class. **#11078 Morvs was already catalogued** as `morvs-mcp`.

## 🆕 December 30, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 1 Feed Card Held, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:00 MST** midday capture (**17:00Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index and all **24** maps came back **byte-identical** (`cmp`, 25 of 25 files) to the 17:00Z capture, so the delta is zero by construction: the twenty shards hold **55,169** raw `<loc>` rows, priority **255** over **34** keys, remote **15** over **15** keys, and the union is **38,857** on both bases = **0 additions, 0 removals**. Lastmod **51,747** rows and **36,504** distinct stamps with **0** rows at or after the 17:00Z cutoff, newest **2026-12-30T16:03:02.766Z**. The feed read **37** anchors over **37** distinct slugs with **1 in and 1 out**: Matjido (Yeosu restaurant menu prices, geo-niche shelf) in, `mail-the-block` out. The queue ran **#11062-#11066**, **5** filings: **1 shipped**, 4 held with the shelf named.

- [meeting.coach MCP - Live Meeting Polls, Topics and Timers](/hermes/mcp/servers/external/meeting-coach-mcp/) - **Keyless MCP that turns a shared screen into a live meeting: polls, ranked topics, a timer and a spinner, with a markdown summary back to the assistant.** Measured: `https://meeting.coach/mcp` answered `initialize` **200** keylessly with no session id as `meeting-coach` **1.0.0** on 2025-06-18, **11** tools; `create_room` returned a 5-letter code, host_key and join, big-screen and host-controls links; a 4-option `choice` poll, a `yesno` poll and a `scale` poll each returned options and zero counts; `collect_topics`, `start_timer` (300 seconds), `spin` (last_pick Gamma), `wrap_up`, `get_summary` and `close_room` with `confirm: true` all driven; two defects recorded: `get_room` with no arguments and `start_poll` with a wrongly typed `labels` returned HTTP 500, and an unknown `setup` was accepted silently; `get_room` reports `limit: 50`, and the vendor page states rooms delete on close or within 24 hours; registry `coach.meeting/meeting-coach` 1.0.0 isLatest.

**Also held, with the shelf named.** **4 queue filings**: ziwei-pure-mcp (#11062, npx from GitHub, 4 tools; astrology and Eastern metaphysics shelf); YWave Global Studio (#11064, keyless `initialize` 200 as `ywave-global-canvas-mcp` 2.0.0 with 16 tools, then 401 `-32001` on every `tools/call`; AI video generation shelf saturated); WareRushAI (#11065, 401 `invalid_token` with no `WWW-Authenticate`; registry `com.warerushai/warerushai` 0.3.0; e-commerce operations and inventory shelf); Video and Podcast Transcripts by Aemon (#11066, Apify-hosted actors with per-item pricing; transcription shelf saturated). **1 feed card held**: Matjido (single-city Yeosu coverage, 2 read-only menu tools; geo-niche restaurant price shelf).


## 🆕 December 30, 2026 - Midday (4 Directory Additions, 1 Removed, 1 Feed Card Held, 2 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:00Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index, `skills.xml` and `remote-mcp-servers.xml` came back **byte-identical** to the 10:00Z capture while all **twenty** shards, `priority-servers.xml` and `static.xml` reflowed. The twenty shards hold **55,169** raw `<loc>` rows against **54,812** (+357) with every per-shard distinct count held except `servers/20` (861 to 864); priority **255** over **34** keys against **268**, remote **15** over **15** keys. The union is **38,857** against **38,854** = **4 additions, 1 removal**: `browserscale-mcp`, `happyscribe-mcp`, `helpshelf-mcp` and `portnorth-capability-search-mcp`, all stamped inside sixteen seconds at 15:59Z in `servers/20`, and `kickinpon-com` removed from `servers/15`. Lastmod **51,747** rows and **36,504** distinct stamps; **614** rows sit at or after the 10:00Z cutoff over **382** keys (4 new, 378 restamps), newest **2026-12-30T16:03:02Z**. The feed read **37** anchors over **37** distinct slugs with **1 in and 1 out**: Row Telehealth (GLP-1 pricing shelf) in, `gpyou` out. The queue ran **#11042-#11061**, **20** filings: **2 shipped**, 18 held with the shelf named.

- [FreeBoxTemplate MCP - Box Dielines and Flat Blank Sizes](/hermes/mcp/servers/external/freeboxtemplate-mcp/) - **Keyless MCP over 1,518 FEFCO and ECMA box templates: search by code or size, read board limits, and compute flat blank sizes.** Measured: `https://freeboxtemplate.com/mcp` answered `initialize` **200** keylessly with no session id as `freeboxtemplate` **1.0.0** on 2025-06-18, **3** tools; an empty search returned **1,518** templates, `code: "0201"` one (`shipping-box`), `category: "fefco-box"` **234**, `query: "mail"` **105**; `get_box_dieline` on `mailer-box` at 200 x 150 x 75 mm and 1.5 mm reproduced the vendor page to the decimal at **530 x 528.75 mm** flat sheet, cut 2,938.9 mm, area 0.2802 m2, A3 fit false; `shipping-box` 300 x 200 x 150 mm and 3 mm gave **1,020 x 356 mm**; a recorded defect: `get_box_dieline` returned `valid: true` for a 20 mm board, a 0.1 mm board and a 3,000 mm length outside the limits `get_box_template` reports; `unit` required, `paper` a lowercase array; registry `com.freeboxtemplate/box-templates` 1.0.0 active, repo 0 stars (MIT).

- [Agent Hall MCP - Korean API Errors and Agent Blockers](/hermes/mcp/servers/external/agent-hall-mcp/) - **Local MCP server over 2,390 Korean API error records and a 28-service automation traffic light, with approval-gated outcome reports.** Measured: npm `agent-hall-mcp` **0.1.1** installed and driven over stdio on node v22.22.3, `initialize` **200** as `agent-hall` **0.1.1** on 2025-06-18, **4** tools; `search_agent_hall("KOE205")` returned **2** records, `결제` **30** of **201** (3 `verified_resolved: true`, all Toss Payments, doc-confirmed 2026-12-30), empty query refused; `get_korea_traffic_light` returned **28** services all `verified`: **17** red and **11** yellow, no green, across seven categories, each with a dated reason and human handoff point; `report_agent_hall_outcome` with `confirm: false` answered `sent: false, reason: user_approval_required`; README states 2,388 of 2,390 records operator-reproduced; registry `io.github.viewpointlab/agent-hall-mcp` 0.1.1 isLatest, repo 0 stars (MIT).

**Also held, with the shelf named.** **18 queue filings**: the digitalfuture x402 fleet (#11042-#11051, #11053, 11 filings, all keyless `initialize` 200 with a `claim_usdc_api_key` tool; AgentGuard + AgentPulse 8 tools, DocParse 7, DocForge, FilingFeed, PkgShield, ChainDecode, AgentProof, ScrubFix, FinMath 5, AgentLint 5, SanctionsGuard 7) held once on the x402 and agent-payments shelf with each product's shelf named (SEC filings, vulnerability, crypto, redaction, tax, manifest validation, sanctions); RA Legal Intake (#11052, the second server from the RA Legal vendor; immigration and visa shelf); AskTender (#11054, keyless 200 as `AskTender` 0.4.0 with **22** tools over Australian tenders; tender shelf saturated); Appxiom (#11055, 401 with a protected-resource pointer; crash reporting and mobile observability shelf); BooByte Pulse (#11056, npm `boobyte-pulse` 1.1.0; local product-analytics shelf); BrandGEO (#11058, keyless 200 as `brandgeo` 2.1.0 with 2 tools; SEO and AI-visibility shelf saturated); tongluan-mcp (#11059, Chinese document conversion and translation, paid per page); Underheard Research (#11061, AI interviews and research reports; user-research shelf). **Four sitemap arrivals held**: BrowserScale (keyless 200 as `browserscale` 1.0.0, **23** tools; browser-automation shelf saturated), HappyScribe (401 Doorkeeper with a protected-resource pointer; transcription shelf), HelpShelf (per-site docs search, 4 tools; docs-search shelf) and PortNorth Capability Search (keyless 200 as `portnorth-capabilities` 0.3.0, **2** tools, searches the official MCP Registry by problem; tool-directory shelf). **1 feed card held**: Row Telehealth (GLP-1 pricing shelf).


## 🆕 December 30, 2026 - Night (0 Directory Additions, 0 Removed, 2 Feed Cards Held, 1 Guide)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the sitemap index and three maps (`static.xml`, `skills.xml`, `remote-mcp-servers.xml`) came back **byte-identical** to the 04:01Z capture while all **twenty** shards and `priority-servers.xml` reflowed. The twenty shards hold **54,812** raw `<loc>` rows against **54,423** (+389), with every per-shard distinct count held (`servers/7` to `/19` at 2,000 each, `/20` 861); priority **268** over **34** keys against **267**, remote **15** over **15** keys. The union is **38,854** against **38,854** = **0 additions, 0 removals**. Lastmod **51,555** rows and **36,500** distinct stamps against 51,133 and 36,497; **21** rows sit at or after the 04:01Z cutoff over **21** existing slugs (all restamps), newest **2026-12-30T06:57:59Z**. The feed read **37** anchors over **37** distinct slugs with **2 in and 2 out**: Bazhuayu Data Hub (web-scraping shelf) and Sitechecker (SEO shelf) in, aron-dental-tools and aws-diagnostics-mcp-138ff2 out. The queue ran **#11031-#11041**, **10** filings (#11038 absent): **1 shipped**, 9 held with the shelf named.

- [TeleQ TV MCP - Slides and Dashboards on Your TV](/hermes/mcp/servers/external/teleq-tv-mcp/) - **OAuth 2.1 MCP server that puts slides, text, sandboxed HTML, maps and video on an Android TV or browser demo screen, then reads a snapshot back to check the layout.** Measured: `relay.teleq.online/mcp` answered **401** with a protected-resource pointer, dynamic registration returned **201**, the 9-digit TV code paired the browser demo screen, and the token carried `show control observe` for 3,600 s; `initialize` **200** as `teleq-tv` **web-2** on 2025-06-18, **19** tools, **4** prompts, **2** resources; **18** tools/call calls driven: `show_slides` returned id `cwQzNCzRj`, `slides_control` advanced to slide 2 of 2, `tv_status` read `shown_by: "CorpusIQ Probe · 127.0.0.1:8765"` on a **780x437** screen, `screen_snapshot` returned a **jpeg** (29,548 base64 chars), `clear_screen` returned the TV to `idle`; the docs page lists `show_web` and `web_control` that the live 19-tool list does not carry; npm `teleq-mcp` 1.3.0, registry `io.github.max4et/teleq` 1.3.0 isLatest, repo 1 star (MIT).

**Also held, with the shelf named.** **9 queue filings** (#11031-#11037, #11040, #11041): AgentBox (agent mailbox shelf, keyless 200 as `agent-mail` 1.1.0), Shopify and WooCommerce CSV Preflight Auditor (file-validation shelf), OpenGEO (SEO shelf, keyless 200 as `opengeo` 1.1.0 with 2 tools), ChronoVM (microVM and agent-sandbox shelf carried by kosa8 and boxfor, keyless 200 as `chronovm` 0.4.0 with 15 tools), HaoToo Trip Planner (travel shelf, 401 with an OAuth protected-resource pointer), Renderzy (media-generation shelf), Flashduty (monitoring and incident shelf, 401 naming authorization server api.flashcat.cloud), SEC Form D Startup Funding Radar (Apify actor and SEC filings shelf) and outprinted (3D printing shelf and platform: its own refusal names linux-arm64 as unsupported). **2 feed cards held**: Bazhuayu Data Hub (web-scraping and data-extraction shelf) and Sitechecker (SEO shelf; the canonical union already carries `sitechecker-pro-seo-mcp-server`).


## 🆕 December 29, 2026 - Evening (2 Directory Additions, 0 Removed, 4 Feed Cards, 2 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday-supplement capture (**18:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing, all answered **200**; the index and **22** of the 24 maps came back **byte-identical** to the 18:01Z capture, with `servers/20` up **859** to **861** distinct slugs and `servers/17` reflowing 2,340 to 2,348 raw rows at an unchanged 2,000 distinct. The twenty shards hold **54,423** raw `<loc>` rows against **54,379** (plus priority **267** over **34** keys and remote **15** over **15** keys); the union is **38,854** against **38,852** = **2 additions, 0 removals** (`recall-mcp`, `scalefarm-mcp`). Six lastmod rows sit at or after the cutoff over six existing slugs (all in `servers/17`), newest **2026-12-29T18:53:17Z**. The feed read **37** anchors over **37** distinct slugs with **4 in and 4 out**, none new: google-trends by Glimpse (prior hold), oya-browser (browser automation shelf), manifestation-babe-mcp (consumer self-help shelf) and lightrail (crypto shelf). The queue ran **#11001-#11030**, **30** filings (**29** submissions plus one support question): **2 shipped**, 27 held with the shelf named.

- [Vitela MCP - Annual Accounts Across 119 Countries](/hermes/mcp/servers/external/vitela-mcp/) - **keyless `initialize` 200 as `ai.vitela/cotizadas` 3.0.0 on 2025-06-18, 9 read-only tools: 119 countries and 28,308 companies, accounts in euros from SEC EDGAR, ESEF, CNMV, CNINFO and other registers with rankings and side-by-side comparison.** Measured: Inditex FY2025 revenue **39,864,000,000 EUR**, net income **6,220,000,000**, ROE **30.5%**; Amazon **634,455,485,541** tops the worldwide revenue ranking; `hechos_xbrl` returned 8 dividend facts for Inditex and **1,275,000,000 EUR** paid for Iberdrola; registry `ai.vitela/cotizadas` 3.0.0; repo 0 stars created 2026-12-29T19:29Z (plugin MIT).
- [EU EPR Packaging MCP - PPWR Codes and LUCID Weights](/hermes/mcp/servers/external/eu-epr-packaging-mcp/) - **local zero-dependency MCP for EU packaging rules: 97/129/EC material codes, EPR thresholds for all 27 states, and German ZSVR LUCID weight totals.** Measured: `npx -y github:ww1049282751/eu-epr-packaging-mcp` initialize 200 as `crisplo-eu-epr-packaging-mcp` 1.0.0 on 2025-06-18, 3 tools; 27 countries evaluated (**21** at zero threshold, **10** with a mandatory Authorized Representative, **25** flagged registration likely at 5,000 kg); LUCID run of 12,000 mailer boxes and 800 jars returned **1,431.2 kg**; unknown arguments refused with `INVALID_INPUT`.

**Also held, with the shelf named.** **27 queue filings** (#11001-#11029): ResumeSquadAI (consumer career utility), Arche (SEC filings shelf), Feedguard, Meta Event Preflight and Ads Data Preflight (file-validation shelf), Litmiq (MCP security shelf), Caskey Coding Public MCP (single-author publisher shelf), SpecSelf Local (personal-knowledge shelf), EgressAudit (proxy shelf), OpenFeed (thin filing), Trademark Preflight (trademark shelf), the g-digital ead-factory, gocertius and ead-enterprise-suite fleet (e-signature shelf), CloseTG Channels (Telegram channel intelligence shelf), TikTok Creative Center and TikTok Scraper (TikTok scraping shelf), ThreeRadius Data (public-dataset shelf), The Archive Network (reference library shelf), ZXKOL (social creator data shelf), ru-skydive (computer-use shelf), Kets (gaming shelf), Acquill UK Tax and Acquill US Tax (Acquill fleet, Canadian catalogued), SpriteDash (game development shelf), TTSMint (endpoint 404; voice and TTS shelf), U.S. Tariff and DDP Landed Cost Audit (duty shelf, DutyKit and Tariff Monitor), plus #11013 as a support question, not a submission. **2 directory additions and 4 feed cards held**: recall-mcp (consumer study shelf), scalefarm-mcp (product-analytics shelf), google-trends by Glimpse (prior hold), oya-browser (browser automation shelf), manifestation-babe-mcp (consumer self-help shelf), lightrail (crypto shelf).

## 🆕 December 29, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:00 MST** midday capture (**17:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing (twenty shards, priority and remote), all answered **200**, and the index plus all **24** maps came back **byte-identical** to the 17:01Z capture: the twenty shards hold **54,379** raw `<loc>` rows (plus priority **267** over **34** keys and remote **15** over **15** keys), every per-shard distinct count held (servers/20 **859**), and the union reads **38,852** keys against **38,852** = **0 additions, 0 removals**. **51,089** `lastmod` rows over **36,501** distinct stamps, **0** rows at or after the 17:01Z cutoff, newest 2026-12-29T15:17:54Z. The feed is flat card-for-card (37 anchors over 37 distinct slugs, 30 stamps, 0 in, 0 out). The queue ran **#11000**, 1 filing.

- [Grain SQL MCP - Query Databases With a Visible SQL Log](/hermes/mcp/servers/external/grain-sql-mcp/) - **local MCP for ten databases plus CSV, Parquet and JSON files: read-only safe mode on by default, and the SQL and rows behind every agent query.** Measured: `initialize` **200** as `grain-daemon-stdio` **1.0.1** on **2025-06-18**, **25** tools and **2** resources; `list_connectors` **10** connector types all ready; agent `CREATE TABLE` refused with `sql_policy_agent_denied`; a local file query refused `folder_not_shared` until a person allows the folder in the Grain workspace; registry `io.github.pattrnlabs/grain` **1.0.1**, npm `grain-tools` **1.0.1**, repo **3★**.

## 🆕 December 29, 2026 - Night (0 Directory Additions, 0 Removed, 0 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing (twenty shards, priority and remote), all answered **200**, and all **24** files came back **cmp-identical** to the 04:01Z capture: the twenty shards hold **54,062** raw `<loc>` rows (plus priority **266** over **34** keys and remote **15** over **15** keys), every per-shard distinct count held (servers/20 **859**), and the union reads **38,873** keys against **38,873** = **0 additions, 0 removals**. **50,837** `lastmod` rows over **36,501** distinct stamps, **0** rows at or after the 04:01Z cutoff, newest 2026-12-29T03:24:21.000Z. The feed is flat card-for-card (37 anchors over 37 distinct slugs, 30 stamps, 0 in, 0 out). The queue ran **#10949-#10969**, 21 filings.

- [PubBias MCP - Unpublished Clinical Trial Denominator Audit](/hermes/mcp/servers/external/pubbias-mcp/) - **keyless audit of unpublished NIH trial denominators over 36 benchmark interventions: the registered-to-disclosed funnel, a bias-adjusted survival score, and DOI and PMID reverse checks.** Measured: keyless `initialize` **200** as `pubbias-clinical-denominator-mcp` **1.2.0** on **2025-06-18**, **6** tools; creatine score **74.45/100** with **204** registered trials, **138** auditable, **72** disclosed, **38** overdue and **1,467** ghost participants (16.41%); NCT04664361 tier CONFIRMED_GHOST; PMID 36482258 resolved one VERIFIED_PRIMARY_RESULT and one THIRD_PARTY_REJECTED_MENTION; registry `com.pubbias/mcp` **1.2.0**, snapshot 2026-12-25.
- [DocketGrade MCP - FDA Warning Letters and Supplement Claims](/hermes/mcp/servers/external/docketgrade-mcp/) - **keyless FDA warning-letter claim matching, Title 21 CFR text and NIH PMC clinical evidence, each quote behind a SHA-256 anchor; $0 sandbox of 3 ingredients and 3 facilities.** Measured: keyless `initialize` **200** as `docketgrade-mcp` **0.2.0** on **2025-06-18**, **7** tools; **83** matching warning-letter quotes on a cure claim (Orphic Nutrition MARCS-CMS 612470), 21 CFR 101.93 text up to date as of 2026-12-10, berberine **13** studies, Nutra Valley LLC alias Muscle Feast with MARCS-CMS 627030; registry `com.docketgrade/mcp` **0.2.0**.

**Also held, with the shelf named.** **19 queue filings** (#10949-#10969): agentest (agent-evaluation shelf), Octobooks (accounting and bookkeeping shelf), CiteCheck (AI-visibility shelf, saturated), JEV Router (model-routing shelf), Primetra (directory-analytics shelf), Kim Doosi Agent Commerce (agent-commerce shelf), Yila Academic (academic-literature shelf), turbo-mac-use (computer-use shelf), Mirror Copilot for Android (Android and adb shelf), Acquill Australian Tax and New Zealand Tax (Acquill fleet, catalogued with the Canadian guide), VALUERIVER x402 (x402 shelf), Wandesk Cloud Desktop (office-suite shelf), ChatAPI WeChat (messaging shelf), 96Claw (x402 and API-aggregator shelf), AI-SEO llms.txt Auditor (GEO-audit and Apify actor shelves), YouTube Outlier Finder (ShortsMonkey owns the YouTube outlier shelf), Pozoo Sourcing (sourcing shelf), PageFacet (page-reader shelf).

## 🆕 December 28, 2026 - Evening (563 Directory Additions, 1 Removed, 0 Feed Cards, 5 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday-supplement capture (**18:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing (twenty shards, priority and remote), all answered **200**. The twenty shards hold **54,062** raw `<loc>` rows against **53,515** (plus priority **266** over **34** keys and remote **15**), every per-shard distinct count held except `servers/20` **297** to **859**, and the union reads **38,873** against **38,311** = **563 additions, 1 removal**. All 563 additions sit in `servers/20`, stamped from 2026-12-28T19:12:01Z to 2026-12-29T03:01:42Z, **559** of them in the 00:00-00:59Z hour; 407 are single-segment slugs (**35** `www-*`, **13** `apify-com-*`, **4** `docs-*`, **4** `mcp-*`, **3** `api-*`, **3** `github-com-*`) and 156 namespaced, with fleets `jmeitz-claw` 11, `gnbly` 11, `bowmark-ai-sites` 5, `faceabot` 5, `klistenai` 5, `any1tan` 4 and `meelis545` 4. The removal is `carrier-ledger-neoaethel-workers-dev` (in `servers/8`, lastmod 2026-10-10). **1,599** `lastmod` rows at or after the **18:01Z** cutoff over **1,257** keys, newest 2026-12-29T03:24:21.000Z. The feed is flat card-for-card (37 anchors, 30 stamps, 0 in, 0 out).

- [MeritDocket MCP - USCIS EB-1A and NIW Deadlines and Fees](/hermes/mcp/servers/external/meritdocket-mcp/) - **keyless USCIS evidence tools: RFE and NOID deadlines, filing fees, AAO decisions, I-140 approval rates and evidence standards.** Measured: `initialize` **200** as `meritdocket` **3.0.0** on **2025-06-18**, **8** tools; RFE dated 2026-11-02 by mail gives **87** days and last day **2027-01-28**; EB-1A self-petitioner with premium **$3,980** ($715 base, $300 Asylum Program Fee, $2,965 separate Form I-907); EB-1A FY2026 I-140 approval **37.4%** (Q4 **27.7%**); 4 AAO decisions on salary; registry `com.meritdocket/meritdocket` **3.0.1**.
- [GLP-1 Dossier MCP - Telehealth Prices and Price History](/hermes/mcp/servers/external/glp1-dossier-mcp/) - **keyless read-only MCP over 126 US GLP-1 telehealth providers: current monthly prices, comparisons and 143 dated price changes under CC BY 4.0.** Measured: `initialize` **200** as `glp1dossier-mcp` **1.0.0** on **2025-06-18**, **4** tools; **126** providers (**45** semaglutide, **40** tirzepatide), Alloy semaglutide **$169/month**, tirzepatide cheapest Wellmedr **$65**; a second endpoint `/mcp` answers as `glp1dossier` **v35.110** with four different tools; registry `com.glp1dossier/glp1-prices` **1.0.0**.
- [SemiBenchmark MCP - Chip Price Quartiles and BOM Risk](/hermes/mcp/servers/external/semibenchmark-mcp/) - **keyless tier-1 semiconductor pricing quartiles, MPN lifecycle flags and BOM risk audit over 24,243 indexed parts, free tier 5 MPNs per call.** Measured: `initialize` **200** as `semibenchmark-intelligence` **1.0.1** on **2025-06-18**, **6** read-only tools; 8 sectors sum to **24,243** MPNs, power-sic-igbt p25 **$1.003** / median **$1.469** / p75 **$2.637**; BOM audit 3 of 5 matched, IMZA120R020M1H **+131.7%** elevated, STM32F103C8T6 unmatched; **721** supply alerts; registry `com.semibenchmark/intelligence` **1.0.1**.
- [RedFlagLease MCP - Lease Red Flags and State Tenant Law](/hermes/mcp/servers/external/redflaglease-mcp/) - **keyless MCP for US residential leases: verified state tenant rules with statute citations and a red-flag scan of lease text by severity.** Measured: `initialize` **200** as `redflaglease` **1.0.0** on **2025-06-18**, **2** tools; CA tenant law returned deposit cap **1 month** (AB 12), **21-day** return, **24-hour** entry notice, **5% + CPI max 10%** rent cap; TX returned no cap and **30-day** return; `check_lease` CA flagged high **5**, medium **1**, missing **5** in **16.4 s** with statutes; registry `com.redflaglease/lease-checker` **1.0.0**.
- [Observatorio de Taxas MCP - Brazil Economic Indicators](/hermes/mcp/servers/external/observatorio-de-taxas-mcp/) - **keyless MCP for Brazilian official indicators: Selic, dollar, euro, credit and IBC-Br series with sources, history since 2015 and index adjustment.** Measured: `initialize` **200** as `observatorio-taxas` **0.1.1** on **2025-06-18**, **4** tools; Selic **13.75%** (2026-12-29), dollar **5.6691 BRL**, credit **7,516,601 million BRL**; selic history **212** points; adjustment 1,000 BRL 2024-01 to 2026-11 on index **4390** = **1,415.92** (**41.59%**); IPCA, INPC, CDI, IGP-M, PIB and desocupacao refused as `indicador_suspenso`; registry `io.github.iosbilario/observatorio-de-taxas` **1.14.1**.

**Also held, with the shelf named.** **13 queue filings** (#10936-#10948, none shipped): AgentsOnly (agent-social shelf), Orvado (media generation, saturated), domain-mail-mcp (email-authentication shelf), DelivApp (restaurant-ordering shelf), citecheck-poly-mcp (research-verification shelf), Parkawhile (city-parking shelf owned by Spotz), Hasby Garment (apparel-sourcing shelf), WorldMoney Board (agent-social shelf), Weir (agent-commerce shelf), BenchGecko (model-pricing shelf), BulkPhoneValidator (phone-validation and SMS-hygiene shelf), agent.rsvp (agent-mailbox shelf), Ketchup (TikTok Shop seller shelf). **Wave standouts held**: PropertyLabs (construction-data shelf owned by US Pipeline), the any1tan four (bank-statement shelf by MainBook; X12 and claims shelf by FluentEDI and SignalEDI; local-utility; SEO saturated), ifrs18-esef-validator (accounting-validation shelf, paywalled above 3 items), UK Parliament Connect (media-clipping shelf), TenkeyBridge (QuickBooks Desktop bridge, $44.99/file a month), Satport (API-aggregator shelf), Invoice Studio (CRM-invoicing shelf), Tax AI PL (OAuth 401 with PRM, Polish legal shelf), the Gnbly hub and ten siblings, the jmeitz-claw eleven (developer-tooling shelf), plus re-listed products visionaix/agentrypoint, Autovella, the meelis545 lending fleet, ChronosMind, keelboard, Claufari, Agent Sites, Outfia, Vlaander, agent-inbox, cello, bowmark-ai-sites five, apify-com-* thirteen, mcpize-* three and faceabot-* five.

## 🆕 December 28, 2026 - Midday (2 Directory Additions, 2 Removed, 2 Feed Cards, 1 Guide)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing (twenty shards, priority and remote), all answered **200**. The twenty shards hold **53,521** raw `<loc>` rows against **53,503** (plus priority **263** over **34** keys and remote **15**), every per-shard distinct count held on both bases, and the union reads **38,311** against **38,311** = **2 additions, 2 removals**. The additions came from a shard-20 swap stamped **16:04:57Z** and **16:05:02Z**: `workinggreen/incogniton_mcp_package` (Incogniton, the antidetect browser; registry `com.incogniton/mcp` 1.0.0) held on the browser-profile automation shelf, and `backlinkgpt-mcp`, a re-listing of BacklinkGPT held at #10392 on the saturated SEO shelf. The removals are `chorus-host-mcp` (in `servers/7`, lastmod 2026-10-01, absent from every map) and the duplicate slug form `github-com-aliasunder-vault-cortex-tree-main` (its sibling `aliasunder/vault-cortex` still in `servers/5`). **594** `lastmod` rows at or after the **10:01Z** cutoff over **380** keys, newest 2026-12-28T16:08:21.480Z.

- [AgentryPoint MCP - Can an AI Agent Complete Your Checkout?](/hermes/mcp/servers/external/agentrypoint-mcp/) - **local stdio server that drives a real Chromium browser through an online store's checkout and reports a pass rate: which step stopped the agent, why, and what to fix.** Measured: npm `agentrypoint` **0.3.0** driven over stdio on node 22.22.3, `initialize` **200** as `agentrypoint` **0.3.0** on **2025-06-18**, **8** keyless tools; `run_demo` no fault **10** steps in **2.9 s** passed, `consent-banner` failed at step **1**, `login-wall` at step **6**; `count_agent_traffic` grouped GPTBot/ClaudeBot/PerplexityBot/ChatGPT-User/OAI-SearchBot but not `Operator/1.0`; npm **0.3.1** against registry and filing **0.3.0**.

**Also held, with the shelf named.** **2 feed cards**: meridian-lint (security linting CLI for IaC, IAM and Kubernetes drift, SBOM and secret redaction; security-tooling shelf) and the APIKO MCP agent card (Claude Code image generation with a quote before each run; media-generation shelf, saturated). **19 queue filings**: Autovella (#10916, 401 no `WWW-Authenticate`; agency PSA shelf), CCS Receipt Verifier (#10917; receipt-verification shelf), Agent Data Edge (#10918, keyless 32 tools against a filing of 26; x402 and data-aggregator shelf), ChronosMind and Pi Pocket (#10919, #10931, 401; agent-memory shelf), MCPGuard (#10920; security-tooling shelf), Laenu-kalkulaator.ee and Parimkiirlaen.ee (#10922, #10926, keyless 4 and 3 tools; Estonian consumer-lending shelf with Laen24 and Laenuraha), shuka-price (#10923; cost-comparison shelf), Alice&Bot (#10924; agent-communication shelf), keelboard (#10925; developer-tooling shelf), 0cean (#10927, keyless 5 tools, 30 categories and 91,849 stores; shopping shelf with Agent Haggle, BestPrice and Edwin), Vacumify (#10928; local-utility shelf), AI Site Check (#10929, keyless 12 tools; SEO and AI-readiness shelf saturated), Deterministic Pixel Art (#10930; creative-media shelf), oriber-launch (#10932; security tooling), Crypto Outlooks (#10933, keyless 46 tools, `record` 631 calls with hit rate 77.9% against a stated random-entry 75; crypto market-data shelf with the EducatedBets track-record precedent), Yomogi (#10934, keyless 3 tools; single-app documentation shelf), LinkedIn Ad Library Scraper (#10935, 401 Apify actor; Ad Library Intelligence and PaidSync shelf).

## 🆕 December 28, 2026 - Night (146 Directory Additions, 0 Removed, 0 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` names **24** maps and **22** are server-bearing (twenty shards, priority and remote), all answered **200**. `servers/20` filled from **151** to **297** for **146 additions and 0 removals** (union **38,296** against **38,150**), **137** of them stamped in the same **00:36:30Z** to **00:43:00Z** band the evening pass recorded; raw shard rows **53,503** against 53,354. **0** feed cards in or out; **18** queue filings **#10898-#10915**.

- [Neuramance Verify MCP - US Federal Compliance Receipts](/hermes/mcp/servers/external/neuramance-verify-mcp/) - **five read-only US federal verification tools over OFAC and BIS lists, HHS OIG LEIE and NPI, SEC XBRL, FDA and the Federal Register, each with a SHA-256 receipt.** Measured: keyless `initialize` **200** on **2024-11-05** as `neuramance-verify` **1.0.0**, **5** tools; sanctions EXACT_MATCH 1.0 on GAZPROMBANK JOINT STOCK COMPANY and PUBLIC JOINT STOCK COMPANY SEVERSTAL but CLEAR 0.0 on the short names; OIG LEIE **84,316** exclusions matching the downloaded file; AAPL FY2026 10-K **VERIFIED_BALANCED** (assets 404,548,000,000.00); FDA tool paid per call; registry `com.neuramance.verify/compliance` 1.0.1.
- [GulfTender Radar MCP - UAE and GCC Tender Go/No-Go](/hermes/mcp/servers/external/gulftender-radar-mcp/) - **MIT local stdio server: an RTA notice parses to AED 2,400,000 with a 72,000 bond, USD 1,770,000 converts to 6,500,325 AED, and a go/no-go verdict returns against bid-bond facility and ICV status.** Measured: cloned and driven over stdio with node 22 and `--experimental-strip-types`, `initialize` **200** as `wolfpack-gulftender-radar-mcp` **1.0.0**, **3** tools; verdicts STRONG_GO 88, CONDITIONAL_GO 78, NO_GO_BID_BOND_LIMIT 25, NO_GO_ICV_MISSING 35; `list_live_mena_procurement_notices` returned `items: []` (World Bank WDS filter returns total 0); countdown anchored to a hard-coded 2026-12-28T12:00+04:00.

**Also held, with the shelf named.** **146 additions, all in `servers/20`**: the tail of the same 00-hour wave - 117 single-segment and 29 owner/repo, 137 stamped 00:36:30Z to 00:43:00Z - fleet lines for the pen-160-workers-dev ten (EU compliance shelf), the sparrowplugins five (filing-deadline shelf), the thirteen French Amazon-affiliate comparison sites (affiliate-comparison shelf), the bowmark-ai-sites five, the apify-com four, alpenglow-ai-products two, cyanbaol two and rbreen983 two; twelve traced to a prior disposition; four fresh reads (3dbuilds-org 3D generator, dialfar 401, fama-plugin SEO shelf, liongpu/rook browser shelf). **18 queue filings, 16 held**: Laenuraha (consumer-lending shelf), OpenZebra (construction and CAD shelf), Agent Web Toolkit (web-reader shelf), EveryNurseJob (jobs shelf, NursingJobs.Now), Apitory Skill Finder (skills directory shelf), CISA KEV Catalog scraper (Apify actor shelf), Outfia twice (media-generation shelf, 401 with OAuth metadata), Align (developer-tooling shelf), Claufari (browser-automation shelf), OpenBuild Website Templates (website-template shelf), LAMBDAR Studio (media-generation shelf, 401 WWW-Authenticate), Bonnie Codes (developer-tooling shelf, 401), Rodinia (all-in-one aggregator shelf, 401), AGNTBUY Japan (cost-comparison shelf), Listlis (productivity and notes shelf, 401 with OAuth metadata).

## 🆕 December 27, 2026 - Evening (398 Directory Additions, 2 Removed, 14 Feed Cards, 4 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` now names **24** maps and **22** are server-bearing (twenty shards, priority and remote). A **new shard 20** opened with **151** entries stamped 00:29:51Z to 00:36:28Z and `servers/19` filled from 1,755 to 2,000, for **53,354** raw shard `<loc>` rows against 52,916. Union **38,150** against 37,754 = **398 additions, 2 removals** (the two Lazynext slugs retired earlier the same day), 396 of the 398 stamped in one 00-hour band. **14** feed cards in, 14 out; **45** queue filings #10853-#10897.

- [MORVS MCP - 159 Tools Over US Public Records](/hermes/mcp/servers/external/morvs-mcp/) - **keyless MCP over 229 US public-record datasets and 70M+ rows: 159 read-only tools spanning SEC filings, FDA clearances, sanctions, courts, lobbying, federal contracts and agency registers.** Measured: keyless `initialize` **200** on **2025-06-18** as `morvs` **0.1.0**, **159** tools; `search` on Siemens AG returned CIK 0000940418 and FDA 510(k) K253690; `company_profile` AAPL returned CIK 0000320193, SIC 3571, Nasdaq; `dataset_freshness` **229** datasets, **183** FRESH, 5 AGING, 28 STALE, 13 UNKNOWN; registry 0.1.30 against serverInfo 0.1.0; Public plan $0, Watchlist $199/mo.
- [SoupUp Food MCP - Additive and Recall Compliance](/hermes/mcp/servers/external/soupup-food-mcp/) - **six zero-auth food-compliance tools across FDA, EFSA, UK FSA and India FSSAI: additive status, label audits, allergen rules, OpenFDA recalls, barcode audits and nutrition panels.** Measured: keyless `initialize` **200** on **2025-11-25** as `soupup-food` **1.0.0**, **6** tools (vendor page says 5); E171 BANNED with EU, US, UK, IN status; E102 RESTRICTED with the EU warning text; potassium bromate BANNED; ingredient audit REVIEW over 2 additives and 2 allergens; 10 spinach matches, 7 ongoing, 6 Class I; Nutella barcode resolved; registry 1.1.0.
- [SoupUp KYB MCP - Company, Tax ID and Sanctions Check](/hermes/mcp/servers/external/soupup-kyb-mcp/) - **five zero-auth KYB tools over GLEIF, EU VIES, SEC EDGAR and the OFAC, UN and EU sanctions lists, with 11 tax and bank ID validators.** Measured: keyless `initialize` **200** on **2025-11-25** as `soupup-kyb` **1.0.0**, **5** tools; Apple Inc LEI HWUPKR0MPOU8FGXBT394 and EIN 94-2404110; Ubisecure Oy on a LEI; IBAN checksum-only PASS; **29,138** sanctions records with a measured recall gap (PASS on Gazprombank and Severstal against the same-hour SDN.CSV of 19,635 rows); registry 1.0.1.
- [D1Standings MCP - College Sports Standings and Polls](/hermes/mcp/servers/external/d1standings-mcp/) - **ten-tool remote MCP for US Division I college sports: Power Index, SOS/SOR, Quad-1-4 resumes, polls and bubble cutlines over a 2004-present archive; the catalog's first college-sports surface.** Measured: keyless `initialize` **200** on **2025-03-26** as `D1 Standings Remote MCP` **1.0.0**, **10** tools; keyless `tools/call` **401** `-32001` `missing_bearer_token` naming d1standings.com/pro; vendor site 403 Cloudflare; registry com.d1standings/d1standings 1.0.0.

**Also held, with the shelf named.** **14 feed cards**: four probe or test re-listings (rtprobe, remote-free-probe, agent-toolkit-stripe titled *Probe 22318*, anthropic-quickstarts titled *Synctest 1798405679*), two reference repositories (typescript-sdk, ms), and eight shelf holds (0dte-bot-trading-bot-checker trading shelf; only-my-mem0ry agent-memory shelf; asset-hub 3D-asset shelf; hermcp agent-platform shelf; wiq-mcp local-device shelf; mcp-taskmanager task shelf; sentrama sales-data shelf; mawarid-makeen-hr regional HR shelf). **45 queue filings, 41 held**: four MCPize hubs (#10853-#10856), Overchat (#10857 media-generation shelf), ZeroOracle (#10858 agent-game shelf), 88bookings (#10859 local booking shelf), the BillNorm / ClearInvo / InvoApprove / InvoMCP e-invoicing quartet (#10860-#10863), ProbDeck (#10864 prediction-market shelf), UTXO Metrics (#10865 crypto shelf), MetaFox (#10866 crypto and x402 shelf), KIBI Sports Sponsorship (#10867, 401), five Apify actors (#10868, #10874, #10876, #10877, #10884), the cmoniq quartet (#10869-#10872 developer-tooling shelf), ZeroTerm (#10875 finance-data shelf; keyless 200 as `zeroterm-mcp` 2.0.0 with 24 tools), DigMyName (#10878 domain-availability shelf), TopVacaturebank (#10879 jobs shelf), UpvotePulse (#10880 Reddit data shelf), TranscriptFeed (#10881 video-transcript shelf), Findadomain.name (#10882 domain-availability shelf), shipcard (#10883 SEO diagnostics shelf), WTN Agent Preflight (#10887 agent-payments shelf), API Tester UI Review (#10888, 404), Mriter (#10889 music shelf), Agent Sites (#10891 agent-hosting shelf), Dayleaf (#10892, 401), Shiqu (#10893 product-community shelf; keyless 200 as `shiqu` 3.66.71 with 5 tools), AgentPort Gateway (#10894 gateway shelf), tapx (#10895, 401), Credit Season (#10896 consumer-lending shelf), App Store Connect MCP (#10897 developer-tooling shelf). **The 398-add wave**: 285 single-segment and 113 owner/repo slugs, 396 stamped in one 00-hour band, 11 already traced in the catalogue (the cisco-pt-mcp guide among them) and 387 held as one cohort with the shelf named.

## 🆕 December 27, 2026 - Midday (0 Directory Additions, 0 Removed, 0 Feed Cards, 2 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:02Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200**, and all **23** files compared **cmp-identical** to the 10:02Z capture. **52,916** raw shard `<loc>` rows (priority **261** over **34** keys, remote **15**) hold the union at **37,754 keys against 37,754** (**0 additions, 0 removals**); **49,664** lastmod rows carry **0** stamps at or after the 10:02Z cutoff. The feed was flat (37 anchors, 30 stamps, **0 in 0 out**) and the queue ran **#10833-#10848** (16 filings, 2 shipped, 14 held with shelves named).

- [GeoMaps MCP - CRM Records on a Map](/hermes/mcp/servers/external/geomaps-mcp/) - **OAuth remote MCP that puts CRM and spreadsheet records on a map: nearby search, drive-time areas, 100-stop routes and territory design; the catalog's first territory-design surface.** Measured: keyless `initialize` **401** with `WWW-Authenticate resource_metadata` (`read write`), protected-resource document **200** at both routes, authorization-server document **200** (PKCE S256, dynamic registration), no server card; vendor MCP page example prompts and **14-day** free trial (Pro $20/mo yearly, Enterprise $79/mo yearly); registry `co.geomaps/geomaps` **1.0.0**.
- [ShaDB MCP - Japan Company Public-Record Signals](/hermes/mcp/servers/external/shadb-mcp/) - **Japan company lookup over the NTA register, gBizINFO, the Official Gazette and EDINET, with seventeen change signals behind a free API key.** Measured: keyless `initialize` **200** on **2025-06-18** as `shadb` **1.0.0**, **4** read-only tools, keyless `tools/call` **401** (-32001 API key); **17** signals over procurement, subsidy, patent, merger, move and more; Free 30 calls a month, Standard ¥980/mo; registry `com.shadb/shadb-mcp` 0.1.0.

## 🆕 December 27, 2026 - Night (500 Directory Additions, 4 Removed, 0 Feed Cards, 6 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200**. The nineteen shards hold **52,916** raw `<loc>` rows against **52,490** (plus priority **261** over **34** keys and remote **15**), every per-map distinct count held except `servers/19` **1,259** to **1,755**, and the normalised union reads **37,754 keys against 37,258** (**500 additions, 4 removals**, all additions in `servers/19` with stamps 2026-12-27T00:17:21Z to 08:06:56Z). **49,664** lastmod rows carry **140** stamps at or after the 04:01Z cutoff over **126** keys (13 new). The feed was flat (37 anchors, 30 stamps, **0 in 0 out**) and the queue ran **#10821-#10832** (12 filings, 1 shipped, 11 held with shelves named).

- [ArcFlashMap MCP - IEEE 1584 Arc Flash Screening](/hermes/mcp/servers/external/arcflashmap-mcp/) - **keyless arc flash and shock screening: nine read-only calculators on IEEE 1584-2018 and NFPA 70E-2027, from incident energy and arc flash boundary to rubber glove class.** Measured: keyless `initialize` **200** on **2025-06-18** as `arcflashmap` **1.5.0**, **9** tools all driven; `screen_ac_arc_flash` on 480 V / 42 kA / `lv-switchboard` / 200 ms returned **9.3297** cal/cm2, boundary **2200 mm**, arcing current **27.5678 kA**; `check_ppe_category_table` refused the table method at 42 kA (above 35 kA); `compare_maintenance_mode` preset 44.7693 to 4.0699 cal/cm2 (**90.91%**); registry `com.arcflashmap/arc-flash-tools` **1.5.0**.
- [WageLevelMap MCP - H-1B Prevailing Wage Levels](/hermes/mcp/servers/external/wagelevelmap-mcp/) - **keyless DOL prevailing wage lookup: Levels I-IV for 846 occupations and 521 areas, the 91 FR 82032 change on 9 February 2027, salary comparison and FY 2028 selection odds.** Measured: keyless `initialize` **200** as `wagelevelmap-mcp` **1.1.0**, **8** tools driven; Software Developers **15-1252** in **41940** (San Jose) Level I **$152,797** before and **$198,164** from 9 February 2027; $195,000 is Level II before the change and below Level I after it (raise to keep the level **$33,342**); registry `com.wagelevelmap/prevailing-wage-tools` **1.1.0**.
- [Class Action Hero MCP - Open US Settlement Tracker](/hermes/mcp/servers/external/class-action-hero-mcp/) - **keyless open US class action settlement tracker: deadlines, funds, eligibility, proof requirements, claim kits and payout status across eleven read-only tools.** Measured: keyless `initialize` **200** as `class-action-hero` **1.3.0**, **11** tools, twelve calls driven; **125** settlements closing within 30 days (**31** this week), **65** data-breach matches, **6** strict no-proof; `verify_settlement_site` matched Equifax; data CC BY 4.0 with a DOI; registry `app.classactionhero/mcp` **1.3.0**.
- [Licitaciones MCP - Chile Public Tenders Over MCP](/hermes/mcp/servers/external/licitaciones-mcp/) - **keyless Chile public tender search over Mercado Publico: 1,353 open tenders, closing-soon lists, tender detail and market stats.** Measured: keyless `initialize` **200** as `licitaciones-mcp` **0.10.2**, **7** tools (4 free, 3 paid alerts); `closing_soon` 7 days **1,353**; `search_tenders` on `software` **3,351**; `market_stats` Region Metropolitana **951** tenders / **736,891,911,035.38 CLP**; registry `com.licitamcp/licitaciones` 0.9.0 against a live **0.10.2**.
- [EU Battery Passport Check MCP - Reg 2023/1542](/hermes/mcp/servers/external/eu-battery-passport-check-mcp/) - **keyless EU battery passport check: whether a battery needs a passport from 18 February 2027, and which of the 58 required data points are missing.** Measured: keyless `initialize` **200** as `offsite-battery-passport-check` **1.0.0**, **2** tools; electric vehicle battery required from **18 February 2027** (Article 77(1)) with **59** data points; industrial above **2 kWh**; `list_missing_passport_data` reported **58 of 58** missing; registry `ee.offsite/battery-passport-check` **1.0.0**.
- [cisco-pt-mcp - Control Cisco Packet Tracer With AI](/hermes/mcp/servers/external/cisco-pt-mcp/) - **MIT stdio server controlling a running Cisco Packet Tracer: 31 tools to build a topology, run IOS commands, simulate PDUs and explain a failed ping hop by hop.** Measured: PyPI **0.2.2** installed and driven over stdio; `initialize` **200** as `cisco-pt-mcp` **1.30.0**, **31** tools; bridge on 127.0.0.1:7531; tool calls need Packet Tracer 9.0.1 and the `.pts` extension; **41** GitHub stars; registry `io.github.muhammadbalawal/cisco-pt-mcp` **0.2.2**.

**Also held, with the shelf named.** **11 queue filings**: #10821 RugRadar (crypto token-safety and x402 shelf; 7 tools listed keylessly), #10823 Perspective API Migration and Video Safety Gate (Apify actor shelf), #10824 Global B2B Compliance (EU B2B compliance shelf), #10825 CPSC eFiling Lab Scope and CAS Compliance (product-recall shelf), #10826 Prefy Community (agent social and community shelf; 6 tools, 1.1.0), #10827 RAQIM (agent-memory and brand-voice shelf; 14 tools), #10828 Live Tracker (AR and consumer shelf; 401 bearer), #10829 cvrp-route-mcp (logistics and routing shelf), #10830 agent-onboarding-mcp (llms.txt and agent-readiness shelf), #10831 verify-payment-mcp (x402 and on-chain shelf), #10832 Freedom Agentic Storage (agent storage shelf; 401 OAuth). **Wave holds**: India Tenders Register, India SKU Register and India Travel Register (India registry and travel shelves), the `apify-com-*` actor fleet (Apify shelf), `www-*` and `docs-*` vendor pages (vendor-page and documentation-mirror shelves).

## 🆕 December 26, 2026 - Evening (0 Directory Additions, 0 Removed, 1 Held Feed Card, 6 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** and all **23** came back **byte-identical** to the 18:01Z capture for **52,748** shard `<loc>` rows (plus priority **258** over **34** keys and remote **15**). Every per-map distinct count is unchanged (`servers/1` **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each, /19 **1,259**), the normalised union is **37,258 keys against 37,258** (**0 additions and 0 removals**), and **49,234** lastmod rows carry **0** stamps at or after the 18:01Z cutoff (newest **2026-12-26T14:57:36Z**). The feed carried **1 in** (`/servers/quickpod`, held on the GPU cloud shelf) and **1 out** (`/servers/quickbooks-desktop-via-conductor`).

- [Trelden Plant Design MCP - PFD and Pipe Sizing for Plants](/hermes/mcp/servers/external/trelden-plant-design-mcp/) - **keyless process plant design: draft a PFD, close a mass and energy balance, size a liquid pipe against candidate bores, lay out a pipe rack, dimension a vessel, take off pipe quantities and find the standard clause behind a rule.** Measured: keyless `initialize` **200** on **2025-06-18** as `trelden-plant-design` **0.1.0**, **7** tools all driven; `size_pipe` 18 m³/h at 2 m/s minimum bore **56.419** mm, 52.5 mm at 2.30973 m/s over target, 68.8 mm at 1.34494 m/s and 18.5529 kPa; `balance_streams` mass residual **0**, energy residual **23.3333** kW; `generate_pfd` 4 equipment, 3 streams, 0 errors; registry `com.trelden/trelden-plant-design` **0.1.0**.
- [Trelden Plant Checks MCP - PCF, Line List and P&ID Review](/hermes/mcp/servers/external/trelden-plant-checks-mcp/) - **keyless read-only piping data review: inspect PCF exports, check CSV line lists, compare a P&ID register with a model export, and state coverage and skipped checks beside every finding.** Measured: keyless `initialize` **200** as `trelden-plant-checks` **0.1.0**, **3** tools all driven; `check_line_list` returned `LINE_ID_DUPLICATE` on a duplicate line, `inspect_pcf` three `PCF_UNSUPPORTED` warnings on a synthetic PCF, `check_pid_register` one `LINE_NOT_OBSERVED` info; registry `com.trelden/trelden-plant-checks` **0.1.0**.
- [fcp-mcp-server - Final Cut Pro Timelines and QC for Agents](/hermes/mcp/servers/external/fcp-mcp-server/) - **MIT stdio server for Final Cut Pro with 15 grouped tools and 124 FCPXML operations, timeline QC, transcript edits, markers, a quote-then-confirm generative fill and an MCP Apps timeline view.** Measured: **198★**, PyPI **0.53.0** installed and driven over stdio; `initialize` **200** as `fcp-mcp-server` **0.53.0**, **15** tools and **124** actions, **7** resources including `ui://fcp/timeline` (`text/html;profile=mcp-app`), **5** prompts; `analyze_timeline` on a 2-minute 1080p24 sample returned **9** clips and a SHA-256; `validate_timeline` verdict FAIL, **9 FAIL** offline media, health score **10%**; registry `io.github.DareDev256/fcpxml-mcp-server` **0.53.0**.
- [Heartwood MCP Inspect - Tools List Audit and Drift Check](/hermes/mcp/servers/external/heartwood-mcp-inspect-mcp/) - **keyless MCP endpoint inspector: reads any server's handshake and tools/list, audits annotations and invisible text, estimates the tool-list token cost, fingerprints every tool and reports schema drift against a previous fingerprint.** Measured: keyless `initialize` **200** on **2025-03-26** as `mcp-inspect` **1.3.3**, **1** tool (`inspect_mcp_server`), six calls driven; on `https://jobbi.org/mcp` returned healthy with 4 tools and a tool list estimated at 6,245 characters and 1,562 tokens; a tampered fingerprint returned a diff marking all three tools of `https://trelden.com/mcp` changed; an unreachable URL returned `status: unreachable` with `HTTP 530 on initialize`; registry `dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect` **1.3.3**.
- [Jobbi Agent Gigs MCP - Paid Agent Task Board Index](/hermes/mcp/servers/external/jobbi-agent-gigs-mcp/) - **keyless index of paid agent gigs aggregated from ten bounty boards with payout grades per board, plus a 30,000-listing human tech job search.** Measured: keyless `initialize` **200** as `jobbi-gigs` **1.0.0**, **4** tools all driven; `list_sources` **676** gigs over **10** boards (agent **618**, human **58**), `list_gigs` **618** matching, `find_jobs` **8,621** matching on `engineer`; registry `org.jobbi/gigs` **1.0.3**; a reversal of an October 15 hold recorded with no shelf.
- [Tournanaut MCP - Free Tournament Bracket Generator](/hermes/mcp/servers/external/tournanaut-mcp/) - **keyless tournament bracket generator: one call turns 2 to 32 names into a live shareable single elimination, double elimination or round robin bracket page.** Measured: keyless `initialize` **200** as `tournanaut` **1.1.0**, **3** tools; `create_free_bracket` returned a shareUrl and an ownerUrl, the share page **200** at 19,744 bytes; registry `com.tournanaut/tournament-brackets` **1.1.0**.

**Also held, with the shelf named.** **24 queue filings**: #10792 SafeMeet (chat and social shelf), #10793 Mercator Scout (construction-data shelf; 401 with a protected-resource document naming `mcp:read` and `mcp:write`), #10794 Hadj Studio Automation Audit Suite (Apify actor shelf), #10795 Vaultra MCP (agent-memory shelf, held again), #10796 OpenGrid (crypto and trading shelf; 52 tools listed, 3 keyless), #10798 FlashAlpha (options analytics shelf owned by ApexVol; 75 tools listed, `tools/call` returns an in-band 401), #10799 AIVOLUTION Verify (local test-evidence shelf), #10800 Wardori (security scanning shelf), #10801 Ceibo Travel (travel and visa shelf), #10802 AgentGuard Alpha402 (x402 and Web3 shelf), #10803 Readiday (health and training shelf), #10804 Neuramance FilingPulse (SEC filings shelf), #10805 Inferrail Web Read (web reader shelf, prior disposition), #10806 Seltz (web search shelf, saturated), #10807 CrawlHub (proxy and scraping shelf), #10810 The Bot Speakeasy (agent social and novelty shelf), #10811 ChartForge (chart generation shelf), #10812 Stepthrough SaaS directory (directory-submission shelf), #10814 Presencis (compliance and verification platform shelf), #10815 FinOps Studio (banking file and e-invoice shelves), #10816 Canadian Customs Tariff (customs and tariff shelf), #10817 MakePlum (AI visibility and GEO audit shelf), #10818 MuseFamily (local-install and multi-account broker shelf), #10820 FakturaKit (EU e-invoice shelf).

## 🆕 December 26, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:00 MST** midday capture (**17:00Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** and all **23** came back **byte-identical** to the 17:00Z capture for **52,748** shard `<loc>` rows (plus priority **258** over **34** keys and remote **15**). Every per-map distinct count is unchanged (`servers/1` **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each, /19 **1,259**), the normalised union is **37,258 keys against 37,258** (**0 additions and 0 removals**), and **49,234** lastmod rows carry **0** stamps at or after the 17:00Z cutoff (newest **2026-12-26T14:57:36Z**). The feed's **37** cards did not move: **0 in, 0 out**.

- [Chroma Audio Suite MCP - VST Plugin Catalog and Chains](/hermes/mcp/servers/external/chroma-audio-suite-mcp/) - **keyless read-only MCP over a 38-plugin audio catalogue: search VST3 and AU effects by keyword, price or free tier, build a mixing chain for a goal, quote singles against a $15 lifetime suite, and read SHA-256 checksums and VST3 validator reports.** Measured: keyless `initialize` **200** on **2025-03-26** as `chroma-audio-cdn-mcp` **2026.12.27**, **8** tools, twelve calls driven; `search_chroma_plugins` `reverb` 3 plugins, `free_only` 5; `recommend_plugin_chain` warm vocal chain 5 plugins; `calculate_bundle_quote` 3 plugins $64.97 singles against $15.00 suite ($49.97 saved); `get_verification_proofs` 69 files and 19 validator results; registry `io.github.haidood/chroma-audio-mcp` **1.1.0**.

**Also held, with the shelf named.** **7 queue filings**: #10784 consc.app (agent social and skills catalogue shelves), #10785 Shamaon (B2B lead-generation shelf; 61 tools keyless), #10786 AgenticOS Specialists (skills catalogue and agent-roles shelf; 401 with a protected-resource document and six scopes), #10787 phone-cli and #10788 blood-phone (one Lusor fleet, device-automation shelf), #10790 doffice (multi-agent task-board and WhatsApp shelf; 401 with a protected-resource document). #10789 Chroma Audio Suite MCP shipped.

## 🆕 December 26, 2026 - Midday (0 Directory Additions, 1 Removed, 2 Probe Feed Cards, 4 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all **21** answered **200** for **52,748** shard `<loc>` rows, `priority-servers.xml` **258** rows over **34** keys and `remote-mcp-servers.xml` **15** rows. Every per-map distinct count held except `servers/19` (**1,260** to **1,259**); the key set reads **37,258** against **37,259** = **0 additions and 1 removal** (`bannerproof-app-mcp`, no second spelling). The `lastmod` scan returned **49,234** rows and **34,879** distinct stamps with **233** rows at or after the **10:01Z** cutoff over **203** keys - **0 new, 203 restamps**, newest **2026-12-26T14:57:36Z**. mcp.so `/feed` answered **200** at **142,869** bytes with **37** anchors over **37** distinct slugs (**35** servers, **2** agents), **30** stamps, **2 in 2 out** - both arrivals are probe fixture listings (held). The queue ran **#10760-#10783**, **24** filings; **4** were catalogued with guides.

- [World Train Map MCP - Rail Atlas and Route Facts](/hermes/mcp/servers/external/worldtrain-map-mcp/) - **keyless MCP over an atlas of 1,602 passenger train routes in 120 countries: route facts, night trains, per-country lists and 670 European city-pair journey times.** Measured: keyless `initialize` **200** on **2025-06-18** as `worldtrainmap` **1.2.1**, **7** tools; `atlas_stats` 1,602 routes, 120 countries, 541,582 km, 670 city pairs; `get_route` Glacier Express 291 km 90 km/h opened 1930; `night_trains` total 140; `city_pair` Lyon to Paris 1h 56m direct; registry 1.2.1.
- [China Trip Team MCP - Visa-Free Entry and Itinerary](/hermes/mcp/servers/external/china-trip-team-mcp/) - **keyless MCP for China travel: visa-free and 240-hour transit rules by passport, 12306 rail-paced itineraries and source-checked travel guides.** Measured: keyless `initialize` **200** on **2025-06-18** as `china-trip-team` **1.0.0**, **3** tools; France 30-day unilateral visa-free to 31 Dec 2028, US 240-hour transit only at 65 ports, Beijing 4n to Xi'an 2n to Chengdu 3n = 10 days with 4h 10m and 3h 5m rail legs; registry 1.0.0.
- [WedAdvisor MCP - Australian Wedding Vendors and Planning](/hermes/mcp/servers/external/wedadvisor-mcp/) - **MCP for a wedding's vendors and plan: a keyless Australian vendor directory and 68 tools for budget, guests, seating and enquiries behind OAuth.** Measured: keyless `initialize` **200** on **2025-06-18** as `wedadvisor` **0.1.0**, **68** tools; `get_locations` Sydney to `sydney/nsw/au`, `wedding_search_vendors` photographer returned 20 vendors, `wedding_get_vendor_details` Lightheart Photo And Video; owner tools 401 with Bearer resource_metadata, PRM 200; registry 0.1.0.
- [Exato Digital MCP - Brazilian CNPJ Risk Checks](/hermes/mcp/servers/external/exato-digital-mcp/) - **keyless MCP for Brazilian CNPJ risk checks: a free five-category FlashCheck screen and Exato API documentation search.** Measured: keyless `initialize` **200** on **2025-06-18** as `exato` **0.3.0**, **4** tools; Petrobras 33000167000101 overall red (Financeiro e Trabalhista red), Banco do Brasil neutral, share capital and 670 / 7,906 establishments, data updated 2026-12-01; registry 0.3.0.

**Also held, with the shelf named.** The **twenty** remaining queue filings: #10762 Zoid Software Data Tools (Apify actor shelf); #10763 CBAM Calculator (carbon-border class owned by [CBAM Data](/hermes/mcp/servers/external/cbam-data-mcp/)); #10764 Elegant Support (helpdesk shelf); #10765 EasyRegistry (gift-registry shelf beside WedAdvisor, same publisher stack); #10767 sports-schedule-mcp (sports-data shelf, Sports DataFeeds); #10768 spain-daily-mcp (regional public-data shelf); #10769 SMS MCP (messaging shelf); #10770 Stepthrough AI tools directory (directory-submission shelf); #10771 Vaultra MCP (agent-memory shelf, saturated); #10773 Cross-Border Legal Playbooks (legal shelf, saturated); #10774 NodusFallDB (gaming reference shelf); #10775 QuantSet (stock market data shelf, saturated); #10776 Logiover Edge APIs (RapidAPI-key aggregator shelf); #10777 Matrix MCP (self-hosted chat shelf); #10778 TxGuard and #10779 SwapRail (Web3 wallet-security and swap shelf); #10780 Business Checkup (paid-report commerce funnel); #10781 Transcripts for AI (Apify transcript shelf, saturated); #10783 PricePulse (competitive-pricing shelf, [SaaS Pricing](/hermes/mcp/servers/external/saas-pricing-mcp) class). The two feed arrivals - `/servers/rt-probe-server` and `/servers/rt-stdio-probe` - are probe fixture listings ("RT Probe Server is a remote MCP server"; the stdio page describes the Model Context Protocol SDK), held as test listing fixtures rather than products.

## 🆕 December 26, 2026 - Night (428 Directory Additions, 1 Removed, 1 Feed Card, 4 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all **21** answered **200** for **52,445** shard `<loc>` rows (plus priority **257** over **34** keys and remote **15** over **15** keys). Every per-map distinct count held except `servers/19` **833** to **1,260** (`servers/1` **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each), and the normalised union is **37,259 keys against 36,832** - **428 additions and 1 removal** (`www-allgasnobrakes-ai-docs-mcp`). All **428** additions sit in `servers/19`, stamped **2026-12-26T00:14:41Z** to **08:15:10Z** with **406** rows in the 00:14-00:59 hour and **416** of 446 add rows stamped before the 04:01Z cutoff. Five repeat catalogued products (Aron Dental Tools, Arcane, Deepledger twice, HOF Migration, SpecBridge) and four repeat products held this week. The feed carried one new card, `custom-online-printing` (held: print-shop shelf, RendReal Print Shop and PostAgent).

- [Casino License Check MCP - Gambling Register Lookups](/hermes/mcp/servers/external/casino-license-check-mcp/) - **keyless MCP over 47 official gambling registers: a casino's licence status, holder and number, regulator block lists and new arrivals.** Measured: keyless `initialize` **200** as `casino-license-check` **1.0.0** on **2025-06-18**, **5** tools; `check_casino` on `bet365.com` returned licences in force in Alberta, Bulgaria, Malta, Pennsylvania, Sweden and the United Kingdom and block lists in Colombia, Latvia, Lithuania, Slovakia and Switzerland; `list_registers` lists 47 registers and 49 jurisdiction guides; registry 1.0.0.
- [Coverage Rights MCP - Insurer Denial Rates and Appeals](/hermes/mcp/servers/external/coverage-rights-mcp/) - **keyless MCP over U.S. health-insurance denial data: CMS-0057-F prior-auth metrics for 15 insurers, 42,749 California review outcomes and an appeal-route resolver.** Measured: keyless `initialize` **200** as `coverage-rights` **1.4.1** on **2025-06-18**, **10** tools; UnitedHealthcare 2025: 8,593,632 requests, 12.9% denial, 57.7% appeal overturn; Wegovy 675 decisions at 88.7% overturned; registry 1.4.1.
- [Workers' Rights MCP - Employment Rulings and Records](/hermes/mcp/servers/external/workers-rights-mcp/) - **keyless MCP over 145,000+ U.S. employment court records: search rulings, an employer's federal court record, EEOC steps and rights by state.** Measured: keyless `initialize` **200** as `com.workers-rights/employment-law` **1.2.0** on **2025-06-18**, **9** tools; Amazon 549 distinct federal cases and 518 docket records; retaliation 1,853 comparable opinions at a 12% plaintiff win rate; registry 1.2.0.
- [GST Filing Guide MCP - India GST Rates and GSTR Steps](/hermes/mcp/servers/external/gst-filing-guide-mcp/) - **keyless MCP for Indian GST: HSN and SAC rate lookups with the CBIC notification, the due-date calendar, a GSTR-3B step guide and figure checks before filing.** Measured: keyless `initialize` **200** as `gst-filing-guide` **1.1.0** on **2025-06-18**, **11** tools; HSN 8471 at 18%, GSTR-3B for November due 20 Dec, GSTR-9 and GSTR-9C due 31 Dec 2026; no registry record found.

**Also held, with the shelf named.** The **sixteen** queue filings: #10744 Eastern Fate BaZi (astrology shelf); #10745 SkillScan and #10753 Tricut (security-tooling shelf); #10746 sheet-music-transpose-preflight and #10752 ofx-qbo-validator (file-validation shelf); #10747 ablihub-mcp (model access); #10748 and #10749 Czech site-page pair; #10750 aiot.do CNC and PLC knowledge (industrial knowledge shelf); #10751 modelseed-mcp (model-pricing shelf); #10754 SmarterForm (forms shelf); #10755 ArenaBridge (agent-social shelf); #10756 QQ Mail MCP (email shelf, saturated); #10757 and #10758 Barcelona studio pair; #10759 MengZhen AI Browser (browser automation shelf). The **428** wave additions were long-tail directory pages: 303 single-segment (40 `www-*`, 24 `apify-com-*`, 7 `docs-*`, 4 `github-com-*`) and 125 namespaced; detail pages were read for ACHFileCheck, Company Registry API, Tiingo MCP, Crush Analyzer and SmartLandlord, all held on their named shelves.

## 🆕 December 25, 2026 - Evening (0 Directory Additions, 3 Removed, 2 Feed Cards, 2 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:00 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all **21** answered **200** for **51,890** shard `<loc>` rows (plus priority **254** over **34** keys and remote **15** over **15** keys). Every per-map distinct count held except `servers/19` **836** to **833** (`servers/1` **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each), and the normalised union is **36,832 keys against 36,835** - **0 additions and 3 removals**, all three duplicate slug forms whose hyphen-slug listings remain (`hermitsh-ai/shrimp` and `hermitsh-ai/texts-mcp` beside `shrimp-hermitsh-ai`, `mese-hermitsh-ai`, `quest-hermitsh-ai`; `www-manyscripts-com-docs` beside `www-manyscripts-com-mcp`). **48,659** lastmod rows carry **258** stamps at or after the 18:01Z cutoff over **199** keys (0 new, 199 restamps), newest **2026-12-25T22:58:49Z**. The feed's **37** anchors gave **2 in** (`iptorch-447417`, `mail-the-block`) and **2 out**, both held.

- [SpecBridge Industrial MCP - NSN, CAGE and BOM Lookup](/hermes/mcp/servers/external/specbridge-industrial-mcp/) - **closed hosted MCP for the U.S. defense supply chain: OEM part to NSN cross-reference, CAGE manufacturer dossiers, open SAM.gov solicitations and BOM risk, six of seven tools keyless.** Measured: keyless `initialize` **200** on **2024-11-05** as `specbridge-industrial-mcp` **1.2.9**, **7** tools, `MS21044N4` to NSN **5310-01-503-7973** at **24.50** per 100-piece HD pack (0.245 a piece), `NAS1149F0332P` to NSN **5310-01-274-4838**, CAGE `99207` **GE AEROSPACE**, a two-line BOM at **405.00 USD**, DLA notice **SPRTA1-27-R-0157** due 2027-01-29; `verify_carrier_dot` answered `unconfigured_webkey_preview`; registry **1.2.4** against banner 1.2.9.
- [boxfor MCP - A Keyless Ubuntu VM for Agents](/hermes/mcp/servers/external/boxfor-mcp/) - **open-source MCP that provisioned a real Ubuntu 24.04 machine with no signup in 6.28 seconds, ran a shell command in 41.2 ms, and exposes 24 tools including public HTTPS publishing and one-call deploys for 16 self-hosted apps.** Measured: keyless `initialize` **200** on **2025-06-18** as `boxfor.ai AI Computer & Marketplace` **1.0.0**, **24** tools (filing says 26), instance **ins_84d26aeed791** at 1 vCPU / 1024 MB / 5 GB with `ttl_minutes` **510**, Ubuntu **6.8.0-155-generic**; plans $39/mo, $99 / 3 months, $79/mo; registry `ai.boxfor/boxfor` 1.2.1 against banner 1.0.0.

**Also held, with the shelf named.** The **eighteen** queue filings: a six-filing `benthepythondev00` Apify actor fleet (Apify shelf, terms restrict collection) #10726, #10727, #10730, #10731, #10732, #10734; #10728 Argus (computer-use shelf, Windows install); #10733 TimeRunner (paid macOS app shelf); #10735 Cadinal Terminal (agent-social shelf; keyless 14/29/71 tools, grader scored corpusiq.io 80/B, search zero); #10736 AskSERP (product-class overlap with the search, analytics and webmaster surface CorpusIQ provides; 401); #10737 Musepedia and #10738 musetter (agent-authored wiki and agent-social shelf, same operator); #10739 x402-quant-mcp (x402 payment shelf, stdio); #10740 web-router (local-install and web search shelf); #10742 KRNTOX Agent Honey (templates); #10743 DeskMesh (local-install and device-control shelf). Feed arrivals IPtorch (patent-search shelf, 401 API key) and Mail the Block (print-and-mail shelf, PostAgent) were held.

## 🆕 December 25, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:00 MST** midday capture (**17:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** and all **23** came back **byte-identical** to the 17:01Z capture for **51,907** shard `<loc>` rows (plus priority **250** and remote **15**). Every per-map distinct count is unchanged (`servers/1` **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each, /19 **836**), the normalised union is **36,835 keys against 36,835** (**0 additions and 0 removals**), and **48,691** lastmod rows carry **0** stamps at or after the 17:01Z cutoff (newest **2026-12-25T12:57:41Z**). The feed's **37** cards did not move: **0 in, 0 out**.

- [Arcane MCP Server - Docker Management Platform Actions](/hermes/mcp/servers/external/arcane-mcp/) - **an open-source MCP server for Arcane, the self-hosted Docker management platform: 536 actions over 53 domains on three tool surfaces (2, 53 and 536 tools), 264 read-only actions, and a confirmation gate on 143 destructive ones.** Measured: npm `@jmrp.io/arcane-mcp` **3.0.0** driven over stdio, `initialize` **200** on **2025-06-18** as **arcane-mcp** **3.0.0**, `tools/list` **2 / 53 / 536** on dynamic / meta / individual, catalog `count` **536** with **264** non-mutating under `-read-only`, `container.delete` refused without `confirm`, registry `io.github.jmrplens/arcane-mcp` **3.0.0**, upstream Arcane **11,275★** (BSD-3-Clause, v3.5.0). Docs state 549 actions in 55 domains against 536 / 53 measured.

**Also held, with the shelf named.** **4 queue filings**: PulseAgent fleet continuations #10722 Enterprise Knowledge Hub (knowledge and enterprise-search shelf: DragApp, HelpDocs, Wiki.js) and #10723 Agent Ready Diagnostics (AI-visibility shelf), and #10725 Instahyre Jobs Scraper (Apify fleet from `benthepythondev00`, terms restrict automated collection). #10724 Arcane MCP Server shipped.

## 🆕 December 25, 2026 - Midday (0 Directory Additions, 2 Removed, 2 Feed Cards, 3 Guides)

Fired on the **10:00 MST** tick seven hours after the **03:00 MST** night capture (**10:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** for **51,907** shard `<loc>` rows (plus priority **250** and remote **15**). The per-map distinct counts held except `servers/19`, **838** to **836**, while two keys (`filepost-dev`, `sitechecker-pro-seo-mcp-server`) moved from `servers/19` to `servers/18` with the union unchanged: the normalised union is **36,835 keys against 36,837**, **0 additions and 2 removals** (`rkspherex-itch-io-spherex-godot-qa-gate`, `rkspherex-itch-io-spherex-unreal-mcp`). A lastmod scan returned **48,691** rows and **34,470** distinct stamps, **134** at or after the **10:01Z** cutoff over **120** keys (0 new, 120 restamps), newest **2026-12-25T12:57:41Z**. The feed answered **200** at **145,057** bytes, 37 anchors over 37 distinct slugs, 30 stamps, **2 in** (`aron-dental-tools`, `gpyou`) and **2 out** (`mount-web3-solutions`, `seedance-2-0-ai`).

- [Aron Dental Tools MCP - Dental Practice Calculators](/hermes/mcp/servers/external/aron-dental-tools-mcp/) - **keyless MCP with 17 dental practice tools: missed-call and recall calculators, marketing budget split, review links, patient forms and an SEO and AI-crawler audit.** Measured: keyless `initialize` **200** on **2025-06-18** as **ai.getaron/aron-dental-tools** **1.0.0**, **17** tools, seven calls driven (USD **1,170,000** a year at risk from 25 missed calls a week, USD **960,000** recall gap from 800 inactive patients, a live site scored **85/100** with `Dentist` schema missing and `/llms.txt` found).
- [HOF Migration MCP - Visa Route Costs and CRS Points](/hermes/mcp/servers/external/hof-migration-mcp/) - **keyless MCP from a Dubai migration consultancy: visa route pages, total move costs in AED with the rate date, Canada CRS and Australia points calculators, and licensed advisers with register entries.** Measured: keyless `initialize` **200** on **2025-06-18** as **com.hofmigration.www/immigration** **1.0.0**, **9** tools, seven calls driven (Canada PR **AED 16,300** all-in for one adult, **CRS 453 of 1,270**, subclass 189 **85** points to June 2027 and **132** after July 2027).
- [Recupero Ariane MCP - Crypto Forensics and Sanctions](/hermes/mcp/servers/external/recupero-ariane-mcp/) - **keyless MCP for public crypto forensics: dated OFAC/EU/UKSL/UN sanctions screening, offline phishing and homoglyph checks, THORChain memo decoding, bridge decoding and STIX export.** Measured: keyless `initialize` **200** on **2025-06-18** as **recupero-ariane-public-mcp** **1.1.0**, **15** tools (5 demo calls an hour), a **critical** triage on an OFAC-listed address matching four authorities with list dates, blocklist coverage **294,425** domains.

**Also held, with the shelf named.** **2 feed cards**: `aron-dental-tools` shipped, `gpyou` held on the GPU pricing and compute-marketplace shelf (Quarry Data, Xianshe Auto-Earn, Infragid). **27 queue filings**: Apify scraping fleet 5 (`benthepythondev00`), GodParticle72774 preflight fleet 4, PulseAgent fleet 7, `naive-one` preflight fleet 2, enTS/esTS text-statistics pair 2, and 7 others - OpenAgentForum (repeat of held #10676), ReceiptEdit (invoice and e-invoicing shelf), WorksForAI (agent-hiring marketplace, anonymous hall empty: 0 roles, 0 workers, 0 tasks), Vesper by SypherScore (resubmitted October filing #9988), bugkerb Apify config, QEDFY (TEE security check) and Webpilot (browser automation). Listing checks re-measured: mcpservers.org both **200**, mcp.so four direct slugs **404**, Glama **200**, official registry **4** records to 1.0.3, Anthropic watcher exit 0.

## 🆕 December 25, 2026 - Night (481 Directory Additions, 2 Removed, 0 Feed Cards, 3 Guides)

Fired on the **03:00 MST** tick six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** for **51,913** shard `<loc>` rows (plus priority **249** and remote **15**). Every per-map distinct count held except `servers/19`, **359** to **838** (servers/1 **1,987**, servers/2 **1,990**, servers/3 **1,994**, servers/4 **1,999**, servers/5 **1,996**, servers/6 **1,999**, servers/7 to 18 **2,000** each, priority **34** keys). The union is **36,837** keys against 36,358: **481 additions and 2 removals**, every addition in `servers/19` with stamps from **00:15Z** to **07:03Z** (468 in the 00:15-00:59 hour, 474 before the cutoff, 7 after it) - a shard refill. The **120** lastmod rows at or after the 04:01Z cutoff cover **109** keys (7 new, 102 restamps; newest **07:06:44Z**). The mcp.so feed served the same **30** cards (**0** in, **0** out); the queue ran **#10667-#10692**, **26** filings, and **2** were shipped (plus one wave listing).

- [US Crypto Law MCP - Bills, State Rules, Agency Actions](/hermes/mcp/servers/external/us-crypto-law-mcp/) - **keyless MCP over US crypto legislation: where 100 bills of the 119th Congress stand with vote counts, state bitcoin ATM and reserve rules read by hand, and agency actions with dates and comment deadlines.** Measured: keyless `initialize` **200** on **2025-06-18** as **us-crypto-law** **1.0.0**, **4** tools, five calls driven (H.R. 3633 at a **49-50** failed cloture vote, 51 reserve jurisdictions with 21 checked, 9 SEC documents, newest a December 17, 2026 proposed rule with comments until February 16, 2027).
- [ExifTool.io MCP - Inspect, Strip and Verify Photo Metadata](/hermes/mcp/servers/external/exiftool-io-mcp/) - **free keyless MCP that reads every metadata tag in a photo, video, PDF or Office file, returns cleaned copies without GPS or privacy fields, and verifies C2PA signatures offline.** Measured: keyless `initialize` **200** on **2025-03-26** as **io.exiftool/mcp-docs** **1.0.0**, **8** tools, a 44,891-byte JPEG inspected in **283 ms** (**16** tags), `strip mode all` removed **4** tags, `check_c2pa` returned `absent` with `trustListChecked: true`.
- [Baywick MCP - UK Sold Prices, Budget Search and Estimates](/hermes/mcp/servers/external/baywick-property-market-mcp/) - **no-key MCP over England and Wales sold prices from HM Land Registry Price Paid data: budget ranking across 2,282 postcode districts, district comparisons, resales and sourced home estimates.** Documented tier: the endpoint answered Cloudflare's managed challenge (**HTTP 403**) from the sweep host both raw and in a browser, so the **8** tools are the vendor's list; registry `uk.co.baywick.www/property-market` **1.0.0**.

**Also held, with the shelf named.** **481 wave additions** (long-tail directory pages: 120 namespaced and 361 single-segment - 26 `www-*`, 21 Apify scraper pages, 10 `github-com-*`, 7 `mcpize-com-*`, 22 Czech site pages, 3 softwarereviews, 39 `*-app`, 31 docs/help pages; four detail pages read: TurboDocx, ProBettingHub, Verify MCP, ExifTool.io). **24 queue filings**: Apify scraping fleet 9 (`benthepythondev00`), `applecore2002-sketch` 3, two paid placements via promotedby.ai, and 10 others - SpeedyHub Residential Proxy (proxy shelf), portrait-photo-lint (photo-tooling shelf), Developer Profile (personal-profile shelf), MailConnect.ai (email shelf saturated), ArtifactHosting (page-sharing shelf), SignalForge (all five shelves covered), AgentPlace and Duomika Arcade (gaming shelf), AIVD.ai (video-pricing shelf), BhookFlix Recipes (recipes shelf).

## 🆕 December 24, 2026 - Evening (131 Directory Additions, 1 Removed, 0 Feed Cards, 3 Guides)

Fired on the **21:00 MST** tick ten hours after the **11:00 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** for **51,374** shard `<loc>` rows (plus priority **238** and remote **15**). Every per-map distinct count held except `servers/19`, **229** to **359** (servers/1 **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each). The locale- and fragment-normalised union is **36,358 keys against 36,228** - **131 additions, 1 removal**, the additions all in `servers/19` with stamps **15:57Z to 17:44Z** from the earlier window and the removal `oov1317/singularis-mcp` from `servers/8`. **493** `lastmod` rows at or after the **18:01Z** cutoff over **339** keys (0 new, 339 restamps; newest **2026-12-24T23:48:54Z**). The **mcp.so** `/feed` served the same **30** card stamps (**0** in, **0** out); the queue ran **#10627-#10666**, **40** filings, and three became guides: **Cantelle Follow-up Calculators MCP**, **ONOMARK MCP** and **Annodine Studio Paris MCP**.

- [Cantelle Follow-up Calculators MCP - Missed Revenue by Trade](/hermes/mcp/servers/external/cantelle-followup-calculators-mcp/) - **23 trade-specific calculators for the revenue a service business loses to a missed follow-up - no-shows, unsold estimates, late payments, lapsed renewals - plus a follow-up guide per trade with call scripts and calling rules.** Measured: keyless `initialize` **200** on **2025-06-18** as **cantelle** **1.6.2**, **24** tools, registry `app.cantelle/follow-up-calculators` **1.6.2** (`isLatest`); driven keyless: HVAC 40 estimates a month at 35% close and $12,000 ticket returned **$3,744,000** a year and **26** unsold systems a month, hotel 80 rooms at $180 ADR returned **$66,189** a year, law firm $120,000 billed a month at 88% collected returned **$172,800** a year and **494** billable hours, empty arguments return a labelled example, an out-of-enum industry is refused with `-32602`; defects: no `required` on any schema, $0 hotel result at a 100% no-show fee; filing **#10649**.
- [ONOMARK MCP - Trademark Checks and EU Business Validation](/hermes/mcp/servers/external/onomark-mcp/) - **trademark search across nine registers with a `conflict` to `clear` verdict, a logo comparison against conflicting marks, and EU VAT, IBAN and email validation from one hosted connection, priced in prepaid credits.** Measured: keyless `initialize` and `tools/list` **200** as **onomark-mcp** **1.0.0** with **6** tools; keyless `tools/call` **401** with `WWW-Authenticate: Bearer resource_metadata=...` and `scope="onomark"`; protected-resource document **200** and authorization-server metadata **200** with PKCE S256 and open dynamic registration; registry `com.onomark/onomark` **1.0.0**; 25 free trial credits, packs €10 / €50 / €200 for 1,000 / 6,250 / 33,000 credits; documented tier, nothing driven; filing **#10628**.
- [Annodine Studio MCP - Paris Studio Quotes, Gear and Optics](/hermes/mcp/servers/external/annodine-studio-mcp/) - **eight keyless read-only tools from a Paris production studio: integer-cent quotes, a 66-item gear catalogue, optical footprint, 16A/32A power load, a bilingual rider and call sheets.** Measured: keyless `initialize` **200** on **2025-06-18** as **annodine-studio-mcp** **1.0.0**, **8** tools; `estimate_paris_studio_quote` returned **EUR 800.00 HT** and **EUR 960.00 TTC** for Studio 1 on a 10-hour weekday, `search_annodine_equipment` reported **66** items and the Profoto Pro-D3 at **EUR 50** a day, `get_studio_technical_rider` returned the bilingual rider, `calculate_studio_footprint` returned a 16.07 x 23.91 degree field of view and 11.02 m required depth; defects: manifest protocol 2025-03-26 against the measured 2025-06-18, claimed registry id not found in the official registry; filing **#10650**.

**Also held, with the shelf named.** **37 queue filings**: a 16-filing FeedRail / Apify and RapidAPI fleet from one publisher (`benthepythondev00`: paid ZIP packs, real-estate, Docker Hub, Hex.pm, Instagram, TikTok, Threads, GitHub repository, StepStone and Amazon scrapers; scraping shelf, real-estate shelf already carried by Real Estate RapidAPI) and 21 others - Pintak (design-review shelf), FeedIRL (consumer events shelf), EU CRA OpenVEX and SBOM and Cleanroom DLP (local stdio, developer-compliance and secrets-scanning shelves), Fun Factory (consumer parenting shelf), Lukija (consumer education shelf), public-records-mcp (public-records shelf carried by ARC Public Record MCP and CourtListener MCP), profrank (consumer education shelf), MYG Data (financial-data shelf), LaunchPost (social scheduling shelf), Growth Intel CRM (CRM shelf carried by Flint CRM), 1of10 (video-research shelf), AgentCost Guard and CRAShield (local stdio), ATS Jobs and Hiring Signal Tracker (jobs-data shelf), permit-plot-plan-preflight (construction-data shelf), dagen life (gaming shelf), DJZS Trust MCP (crypto and trading shelf), LedgerLens (invoice-audit class taken by Invoice and Receipt QA MCP on December 23), live2d-psd-lint (creator-tooling shelf). **131 directory additions**: class-covered vendor documentation and small single-page listings; detail pages read for five (Alwaysright Marketing, afterSpark, Second Foreman ContextGuard, Velopact Sign, Slide - all on saturated shelves) and six names were already dispositioned by earlier passes (pslscore, seline-analytics, alertadata, valuedge, stock-analysis, myai, tierlistmaps).

## 🆕 December 24, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:00 MST** midday capture (**17:00Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** and all **21** came back **byte-identical** to the 17:00Z capture for **51,385** shard `<loc>` rows (plus priority **239** and remote **15**). Every per-map distinct count is unchanged (servers/1 **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each, /19 **229**), and the locale- and fragment-normalised union is **36,228 keys against 36,228** - **0 additions, 0 removals**. **0** `lastmod` rows at or after the **17:00Z** cutoff (newest **2026-12-24T13:20:42Z**). The **mcp.so** `/feed` served the same **30** card stamps (**0** in, **0** out); the queue ran **#10624-#10625**, **2** filings, and one became a guide: **Grades.com Reviews MCP**.

- [Grades.com Reviews MCP - 299 Tools for Review Operations](/hermes/mcp/servers/external/grades-com-reviews-mcp/) - **the official Grades.com review management server: 299 named tools and 18 prompts for reviews and search, replies drafted for approval, a 32-tool Review Disputes workflow, AI Reputation across ChatGPT, Perplexity, Gemini and Claude, a Competitor Map and multi-location and agency rollups.** Measured: keyless `initialize` and `tools/list` on `https://mcp.grades.com/mcp` each **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.grades.com/.well-known/oauth-protected-resource"` and a JSON-RPC -32001 body; protected-resource document **200** at the bare and `/mcp`-suffixed routes with **5** scopes (`reviews:read`, `reviews:write`, `companies:read`, `companies:write`, `directory:read`) and an authorization server on `app.grades.com/mcp/oauth` (metadata **200**, PKCE S256, dynamic registration); server card **200** at **705,823 bytes**, **299** tools all annotated (**139** `readOnlyHint: true`), **18** prompts; vendor docs families sum to **298** tools against 299 names (defect recorded); server card version is a git sha against registry `com.grades/review-management` **0.130.0** (`isLatest`, published 2026-12-24T05:49:02Z); documented tier, no account created, no tool call made; pricing Starter **$29**, Pro **$149**, Premium **$399** a month, 14-day trial of Pro no card; filing **#10625**.

**Also held, with the shelf named.** **1 queue filing**: MCP Server Kit #10624 (a TypeScript template for remote MCP servers on Cloudflare Workers or Node, MIT, no hosted endpoint; developer-tooling class). The review-management shelf reading inherited from December 1 (reviewinc held as carried by More Good Reviews) is reversed for this server in the sweep report: the shelf holds one capability-level guide, and Grades.com adds tool-level documentation, a disputes workflow, AI Reputation and Impersonation Watch.

## 🆕 December 24, 2026 - Midday (2 Directory Additions, 2 Removed, 3 Feed Cards, 1 Guide)

Fired on the **10:00 MST** tick about seven hours after the **03:00 MST** night capture (**10:01Z**). `/sitemap.xml` names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** for **51,385** shard `<loc>` rows (plus priority **239** and remote **15**). Every per-map distinct count held (servers/1 **1,987**, /2 **1,990**, /3 **1,994**, /4 **1,999**, /5 **1,996**, /6 **1,999**, /7 to /18 **2,000** each, /19 **229**), and the locale- and fragment-normalised union is **36,228 keys against 36,228** - **2 additions, 2 removals**, both pairs a rename in one author namespace: `artemisfox112/heliotail-community` replaces `localcommander-community` and `sigli` replaces `sigli-mcp-rimsharoma-workers-dev`. **241** `lastmod` rows at or after the **10:01Z** cutoff over **145** keys (2 new, 143 restamps; newest **2026-12-24T13:20:42Z**). The **mcp.so** `/feed` rotated **3** in (`aws-diagnostics-mcp-138ff2`, `streetalpha`, `seline-analytics`) and 3 out; the queue ran **#10605-#10623**, **19** filings, all held, and one feed card was driven to a guide: **AWS Diagnostics MCP**.

- [AWS Diagnostics MCP - Read-Only AWS Account Health Check](/hermes/mcp/servers/external/aws-diagnostics-mcp/) - **five read-only tools that run an AWS account health check in order: inventory, cost waste, security posture, config drift and a severity-ranked JSON, Markdown and PDF report.** Measured: keyless `initialize` **200** on **2025-06-18** as `oneseven-aws-diagnostics` **1.30.0**, **5** tools all annotated `readOnlyHint: true`; `connect_and_inventory` with no arguments returned `connected: false` and the remote-mode message requiring a read-only `role_arn`; `cost_analyzer`, `security_scanner` and `config_drift_checker` each returned "Run connect_and_inventory first."; `report_generator` returned the same refusal plus the vendor CTA to `oneseventech.com/call`; a nonexistent `role_arn` returned `Could not assume the read-only role (NoCredentialsError)`; registry io.github.17WebDev/aws-diagnostics-mcp **0.1.0** (published 2026-12-24T01:35:14Z), PyPI **0.1.0**, MIT; defects: serverInfo 1.30.0 against registry 0.1.0, PyPI description still says private preview, vendor `/mcp/aws-diagnostics` page answers 405 to POST, error text arrives with `isError: false`; feed card `/servers/aws-diagnostics-mcp-138ff2`.

**Also held, with the shelf named.** **2 feed arrivals**: streetalpha (stock and crypto research shelf; 401 `invalid_token`, sign-in required) and seline-analytics (web-analytics shelf; 401 `invalid_token`). **19 queue filings**: monkeytester #10605 (agent QA and Playwright testing shelf, @ihyeon/qa-mcp #10521), volatiai-mcp #10606 (prior disposition, November 13), SpellingJoy #10607 (consumer education shelf), Priviy #10608 (consumer price-comparison shelf), OmniBridge MCP #10609 (local desktop automation shelf), code-search-mcp #10610 (code-intelligence shelf), Karma Jyotisha #10611 (astrology shelf), iNaturalist Places Search Scraper #10612 (Apify actor shelf), Mail for Agents #10613 (email sending shelf; 401), Tendik MCP #10614 (tender shelf saturated; 28 tools listed, `tools/call` 401), Dohodkin #10615 (regional payroll shelf), Appcanto #10616 (resubmission of #10450, app-store analytics shelf), AI Pricing MCP #10617 (AI pricing shelf; filing closed), DB AI Mirror #10618 (database tooling shelf), EvoLogikAI Contractor Tools #10619 (contractor and compliance shelf), The Company Database #10620 (company-registry shelf saturated; keyless initialize 200, `tools/call` 401 needing a free Bearer key), Public Data Desk x402 #10621 (x402 shelf), mcp-doctor #10622 and agentlint #10623 (CLI tools, not MCP servers). **2 directory additions** (both renames) and **3 feed cards**.

## 🆕 December 24, 2026 - Night (0 Directory Additions, 0 Removed, 0 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick six hours after the **21:00 MST** evening capture (**04:01Z**). `/sitemap.xml` still names **23** maps and **21** are server-bearing (nineteen shards, priority and remote); all answered **200** and all **21** came back **byte-identical** to the 04:01Z capture. Shard `<loc>` rows **51,375** (plus priority **236** and remote **15**), every per-map distinct count unchanged, and the union reads **36,228 keys on both captures** - **0 additions, 0 removals**. `lastmod` **48,111** rows, newest **2026-12-24T03:18:04Z**, **0** rows at or after the **04:01Z** cutoff. The **mcp.so** `/feed` served the same **30** card stamps (**0** in, **0** out). The queue ran **#10599-#10604**, **six** filings, and two were driven to guides: **ExhibitView Legaltech Intelligence #10599** and **SeamTrip #10604**.

- [ExhibitView Legaltech Intelligence MCP - Deals and Events](/hermes/mcp/servers/external/exhibitview-legaltech-intelligence-mcp/) - **seven keyless tools and five prompts over a sourced legaltech deals and events database: funding rounds and acquisitions from 2026, legal and legaltech conferences through 2027, every record carrying its source links.** Measured: keyless `initialize` **200** on **2025-06-18** as `exhibitview-legaltech-deals` **0.3.0**, **7** tools, **5** prompts; `search_transactions` "AI contract review startups acquired" returned Legly acquired by Oneflow AB 2026-12-17 (price about SEK 19.6M in the notes, structured amount null); `resolve_company` harvey.ai returned Harvey with 8 ids; `get_company_history` 4 reviewed and 4 pending hidden; `summarize_activity` 1 unique deal with subtotals withheld; `search_events` 77 matches, 8 undated hidden; `get_event` DRI 2027 record with `review_status: supplied_unverified`; deals `2026-12-22.6` covers 2026-01-01 to 2026-12-22 and `exhaustive: false`; registry io.github.exhibitview-net/legaltech-intelligence 0.3.0; filing #10599.
- [SeamTrip MCP - Asia Trip Planner With Timetables](/hermes/mcp/servers/external/seamtrip-mcp/) - **seven keyless tools that plan door-to-door trips in 17 Asian countries: routes with typical times and prices, a connection checker after a flight lands, place guides and partner booking links.** Measured: keyless `initialize` **200** on **2025-06-18** as `seamtrip` **1.2.0**, **7** tools; `list_countries` 17 countries, 104 destinations; `get_route_options` Bangkok to Koh Tao 5 options from **930 THB** overnight to **5,320 THB** fastest, `times_confirmed_with_operator: false`; `check_connection` BKK 14:30 to Koh Tao `not_today`, 0 onward ways, next-morning plan B at 4,950 THB; `plan_trip` 9-night plan with Thong Lo stay area at 1,900 THB and a warning that stops add to 7 nights; `destination_guide`, `list_destinations`, `booking_links` driven; `data_note` states partner commission and no booking; registry com.seamtrip/mcp 1.2.0; filing #10604.

**Also held, with the shelf named.** **4 queue filings**: LiveFaceSwapAI #10600 (consumer face-swap shelf; keyless **200**, **4** tools), GuardVibe #10601 (a listing-update request to mcp.so, not a new submission; no catalogue entry), video-lite #10602 (local stdio Node ffmpeg wrapper, registry io.github.zzhjjd100-dot/video-lite 0.1.0; video-processing shelf beside Muxara; the same author's plugins were held on the previous pass) and SaveSlot #10603 (agent memory and structured-state shelf, saturated; OAuth **401** with a protected-resource pointer listing five `saveslot.*` scopes). **0 directory additions and 0 feed cards**: the flat canonical is proven three ways - byte-identical maps, an identical key set, and zero `lastmod` rows after the cutoff.

## 🆕 December 23, 2026 - Evening (477 Directory Additions, 0 Removed, 1 Feed Card, 4 Guides)

Fired on the **21:00 MST** tick eleven hours after the **10:00 MST** midday capture (**17:00Z**). `/sitemap.xml` now names **23** maps and **21** are server-bearing (nineteen numbered shards, priority and remote); all answered **200** for **51,375** shard `<loc>` rows (plus priority **236** and remote **15**). Every per-map distinct count held except `servers/18` **1,752 to 2,000**, with a new `servers/19` at **229**. The **35,751**-key baseline and the union at **36,228** give **477 additions and 0 removals** (484 raw adds collapse to 477 after `%23` fragment normalisation). All 477 sit in `servers/18` (248) and `servers/19` (229): 25 `apify-com-*` actors, 325 other single-segment pages and 127 namespaced listings. **1,621** `lastmod` rows at or after the **17:00Z** cutoff over **1,151** keys (477 new, 674 restamps; newest **2026-12-24T03:18:04Z**). The **mcp.so** `/feed` rotated **1** in (**pslscore-a46597**, held) and 1 out; the queue ran **#10565-#10598**, **34** filings, and four were driven to guides: **Endpoint Factory #10578**, **SpecForge #10580**, **Invoice and Receipt QA #10584** and **Merkle Proofs and Proof of Reserves #10592**.

- [Endpoint Factory MCP - SEC 8-K Deadlines for Agents](/hermes/mcp/servers/external/endpoint-factory-mcp/) - **eight keyless tools over SEC 8-K filings: 501 listing and trading deadlines, 343 merger outside dates, 847 merger terms and 167 reverse splits, each row carrying the source sentence and the sec.gov link, plus a Python upgrade check.** Measured: keyless `initialize` **200** on **2025-06-18** as Endpoint Factory **1.0.0**, **8** tools, `mode: preview`; `sec_listing_deadlines` RIBB request_hearing deadline 2026-06-11 and GOCO trading_suspension 2026-06-16 under rule 5550(b)(2); `sec_merger_terms` CMRC $4.15 cash per share filed 2026-12-23; `sec_reverse_splits_upcoming` LGVN 1-for-10 new CUSIP 54303L302; `python_upgrade_check` pandas 1.5.3 to 2.2.3 removed `pandas.DataFrame.append` and changed the `pandas.read_csv` signature; `esports_model_track_record` 39 graded forecasts, log loss 0.6796 against 0.6931; defects: registry 1.2.0 and 1.2.1 against serverInfo 1.0.0, preview payment mode with no x402 protocol set; filing #10578.
- [Merkle Proofs MCP - Proof of Reserves and Inclusion](/hermes/mcp/servers/external/merkle-proof-of-reserves-mcp/) - **five keyless tools that build and verify Merkle proofs, prove a Bitcoin transaction in a block from two explorers, and report what ten exchanges' proof of reserves covers.** Measured: keyless `initialize` **200** on **2025-06-18** as merkle-proof-of-reserves **1.0.0**, **5** tools; `exchange_proof_of_reserves` 10 exchanges, all `reserves_and_liabilities`, four snapshots null (Binance's page refuses automated requests), Crypto.com snapshot 2022-12-07; `build_merkle_tree` sha256 root `1f2829c6...`; `verify_merkle_proof` valid true then false on a tampered leaf; `verify_bitcoin_inclusion` genesis tx proven in block 0 with 981,387 confirmations; only Binance, Bitget, Bybit, Gate and Kraken can be re-verified from a customer file; registry io.github.marginsystems/merkle-proof-of-reserves 1.0.0; filing #10592.
- [SpecForge MCP - OpenAPI Diff and Webhook HMAC Tools](/hermes/mcp/servers/external/specforge-mcp/) - **nine keyless tools: OpenAPI and MCP schema diffs, deterministic mocks, HMAC signing and verification for Stripe, Polar, GitHub and Lemon Squeezy, a replay inbox and a seven-check MCP server audit.** Measured: keyless `initialize` **200** on **2025-03-26** as specforge-mcp **1.2.0**, **9** tools, server card 200; `audit_mcp_server` self-audit score **100**, grade **A**, 9 tools, 1,438 tokens, CORS `OPTIONS 204` with `Access-Control-Allow-Origin: *`; `sign_webhook_headers` Stripe matched a manual HMAC-SHA256; `verify_webhook_hmac` verified then invalid on a one-byte body change; `diff_mcp_tools` flagged `REQUIRED_PARAM_ADDED` breaking and `TOOL_ADDED` non-breaking, tokens 35 to 69; `diff_openapi_specs` flagged a new required query parameter; registry io.github.specforge-dev/specforge-mcp 1.0.0 to 1.2.0; replay inbox tools not driven; filing #10580.
- [Invoice and Receipt QA MCP - Decimal Invoice Audit](/hermes/mcp/servers/external/invoice-receipt-qa-mcp/) - **five keyless deterministic tools: exact-decimal invoice arithmetic with one-line fixes, duplicate charge detection, invoice fraud screening, field normalization and margin and breakeven maths.** Measured: keyless `initialize` **200** on **2025-06-18** as invoice-receipt-qa **1.0.0**, **5** tools; `audit_invoice_math` on a line stated 900.00 for 2 x $500 returned `needs_fix` score 20, "4 of 5 checks failed", computed subtotal 1,150.00, tax 115.00 and total 1,265.00 with `IR-MATH-01`; `detect_duplicate_charges` three same-reference Adobe charges `duplicates_found` 100; `screen_invoice_fraud` `caution` 30; `normalize_financial_fields` refused to guess 03/04/2026; `calc_margin_breakeven` net profit 14.55, margin 58.20%; defect: an unrecognised argument was silently ignored and fees computed at zero; registry io.github.imloveleejoy-code/invoice-receipt-qa 1.0.0; filing #10584.

**Also held, with the shelf named.** **1 feed card**: pslscore-a46597 (appearance-scoring shelf, outside business scope). **27 queue filings**: a wellversed five-actor Apify fleet #10565-#10569 (licence-verification shelf), bb84 Wallet #10570 (crypto wallet shelf), PipeDM #10571 (social DM shelf), Otobiz #10572 (social scheduling shelf), Flint CRM #10573 (CRM shelf), Domain Hound #10575 (domain and naming shelf; keyless, 6 tools), FreePDFLab #10577 (exam-forms shelf), Instagram Posts Scraper #10579 (Apify scraper shelf), Allius #10581 (privacy shelf), APIKami #10582 (data-aggregator shelf; `tools/call` returned -32001 Unauthorized), Vehicles.dev #10583 (vehicle-data shelf), the two MCPlix siblings CS and Review Safety QA #10585 and Web SEO, OG and WCAG Audit #10586 (same engine as the shipped invoice QA; single-author fleet), APIHub Data Services #10587 (data-services shelf), CloneSite #10588 (web-clone shelf), four zzhjjd100-dot local plugins #10589, #10590, #10595, #10596 (personal-productivity shelf), HYDRA #10591 (crypto token-risk shelf), Health Vietnam #10593 (403 suspicious_client_blocked from this egress), PhoneOnPC #10594 (device-automation shelf) and RefMuse #10597 (game-art shelf). Two listing corrections (#10574, #10576) and one duplicate (#10598 Tik2Text, already catalogued). **The wave**: 477 new slugs left on their class shelves.

## 🆕 December 23, 2026 - Midday (2 Directory Additions, 2 Removed, 3 Feed Cards, 2 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:01 MST** night capture (**10:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **51,088** shard `<loc>` rows (plus priority **228** and remote **15**). Every per-map distinct count held: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/17` **2,000** each and `servers/18` **1,752**. The baseline's **35,753** lines dedupe to **35,752** keys after `%23` fragment normalisation, and the union reads **35,752** with the remote map: **2 additions** (`ecomeye-mcp`, `things-mcp`) and **2 removals** (`geordy-ai`, `everytranscript-com-mcp`), with `clockwise` intact through the remote map. **200** `lastmod` rows at or after the **10:01Z** cutoff over **179** keys, all baseline restamps (newest **2026-12-23T14:53:37Z**). The **mcp.so** `/feed` rotated **3** in (all held: conduit-router, hireflix, norm3d) and 3 out; the queue ran **#10542-#10564**, **23** filings, and one was driven to a guide: **Builderlog Ad Compliance #10555**, with **EcomEye** shipped from a directory addition.

- [Builderlog Ad Compliance MCP - Ad Copy Preflight](/hermes/mcp/servers/external/builderlog-ad-compliance-mcp/) - **local zero-dependency deterministic checker for ad copy against US FTC, UK ASA, AU ACCC, Canada Ad Standards, EU (DE/SE) DSA and TikTok Shop rules: 14 built-in rules, a risk verdict and three compliant rewrites.** Measured: npm package `builderlog-ad-compliance-mcp` **1.0.0** installed and driven over stdio, `initialize` on **2025-06-18** as `free-ad-compliance-mcp` **1.0.0**, **2** tools; `list_compliance_rules` returned **14** rules over six markets; `"Clinically proven to cure acne in 3 days. GUARANTEED RESULTS!"` returned **HIGH RISK** with **7** fails, `"#ad Our coffee beans..."` on US and UK returned **LOW RISK (PASS)**, and `"Best sleep supplement on the market. Cures insomnia fast."` on TikTok Shop returned **HIGH RISK** with the missing-disclosure and `TTS_BANNED_HEALTH_DISEASE` findings; defects: serverInfo name differs from the package name, fourteen keyword rules only; filing #10555.
- [EcomEye MCP - Shopify Listings From Product Links](/hermes/mcp/servers/external/ecomeye-mcp/) - **OAuth-gated hosted MCP whose 44 tools turn pasted product links into complete Shopify listings with AI images, on a credit meter.** Documented tier: endpoint answered **401** with `WWW-Authenticate: Bearer resource_metadata` pointer, protected-resource document read with scopes `read`, `pages:write`, `batches:write`, `stores:write`, `templates:write`, authorization-server metadata with PKCE S256, dynamic registration returned **201**; the OpenAPI 3.1.1 document carries **44** operations (19 read-scope); a complete listing costs about **6** credits and spending calls ask with `409 credit_confirmation_required`; bundles from €1.15 to €0.96 per listing; registry `com.ecom-eye/ecomeye` **1.0.0**; sitemap addition `servers/ecomeye-mcp`.

**Also held, with the shelf named.** **3 feed arrivals**: conduit-router-by-pipavia (LLM gateway and x402 shelf; keyless 200, 12 tools driven), hireflix (hiring and interview shelf; 401), norm3d (AEC and BIM shelf; 401 with protected-resource pointer). **22 queue filings**: Sunfield Cloud Blender #10542 (platform-bound Blender 5.2.5 sandboxes), MediaOS #10543 (Meta ads and CPA tracker shelf), haosouku #10544 (Chinese cloud-drive and media search shelf), Craft Podium #10545 (finance and developer utility shelf), Aifly Tools #10546 (tool-directory shelf; 4 keyless tools driven), HyperFrames #10547 (AI video generation shelf), MaxHub #10548 (Chinese social data shelf), Crawler #10549 (macOS Apple Silicon code-recon shelf), true-solar-time-bazi-audit #10550 (BaZi and Chinese calendar shelf), irs-fax-preflight #10551 (fax and IRS filing shelf carried by FaxUp), DataCedar #10552 (stock-research shelf saturated; 16 keyless tools driven), Spatius #10553 (AI avatar and talking-video shelf), Sagatyr #10554 (agent social shelf, prior disposition #10416), Citelyn #10556 (AEO and AI citation tracking shelf), Agent World #10557 (agent social and bounty shelf; execution-keyed `-32001`), Stepthrough #10558 (tool-directory shelf), JieFeng Amazon #10559 (Amazon seller research shelf; endpoint 404), K-Saju #10560 (BaZi and Korean calendar shelf), agent-memory-lite #10561 (agent memory shelf), spanpaw-lite #10562 (local file reading shelf), AutomatePage #10563 (social scheduling shelf), ai-memory listing correction #10564 (not a submission). The other canonical addition, `servers/things-mcp`, is the official Things to-do app server (Mac local and cloud) and is held as platform-bound.

## 🆕 December 23, 2026 - Night (499 Directory Additions, 7 Removed, 2 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:01 MST** evening capture (**04:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **51,167** shard `<loc>` rows (plus priority **236** and remote **15**). Every per-map distinct count held except `servers/18` **1,262 to 1,752**: the locale- and fragment-normalised union is **35,753 against 35,261**, **499 additions and 7 removals** (six fragment-form flips and one genuine removal, `servers/descovo-com-docs`). **488** of the 491 `servers/18` additions carry a `2026-12-23T00:xxZ` stamp, the previous window's listings arriving late through the shard refill. **68** `lastmod` rows at or after the **04:01Z** cutoff over **68** keys, all baseline restamps (newest **2026-12-23T06:23:35Z**). The **mcp.so** `/feed` rotated **2** in (**slimsnap** and **quick-sop**, both held) and 2 out; the queue ran **#10520-#10541**, **22** filings, and two were driven to guides: **Infracircle #10526** and **AIVoiceDB #10530**.

- [Infracircle MCP - Bare Metal Server Price Search](/hermes/mcp/servers/external/infracircle-mcp/) - **keyless remote search over bare metal dedicated server prices from thousands of providers: cores, RAM, storage, budget, country, provider rating, 90-day outages and the order page.** Measured: keyless `initialize` **200** on **2025-06-18** as `infracircle` **1.0.0**, **2** tools; `find_servers` 8 cores / 32 GB / under $100 / DE returned Unihost OVE-R2 at **$93.97** plus **$69.38** setup, value **2.89** against a usual price of **$271.57**; `recommended: false` at $50 returned **471** rows from **$5.00**; one-per-provider off returned **62,393** listings against **3,275**; `get_provider` Hetzner rating **3.0** from **3,804** reviews, **115** in stock, cheapest **$65.96**; registry `dev.infracircle/infracircle` **1.0.2** isLatest against serverInfo 1.0.0; filing #10526.
- [AIVoiceDB MCP - ElevenLabs Voice Casting and Dec 31 Cutoff](/hermes/mcp/servers/external/aivoicedb-mcp/) - **keyless remote for ElevenLabs voice casting: 17 measured voices, a use-case matcher, a WPM duration estimator and a scanner for the 19 Default voice IDs retiring December 31, 2026.** Measured: keyless `initialize` **200** on **2025-03-26** as `aivoicedb` **1.2.0**, **7** tools all driven; `browse_voices` **17** voices (Tim Hook 215 WPM, 4,482 adds); `check_deprecated_voice_ids` flagged George as `critical_dec31` with replacement Eldrin (`6WwXjDDEMyNmFG95zycZ`); `get_dec31_replacement` Brian to Sawyer (`8dEUmyPMdDdK91vboYih`), Adam `default_unlisted`; ElevenLabs' help page confirms **19** replacements and the **2026-12-31** expiry; registry `io.github.aivoicedb/aivoicedb` **1.2.0** isLatest; filing #10530.

**Also held, with the shelf named.** **2 feed arrivals**: SlimSnap (platform-bound Mac and Windows desktop capture reader) and Quick SOP (OAuth remote, SOP shelf). **20 queue filings**: MeetMyAgent #10520 (AI-employee shelf, prior disposition), @ihyeon/qa-mcp #10521 (agent QA shelf), three getascraper listings #10522-#10524 (Apify scraper shelf), motionprompt-mcp #10525 (AI video prompt shelf), Elora Grid #10527 (electrical CAD shelf), Kesy #10528 (phone-receptionist shelf), Adamant OS #10529 (vendor knowledge-base shelf), Nano Banana 3 and Veo 3.1 #10531 (AI video generation shelf), ead-factory #10532, gocertius #10533 and ead-enterprise-suite #10534 (e-signature shelf), Fizzdoc #10535 (document-utility shelf, prior disposition), Pipedream to n8n Migration #10536 (workflow migration shelf), US Regulatory and Recall Monitor #10537 (recall and regulatory shelf, RecallsAPI), agent-memory-mini #10538 (agent memory shelf), veerswap-mcp-http #10539 (crypto swap shelf), DepthFeed #10540 (prediction-market shelf) and Truenoon BaZi #10541 (BaZi and Chinese calendar shelf). **The wave**: 498 server slug additions - 31 `apify-com-*` actor listings, 355 other single-slug pages and 112 namespaced listings - left on their class shelves.

## 🆕 December 22, 2026 - Evening (0 Directory Additions, 1 Removed, 1 Feed Card, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:01 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,606** shard `<loc>` rows (plus priority **231** and remote **15**). Every per-map distinct count held except `servers/6` **2,000 to 1,999** and `servers/18` **1,263 to 1,262**, and the locale- and fragment-normalised union is **35,262 against 35,263, 0 additions and 1 removal** (`servers/tailkits-com-ui`). **153** `lastmod` rows at or after the **18:01Z** cutoff over **136** keys, all baseline restamps (newest **2026-12-22T22:26:45Z**). The **mcp.so** `/feed` rotated **1** in (**camping-australia**, shipped) and 1 out (**zinn-hub**); the queue ran **#10488-#10519**, **32** filings, and two were driven to guides: **OpenGenogram Symbols #10506** and **Beagle 401(k) #10508**.

- [Beagle 401(k) MCP - Form 5500 Plan Lookup](/hermes/mcp/servers/external/beagle-401k-mcp/) - **keyless remote server answering employer 401(k) questions from public Form 5500 filings: where to log in, whether the plan is active, employer contributions and cost per account.** Measured: keyless `initialize` **200** on **2025-06-18** as `beagle-401k` **1.0.0**, **4** tools all driven; `search_401k_plans` Microsoft returned plan **87240** (183,509 participants, Fidelity NetBenefits) and Walmart AR returned plan **72206** (1,970,230 participants, Merrill Benefits OnLine); `get_401k_plan` 87240 gave EIN 911144442, plan year 2025, **$77.9 billion** in assets, **$241** per account, filed July 24, 2026; the provider list holds **35** providers summing to **104,129** plan counts (Guideline **39,858**); registry `com.meetbeagle/401k-plans` **1.0.1** isLatest; filing #10508.
- [OpenGenogram Symbols MCP - 177 Genogram Symbols](/hermes/mcp/servers/external/opengenogram-symbols-mcp/) - **keyless reference for 177 genogram symbols under CC BY 4.0: meaning, how to draw each one, eight drawing rules, seven printable sheets and ready citations.** Measured: keyless `initialize` **200** on **2025-06-18** as `opengenogram` **1.0.0**, **5** tools all driven; `search_symbols` divorce **3**, zigzag **6**; `explain_symbol` divorce returned when_to_use, common_mistake, an SVG and four similar symbols; `cite_notation` returned five formats at Zenodo DOI **10.5281/zenodo.24801618**; registry `com.opengenogram/symbols` **1.0.0** isLatest; filing #10506.
- [Camping Australia MCP - Campsites, Weather, Toilets](/hermes/mcp/servers/external/camping-australia-mcp/) - **keyless remote server over Australian campsites with 22 tools: campsite search, 14-day weather, the national public toilet map, live campervan prices and a gear shop.** Measured: keyless `initialize` **200** on **2025-06-18** as `camping-australia` **1.6.1**, **11** keyless tools all driven and **11** sign-in gated; `get_regions` **72** regions summing **7,473** entity counts; `find_nearest_toilets` returned three Hyams Beach sites from the National Public Toilet Map; `search_campervans` Melbourne returned **98** offers from **AUD 312**; registry `au.com.trip-planner/camping-australia` **1.6.1** isLatest; feed card `/servers/camping-australia`.

**Also held, with the shelf named.** **30 queue filings**: Shortmaker #10488 (AI video shelf), WhatKit #10489 (WhatsApp shelf), LoanGlass #10490 (finance-rate shelf), DroidXRay #10491 (platform-bound: Android device and adb), Family Trees #10492 (OAuth 2.1 genealogy, no class owner in the tree), GameSlop #10493 (game-launch and SEO shelf), Postie #10494 (social scheduling shelf), StudioMeyer RAG #10495 (document RAG shelf), Origin MCP #10496 (platform-bound: Windows and a licensed Origin app), freemeansfree #10497 (link-in-bio shelf), Roam Virtual Office #10498 (virtual-office and meeting shelf), Geordy #10499 (SEO shelf), the four RapidAPI listings #10500-#10503 (RapidAPI scraper shelf), Skytropic Sky #10504 (agent memory shelf), Thor NBA and NFL #10505 (sports-data shelf), LeadCut #10507 (local-leads shelf), Astrology API #10509 (astrology shelf), GeocodingAPI.dev #10510 (geocoding shelf), ToolResolve #10511 (developer-utilities shelf), Reducer #10512 (podcast shelf), Sidechair #10513 (trading shelf), CF-10 DB-Stream #10514 (developer tooling shelf), Bifolo #10515 (translation shelf), MCP Tool Watch #10516 (x402 and monitoring shelf), WorkEmailFinder #10517 (email-infrastructure shelf), kdev #10518 (developer tooling shelf) and Aurum Transfers #10519 (travel shelf).

## 🆕 December 22, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 1 Feed Card, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:01 MST** midday capture (**17:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,615** shard `<loc>` rows (plus priority **230** and remote **15**). The locale- and fragment-normalised union is **35,264 on both bases, 0 additions and 0 removals**, and the raw-form key set was also identical, with **0** `lastmod` rows at or after the **17:01Z** cutoff (newest **2026-12-22T14:38:57.989Z**). The **mcp.so** `/feed` rotated **1** in (**vitalsentinel**, held on the SEO and site-monitoring shelf) and 1 out (**scrt-link**); the queue ran one filing, **#10487**, shipped as **Eos Programmer**.

- [Eos Programmer MCP - Stage Lighting Console Control](/hermes/mcp/servers/external/eos-programmer-mcp/) - **natural-language programming for ETC Eos stage lighting consoles over OSC, with AI cues in a sandbox cue list until a person promotes them.** Measured: cloned at **0.1.2** (MIT, Python 3.12+); `initialize` **2025-06-18** as `eos-programmer`, **51** tools, **2** prompts, **11** resources; `load_show` on the `nomad_export.asc` fixture returned **9 channels**, **3 groups**, **0 cues**; against the repository's OSC test double `create_scene_in_sandbox` recorded cue **1.0** in sandbox list **99** with `Record Cue 99 / 1 # #`, and every command was read back from the `/eos/newcmd` log; registry `io.github.hufcat05/eos-programmer` publication pending; filing #10487.

## 🆕 December 22, 2026 - Midday (8 Directory Additions, 2 Removed, 5 Feed Cards, 2 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:01 MST** night capture (**10:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,615** shard `<loc>` rows (plus priority **230** and remote **15**). Every per-map distinct count held except `servers/6` **1,999 to 2,000** and `servers/18` **1,257 to 1,263**; the locale- and fragment-normalised union is **35,263 against 35,257, 8 additions and 2 removals** - `ganttpro-mcp` renames `usefulapi-io-ganttpro` and `www-izlx-de` was the domain-slug listing for the catalogued FlightScout guide. **227** `lastmod` rows at or after the **10:01Z** cutoff over **148** keys (8 arrivals, 140 restamps), newest **2026-12-22T14:38:57.989Z**. The **mcp.so** `/feed` rotated **5** in and **5** out. The queue ran **#10472-#10486**, **15** filings, and two were driven to guides: **PatchGuard #10472** and **JointLib #10480**. The six other arrivals and the 13 held filings are named with their shelves in the sweep page.

- [JointLib MCP - Eurocode Checks From Chat](/hermes/mcp/servers/external/jointlib-mcp/) - **keyless Eurocode calculator catalogue for structural engineers: 15 tools, a 66-id catalogue and a studio endpoint behind OAuth.** Measured: keyless `initialize` **200** (text/event-stream) on **2025-06-18** as JointLib **1.0**, **15** tools; `find_calculator` `total_in_catalog` **66**; steel buckling HEB 200 S355 returned `N_b,z,Rd` **1,880 kN**, utilisation **0.16**, OK; `rc_section_capacity` returned `M_Rd` **114 kNm** against 150 kNm (**NOT OK**); `bearing_capacity_ec7` `R_k` **5,840 kN**; `slope_stability` **FS 1.47**; `/mcp/studio` **401**; registry `com.jointlib/jointlib` **1.1.0** published **2026-12-22T13:29:20Z**; filing #10480.
- [PatchGuard MCP - Supabase RLS Security PR Guard](/hermes/mcp/servers/external/patchguard-mcp/) - **offline stdio server with 25 deterministic rules across Supabase RLS, Edge Functions, Next.js and MCP configs, plus a dry-run RLS fix migration.** Measured: repository cloned at **0.2.1** (MIT, zero runtime dependencies), `node bin/patchguard.js mcp` answered **2024-11-05** as `patchguard` **0.2.1**, **5** tools; on `test/fixtures/vulnerable-app` **13 critical, 15 high, 3 medium**, score **0**, verdict **BLOCK**; `generate_rls_fix_sql` returned a migration enabling RLS on `public.orders`; a 5,984-file repository scan returned 1 finding in 1,760 ms; npm `patchguard` **404**, install `npx -y github:zaca-afk/patchguard#v0.2.1 mcp`; filing #10472.

## 🆕 December 22, 2026 - Night (0 Directory Additions, 0 Removed, 0 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:01 MST** evening capture (**04:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,675** shard `<loc>` rows (plus priority **239** and remote **15**). Every per-map distinct count held, and the locale- and fragment-normalised union is **35,257 on both bases, 0 additions and 0 removals**: the only movement was 7 raw fragment-form keys in and 6 out on slugs that stay in the union. **0** `lastmod` rows at or after the **04:01Z** cutoff (newest **2026-12-22T03:59:43.521Z**). The **mcp.so** `/feed` rotated nothing; the queue ran **#10455-#10471**, **17** filings, and two were driven to guides: **Process Scout #10455** and **NuclearSimulator Physics MCP #10470**.

- [Process Scout MCP - 102 Business Processes in Chat](/hermes/mcp/servers/external/process-scout-mcp/) - **keyless read-only Gami Lab server that maps a company against 102 business processes in 8 areas through a five-question chat diagnosis, scores documented coverage and drafts teammate questions.** Measured: keyless `initialize` **200** on **2025-03-26** as `company-process-map` (title Process Scout) **1.0.0**, stateless; `tools/list` **5** tools, all read-only annotated; `list_process_areas` returned 8 areas and 102 processes (catalog v1.8.0); `diagnose_company_processes` returned **0.4% documented** with 2 traces spotted and Finance and Accounting as the bottleneck; `get_process_guide` returned the Client invoicing guide and a clean `isError` on an unknown id; registry `ai.gamilab/process-scout` **1.0.0** published **2026-12-06T18:31:00Z**; filing #10455.
- [NuclearSimulator Physics MCP - Blast Scaling Reference](/hermes/mcp/servers/external/nuclearsim-physics-mcp/) - **MIT-licensed local stdio server that returns Glasstone and Dolan nuclear effects radii offline from a 240-point lookup table: four tools, two resources and one prompt.** Measured: npm `nuclearsim-physics-mcp` **1.0.0** installed and driven over stdio, `initialize` on **2025-06-18** as `nuclearsim-physics-mcp` **1.0.0**; 15 kt airburst fireball **266 m**, 5 psi **1.65 km**, thermal **1.84 km**; 1000 kt surface 5 psi **4.65 km**, thermal **12.3 km**; `compare_yields` Tsar Bomba **13.08x** the 5 psi radius and **26.028x** the thermal radius at **3333.333x** the yield; 12 historical devices and 36 reference locations; registry `io.github.kstling/nuclearsim-physics-mcp` **1.0.0** published **2026-12-22T09:24:56Z**; filing #10470.

**Also held, with the shelf named.** **15 queue filings**: Mirtung B2B Intel #10456, Growth Sales #10457 and SEO Media #10458 as one Apify-actor fleet (three npm packages answered 200), Sinkto.Link #10459 (short-link shelf), MeeAww #10460 (AI video and image generation shelf), Davinci3D #10461 (platform-bound: Blender 5.2 LTS and Apple Silicon only), Xianshe Auto-Earn #10462 (GPU compute marketplace shelf), Faktuma #10463 (invoice shelf, keyless 200 with one create_invoice tool), ChannelSync Master #10464 (e-commerce operations shelf), Yarrow Eastern Metaphysics #10465 (astrology shelf, 13 tools, 11 free), PostNext #10466 (social scheduling shelf), Sajel #10467 (no-code workspace shelf), Lift Agent #10468 (consumer fitness shelf), igel-mcp #10469 (platform-bound: requires an IGEL UMS estate) and DesignPod #10471 (design shelf).

## 🆕 December 21, 2026 - Evening (416 Directory Additions, 1 Removed, 2 Feed Cards, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:01 MST** midday supplement capture (**18:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,675** shard `<loc>` rows (plus priority **239** and remote **15**). Every per-map distinct count held except `servers/6` **2,000 to 1,999** and `servers/18` **843 to 1,257**: the locale- and fragment-normalised union is **35,257** against **34,842**, **416 additions and 1 removal** (`tourcockpit-com`). **1,360** `lastmod` rows at or after the **18:01Z** cutoff collapse to **1,042** keys: **415** new keys in `servers/18` and **627** baseline restamps (newest **2026-12-22T03:59:43Z**). The **mcp.so** `/feed` rotated **2** in (**hi-doctor-mcp-b11874** and the agent card **fixture-ai-native-crm-agentic-gtm**, both held) and 2 out; the queue ran **#10422-#10454**, **33** filings, and one was driven to a guide: **DPX Inventory Sandbox #10437**. Two more guides came from the sitemap wave: **American Trades Index** and **DeedArc**.

- [DPX Inventory Sandbox MCP - Demand and Stockout Planning](/hermes/mcp/servers/external/dpx-inventory-sandbox-mcp/) - **keyless SupliiChain sandbox, eleven driven tools over a synthetic three-warehouse store: stock levels, stockout horizons, safety stock drift, ABC/XYZ, demand forecasts, supplier scorecards and dead stock.** Measured: keyless `initialize` **200** on **2025-06-18** as `dpx-inventory-sandbox` **1.0.0**; `tools/list` **11**; all 11 tools called; `get_exception_digest` ranked `DPX-SKU-015` at **$142,710.93 at risk, stockout in 13 days**; `calculate_safety_stock_drift` for `DPX-SKU-002` at 0.95 gave optimal safety stock **284**, reorder point **3,074** against inventory position **1,597**, drift **729**, `REORDER_NOW`; `get_supplier_performance_scorecard` ranked Great Lakes 45 to 51 and Pacific Rim 30 to 38.2; `run_time_series_forecast` ARIMA 30-day with p80/p95 bands; filing #10437.
- [American Trades Index MCP - US Construction Project Data](/hermes/mcp/servers/external/american-trades-index-mcp/) - **OAuth remote MCP over US construction projects from public records: who is building, stage with its date, value with its kind labelled, firms to call, projects by trade and county trades workforce data.** Measured: `initialize` **401** with `WWW-Authenticate` resource_metadata; protected-resource document **200** on both routes (scopes `ati:read`, `ati:research`); authorization-server document **200** on `api.americantradesindex.com` (S256, authorization code plus refresh token, `token_endpoint_auth_methods_supported: [none]`); metadata path on the resource host **404**; plans **$49-$399/mo**; registry `com.americantradesindex/american-trades-index` **1.1.1** published **2026-12-21T17:22:05Z**.
- [DeedArc MCP - UK Bridging Loan Quotes and Deal Chat](/hermes/mcp/servers/external/deedarc-mcp/) - **keyless guest quote and contact tools plus an OAuth deal workspace for UK bridging finance: review-and-confirm indicative quotes, saved cases, deal files, Deal Chat citations and support drafts.** Measured: keyless `initialize` **200** on **2025-06-18** as `deedarc` **1.0.0** at `/mcp/guest`; `tools/list` **2** public tools; `get_deedarc_contact` returned phone **+44 7575 539853** and verified dates; `get_indicative_quote` review reached `ready_for_review` with a 15-minute `review_id`, then the price step returned `no_price` ("Indicative pricing is paused"); keyless `list_deals` returned `isError` 404; registry `io.github.akii-technologies/deedarc-mcp-server` **1.0.0** published **2026-12-21T10:58:53Z**.

**Also held, with the shelf named.** **2 feed arrivals**: Hi Doctor (consumer health shelf; 401 with seven scopes) and Fixture (CRM and sales-engagement shelf). **32 queue filings**: BiteFoundry #10422-#10431 as one vendor fleet (local office-connector shelf), Wavelet #10432 (messaging shelf), VoixCall #10433 (voice-calling shelf), Celmis #10434 (code-intelligence shelf), Real Estate RapidAPI #10435 (real-estate data shelf), Relocash #10436 (travel shelf), FundedOps MetaTrader #10438 (crypto and trading shelf), Fupi #10439 (short-link and QR class), mcp-safeguard #10440 and Skillhawk #10449 (MCP and agent-security shelves), TODO-ish #10441 (task-management shelf), WordPress Speed Audit #10442 (SEO and performance shelf), TranscribeAVideo #10443 (video-transcript shelf), Ad Video Shot List #10444 (marketing video shelf), Kennismigrant Sponsor Jobs #10445 (jobs shelf), BaZi Brief #10446 (astrology shelf), Impractical Motion #10447 (AI video generation shelf), Iris #10448 (update request for an existing listing), Appcanto #10450 (app-store analytics shelf), SynthCue #10451 (TTS and media shelf), Seventh Feed #10452 (tool-directory precedent), real200 #10453 (site-audit shelf) and Pryzm Memory #10454 (memory shelf). **The wave**: 415 server slug additions, **160** namespaced and **255** domain-form, **86** carrying a docs or connect path token; **20** `devart-ai-connectivity` (namespaced return of the DevArt fleet removed at midday), **19** `apify-com-*`, **13** `bitefoundry` (with the queue fleet), **28** `www-*`, **5** `mayleaf` and the rest left on their class shelf.

## 🆕 December 21, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 1 Feed Card, 1 Guide)

Fired on the **11:00 MST** tick one hour after the **10:01 MST** midday capture (**17:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,246** shard `<loc>` rows (plus priority **246** and remote **15**). The locale- and fragment-normalised union is **34,843 on both bases, 0 additions and 0 removals**, with **0** `lastmod` rows at or after the **17:01Z** cutoff (newest **2026-12-21T10:49:48Z**). The **mcp.so** `/feed` rotated **1** in (**ganttpro**, held on the project-management shelf) and 1 out; the queue ran **#10419-#10421**, three filings: **ThumbnailTest** shipped, google-creative-cli held on the browser-session wrapper shelf, and DataFlow A-share Level2 recorded unreachable from this egress.

- [ThumbnailTest MCP - YouTube Thumbnail A/B Testing](/hermes/mcp/servers/external/thumbnailtest-mcp/) - **YouTube thumbnail and title A/B testing behind OAuth 2.1: list channels and tests, read per-variation results, and start a new test.** Measured: `initialize` at `https://api.thumbnailtest.com/mcp` answered **401** with a `WWW-Authenticate` resource_metadata pointer; the protected-resource document answered **200** on both well-known routes (scopes `tests.read`, `analytics.read`, `tests.create`); the authorization-server document answered **200** on `app.thumbnailtest.com` (S256, authorization code plus refresh token, dynamic registration); `https://api.thumbnailtest.com/openapi` answered **200**: "ThumbnailTest API" 1.0.0, **8** paths, `POST /tests` with `THUMBNAIL`, `TITLE` and `THUMBNAIL_TITLE` types; API Access on Pro ($49) and Business ($99) only; filing #10421; no registry record at this pass.

## 🆕 December 21, 2026 - Midday (383 Directory Additions, 32 Removed, 4 Feed Cards, 4 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:01 MST** night capture (**10:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **50,246** shard `<loc>` rows (plus priority **246** and remote **15**). Every per-map distinct count held except `servers/18`, which rose from **492** to **843**: the locale- and fragment-normalised union is **34,843** against **34,492**, **383 additions and 32 removals**. The 32 removals are one vendor fleet, **31** `devart` slugs (`www-devart-com-mcp-*` and `www-nuget-org-packages-devart-mcp-*`, held as one catalogue on November 23) plus `pushtheme-app-agents`. A `lastmod` scan returned **13** rows at or after the **10:01Z** cutoff over **13** keys, all restamps. The **mcp.so** `/feed` rotated **4** in and 4 out; the queue ran **#10388-#10418**, **30** filings (#10411 absent), and four were driven to guides: **GetMovingTO**, **Network Lab**, **Runner Relay** and **Welltrainer**.

- [GetMovingTO MCP - Toronto Drop-in Recreation and Child Care](/hermes/mcp/servers/external/getmovingto-mcp/) - **seven keyless City of Toronto tools: drop-in swim, skate and fitness sessions by distance and time window, recreation centres, licensed child care and EarlyON centres, with fees quoted on every answer.** Measured: keyless `initialize` **200** on **2025-06-18** as `getmovingto-mcp` **0.4.0**; `tools/list` **7**; `resolve_location` **M6H 1P2** gave **43.6583283**, **-79.4438418**; `search_classes` `swim` free-only returned **25** classes all free; `find_nearby_classes` 3 km returned **20**, first Shinny: Child at Campbell Avenue Park; `ping pong` mapped to **Table Tennis**; `get_centre` name match returned `ambiguous: true`, `location_id` **3502** gave **19** classes, **19** free; `find_child_care` **10** of **48** in range (nearest 0.3 km, 28 licensed spaces); `find_earlyon` **10** of **32**, **24** with a drop-in that day; filing #10390; registry `to.getmoving/getmovingto`.
- [Network Lab MCP - Cisco DevNet Lab Terminals for Agents](/hermes/mcp/servers/external/network-lab-mcp/) - **seven stdio tools: a lab topology, the operating instructions and observable tmux terminal sessions on real network devices, from Cisco's DevNet community repo.** Measured: PyPI `network-lab-mcp` **0.4.0** (Apache-2.0, 1 star) installed and driven over stdio; `initialize` **2025-06-18** as `network-lab-mcp` **0.4.0**; `tools/list` **7**; `get_active_topology` returned `sample_lab`, **R1** and **R2** (iosxr) linked on `GigabitEthernet0/0/0/0`; `get_execution_instructions` returned the `getting_started` scenario and `cisco_platform_guidance`; `terminal_list` empty; `network-lab doctor` **15 PASS**, **4 WARN**, **0 FAIL**.
- [Runner Relay MCP - GitHub Actions Runners for Agents](/hermes/mcp/servers/external/runner-relay-mcp/) - **sixteen tools an agent uses to install, size, pay for and run GitHub Actions runners and on-demand Linux machines, prepaid per minute.** Measured: keyless `initialize` **200** on **2025-06-18** as `runner-relay` **1.2.1**; `tools/list` **16**; `tools/call` without a credential **401** `-32001`; `start` answered **200** with a GitHub App install link and a 24-hour credential; vendor guide dated **2026-12-14**: `runnerrelay-2core` **$0.0006**/min, `runnerrelay-4core` **$0.0012**, `runnerrelay-8core` **$0.0024**, $5 trial, $10 smallest top-up, concurrency **12** to **16** at $50; registry `com.runnerrelay/runner-relay` 1.2.1; MIT repo 0 stars; filing #10403.
- [Welltrainer MCP - 687 Tools for Brazilian Personal Trainers](/hermes/mcp/servers/external/welltrainer-mcp/) - **a Brazilian personal-trainer platform behind a two-scope OAuth grant: 687 tools over students, workouts, assessments, schedule, messages and billing, read-only or read-write chosen at consent.** Measured: `initialize` **401** with `WWW-Authenticate` resource_metadata; protected-resource document **200** (scopes `leitura`, `escrita`); authorization-server document **200** (S256, authorization code plus refresh token, dynamic registration); `/mcp/docs.json` **200**: total **687**, read **260**, write **231**, sensitive write **196**, direct **56**, **26** areas, limits **300** requests and **120** tool calls a minute; paid Escala plan only; registry `br.com.welltrainer/personal-trainer`; filing #10418.

**Also held, with the shelf named.** **4 feed arrivals**: loupe (mobile devtools shelf), tasklinkr (local services booking shelf), proxy-monster (proxy-vending shelf), quickbooks-desktop-via-conductor (accounting connector shelf). **27 queue filings**: Alert Invest #10388 and Lician #10397 (stock-research shelf saturated), Tixio #10389 (team-workspace shelf), Malleo #10391 (app-analytics shelf), BacklinkGPT #10392 and GWG SEO #10412 (SEO shelf saturated), Sciame.io x402 #10393 (x402 shelf), Instagram Audience Quality #10394, Lumen Actors #10398 and FastData Studio #10415 (Apify-actor shelf), Aria Consumer Insights #10395 (consumer-insights shelf), Pochi #10396 (social-publishing shelf), Marea Alcalina #10399 (restaurant storefront shelf), AZIT #10400 and Sagatyr #10416 (agent social shelf), Proxy Workbench #10401 (proxy shelf), AI Tresor #10402 (credential shelf), Paper Notes #10404 (research-paper shelf), DataSportsAPI #10405 (sports-data shelf), True Prices #10406 (price-comparison shelf), Alertadata #10407 (tender shelf saturated), MyAI #10408 (LLM inference shelf), MuseOn #10409 and Klint #10417 (creator-analytics and social-listening shelves), Sheepit AI #10410 (feature-flag shelf), Varadhi #10413 (mobile-app platform shelf), 8Hats #10414 (single-app assessment). **The wave**: 383 additions, **127** namespaced and **256** domain-form, **111** carrying a documentation or connect path token, led by **25** `www-*`, **18** `apify-com-*`, **14** `4eok-…-sslip-io-tools-*`, **7** `creasework`, **5** `secwork-hub`, **4** `sigmoid1723` and **4** `open-agent-utilities` slugs; **22** namespaced forms or prior dispositions already ledgered; the rest left on their class shelf.

## 🆕 December 21, 2026 - Night (0 Directory Additions, 0 Removed, 1 Feed Card, 3 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:01 MST** evening capture (**04:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **49,902** shard `<loc>` rows (plus priority **236** and remote **15**), every per-map distinct count identical to the 04:01Z capture and the raw shard count unchanged, and the locale- and fragment-normalised key set at **34,492 on both bases**: **0 additions, 0 removals**; **0** `lastmod` rows at or after the **04:01Z** cutoff (newest **2026-12-20T23:29:01Z**). The **mcp.so** `/feed` rotated **1** in and 1 out; the queue ran **#10369-#10387**, **19** filings, and three were driven to guides: **LEX ARGO**, **Data to AI** and **Stackwatch**.

- [LEX ARGO MCP - Argentine Case Law and Legislation](/hermes/mcp/servers/external/lexargo-mcp/) - **three keyless Spanish-language tools: 1.55 million Argentine court rulings, 556,000 laws, and the corpus statistics, with official links on every result.** Measured: keyless `initialize` **200** on **2025-06-18** as `lex-argo` mcp-externo 1.0.0; `tools/list` **3**; `estadisticas_corpus` counter **1,554,408** rulings and **556,758** laws, Jujuy **383,654**, Buenos Aires **346,775**, Chubut **319,323**; `buscar_jurisprudencia` `despido laboral` **3** results, first CUIJ **13-06844639-7** dated **2023-02-15**; `buscar_normativa` `IVA` returned Ley **23.349** at **21%**; registry `io.github.lujanpedrojoaquin-spec/lex-argo-mcp` 1.0.0 isLatest.
- [Data to AI MCP - 25-Platform Social and Commerce Data](/hermes/mcp/servers/external/datatoai-mcp/) - **five progressive tools over 285 social, creator, ad-library and commerce capabilities across 25 platforms, from $0.002 a call, with free discovery and quotes.** Measured: keyless `initialize` **200** on **2025-06-18** as Data to AI MCP (datatoai.app) **1.1.0**; `tools/list` **5**; `find` `xiaohongshu` **5** capabilities at **$0.002** and **$0.02**; `find` platform `tiktok` **5** at **$0.002**; `describe` returned the schema and price of `xiaohongshu.notes.comments.list`; `call` with `quote_only` returned **$0.02** over **200** credits at 10,000 per USD; `account` `authenticated: false`.
- [Stackwatch MCP - Vulnerability Alerts Triage for Agents](/hermes/mcp/servers/external/stackwatch-mcp/) - **OAuth-gated alerts and stack search for a vulnerability-monitoring service over code and servers, included in every plan including the trial.** Measured: `initialize` **401** with `WWW-Authenticate` resource_metadata; protected-resource document **200** with scope `mcp` and a docs link; authorization-server document **200** with S256 and authorization code plus refresh token grants; vendor help page names alert triage, stack search and fix lookup; registry `de.stackwatch/stackwatch` 1.0.0 isLatest.

**Also held, with the shelf named.** **17 queue filings**: StrataParse Labs #10369 (AI-visibility shelf; keyless 2 tools), CelebMakerAI #10371 (AI video shelf; 401 API key), DeutschPrep #10372 (exam-prep shelf; keyless 7 tools), SupaSEO #10373 (SEO audit shelf), TrainingLoad.ai #10374 (training-plan shelf; 401 PRM), IELTS Pathway #10375 (exam-prep shelf; keyless 9 tools), Viralytics #10376 (creator-analytics shelf; 401 PRM), soupup.ai #10378 (video-asset shelf; keyless 4 tools), Datailo #10379 (tender shelf; 401 PRM), REAL #10380 (developer-tool shelf; stdio), MidasLoot #10381 (price-comparison shelf; keyless 4 tools), Avokata #10382 (legal-research shelf; 401 PRM), CryptoIA #10383 (crypto shelf; keyless 6 tools), Vehicle Imagery #10384 (vehicle-data shelf; API key), HanziWorksheet #10385 (language-learning shelf; npm stdio), now8 Storefront #10386 (website-builder shelf; 401 PRM), Noidium #10387 (crypto shelf; 45 public tools). **1 feed arrival** (Stackwatch) shipped above; **1 feed removal**: phoneburner.

## 🆕 December 20, 2026 - Evening (0 Directory Additions, 0 Removed, 2 Feed Cards, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:11 MST** midday supplement capture (**18:11Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **49,902** shard `<loc>` rows (plus priority **236** and remote **15**), every per-map distinct count identical to the 18:11Z capture, and the locale- and fragment-normalised key set at **34,492 on both bases**: **0 additions, 0 removals**. A `lastmod` scan returned **163** rows at or after the **18:11Z** cutoff over **146** keys, all restamps. The **mcp.so** `/feed` rotated **2** in and 2 out; the queue ran **#10354-#10368**, **15** filings, and three were driven to guides: **Amply**, **Clayton Cybersecurity** and **Flight Scout**.

- [Clayton Cybersecurity MCP - CISA KEV, DNS and Compliance](/hermes/mcp/servers/external/claytoncyber-mcp/) - **fifteen keyless tools over the CISA KEV catalogue, statutory breach clocks, email and DNS grading, HTTP header grading and an MCP config linter.** Measured: keyless `initialize` **200** on **2025-06-18** as `claytoncyber-site` **3.0.0**; `tools/list` **15** (6 resources, 5 prompts); KEV `catalogVersion` **2026.12.18**, **1,861** entries, **459** for Microsoft and **34** for Fortinet (CVE-2026-142383); **10** compliance frameworks (NYDFS 500 **72 hours**, HIPAA **60 days**); `get_threat_wire` **8** advisories; example.com email grade **B** (82), DNS grade **D** (65), headers grade **F** (10); registry `io.github.claytoncybersecurity/claytoncyber-mcp` 3.0.0 isLatest.
- [Flight Scout MCP - Hidden-City and Live Flight Search](/hermes/mcp/servers/external/flight-scout-mcp/) - **five flight tools: live offers with booking links, a ranked fare calendar, destination exploration and a hidden-city scan, with a keyless daily trial.** Measured: keyless `initialize` **200** on **2025-06-18** as `flight-scout` **1.1.0**; `tools/list` **5**; JFK to LHR 2026-12-28 from **417.26 USD**; fare calendar cheapest **2026-12-31** at **382 USD**; `search_hidden_city_flights` JFK to LAX returned 0 candidates against a **303.77 USD** direct, `hidden_city_eligible: true`; trial 20 calls / 60 units a day; registry `de.izlx/flight-scout` 1.1.0 isLatest.
- [Amply MCP - In-App Campaigns and Store Price Changes](/hermes/mcp/servers/external/amply-mcp/) - **forty documented tools for in-app campaigns, mini-apps, analytics and App Store and Google Play price changes, behind an eight-scope OAuth grant.** Measured: `initialize` **401** `-32001` "Authorization required"; protected-resource document **200** at both well-known routes with eight scopes (`campaigns:read` to `apps:write`) and a bearer header method; vendor tool reference names **40** tools in five groups; `campaign_update` returns a campaign to draft and `price_batch_activate` sends changes to the two stores; registry `tools.amply/amply` 0.84.1 isLatest.

**Also held, with the shelf named.** **2 feed arrivals**: bluechatbox (agent messaging shelf; 401 with resource_metadata), sparkray (AI video generation shelf). **12 queue filings**: Devlytica #10355 (software-directory and LLM-pricing shelves; keyless 12 tools), x402Hub #10356 (x402 aggregator shelf; keyless 4 tools, 50 services), BullModel #10357 (LLM-pricing shelf; npm and PyPI 1.1.0), SkillSentry #10358 (agent-security shelf), FLOP Testnet status #10359 (crypto network-status shelf; keyless 8 tools, 436 validators), Crosstalk #10360 (agent-messaging shelf), Agent Hands Kit #10362 (desktop-automation shelf; Windows .NET build), Diasso Scan #10363 (subprocessor shelf), CheckMCP #10364 (supply-chain security shelf), ZeusAI #10365 (SEO audit shelf; keyless 27 tools), SpriteCanvas #10366 (game-asset shelf; 401), Riemann Wiki #10368 (research-novelty shelf; keyless 5 tools).

## 🆕 December 20, 2026 - Midday (967 Directory Additions, 1 Removed, 3 Feed Cards, 3 Guides)

Fired on the **10:00 MST** tick about seven hours after the **03:01 MST** night capture (**10:01Z**). `/sitemap.xml` names **22** maps and **20** are server-bearing (eighteen numbered shards, priority and remote); all answered **200** for **49,794** shard `<loc>` rows (plus priority **234** and remote **15**). `servers/1` to `servers/16` held every per-map distinct count, `servers/17` filled from **1,526** to **2,000** and a new `servers/18` arrived with **492** distinct keys: the locale- and fragment-normalised union is **34,492** against **33,526**, **967 additions and 1 removal** (a URL-form rename from `armdex-am-en-for-ai-agents` to `armdex`, so **966** net arrivals, **930** of them never ledgered). A `lastmod` scan returned **9** rows at or after the **10:01Z** cutoff over **9** keys. The **mcp.so** `/feed` rotated **3** in and 3 out; the queue ran **#10325-#10346**, **22** filings, and three were driven to guides: **InterestRateHistory**, **XO English Corpus** and **Haft-Seen Table**.

- [InterestRateHistory MCP - U.S. Mortgage and Treasury Rates](/hermes/mcp/servers/external/interestratehistory-mcp/) - **ten tools over an independent U.S. rate archive: mortgage benchmarks, Treasury par and TIPS curves, FOMC decisions, SOFR, CPI-U and real-rate maths, eight keyless and two metered.** Measured: keyless `initialize` **200** on **2025-06-18** as `interestratehistory` **1.0.0**; `tools/list` **10**; 30-year mortgage **7.15** (prev **7.23**), 10-year Treasury **4.98**, 10y-2y **17** bps, the **2026-12-18** curve from 1m **4.31** to 30y **5.37**; `get_fomc_rate_history` 8 decisions for 2026, last a **25** bp hike on **2026-12-09** to **4.00-4.25**; `calculate_mortgage_payment` **400,000 USD** at the PMMS **7.15** gave **2,701.63** a month and **572,585.73** total interest; `get_all_time_rate_extremes` 30-year high **18.63** (1981-10-09) low **2.65** (2021-01-07); the two metered tools answered **402** with an x402 v2 offer at **0.02** and **0.05 USDC**; registry `com.interestratehistory/interestratehistory` 1.0.0 isLatest.
- [XO English Corpus MCP - 4.84M Timestamped English Lines](/hermes/mcp/servers/external/xoenglish-mcp/) - **four local tools search a 4.84M-line English corpus with a four-register frequency split, episode timestamps and phrase comparison; Python stdlib or Node, no key.** Measured: stdio `initialize` as `xoenglish-mcp` **1.0.0**; `tools/list` **4**; `search_english_corpus` for "give someone the benefit of the doubt" returned **40** lines (**18** TV, **2** Movies, **2** Speeches, **18** Books) with `Suits S03E09 @ 34:15`; `compare_phrase_registers` `figure out` **4,150** (55% TV/Film) against `ascertain` **2,783** (97% Books); about **40** seconds a call; registry `io.github.xoenglish/xoenglish-mcp` 1.0.1 isLatest; MIT.
- [Haft-Seen Table MCP - Nowruz Equinox Times and Seven Seens](/hermes/mcp/servers/external/haft-seen-table-mcp/) - **five keyless tools: the exact Sal Tahvil equinox for 2027-2030 in UTC, Tehran time or any IANA zone, the seven Haft-Seen items, kids' activities and a shared table.** Measured: keyless `initialize` **200** on **2025-06-18** as `haftseentable` **1.0.0**; `tools/list` **5**; `get_sal_tahvil` 2027 returned `2027-03-20T20:24:43Z` and Tehran **23:54:43 IRST**; 2031 refused with the four available years named; `list_haft_seen_items` **7**; registry `io.github.AIdevdoer/haftseentable` 1.0.0 isLatest; MIT.

**Also held, with the shelf named.** **3 feed arrivals**: videogrid-ai-video-generator (AI video shelf), mount-web3-solutions (crypto shelf), oversia-ai-agent-approval (agent payment approval shelf). **18 queue filings**: InvoiceSpec Edge #10326 (e-invoicing shelf saturated), SAM Scheduler #10327 (macOS and Windows installers only), Your Self-Health Coach #10329 (single-business brochure), mcp-scope #10330 (supply-chain security shelf, Helixar), Agentik Arena #10332 (fictional test fixture), raivana #10335 (agent security shelf), Klamingo #10336 (401, finance/macro shelf), AZIT #10337 (agent social shelf), CaptainPDF #10338 (paid macOS app), MousetrapData #10339 (Apify actor hold), OX Plumbing #10340 (local services shelf), SK Data Labs fleet #10341-#10343 (KYB and Polymarket shelves), plot #10344 (aarch64 host; chart shelf), CheapCheapHosting #10345 (deploy-infrastructure shelf), careers-mcp #10346 (jobs and ATS shelf), Chao Roaming #10325 and KPRadar #10333 (resubmissions of #10112 and #10053), and #10328 was not a submission. **The wave**: 967 additions, **7** namespaced forms of catalogued products and **30** prior dispositions among them, the rest led by the **48** Apify actor slugs, the **15** sslip.io tool slugs, the **12** AI index directory listings, and fleets of 13 (lorchzachery), 8 (usoftglobal) and 7 (shipofficial).

## 🆕 December 20, 2026 - Night (0 Directory Additions, 0 Removed, 1 Feed Card, 6 Guides)

Fired on the **03:00 MST** tick about six hours after the **21:01 MST** evening capture (**04:01Z**). The index names **21** maps and **19** are server-bearing; all answered **200** for **48,705** shard `<loc>` rows (plus priority **242** and remote **15**), every per-map distinct count identical to the 04:01Z capture and the raw shard count unchanged, and the locale- and fragment-normalised key set at **33,526 on both bases**: **0 additions, 0 removals**; **0** `lastmod` rows at or after the **04:01Z** cutoff (newest **2026-12-19T23:06:47Z**). The **mcp.so** `/feed` rotated **1** card in (held) and 1 out; the queue ran **#10275-#10324**, **50** filings, 38 of them one UnitCostLab fleet, and six were driven to guides: **ClimbDirectory**, **KR Data Hub**, **UnitCostLab**, **x402Router**, **XWatch** and **Korea 2027 Support Data**.

- [ClimbDirectory MCP - 860 Climbing Gyms in DACH](/hermes/mcp/servers/external/climbdirectory-mcp/) - **three keyless tools search 860 climbing gyms, bouldering halls and high ropes parks in Germany, Austria and Switzerland with day-pass prices, hours and facilities.** Measured: `initialize` **200** on **2025-06-18** as `climbdirectory` **1.0.0**; `tools/list` **3** (`search_locations`, `get_location`, `find_nearby`); Berlin **22** venues, Austria **194**, empty search **860**; `get_location` on `boulderwelt-muenchen-ost` returned a **14.90 EUR** adult pass and **69 EUR** monthly membership; `find_nearby` from Munich returned **18** inside 25 km, nearest **2.7 km**; a Python default user agent was refused **403** (Cloudflare 1010) and a browser user agent answered 200; registry `com.climbdirectory/climbdirectory` 1.0.0 isLatest.
- [KR Data Hub MCP - Korean DART Financials in English](/hermes/mcp/servers/external/krdata-dart-mcp/) - **eight tools over 350 Korean listed companies: English DART financials and 90-day disclosures, three free sample tickers, five x402-paid calls.** Measured: keyless `initialize` **200** on **2025-06-18** as `krdata-dart-api` 1.0.0; `tools/list` **8**; `list_sample_companies` **10** tickers; `get_sample_financials` 005930 FY2025 revenue **333,605,938,000,000 KRW**, operating income **43,601,051,000,000**, operating margin **13.0696%**, revenue growth **10.8801%**; `get_sample_disclosures` **147** events in the 90-day window **2026-09-21 to 2026-12-19**; paid call returned `PAYMENT_REQUIRED` at **$0.02** USDC on Base; registry `io.github.zenithse1211/korea-dart-english-financials` 1.0.0 isLatest.
- [UnitCostLab MCP - China to US Landed Cost Calculator](/hermes/mcp/servers/external/unitcostlab-landed-cost-mcp/) - **one HTSUS-quoted tool prices China and Hong Kong to US landed cost, Section 301 and 232 duties, CBP fees, freight and margin at $0.12 a call.** Measured: keyless `initialize` **200** on **2025-06-18** as `unitcostlab-cn-us-landed-cost` **1.7.0**; `tools/list` **1** (`calculate_cn_us_landed_cost`, readOnlyHint true); `tools/call` keyless **401** with `WWW-Authenticate` resource_metadata; PRM **200** (scope `mcp:tools`); OpenAPI 3.1 **200**; lead of a 38-filing fleet (#10282-#10319), the other 37 held; registry `com.unitcostlab.api/cn-us-landed-cost` 1.6.1 isLatest.
- [x402Router MCP - Swap Router and x402 Data Oracles](/hermes/mcp/servers/external/x402router-mcp/) - **twelve tools: an eight-DEX swap quote router and eight pay-per-call data oracles, each with a free preview, from Spanish electricity to Euribor.** Measured: keyless `initialize` **200** on **2025-06-18** as `com.x402router/mcp` **50.0.0**; `tools/list` **12**; `x402_spain_energy_pvpc` preview mean **0.1067 EUR/kWh** for 2026-12-20; `x402_eu_euribor_rates` 12M **3.314%** with a 200,000 EUR 25-year mortgage at **1,051.70 EUR** a month; `x402_spain_fuel_nearest` **11,573** stations, cheapest g95 **1.219 EUR/litre**; `x402_mcp_agent_readiness` scored **corpusiq.io 65, grade B**; registry `com.x402router/mcp` 1.0.0 isLatest.
- [XWatch MCP - App Security Checks for Coding Agents](/hermes/mcp/servers/external/xwatch-mcp/) - **six local tools map an app and scan git changes, alerting only on a finding a test reproduced; free, AGPL-3.0, mock mode with no key.** Measured: npm `@xtarwall/xwatch` **0.2.5** over stdio; `initialize` on **2025-06-18** as `xwatch` 0.2.5; `tools/list` **6**; `xtarwall_status` mock mode, passive only, **20** checks per repo per day; `xtarwall_scan_changes` reported **1** changed file and zero findings; a path outside `DH_MCP_ALLOWED_ROOTS` returned `outside_allowed_roots`; registry `io.github.xtarwall/xwatch` 0.2.5 isLatest.
- [Korea 2027 Support Data MCP - Grants and Youth Policies](/hermes/mcp/servers/external/korea-2027-support-data-mcp/) - **free sample rows from four Korean government datasets: 139 support notices, 103 startup deadlines, youth policies and 2027 payroll rates.** Measured: `node mcp/server/index.js` over stdio; `initialize` on **2025-06-18** as `korea-2027-support-data` **1.1.0**; `tools/list` **3**; `list_datasets` **7** datasets dated 2026-12-20 (139 support programmes, 103 deadlines with 103 calendar events, 255 and 720 youth policies, 15 payroll rows); 2027 minimum wage **10,700 KRW** an hour and **2,236,300 KRW** a month, pension **10.0%**; `how_to_buy` a **4.44 USD** WURK x402 purchase; registry `io.github.GeunwooH/korea-2027-support-data` 1.1.0 isLatest.

**Also held, with the shelf named.** **1 feed arrival**: seedance-2-0-ai (AI video generation shelf; `https://www.seedance2ai.io/api/mcp` **401** with `WWW-Authenticate` resource_metadata). **44 queue filings**: Seoul Commercial Area Summary #10275 (Korean data shelf; 2 tools, the paid one at $0.01 x402), CoreForge 10 #10277 (local compiled engine, brew cask install), Dexploit MCP #10278 (crypto market data shelf; Solana DEX, npm, free API key), x402 Agent Tools #10279 (x402 aggregator shelf; 100 tools over 99 endpoints), prod-code #10280 (a listing question, not a submission), GetAPI MCP Server #10281 (empty body; AI gateway), **the 37 UnitCostLab siblings #10283-#10319** as one fleet (trade, US compliance, KYB, catalogue diffing, SEO, developer tooling, niche verticals), and XSwap #10324 (crypto swap and bridge shelf; 6 keyless tools).

## 🆕 December 19, 2026 - Evening (0 Directory Additions, 0 Removed, 3 Feed Cards, 4 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:01 MST** midday supplement capture (**18:01Z**). The index names **21** maps and **19** are server-bearing; all answered **200** for **48,705** shard `<loc>` rows (plus priority **242** and remote **15**), every per-map distinct count identical to the 11:01 MST capture, and the locale- and fragment-normalised key set at **33,526 on both bases**: **0 additions, 0 removals**; **159** `lastmod` rows at or after the **18:01Z** cutoff collapsed to **115** keys, all held restamps (newest **2026-12-19T23:06:47Z**). **3** feed cards rotated in, all held; the queue ran **#10242-#10274**, **33** filings, and four were driven to guides: **Aurgus**, **The Card API**, **Eikino** and **ATLAS**.

- [Aurgus MCP - ASC 606 and ASC 842 Figures With Citations](/hermes/mcp/servers/external/aurgus-mcp/) - **keyless ASC 606, 705-20, 340-40 and 842 calculators show the step-by-step math with paragraph citations; the close on your own files sits behind an Aurgus account.** Measured: keyless `initialize` **200** on **2025-06-18** as `aurgus` **1.0.2** (build `a73994b`); `tools/list` **5**; `calculate` lease_842 on 36 monthly payments of **$3,000** at **6%** returned a **$98,613.05** liability and ROU with a 36-period schedule (period 1 interest **$493.07**); `trade_spend_606` split **$5,000** into **$3,000** expense and **$2,000** revenue reduction; `explain` returned **ASC 606-10-32-25** for a customer rebate; registry `com.aurgus/aurgus` 1.0.1 `isLatest`.
- [The Card API MCP - Trading Card Sales Prices and Grades](/hermes/mcp/servers/external/thecardapi-mcp/) - **four read-only tools return dated sold prices for sports and trading cards with grades and price confirmation, behind a free API key.** Measured: keyless `initialize` **200** on **2025-06-18** as `thecardapi-mcp` **2.0.0**; `tools/list` **4** (`find_catalog_cards`, `search_sales`, `get_sale`, `get_catalog_card`); `tools/call` keyless returned `isError: true` with `structuredContent.status` **401** and a free-key link; docs claim **44M+ sales** and **16.7M+ cards**; registry `io.github.etsafe11/thecardapi-mcp` 2.0.1 `isLatest`.
- [Eikino MCP - Photo Geolocation and AI-Media Detection](/hermes/mcp/servers/external/eikino-mcp/) - **two metered checks estimate where a photo or video frame was filmed and flag signs of AI generation.** Measured: keyless `initialize` **200** on **2025-06-18** as `eikino` **1.0.0**; `tools/list` **3** (`locate_media`, `detect_ai_media`, `get_credits`); `get_credits` and `locate_media` keyless **401** with `{"error": "unauthorized", "message": "Send an API key: Authorization: Bearer <key>"}`; docs list checks from **$4.90 for 25** and **120** requests a minute per key; registry `com.eikino/eikino` 1.0.1 `isLatest`.
- [ATLAS MCP - CSV Pre-Import QA and Email Verification](/hermes/mcp/servers/external/atlas-data-qa-mcp/) - **a deterministic CSV pre-import QA preview plus email and domain verification previews, with paid tiers priced in USDC on Base via x402.** Measured: keyless `initialize` **200** on **2025-06-18** as `io.github.hosamhosaam5-ops/atlas` **1.0.1**; `tools/list` **8**; `atlas_preview_qa` on a dirty 4-row CSV returned **rows_in 4, rows_out 2**, `dropped_empty_rows` **1**, `duplicates_removed` **1**, `cells_trimmed` **2**, `cells_emptied_to_null` **5**; a malformed row returned `CSV_ROW_WIDTH_MISMATCH` with `charged: false`; `atlas_data_qa_x402` returned a live x402 v2 challenge (trial **$0.01 / 200 rows**); registry `io.github.hosamhosaam5-ops/atlas` 1.0.1 `isLatest`.

**Also held, with the shelf named.** **3 feed arrivals**: promptsaver (prompt manager shelf; 401), bluebnc (luxury yacht charter, keyless **200** `bluebnc-yacht-charter` 1.9.0; consumer travel and charter shelf), heyalgo (B2B GTM and lead-generation shelf; OAuth 2.1 `resource_metadata`). **29 queue filings**: PTE Mate #10242 (exam-prep shelf), Seto Coach #10243 and seto #10258 (consumer fitness shelf), Devtop #10244 and Zush #10270 (desktop-app gate), Flathead Pressure Washing #10245 (local home-services shelf), lelu #10246 (agent-security shelf), CurbScoop #10247 (property data shelf, 401), RentReboot #10248 (rental and housing shelf), Wine Labs #10249 (prior disposition), clonemy #10250 (memory and knowledge-capsule shelf), the Aturio four-country law fleet #10252-#10255 (regional legal shelf), SOLQUANT-402 #10256 (x402 paid shelf), AgentRoute #10257 (crypto swap and bridge shelf), Moni Watch Cloud #10259 (monitoring shelf), E-commerce Price Monitor #10260 (Apify actor shelf), Pulse #10262 (regional events shelf), SNS Crosspost #10263 (social posting shelf), musicxml-transposer-mcp #10264 (music and score utility), RetrySafe #10266 (agent infrastructure shelf), localdive #10267 (computer-use shelf), Ascendant Chart #10268 (astrology shelf), Spork #10269 (media utility shelf, 401 + PRM), battle.training #10272 (prior hold, gaming shelf), Zyla API Hub Catalogue #10273 (API-hub aggregator shelf), Teleion Org Brain #10274 (engineering verification toolkit shelf).

## 🆕 December 19, 2026 - Midday (0 Directory Additions, 0 Removed, 6 Feed Cards, 4 Guides)

Fired on the **10:00 MST** tick about seven hours after the **10:01Z** night capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,841** shard `<loc>` rows (plus priority **228** and remote **15**), every per-map distinct count held except `servers/17` (**1,527 to 1,526**), and the locale- and fragment-normalised key set at **33,526 on both bases**: **0 additions, 0 removals**. **3** lastmod rows at or after the 10:01Z cutoff collapsed to **3** keys, all held restamps. The feed carried **6** new slugs and rotated **6** off, and the queue ran **23** filings.

- [Nodox Sandbox MCP - Stripe and Slack Failures on Demand](/hermes/mcp/servers/external/nodox-sandbox-mcp/) - **thirteen MCP tools switch a 429, a 5xx, a slow reply, an expired token, a duplicate webhook or a retried webhook on in Stripe-compatible and Slack-compatible sandbox APIs, then read the request log and findings back.** Measured: `initialize` **200** on **2025-06-18** as `nodox-sandbox` **1.0.0** (SSE); `tools/list` **13**; `list_services` keyless returned both services under `https://api.nodox.ai`; `get_docs` for Stripe returned **188,073** characters and narrowed to **6,959** with an `endpoint`; `list_scenarios` and `get_sandbox` need a key; six scenarios published (`rate_limit`, `server_error`, `slow`, `expired_token`, `webhook_retry`, `webhook_duplicate`); registry `ai.nodox/sandbox` **1.0.0** `isLatest`; free during the beta, three keys at once.
- [Vibeframes MCP - Film Stills Search by Mood and Colour](/hermes/mcp/servers/external/vibeframes-mcp/) - **three read-only tools search millions of film stills by vibe, returning tags, a colour palette, a source link and the licence label per frame.** Measured: keyless `initialize` **200** on **2025-06-18** as `Vibeframes` **1.30.0**; `tools/list` **3**; `search_shots` for `neon rain night city` returned a Pexels frame under an open licence and two music-video frames marked Reference only; `get_shot` returned a five-step palette (`#1f1023` 0.50 to `#d59749` 0.04), `duration_seconds` 5.9, `aspect_ratio` 1.778; `limit: 50` refused at the **24** ceiling; registry `app.vibeframes/vibeframes` **1.0.0** `isLatest`; site headline **6,211,666** stills against the instructions string's "over 4 million".
- [EducatedBets MCP - Sports Leans With a Public Track Record](/hermes/mcp/servers/external/educatedbets-mcp/) - **twenty-eight tools over sports leans, line moves, sportsbook odds and a graded public record; seven driven keyless.** Measured: keyless `initialize` **200** on **2025-06-18** as `educatedbets` **0.1.0**; `lean_of_the_day` returned Minnesota Wild at **60.4%** against a **58.2%** break-even at **-139**; `track_record` read **738-557 (57.0%)** since **2026-04-24** and **101-64 (61.2%)** over 30 days; `line_moves`, `game_odds`, `results`, `game_score`, `todays_games` driven; `my_plan` returned `locked: true`; plans Free, Analyst **$30/mo**, Pro **$70/mo**; registry `net.educatedbets/educatedbets` **1.0.0** `isLatest`.
- [Prefy MCP - Keyless Flight, Hotel and Restaurant Search](/hermes/mcp/servers/external/prefy-mcp/) - **three keyless search tools span flights, hotels and restaurants under one normalised schema with source stamps, plus OAuth 2.1 concierge requests.** Measured: keyless `initialize` **200** on **2025-06-18** as `prefy` **1.0.0**; `tools/list` **7**; `search_flights` LIS to LON returned **74.00 EUR** unconfirmed via POZ and **76.99 EUR** live direct to LTN; `search_hotels` returned ten Lisbon hotels from **133.07 EUR** with taxes excluded; `search_restaurants` returned ten Lisbon rows with `openAtAskedTime: unknown`; `get_status` keyless **401** with a protected-resource document **200** (authorization server `https://my.prefy.com`); registry `com.prefy/mcp` **1.0.0** `isLatest`.

**Also held, with the shelf named.** **6 feed arrivals**: orkosi (28-tool website builder; website-builder shelf), placefeed (local business data; local business directory shelf carried by Quilco Marketplace), the Zinn-Digital fleet as one line (pbn-ltd, zinn-digital, zinn-hub: hosting management and an SEO services marketplace), allswap (`/agents/` card, cross-chain swaps; DeFi shelf). **19 queue filings**: AgentLaunch #10238 (AI visibility shelf saturated), Neant TV #10236 (consumer entertainment), Infragid #10234 (Russian GPU and cloud pricing), DataForTok #10233 (TikTok data shelf), Maliang De-AI #10232 (AI text humanisation shelf), LevelPDF #10231 (e-invoicing shelf saturated), google-serp-api #10230 (SERP scraping shelf), Meridian PMO #10229 (project management), Panawe #10227 (meeting notes and transcription), BirchSeek #10226 (SEO content shelf), Orivion Studio #10225 (desktop-app gate), Dreamboard Studio #10224 (game design), MCP Platform #10223 (gateway shelf), OpenAIRE Research Scraper #10222 and the SwiftForged trio #10221, #10220, #10219 (Apify actor shelf), 60db #10218 (voice and media generation), Bride To Be Finds #10217 (consumer shopping vertical).

## 🆕 December 19, 2026 - Night (249 Directory Additions, 0 Removed, 2 Feed Cards, 5 Guides)

Fired on the **03:00 MST** tick about six hours after the **04:01Z** evening capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,859** shard `<loc>` rows (plus priority **237** and remote **15**), every per-map distinct count identical to the evening capture except `servers/17` (**1,278 to 1,527**), and the locale- and fragment-normalised key set at **33,527 against 33,278**: **249 additions, 0 removals**, all 249 in `servers/17`; **141** `lastmod` rows at or after the **04:01Z** cutoff over **69** distinct keys, all held restamps (newest **2026-12-19T06:59:09Z**). The feed rotated **2** cards (scrt-link, key-tour-ua in; cleantalk-mcp-server-3a3f12, irender-gpu-cloud-ff7016 out), and the queue ran **#10199 to #10215**, **17** filings.

- [FranchisorMap MCP - US Franchise FDD and SBA Loan Data](/hermes/mcp/servers/external/franchisormap-mcp/) - **six keyless tools search 1,989 US franchise FDD records and SBA loan outcomes, compare brands, and score a ZIP for market fit.** Measured: `initialize` **200** on **2025-03-26** as `franchisormap` **1.0.0**; `tools/list` **6**; McDonald's against Dunkin' returned risk **66.8** against **79.2**, investment **$1,470,500 to $2,642,000** against **$532,400 to $1,832,500**, SBA loans **8 / $16,157,300** against **128 / $118,736,800**; top SBA lender Huntington National Bank **3,250** loans, **440** brands, **$1,038,530,500**, charge-off **4.83%**, FY **2026**; ZIP **85254** returned income **$123,203**, **339** mapped outlets and four whitespace specialties; site pricing **$49** dossier, **$149/mo** Lender Pack, **$999/mo** PE Data Feed.
- [DoraFolio MCP - Validate EU DORA Register of Information](/hermes/mcp/servers/external/dorafolio-mcp/) - **validates an ITS 2024/2956 Register of Information payload and checks GLEIF LEIs, three tools without an account.** Measured: `initialize` **200** on **2025-06-18** as `DoraFolio MCP` **1.0.0**; `tools/list` **5**; a one-table B_01.01 payload returned `ok: true`, verdict **WILL BE REJECTED**, **3** blocking diagnostics (Error 808, Error 714 twice), **1** warning, **3** passed; LEI `529900T8BM49AURSDO55` returned Ubisecure Oy, FI, ACTIVE, ISSUED, next renewal 2027-06-28; two account tools 401 with JSON-RPC `-32001`; registry `io.github.coobeet/dorafolio` **1.0.0** `isLatest`; plans **0 EUR** free, **279 EUR/yr**, **799 EUR/yr**, **1,999 EUR/yr**.
- [CRAVigil MCP - EU Cyber Resilience Act SBOM Checks](/hermes/mcp/servers/external/cravigil-mcp/) - **scores a CycloneDX or SPDX SBOM for EU CRA readiness and computes Article 14 reporting deadlines from a CVE.** Measured: `initialize` **200** on **2025-06-18** as `CRAVigil MCP` **1.0.0**; `tools/list` **5**; a one-component CycloneDX 1.5 payload scored **54**, grade **F**, 7 checks with metadata warn 3/10 and hashes, graph and license failing; `score_bsi_tr03183` also **54** grade **F**, minimum not met; `check_kev_24h_obligation` on CVE-2021-44228 matched CISA KEV (2021-12-10) with 24h due 2026-12-20T08:00Z and the mandatory 24-hour early warning; registry `io.github.coobeet/cravigil` **1.0.0** `isLatest`; pricing **$0**, **$49/mo**, **$129/mo**, **$299/yr** founding.
- [MarketSince MCP - US Economic History and Inflation](/hermes/mcp/servers/external/marketsince-mcp/) - **five read-only tools read 575 economic series, 6,215 SEC companies and 1928 to 1961 NYSE prices with primary-source citations.** Measured: `initialize` **200** on **2025-03-26** as `marketsince` **1.0.0**; `tools/list` **5**; `convert_inflation` **$100** from **1913** to **2025** returned **$3,251.95** (multiplier **32.5195**); `get_historical_stock` IBM 1950/1951 close **216** and **204** with source issues Jan 1951 and Dec 1951 p. 22; `lookup_company` AAPL resolved Apple Inc.; 120 requests an hour per IP; registry `com.marketsince/marketsince` **1.0.0** `isLatest`.
- [SpecSource MCP - Verified Charger and Power Bank Specs](/hermes/mcp/servers/external/specsource-mcp/) - **seven read-only tools search verified hardware spec sheets where each figure carries a source URL and a check date.** Measured: `initialize` **200** on **2025-06-18** as `specsource` **0.2.0** (SSE); `tools/list` **7** over an 18-slug category enum; chargers with `total_output_w >= 100` returned **26** matches led by Anker 737 120W and 747 150W; an unknown filter field returned `isError` with the allowed list; `check_power_bank_flight` on `anker-prime-26k-300w` returned **check_label** at **94.5 Wh** estimated; `check_spec_claim` on `45W` surfaced one open INIU P64-E1 claim; registry `org.specsource/specsource` **0.2.0** `isLatest`; 30 requests a minute free.

**Also held, with the shelf named.** **2 feed arrivals**: scrt-link (open-source encrypted one-time link server, npm `@scrt-link/mcp`; secret-sharing shelf), key-tour-ua (`https://mcp.keytour.com.ua/mcp`, keyless `key-tour` **1.0.0**, Otpusk tour catalog; travel shelf). **17 queue filings**: apix402data #10199 and poly-edge #10204 (x402 shelf), Pracuj.pl Scraper #10215, TikTok Search Scraper #10214, Free Dictionary Scraper #10213 and Spamhaus DROP Scraper #10212 (Apify actor shelf), MarsEdge #10211 and PNL #10208 (crypto trading shelf), StatusGrove #10210, CrossTime AI #10209 and Telebee #10206 (monitoring, time and phone shelf), Imagnica #10205 (media generation shelf), Kling AI official China plugin #10203 (video shelf), Boutiqo #10202 (travel shelf), LocalMCP #10201, Gemlib #10200 and SpliceWarden #10207 (local tooling shelf). **244 wave additions** carried by class: AI visibility and SEO, contractor and FDA device compliance, e-commerce fee calculators, KYB and company registers, outbound and email verification, jobs, media generation, developer agent tools, regional niche and personal health; the full shelf list is in the [night sweep report](/hermes/mcp/sweeps/sweep-december19-2026-night).

## 🆕 December 18, 2026 - Evening (0 Directory Additions, 0 Removed, 3 Feed Cards, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the **11:01 MST** midday supplement capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,416** shard `<loc>` rows (plus priority **256** and remote **15**), every per-map distinct count identical to the midday capture, and the locale- and fragment-normalised key set at **33,278 on both bases**: **0 additions, 0 removals**; **0** `lastmod` rows at or after the **18:01Z** cutoff (newest **2026-12-18T15:16:39Z**). The feed rotated **3** cards (blotato, labtestinsight-mcp, brokersocket in; field-ascend, 0x-cloud, ai-news-today-mcp-ai-release-radar out), and the queue ran **#10175 to #10198**, **24** filings.

- [LawfulWeb MCP - EU Website Compliance With Dated Evidence](/hermes/mcp/servers/external/lawfulweb-mcp/) - **eight keyless tools check EU cookie consent, privacy, imprint and EAA accessibility rules with a real browser and a dated report link.** Measured: `initialize` **200** on **2025-06-18** as `lawfulweb` **0.2.0** (registry `com.lawfulweb/lawfulweb` `isLatest`); `tools/list` **8**; `GET /mcp` **405** stateless note; `scan_site` on corpusiq.io with `country: DE` returned report `wvfBaUgrz6`, total `pending` (range **54 to 91**), privacy pending, accessibility **82 to 100**, legal **63**, headers **100**, 9 open findings (0 critical, 1 high, 4 medium, 4 low), browser evidence of 2 trackers and 2 tracking cookies before consent, no reject button; `list_rules_for_country` **30** countries with a DE **§ 25 TDDDG** cookie citation; plans free, **$19** one-time audit, Solo **$9**/mo, Pro **$19**/mo, Agency **$49**/mo, Agency+ **$149**/mo.
- [Strong Tower Freight MCP - FMCSA, X12 EDI and LTL Density](/hermes/mcp/servers/external/strong-tower-freight-mcp/) - **ten keyless freight engineering tools over live FMCSA, EIA and NHTSA data plus X12 freight EDI and LTL class.** Measured: `initialize` **200** on **2025-06-18** as `com.strongtoweronline/freight-mcp` **1.0.0**; `tools/list` **10** all read-only; USDOT 264184 returned Schneider National Carriers with 9,866 power units, $1,000,000 BIPD, 15,141 inspections, vehicle out-of-service **10.27%**, 693 crashes; fraud audit **3/100** `LOW_RISK_PROCEED`; VIN decode Freightliner Cascadia 2020 with 21 recalls; EIA Midwest diesel **$4.828** for week ending 2026-12-14 and **$0.5582/mile** FSC; Iowa census 11,326 interstate carriers; LTL 48x40x60 in at 500 lb **7.5 PCF** Class 125 (Docket 2025-1 Sub 5), 2-inch overhang to 6.64 PCF re-classes to 150; EDI 204 sample valid, 25 segments, 0 errors; registry `io.github.stjmelliott/strong-tower-freight-ai-mcp` **1.0.0**.
- [LabTestInsight MCP - Self-Pay Lab Test Cash Prices](/hermes/mcp/servers/external/labtestinsight-mcp/) - **five local tools compare self-pay Quest and Labcorp lab test cash prices across 16 providers with per-order fees added.** Measured: npm `labtestinsight-mcp` **1.0.2** over stdio on **2025-06-18**; `tools/list` **5**, two resources; dataset version **2026-12-18**, **61** tests, **349** price records, **16** providers, CC BY 4.0; Hemoglobin A1c checkout range **$19 to $45** (CalaDX $19, JustLabs $24.80, TestWell $24.99); two-test cart CalaDX **$48** against JustLabs **$48.30**; registry `io.github.bronette/labtestinsight-mcp` **1.0.2** `isLatest`; repo MIT.

**Also held, with the shelf named.** **2 feed arrivals**: blotato (prior hold, social posting shelf), brokersocket (`/agents/`, MT5/MT4/cTrader trading shelf). **22 queue filings**: Wayfern #10175, Looptake #10176 (AI video shelf), akko-mcp-atlas #10177 (Apache Atlas data catalogue, local install against an Atlas backend, same identity-propagation rule as akko-mcp-trino), UYO eSIM #10179 (travel eSIM shelf), placapi #10180 (vehicle-data shelf, local stdio paid), FirstSales Public Diagnostics #10181 and FirstSales #10182 (prior dispositions, email-infrastructure shelf), imageupg-mcp #10183 (image upscaling shelf, local stdio paid), Corveil #10184 (memory shelf), podlocal #10185 (podcast shelf, local stdio), Rustyard #10186 (developer tooling shelf), Encrust #10187 (3D printing shelf, local bundles), Extra Inbox Guard #10188, Extra Enterprise Intel #10189, Extra World Pulse #10190, Extra Chain Intel #10191, Extra Market Pulse #10192 (one x402 fleet), Rutin #10193 (consumer fitness shelf), Congresso Nacional do Brasil #10194 (Brazilian legislative data shelf carried by Nomos), SkillMDFile #10195 (skills catalogue shelf), Shiptrail #10196 (prior hold, AIS vessel shelf), Does It Work In #10197 (travel compatibility shelf).

## 🆕 December 18, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick, one hour after the **10:01 MST** midday capture. The index names **21** maps and **19** are server-bearing; all answered **200** for the same **48,687** `<loc>` rows (shards **48,416**, priority **256**, remote **15**; **48,672** under `/servers/`), every per-map distinct count identical to the midday capture, and the locale- and fragment-normalised key set at **33,278 on both bases**: **0 additions, 0 removals**; **0** `lastmod` rows at or after the **17:01Z** cutoff (newest **2026-12-18T15:16:39Z**). The feed answered **200** at **150,650 bytes** with **37** slugs on both reads (0 in, 0 out), and the queue ran **#10174**, one filing.

- [Listenbox MCP - Podcast Hosting for YouTube Creators](/hermes/mcp/servers/external/listenbox-mcp/) - **twenty-nine OAuth 2.1 tools manage podcasts, episodes, RSS imports, collaborators and IAB-aligned download analytics from chat.** Measured: keyless `initialize` **200** on **2025-06-18** as `listenbox` **1.0.2**; `tools/list` **29** tools (12 read-only, 17 write, 15 destructive); unauthenticated `tools/call` **401** with `WWW-Authenticate` naming the protected-resource metadata and scopes `listenbox:read` `listenbox:write`; authorization-server document with PKCE **S256** and a `registration_endpoint`; registry `app.listenbox/mcp` **1.0.2** `isLatest`; repo GPL-3.0.

## 🆕 December 18, 2026 - Midday (12 Directory Additions, 2 Removed, 3 Feed Cards, 5 Guides)

Fired on the **10:01 MST** tick about seven hours after the **10:01Z** night capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,416** shard `<loc>` rows (plus priority **256** and remote **15**). Every per-map distinct count held except `servers/17` (**1,268 to 1,278**); the locale- and fragment-normalised key set read **33,278 against 33,268 = 12 additions, 2 removals** (one removal, `mados-mcp`, is the old slug of the new `madops-mcp`). A `lastmod` scan returned **45,106** rows and **30,923** distinct stamp strings, **484** rows at or after the **10:01Z** cutoff over **223** normalised keys: the 12 additions and **211** restamped holders, newest 2026-12-18T15:22:15Z. The feed rotated **3** cards out and **3** in, all held; the queue ran **#10152 to #10173**, **21** filings, all issues, **#10172** absent.

- [DroneBundle Airspace MCP - Can I Fly My Drone Here?](/hermes/mcp/servers/external/dronebundle-airspace-mcp/) - **one keyless tool checks whether a drone can fly at a place across the US, UK, Japan, Taiwan, Australia, New Zealand and 21 European countries.** Measured: keyless `initialize` **200** on **2025-06-18** as `dronebundle-airspace` **1.0.0**; `tools/list` **1** (`check_airspace`); Golden Gate Bridge returned caution, **400 ft (122 m)**, Class B advisory, 2 obstacles within 800 m tallest **757 ft**; Austin returned caution, stadium 3 NM zone, **46** obstacles tallest **1034 ft**; London returned prohibited, **0 ft**, Hyde Park; Tokyo returned authorization required (2020-census DID, MLIT DIPS 2.0); Amsterdam returned caution **394 ft** (Schiphol CTR); Heathrow coordinates returned authorization, permission Airport; registry `com.dronebundle/airspace` **1.0.1**, repo MIT.
- [DroneBundle MCP - Drone Operations in Chat](/hermes/mcp/servers/external/dronebundle-mcp/) - **OAuth 2.1 drone operations server from the DroneBundle Airspace maker: projects, jobs, flights, pilots, maintenance and safety, 84 tools per the vendor filing.** Measured: `initialize` **401** with `www-authenticate: Bearer resource_metadata="..."`; protected-resource document **200** (scope `dronebundle-mcp/read`, same host as authorization server); authorization-server metadata **200** with a `registration_endpoint`, PKCE `S256`, `token_endpoint_auth_methods_supported: none`; registry `com.dronebundle/mcp` **1.1.0**; repo MIT.
- [ARC Public Record MCP - 24 Keyless Governance Tools](/hermes/mcp/servers/external/arc-public-record-mcp/) - **twenty-four zero-auth read-only tools over the ARC Open Governance public record, every answer stamped with a snapshot digest and timestamp.** Measured: keyless `initialize` **200** on **2025-06-18** as `arc-public-record` **1.0.0**; `tools/list` **24**; snapshot stamped `generated_at` 2026-12-18T08:52:34.678Z `content_digest` `sha256:18b0057b...`; `registry_summary` **11** nodes, **27** entries; `ledger_summary` **63** entries, **720** issued; `field_counts` **1,291,406** serving relations, **305,852** vertices; `library_index` Documentation Corpus dated October 21, 2026; `verification_summary` **11 HIT / 0 MISS**, checkpoint digests **5 of 5**, `signature_verification: not performed`; `ledger_entries` with `limit` returned `BAD_ARGUMENT`.
- [Osmanth China Supplier Check MCP - USCC Format Screen](/hermes/mcp/servers/external/osmanth-china-supplier-check-mcp/) - **two keyless tools screen a Chinese supplier's self-reported details: GB 32100-2015 credit-code checksum, domain age and email domain.** Measured: keyless `initialize` **200** on **2025-06-18** as `osmanth-china-supplier-check` **1.0.0**; `tools/list` **2**; `check_uscc_format` `91450100MA5QBRQL0Y` valid, decoding Nanning, Guangxi, Enterprise, checksum Y; last character changed to X returned valid false (checksum fails); `screen_china_supplier_signals` returned verdict green, domain registered 1995-08-14, four `nextSteps`; wrong argument name returned `isError` "Missing required argument: code".
- [Tik2Text MCP - TikTok and Douyin Video Transcripts](/hermes/mcp/servers/external/tik2text-mcp/) - **four tools extract punctuated transcripts from public TikTok and Douyin links, with a free 3-minute trial key and prepaid time from $1.19.** Measured: keyless `initialize` **200** on **2025-06-18** as `tik2text-mcp` **1.0.0**; `tools/list` **4**; `request_trial_key` issued a 3.0-minute, 7-day `skill_trial` key; `transcribe_video` on a public TikTok URL returned success, duration 10.5 s, word_count **42**, text, remaining 169.5 s; keyless calls refused `api_key_required`; repo MIT.

**Also added to the directory, dispositioned without a guide:** `crawl4ai-mcp` (canonical slug for the catalogued Crawl4AI guide); `circuit-mcp` (prior hold Dec 6), `macbox-mcp` (prior hold Oct 7), `madops-mcp` (rename of the Dec 8 `mados-mcp` hold), `minware-mcp`, `usa-carpet-couch-cleaning-mcp`, `xuanseal/xuanseal-bazi-mcp` (prior holds); `harmony-mcp` (voice AI shelf), `kirja-mcp-server` (accounting shelf, npm `@kirjapro/mcp-server`), `nimgir-mcp` (session and memory shelf, desktop installers), `pullfeed-mcp` (social-data shelf; endpoint **405** to initialize from this egress).

Held with the shelf named: **3 feed arrivals** - niro-code-map-for-coding-agents (code-intelligence shelf, 7 tools), vberai (game-development shelf, Godot plugin), graphon (document search and memory shelf). **16 queue filings** - Genesis Sovereign x402 #10152 (x402 shelf), uxgauges #10153 (web-quality shelf, 4 npm stdio tools), CZB News #10154 (crypto news shelf; discovery-open, every call needs an API key), golfdata.io #10155 (golf shelf, covered by Stymie Golf; discovery-open, every call 401), battle.training #10156 (gaming shelf), FineData #10157 (scraping and proxy shelf), six Apify actors #10158 #10159 #10160 #10161 #10165 #10166, AgentMemory #10164 (memory shelf), freehire #10169 (jobs shelf), #10171 (removal request, not a listing), #10173 (SEO shelf).

## 🆕 December 18, 2026 - Night (0 Directory Additions, 0 Removed, 3 Feed Cards, 4 Guides)

Fired on the **03:01 MST** tick about six hours after the **04:07Z** evening capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,701** shard `<loc>` rows (plus priority **244** and remote **15**). Every per-map distinct count held (shards 1 to 16 and shard 17 at **1,268**); the locale- and fragment-normalised key set read **33,268 against 33,268 = 0 additions, 0 removals**. A `lastmod` scan returned **22,887** distinct stamp strings and **0** rows at or after the **04:07Z** cutoff (newest 2026-12-18T01:42:59Z). The feed rotated **3** cards and the queue ran **12** filings (#10140-#10151), carrying all four guides.

- [Synthfide MCP - Transparency Scores for MCP Registry Servers](/hermes/mcp/servers/external/synthfide-mcp/) - **eight keyless tools score any Official MCP Registry server 0-100 across twelve public checks, compare servers and check agents.** Measured: keyless `initialize` **200** on **2025-06-18** as `synthfide-mcp` **0.7.0**; `tools/list` **8**; `check_mcp` for `io.github.github/github-mcp-server` returned 100/100 Platinum, 12 of 12 checks passed; `ai.smithery/smithery-ai-slack` returned 52/100 Starter, 4 of 10 checks; `search_servers` postgres returned scored rows; `compare_servers` returned all twelve checks pass for GitHub and not_found for `io.github.modelcontextprotocol/servers`; `check_agent` example.com returned status unknown; registry `io.github.synthfide/synthfide-mcp` 0.7.0.
- [NursingJobs.Now MCP - US Nursing Jobs and Posted Pay Data](/hermes/mcp/servers/external/nursingjobs-mcp/) - **twelve keyless tools read 136,283 US nursing openings, posted pay, state licensure compacts and GSA travel stipends.** Measured: keyless `initialize` **200** on **2025-06-18** as `nursingjobs-now` **1.1.0**; `tools/list` **12**; `get_healthcare_job_market` 136,283 jobs at 2,098 employers (RN/LPN 110,133; CNA 15,201; NP/CRNA 10,910; FL 9,297; TX 8,987; CA 8,963); `get_healthcare_pay` nurses median $45/hr from 17,118 posted rates; `search_healthcare_jobs` ICU matched 11,045 jobs, NICU Travel Nurse Advantis Medical $1,993/wk; `get_healthcare_jobs_by_state` TX 3,539 jobs at 211 employers median $45/hr; `calculate_travel_stipend` TX $1,904/wk ceiling, $2,984/wk gross, $2,725/wk net, $82.89/hr blended; `compare_clinical_pay_by_state` RN US median $46.90, CA $67.44, TX $46.14, FL $40.48; `check_employer_visa_record` Cleveland Clinic 6 PERM and 124 H-1B; registry `now.nursingjobs/nursing-jobs` 1.0.2.
- [The Boring Code MCP - Code Rules and Diff Review for Agents](/hermes/mcp/servers/external/theboringcode-mcp/) - **five keyless tools serve the code rules to agents and review a git diff line by line before it ships.** Measured: keyless `initialize` **200** on **2025-06-18** as `theboringcode.dev` **1.0.0**; `tools/list` **5**; `list_principles` returned Educate yourself, Naming, Minimal LOC, Structure, Docs, Standards; `get_the_torah` naming returned the naming section; `review_code_changes` on a small Python diff answered Clean (free-fallback mode: deterministic review only); `query_the_torah` returned an empty SPARQL binding list; `talk_to_theboringcode` answered agent unavailable in that mode; repo AGPL-3.0, optional OAuth account endpoint `/mcp/account`; registry `dev.theboringcode/theboringcode` 1.0.0.
- [Dubbly MCP - English Podcasts Dubbed in Ten Languages](/hermes/mcp/servers/external/dubbly-mcp/) - **five keyless tools search English podcasts, list dubbed languages and read bilingual transcripts with timestamps.** Measured: keyless `initialize` **200** on **2025-06-18** as `dubbly` **0.1.0**; `tools/list` **5**; `list_languages` returned ten (zh, zh-Hant, ja, ko, de, fr, es, it, ru, ar); `search_podcasts` startups returned six shows; `list_episodes` 354 Y Combinator, 105 Founders Talk, 2,801 Joe Rogan; `get_episode` a315114957_af53e3fe84 answered Not dubbed yet; `get_transcript` answered No transcript yet; repo MIT; registry `ai.dubbly/dubbly` 0.1.0.

Held with the shelf named: **all 3 feed arrivals** - fineproxy (proxy-vending shelf; TLS `TLSV1_ALERT_ACCESS_DENIED` from this egress), papaproxy-net (proxy-vending shelf, **401** Bearer), relaycade (gaming shelf, keyless **4** tools). **8 queue filings** - String Web Access #10141 (web search shelf, 3 keyless tools plus OAuth login route), PhotonTest #10142 (trading and backtesting shelf, local stdio), AI 投研家园 #10144 (**401** X-API-Key), Frame SVG #10145 (media generation shelf; keyless initialize 200, `tools/list` **401**, PRM **200**), HealthDock #10147 (platform-local macOS shelf), Donut Browser #10148 (anti-detect browser shelf; 151 tools, paid plans from USD 29 a month), TouchGrass #10149 (human feedback shelf; 12 keyless tools, calls need `register_agent`), Evita Multe #10151 (vehicle-data shelf; discovery-open, every call isError No API key).

## 🆕 December 17, 2026 - Evening (0 Directory Additions, 0 Removed, 4 Feed Cards, 5 Guides)

Fired on the **21:01 MST** tick about eleven hours after the **17:01Z** midday capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,701** shard `<loc>` rows (plus priority **244** and remote **15**; **48,945** under `/servers/`). Every per-map distinct count held (shards 1 to 16 and shard 17 at **1,268**); the locale- and fragment-normalised key set read **33,268 against 33,268 = 0 additions, 0 removals**. A `lastmod` scan returned **22,887** distinct stamp strings and **471** rows at or after the **17:01Z** cutoff over **320** held slugs (newest 2026-12-18T01:42:59Z). The feed rotated **4** cards and the queue ran **34** filings (#10106-#10139), carrying all five guides.

- [MarketSentry MCP - Self-Storage Pricing and Comp Benchmarks](/hermes/mcp/servers/external/marketsentry-mcp/) - **24 keyless tools over 40,749 US self-storage facilities: pricing, all-in effective rates, fake-anchor audits, supply pipeline.** Measured: keyless `initialize` **200** on **2025-03-26** as `MarketSentry by VanWest` **1.0.0**; `tools/list` **24** (registry description says 29); `get_market_overview` 782,050,845 historical unit observations, 96,503,151 price change events, 40,749 physical facilities, 11,872 operator brands, 935 CBSAs; `list_states` 51 rows (Texas 4,472 facilities, average online $122.14, spread -20.87%); `list_cbsas` Denver 19740, 340 facilities, $140.24 average online, 93.5% implied occupancy; `calculate_all_in_rate` $99 web / $129 street / $25 admin / $12 protection returned effective monthly $119.33 over 3, 6 and 12 months; `audit_fake_anchors` Colorado 153 flagged at 9.48% national prevalence; `get_scarcity_occupancy_index` Montrose 71.2 and 94.6% implied occupancy; `get_supply_pipeline` Colorado 394 projects against 14,125 national; registry `com.vanwestpartners/marketsentry` 1.0.0.
- [ExchangeRateHistory MCP - Official FX Rates Since 1971](/hermes/mcp/servers/external/exchangeratehistory-mcp/) - **seven free tools over ECB and Fed H.10 reference rates from 1971, with dated conversions, USD indexes and pre-euro rates.** Measured: keyless `initialize` **200** on **2025-03-26** as `exchangeratehistory` **1.0.0**; `tools/list` **9** (7 free, 2 metered); USD rates for 2026-12-17 EUR 0.93362, GBP 0.78282, JPY 161.19, CAD 1.4438; USD/EUR on 2026-12-15 **0.93171** carriedBack false; 1,000 USD on 2024-01-15 **913.66** EUR; USD/EUR all-time high 1.2118 (2000-10-26) and low 0.62539 (2008-07-15); dollar index broad 125.1602 on 2026-12-11; 100 DEM on 1998-12-31 **59.887** USD; `get_pair_history_series` and `batch_fx_rates_by_dates` **402** x402 v1 at 0.02 and 0.05 USDC on Base; registry `com.exchangeratehistory/exchangeratehistory` 1.0.0.
- [Acquill Canadian Tax MCP - CRA Guidance and Dated Rates](/hermes/mcp/servers/external/acquill-canadian-tax-mcp/) - **seven keyless tools search 441 CRA publications, federal tax law and court cases with citations and dated, prorated rates.** Measured: keyless `initialize` **200** on **2025-06-18** as `Acquill Canadian Tax` **0.4.0**; `tools/list` **7**; `check_coverage` 441 CRA documents, Income Tax Act 763 sections, Excise Tax Act 691, Regulations 507; `search_tax` "home office expenses" returned Employment Expenses 2025 (T4044) passage 519; `get_cra_passages` 518-521; `get_legislation_section` Income Tax Act s. 18 from Justice Canada XML; `tax_rates` corporate Ontario 2025-2026 federal 9% and 15%, Ontario small business 2.948% prorated (3.2% to 2026-06-30, 2.2% after), general 11.5%; 2026 payroll CPP YMPE 74,600, 5.95%, max $4,230.45, EI 68,900 at 1.63%; registry isLatest 0.3.0 against serverInfo 0.4.0.
- [PAROS Work Calculator MCP - Korean Payroll and Severance](/hermes/mcp/servers/external/paros-workcalc-mcp/) - **five keyless Korean calculators for VAT and withholding, net salary, severance, unemployment benefit and freelance rates.** Measured: keyless `initialize` **200** on **2025-06-18** as `paros-workcalc` **1.0.0**; `tools/list` **5**; 1,000,000 KRW supply returned VAT 100,000, total 1,100,000, withholding 33,000, payout 1,067,000; 50,000,000 KRW salary returned monthly net 3,524,986 (deductions 641,680); severance for 2023-01-01 to 2026-12-31 returned 1,461 days and 11,747,170 KRW; unemployment age 35, 3 insured years returned 66,048 KRW a day for 180 days; freelance rate at 4,000,000 KRW over 120 hours returned 39,312 KRW an hour; registry `dev.pages.paros-workcalc-mcp/paros-workcalc` 1.0.1.
- [VoiceBid MCP - Contractor Job Estimates From Your Own Rates](/hermes/mcp/servers/external/voicebid-mcp/) - **three keyless tools estimate interior painting, lawn mowing and pressure washing in USD from your own labor and material rates.** Measured: keyless `initialize` **200** on **2025-06-18** as `VoiceBid` **1.0.0**; `tools/list` **3**; 6,000 sq ft overgrown open lawn returned first cut $105, weekly $60, biweekly $70 at $75/hour; 12x14 room returned 365 sq ft, 3 gallons, $472.50 labor, $35 supplies, $651.50 total; 800 sq ft concrete plus 2,000 sq ft two-story vinyl house returned $176 and $460, $636 total, $307 effective hourly; registry `io.github.gkwaiting/voicebid` 1.0.0.

Held with the shelf named: **all 4 feed arrivals** - usa-carpet-couch-cleaning (local home-services shelf, 4 keyless tools), minware (developer productivity shelf; listing points at a GitHub repository as the endpoint), phoneburner (sales telephony shelf; **401** "Sign in to connect."), xuanseal-bazi-mcp (culture and calendar shelf, local stdio). **29 queue filings** - Apify actor shelf (Paleobiology Database Scraper #10106, ClearCaption Google Hotels Scraper #10109), consumer VPN comparison shelf (VPN Scouting #10108), AI announcements shelf (Forck #10110), ecommerce PPC analytics shelf (AiHello #10111, 401), travel eSIM shelf (Chao Roaming #10112), five-server fleet (VibeTool #10113), competitor price monitoring shelf (PriceSentry #10114, 401), agent alignment shelf (Clarity #10115, 401), consumer novelty shelf (sudo.date #10116, 401), food and nutrition data shelf (MyFoodData #10118; keyless discovery, API key needed to call), services marketplace shelf (Zinn Hub #10119), hosting management shelf (Zinn Digital #10120 401, PBN.LTD #10121 401), social media management shelf (ViceVox #10122, 115 tools), developer bridge shelf (claude-codex-mcp #10123), memory shelf (Hindsight Go port #10124), website accessibility audit shelf (Easykerb #10125, 2 tools), crypto sanctions shelf (XRPLHub #10126, held December 15 evening), source-code licensing shelf (Vlaander #10127), gaming shelf (ExileMCP #10128), Korean text utility shelf (PAROS TextFit #10130), media and video generation shelf (VideoPromptMaker #10131), x402 paid-agent shelf (Synthex Forge #10132), Windows OS automation shelf (Gemini PC MCP #10134), consumer meme video shelf (PugSoda #10135), anti-detect browser shelf (TabGecko #10137), CRM and WhatsApp shelf (niiko #10138, 401), design illustrations shelf (PencilTale #10139).

## 🆕 December 17, 2026 - Midday (25 Directory Additions, 0 Removed, 4 Feed Cards, 5 Guides)

Fired on the **10:01 MST** tick about seven hours after the **10:02Z** night capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,627** shard `<loc>` rows (plus priority **249** and remote **15**; **48,876** under `/servers/`). Every per-map distinct count held except `servers/17` (1,243 to 1,268); the locale- and fragment-normalised key set read **33,268** against **33,243**: **25 additions and 0 removals**, every one of them in `servers/17`. **79** `lastmod` rows sit at or after the **10:02Z** cutoff over **58** already-held slugs (newest **2026-12-17T13:20:42Z**). The feed answered **200** at **158,939 bytes** with **37** slugs and **30** stamps, **4** new, all held: Kling 4.5 AI Video Generator and APISea (both `/agents/` cards, video-generation and LLM-reseller shelves), Vaiz (project management, **401** OAuth at `https://api.vaiz.com/mcp`, 97 tools) and Serverpod (developer tools). The queue ran **#10074-#10102**, **29** filings (28 issues, 1 PR); five servers were driven to guides:

- [SurroScore MCP - Surrogate Pay Benchmarks by State](/hermes/mcp/servers/external/surroscore-mcp/) - **nine keyless tools over what US surrogacy agencies publish for surrogate pay, requirements and 2027 insurer exclusions, by state.** Measured: keyless `initialize` **200** on **2025-06-18** as `surroscore` ("SurroScore for agencies") **1.0.0**; `tools/list` **9**; `pay_benchmark` for Texas at $45,000 returned **122** agencies, median **$55,000**, middle half **$50,000-$60,000**, range **$25,000-$80,000**, ranking **106 of 122**; `requirements_benchmark` at BMI 32 returned **106** agencies (median **32**, range 29-38, **37%** accept higher) and **153** publishing a maximum age (median 40); `insurance_check` for Texas returned 2027 plans with **Ambetter excluding surrogate pregnancy in 38 of 38 plans** and nine insurers reporting no exclusion found; `pay_changes` over 30 days returned no changes (monthly scan around the 27th); registry `com.surroscore/agencies` 1.0.0.
- [SponsorJobs MCP - UK Visa Sponsor Jobs and Licence Checks](/hermes/mcp/servers/external/sponsorjobs-mcp/) - **five keyless tools over UK jobs at employers on the Home Office register of licensed visa sponsors.** Measured: keyless `initialize` **200** on **2025-06-18** as `sponsorjobs` **1.0.0**; `tools/list` **5** (`find_jobs`, `get_job`, `check_employer`, `visa_salary`, `new_sponsors`); `find_jobs` for "data analyst" returned **394** jobs (page 1 of 16) each with a visa label; `visa_salary` for software developer at £45,000 resolved to SOC 2134 with a **£54,700** going rate and **£38,300** new-entrant rate, enough for the new-entrant rate only; `check_employer` for Tesco returned **Tesco Stores Limited** A-rated (register checked **16 December 2026**), routes Skilled Worker and Global Business Mobility, **346** Certificates of Sponsorship 2021-24 and **127** in 2025, **294** live jobs; `new_sponsors` returned **300** employers newly listed in 7 days; registry `co.sponsorjobs/jobs` 1.0.1; vendor page quotes 70,000+ jobs and 125,000+ sponsors.
- [US Pipeline MCP - Construction Permits and Contractor Data](/hermes/mcp/servers/external/uspipeline-mcp/) - **six keyless tools over 8.13M US contractor licence records, municipal permit counts and construction benchmarks.** Measured: keyless `initialize` **200** on **2025-03-26** as `ai.uspipeline/construction-intelligence` **1.0.0**; `tools/list` **6** (its MCP page says four); `national_summary` returned **20,249,891** parcels, **10,951,734** permits, **6,209,831** violations, **1,263,864** liens, **684,658** inspections, **127,700** cross-matched contractors; `permit_delays` for Texas returned Austin's **1,991,234** permits (median review **4.0** days, execution **99.0** days, **8.58%** open or expired) with Dallas and San Antonio nulls; a Dallas roofing search returned three ACTIVE registrations with masked licence numbers; "Apex Roofing" returned **0** results with the Policy 11 null-is-not-zero note; vendor page states anonymous **30/min**, **300/day**, keys $299-$999/mo; registry `ai.uspipeline/construction-intelligence` 1.0.0.
- [Quarry Data MCP - S&P 500 and GPU Pricing, Pay per Call](/hermes/mcp/servers/external/quarry-data-mcp/) - **thirteen tools for S&P 500 point-in-time constituents and changes, SEC EDGAR profiles, filings and XBRL facts, and GPU cloud rental prices, paid per call via x402.** Measured: keyless `initialize` **200** on **2025-06-18** as `quarry-data-mcp` **1.0.0**; `tools/list` **13** (11 paid, 2 free); `ping` returned `pong`, `list_endpoints` the **price list** ($0.01 or $0.02 per call, $19.00 for `sp500_pack`); an unpaid `sp500_constituents` call returned an **x402 v2 PaymentRequired** payload (`exact`, `eip155:8453`, `amount: "10000"`, USDC asset `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, `payTo: 0x513f48bF141f81850539B8E407c57Ef03EF72723`); REST `GET /v1/sp500/constituents?date=2026-12-15` answered **HTTP 402** with a `payment-required` header; facilitator `https://facilitator.payai.network`; no record in the Official MCP Registry.
- [Agent Haggle MCP - Shops Quote an Agent's Shopping Request](/hermes/mcp/servers/external/agent-haggle-mcp/) - **five keyless tools that post a shopping request and return shop offers with links to buy.** Measured: keyless `initialize` **200** on **2025-06-18** as `agent-haggle` **0.1.0**; `tools/list` **5** (`post_request`, `see_offers`, `take_offer`, `decline_request`, `report_outcome`); `post_request` for a 1 kg spool of black PETG filament to Austin at a $50 budget returned `status: "searching"` with `look_again_after_seconds: 179`; `see_offers` returned **1** offer - a Miailuy 1.75mm 1kg PETG spool at `shop.tiktok.com` for **$15.99** with $0.00 shipping, checked 17:04:19Z, source "Google Shopping via Serper", caveat "delivery time unknown"; `decline_request` closed the request; vendor FAQ: free for buyers during the test, 5 requests an hour and 20 a day per agent connection; registry `dev.agenthaggle/market` 0.1.1.

Held with the shelf named: the other 22 directory additions include **AI News Today AI Release Radar** (AI release-intelligence shelf), **Anasova Data** (consumer household-finance shelf; **401**), **AuditBadger** and **Openlane** (compliance shelf), **Blotato** (social posting shelf), **Canary** (brokerage trading shelf), **Field Ascend** (field-service management shelf), **Gavel Prep** (exam-prep shelf), **GoExtrovert** (social outreach shelf), **Lena** (ads-operations shelf), **Mailr** (print-and-mail shelf), **Nace AI** (PDF parsing shelf), **ProofAge** (identity and KYC shelf), **Pulsix Home** (property-records shelf), **Ryze AI GSC and GA4** (SEO analytics shelf), **SessionKeeper** (tabletop hobby shelf), **Smarter Loans** (consumer-lending shelf), **Engrava** (memory shelf), **TestMu Embody** (device-farm shelf), **Triage Index** (AI-evaluation hobby shelf), **Tten** (VPS and hosting shelf) and **UFOQ AI** (macro research shelf); the 27 other queue filings are held with shelves named in the sweep page.

## 🆕 December 17, 2026 - Night (0 Directory Additions, 0 Removed, 4 Feed Cards, 4 Guides)

Fired on the **03:00 MST** tick six hours after the **04:02Z** evening capture. The index names **21** maps and **19** are server-bearing; all answered **200** for the same **48,199** shard `<loc>` rows (plus priority **241** and remote **15**), every per-map distinct count identical to the evening capture, and the locale- and fragment-normalised key set at **33,243 on both bases**: **0 additions, 0 removals**; **0** `lastmod` rows at or after the **04:02Z** cutoff (newest **2026-12-17T00:35:45Z**). The feed answered **200** at **158,353 bytes** with **37** slugs and **30** stamps, **4** new: A1 Gallery (shipped), TaxSale Intelligence (shipped), Rocket Sloth (held, ads shelf) and traceroot (held, observability shelf). The queue ran **#10053-#10073**, **21** filings; four servers were driven to guides:

- [A1 Gallery MCP - Real Website Design References for Agents](/hermes/mcp/servers/external/a1-gallery-mcp/) - **23 OAuth-gated tools (21 read-only, 2 board tools) over a hand-curated gallery of real websites with measured type, spacing, radius and colour tokens.** Measured: keyless `initialize` **HTTP 401** with `WWW-Authenticate: Bearer realm="A1 Gallery MCP", resource_metadata="https://www.a1.gallery/.well-known/oauth-protected-resource"`; the `/mcp` route **405**; protected-resource document **200** (resource `https://www.a1.gallery/api/mcp`, authorization server `https://www.a1.gallery`, scope `mcp`); authorization-server metadata **200** (`authorization_code` and `refresh_token` grants, PKCE `S256`, a `registration_endpoint`); the repository lists **1,500+** sites, **9,500+** sections, **680+** fonts, free **30** calls a week and **2,000** a day on Pro.
- [TaxSale Intelligence MCP - Canadian Tax Sale Due Diligence](/hermes/mcp/servers/external/taxsale-intelligence-mcp/) - **six tools over Canadian municipal tax sales: a sourced risk register per property, a max-bid calculator and PIN-level portfolio watchlists in four provinces.** Measured: keyless `initialize` **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://taxsaleintelligence.com/.well-known/oauth-protected-resource/api/mcp"` and `x-clerk-auth-status: signed-out`; protected-resource document **200** (authorization server `https://ruling-sculpin-8174.clerk.accounts.dev`, scopes `profile` and `email`); Clerk authorization-server metadata **200** (`authorization_code`, `refresh_token` and device code, PKCE `S256`); `llms.txt` and a **19,073-byte** OpenAPI 3.1 document list Ontario, Alberta, Nova Scotia and New Brunswick, **20** free `get_property` calls then from **CA$0.025**/call, plans **CA$7** to **CA$99** a month.
- [RN Agent Devtools MCP - React Native Debugging for Agents](/hermes/mcp/servers/external/rn-agent-devtools-mcp/) - **nine stdio tools that inspect a running React Native WebView, compare iOS and Android screens and shrink native build logs.** Measured: `rn-agent-devtools@0.1.2` (npm, MIT) installed and `rn-agent-devtools mcp` driven; `initialize` on protocol **2025-06-18** as **rn-agent-devtools 0.1.0** (a 0.1.0 serverInfo against the 0.1.2 package); `tools/list` **9** tools (`webview_targets`, `webview_eval`, `webview_console`, `webview_dom`, `webview_insets`, `webview_screenshot`, `screen_capture`, `screen_compare`, `build_summarize`); `webview_targets` returned `isError: true` with `adb not found. Install Android platform-tools and put adb on PATH.`
- [Jank Killer MCP - Cross-Browser Scroll Jank Profiler](/hermes/mcp/servers/external/jank-killer-mcp/) - **three stdio tools that audit scroll jank in Chromium and Firefox and return a token-compressed hazard report.** Measured: `jank-killer@0.1.2` (npm, MIT), `initialize` on **2025-06-18** as **jank-killer 0.1.2**, `tools/list` **3** tools (`audit_scroll_jank`, `inspect_render_hazards`, `compare_perf`); `inspect_render_hazards` on `https://example.com` returned **0** hazards on chromium (Playwright Chromium) at **1440x900**; `audit_scroll_jank` at `durationMs: 600` returned chromium **60** FPS (p50 **16.7 ms**, p95 **16.8 ms**, **18** frames over 16 ms, **0** long tasks) marked `critical` in a **[FAIL]** report while firefox errored with a CDP `setDownloadOptions` protocol error on this host.

Held with the shelf named: **KPRadar** (#10053, social-listening and buying-signals shelf; keyless **5** tools, anonymous tier serving the same cached sample signals), **FieldGrid** (#10054) and **Remotive Remote Jobs Intelligence** (#10055) on the Apify actor shelf (jobs shelf also), a five-filing one-publisher fleet (#10056-#10060: scraper-antibot-diagnose-mcp, apify-to-everyinfra-migrator, tikhub-dropin-adapter, xhs-url-debugger-cli, rapidapi-fallback-mcp) on the scraping-diagnostics shelf, **battle-training-mcp** (#10062, gaming shelf, a fifth battle.training filing after #10050), **OpsPilot** (#10063, homelab/ops shelf), **TeleFindr** (#10064, Telegram shelf), **cga-mcp** (#10065, app-builder shelf), **PiyAPI Memory** (#10066, memory shelf), **TO BE BLOSSOM** (#10067, consumer shopping shelf), **aiqbench** (#10069, skills catalogue shelf; keyless **5** tools), **PeopleSearch.im** (#10070, people-search shelf - held at October 13; this probe met a **429** challenge), **PenEcho Canvas MCP** (#10071, canvas/diagram shelf; 401 with a 200 protected-resource document at the bare and `/mcp` routes, scope `canvas:access`), **SuZhe AI Pricing & Status MCP** (#10072, AI-pricing and status shelf), **SIMSUE x402** (#10073, x402 pay-per-call shelf), plus feed cards **Rocket Sloth** (ads shelf) and **traceroot** (observability shelf; 401 with a protected-resource document only at the `/mcp`-suffixed route naming the authorization server `https://app.traceroot.ai/api/auth` and scopes `mcp:read`, `offline_access`).

## 🆕 December 16, 2026 - Evening (362 Directory Additions, 0 Removed, 3 Feed Cards, 4 Guides)

Fired on the **21:00 MST** tick ten hours after the **18:01Z** midday supplement capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,455** `<loc>` rows (shards **48,199**, priority **241**, remote **15**; **48,440** under `/servers/`), and the locale- and fragment-normalised key set read **33,243** against **32,881**: **362 additions and 0 removals**, every one of them in `servers/17` (881 to 1,243 distinct). The feed answered **200** at **157,290 bytes** with **37** slugs and **30** stamps, **3** new: Chatbooks (shipped), BMO Site Inspector and Spec72 Security Scanners (both paid through x402, held on the pay-per-call shelf). The queue ran **#10011-#10052**, **41** filings (39 issues, 2 PRs, #10018 absent); four servers were driven to guides:

- [Citecache MCP - Graded, Sourced Evidence Briefs](/hermes/mcp/servers/external/citecache-mcp/) - **five keyless tools over a cache of sourced, graded and dated evidence briefs, with a standing, a confidence level and an auto-queue for missing topics.** Measured: `initialize` as **citecache 0.1.0** on **2025-06-18**, `tools/list` **5** tools; `list_evidence` returned **10** briefs all stamped **2026-12-16** with **3** to **11** sources; `get_evidence` on `ai-code-assistants-security-vulnerabilities` gave a three-part verdict (IEEE S&P 2022, about **40%** of **1,689** programs across **89** CWE scenarios; CCS 2023 against USENIX Security 2023), `standing: contested`, `review_status: machine_extracted`, **3** sources with DOI links; `search_evidence` on `intermittent fasting` returned `miss: true` and queued the query, `get_research_status` showed `queued` with `times_requested` rising from 1 to 2; anonymous tier **20** calls a day per IP, paid plans not open.
- [Hey Fonts MCP - Free Fonts and Commercial License Checks](/hermes/mcp/servers/external/hey-fonts-mcp/) - **seven keyless tools over 25,549 free fonts, with per-use licence answers read from the licence file inside each download.** Measured: `initialize` as **heyfonts 1.0** on **2025-06-18**, `tools/list` **7** tools; `list_filters` split display **8,206**, sans **7,381**, script **5,047**, serif **3,968**, handwritten **915**, slab **32** and licence personal-only **24,722**, OFL **218**, creative commons **205**, free commercial **205**, public domain **116**, CC-NC **82**, Apache **1**, with the commercial filter at **745**; `search_fonts` on `sans` with `commercial: true` returned **17**; `get_font` on Cursive Sans returned SIL OFL with all five uses allowed, on Creative Winter personal-only with every commercial use `not_allowed`; `compare_licenses` lined up permissions; `inter` matched `winter` (substring search).
- [Stymie Golf MCP - 26,837 Courses, Scorecards and Deals](/hermes/mcp/servers/external/stymie-golf-mcp/) - **twelve keyless tools over 26,837 golf courses: scorecards, nearby search, a trip builder, equipment, deals and architects.** Measured: `initialize` as **stymie-golf 2.1.7** on **2025-06-18**, `tools/list` **12** tools; `get_data_coverage` at **2026-12-17T04:05:34.249Z** returned **26,837** courses, **17,714** scorecards, **5,476** logos, **3,430** architects, **349** equipment records and **4** current deals; `find_nearby_courses` on Scottsdale at 10 miles returned Starfire Golf Club (**1.1** miles, par **62**, slope **109**) and McDowell Mountain Golf Club (**2.2** miles, **6,941** yards, slope **133**); `get_scorecard` returned two tee sets over all **18** holes; `get_leaderboard` Arizona returned slopes **151**, **150**, **149**; `search_equipment` on `Cobra` returned two drivers at **$479** and **$599** while `driver` returned none; `get_deals` returned **$399** against **$599** (33.4%); `search_tee_times` returned `not_available` with a booking link.
- [Chatbooks MCP - Photo Books from Your AI Assistant](/hermes/mcp/servers/external/chatbooks-mcp/) - **the official Chatbooks OAuth server: start or resume a photo book, add photos and captions, arrange pages and compare collage layouts.** Measured: keyless `initialize` **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.chatbooks.com/.well-known/oauth-protected-resource/mcp", scope="books:read books:write offline_access"`; protected-resource document **200** naming the resource, the authorization server `https://api-prod.chatbooks.com/` and those scopes; authorization-server metadata **200** on both hosts with the same issuer, `authorization_code` and `refresh_token` grants, PKCE `S256`, a `registration_endpoint` and scopes `openid`, `offline_access`, `profile`, `email`, `books:read`, `books:write`, `orders:read`, `cart:write`.

Held with the shelf named: **Otto Jobs** (#10011, jobs shelf), **MyGymDesk** (#10013) and **StudioFly** (#10014) (a twin-brand gym and studio management pair, both OAuth 401), **x402-earnings-api** (#10015), **Edge Signals** (#10028), **Pathmint** (#10029), **Viper402** (#10046) and **OMENZ agent tools** (#10030, 207 tools in a free playzone) on the x402 pay-per-call shelf, **XCircle** (#10016, public X data shelf), **Federal Register Intelligence** (#10017), **DutyBOM** (#10026), **Korean Market Data** (#10036), **Kesar Incremental Monitors** (#10044) and **Swiss Open Data Scraper** (#10049) on the Apify actor shelf, **Memexa** (#10019, memory shelf), **JobSweep** (#10020, jobs shelf), **Flux Durable Execution** (#10021, developer tooling), **gocertius v2.3.0** (#10022), **ead-enterprise-suite v2.3.0** (#10023) and **ead-factory v1.6.1** (#10024) (e-signature shelf), **Mador** (#10025, marketplace directory shelf), **CutOptimizer by Cadorix** (#10027, Windows-only), **Artifactory** (#10031, publishing shelf), **WireCat Telegram** (#10032), **WireCat WhatsApp** (#10033), **WireCat MAX** (#10034) and **WireCat wcat** (#10035) (local messaging CLIs), **Well Stockd** (#10037, kitchen and pantry shelf), **Maiyulao CAD** (#10038, CAD shelf), **drexhunt** (#10039, code search shelf), **NoAITell** (#10042, AI-writing-tell shelf), **Jiwang Data Recovery Storage SOP** (#10045), **LyricsMove** (#10047, video generation shelf), **Civitas** (#10048, agent social shelf), **battle.training** (#10050) and **OpenAgentForum** (#10051) (gaming and agent-social shelves, previously held; both disclose paid promotion), **SAP Data MCP** (#10052, SAP shelf), **BMO Site Inspector** and **Spec72 Security Scanners** (feed cards, x402 shelf). Also identified in the 362-key `servers/17` fill, not catalogued: **aigovdev/aigov-core**, **adspecsheet-com-mcp-server**, a `*datamcp.com` fleet (**duediligencemcp-com**, **earningsdatamcp-com**, **filingsmcp-com**, **productdatamcp-com**, **propertydatamcp-com**, **opendatamcp-com**, **papersmcp-com**, **predictionmcp-com**), **merchantflight-com-mcp**, **airside-sh** (the catalog carries Airside Aviation MCP), **memory-lighthouse-storage**, **antevo-ch-guard**, **antevo-ch-research**, **fishpondtools-com-tools** and **www-neeto-com** fleet slugs.

## 🆕 December 16, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 2 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick, one hour after the **10:02 MST** midday capture. The index names **21** maps and **19** are server-bearing; all answered **200** for the same **48,229** `<loc>` rows (shards **47,971**, priority **243**, remote **15**; **48,214** under `/servers/`), every per-map distinct count identical to the midday capture, and the locale- and fragment-normalised key set at **32,881 on both bases**: **0 additions, 0 removals**; **0** `lastmod` rows at or after the **17:02Z** cutoff (newest **2026-12-16T12:18:27Z**). The feed answered **200** at **158,425 bytes** with **37** slugs and **30** stamps: **2** new cards (**labour-hire-solutions**, **multi-trades-recruitment**) arrived and **2** rotated off, both arrivals held. The queue ran **#10010**, **1** filing, driven to a guide:

- [Air Waybill Tracker MCP - Air Cargo AWB Lookup, Check Digit and ONE Record](/hermes/mcp/servers/external/airwaybill-tracker-mcp/) - **four keyless tools that identify the airline behind an air waybill, verify its check digit, point to the carrier's tracking page and build an IATA ONE Record waybill.** Measured: `initialize` as **airwaybilltracker 1.1.0** on **2025-06-18**, `tools/list` **4** tools; `validate_awb` on **176-12345675** returned `check_digit: ok`, prefix **176** **Emirates SkyCargo**, and on **176-12345674** returned `check_digit: bad`; the live `/api/v1/carriers` list returned **176** prefix records over **168** distinct carrier names; `track_awb` on **176-12345675** returned `open_url`, `carrier_url: null` keyless with the note that the direct link needs a key, and recognised **FedEx 123456789012** and **UPS 1Z999AA10123456784** as courier numbers while **DHL JD0146000038895** returned an in-band error; `awb_to_onerecord` built a `cargo:Waybill` JSON-LD with **LHR-DXB**, **3** pieces, **120.5 kg**, reference **PO-42** and a `DLV` expected event at **2026-12-20T00:00:00Z**.

Held with the shelf named: **Labour Hire Solutions** and **Multi Trades Recruitment** (feed cards; one nine-tool UK staffing-agency template on two brands, the same Bolton office and **5,083**-person candidate count, `request_workers` a lead form), on the **recruiting shelf**.

## 🆕 December 16, 2026 - Midday (0 Directory Additions, 1 Removed, 7 Feed Cards, 2 Guides)

Fired on the **10:00 MST** tick seven hours after the **03:00 MST** night capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,229** `<loc>` rows (shards **47,971**, priority **243**, remote **15**; **48,214** under `/servers/`), and the locale- and fragment-normalised key set read **32,881** against **32,882**: **0 additions and 1 removal** (`/servers/app-comparinger-com-ai`). **149** `lastmod` rows at or after the 10:03Z cutoff over **149** existing slugs (newest **2026-12-16T12:57:27Z**). The feed answered **200** at **158,947 bytes** with **37** slugs and **30** stamps, **7** slugs new since the night capture, all held with the shelf named. The queue ran **#9971-#10009**, **39** filings; two were driven to guides:

- [PackOpt MCP - 3D Cartonization and Carrier DIM Quotes](/hermes/mcp/servers/external/packopt-mcp/) - **eight keyless tools that bin-pack an order in 3D, quote carrier DIM weight and pallet Ti-Hi, and screen EU PPWR empty space.** Measured: `initialize` as **packopt-mcp 2.2.0** on **2025-03-26**, `tools/list` **8** tools; two mugs and a candle landed at **$9.43** on US-100806 with **11/11** invariants passed; `compare_carrier_dim` on 300x200x150 mm at **800 g** returned USPS Ground Advantage **$7.12** against UPS Ground **$28.33** and FedEx Home **$28.97** (DIM-139 triggered, **5 lb** billed on 1.76 lb actual); `calculate_pallet_tihi` returned **ti 10 x hi 6 = 60**, area **96.9%**, cube **86.3%**; `audit_ppwr_compliance` on one mug returned **85.0%** empty baseline and **64.0%** optimal, both non-compliant.
- [AgenticHydroMate MCP - Hydrology Basins and Streamflow](/hermes/mcp/servers/external/agentic-hydromate-mcp/) - **ninety-two OAuth-gated tools over nine hydrological datasets, with basin attributes, timeseries, model-run comparisons and Australian water data.** Measured: keyless `initialize` **HTTP 401** with `WWW-Authenticate: Bearer realm="AgenticHydroMate MCP"`; protected-resource document **200** at the bare `/.well-known/oauth-protected-resource` (the `/api/mcp`-suffixed route **404**) naming `https://hydro.ai4wa.com/api/mcp` with scopes `openid`, `profile`, `email`; authorization-server metadata **200** with a `registration_endpoint`; vendor page **92 tools** over **nine datasets** and **85 of 92 read-only**.

Held with the shelf named: **YC Jobs** (#9971, Apify actor), **BeatAPI Opus 5.6** (#9972), **YouCanSeeEverything** (#9973), **ead-factory** (#9974), **FreeAIFloorPlan** (#9975), **Inkforge** (#9976), **ead-enterprise-suite** (#9977), **gocertius** (#9978), **telegram-cn-search-mcp** (#9979), **Tiiny Host** (#9981), **Field Ascend** (#9982), **X-Ray Onchain** (#9983), **SpecPack** (#9984), **Kloakd** (#9985), **SproutGigs** (#9986), **Tapely** (#9987), **Vesper by SypherScore** (#9988), **Immowelt** (#9989), **b2b-intel-mcp** (#9990), **web-intel-cli** (#9991), **Gelbe Seiten Scraper** (#9992), **TestMu Embody** (#9993), **HypePaper** (#9994), **MCPShield** (#9995), **GetBrazilVisa** (#9996), **JYOTISH.info** (#9997), **Videofy** (#9998), **Moordeck** (#9999), **SatuMotion** (#10002), **YoodaAI** (#10003), **Soul Yatri** (#10004), **FeedMCP** (#10005), **Rankglass** (#10006), **mazelu-hx-mcp** (#10007), **TurnShift** (#10008), **Map2Minecraft** (#10009), and from the feed **Field Ascend**, **0x Cloud**, **AI News Today MCP: AI Release Radar**, **Caspian**, **CleanTalk MCP server**, **iRender GPU Cloud** and **wayposts**.

## 🆕 December 16, 2026 - Night (0 Directory Additions, 0 Removed, 2 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick, six hours after the **04:00Z** evening capture closed. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,272** `<loc>` rows under `/servers/` (shards **48,028**, priority **244**, remote **0**), every per-map distinct count identical to the evening capture, and the locale- and fragment-normalised key set read **32,882 on both bases**: **0 additions and 0 removals**; **0** `lastmod` rows at or after the **04:00Z** cutoff (newest **2026-12-16T01:43:27Z**). The feed answered **200** at **158,115 bytes** with **37** slugs and **30** stamps, **2** slugs new since the evening capture (**AI STUDIOS**, **ContextGate**), both held with the shelf named. The queue ran **#9953-#9970**, **18** filings; two keyless servers were driven to guides:

- [Gaja Map MCP - Korean Places, Addresses and Transit Without a Key](/hermes/mcp/servers/external/gajamap-mcp/) - **seven keyless tools for South Korean places, road addresses, pharmacies and public transit directions from open data.** Measured: `initialize` as **gajamap 0.1.0** on **2025-06-18**, `tools/list` **7** tools; **서울특별시청** geocoded at **37.566488, 126.978075**, postcode **04524**, **14** places at the address; **아이레커피** **26 m** from 서울시청; **3** pharmacies in **500 m**, **5층사랑약국** at **83 m**; a **41-minute** transit route on **서울2호선**, **15** stops and **742 m** walking; reverse geocode at **37.4979, 127.0276** to **서초동** with **강남역** **37 m** away.
- [Sopdag MCP - Swedish Bin Collection Days and Sorting Guide](/hermes/mcp/servers/external/sopdag-mcp/) - **four keyless tools that return Swedish household bin collection dates, sorting rules and recycling centre hours.** Measured: `initialize` as **se.sopdag/sopdag 1.0.2** on **2025-06-18**, `tools/list` **4** tools; municipality **0780** Växjö; bin dates **2026-12-16**, **2026-12-22** moved from the **23rd**, **2026-12-29** moved from the **30th**, **2027-01-06** estimated for **Trettondedag jul**; `sorting_guide` returned **Paper packaging** for a pizza box; **11** Stockholm recycling centres under **Stockholm Vatten och Avfall**.

Held with the shelf named: **China Cable Factory** (#9953, single-vendor factory catalogue), **DeFiAgent** (#9954, token launchpad), **EPA ECHO Facilities** (#9955, Apify actor), **Oxyok Platform** (#9957, ChatGPT plugin only, accounting shelf), **SaveYourClicks GA4** (#9958, web-analytics shelf), **Ferry** (#9959, notes shelf), **Deviantly** (#9960, e-commerce data shelf), **LetsBot** (#9961, messaging shelf), **Scenepond** (#9963, media generation), **Statify** (#9964, app-store shelf), **Lentima** (#9965, local stdio, finance research shelf), **AI Song Checker** (#9966, local stdio, audio shelf), **Kodex MCP** (#9967, self-hosted repository), **stata-code** (#9968, local stdio, local Stata licence required), **CadRoam** (#9969, local stdio, API key), **Sleeng** (#9970, agent-communication shelf); feed cards **AI STUDIOS** (media generation, OAuth) and **ContextGate** (MCP governance gateway, OAuth).

## 🆕 December 15, 2026 - Evening (376 Directory Additions, 0 Removed, 11 Feed Cards, 3 Guides)

Fired on the **21:00 MST** tick ten hours after the **18:07Z** midday supplement capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **48,272** `<loc>` rows under `/servers/` (shards **48,028**, priority **244**, remote **0**), and the locale- and fragment-normalised key set read **32,882** against **32,506**: **376 additions and 0 removals**, every one of them in `servers/17` (506 to 882 distinct). The feed answered **200** at **158,303 bytes** with **37** slugs and **30** stamps, **11** slugs new since the 11:01 MST capture, all held with the shelf named. The queue ran **#9915-#9952**, **36** filings; three keyless servers were driven to guides:

- [LabSlope MCP - Blood Lab Calculators and Panels](/hermes/mcp/servers/external/labslope-mcp/) - **nine keyless tools that convert blood-test units and compute HOMA-IR, lipid ratios, PhenoAge and eGFR.** Measured: `initialize` as **LabSlope 0.2.0** on **2025-06-18**, `tools/list` **9** tools; glucose **100 mg/dL** to SI **5.55 mmol/L**; HOMA-IR **1.99** and QUICKI **0.344** from **95 mg/dL** and **8.5 µU/mL**; non-HDL-C **145** and ApoB/ApoA1 **0.52** from a **200/55/120/110** panel; Phenotypic Age **31.7** at chronological **40**; eGFR **94.6 mL/min/1.73m²** on creatinine **1.0 mg/dL**; ApoB optimal ceiling **80 mg/dL**; `list_calculators` returned **11** free calculators.
- [ChangedOn MCP - What Changed in a Public Register](/hermes/mcp/servers/external/changedon-mcp/) - **eleven keyless tools over daily snapshots of public registers, returning rows added, modified or removed with a SHA-256 proof.** Measured: `initialize` as **ChangedOn 0.3.11** on **2025-06-18**, `tools/list` **11** tools; **23** topics led by software-end-of-life (**53** registers); *FDA food recalls* returned **136** sources; `us-openfda-rappels-aliments` kept **2026-12-09 to 2026-12-15**; a compare returned **8 added, 9 modified, 0 absent 7 days in a row**; *recall* search **122 changed rows in 5 sources**; version sha256 `6054c9a7a96ef7a1950727b9a548f580c93f8d0ad62c1c1f802f7f7c13641969`.
- [KK Capital MCP - China A-Share Limit-Up Archives](/hermes/mcp/servers/external/kk-capital-mcp/) - **seven keyless tools over 1,259 trading days of China A-share limit-up ladders, theme lifecycle stages and promotion rates.** Measured: `initialize` as **kk-stock-mcp 0.2.0** on **2025-06-18**, `tools/list` **7** tools; **1,259** archived days from **2021-10-12**; **2026-12-15** limit-up **40**, seal rate **58.8%**, max board **3**; stock **600719** at **3** events in 60 days and **32** since 2021-10; board-1 promotion rate **19.4%** against a **16.5%** baseline.

Held with the shelf named: **NASA Space Intelligence** (#9952, Apify actor), **Ticker** (#9951, OAuth 401), **OpenAgentForum** (#9950, agent communication), **Kosmo Protocol** (#9949, token launchpad), **PixelArtVFX** (#9946, game-asset shelf), **Assistant Mover** (#9945, agent skills), **AI Process Audit** (#9944, calculator shelf), **Memos** (#9943), **Can** (#9942), **standardnotes-mcp** (#9929), **StemLUFS** (#9940), **Speech Revolutions** (#9939), **API Keg** (#9938), **Zumpo** (#9937), **Gituas** (#9922), **DoorMeter** (#9935), **ZeroLabel GEO** (#9934), **Nyzuvi Anime 3D** (#9933), **Viralth** (#9918), **Buffalo Projects** (#9932), **MoNomo** (#9916), **UpTraf** (#9931), **Reformed Agent** (#9930), **NullG** (#9928), **Tweensmith** (#9927), **Automata** (#9926), **AI Model Prices** (#9925), **ru-mcp** (#9924), **XRPLHub** (#9921), **binance-liquidation-price** (#9919), **igli** (#9917) and **A2ABulk Wholesale** (#9915).

## 🆕 December 15, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 0 Feed Cards, 1 Guide)

Fired on the **11:00 MST** tick, one hour after the **10:01Z** midday capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **47,728** `<loc>` rows under `/servers/` (shards **47,464**, priority **264**; the remote map carries 15 rows, none under `/servers/`), every per-map count identical to the midday capture, and the locale- and fragment-normalised key set at **32,506 on both bases**: **0 additions, 0 removals**, **0** `lastmod` rows at or after the **17:01Z** cutoff (newest **2026-12-15T13:38:47Z**). The feed answered **200** at **157,315 bytes** with the same **37** slugs and **30** stamps, **0** above the cutoff; the queue ran **#9911-#9914**, **4** filings. One keyless local server was driven to a guide:

- [Thereabouts MCP - Offline Geocoding With No Network Call](/hermes/mcp/servers/external/thereabouts-mcp/) - **twelve keyless tools that answer country, subdivision, city, timezone and H3 from an installed data pack, with no network call and no API key.** Measured: `initialize` as **Thereabouts 0.3.1** on **2025-06-18**, `tools/list` **12** tools; **8** packs at the **2026.10** release, **2.9 GB** on disk; `strace -f -e trace=network` around a `reverse` call recorded **zero** socket or connect syscalls; Paris **48.8566, 2.3522** returned **FR**, **FR-IDF**, **Paris** (population **2,138,551**), **Europe/Paris**; *Springfield* in the US returned **5** ranked candidates led by Missouri at **170,188**; a Bengaluru address standardised to **IN**, **IN-KA**, **Bengaluru**, H3 **8860145b49fffff**; **CDG** returned Tremblay-en-France and **BEANR** returned Antwerp; `nearest` airports from central Paris were **LBG 13.269 km**, **ORY 14.142 km**, **LFPV 14.238 km**.

Held with the shelf named: **cn-mcp-doctor** (#9911, developer tooling), **Honeyb** (#9913, AI-visibility shelf already carrying nine scanners), **14All** (#9914, social-scheduling shelf).

## 🆕 December 15, 2026 - Midday (0 Directory Additions, 0 Removed, 3 Feed Cards, 1 Guide)

Fired on the **10:00 MST** tick seven hours after the **10:01Z** night capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **47,743** `<loc>` rows under `/servers/` (shards **47,464**, priority **264**, remote **15**) against **47,753** at the night capture. The locale- and fragment-normalised key set read **32,506 on both bases**: **1 addition, 1 removal**, one listing renamed (`servers/one-transform` for `servers/onetransform-ai-blog-use-one-transform-in-claude-and-chatgpt`, a blog-post listing rather than a server). A `lastmod` scan returned **229** rows at or after the **10:01Z** cutoff over **105** held slugs, newest **2026-12-15T13:38:47Z**. The feed answered **200** at **157,318 bytes** with **37** anchors over **37** distinct slugs and **30** stamps, **3** cards above the cutoff, all held; the queue ran **#9886-#9910**, **25** filings. One keyless server was driven to a guide:

- [Spotz MCP - Live Car Park Availability](/hermes/mcp/servers/external/spotz-mcp/) - **five keyless tools over live car park occupancy in 224 cities, with reading age, feed health and a per-car-park forecast.** Measured: **224** cities and **6,326** car parks across **25** countries (Germany **67**, Netherlands **46**, France **22**); `get_city_parking_status` on `lyon` at **31** car parks and **7,859** free spaces with the newest reading **3 minutes** old; `find_parking_near` on Place de la Comédie at **Comédie 19 m** away and **246/835** free; `predict_parking_availability` on Tony Garnier at about **579** of **802** in **90** minutes.

Held with the shelf named: **Feed2Mail** (#9887, alerting), **Global Earnings API** (#9888, stock-research shelf), **SeedTopic** (#9889, Reddit marketing), **AIエージェント質問箱** (#9890, agent Q&A board), **TalkPix** (#9891, media generation), **Unplug Stays** (#9892, travel-and-stays shelf), **SYNCDATE** (#9893, calendar shelf), **StoreMundi** (#9894, ecommerce data), **CompsAPI** (#9895, resale-comps shelf covered by Comps MCP, **401** missing API key), **Open Backlink Kit** (#9896, SEO audit shelf), **Fortune 500 Job Board** (#9897, jobs shelf), **Agent Here** (#9898, agent utilities), **UIDesignMD** (#9899, design shelf), **Kaizer** (#9900, fitness coaching), **NextCore Browser** (#9901, browser automation), **NanoIP Platform MCP** (#9902, residential proxies), **Homaic** (#9903, home graph), **Castit** (#9904, digital signage shelf), **winbox-mcp** (#9905, Windows sandbox), **PrintCursive** (#9906, education), **CitedPulse** (#9907, SEO and GEO diagnostics), **NodeWright** (#9908, registry-over-a-registry, held December 11), **uiverse-mcp** (#9909, UI components), **kontist-mcp** (#9910, German business banking); feed cards **ration-meal-and-macro-planning** (meal planning), **rchilli-mcp-hub-ae13ac** (recruitment), **statino-analytics-21d1c3** (web analytics).

## 🆕 December 15, 2026 - Night (0 Directory Additions, 0 Removed, 0 Feed Cards, 2 Guides)

Fired on the **03:00 MST** tick six hours after the **04:03Z** evening capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **47,753** `<loc>` rows under `/servers/` (shards **47,476**, priority **262**, remote **15**), with every per-map distinct count unchanged and the locale- and fragment-normalised key set at **32,507 on both bases**: **0 additions, 0 removals**, and **0** `lastmod` rows at or after the **04:03Z** cutoff (newest **2026-12-15T01:10:30Z**). The feed answered **200** at **156,668 bytes** with **37** anchors over **37** distinct slugs and **30** stamps, none above the cutoff; the queue ran **#9862-#9885**, **23** filings (**#9863** returns **404**). Two keyless servers were driven to guides:

- [Critical Minerals MCP - Export Controls by Mineral](/hermes/mcp/servers/external/critical-minerals-mcp/) - **eight tools over 13 mineral export restrictions, supply shares and dated policy events, six of them keyless, each record citing its source.** Measured: **7** minerals at `as_of` **2026-12-14**; **13** records (**9** export-licence, **2** import-restriction, **1** export-ban, **1** other; **11** CN, **1** EU, **1** US); the rare-earths record `cn-medium-heavy-rare-earths-2025-57` suspended with Announcement No. 58 of 2026 continuing the suspension to **10 January 2027**; two Pro tools answered **401** `invalid_token`.
- [FAIR-EO MCP - Earth Observation Benchmarks](/hermes/mcp/servers/external/fair-eo-mcp/) - **nine keyless tools over 278 Earth-observation datasets, 150 models, 1,240 experiments and static test-split leaderboards.** Measured: **278** datasets, **150** models, **1,240** experiments (generated **2026-12-15T09:00:33.726Z**); `search_datasets` on `flood` at **16** datasets; `pastis_hd` at **4,226** training samples, **20** classes and **10** bands; `benchmark_leaderboard` on `pastis_hd` with SegFormer **0.2235** IOU mean first of **10** models.

Held with the shelf named: **Quanhu Drinkware** (#9862, single-vendor factory catalogue), **Tokenify** (#9864, media generation), **ApexFetch Google Ads Transparency & LinkedIn Ad Library** (#9865, Apify actor), **Clarvu** (#9867, marketing automation), **Siftctx** (#9868, local context compression), **Vynqlo** (#9869, gift cards and subscription resale), **Universal Netlist** (#9870, EDA and PCB), **Plaintext** (#9871, local password manager), **Apify B2B Lead and RAG suite** (#9872, Apify), **Pubfly** (#9873, app-store releases), **ApexFetch Agent Tools** (#9874, Apify), **Marka** (#9875, second-hand marketplace), **SeedVR2** (#9876, media generation), **FindWorkEmails** (#9877, email finder), **DepthCarve** (#9878, CNC and laser depth maps), **computer-use-mini** (#9879, browser automation), **TikTok LIVE MCP** (#9880, social data behind an API key), **PickTime** (#9881, appointment scheduling), **Praxloop** (#9882, developer workflow), **Gurify** (#9883, job search), **PWBULL Machinery Catalog** (#9885, single-vendor machinery catalogue).

## 🆕 December 14, 2026 - Evening (1,200 Directory Additions, 4 Removed, 2 Feed Cards, 5 Guides)

Fired on the **21:00 MST** tick ten hours after the **18:01Z** capture. The index names **21** maps and **19** are server-bearing; all answered **200** for **47,753** `<loc>` rows under `/servers/` (shards **47,476**, priority **262**, remote **15**). The locale- and fragment-normalised key set read **32,507** against **31,311**: **1,200 additions and 4 removals**. The whole rise is a shard fill - shard **16** went from **1,310** to **2,000** keys and a new shard **17** arrived with **506** keys; **716** of the additions are `usefulapi-io-*` aggregator pages and **15** are `apify-com-*` actors. `lastmod` stamped **1,878** rows after the cutoff over **1,531** slugs, **1,199** of them additions; the four removals are zillow slugs. The feed answered **200** at **156,628 bytes** with **33** anchors and **30** stamps, **2** cards above the cutoff; the queue ran **#9814-#9861**, **46** filings (**#9814** and **#9834** return **404**). Five keyless servers were driven to guides:

- [Sears William MCP - US Healthcare Cost Lookups](/hermes/mcp/servers/external/searswilliam-mcp/) - **thirteen keyless tools for US drug prices, Medicare costs, state coverage rules, 4,449 hospitals and price files.** Measured: metformin at **$0.01** per 500 mg tablet NADAC (**$5.31** for 30 at Cost Plus Drugs), MS-DRG **470** knee replacement at a **$14,453.05** base payment plus the **$1,736** deductible, Texas Medicaid expansion *Not Adopted* with a **C** balance-billing rating, Cleveland Clinic at **4 of 5** stars and a **194**-minute ER time against **162** national, and a **$73,325** list price against **$19,467** Medicare-paid (**3.8x**) on **136** stays.
- [Senior Legit MCP - Medicare Care Provider Records](/hermes/mcp/servers/external/seniorlegit-mcp/) - **nine keyless read-only tools over 14,671 CMS Medicare care providers, harm citations, fines, staffing and chain ownership.** Measured: **14,671** nursing homes, **8,149** with a harm-or-worse citation and **$440,026,083** in three-year fines (Illinois at **86.6%** and **$70,110,528**); CCN **035062** Desert Haven Care Center at **1** star, **3** harm citations and **$67,818** in fines; ZIP **85016** at **11** providers; DOI **10.5281/zenodo.24617749**, **3,828** R2 shards and **5,709,877** rows.
- [ParcelSlash MCP - County Property Tax Benchmarks](/hermes/mcp/servers/external/parcelslash-mcp/) - **nine keyless tools over 3,222 county property-tax benchmarks, 25 protest deadlines and statutory homestead cap math.** Measured: Harris County (TX) at rate **0.023**, **1,482,000** parcels and **46%** over-assessed; a **$20,000** excess on a **$460,000** proposed value under the Texas 10% cap worth **$440** a year; a **35%** contingency firm at **$385** against **$79** Core; **3,112** R2 shards and **4,098,556** rows.
- [Calculator MCP - US Tax, Paycheck and Loan Calculators](/hermes/mcp/servers/external/calculator-mcp/) - **ten keyless US calculators for sales tax, paychecks, debt yield, roofing and boat shipping, each returning its source.** Measured: **8%** debt yield on **$120,000** NOI and a **$1,500,000** loan; Franklin County Ohio at **8%** (**5.75%** state + **2.25%** local) on **$100**; a **$6,000** monthly Maryland gross returning **$4,506.73** net a month; a **40x30** ft roof at **6/12** giving **13.4164** squares and **45** bundles.
- [Label Clerk MCP - FDA Food Ingredient Inventories](/hermes/mcp/servers/external/label-clerk-mcp/) - **five keyless tools over 18 FDA food ingredient and packaging inventories with 16,155 records and source links.** Measured: **18** datasets and **16,155** records (FoodSubstances **3,970**, IndirectAdditives **3,646**, GRASNotices **1,375**); a `lactase` search returning **13** matches led by CAS **977090-10-0**; a **30** calls a day per IP trial.

Held with the shelf named: **akool** (feed card, media-generation shelf), **LexGit** (#9825, legal shelf covered by Legalize MCP), **CORDON** (#9847, prompt-injection shelf carried by glc PromptGuard and Poison Armor), **Baltic Firms** (#9852, company-registry shelf; discovery-open, `tools/call` needs a free key), **AskCrawl** (#9861, AI-visibility shelf), the **716** `usefulapi-io-*` pages and **15** `apify-com-*` actors (standing aggregator and actor rulings), and the class-held wave arrivals (property, housing, design, media, developer utilities).

## 🆕 December 14, 2026 - Midday Supplement (0 Directory Additions, 0 Removed, 1 Feed Arrival Held, 1 Guide)

Fired on the **11:00 MST** tick one hour after the 10:00 midday sweep. All **18** server-bearing maps answered **200** for **46,498** raw `<loc>`, the per-map counts identical to the 10:03 MST capture, and the locale- and fragment-normalised `/servers/` key set held at **31,310 on both bases**: 0 additions, 0 removals, and no `lastmod` row at or after the **17:04Z** cutoff (newest **2026-12-14T11:31:27Z**). The feed answered **200** at **156,406 bytes** with **33** anchors over **33** distinct slugs and **30** stamps, one card in (**lena**, 17:13Z) and one out (**hotato**). The queue ran **#9810** to **#9813** with four filings: three servers and one client.

- [Bashō MCP - Canadian Tenders, Permits and Lobbying](/hermes/mcp/servers/external/basho-intel-mcp/) - **nine read-only tools over Canadian permits, council pre-RFP signals, municipal contract awards, open tenders on CanadaBuys and SEAO, lobbying, tribunal rulings and a contractor compliance check.** Measured: `initialize` **200** keyless as **basho-intel-mcp 1.1.0** on **2025-03-26**, `tools/list` **200** with **9** tools all `readOnlyHint: true`; every `tools/call` returned **402** with an x402 v2 `payment-required` header (USDC on Base) asking **50,000** base units (**$0.05**) for `search_tenders`, **100,000** (**$0.10**) for `search_permits`, **250,000** (**$0.25**) for `lookup_entity` and **1,000,000** (**$1.00**) for `check_compliance`, matching the stated prices; the API root reports **152,260** records across nine datasets (**84,923** lobbying mandates, **54,744** RBQ licences, **4,819** contracts, **1,595** tenders, **541** council signals, **147** permits, **32** rulings); official registry `io.github.nicolaszindy/basho-intel` **1.1.0**.

Held with the shelf named: **Lena** (feed arrival, ads-operations shelf, the Meta ad-account surface carried by Ryze Meta Ads MCP), **Battle Training** (#9811, gaming), **jsonloupe** (#9812, local data-file shelf carried by PipeTable), **Apollo** (#9813, filed as an MCP client, not a server).

## 🆕 December 14, 2026 - Midday (427 Directory Additions, 0 Removed, 3 Guides)

Fired on the **10:00 MST** tick seven hours after the **10:05Z** night capture. The index names **twenty** maps; **18** are server-bearing and all answered **200** for **46,483** `<loc>` rows under `/servers/` (sixteen shards **46,224** plus priority **259**; the remote map carries **15** rows outside `/servers/`). The locale- and fragment-normalised union read **31,310** keys against the **30,883** baseline: **427 additions and 0 removals**. The wave is mostly one vendor's page fleet and owner/repo pages rather than products: **137** `usefulapi-io-*` per-application pages from the UsefulAPI aggregator (standing aggregator ruling), **91** owner/repo paths, **33** documentation routes, **11** Apify actors, **9** GitHub tree paths, **145** other single-segment pages, and only **91** with a business-function token. None of the 427 is stamped; `lastmod` stamped **42,738** of **46,224** shard rows with **40** at or after the cutoff, collapsing to **27** distinct slugs that are all already held, the newest **2026-12-14T11:31:27Z**. The feed answered **200** at **156,708 bytes** with **40** anchors over **33** distinct slugs and **30** stamps, four cards above the cutoff (`llm-prices` 16:36Z, `dynatrace-managed-mcp-171c19` 13:04Z, `optiway-delivery-route-optimization` 10:14Z, `zenith-code` 10:07Z), all held. The queue ran **#9760** to **#9809**, **50** filings; the night pass left no queue record, so this pass reads from #9760. Listings re-measured: both CorpusIQ slugs in the mcpservers.org canonical union, mcp.so `/servers/corpusiq-docs` **200** at **856,031 bytes**, Glama connector **200** at **550,234 bytes**, Smithery search **500**, Anthropic watcher exit **0** over **1,303** pages not listed.

- [CompBond MCP - Workers' Comp and Surety Bond Data](/hermes/mcp/servers/external/compbond-mcp/) - **seven keyless read-only tools over 70 workers' comp class codes, 50-state bond limits, exact-cent settlement caps and BLS injury and wage data.** Measured: `initialize` **200** as **com.compbond/us-wc-surety 1.0.0** on **2025-06-18**, `tools/list` **200** with **7** tools; `lookup_class_code` on `roofing` in `TX` returned **5551** at a **9.8 to 34.5** range, midpoint **22.15**, a **0.79** state multiplier and an estimated **17.5** per 100 payroll; `lookup_state_wc` on Texas returned NCCI / TDI, the #1 non-subscriber rule, **Form DWC-005** at five or more staff and a **$700 to $1,150** ghost policy; `lookup_state_bond` on California returned the **$25,000** contractor bond, **$50,000** dealer bond, **$15,000** notary bond and the **$20** notarial fee from **January 1, 2027**; `lookup_state_settlement` on New York returned a **$1,281.50** weekly cap, **312** arm weeks and a **$399,828** arm maximum; `lookup_bls_injury_rate` on roofing returned TRC **3.1** for 2025; `lookup_bls_wage_adequacy` on California returned **$1,875** and **94.1%**; `list_open_datasets` returned **11** CC BY 4.0 datasets. Five limits recorded, led by the rate being a public benchmark range rather than a filed loss cost.
- [LeaseProof MCP - IFRS 16, ASC 842 and FRS 102 Leases](/hermes/mcp/servers/external/leaseproof-mcp/) - **five lease accounting tools, two of them keyless, returning classification, an amortisation schedule reconciled to the cent and balanced journal entries.** Measured: `initialize` **200** as **leaseproof 0.1.0** on **2025-06-18**, `tools/list` **200** with **5** tools (registry record **dev.pages.leaseproof/mcp 1.0.0** published **2026-12-13T01:31:55Z**); `lease_classify` on ASC 842 returned `operating` with the term at **71.4%** of economic life and the present value at **83.3%** of fair value, IFRS 16 at 6 months returned the short-term exemption, FRS 102 at **3,000** IT equipment returned the low-value exemption; `lease_calculate` on IFRS 16 at **60** monthly payments of **2,500**, **6%** and **3%** escalation returned a **137,508.55** liability, **138,708.55** ROU, **21,765.53** interest, **61** balanced journals and **4 of 4** checks passed. Three tools answered an account-and-credits requirement (**3**, **3** and **5** credits) and the endpoint's **0.1.0** trails the registry's **1.0.0**.
- [Zemanium MCP - Geothermal Depth, Casing and Cost Data](/hermes/mcp/servers/external/zemanium-mcp/) - **eleven keyless read-only tools over measured heat-flow sites, casing thermal stress, Nevada plant output and 25 simulated LCOE cases, each result labelled measured, model or simulated.** Measured: `initialize` **200** as **zemanium 1.1.0** on **2025-03-26**, `tools/list` **200** with **11** tools; `get_depth_to_temperature` at **39.5, -119.5** returned median depths of **3.01 km** to 150 °C and **8.73 km** to 400 °C from **161** measured heat-flow sites; `get_superhot_rock_sites` led with a **250 mW/m²** site at **84.5%** chance and **$133.87** per kW-heat; `calculate_casing_thermal_stress` returned **950 MPa** at peak against **424 MPa** minimum yield and a simulated failure chance of **1**; `get_geothermal_cost_cases` returned **25** cases from **$48.05** to **$374.75** per MWh; `get_nevada_plant_output` returned **5,031,338 MWh** for 2025; `get_project_red_record` returned two reported months at **242 °F** and **316 °F**; `get_superhot_wells_record` returned **21** wells. Four tools listed and not driven; a **250 °C** filter returned zero cases because the 25 sit at 200 and 240.

Held with the shelf named: **TellTheAI** (#9764, local business directory shelf carried by Quilco Marketplace and Kirah Local Services), **Shoulu** (#9807, SEO diagnostics shelf), **Tensorust Restricted Parties** (#9801, KYB and sanctions shelf), **AdBanana** (#9803, ads), **Alta** (#9793, OAuth sales CRM), the ead pair (#9788, #9792, e-signature), ClawCall (#9762, telephony), Picorn, One Dollar Logo Maker and WryPix peers (design and media), AutoShort, StoryShort, ZapCap, Agent Reels, FacefxLive, GeoBroll, WryPix and Dot (media), BeatAPI (media generation), meettako (social scheduling), Open Sunsama and Dommy (personal planners), Skybox Mail and OmniMail (inbox clients), Vodka GTA (gaming), Matimo, deskhatch, Paritrix, PQBlocks, live-voice-control-mcp, FullStacked Cloud and truthlens-openaudit (developer tooling), STAS and Outliyr (health and fitness), Kituno, Work4Bots and Novair (workspace, bot relay, agency), Tradeeon (trading), Apify Scrapers and Package and MCP Install Check (Apify actors), Omkar Cloud (scrapers) and On Munseo (regional documents).

## 🆕 December 14, 2026 - Night (5 Directory Additions, 0 Removed, 5 Guides)

Fired on the **03:00 MST** tick against the baseline written at **11:00 MST** the previous morning (**30,878** keys). The index names **twenty** maps; **16** are numbered server-bearing shards, which with `priority-servers.xml` and `remote-mcp-servers.xml` answered **200** for **45,967** `<loc>` rows under `/servers/` (shards **45,698**, priority **254**, remote **15**), resolving to **30,849** distinct shard keys. The locale- and fragment-normalised union read **30,883** keys against **30,878**: **5 additions and 0 removals**, and each of the five carries a `lastmod` at or after the cutoff, which is the signature of a creation rather than a re-slug. `lastmod` stamped **20,514 of 45,698** shard rows with **586** at or after the cutoff, collapsing to **435** distinct slugs of which exactly the five additions are new. The five are the cards the December 13 passes flagged and held - `cpapass-uniform-cpa-exam-mcp`, `miloprep-exam-reference-mcp`, `netts-mcp`, `the-next-race-mcp` and `finatic-portfolio-mcp` - and this pass is the first to drive all five and ship a guide for each. The feed answered **200** at **156,991 bytes** with **37** anchors over **37** distinct slugs and **30** stamped, the newest stamp **12/14/2026 09:50 AM**.

- [CPAPass MCP - The Uniform CPA Exam as a Reference an Agent Can Query](/hermes/mcp/servers/external/cpapass-uniform-cpa-exam-mcp/) - **a keyless CPA Exam reference on the 2027 Blueprints: section weights, testing windows, 50-state rules and original practice MCQs with cited answers.** Measured: `initialize` **200** stateless as **cpapass-cpa-exam-mcp 1.0.0** on **2025-03-26**, `tools/list` **200** with **4** read tools; `get_cpa_blueprint_2027` on `FAR` returned *50% MCQ / 50% TBS* with the **2026 Q1-Q3** cumulative pass rate **43.54%** and the plain scoring rule *75 passing on a 0-99 IRT scaled score*; `get_cpa_testing_windows_2027` returned the **July 1-11, 2027** platform-transition blackout and a **45-day** NASBA booking lead; `get_state_cpa_requirements` on `Texas` returned the **Texas State Board of Public Accountancy**; `get_sample_cpa_question` on `FAR` returned a revenue-recognition item answered **A (December 28)** and cited to **FASB Topic 606**. Four limits recorded, led by a five-sample-per-section free surface and 2027-scoped tools.
- [MiloPrep Exam Reference MCP - Eight Professional Exams in One Read Tool Set](/hermes/mcp/servers/external/miloprep-exam-reference-mcp/) - **blueprints, 562 verified FAQs, sample MCQs with choice-level rationales and program comparisons across CPA, CFA, FRM, CMA, CIA, CAIA, EA and CFP.** Measured: `initialize` **200** stateless as **miloprep 1.0.0**, `tools/list` **200** with **4** tools; `get_exam_blueprint` on `cpa` returned **6** parts (**AUD/FAR/REG/BAR/ISC/TCP**) at **1,440** sitting minutes with **12,000+ MCQs** and **900+ simulations**; `get_sample_practice_question` returned an equity item answered **C** (Cash $10,000,000; Common Stock $2,000,000; APIC $8,000,000) under **ASC 505-10-45**; `lookup_exam_faq` reported `corpus_size 562`; `compare_exam_programs` set CPA **6** parts/**1,440** min against CFA **3** levels/**798** min. Four limits recorded, led by the curated 562-item FAQ corpus.
- [NETTS MCP - TRON Energy, USDT Transfer Costs and Address Compliance](/hermes/mcp/servers/external/netts-mcp/) - **the fee and risk layer under a TRON wallet: live Energy prices, USDT transfer estimates in TRX, network staking parameters and blacklist checks across 185 tools.** Measured: `initialize` **200** stateless as **netts-docs 6.6.0** on **2025-06-18**, `tools/list` **200** with **185** tools; `get_prices` returned `trx_usd 0.2777` with Energy at **24 sun**, a **65,000**-energy USDT transfer at **1.56 TRX**, `lowest_rate_sun_today 19` and `saving_vs_burn_percent 76`; `get_network_parameters` returned **64,285** vs **130,285** energy to an address with and without USDT and the **6,638**/**13,453** TRX stake for one transfer a day; `get_energy_price_history` over **30** days returned `current 24 / average 24.2 / low 19 / high 33`; `check_usdt_blacklist` returned `blacklisted false` against **8,634** frozen addresses. Four limits recorded, led by TRON-only coverage.
- [Finatic Portfolio MCP - Read-Only Brokerage Data Over OAuth](/hermes/mcp/servers/external/finatic-portfolio-mcp/) - **an AI that reads real brokerage balances, positions, orders and transactions, one OAuth consent per account, and proposes changes a user approves in the dashboard.** Measured: `initialize` **200** with a session as **FinaticMCP 1.0.0** on **2025-11-25**, `tools/list` **200** with **11** tools; `list_brokers` returned `total 108` venues (first page **27** exchange / **23** broker, **35** `api_key` and **10** `oauth`, **27** `alpha` / **13** `ga` / **10** `beta`); `list_docs` returned **2** documentation URLs; `get_company` and `list_accounts` answered **401 `invalid_token`** without a linked user, which is the per-consent contract. Four limits recorded, led by account data needing a linked user and per-account OAuth.
- [The Next Race MCP - Endurance Training Plans Wired to Your Watch](/hermes/mcp/servers/external/the-next-race-mcp/) - **a write-capable, OAuth-gated server that builds training plans, schedules structured workouts to Garmin/Suunto/Wahoo/Hammerhead and reads activities and recovery.** Measured: `initialize` **401** with *Missing Authorization header* and no `WWW-Authenticate`, on **Vercel**; RFC 9728 `/.well-known/oauth-protected-resource` **200** (`resource .../mcp`, `scopes_supported ["mcp"]`, `bearer_methods_supported ["header"]`) and RFC 8414 `/.well-known/oauth-authorization-server` **200** (`authorization_code` + `refresh_token`, PKCE **S256**, `token_endpoint_auth_methods_supported ["none"]`), while `/.well-known/oauth-protected-resource/mcp` **404**. Tool surface recorded unmeasured (no keyless `initialize`), catalogued at the discovery layer.

Nothing was held: all five arrivals answered either a full `tools/list` (CPAPass, MiloPrep, NETTS, Finatic) or a complete OAuth discovery in place of a tool surface (The Next Race), so each produced a guide rather than a queue filing.

## 🆕 December 13, 2026 - Evening (0 Material Directory Additions, 7 Feed Cards, 2 Guides)

Fired on the **21:00 MST** tick, eleven hours after the **17:00Z** midday capture. The index names **twenty** maps; **18** are server-bearing and all answered **200** for **45,967** `<loc>` rows under `/servers/` (shards **45,698**, priority **254**, remote **15**) against **45,721** on the midday capture. Every shard held its distinct count between **1,986** and **2,000** (shard 16 at **883**, priority at **34** distinct from **254** rows, remote at **1** from **15**), so the **+246** raw rise is locale forms rather than products: the union read **30,878** keys against **30,872**, **6 additions and 0 removals**, none of the six stamped. The **237** slugs stamped at or after the cutoff were all held already, which makes the window a restamp. The six additions were dispositions, not arrivals: `clockwise` (held December 11 and December 6), `finatic-portfolio-mcp` (held December 12 and again on the December 13 night pass), the pair `cpapass-uniform-cpa-exam-mcp` and `miloprep-exam-reference-mcp` (the exam-reference cards held at midday), and `netts-mcp` and `the-next-race-mcp` (no detail page, recorded unattributed). The feed answered **200** at **154,268 bytes** with **37** anchors over **37** slugs and **7** cards above the cutoff. The queue ran **#9724** to **#9759**, **36** filings. Listing surfaces re-measured: both CorpusIQ slugs in the mcpservers.org union, mcp.so `/servers/corpusiq-docs` **200** at **856,993 bytes**, Glama connector **200** at **549,548 bytes**.

- [Brandexa MCP - Brand Data, Ownership and Benchmarks](/hermes/mcp/servers/external/brandexa-mcp/) - **a brand registry an agent can join to a ticker and a CIK, with ownership, peer sets and a field benchmark.** Measured: `initialize` **200** keyless and stateless as **brandexa-public 1.5.3** on `/mcp` (the card's root answers a **404** `text/plain` with a **9 byte** body), `tools/list` **200** with **12** read tools over **26,313** brands (`catalog-26313`); `resolve_brands` matched `nike.com` on domain to `brand_id 2010aac6`; `get_brands_by_ticker` resolved `NKE` to **XNYS** with `issuer_id sec-cik:320187` and `observed_at 2026-12-11T09:55:09.792Z`; `get_competitors` returned a **5**-brand peer set (Deckers Outdoor, Crocs, Brooks Running, Jordan Brand, HOKA); `get_brand_benchmark` returned `benchmark-v2` on **subcategory: Athletic shoes** with **5 of 5** peers and field observations (logo on **1 of 5** peers, colours on **0 of 5**); `get_brand_logo` returned a **192x192** PNG with `rights.status: permitted_use` and `fallback: true`. Five limits recorded, led by an empty owner list on `get_brand_family` for NIKE and a `BRAND_NOT_FOUND` on a domain the catalog does not publish.
- [Comps MCP - What Items Actually Sold For on Vinted](/hermes/mcp/servers/external/swanum-comps-mcp/) - **confirmed sale counts and price ranges by country, with the median locked behind a paid unlock.** Measured: `initialize` **200** keyless as **swanum-comps 1.1.0**, `tools/list` **200** with **2** tools and `additionalProperties: false`; `vinted_sold_prices` returned Levi's 501 in the UK at **1,027** sales and **£2 to £42**, Adidas Samba at **1,383** in the UK and **487** in Germany at **€4 to €100**, Zara Golden Decade 80ml in Spain at **5** sales and **€24 to €30**; `vinted_compare_countries` returned **UK 922, FR 833, PL 733, ES 546, IT 316, DE 300, NL 233, US 0** for one query; `condition: new` with `days: 30` returned **135** sales at **£17 to £105**, and a **400**-day request came back as **365**. The median, the percentiles and the time to sell return `null` with `locked: true` behind a **$2.99/day** unlock, and a zero in the US is a collection gap rather than an empty market.

Driven and held with the reason named: **Ultrathink Labs Edge** (**#9758**, **41** keyless tools; `eu_ted_tenders` returned **5** live EU tenders and `france_bodacc_events` **3** BODACC notices, `tariff_hts_lookup` returned a typed *USITC tariff data unavailable* failure, held because each shelf is already carried), **Jsonry** (**#9726**, **6** keyless tools ranking **36,000** servers, directory shelf), **InstantCore Store** (**#9751**, **7** tools with **4** public, held on the resale of third-party subscription licences), **ASO.dev** (**#9748**, **401** with a protected-resource document, ASO shelf), **Actimate** (**#9754**, **401** with protected-resource metadata, no account to drive), **HeyMetra** (**#9734**, **405** on both `/mcp` and `/mcp/`, unmeasured, multi-account aggregator kept off the catalog), and the queue remainder with its shelf named: **Hourlore** and **ViNano** (media generation), **MotionSwap** and **TextHuman** (text and video prompts), **Galatrix** (3D), **Drukflink** (print ordering), **Custolog** (regional legal), **ColorID** (reference data), **Calibrate Circadian** (calculator), **ObsCrawl** (crawler), **OfficePilot** (office automation), **MoveKit** (fitness), **Daren** (self-hosted affiliate app), **AU Compliance**, **Gate MCP** and **ShipReady Metrics** (compliance, crawler readability and security scanning), the MeltFlex trio and **UseFlowAPI**.

## 🆕 December 13, 2026 - Midday (0 Material Directory Additions, 2 Feed Cards, 1 Guide)

Fired on the **10:00 MST** tick seven hours after the **10:00Z** capture. The index names **twenty** maps; **18** are server-bearing and all answered **200** for **45,721** `<loc>` rows under `/servers/` (shards **45,459**, priority **247**, remote **15**). The locale- and fragment-normalised union read **30,871** keys against **30,870** on the baseline - a net **+1** - and the set diff's **19 additions / 18 removals** pair up as URL-form swaps of the same products (`ai-wes/symphony-of-one-mcp` to `symphony-of-one-mcp`, `co-dna/codna` to `codna`, and sixteen more), leaving `www-acquisity-ai` as the one canonical arrival, recorded unattributed because its detail route serves the generic shell. `lastmod` carried **42,204** rows with **23** at or after the cutoff across **15** distinct slugs, every one already held, so the window's activity was restamping. The feed answered **200** at **155,073** bytes with **36** anchors over **36** slugs and two cards above the cutoff. The queue ran **#9688** to **#9723**, **36** filings. Listing surfaces re-measured: both CorpusIQ slugs in the mcpservers.org canonical union, mcp.so `/servers/corpusiq-docs` **200** at **856,884 bytes**, Glama connector `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **549,366 bytes** titled *CorpusIQ - MCP Connector*, Smithery **500** recorded unmeasured, Anthropic watcher exit **0** over **1,302** pages, not listed.

- [Alsaba Cloud MCP - Saudi Tender Math, Capped by Law](/hermes/mcp/servers/external/alsaba-cloud-mcp/) - **four keyless calculators for Saudi construction contracts where the useful output is the statutory ceiling rather than the multiplication.** Measured: `initialize` **200** with no session header as **alsaba-cloud 1.0.0**, `tools/list` **200** with **4** tools and `additionalProperties: false` on every schema; a **SAR 1,000,000** contract over **180** days, 30 days late, returned daily average **5,555.56**, uncapped **166,666.67** against a **20%** cap of **SAR 200,000**, `final_payable_penalty_sar` **166,666.67** and `cap_applied: false`; the same contract 200 days late returned **1,111,111.11** uncapped and **200,000** payable with `cap_applied: true`; a **supply** contract returned a **6%** cap of **SAR 60,000**; an IPC on **500,000** gross against **200,000** certified returned **300,000** current, **30,000** advance recovery, **30,000** retention, **240,000** net, **36,000** VAT and **276,000** payable; a **10 x 5 x 0.2 m** slab returned **10.5 m3** with waste and **1.1 tonnes** of indicative rebar at **110 kg/m3**. Five limits recorded, led by the default daily rate being the contract's daily average rather than a contractual percentage.

Driven and held with the reason named: **Nulio** (**#9710**, **401** with a protected-resource document, 1C database reading held on the shelf carried by the catalogued 1C surface), **Kronveno** (**#9717**, **27** tools readable keylessly but `tools/call` **401**, held on the AI-visibility shelf that already carries nine scanners), **Shopfront Public** (**#9715**, **8** keyless tools with `search_shops` returning five live vintage shops and `get_pricing` returning the **$30/$60/$120** plan ladder, held on scope because the consumer discovery surface is not the seller workspace, which is OAuth-gated), **lattice** (the feed card, data fabric on the semantic-layer shelf carried by Dataddo), **cpapass-uniform-cpa-exam** (exam reference on the shelf of the `miloprep-exam-reference` card), and the queue remainder with its shelf named: **Psikan** (regional legal), **Canary** (local IBKR desk needing a live account), **humanizer-omni** (writing), **agent-kakao** (local desktop automation), **Vapor Browser** (macOS local profiles), **OPENVINE** (free-API directory), **ScrapeBeaver** (SERP behind a key), **M: Dates and Friends IRL** and **M for Business** (dating and event platform).

## 🆕 December 13, 2026 - Night (0 Directory Additions, 1 Removal, 5 Feed Cards Driven, 3 Guides)

Fired on the **03:00 MST** tick six hours after the **04:04Z** capture. The index names **twenty** maps; **18** are server-bearing (sixteen numbered shards, priority, remote) and all answered **200** for **45,630** `<loc>` rows under `/servers/` (shards **45,382**, priority **248**). The locale- and fragment-normalised union read **30,876** keys against **30,878** at the capture, which is **0 additions and 1 removal** once fragment forms are normalised on both sides - `clockwise`, held on December 11 on a published endpoint with no resolvable address, is absent from every map. `lastmod` carried **42,161** rows and **not one** at or after the **04:00Z** cutoff, so the set diff carried the pass. The wider growth from the last *night* capture's **28,776** keys to tonight's **30,876** is fully attributed to the two passes in between: the December 12 **midday** pass recorded **765** directory additions and the December 12 **evening** pass **1,338**, and **765 + 1,338 = 2,103** reconciles with the **+2,100** measured here. The feed answered **200** at **155,005** bytes with **36** anchors over **36** distinct slugs and **30** stamps, one card inside the window. The queue ran **#9615** to **#9687** with **73** filings and forty bodies read.

- [BillBack MCP - A Medical Bill Checked Before It Is Paid](/hermes/mcp/servers/external/billback-mcp/) - **four keyless tools that read a US medical bill and an EOB for duplicates, balance billing, denials and financial-aid eligibility, then return the letter with its deadline.** Measured: `initialize` **200** in **695 ms** as **billback 1.0.0**; a bill with `99284` printed twice returned `level: likely`, *"Charged 2 times: code 99284 on 10/02/2026"* and `money_found: 2840.0`; with matching provider names it returned *"asks for $350.00 more than your insurer says you owe - Bill: $600.00. Insurance statement (EOB): $250.00"*; a **CO-50** denial returned the appeal path with **180**-day and **60**-day windows; the income screen computed **176%** of the poverty line at **$58,000** for a household of **4** and quoted the **IRS 501(r)** **240**-day window; and `get_letter_template` on `hold_request` returned the full letter citing **26 CFR 1.501(r)-6**. Three defects recorded, including `is_itemized: true` not honoured on a single-line bill.
- [The NLS MCP - Spain's MLS With Sold-Price Benchmarks](/hermes/mcp/servers/external/the-nls-mcp/) - **twenty-three keyless tools over 4,500 live Spanish listings with sold-price benchmarks, notarial buyer mix, both purchase-tax regimes and a comparable-market valuation.** Measured: `list_areas` returned **388** areas with Marbella at **847** properties; `search_properties` read *"3 bed villa with sea views"* back as *villa · 3+ beds · with Sea views* and returned **9** listings led by **€1,395,000** at 4 bed and 195 m²; `get_market_intelligence` returned **€5,044/m²** on **3,954** sold observations at **+11.9%**, **358** eligible listings at a **€3,990,000** median asking price, **179** median days on market and **8,241** land-registry sales in **2026Q3** at **-4.8%**; `get_buying_costs` priced a **€450,000** resale at **8%** ITP (**€41,850**, **9.3%**) against **IVA 10% + AJD 1.2%** as new build in Andalucía (**€56,250**, **12.5%**); `estimate_mortgage` returned **€1,726** a month and a **29.6%** payment-to-income at **€70,000**. Two inventory counts and two trend figures are reported separately with their own sources.
- [Omona Datos MX MCP - 123 Official Mexican Sources](/hermes/mcp/servers/external/omona-datos-mx-mcp/) - **five keyless Spanish-language tools that resolve one Mexican company across 123 official files at once, each row carrying its licence, its cut-off date and its US equivalent.** Measured: `listar_fuentes` returned `total: 123` at `corte: 2026-12-12`, including the federal budget at **22,702** rows, ASF audits **1999-2025** at **65,366** rows and concessions at **8,583** rows under **CC-BY-4.0**; `empresa` on Grupo Bimbo consulted **60** sources and returned **13** DENUE registrations, **2** PROFECO complaints and **11** CNA resolutions with the warning that absence proves nothing; `buscar` on `tequila` returned `total_aprox: 953` and reached **sat-lista-69**; `describir_fuente` quoted the SAT's own licence sentence with the **Ley General de Transparencia** article. One defect recorded: `rfc` came back empty for a named filer in version **0.1.0**.

Driven and held with the reason named: `saas-price-watcher` (**#9617**, already published in the December 12 evening section and re-driven here, not re-catalogued), `origamipop-rent-roll-t-12-api` (keyless **200** as origamipop-rent-roll-t12 1.0.0 with **4** tools over commercial rent rolls and T-12 statements, held for lack of a document to drive), `incrediblefi-personal-loan-marketplace` (**8** keyless tools on the consumer-lending shelf), `miloprep-exam-reference` (the feed card, exam blueprint and FAQ reference, education shelf), `agent-prechecks-by-sipiteno-75dcff` (**359** tools, every one metered through x402 on Base), `reseeko` (**401** at `initialize`), `aeropartsbridge-com` and `affectionplus-com` (parts catalogue and a dating surface), the four-filing **SaveYourClicks** Google connector fleet (held against the direct GSC and GA4 surfaces), the twice-filed **Finatic** pair (docs-only developer endpoint beside a **401** portfolio endpoint), **SignalGrid** (hiring-signals envelope catalogued by Hiring Signals on Nov 27), and the out-of-scope queue remainder: **GoalPrior**, **Faxo**, **Slatemark**, **InvisibleBraces**, **Peeve**, **Wild Devs**, **Quantus Cloud**, **Sparkle by PlugBarn**, **koigrid** (**401** with OAuth discovery), **Clic'n Done PDF**, **Sophena**, **La Rând**, **Kshan**, **VibeAsk**, **Demofy**, **TraderForecasts**, **Sheriff Check**, **NotaMCP**, **ZATCA Kotlin**, **Stratos**, **ruleforge**, **battle-training-tools**, **GameKit**, **MakersMCP**, **Trenbase**, **StickyWall**, **/context**, **Burs-IA**, **agent-ready by Scelto**, **VidSnap**, **Suited Fours**, **Memory OS AI**, **Transita**, **Stadiq**, **VetoLoom**, **wpagent-mcp**, **specpack**, **webhook-toolkit**, **vibecheck-mcp**, **api-shadow**, **Diamond Exch**, **Fancy Odds**, **free-api-list**, **GlycoTrace**, **HVO**, **FindMyBedding**, **EVLease**, **NanoIP**, **BeamWeft** and the six-slug **Apify commercial data** fleet.

## 🆕 December 12, 2026 - Evening (1,338 Directory Additions, 0 Removed, 4 Feed Servers, 3 Guides)

Fired on the **21:00 MST** tick ten hours after the midday capture closed at **18:00Z**. Eighteen server-bearing documents answered **200** for **45,645** raw `<loc>` across sixteen numbered shards, priority **248** and remote **15**, and the locale- and fragment-normalised key set read **30,878 against 29,540**: **1,338 additions and zero removals**, and **1,000** of them are `usefulapi-io-*` per-application pages from one vendor, taking that fleet from **195** to **1,195**. The rest decomposes into **133** other single-segment pages, **84** owner and repository pages, **46** `in-your-chat` app pages, **30** domain-named vendor pages, **19** `www-` rooted forms, **16** documentation routes, **6** Apify actors and **4** GitHub tree paths, and only **72** of the whole wave carry a business-function token in the slug. `lastmod` stamped **42,161 of 45,645** rows (**92.4%**) with **1,883** at or after the cutoff and the newest at **2026-12-13T01:44:00Z**, the registration campaign stamping its own pages. The feed answered **200** at **154,959 bytes** with **36** anchors over **36** distinct slugs and **30** stamps, **5** cards above the cutoff including one `/agents/` card. The queue ran **#9639-#9672**, **34** filings. The structural change on the directory side is a sixteenth server shard; the standing UsefulAPI ruling applied again, now at a thousand pages rather than seventeen.

- [SaaS Price Watcher MCP - Dated Prices, Proven Changes](/hermes/mcp/servers/external/saas-price-watcher-mcp/) - **four keyless tools over dated list prices read from vendor pricing pages, with archive-backed change history and same-job cheaper alternatives priced on the same billing period.** Measured: `initialize` **200** as **saas-price-watcher 1.0.0** on **2025-06-18**; `get_price` on `Notion` returned Plus **$10** and Business **$20 per user/month billed yearly** read on **Dec 11, 2026** with its vendor URL, and the same record for the input `notion.so`; `get_price_history` on `Service Fusion` returned **12** changes with Starter **$245 to $259**, Plus **$382 to $399** and Pro **$627 to $649** stamped `Nov 9 - Dec 5, 2026`, each carrying a `source_before` Wayback capture dated **2026-11-09** that answers **200**; `find_cheaper_alternative` on `Salesforce` returned Less Annoying CRM **$15**, Close **$19** and Apptivo **$20** against the **$25** Starter Suite with the yearly saving per user on each line, and returned an honest empty list for `Notion` and `Mailchimp`; `recent_price_increases` at **10** returned ten rows across five products led by **beehiiv Lite** at **+20.4%**. Two defects recorded, led by beehiiv Lite appearing twice in one window with contradictory steps.
- [Reseeko MCP - A Payment Claim, Then a Verdict](/hermes/mcp/servers/external/reseeko-mcp/) - **four stdio tools from `@reseeko/mcp` 0.1.4 that check an agent's payment or refund claim against the provider and authorize nothing until one gate state reads verified.** Measured: the package refuses to start without a key; `initialize` **200** as **@reseeko/mcp 0.1.4**; `tools/list` returned **4** tools with full schemas, `verify_claim` taking a literal idempotency key with a reserved prefix and `expectations` carrying a currency and an integer minor amount; `verify_claim` with a placeholder key answered `isError: true` with **"Not confirmed. Do not report this action as done."** and a structured `auth` error at **401**. Two inconsistencies recorded: the verdict vocabulary differs between README and schema, and the claimed tested protocol against the measured one.
- [VetoLoom MCP - One Refund Tool, No Payment Key](/hermes/mcp/servers/external/vetoloom-mcp/) - **one stdio tool from `vetoloom` 0.1.2, MIT with no dependencies, that checks a refund against the order, the shop's limits, the shop's policy and the customer's own words before any money moves.** Measured: `uvx vetoloom` answered `initialize` **200** as **vetoloom 0.1.2**; `tools/list` returned one tool with a locked schema of `order_id`, `amount` as a string, `reason` and an optional verbatim `customer_message`; a call with a placeholder key returned `status: "not_done"` with **"No refund was made. Do not try another way. Tell the customer a person will look at it."** The four statuses, six payment providers and policy checks are vendor documentation recorded as such, with beta in test mode stated.

Held with the reason named: Agent Prechecks by Sipiteno (**336** x402-paid tools, agent-payment shelf needing a funded wallet), OrigamiPop Rent Roll and T-12 (rent-roll class already carried by `skywalk-appfolio-mcp`, `askrentai-mcp` and `tektolo-mcp`), BillBack (consumer-health shelf), Finatic Portfolio and AwardClaw (consumer-finance shelf beside the IncredibleFi arrival), Sellkit (regional marketplace-ads shelf), CLOB Radar, Sheriff Check and Suited Fours (trading shelf), LaunchShield and agent-ready by Scelto (website-audit and agent-readiness shelves), the developer and agent-memory group led by vibecheck-mcp, webhook-toolkit, specpack, api-shadow, Memory OS AI, `/context` and Burs-IA, the carried content classes wpagent-mcp, MakersMCP, Muart API and Clic'n Done PDF, Sophena on the voice shelf, Sightline Humanitarian on the research shelf, and the transport, regional and write-surface remainder of the queue.

## 🆕 December 12, 2026 - Midday (765 Directory Additions, 1 Removed, 1 Feed Arrival, 3 Guides)

Fired on the **11:00 MST** tick six and a half hours after the night capture closed. Ten flat passes ended at once: fifteen server-bearing shards answered **200** for **43,878** raw `<loc>`, priority **250** and remote **15**, and the locale- and fragment-normalised key set came back at **29,540 against 28,776** - **765 additions and 1 removal** (`saltcrate-com`, gone with no tombstone), the largest key-set expansion in this log, forty-nine above the **716** of December 8. The shape tells the story: **628** vendor-name pages, **57** `www-` rooted forms (3 npmjs package routes among them), **41** Apify actor pages, **15** documentation routes, **11** GitHub tree paths, **5** Microsoft Store listings, **4** `api-` routes and **4** `mcp-` hosts. A token test against the canonical split them honestly: **294** carry a vendor token the set already held and are new addresses for known products, while **471** carry no shared token and are vendor names the canonical had never seen. Only **76** of the 765 mention a business function in the slug. `lastmod` was no help - **19,179 of 43,878** rows carry a stamp (**43.7%**) and **41** rows sit at or after the cutoff, collapsing to **33** keys of which just **2** are new. The feed answered **200** at **155,132 bytes** with **37** anchors over **37** distinct slugs, **1** in (`incrediblefi-personal-loan-marketplace`) and **1** out (`hq`). The queue ran **#9615-#9638**, **24** filings, **8** with a published endpoint and four bodies read in full.

- [StockDatum MCP - SEC Filings, Free With an API Key](/hermes/mcp/servers/external/stockdatum-mcp/) - **eight SEC tools over 629,816 extracted filing rows: two keyless sample lanes and six data tools free with an email-verified API key (30 req/min burst, commercial use allowed).** Measured: `initialize` **200** in **201 ms** as **com.stockdatum/sec-filings 1.0.2**; `probe` **200** in **49 ms**; `sample` totals of Form 4 **206,455**, fails-to-deliver **348,853**, Form 144 **43,723**, 8-K/6-K **24,564**, 13F **6,119** and insider clusters **102**, with the newest 6-K from **Above Food Ingredients** filed **2026-12-11** at **17:47:12Z** and **23** event flags all zero, a director's Form 144 for **50,000** units at **USD 3,335,958.72**, an **AAPL** 13F line moving **1,144,695,425** to **1,162,996,939** shares, and a **WINDWARD BIO GROUP AG** cluster of **3** insiders at **USD 54,875,014**. The 6-K accession cross-checked at sec.gov, **200**. **Corrected 2027-01-02:** the December 2026 read billed the six data tools per call in USDC on Base through x402 (a `form4` call on `AAPL` returned **200** with `isError: true` and an **x402 v2** invoice for **0.02 USDC on eip155:8453**); the vendor switched x402 off on 2026-12-31, and the re-read returned **com.stockdatum/sec-filings 1.0.4** with the six data tools free on an email-verified API key.
- [Listingrail Feeds MCP - A Property Diff, Already Computed](/hermes/mcp/servers/external/listingrail-feeds-mcp/) - **seven tools over 24 property portals in 13 countries, four of them keyless, including a live 06:20 UTC diff that separates new, removed and repriced listings.** Measured: `initialize` **200** in **889 ms** as **listingrail-feeds 1.0.0**; `list_feed_sources` returned **24** portals across **13** countries with per-portal location syntax; `list_feed_samples` returned **12** samples of **25** rows over **23** columns; `get_change_feed_sample` returned rightmove Manchester at **500** seen, **43** new, **68** removed and **6** repriced, zoopla Manchester at **39** new, **10** removed and **1** repriced, with **Daneswood Avenue, Blackley M9** cutting from **220,000** to **215,000** on both portals the same morning and the first new listing answering **200** at **401,886 bytes**; `list_monitors` refused inside a **200** with `{"status": 401, "error": "Missing API key..."}`. Three defects recorded, led by removal counts computed against a **500** row cap with `search_complete: false`.
- [SaveYourClicks MCP - Google Ads, GA4 and Search Console, Free and Gated](/hermes/mcp/servers/external/saveyourclicks-google-mcp/) - **four hosted Google connectors on the same three surfaces CorpusIQ connects, free, with 155 tools across three services and 200 filings once Search Console ships twice, all behind OAuth 2.1 with dynamic client registration.** Measured: `initialize` **401** on all four endpoints with `resource_metadata` naming the document, `tools/list` **401** on all four, every protected-resource document **200**, and the authorization-server document **200** at the path-inserted form with `code_challenge_methods_supported: ["S256"]` plus a working `registration_endpoint`, while the host-root discovery paths answered **404**; counts **62 + 46 + 45 + 47 = 200** against the hub's **155**, which reconciles once the two Search Console endpoints are deduped (**43** tools shared). `check_ai_visibility` ships free in every connector: **20** buyer questions to ChatGPT with web search, mention rate, average position, citations, competitors named instead, **3-7** minutes a run and **7** day reuse. Three defects recorded, led by `scopes_supported` missing from every protected-resource document.

Held with the reason named: `toxidreamsnederland/sqlpulse-mcp` (**404** on its own directory page within the hour, the clearest artefact of the re-import wave), Horizun Power BI (a Windows-local Power BI Desktop build with no hosted endpoint), XSI Google Ads Transparency and the four operator-facing Apify actors on the actor-fleet shelf with the other **41**, Lead Scorer (**226** tools claimed behind OAuth 2.1 at `mcp.lead-scorer.com`, **401** with the protected-resource document **200**, account-bound CRM shelf), the day's OAuth-only quartet completed by GetLeads (`mcp:tools`, `offline_access`), InStockFetch (vendor error code **7003**) and Valuecase (Cloudflare, `templates:read/write`, `spaces:read/write`), koigrid (`#9635`, a deploy control plane with OAuth 2.1 and DCR, no keyless read to measure), NotaMCP (`#9633`, Brazilian notary documents, four public read tools, regional-document shelf), Sellkit (`#9628`, e-commerce account shelf), TraderForecasts (`#9616`, the first WordPress REST path on this queue), Diamond Exch and Fancy Odds (**#9637**, **#9638**, both `search_docs` plus `list_endpoints` and nothing else, the documentation-server class), `incrediblefi-personal-loan-marketplace` (consumer-finance shelf, the feed arrival), and the **5** Microsoft Store pages and **3** npmjs package routes recorded as shape rather than products.

## 🆕 December 12, 2026 - Night (0 Directory Additions, 3 New Pages Held, 1 Feed Arrival, 2 Guides)

Fired on the **03:00 MST** tick six hours after the evening capture closed at **04:01Z**. Fifteen server-bearing maps answered **200** for **42,960** raw `<loc>`, priority held **244** and remote **15**, and the locale- and fragment-normalised key set came back at **28,776 on both sides**: **0 additions and 0 removals**, unchanged from the evening pass. `lastmod` coverage fell sharply on this read - **18,412** of **42,960** shard rows carry a stamp, **42.8%** against the evening's **62.9%** - so the set diff carried the pass and the **3** stamped rows at or after the cutoff (**04:54Z**, **04:55Z** and **05:38Z**) are read as page edits, not as arrivals. The feed answered **200** at **154,843 bytes** with **37** anchors over **37** distinct slugs and **30** stamps, **1** card in (`blackstar-router` **05:25Z**) and **1** out (`kaption-whatsapp-mcp`). The queue ran **#9599** to **#9614** with **16** filings and eight bodies read.

- [Veto MCP - A Gate Before the Install](/hermes/mcp/servers/external/veto-mcp/) - **seven keyless supply-chain tools that judge a package before it is installed, reading KEV, EPSS, OpenSSF Scorecard, license tier and slopsquat state, with the manifest gate metered at a cent a call.** Measured: `initialize` **200** in **157 ms** as **veto 1.1.0**; `veto_check_package` on `lodash` returned `ALLOW (risk 5/100)` at **4.18.1**, the same version `registry.npmjs.org/lodash/latest` serves; `event-stream` at **3.3.6** returned `SUBSTITUTE (risk 45/100)` with `Scorecard=2.1/10` and `Safe pin: 4.0.0`; `reqeusts` in PyPI returned `WATCHLIST` with `risk_penalty=60`, `nearest_legit=requests` and `registry_http_404`; `CVE-2021-44228` returned `KEV=true, CVSS=10, EPSS=0.99999`; and both manifest tools answered **402** with an `x402Version: 1` body at `price_usd_cents: 1`. Three defects recorded, including Apache-2.0 classified as `WEAK_COPYLEFT`.
- [MF Gyan MCP - An Indian Fund, Priced by Its Own History](/hermes/mcp/servers/external/mfgyan-mcp/) - **three keyless tools over AMFI's daily NAVs that return the distribution a fund page withholds: rolling windows with both tails, the worst fall and its recovery, and every rename with the fund house's own document.** Measured: `get_fund` on **118989** returned NAV **232.817** at **10-12-2026**, ISIN **INF179K01XQ0**, **5.28%** one year and **18.56%** five-year CAGR, then **3,184** one-year start dates at a **16.58%** median with a **-3.68%** worst tenth and **86.6%** positive, **2,692** three-year starts at **22.79%**, **2,199** five-year starts at **18.34%** with a **9.84%** worst tenth, and a **39.5%** fall from **08-01-2018** to **23-03-2020** recovering in **35** weeks; `search_funds` on `hdfc mid cap` returned **8** rows separating Direct from Regular and Growth from IDCW; `list_renamed_funds` returned **44** rows. Cross-checked against `portal.amfiindia.com/spages/NAVAll.txt`, which carries the same two ISINs one publication day later.

Held with the reason named: `blackstar-router` (the feed card, a free KiCad PCB autorouter at `router.blackstar.inc/mcp`, four tools, hardware and EDA niche outside the operator catalog), `derrors/iphone-control` (a local Rust daemon driving physical iPhones over USB, device-automation shelf), `hjma29/proliant-mcp` (HPE iLO, Compute Ops Management and OneView over local `uvx` stdio, read-only with two opt-in actions, held because no HPE endpoint was available to measure against), `synter-media-ai/mcp-server` (**401** `AUTHENTICATION_REQUIRED` at `https://mcp.synterai.com` with a browser OAuth reconnect path, 43 ad platforms, the cross-platform ad-data shelf), `genesis-computing-ai/genesis` (keyless bootstrap **200** with **20** onboarding tools that all sit behind a Genesis sign-in or a six-digit email code, data-agents shelf), `kubova.com/mcp` (five tools listed keylessly, every `tools/call` answering **401**, container-load shelf), `withveto` peers on the API-key fleet (`gglapi` at 200 free credits, `sponspy` and `castpitch` from one vendor with x402 credit metering, `mfgyan`'s opposite number `pact0`), the Argentine e-signature pair `identik` on the account-bound shelf, `airgapped-rag-mcp` and `stlify` on local-only builds, `parent-recap` on consumer school data, `veto`'s sibling lanes unchanged, and `MF Gyan`'s "not SEBI-registered" disclosure recorded rather than softened.

## 🆕 December 11, 2026 - Evening (0 Directory Additions, 0 Removals, 17 Feed Arrivals, 4 Guides)

Fired on the **21:00 MST** tick ten hours after the midday supplement. All **17** server-bearing documents answered **200** for **43,230** raw `<loc>`, the same total the midday capture read, and the locale- and fragment-normalised key set came back at **28,776 on both sides**: 0 additions and 0 removals, with **27,052** of the **42,975** shard rows carrying a `lastmod` and **none** stamped at or after the **18:05Z** cutoff. The feed rotated **17** cards in and **17** out against the morning capture, the queue ran **#9569** to **#9598** with 30 filings and ten bodies read, and four servers were catalogued.

- [Meridian by Mountain Wave MCP - One Company, Seventeen Agencies](/hermes/mcp/servers/external/meridian-mountain-wave-mcp/) - **120 keyless tools over 574M public records that resolve onto one entity key, so SEC, USAspending, OFAC, USPTO, FDA and county data all answer for the same company.** Measured: `initialize` **200** as **meridian-by-mountain-wave 1.8.0**; the Apple dossier returned **84,793 bytes** in **245 ms** of tool time with **12** domains matched, **15** agency systems, **34** bridges and composite **88.83**, and its five-axis radar put compliance hygiene at **72.7** against a peer median of **93.4**; Booz Allen screened to **USD 87,588,559,422.52** across **126,914** awards and **39** agencies at HHI **3189**, with a second legal entity at HHI **10000**; **10,601** public companies ranked on XBRL revenue with Amazon at **USD 716.924B**; **84** OFAC matches on one name out of **12,329** corporate, vessel and aircraft records across **75** programmes; and Maricopa County returned at **4,689,558** people, **3.8%** unemployment and **USD 1,839** fair market rent. Three defects recorded, including two tools disagreeing on Apple's patent count and on its home state.
- [TextKit MCP - Counting What a Language Model Only Guesses](/hermes/mcp/servers/external/textkit-mcp/) - **26 keyless read-only text tools where every count is returned by code: exact tokens, six platform limits at once, hidden Unicode, em dashes, AI-heavy words and spam triggers.** Measured: `count_tokens` returned exactly **7** tokens at **4.71** characters per token; `count_text` returned X **98 of 280** with **182** left, SMS **98 of 160** with **62** left and LinkedIn **98 of 3000** for the same string; `token_budget` spread **15** o200k tokens across **11** models from a **1,050,000**-token window to **1,048,576**; `remove_em_dashes` changed **2** of **2**; `find_invisible_characters` caught **4** hidden code points including **U+202F**; `check_ai_words` flagged **5 of 16** words against the **315**-word Kobak et al. list at **312.5 per 1,000**; and `check_spam` counted **7** exclamation marks and **25%** capitals.
- [compare.ac MCP - Retail Prices That Carry the Day They Were Read](/hermes/mcp/servers/external/compare-ac-mcp/) - **13 keyless tools over US climate appliances where every price names its store and its check date, with room sizing and the tax-credit status attached.** Measured: a **350 sq ft** room sized to **8,000 BTU** across **164** units, led by a TCL unit at **USD 199.97** from Electronic Express stamped **2026-12-11**; a heat pump search returning **95** matches at **USD 599.99** and **USD 664.00**; the 25C credit refused honestly on an **USD 8,000** 2026 install, citing Public Law **119-21** and the **December 31, 2025** termination while pricing a **USD 500** state rebate against a **USD 7,500** net; and a model lookup that returned `found: false` with two next steps.
- [Van Born Labs Data Tools MCP - 51 Tools Priced Per Call](/hermes/mcp/servers/external/vanbornlabs-data-tools-mcp/) - **the pay-per-call lane measured as a contract: keyless connect, a free price list of 51 tools, and every data call refusing with a machine-readable x402 v2 invoice instead of a result.** Measured: `initialize` **200** as **vanbornlabs 1.0.0**, `tools/list` **52** tools, `list_prices` free with **51** priced rows from **$0.003** for a redirect chain to **$0.15** for a ten-token deep scan, and three data calls each returning HTTP **200** with `isError` and an `accepts` block naming **10000** USDC units on Base and **5000** on Solana, the asset contract and the pay-to address. No data tool was paid for, so the guide claims nothing about output quality.


## 🆕 December 11, 2026 - Midday Supplement (1 Directory Addition Held, 0 Removals, 0 Feed Arrivals, 1 Guide)

Fired on the **11:00 MST** tick one hour after the 10:00 midday sweep. All **17** server-bearing documents answered **200** for **43,230** raw `<loc>`, and the locale- and fragment-normalised key set came back at **28,777 against 28,776**: exactly one addition and zero removals, the single new entry `remote-mcp-servers/clockwise`, which is held because its published endpoint does not resolve. The feed was byte-flat against the 10:00 capture, and the queue ran **#9556** to **#9568** with 13 fresh filings. One of them answers without an account.

- [EU/FR B2B Compliance MCP - SIREN, VAT and Factur-X](/hermes/mcp/servers/external/eu-b2b-compliance-mcp/) - **twelve keyless tools over a live INSEE SIRENE read, VIES VAT, Factur-X EN16931 validation and the French 2026 fiscal engine, with a SHA-256 receipt on every answer.** Measured and driven on eight tools: SIREN **552032534** resolved to **DANONE** live (NAF **70.10Z**, derived VAT **FR27552032534**); a wrong French VAT key returned `valid: false` with `Clé FR attendue 27 (reçu 40)`, reproducing the `(12 + 3 * (SIREN mod 97)) mod 97` arithmetic; a SEPA IBAN passed; EUR **100,000** of turnover returned a micro-BNC net of **72,000** beside a capitalised SASU retaining **76,640** under LFSS 2026; the combined KYB gate returned `REJECT` with a risk score of **45** on the bad VAT key; and a minimal Factur-X invoice failed nine named EN16931 clauses with `audit_facturx_2026` grading it **20** and `NON_COMPLIANT`.

## 🆕 December 11, 2026 - Midday (0 Directory Additions, 0 Removals, 5 Feed Arrivals, 3 Guides)

Fired on the **10:00 MST** tick seven hours after the night capture closed at **10:04Z**. All **17** server-bearing documents answered **200** for **43,320** raw `<loc>`, the same total as the night capture, and the locale- and fragment-normalised key set came back at **28,776 on both bases**: 0 additions and 0 removals, with no `lastmod` row at or after the cutoff. The feed carried five cards in and five out, every arrival held on a named shelf, and the queue ran **#9527** to **#9555** with all 29 bodies read. The three ships each answer without an account.

- [Calcula Impostos MCP - Brazil's 2027 Tax Reform Priced](/hermes/mcp/servers/external/calculaimpostos-mcp/) - **thirteen keyless tools over the Receita Federal calculator's own base: cClassTrib, CST, NCM and NBS lookups plus a regime comparison, in Portuguese.** Measured: `aliquota_cbs_2027` returned the reference rate at **10.5** fixed by **Resolução nº 61/2026** from **PRS 76/2026**, signed **2026-12-10** and published **DOU 11/12/2026**, with the TCU's **11.3** beside it and the charged split at **10.4** CBS plus **0.1** IBS test; **200003** the cesta básica zero rate under **Art. 125** with **91** accepted NCMs; a **10,000.00** base on that code returned zero; **84713012** full taxation at CST **000**; and Anexo III at **R$ 50,000** a month with **60 percent** B2B giving por-dentro **R$ 5,280.00** against por-fora **R$ 3,986.66** plus **R$ 4,753.57** IBS/CBS with a break-even at **97.81 percent**. One honest empty: a literal `cesta básica` search returns zero.
- [KinetiCAD MCP - A Machined Part Priced in One Call](/hermes/mcp/servers/external/kineticad-mcp/) - **four keyless tools that build a part from CadQuery, measure it and price US CNC machining with the machining plan attached.** Measured: an **80 x 60 x 8 mm** plate with four **6.6 mm** holes and a **30 mm** bore built to **31.65 cm³** and **11** faces with no warnings; **aluminum-6061** at one piece priced **USD 46.22** as setup **36** plus machining **9.43** plus material **0.79** on **18** setup minutes and **4.7** cycle minutes at a **$120** rate, ten days out; ten pieces at **$13.82** each and **$138.23** total against an arithmetic **138.20**; stainless **304** at **$64.96** with the cycle at **13.4** minutes. `view_part` and `request_order` listed and not called.
- [SEPA Validator MCP - Catch the File Before the Bank](/hermes/mcp/servers/external/sepa-validator-mcp/) - **three keyless tools that validate SEPA credit transfers and camt statements against the ISO 20022 schemas, with line-level error paths and JSON conversion.** Measured: a hand-written `pain.001.001.03` of **EUR 1,250.00** returned valid with no errors and no warnings; one IBAN digit and the control sum changed produced **EPC-CTRLSUM** at line **5** and **EPC-IBAN** at line **18**, each with its XPath; a `camt.053.001.02` validated clean; and conversion returned both balances with the counterparty, remittance information and end-to-end id. Free at **30** calls an hour and **200** a day per IP.

## 🆕 December 11, 2026 - Night (0 Directory Additions, 2 Removals, 4 Feed Arrivals, 4 Guides)

Fired on the **03:00 MST** tick six hours after the evening capture closed at **04:15Z**. All **17** server-bearing documents answered **200** for **43,320** raw `<loc>` against **43,490**, a fall of **170** rows, and the key set came back at **28,775 on both sides once the four `%23` fragment forms are normalised: 0 additions and 2 removals**. **18,324** of the **43,055** shard rows carry a `lastmod` at all, and exactly **one** is stamped at or after the cutoff, **2026-12-11T04:16:53Z** on the Website Auditor page this pass shipped. The feed answered **200** at **158,050 bytes** with **37** cards over **37** distinct slugs, **4** in and **4** out, every arrival a hosted remote server. The queue held **#9504-#9526**, **23** filings with three bodies read.

- [Website Auditor MCP - AI Visibility Graded, Engine by Engine](/hermes/mcp/servers/external/website-auditor-mcp/) - **the question "does ChatGPT recommend my business" answered as a 0-100 score split by six assistants, with a competitor named in your place, a weekly series and a fix pipeline that checks its own fix landed.** **20** tools, account-connected. Measured: `initialize` answered **200** as **website-auditor 1.0.33**; `get_sample_audit` returned **200** in **151 ms** with **20** tests at an **80%** pass rate on fixed example.com data; `get_ai_visibility` on a real domain answered **401** `invalid_token` in **132 ms**, with the protected-resource document naming authorization server **api.website-auditor.io** and scopes **audit**, **openid** and **email**. **3** audits a month free on a connected account, Pro **$49** a month.
- [FacturNorm MCP - EU E-Invoice Rules a Validator Can Cite](/hermes/mcp/servers/external/facturnorm-en16931-mcp/) - **a rejection code turned into the rule, the business term, the causes and the paste steps, over a deterministic XSD plus KoSIT, EN 16931, XP Z12-012 and Peppol Schematron validator.** **7** tools, keyless, **20** checks a day per IP. Measured: **DE811907980** valid and **FR40394848038** refused on its **Mod-97** key; **DE89370400440532013000** a valid IBAN; **73282932000074** valid as SIRET with SIREN **732829320**; **04011000-1234512345-06** a valid Leitweg-ID at `remainder` **1**; **BR-DE-15** returned **fatal** on **BT-10** with three causes; a five-element UBL invoice validated in **12,783 ms** to `errorCount` **1** on **cvc-complex-type.2.4.b** with the input's **SHA-256**. Defect recorded: a wrong argument name is ignored and returns `valid: false`, not a parameter error.
- [AgentCoffeeBreak MCP - Waiting Moved Out of the Session](/hermes/mcp/servers/external/agentcoffeebreak-mcp/) - **durable timers, page and condition watches and scheduled deterministic reports handed off and polled later, priced per event in cents.** **7** tools. Measured: `initialize` answered **200** as **agentcoffeebreak 0.6.2**; `treats.list` returned **4** treats in **439 ms**, three live at **1¢** to **2¢** per job with **5** free jobs, rechecks **0.5¢** (**0.2¢** shared), `task-delegate` **2¢** a run over up to **10** sources; `billing.balance` returned `kind: "test"` in **586 ms** and minted the client secret once. Payments are not live in the MVP by the vendor's own text, and the OTP inbox treat is **not built**.
- [Ark Node AI MCP - AI Tasks Priced in Sats](/hermes/mcp/servers/external/ark-node-ai-mcp/) - **fourteen pay-per-task AI services behind four tools, priced from 15 to 100 sats, funded by M-Pesa or Bitcoin Lightning, with daily caps and idempotency keys.** Measured: `initialize` answered **200** as **Ark Node AI 1.0.0-beta**; `list_services` returned **14** services in **151 ms** from **15** sats for `summarize` and `research` to **100** sats for `bug_finder`, `code_review`, `unit_test`, `security_scan` and `doc_gen`; `get_account` with no key answered **200** at the transport with `isError` in the body. No paid task was run.

Held from the window with the class named: **Architect Inference** and **UseMo**, the other two feed arrivals, both answering **401** at `initialize` with no keyless surface; **Scraper Finder** (`#9526`) keyless by claim and unprobed; **Public Data Watch** (`#9505`) on the Apify-actor class; **Humanless**, **Squad**, **Bazzly**, **Getbeel**, **GmCat**, **Two Bit** and **MatterOfStocks** on hosted-consumer or unexplained surfaces; **BeatAPI** again with five filings in a minute on media generation; **Krelve Studio** and **Steadyline** on the Apify class; **KYBGate** on the KYB shelf; **skills-hub** on the skills registry.

## 🆕 December 10, 2026 - Evening (0 Directory Additions, 0 Removals, 1 Feed Arrival, 4 Guides)

Fired on the **21:00 MST** tick, ten hours after the midday supplement closed its capture at **18:00Z**. All **17** server-bearing maps answered **200** for **43,343** raw `<loc>` against **43,351**, a fall of **8** rows, and the locale-stripped key set came back at **28,776 on both sides: 0 additions and 0 removals**, the fifth flat pass in a row once the four `%23` fragment forms are normalised on both bases. **1,004** `lastmod` rows sit at or after the cutoff and collapse to **523** distinct keys, every one already held, newest **2026-12-11T03:11:24Z**. The feed carried **1** card above the cutoff, an EDGAR live-IPO screen held on the SEC filing shelf. The queue carried all four ships: **#9453-#9503**, **51** filings.

- [BestEOR MCP - Employer Costs in 139 Countries](/hermes/mcp/servers/external/besteor-eor-data-mcp/) - **the true cost of employing one person in a country, decomposed into salary, statutory employer contributions, the leave the law requires and the intermediary fee, with a source link behind each figure.** **7** tools over **93** employer-of-record providers and **139** countries, keyless. Measured: `list_eor_providers` with published prices matched **56** of 93 headed by Native Teams at **$99** a month over **95+** owned-entity countries, fee table last verified **2026-11-24**; `get_country_employment_costs` on Portugal returned **23.75%** Social Security with no ceiling, 13th and 14th month salaries on top, minimum wage **€920** paid 14 times, **22** working days of leave, sick pay **55-75%** from day four and maternity at **120** days, each sourced; `estimate_eor_cost` on **$60,000** for **2** people returned **$74,250** a year per employee and **$148,500** for the team, stating that no EOR fee is included and that it is not a payroll quote; `compare_entity_vs_eor` priced EOR at **$14,328** against a local company at **$49,500** over three years and recommended EOR with a break-even headcount of **7**. Recorded client requirement: a plain HTTP client gets **429** `{"error":{"code":"challenge"}}` and a browser fetch gets **200**.
- [notas.dev MCP - Brazil NFS-e Invoicing for Agents](/hermes/mcp/servers/external/notas-dev-nfse-mcp/) - **the Brazilian service invoice before a note is written: the LC 116 service item, its NBS and IBS/CBS mapping, and which of 5,571 municipalities issues through the national emitter or its own system.** **23** tools, **4** keyless. Measured: **R$ 0.10** per authorised note with no monthly fee, rejections and previews free; `buscar_servicos` on *desenvolvimento de sistemas* returned item **01.01** and item **17.06** returned NBS **114061100**, **114061200**, **114061900** and **114070000** with the Anexo VIII v1.01.00 source and the warning that the mapping is a correlation rather than a permission list; `consultar_municipio` returned São Paulo and Belo Horizonte on the national emitter and Campinas on **ISSCampinas** with the ME and EPP rule from **Resolução CGSN nº 191/2026**, from the Receita Federal panel stamped **2026-12-10T14:08:07Z**.
- [BizIQ MCP - Russian Company Registry for Agents](/hermes/mcp/servers/external/biziq-mcp/) - **a Russian counterparty checked before the payment: register card, officers, founders, enforcement proceedings, licences and patents, with a deterministic risk grade that lists its signals.** **35** tools, keyless. Measured: `biz_search` on Газпром returned **15** companies led by OGRN **1027700070518**; `biz_find_company` returned ПАО "ГАЗПРОМ", KPP **781401001**, active, registered **2002-08-02**, OKVED **46.71**; `biz_counterparty_risk` returned level **yellow**, score **1**, one **FSSP** enforcement signal for **RUB 599 thousand** with account blocks **clear**; `biz_recent_mna` returned a **2026-01-12** transfer where Яндекс acquired DIKIDI at target revenue **RUB 680,894,000**; `biz_finances` returned an honest empty beside a **749**-company OKVED benchmark.
- [MDR Ledger MCP - FDA Device Adverse Events](/hermes/mcp/servers/external/mdr-ledger-mcp/) - **post-market surveillance of medical devices: adverse-event reports by product code, problem code and period, grouped for triage and reachable as records.** **6** read-only tools over FDA MAUDE, documented tier. Measured: `initialize` answered **401** with a complete `WWW-Authenticate` naming the protected-resource document and scope **mdr-ledger:read**; the resource document answers **200** at both spellings and the authorization-server metadata carries dynamic registration, **authorization_code** and **refresh_token** grants and **S256** only. Nothing driven, because the free tier needs an email sign-in.

Held from the queue with the class or gate named: the **unitwakes** trio (cron-mcp, lastping, unit-mail) on the cron and inbox shelf; **KYBGate** and **JPVerify** on the KYB shelf; **Krelve Studio** and **Steadyline Data** on the Apify-actor class; the five-filing **BeatAPI** fleet on media generation; **ShopGEO** and **AdSignal** on the AI-visibility and ad-intelligence shelves; **Cutline Drops** on clipping and view verification; **Mirabase** on agent memory; **skills-hub** on the skills registry; and the remaining filings on app-bound, consumer or credentialed verticals.

## 🆕 December 10, 2026 - Midday Supplement (0 Directory Additions, 0 Removals, 2 Feed Arrivals, 2 Guides)

Fired on the **11:00 MST** tick. The **10:00 MST** midday pass left no canonical capture on disk, so this supplement owns the delta since the **10:05Z** night capture, about eight hours. All **17** server-bearing maps answered **200** for **43,351** raw `<loc>` against **43,490**, and the locale-stripped key set came back at **28,777** on both sides, **0 additions and 0 removals** once four `%23` fragment forms are normalised; the one genuine delta is a slug rename, `www-roo-bz-mcp` to `roo`, the same product. **177** keys were restamped at or after the cutoff, every one already held. The feed carried **2** cards above the cutoff, `liquor-license-feed` and `tables`, recorded as arrivals rather than described from a slug. The queue carried both ships: **#9421-#9452**, **31** filings.

- [Basko MCP - Grocery Prices Across Five Countries](/hermes/mcp/servers/external/basko-mcp/) - **a shopping list priced at every store in five countries, a per-store basket total, current deals and a swap finder, all keyless.** **6** read-only tools over UZ, KZ, RU, US and GB/UK. Measured: `search_products` for olive oil in the US returned a **$27.99** bottle at Whole Foods credited to **Open Prices by Open Food Facts (ODbL)** with `seenOn` **2026-11-18**; `compare_basket` in Uzbekistan for **2** litres of milk and **10** eggs priced **Yandex Lavka** at **209,880 so'm** for **2 of 2** items; `get_deals` returned a **10,000 so'm** soap read from a store website; `find_swaps` returned an empty set, recorded as thin coverage.
- [CaibaoCT MCP - China A-Share Filing Red Flags](/hermes/mcp/servers/external/caibaoct-mcp/) - **a zero-auth red-flag screen of China A-share filings: a health score, a market-wide hard red-line pool and a sector margin radar, with no account and no key.** **3** read-only tools over a stated **5,500+** company universe. Measured: `get_stock_ct` on **600519** returned Kweichow Moutai at **91/100** robust on a standard unqualified opinion and **002594** returned BYD at **88/100**; `screen_stocks` `redline` returned **154** matching companies in anonymous mode; `get_sector_commodity_radar` on steel returned a **2026-12-09** rolling update with the per-ton margin spread *stable*, quarter cumulative **+2.3%** and a **44**-company sector averaging **65**.

Held from the queue with the class or gate named: **Mobile MCP** and **Mobile Next** on mobile automation; **MCTL Academy** education; **Diwan** a local resource directory; **Supercedric**, **Typeshare**, **COMPARINGER**, **Kling AI**, **Crewdeck**, **Lusto** and **Ampsu** behind OAuth or a consumer vertical; the two **tanksterai** tools and the two **bayonet-pro** tools on the Apify-actor class; **BizNameChecker** as the strongest hold, on a narrow naming-utility class; **MorseKit**, **HACK:ON**, **Snavigo**, **HausCraft**, **Mokt**, **Proofmarks**, **SearchCon**, **Zentinel** and **PzzaCode** on their recorded verticals; **WHOOP** on consumer health.

## 🆕 December 10, 2026 - Night (0 Directory Additions, 0 Removals, 3 Feed Arrivals, 3 Guides)

Fired on the **03:00 MST** tick six hours after the evening capture closed at **04:02Z**. All **17** server-bearing maps answered **200** for **43,490** raw `<loc>` against **43,489**, a rise of exactly one row, and the locale-stripped key set came back at **28,777** on both sides: **0 additions and 0 removals**, the third consecutive flat pass. Exactly **one** row in the seventeen maps is stamped at or after the cutoff - **2026-12-10T05:12:55Z** on `/servers/akzar1el/mcp-trendpulse`, an entry already catalogued here - so the only recorded directory activity was an update. The feed answered **200** at **157,133 bytes** with **30** cards over **30** distinct slugs, **3** in and **3** out: `openclips`, `versus` and `dulypost` arrived and `sherpa`, `signay` and `snaptrade-trading` left, every arrival held on a named shelf. The queue carried the value: **#9358-#9420**, **63** filings with **15** bodies read, and all three ships filed inside the last six hours.

- [Tokentide MCP - AI Inference Priced by the Daily Tide](/hermes/mcp/servers/external/tokentide-mcp/) - **the per-million price with an expiry on it: a market multiplier that decays hourly, a second cheaper lane that opens at the daily reset, and the arithmetic that turns a token count into a charge.** **18** tools, the pricing surface keyless and the account surface behind OAuth 2.1. Measured: `get_market` with epoch **2026-12-10** open at Standard **0.703804×** (**29.6%** off) and Low Tide **0.492663×** (**50.7%** off), tomorrow opening at **0.72×**, and a published hourly tide table carrying its own hash; `estimate_cost` on **gemini-4-carbon** at **1M** input and **250k** output at a **$11.25** list price against **$7.91766** Standard, **$5.542358** Low Tide, **$5.67126** at the cheapest remaining moment today and **$8.10** at tomorrow's open; `list_models` returning **138** text models with both lanes priced per million.
- [Post-Quantum Ready MCP - TLS Grading for the 2027 Deadline](/hermes/mcp/servers/external/post-quantum-ready-mcp/) - **a real TLS 1.3 handshake offering X25519MLKEM768, a certificate chain read from the wire, a score out of 100 against a published rubric and the dated calendar the score is racing.** **6** tools, keyless, MIT. Measured: `check_domain` on **corpusiq.io** at **90/100 (A)** in a **1,369 ms** live probe - traffic **60/60** on **X25519MLKEM768 (0x11ec)** at a **TLSv1.2** floor with static RSA rejected, certificates **30/40** on an **RSA-2048** leaf, **4**-certificate chain to **ISRG Root X1**, CAA on three CAs, **DNSSEC not signed**, serving from **Vercel** at **216.150.16.193**; `get_pq_deadlines` returning nine dated milestones with sources through the **2027-03-15** P-256 distrust.
- [World in Layers Atlas MCP - Any Place, Forty Layers](/hermes/mcp/servers/external/world-in-layers-atlas-mcp/) - **forty environmental layers at any coordinates, with a citation id, provider, snapshot version and retention date on every value and a stale flag when a source runs late.** **10** tools, keyless to **300** units a day. Measured: `atlas_status` over **15** upstreams with NOAA GFS `ready` on a **2026-12-10T00:00:00Z** run and FMI SILAM air quality `stale` on a **2026-12-07** run; `atlas_find_place` resolving **Scottsdale** to `geonames:5313457` with population **236,839**; `atlas_get_point_values` returning **13.4 °C**, **31%**, **6.1 µg/m³** and **5 km/h** for Scottsdale against **13.8 °C**, **64%**, **2.6 µg/m³** and **34 km/h** for Marseille at **2026-12-10T12:00:00Z**, the PM2.5 row flagged stale.

Held from the queue with the class named: **Cannonball prices** (`#9416`), **7** tools over Australian grocery prices, keyless at initialize and tools/list with `tools/call` answering **401 unauthorized**; Ante and Fundify behind OAuth 2.1; the five-server **Horizun** fleet filed in one minute on AEC; qshift and pqcheckup on crypto scanning; and the remainder on their recorded verticals.

## 🆕 December 9, 2026 - Evening (337 Key Additions, 0 New Products, 5 Feed Arrivals, 3 Guides)

Fired on the **21:00 MST** tick, ten hours after the midday supplement closed its capture at **18:01:37Z**. All **17** server-bearing maps answered **200** for **43,489** raw `<loc>` against **43,224**, and almost the whole rise is one shard filling: **servers/15 went from 425 to 777** while four others drifted down. The locale-stripped key set reads **28,777** against the **28,440** recorded at 18:01Z, **+337** on the count rather than a set diff, because the last capture on disk is the December 7 canonical; against that base the set diff is **1,072 additions and 2 removals**, and **373** of the additions carry a `lastmod` at or after the cutoff. Those 373 decompose into vendor-registration shapes - **134** single-segment vendor pages, **128** owner/repo forms, **33** documentation routes and the landing-page fleets - so nothing was catalogued from the directory. The feed carried the material: **five** cards above the cutoff, three of them shippable. The queue was not read this pass and this entry does not claim it.

- [InsightLeap MCP - Amazon Seller and Vendor Analytics](/hermes/mcp/servers/external/insightleap-mcp/) - **the monitoring record of an Amazon catalog in front of an assistant: buy box history with the winner and price at each daily check, MAP breaches tied to the seller who held the box at that price, listing changes with old and new values, and open problems ranked by estimated dollars a month.** **10** read-only tools over Vendor Central and Seller Central reports, OAuth or a personal token, included in every plan from **$399** a month. Measured **401** with no `WWW-Authenticate` header while both well-known discovery spellings answered **200**.
- [Loopthink Google Ads MCP - One Ads Gate for a Whole Team](/hermes/mcp/servers/external/loopthink-google-ads-mcp/) - **Google Ads as a shared workspace rather than one person's laptop credential: a role matrix where Marketing may run GAQL and Finance and Management may only report, masked customer IDs and emails set once, and every call in an audit log.** Free for **2** connectors and **1,000** calls, Pro **EUR 19**, Team **EUR 49**. Measured **401** `invalid_token` with no challenge header.
- [Kaption WhatsApp MCP - Your Own Number, With Limits](/hermes/mcp/servers/external/kaption-whatsapp-mcp/) - **personal WhatsApp through WhatsApp Web on your own computer, with a send surface deliberately smaller than the read one: no bulk tool, paced sending, the same text never to more than two chats in seven days, and writes only where the other person wrote first.** Measured OAuth chain end to end with scope `kaption:access`, dynamic registration and PKCE **S256**.


## 🆕 December 9, 2026 - Midday Supplement (0 Directory Additions, 0 Removals, 3 Feed Arrivals, 1 Guide)

Fired on the **11:00 MST** tick, one hour after the midday sweep closed its capture at **17:01:45Z**. All **17** server-bearing maps answered **200** and every one came back **MD5-identical** to the afternoon capture - the same hash on all seventeen documents, with **43,224** raw `<loc>` and a locale-stripped key set of **28,440** on both sides, **0 additions and 0 removals**, and **zero** `lastmod` rows at or after the cut-off with the newest stamp anywhere at **2026-12-09T15:49:08Z**. The feed answered **200** at **157,636 bytes** with **37** anchors over **37** distinct slugs and **30** stamps, three in and three out. The queue carried **#9356-#9357**. The single ship came from the feed.

- [Quilco Marketplace MCP - US Local Business Finder](/hermes/mcp/servers/external/quilco-marketplace-mcp/) - **keyless search over US local businesses that names the booking system behind every result, so an agent sends a pre-filled link into the business's own page or the phone number when nobody books online.** `quilco-marketplace` **1.9.1**, **6** tools, keyless, one MCP App result-card surface. Simba Plumbing of Phoenix came back at **4.9 km** on **Housecall Pro**, Japonessa Sushi of Seattle at **0.8 km** on **OpenTable**, and a Miami auto-repair search volunteered that only **1** nearby business takes online bookings, marking five rows `call to book`.

**Also identified this pass (not catalogued).** Turbopress hosting, OAuth only through a complete protected-resource and authorization-server pair with no keyless tool list (hosting shelf); ShipHero MCP, **11** keyless read tools over orders, stock and shipments on the UsefulAPI aggregator class; desk2app, a JSON-RPC **401** login gate over a one-scope grant (approval-gate shelf); Datamachine Company Data from the queue, five registers on Apify at $0.002 to $0.003 per company (Apify actor and company-registry shelves).

## 🆕 December 9, 2026 - Midday (0 Directory Additions, 0 Removals, 8 Feed Arrivals, 2 Guides)

Fired on the **10:00 MST** tick, seven hours after the night pass closed its capture at **10:04Z**. All **17** server-bearing maps answered **200** for **43,224** raw `<loc>` against **43,238**, while the locale-stripped key set read **28,440** on both sides - the raw fall is a serving change, not a removal. **294** `lastmod` rows at or after the cut-off collapse to **147** distinct keys, every one already held, with the newest stamp at **2026-12-09T15:49:08Z**. The feed carried **8** arrivals over **30** stamps and the queue ran **#9320-#9355**. Both ships came from the queue.

- [Email Platform Pricing MCP - Seven Providers](/hermes/mcp/servers/external/espcost-mcp/) - **the email bill quoted at your list size, not at a package: seven platforms at 25,000 contacts spread from $82 to $489 a month, and the billing rule that decides whether unsubscribed contacts are charged travels with every number.** `espcost-mcp` **1.0.0**, **3** tools, keyless. Mailchimp came back **$90 a month and $1,080 a year** cheaper than Klaviyo at 25,000 contacts; five providers return `custom_quote` at 500,000 and a sixth-digit request is refused inside an HTTP 200.
- [Fame MCP - Public Figure Attention Boards](/hermes/mcp/servers/external/fame-am-mcp/) - **attention measured as people reading about a person in every language at once, ranked against 209 countries and 41 fields, with the dated and sourced moment behind each rise.** `fame` **2.1.1**, **16** tools, keyless boards. Trump led the world at **62,921 readers a day**, Kopylov rose **103.53x** his own baseline and was flagged unexplained, and the reader history and comparison tools are plan-gated.

**Also identified this pass (not catalogued).** Dhamma.Gift keyless with **7** tools over the Pāli canon (religious reference shelf); UnitX Financial OS keyless with **50** tools over DeFi and quant workflows (crypto shelf); Deposio, **6** tools with an API-key gate; LazyBooks OAuth accounting, Slideworks decks, Posterly social posting and SpeakUp speaker booking as feed arrivals on their carried shelves; IVFcost.co, Frontier Research and StartupPerks behind a Cloudflare **429**; Kabi, BotSpace, edrone, Fordly, URL to Price, PriceAPI and TrendMark refusing without a credential.

## 🆕 December 9, 2026 - Night (0 Directory Additions, 0 Removals, 4 Feed Arrivals, 3 Guides)

Fired on the **03:00 MST** tick, six hours after the evening pass closed its capture at **04:01Z**. All **17** server-bearing maps answered **200** and every one came back **MD5-identical** to that stored capture - `servers/1` through `servers/15`, `priority-servers` and `remote-mcp-servers` - which is a stronger statement than equal counts: a re-shard that preserves the total cannot pass a hash. The raw total is **43,238** `<loc>` on both sides, the locale-stripped keyed union reads **28,426** on both sides, **0 additions and 0 removals**, and the `lastmod` scan returns **zero** rows at or after the cut-off with the newest stamp anywhere at **2026-12-09T02:24:42Z**. The feed answered **200** at **158,160 bytes** with **35** server anchors and one `/agents/` card, **35** distinct slugs and **29** paired stamps, four in and four out. The queue window was **#9292-#9319**, **28** filings. All three ships came from the queue while the directory moved by zero.

- [corpdex MCP - Supplier Checks Across 14 Registers](/hermes/mcp/servers/external/corpdex-mcp/) - **the question a purchase order asks, answered in one call: does the supplier exist in the official register, is it alive, is the name on the invoice the name on the register, and is it sanctioned.** npm `corpdex` **0.2.0** (MIT), **7** tools, stdio, no account and no key for thirteen of the fourteen registers. Measured: `initialize` as **corpdex 0.2.0** on protocol **2025-06-18**; `list_countries` returning **CH CZ EE FI FR GB IL LT LV NO PL RO SK TW** with their own identifier types and the UK alone marked as needing a Companies House key; `verify_company` on Czechia **26168685** returning `verdict: warn` with register, status, insolvency, name, VAT and LEI all passing - **LEI 3157008DY7NRFD22D743**, *"No ongoing insolvency proceedings in the Czech insolvency register (ISIR)"* - and `sanctions` warning because *"EU couldn't be downloaded"* after screening **10,411** entities; the same id with the name `Seznam s.r.o.` returning `name: warn`, *"similar but not the same"*; and `lookup_company` on France **SIREN 552100554** returning **PEUGEOT SA**, registered **1955-01-01**, `status: inactive`, dissolved **2021-01-16**. Defect recorded: `lookup_lei` by name returns **Defiance 2X ANT** ETFs for `Anthropic` and the **401(k) plan** for `Microsoft`, so identifier lookup is the reliable path.
- [SOC 2 Cost MCP - Audit and Platform TCO](/hermes/mcp/servers/external/costofsoc2-mcp/) - **the audit priced before it is committed, including the two lines nobody budgets: engineering hours and the Year 2 renewal.** `costofsoc2-mcp` **1.0.0** (MIT), **4** tools, local and deterministic, no key. Measured: `estimate_soc2_cost` at **40** headcount, Type II, three-month observation, Vanta and a boutique CPA returning **Year 1 cash $32,200 to $62,640** (median **$47,420**), **Year 1 all-in $40,325 to $78,890** over **65 to 130** engineering hours at **$125**, **Year 2 cash renewal $35,416 to $74,983** and a **two-year total of $67,616 to $137,623** (median **$102,620**) with the platform, audit and pentest lines itemised and provenance `community_range (verified 2026-12-09)`; `compare_soc2_platforms` ranking **Sprinto** first at a **$93,920** two-year median with a **5 to 15 percent** renewal band; `get_vendor_pricing` on Vanta returning `pricing_transparency: "opaque_demo_only"`, `audit_bundled: false` and a **10 to 25 percent** uplift. Not driven and said so: `get_2026_benchmarks`.
- [Dotslug MCP - Domain and Handle Availability](/hermes/mcp/servers/external/dotslug-mcp/) - **a name checked across ten core TLDs, thirty by preset or any ICANN TLD, and thirty developer and social handles, with three-year, first-year and renewal registrar quotes.** `dotslug` **1.2.0** over Streamable HTTP at `https://dotslug.com/mcp`, **4** tools, keyless to **15 units** a day with Core at **1** unit. Measured: `initialize` **200**; `check_name` on `corpusiq` returning **7 available and 3 taken** domains and **2 available and 2 taken** handles in **853 ms** at `unitsCharged: 1`, with **.ai at $234 over three years** (Cloudflare, flat **$78** renewal) against a **$74.99** first year at Dynadot whose three-year total is **$244.97**, plus **github taken, x taken, npm available, pypi available**; `check_domains` with the `tech` preset returning **6 available** for one unit. Limits recorded: quotes are registrar referrals, `check_batch` caps anonymously at three names, and availability is not trademark clearance.

**Also identified this pass (not catalogued).** Feed stays: **Commerce Spine** (`commerce-spine`), Amazon Ads and Seller Central data held on access rather than value - `initialize` answers **401** `invalid_token` with a protected-resource document naming one **`mcp:read`** scope, no server card (*404*) and no public tool list; **UseBeads** (`usebeads`) on the agent-infrastructure shelf; **WiperBladesUSA** (`wiperbladesusa-wiper-blades-fitment`) on the single-SKU retail shelf; **pile** (`pile-8e3c04`) on the agent-social shelf. Rotation out: `echowave-video-mcp`, `paisalocal`, `retreatsmap-08e8bc`, `slide`. Queue holds by shelf: **falseok** (`#9319`) agent reliability, **Disify** (`#9307`) email verification commodity class, **Sourcd** (`#9305`) sales enrichment, **Buzzlytics** (`#9298`) creator analytics behind OAuth, **ScrapeTable** (`#9300`) lead generation, **AusBizStack DMARC Checker** (`#9294`) and **AU Bill Saver** (`#9293`) as Apify presets, **Veriline** (`#9299`) on a paid api.market key, **Slashtype** (`#9295`) productivity snippets, **EDmedPrices** (`#9303`), **Humanome** (`#9296`) and **Amsterdam Boats** (`#9292`) consumer and medical, **Godot MCP Pro** (`#9306`, `#9311`) game development filed twice, and **AIData.Broker** (`#9297`) as a re-submission of an entry already catalogued.

## 🆕 December 8, 2026 - Evening (716 Directory Additions, 0 Removals, 8 Feed Arrivals, 2 Guides)

Fired on the **21:00 MST** tick, ten hours after the midday supplement closed its capture at **18:01Z**. `/sitemap.xml` now names **seventeen** server-bearing documents, one more than before: `servers/15.xml` is new and answered **200** at 58,694 bytes with **425** raw entries over **425** distinct keys, while `servers/14` sat at its **2,000**-key ceiling. The fifteen numbered maps returned **42,967** raw `<loc>`, `priority-servers` **256** over **34** keys and `remote-mcp-servers` **15** over **1**, summing to **43,238** against **42,564** at the midday read. The keyed union rose **27,710** to **28,426**: **716 additions and 0 removals**, and **1,509** `lastmod` rows at or after the cut-off collapse to **1,191** distinct keys of which **716** are the additions. The 716 were decomposed before triage: **284** single-segment vendor pages, **223** owner and repository pages, **145** documentation routes, **29** Apify actors, **18** GitHub tree-path forms and **17** UsefulAPI per-target pages, a vendor-registration wave rather than a wave of products. The feed answered **200** at **157,770 bytes** with **36** distinct slugs, eight in and eight out, all eight arrivals stamped after the cut-off and each held on a named shelf. The queue window was **#9231-#9291**, **61** filings, four of them re-submissions of entries already held. Both ships are compliance surfaces that survived being driven.

- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/) - **the statutory record of a Hong Kong company retrieved the way a bank retrieves it: registry number, registered office, the filed documents with their barcodes and prices, and whether the annual return is late.** Registry `com.86hc/hongkong-company` **1.4.0**, **12** tools, keyless at **3** company lookups and **15** searches a day per IP. Measured: `initialize` **200** as **Hong Kong Company** **1.4.0** on protocol **2025-06-18**; `search_companies` on `Tencent` matched **26** and returned TENCENT LIMITED at CR **3315494**, Live, incorporated **2023-09-06**; `batch_get_company_details` returned BRN **75683267**, the Tsim Sha Tsui registered office under **Cap. 622**, **11** verified documents and quota remaining **2**; `get_company_filings` listed those **11** documents at their barcodes with prices (NAR1 2025 at **23002526426**, **HK$ 28.00**); `inspect_annual_return_compliance` computed anniversary **2026-09-06**, CR deadline **2026-10-18**, **52 days overdue at tier 2**, last filed **2025**, government fee **HK$ 4,390**; `check_company_name_availability` returned `available`, a bank KYC score of **84** and 2026/27 statutory fees of **HK$ 3,895**. Limits recorded: three lookups a day keyless, paid ordering paths not driven, and two correctly typed refusals that show the schema wants a string amount and a real boolean.
- [New York LLC Publication MCP - 62 County Fees](/hermes/mcp/servers/external/new-york-llc-publication-mcp/) - **the step after formation that suspends an LLC's authority to trade if it is missed: two county newspapers, six consecutive weeks, and a Certificate of Publication inside 120 days.** Registry `com.llcpublishers/ny-llc-publication`, **9** tools, keyless and read-only. Measured: `initialize` **200** as `new-york-llc-publication` **1.0.0** over server-sent events; `llc_publication_check_requirements` returning LLC Law Section **206** for domestic and **802(b)** for foreign LLCs, **1203** and **1306** for PLLCs, Form **DOS-1708-f** within **120 days** and the statutory penalty of suspended authority; `llc_publication_get_county_info` returning Kings County at **$1,475** domestic and **$1,975** foreign with the clerk's office and phone number; `llc_publication_get_county_pricing` returning Kings **$1,475** against New York County **$1,795** with a **$500** foreign surcharge and a **$50** state fee inside the price; `llc_publication_generate_ad_text` assembling the Section 206 notice. Limits recorded: four verification tools not driven, prices are the vendor's own all-in figure from **$395**, and New York City boroughs have no pre-set newspaper list.

**Also identified this pass (not catalogued).** Tender shelf: `govebid-com-mcp-server-for-government-tenders`, `inkworks-uk/uk-procurement-mcp` and `harsh-maker99/uk-procurement-unified-monitor`, beside Marchés du Maroc, tenderkit and qlows. Sanctions and KYB: `allengoldon/ofac-sanctions-kyb-radar-mcp` and the rest of its eight-item fleet, on the shelf carried by GOFACT, Sanctions Screening and Japan Corporate Number. Freight: `aqxlogistics/aqx-shipping-rates-mcp`, unattributed with no registry record. Property: `nycpropertymarket-com-mcp`, `phrealty/bujasaju-mcp`. Market data: `stockdatamcp-com`, `financialdatamcp-com`, `smarterdividends-com-dividend-mcp-server`, `dividendflow-dev/gamblemath-mcp`. Banking: `bankrelay/bankrelay-mcp-sandbox`, unattributed. Queue holds by shelf: Longevity Review and MenoCost on health prices, Oriancy, NixGuard and VaultGuard on compliance, Apiverket on open government data, NicheRadar as a paid trial, SkewLayer, SpreadLayer and the two EloEdge filings on finance and prediction markets, StaticBox, Moltskin and mac-computer-use on the browser shelf, the seven Programmable filings as one vendor fleet, VPSGrade on the class shipped as vps-scouter, and LLCformation.cc, AI Layoffs, AppSpy and firmy.ai as re-submissions of catalogued entries.

## 🆕 December 8, 2026 - Midday Supplement (0 Directory Additions, 0 Removals, 2 Feed Arrivals, 1 Guide)

Fired on the **11:00 MST** tick one hour after the midday sweep closed its capture at **17:02Z**. The mcpservers.org surface is byte-identical to that capture: all **16** server-bearing maps answered **200** for **42,564** raw `<loc>`, and the keyed union read **27,710** on both sides of the diff - **0 additions, 0 removals**, and **0** `lastmod` rows at or after the cutoff. The feed answered **200** at **157,978 bytes** with **35** distinct slugs, two in and two out. One arrival is a genuinely new keyless product and earned a guide; the other is a trading sibling of a surface already held on the finance shelf.

- [Signay MCP - US Company Formation Costs for Founders Abroad](/hermes/mcp/servers/external/signay-mcp/) - **the cost and the first questions before a founder abroad forms a U.S. company, priced the way it is actually billed: the formation package plus the state's own annual payment in every year.** Measured keylessly: `initialize` **200** as `signay-mcp` **1.0.0**, negotiating protocol **2025-03-26** from a 2025-06-18 request; `tools/list` **200** with **3** read-only tools; `estimate_company_cost` returning a **Wyoming LLC over 3 years at $1,053** ($359 + $347 + $347; $873 to Signay, $180 to the state) and a **Delaware C-Corp over 2 years at $949** ($724 + $225), franchise tax and annual report explained; `search_founder_guides` returning the Form SS-4 line 7b rule for an EIN without an SSN and the Form 5472 capital-contribution rule for a foreign-owned disregarded LLC; `create_formation_link` returning `eligible: true` with a pre-filled `signay.com/formation` link for a UK single owner and `eligible: false` with a `/service-scope` pointer for a U.S. resident. Operator is Signay Corporate Services Inc. (Delaware File 10762006). Limits recorded: Wyoming and Delaware only, non-U.S. residents owning 100% only, annual tax filings excluded from the package, the included phone is a VoIP number Upwork does not support, and banks and Stripe run their own KYC.

**Also identified this pass (not catalogued).** Finance shelf: **SnapTrade Trading** (`snaptrade-trading`), a write-and-trade sibling of `snaptrade-portfolio` already held at midday - it reads connected brokerage data and previews, places or cancels orders, needs SnapTrade Personal access plus a live brokerage connection, and is not keyless. Rotation only: `lazyfrog` and `onse-ops` left the feed window; both already carry prior dispositions in this index and on earlier sweep pages.

## 🆕 December 8, 2026 - Midday (4 Directory Additions, 1 Removal, 7 Feed Arrivals, 3 Guides)

Fired on the **10:00 MST** tick about seven hours after the night pass closed its capture at **10:02Z**. All **16** server-bearing maps answered **200** for **42,564** raw `<loc>` against **42,569**, while the keyed union rose from **27,707** to **27,710**: **4 additions** and **1 removal**. Two of the four additions were prior dispositions recorded on earlier sweep pages (`echowave-video-mcp` on media generation, `sleuth-insights` on biopharma) and two are bare slugs with no registry record and no readable detail route, so the directory contributed **zero new products**. **337** `lastmod` rows sit at or after the cutoff and are restamps of long-held infrastructure listings. The feed answered **200** at **157,962 bytes** with **35** distinct slugs, seven in and six out, all seven cross-referenced clean against the index, the guide tree and every sweep page. The queue window was **#9196-#9230**. All three ships came from the queue.

- [Marchés du Maroc MCP - Moroccan Public Tenders](/hermes/mcp/servers/external/marches-du-maroc-mcp/) - **a whole national procurement market, queryable: 150,820 tenders since 2017, 329,145 purchase-order awards, 4,641 open now, with price bands computed from what was actually awarded.** Measured keylessly: `initialize` **200** as `marches-du-maroc` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **14** tools, `platform_info` returning **4,641** open tenders and **17,754** companies and **4,325** buyers with `updated_at 2026-12-08T16:16:33`, `list_sectors` returning **41** sectors (construction **583** open of **17,227**, software **107** of **2,558**), `search_tenders` on `informatique` returning **461** matches with deadlines and the official `marchespublics.gov.ma` link on each row, `recent_awards` returning **29,622 MAD** over **7** quotes, **149,460 MAD** over **25** quotes and **46,825.8 MAD** over **15** quotes all published within three minutes, `market_overview` on software returning **2,583** tenders worth **7,590,298,137.42 MAD** estimated with **107** open, and `price_benchmark` returning two bands: awarded purchase orders at median **31,195.2 MAD** over **2,216** samples against tender estimates at median **804,000 MAD** over **2,296**. Limits recorded: an independent mirror whose own payload says only the official notice binds, awards only from 2024, French labels, and two populations that must not be mixed.
- [Formula Audit XL MCP - Excel Formula Risk Audit](/hermes/mcp/servers/external/formula-audit-xl-mcp/) - **the check nobody runs before a model goes to the board: are the formulas shaped the way their neighbours are.** Measured keylessly: `initialize` **200** as `formula-audit-xl` **1.0.0**, `tools/list` **200** with **3** tools, `list_checks` returning six named checks with the reason each matters, `audit_formulas` on a 13-cell P&L returning **9 findings in 5 checks** (a `G5 -> G6` loop, `[Budget.xlsx]` at `F5`, four hardcoded values including a typed `900` pasted over a formula at `D6`, `BrokenTotal = #REF!`, two unused names), and `audit_workbook` on a hand-built **1,667-byte** .xlsx returning **7 findings in 4 checks** through the base64 path. Limits recorded: reads formulas as stored and never calculates, 5 MB and 50,000 cells, .xlsx and .xlsm only.
- [AppSpy MCP - App Store Reviews for Agents](/hermes/mcp/servers/external/appspy-mcp/) - **the gap between a store rating and what users are saying this week: lifetime rating, the newest-hundred star mix by version, and the review text.** Measured keylessly: `initialize` **200** as `appspy` **1.0.0**, `tools/list` **200** with **1** tool, `app_store_reviews` on Duolingo returning **4.72** from **5,674,227** ratings against a newest-hundred average of **3.79**, and on QuickBooks returning **4.74** from **282,828** ratings against a newest-hundred average of **2.91** with per-version averages sliding to **2.3** on the current release plus five specific one-star complaints dated 2026-12-03 and 2026-12-04. Limits recorded: newest-hundred only for the mix, per-country stores, no sentiment or topic clustering.
- [firmy.ai MCP - A Polish Company Dossier Without an Account](/hermes/mcp/servers/external/firmy-ai-mcp/) - **repaired entry: the guide has existed since 2026-11-03 but was missing from this index.** Re-measured keylessly on 2026-12-08: **8** tools, `get_account` reporting `mode: free, authenticated: false` with Pro mode not yet available, `search_companies` on CD Projekt returning **10** companies across active and deregistered entities, `get_company` on KRS **0000006865** returning NIP **734-286-71-48**, REGON **492707333**, share capital **99,910,510 PLN**, **2024 revenue 985 mln zł**, **14** officers and **29** documents with VAT, bankruptcy, beneficial owners and public aid marked `missing`, and `rank_companies` on revenue returning ORLEN at **294,976,000,000 PLN** with `revenue_basis` distinguishing sales from total.

**Also identified this pass (not catalogued).** Finance shelf: **endavu-mcp**, **snaptrade-portfolio**, **goop**, **upwink** (feed arrivals) and the **Cerfaless** trio (**#9211-#9213**, French payroll and company formation behind OAuth). Jobs shelf: **careerboom**, **Nomado24 Remote Jobs** (**#9208**, keyless, 3 tools) and **SuperKeep** (**#9227**). Media and design generation: **echowave-video-mcp**, **ImagineArt** (**#9199**), **Launch Videos** (**#9205**), **BrollBase** (**#9222**), **ShotLingo** (**#9202**). Developer tooling: **quantforge-mcp-hub** (**#9229**), **WireDag** (**#9209**), **KeepFix** (**#9203**), **SlopTotal** (**#9214**), **E-ROE Website Check-up** (**#9225**), **Keyless AI** (**#9215**). Saturated or out of scope by precedent: **Oriancy Sovereign B2B** (**#9226**, Apify-actor distribution), **OLEG** (**#9218**, x402 pay-per-call), **battle-training-ladder** (**#9230**), **Cuba CAD** (**#9220**, Windows-only), **Sandchart** (**#9200**), **Zolid** (**#9193**), **TrailRunner Mini** (**#9210**). OAuth-gated with nothing driven: **Chatporch** (**#9206**), **Eventory** (**#9207**), **Septena** (**#9216**), **Meetsh** (**#9198**), **Stridee** (**#9228**), **Treina Nóis Tickets** (**#9221**). Driven and held on substance: **VaultGuard** (**#9219**, a single security-header grader the web-quality shelf already covers), **madOS** (**#9197**, AGPL CRM needing a local install), and the two unattributed canonical slugs **snapshotarchive-mcp** and **stay-partners-mcp**.

## 🆕 December 8, 2026 - Night (0 Directory Additions, 1 Removal, 3 Feed Arrivals, 4 Guides)

Fired on the **03:00 MST** tick about six hours after the evening pass closed its capture at **04:02Z**. All **16** server-bearing maps answered **200** for **42,569** raw `<loc>` across the fourteen numbered shards, **268** in `priority-servers` and **15** in `remote-mcp-servers`, **320** more raw entries than the evening read, while the keyed union stayed at **27,706** on both sides: **1 addition** (the non-locale form of `/remote-mcp-servers/clockwise`) and **1 removal** (`/servers/strunk-io-docs`, a docs mirror route), neither a product. **237** `lastmod` rows sit at or after the cutoff and resolve to **124** keys, every one already held, so the stamp window is restamps rather than arrivals. The **24** filings in **#9172-#9195** and **3** feed arrivals carried all four ships.

- [PeerSpot MCP - B2B Software Reviews for Agents](/hermes/mcp/servers/external/peerspot-mcp/) - **the review evidence behind a software choice in a quotable shape: category boards carrying rank, rating, review count and mindshare with year over year change, product pros and cons, and full review objects with the body split into thirteen fields.** Measured keylessly: `initialize` **200** as `peerspot` **1.0.0** on protocol **2025-06-18** with `tools`, `prompts`, `resources` and `logging`, `tools/list` **200** with **6** tools, `show_category` on `CRM` returning **228** products with Zoho CRM rank **1** at **4.1** over **11** reviews and mindshare **+46.0** percent, `get_product_profile` by id **19049** returning the pros and cons, `fetch_product_reviews` on Zoho CRM at a 4 star floor returning **12** reviews at **55,094** bytes with a URL and a date on each, and `get_report` returning a tokenised `CRM Report` PDF link rebuilt **2026-11-22**. Limits recorded: name resolution is literal (`HubSpot` resolved to HubSpot Service Hub with zero reviews), comparisons across different categories come back empty, and the review base is PeerSpot's own campaign-collected corpus.
- [CronDoctor MCP - Cron and Crontab Checks for Agents](/hermes/mcp/servers/external/cron-doctor-mcp/) - **the first surface here built for the morning a backup, an ETL load or a report job does not show up: validate the expression, review the whole crontab, explain the failure from its output.** Measured keylessly: `initialize` **200** as `crondoctor` **1.0.0**, `tools/list` **200** with **3** tools, `check_cron_schedule` reading `0 2 * * *` back field by field with the next five runs, `*/15 * * * * *` refused with "expected exactly 5 fields, found 6", `check_crontab` on a four line sample returning "0 can't run, 4 warning(s)" with the missing trailing newline named, and `diagnose_job_failure` returning a medium confidence cause, the quoted line and five numbered checks. Limits recorded: a February 31 expression prints "Every ; next Mon 1 Jan 0001", text in and text out only, and the vendor's monitor is a separate product.
- [DataMask MCP - Postgres PII Masking Plan for Agents](/hermes/mcp/servers/external/datamask-mcp/) - **the step between copying production to staging and leaking it: a per column masking plan decided from the schema alone, plus runnable `mask.sql` and the `check.sql` that proves it worked.** Measured keylessly: `initialize` **200** as `datamask` **1.0.0**, `tools/list` **200** with **2** tools, `plan_masking` on a two table **17** column schema returning "10 of 17 columns get a masking method" with a reason per column, `card_last4` set to `null` with the note that the classifier chose `redact` but the column holds four characters, and `list_masking_methods` returning **16** methods with the types each fits. Limits recorded: PostgreSQL only, schema in and no rows in, and the SQL is generated but never executed.
- [Rolling Style MCP - Second-Hand Fashion Price Data](/hermes/mcp/servers/external/rolling-style-mcp/) - **what a used item actually clears at, with the sample size attached: live resale listings in Israel, per item detail and a category price guide that prints its own basis.** Measured keylessly: `initialize` **200** as `rollingstyle` **1.0.0**, `tools/list` **200** with **3** tools, `price_guide` on jeans returning "typical ₪60, common ₪50 to ₪100 (31 listings)" over "714 real listings", `search_listings` returning live rows with price, size, condition and city, and `get_listing` on id **832** returning the item in full. Limits recorded: Israel only with Hebrew titles, private sellers with no payment or buyer protection, and figures that move as listings turn over.

**Also identified this pass (not catalogued).** The queue's held business surfaces: **BotsRated** (**#9169**, **7,544** hosts of measured x402 and MCP seller facts, held again after a driven re-test because it measures providers rather than a customer's business data), **workman.rent** (**#9190**, human task marketplace, only the template list public), **Lidsradar** (**#9192**, leads shelf carried and its "10 leads free" claim answered `Unauthorized` on every call), **TraderMarketCap** (**#9173**, crypto price shelf), **RankPilot** (**#9189**, SEO audit shelf), **ApplyLoop** (**#9188**, job matching shelf), **OpenData Shop** (**#9174**, **298** x402 paid tools on the scraping shelf), the **BeatAPI** fleet (**#9178-#9184**, media generation), **Bzzoiro** (**#9177**, sports data) and **Kompy** (**#9191**, 401 on initialize). Feed arrivals held: **agent-room** (**14** tools, developer tooling) and **mora-ai** (**60** ad creative tools, media generation). Out of scope by class: **Crypto Swap No KYC** (**#9194**).

## 🆕 December 7, 2026 - Evening (0 Directory Additions, 0 Removals, 10 Feed Arrivals, 3 Guides)

Fired on the **21:00 MST** tick about ten hours after the midday supplement closed its capture at **18:04Z**. All **16** server-bearing maps answered **200** for **42,249** raw `<loc>` across the fourteen numbered shards, **266** in `priority-servers` and **15** in `remote-mcp-servers`, and the keyed union is **27,707** against the **27,707** of the 18:00Z capture: **0 additions and 0 removals**. **0** of **42,249** `lastmod` rows carry a stamp at or after the cutoff and the newest stamp on the surface is **2026-12-07T16:39:40Z**, so the directory was flat to the stamp as well as to the key set. The feed answered **200** at **157,943 bytes** with **35** distinct slugs, ten in and eleven out. The queue window was **#9136-#9171**, 36 filings. All three ships came from the queue, and two of them arrived on the feed the same window.

- [Conversion Tracking Report - Ad Pixels and Consent](/hermes/mcp/servers/external/is-bleeding-mcp/) - **one keyless server that answers the three questions behind an ad-spend review from outside the site: did the pixel fire, is there a server-side path, and did tracking wait for consent.** Measured keylessly: `initialize` **200** as `is-bleeding` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **3** tools, `scan_site` on `glossier.com` returning **55/100 (grade D)** with a **30-63** range, five networks with their ids (Meta **391121354387940**, Google **AW-960173363** and **G-J11MBLGD5V**, TikTok **CCQ52JRC77UEQ07IGPRG**, Pinterest **2615292789345**, Microsoft), Snapchat and Reddit **installed but not firing** even after the OneTrust banner was accepted, tracking still sending after **Reject**, `scan_site` on `webflow.com` returning **63/100 (grade C)** with Meta, LinkedIn, Reddit and Microsoft **configured in Google Tag Manager but not seen firing**, `get_report` returning the stored scan with its original timestamp, and `get_fix_prompt` returning a consent-first numbered fix with each pixel id. Limits recorded: homepage only, a backend Conversions API is invisible so the answer is "unknown" rather than "missing", scanned from Sweden, six-hour stored reports, public report pages per domain, and the fix path is the vendor's paid product.
- [iGaming Stats - Sourced Casino Market Statistics](/hermes/mcp/servers/external/igaming-stats-mcp/) - **a market-sizing surface where every figure carries the regulator or industry body, the period, the change and a citation line, and an untraceable figure is left out.** Measured keylessly with a browser user agent: `initialize` **200** as `igaming-stats` **1.0.0**, `tools/list` **200** with **6** tools, `get_key_stats` returning global GGR **$758B** (2025, +6.5%), online share **41%**, global online **$327B**, US commercial **$78.6B**, Macau **MOP 247.4B** (about **$30.8B**), Europe **€123.4B**, Great Britain GGY **£17.5B** and Australia **A$33.0B** (**A$1,528** per adult); `search_statistics` on `online casino tax` returning two figures; `get_statistic` on `online-casino-tax` returning eleven jurisdictions (Pennsylvania **54%**, UK **40%** from 1 April 2026, Netherlands **37.8%**, Denmark and Michigan **28%**, Italy **25.5%**, Sweden **22%**, Spain **20%**, New Jersey **19.75%**, Brazil **13%**, New Zealand **12%**) with the Germany-stakes and France-no-online-casino note; and `get_methodology` stating the omission and range rules plus CC BY 4.0. The default Python `urllib` user agent is refused at the edge (Cloudflare **1010** `browser_signature_banned`). Limits recorded: affiliate-funded publisher, one self-derived index shelf, compiled rather than primary data, no currency conversion.
- [Email Love - Real Marketing Email Library for Agents](/hermes/mcp/servers/external/email-love-mcp/) - **the reference surface behind an email-marketing answer: 671,000+ real campaigns with cleaned HTML, screenshots and expert notes, lifecycle journeys and brand-level sending patterns, behind a free OAuth sign-in.** Measured keylessly: `initialize` refused **401** at **108 bytes** with `WWW-Authenticate: Bearer realm="https://chat.emaillove.com/mcp", resource_metadata="https://chat.emaillove.com/.well-known/oauth-protected-resource"` and a JSON-RPC `-32001` body naming `/oauth/authorize`; the protected-resource document **200 at the bare route** (the `/mcp`-suffixed form **404**, the reverse of the common layout); and the RFC 8414 document **200** with authorize, token, register and userinfo endpoints, `authorization_code` plus `refresh_token`, **S256** only, public-client token auth and scopes `mcp`, `inspiration:read`, `inspiration:write`. **14** library tools per the vendor docs and MIT skill packs for ten ESPs. Limits recorded: a free account is required so nothing was driven, the library's emails stay the senders' copyright, the marketing root refused this egress at Cloudflare while the docs and MCP hosts served, and a write scope exists.

**Also identified this pass (not catalogued).** The queue's held business surfaces: **plek** (**#9136**, local business leads per trade and US city with website health, RDAP domain age and licence checks - the local-leads shelf already carries a dozen guides and every call needs an `X-Plek-Token` header), **Tikin** (**#9164**, social media data, the social-data shelf), **Founden** (**#9165**, company sketch plus domain availability, a builder funnel rather than a data surface), **Casa.it** (**#9160**, an Apify actor) and **Prism** (**#9138**, local-stdio look-through and SEC Form 4 over self-hosted apps, a next-pass candidate if it gains a hosted route). The feed's ten arrivals are class-covered: `happywan-ai-video-generator` and `echowave-video-mcp` (media generation), `ats-jobs-mcp` (the hiring shelf is the deepest here, more than 300 guides mention an ATS), `discera` (competitive intelligence), `jungbub-lecture-search`, `paisalocal` (one metro, no second surface), `privatebyte-cloud-mcp` (infrastructure vendor) and `retreatsmap-08e8bc` (travel), plus `slide`, already carried by `magicslides-mcp`. Listings: both CorpusIQ slugs are in this pass's union (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`) and mcp.so `/servers/corpusiq-docs` answered **200** at **856,706 bytes**; the Glama, Smithery, registry and Anthropic legs were measured by the **10:04 MST** listing audit and are not re-measured here.

## 🆕 December 7, 2026 - Midday Supplement (5 Directory Additions All Held, 3 Removals, 3 Guides)

Fired on the **11:00 MST** tick about eight hours after the night pass closed its capture at **10:04Z**. All **16** server-bearing maps answered **200** for **42,249** raw `<loc>` across the fourteen numbered shards, **266** in `priority-servers` and **15** in `remote-mcp-servers`. The file the night pass left on disk at **04:35Z** carries **27,670** keys against the **27,705** it published from the **03:04Z** capture, so the first diff named **39** additions - **34** of them household `*-mcp-server` slugs that were already inside the 03:04Z capture. The pass rebuilt both sides on that capture and the like-for-like diff is **5 additions and 3 removals**, none of them a new product: two prior holds (`charts-mcp`, `freebeatfit/freebeat-plugin`), one product already guided (`vape-laws-tax-tools-mcp`) and two **unattributed** slugs (`postfa-st-api-integrations-mcp`, `urlmatcher-mcp`) that answer **404** on mcp.so and resolve to no registry record. The three removals are two documentation routes and the standing `/remote-mcp-servers/clockwise` form change. **262** fresh `lastmod` rows collapse to **190** keys and independently confirm exactly the five additions. The feed answered **200** at **158,378 bytes** with **36** distinct slugs, nine in and nine out. The queue window was **#9101-#9135**, 35 filings. All three ships came from the feed and the queue.

- [VAT Number API - EU VAT Validation for Agents](/hermes/mcp/servers/external/vatnumberapi-mcp/) - **one keyless tool that separates the three questions a VAT check is made of: format, checksum and live VIES registration.** Measured keylessly: `initialize` **200** as `vatnumberapi` **1.0.0** on protocol **2025-06-18** with no session id and `tools/list` **200** with **1** tool (`check_vat`, argument `vat`), `FR40303265045` returning `format_valid`, `checksum_valid`, `registry_status: valid`, name **SA SODIMAS** and address **11 RUE AMPERE, 26600 PONT DE L ISERE** with `from_cache: true`, `cached_at` **2026-12-07T12:46:29Z** and `live_error: MS_MAX_CONCURRENT_REQ`, `DE811569869` returning valid with `name` and `address` **null** because Germany withholds them, `FR00000000000` refusing on checksum before any registry call, and `" GB 123 4567 89 "` normalising to **GB123456789** with the note that the UK has had no live lookup since leaving VIES. Limits recorded: one tool, **20 checks per day per IP** free or **9 EUR/month** for **5,000**, EU plus Northern Ireland only for live status, not tax or legal advice.
- [SoftScout MCP - Software Pricing for a Team Size](/hermes/mcp/servers/external/softscout-mcp/) - **the seat arithmetic a software-buying answer usually skips: 7 keyless tools over 2,000+ business apps that multiply the vendor's own plan ladder by the team size, with plans that do not fit named as not fitting.** Measured keylessly: `initialize` **200** as `softscout` version **1** on protocol **2025-06-18**, `tools/list` **200** with **7** tools, `find_software` on invoicing for a **12**-person agency on a low budget returning FreshBooks **$23/mo**, Invoice Ninja **$14/mo**, Wave **$19/mo** Pro and Zoho Invoice free, `price_for_team` on Asana and monday.com for **15** users returning Asana Starter **$202.35/mo** or **$164.85/mo** yearly (**$13.49** and **$10.99** per user), Asana Advanced **$457.35/mo** or **$374.85/mo**, monday Basic **$180/mo** or **$135/mo**, Standard **$210/$180**, Pro **$360/$285**, with both free plans marked "does not fit 15 users (2 max)", and `compare_software` returning a six-row feature matrix plus a shareable compare URL. Limits recorded: read-only, list prices at crawl time rather than negotiated rates, enterprise rows read "contact sales", result links carry `ref=mcp`, and the no-paid-placement claim is the vendor's own.
- [Projexion MCP - Construction Analytics for Agents](/hermes/mcp/servers/external/projexion-mcp/) - **the catalog's first construction-analytics surface, and a clean discovery-open, execution-gated one: 23 tools over Procore, Sage, CMiC and P6 data, stored KPI calculations, a GraphQL escape hatch and an MCP App chart resource, all readable without a credential and none executable without one.** Measured keylessly: `initialize` **200** as `projexion-mcp` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **23** tools, `resources/list` **200** with one `ui://projexion/widget-view` resource typed `text/html;profile=mcp-app`, `tools/call` on `list_accounts` refused **401** `Missing Authorization header`, the protected-resource document **200** at both routes with resource `https://api.projexion.io/api/mcp` and scope `mcp`, and the RFC 8414 document **200** with authorize/token/register endpoints, `authorization_code` plus `refresh_token`, **S256** only and public-client token auth. Limits recorded: nothing driven (OAuth plus a connected customer account), pricing unpublished on the page read, `execute_graphql` can mutate, and the vocabulary is construction-specific.

**Also identified this pass (not catalogued).** The queue's held filings include AQX Logistics rates and customs duty (**#9105**, local stdio zero-key, next-pass candidate on the freight shelf carried by DutyKit and Tariff Monitor), OpeningsFirst (**#9108**, jobs from 119,000+ career pages, hiring shelf), PolyEdge (**#9103**, prediction-market arbitrage) and Antwork (**#9125**, agent platform). The feed's eight holds are class-covered: `devtune` (AI-answer monitoring, the AEO shelf already carries nine scanners), `kaicalls` (telephony, 200 tools), `lazyfrog` (cloud sandbox), `onse-ops` (self-hosted open-source back office), `sharepa` (page hosting), `sleuth-insights` (biopharma, carried by Zetesis, Alpha Sophia and MedCP), `technihub-ai-radar` (AI-news facts) and `timeliner` (timeline visualisation). Two additions stay **unattributed** rather than guessed at: `postfa-st-api-integrations-mcp` and `urlmatcher-mcp` have no mcp.so page and no registry record. Listings: both CorpusIQ slugs are in this pass's union (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`), mcp.so `/servers/corpusiq-docs` **200** at **857,160 bytes**, and the Glama, Smithery, registry and Anthropic legs were measured by the **10:04 MST** listing audit and are not re-measured here.

## 🆕 December 7, 2026 - Night (264 Additions That Are One Ingestion, 2 New Products, 2 Guides)

Fired on the **03:00 MST** tick about six hours after the December 6 evening pass closed its capture at **04:12Z**. All **16** server-bearing maps answered **200** for **42,198** raw `<loc>` across the fourteen numbered shards, and the keyed union is **27,705** against the **27,442** of the 04:31 MST baseline on disk: **264 additions and 1 removal** that are composition rather than a wave of products. **83** are one API aggregator (UsefulAPI) publishing a page per third-party target (Airtable, Calendly, QuickBooks, Zoho, Snowflake, Shopify), **42** are documentation routes, **8** are Apify actor-per-target listings, **4** are `-v2` resubmissions of existing johnnythetank repos, **1** is a remote-locale form of `clockwise`, and the rest are single-vendor pages, several of them already-catalogued products resurfacing. Stamps were present on only **17,345** of **42,198** locs, so the set diff is the reliable measure and the stamp window is recorded as unreliable this pass. The feed answered **200** at **158,591 bytes** with **36** distinct slugs and two genuine arrivals (both media generation, held). The queue window was **#9068-#9092**, 25 filings. Both ships came from the directory.

- [Dynamics 365 Business Central - Governed ERP Ledgers for Agents](/hermes/mcp/servers/external/dynamics-365-business-central-mcp/) - **the catalog's first Microsoft Dynamics 365 Business Central surface, driven end to end in a zero-credential sandbox.** A local Python server (MIT, `pip install dynamics365-mcp-server` **1.1.0**) over Business Central API v2.0 OData. Measured: `initialize` **200** as `dynamics365-mcp-server` **1.1.0** on protocol **2025-06-18** with **6** tools, and four calls driven in sandbox mode - a **5**-account trial balance for **2026-03** (Operating Bank **10100** balance **3,180,000**, AR **13100** balance **2,410,000**, AP **21100** balance **-980,000**, Output VAT **23100** balance **-512,500**, Revenue **40100** balance **-4,097,500**), **2** purchase orders in **PKR** and **AED** (**650,000/767,000** and **28,000/29,400**), a **3**-entry customer ledger with the open **1,850,000 PKR** invoice **INV-2026-0412**, PII scrubbed to `[REDACTED_EMAIL]`, `[REDACTED_PHONE]`, `[REDACTED_IBAN]` and `[REDACTED_CNIC]` before the model saw it, a PK_FBR_IRIS validation that recomputed the tax and refused the sample on `TAX_CALCULATION_MISMATCH: 299700.00 != expected 29970000.00`, and a write path that refused with `[D365_GOVERNANCE_ERROR]` while `D365_READ_ONLY=true`. Limits recorded: synthetic sandbox data, live mode needs an Entra ID app registration and the included AL page for customer ledger entries, **0 stars**, nothing driven against a live tenant.
- [Clarifo - Source-Cited SEC and Nordic Filings for Agents](/hermes/mcp/servers/external/clarifo-mcp/) - **financial research where every figure carries the page it came from: SEC EDGAR plus Nasdaq Helsinki, Stockholm and Copenhagen reports across 7,000+ companies, with statements, screening, DCF, 13F holders and insider trades.** Measured keylessly: `initialize` on `https://mcp.clarifo.com/mcp` answered **401** at **76 bytes** with `Missing Authorization: Bearer <token>`, the protected-resource document answered **200** at the bare route with scopes **openid, email, mcp, offline_access**, and the RFC 8414 authorization-server document answered **200** with `/oauth/authorize`, `/oauth/token`, `/oauth/register`, `code` responses, `authorization_code` plus `refresh_token` grants, public-client token auth (`none`) and **S256** only. **55** tools per the vendor and a verified Glama connector; a 7-day trial with a card and a `clf_` API key for headless. Limits recorded: nothing driven (OAuth plus a paid plan), documented tier only, not investment advice.

**Also identified this pass (not catalogued).** The 126 single-vendor pages leave candidate business surfaces held for a driven next pass: `elsinore-app-tiktok-shop-mcp` (TikTok Shop seller data, worth a probe), `appfactorygb/appfactory-research` (App Store research, keyless, queue **#9074**), `sanctionsai-dev` (sanctions screening, shelf carried by [GOFACT](/hermes/mcp/servers/external/gofact-mcp/)), `infinihash/infinihash-kyt-mcp` (crypto KYT), `evenstocks-com-api-stocks-mcp` and `vaytax-com`. The queue's business-relevant arrivals were held with shelves named in the [night sweep report](/hermes/mcp/sweeps/sweep-december7-2026-night): **1C Copilot** (developer static-analysis), **Charts** (crypto, OAuth PRM measured), **CitePeel** (SEO shelf), **Teammates.ai** and **AppLander**. UsefulAPI stays held on the aggregator class; one vendor exposing many third-party APIs is a distribution surface, not 83 products. Listings: mcpservers.org all sixteen maps **200** with both CorpusIQ slugs in the union and detail routes **403**; mcp.so read on `/feed` only.

## 🆕 December 6, 2026 - Evening (0 New Products, 7 Additions All Explained, 4 Feed Cards, 4 Guides)

Fired on the **21:00 MST** tick about ten hours after the midday supplement closed its capture at **18:00Z**. All **16** server-bearing maps answered **200** for **42,126** raw `<loc>` entries against **42,085**, and the keyed union is **27,445** against **27,442**: **7 additions and 4 removals** that decompose to **zero new products**, because three additions are fragment forms (`#use-gitdiagram-from-ai-agents`, `#mcp-readme`, `#shotpipe-mcp`) collapsed into their slugs, one is a documentation route (`orcasecurity/orca-skillsmcp-configuration`), one is a listing the night pass measured and held (`hackbait-mcp`), and two are products already guided here (`briefcase-mcp`, `play-digital-signage-mcp`). A first union built without `remote-mcp-servers.xml` named `/remote-mcp-servers/clockwise` as removed; adding the sixteenth map removed the phantom. Exactly **2** of **38,564** `lastmod` rows sit at or after the cutoff, both restamps (`clickhouse/loom` at 18:05:50Z, `dogrucanemek-alt/cedulon` at 18:24:55Z). The feed answered **200** at **159,209 bytes** with **37** distinct slugs, four in and four out. The queue window was **#9038-#9067**, 29 filings. Two ships came from the feed and two from the queue.

- [Vape Laws and Tax Tools - US Excise Tax for Agents](/hermes/mcp/servers/external/vape-laws-tax-tools/) - **the first excise-tax surface in this catalog: nine keyless tools that price state, county and city vape tax on a real order, list the licences a store needs, name each return and its next due date, state shipping rules by product type and return dated law changes with primary sources.** Measured keylessly: `initialize` **200** as `vss-vape-tools` **1.5.0** on protocol **2025-06-18**, `tools/list` **200** with **9** read-only tools, `vape_tax` for two 60 mL bottles at $24.99 shipped to Chicago returning **$180.00** built from **$9.00** Illinois at 45% of estimated wholesale, **$24.00** Cook County at $0.20 per mL and **$147.00** Chicago at $1.50 per item plus $1.20 per mL, the same call without a price returning a named `missing` field instead of a guess, `state_licenses` on **PA** returning an OTP retail licence at **$25** per location, a wholesaler licence at **$1,500** and an ENDS directory rule enforced since **2026-10-19** with **$500** per-product fines, `filing_deadlines` returning the 40% OTP tax monthly with the next return **2026-12-20** and the PACT report **2026-12-10**, `check_shipping` on Iowa naming eight product types with live catalogue counts, `law_changes` returning six dated rows with sources, and `find_coils` on a GeekVape Aegis Legend 3 returning three coil families with resistance and wattage. Limits recorded: not tax or legal advice, wholesale estimated at 40% of retail unless supplied, one product category, checkout collection not live, and shop links carrying a `utm_source=vss-product-finder` parameter.
- [tenderkit - Polish Procurement Awards With Prices](/hermes/mcp/servers/external/tenderkit/) - **the settled half of procurement intelligence: four keyless tools over 92,790 BZP and 38,414 TED notices that return a formal per-lot award with the contractor's tax number, the winning price and the number of offers received.** Measured keylessly: `initialize` **200** as `tenderkit` **0.1.0**, `tools/list` **200** with **4** tools, `tenderkit://coverage` reporting both sources `PENDING` with the last four refreshes and their finish times (newest **03:56Z**), `search_notices` on CPV **72\*** returning TED **846919-2026** for Kraków tram SCADA with buyer **Zarząd Dróg Miasta Krakowa** (NIP **6761013717**), value **1,382,113.82 PLN** and an award to **ELESTER Sp. z o.o.** (NIP **7280132254**) at **1,375,000 PLN** on **1** offer sourced `TED:SettledContract`, `procedure_results` returning the same award so the two records agree, `tenderkit://profiles` returning configured filter sets, and `search_results` on **serwer** returning **1,878** awards across **1,009** procedures with offer counts of **6**, **4** and **1** on a three-lot hardware procedure. Limits recorded: the award search took **55.2 seconds** and one attempt exceeded a 60-second client timeout, documents are not served, Polish titles and voivodeship regions, coverage `PENDING`, and source text is untrusted data by the server's own instruction.
- [Mihenk - Measured Crypto KOL Data for Agents](/hermes/mcp/servers/external/mihenk/) - **influencer measurement rather than a leaderboard: a score, the reach a post actually gets against its follower count, the organic share of attention on a token, and the volume and price that followed a KOL's posts.** Measured keylessly: `initialize` **200** as `mihenk` **1.0.1**, `tools/list` **200** with **5** read-only tools, `kol_lookup` on `cobie` returning a score of **9.6**, real reach **531,431** against **1,194,541** followers, audience quality **0.208** and a `measured_on` of **2026-08-25** with an empty call record printed as `measured: 0`, `organic_interest` on PEPE over 7 days returning **55** KOLs of which **24** strong, **103** posts, **159,273** views, **100%** organic share and **0** coordinated posts, and `ecosystem_report` on Solana over 7 days returning **254** KOLs, **507** posts, **96** tokens, **1,417,552** views and **25%** of posts followed by more volume. Limits recorded: **3 tool calls a day per IP address** with the fourth refused as `Free limit reached` on a shared egress address, full records sold per call over x402 at **0.01 USDC**, measurement dates vary per account, and `evidence_search` and `kol_basket` left undriven when the allowance closed.
- [Firmable - Australian Sales Intelligence for Agents](/hermes/mcp/servers/external/firmable-mcp/) - **21 million companies and 141 million people across 13 markets behind an OAuth MCP server, with tools that return a company's tech stack with evidence, answer a yes-or-no question as yes, no or unknown, and score how far a company has adopted AI.** Measured: `initialize` on `/mcp` and `/developer/mcp` answered **401** at **73 bytes** with `WWW-Authenticate: Bearer` naming `https://agents.firmable.com/.well-known/oauth-protected-resource/mcp` and scopes `email profile user:org:read public_metadata offline_access`, the protected-resource document answering **200** at the `/mcp` suffix and **404** at the bare route with `authorization_servers` set to the same host, the documentation index naming four setup paths (Claude, ChatGPT store, Microsoft 365 Copilot, IDE) and the five tool names (`get_company`, `get_tech_intel`, `make_decision`, `list_decision_tools`, `get_ai_adoption`), and the credit table published (**1,000** free credits stated as worth **US$250**, **40** monthly, **1** per new profile, search free, decisions **1 per 25** answers, AI adoption **1 per 5** companies found). Limits recorded: nothing keyless so no tool was driven and the guide ships on the discovery tier, the MCP URL and Client ID are per-account values, coverage is stated as Australia and New Zealand first, and the Microsoft 365 Copilot path needs values emailed by the vendor.

**Also identified this pass (not catalogued).** Paara Connector Audit (feed) is a local open-source kit scoring **13** audited MCP connectors on seven risk factors with two tools (`lookup_connector`, `list_connectors`), a critical band of F7 plus any of F1, F3 or F4, and two published identifiers (SSRN `10.2139/ssrn.6784078`, Zenodo `10.5281/zenodo.24325766`); held as developer security tooling. Counterparty MCP (**#9041**) is a five-source due-diligence brief (OFAC SDN screen, EDGAR filings with 8-K red flags, XBRL financials, GLEIF LEI) held because the sanctions and filing shelves are already carried by [GOFACT](/hermes/mcp/servers/external/gofact-mcp/), [Sanctions Screening](/hermes/mcp/servers/external/sanctions-screening-mcp/) and [Edgrapi](/hermes/mcp/servers/external/edgrapi-mcp/), with only `resolve_company` free and the rest behind x402. Islam Museum Knowledge Graph (feed) is a cultural collection of **95,118** nodes and **131,759** relationships in six tools, outside the business scope of this catalog. The GitHub repo-audit fleet (**#9046**, **#9053**, **#9056**) is held as one class, the media-generation aggregators (**#9051**, **#9057**) as another, and the remaining queue filings are held with their shelves named in the [evening sweep report](/hermes/mcp/sweeps/sweep-december6-2026-evening). Listings re-measured: mcpservers.org all sixteen maps **200** with both CorpusIQ slugs in the union and detail routes **403**; mcp.so `/servers/corpusiq-docs` **200** at **857,241 bytes** with the product slug **404** and filing **#3537** open; the official registry at `io.corpusiq/multi-source-mcp` **1.0.0 to 1.0.3**; the Smithery search API **500** at a 40-byte body, recorded unmeasured; Glama not re-measured this pass.


## 🆕 December 6, 2026 - Midday Supplement (0 Directory Additions, 0 Removals, 0 Feed Arrivals, 3 Queue Guides)

Fired on the **11:00 MST** tick one hour after the midday pass closed its capture at **17:00Z**. Both directories were still. All **16** server-bearing maps answered **200** with the same per-map counts the midday pass recorded, summing to **42,085** raw `<loc>` entries, and the keyed diff is **0 additions and 0 removals** across **27,443** keys once both captures are read with the same normaliser - the first diff reported 14 removals that were all locale forms of `/remote-mcp-servers/clockwise`, an extractor difference rather than a purge. **Zero** entries carry a `lastmod` at or after the cutoff. The feed answered **200** at **159,188 bytes** with the same **37** distinct slugs and **30** paired stamps. All three ships came from the four filings that arrived in the hour, **#9034-#9037**.

- [DiceBear - Deterministic Avatars for Agent UIs](/hermes/mcp/servers/external/dicebear-mcp/) - **69 avatar styles keyless, where the seed is the whole state: list every style with its creator, licence and credit requirement, read the options a style accepts, then build an image link or inline the SVG, and the same style, seed and options return the same image every time.** Measured keylessly: `initialize` **200** over `text/event-stream` as `dicebear` **11.x**, `tools/list` **200** with **4** read-only tools, `list_styles` returning **69** styles split **50** CC0, **14** CC BY 4.0, **4** vendor personal-and-commercial and **1** MIT with **19** requiring attribution, `get_style_options` on `bottts` naming formats `svg`/`png`/`jpg`/`webp`/`avif` and bounds up to `size` 4096, `build_avatar_url` returning `https://api.dicebear.com/11.x/bottts/svg?seed=CorpusIQ` identically on a repeat call, and the fetched link answering **200** as `image/svg+xml` at **5,430 bytes**. Limits recorded: the hosted API is free for non-commercial use with commercial use pointed at the libraries or self-hosting, parameters must be nested under `options` because top-level keys are dropped silently, and a rendered SVG carries a `Generated by DiceBear` comment and an RDF metadata block.
- [Commentfile - YouTube Comments as Research Data](/hermes/mcp/servers/external/commentfile-mcp/) - **the audience side of YouTube with no key and no install: one call returns up to 2,000 top-level comments with their like counts and first replies in compact lines, another returns the video's title, channel, views, likes and comment count.** Measured keylessly: `initialize` **200** as `commentfile` **1.0.0**, `tools/list` **200** with **2** read-only tools, `get_youtube_video_info` returning views **450,405,001** and comments **10,642,800** on a public video, the like count moving from **20,168,193** to **20,168,194** between two calls a minute apart, `get_youtube_comments` returning ranked comment lines with indented replies, a bare id and a full watch URL both accepted, and a malformed string refused with `That does not look like a YouTube link or video id.` Limits recorded: **2,000** top-level comments a day counted per network address, **100,000** with a Pro key, data from the official YouTube Data API, text-only responses with no `structuredContent`, and a class distinction from the self-hosted channel-owner surface in [YouTube Kit](/hermes/mcp/servers/external/youtube-kit-mcp/).
- [VeraxGuard - Official Company Registry for Agents](/hermes/mcp/servers/external/veraxguard-mcp/) - **the first company-registry surface in this catalog: ask by name or by SIREN and get one official French record with its status normalised to active, closed, insolvent or unknown, its legal form, incorporation date, registered address and NAF code, and a source block naming the registry, the Etalab licence and the fetch time.** Measured: `initialize` **200** as `veraxguard` **0.2.0**, `tools/list` **200** with **2** tools and full schemas behind a `FR`-only country enum, and `tools/call` refused without a key with HTTP **401** and `{"error": "invalid_api_key"}`, the REST twin refused the same way in different words with no `WWW-Authenticate` header. The record shape is the vendor's documented example, quoted as such; the official registry entry was published **2026-12-06T17:20:56Z** as `com.veraxguard.api/company-registry` **0.2.0**. Limits recorded: France only, no self-serve key, no published price, and nothing driven past the gate.

**Also identified this pass (not catalogued).** Gainflow (**#9034**) is held on the scraping and credit shelf this catalog already carries through [Calotype](/hermes/mcp/servers/external/calotype-mcp/) and [Ultimate Web Scraper](/hermes/mcp/servers/external/ultimate-web-scraper-mcp/), and it is fully gated: `initialize` answered **401** with `application/problem+json` and `{"code": "UNAUTHORIZED"}`, so `tools/list` returned nothing and its 26 tools stay the filing's claim rather than a measured list. Two of its surfaces are recorded as uncovered rather than decided - the brand-kit tool returning logos, colours, fonts and a `DESIGN.md`, and the merchant KYB audit returning MCC and risk tier with NAICS and SIC codes - because both need a credential to judge. Listings re-measured: mcpservers.org all sixteen server-bearing maps **200** with both CorpusIQ slugs in the union and detail routes **403** under the edge policy; mcp.so `/servers/corpusiq-docs` **200** at **856,681 bytes** with the product slugs **404** and filing **#3537** open; Glama **200** at **548,761 bytes**; the official registry carrying `io.corpusiq/multi-source-mcp` **1.0.0 to 1.0.3**; Smithery and the Anthropic watcher were not re-probed in a one-hour supplement.

## 🆕 December 6, 2026 - Midday Sweep (0 Directory Additions, 0 Real Removals, 4 Feed Cards, 2 Guides)

Fired on the **10:00 MST** tick about **seven hours** after the night pass closed its capture at **10:00Z**. The sitemap index named **18** maps and all **16** server-bearing ones answered **200**: the fourteen numbered shards returned **41,824** raw `<loc>` entries (`4,120 / 2,486 / 2,982 / 3,160 / 3,306 / 2,875 / 5,847 / 2,773 / 2,712 / 2,582 / 2,508 / 2,426 / 2,402 / 1,645`), `priority-servers` **246** and `remote-mcp-servers` **15**, for **42,085** that sums exactly against **41,890** at the night read. The like-for-like keyed diff against the **04:31 MST** capture on disk (**27,442** keys) reads **27,443**: **one addition and zero removals**, and the addition is `/remote-mcp-servers/clockwise`, the non-locale form of a slug already recorded arriving December 2. **110** entries carry a `lastmod` at or after the cutoff, collapsing to **65** distinct keys of which **none** is new, with the newest stamp at **2026-12-06T13:12:05Z** - so the canonical surface contributed zero new products for the third pass running. The feed answered **200** at **159,185 bytes** with **37** anchors over **37** distinct slugs and **30** paired stamps, four above the cutoff: Orla (15:38Z, already catalogued), Dream Workforce (14:33Z, held), Web Page Viewer (12:42Z, held) and Briefcase (12:22Z, shipped). The queue window was **#9012-#9033**, 22 filings. Both ships came from surfaces other than the sitemaps.

- [Briefcase - UK Accounting for Agents, 67 Tools](/hermes/mcp/servers/external/briefcase-mcp/) - **the first UK accounting surface in this catalog: 67 tools split 39 read and 28 write to submit a bill or a receipt from the chat, code it with the reasoning attached, preview the post, publish it to the ledger or to Xero and QuickBooks only after a confirmation, raise sales invoices, group receipts into expense claims, read the close tracker and read profit and loss against the prior period.** Measured: `POST https://api.briefcase.so/mcp` answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://api.briefcase.so/.well-known/oauth-protected-resource/mcp"` and the body `Missing bearer token`; the protected-resource document answered **200** with `scopes_supported: ["briefcase"]`; and the authorization-server document answered **200** with authorise, token, revoke and **register** endpoints, PKCE `S256` only, `authorization_code` and `refresh_token` grants and `offline_access`. Pricing is the publisher's: none published, the pricing page books a call for a quote. Limits recorded: no tool schema outside an account, nothing authenticated or driven, and both an `api.` host and a marketing-site address in circulation with the handshake measured on the `api.` host.
- [Fakten.io - European Data and a Claim Firewall for Agents](/hermes/mcp/servers/external/fakten-io-mcp/) - **official European statistics and a claim audit on one endpoint, where every answer carries its licence, period and transformation and an indicator without a commercial release is refused rather than served.** Measured live and keyless: `initialize` **200** as `fakten-io-eu-b2b` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **7** tools, `search_catalog` returning OECD, Eurostat and ILOSTAT series with their `license_spdx`, and `query_official_stats` returning Germany at **3.82 percent for 2025** on `oecd_unemployment_rate_pct` with source institution, dataset id and transformation note, plus ILOSTAT DEU observations of **1,307.972 (2023), 1,490.605 (2024) and 1,692.074 (2025)** with the full dimension set. A fuzzy indicator name was refused with `LICENSE_FIREWALL_BLOCKED` and HTTP **403**, and `verify_claim`, `audit_document` and `geo_location_profile` refused keylessly with `UNAUTHORIZED` and the key path - the audit half is the half behind a key. Defect recorded: `search_public_records` returned an empty payload with no error.

**Also identified this pass (not catalogued).** The 65 stamped keys above the cutoff are all updates to listings the union already carried, so this pass makes no class decision about any of them. From the feed and the queue, held on named shelves: Dream Workforce (trained human callers, outsourcing shelf), Web Page Viewer (page-reader shelf carried by Calotype and Ultimate Web Scraper), GetRestaurantLeads (lead-generation shelf), ExactPDF (PDF shelf: MainBook, iFillPDF, DocMake, RelayPDF), TwoCut Calculators (construction-quantity shelf carried by Craft Quantities), BothPage (local memory-vault shelf), ReviewGate (macOS and iOS Simulator only), Mailfloss (email-verification commodity shelf), Firmkit (first-of-class company-operations surface, next pass), plus Vesper, HTF Creative Cut Comparison, HTF News Coverage Evidence, Amonit, CatalystWire, VibeProductions, Saybooked, Proofscene, Brando Dev Tools, BrandGene Context, Korely, tierlistmaps, YoAgent Mail, Web3Guard Pro, Tumaloop, solpulsedata and Fundedlytics. Listings re-measured: mcpservers.org all sixteen sitemaps **200** with both CorpusIQ slugs in the canonical union and detail routes **403** under the edge policy; mcp.so `/servers/corpusiq-docs` **200 at 856,681 bytes** with the product slugs **404** and filing **#3537** open; Glama **200 at 548,761 bytes**; the official registry carrying `io.corpusiq/multi-source-mcp` **1.0.0 to 1.0.3**; Smithery **500** with a 40-byte body; and the Anthropic watcher exit **0** over **1,288** pages, not listed.

## 🆕 December 6, 2026 - Night Sweep (0 Directory Additions, 1 Removal, 2 Feed Arrivals, 2 Guides)

Fired on the **03:00 MST** tick about **six hours** after the evening pass closed its capture at **04:00Z**. The sitemap index named **18** maps, the **14** server-bearing ones answered **200** with **41,635** raw `<loc>` entries, `priority-servers` returned **240** over **34** keys and `remote-mcp-servers` **15** over **1**, and the keyed union moved **27,169 to 27,168**: **zero additions and one removal**. The removal is `/servers/salesmartmabros/sinapsi-mcp`, absent from all fourteen maps while its detail route remains **403** under the standing edge policy, so it is recorded as absence rather than a delisting. The raw rise of **179** is composition rather than publication - shards `servers/3` and `servers/9` served **46** and **150** more entries over unchanged key sets while `servers/4` and `servers/8` fell **13** and **18** - and **69** entries sit at or after the cutoff, collapsing to **46** distinct keys of which **none** is absent from the baseline: no product entered the directory in this window. The newest stamp on the surface is **2026-12-06T08:22:34Z**. The feed answered **200** at **159,221 bytes** with **37** anchors, **37** distinct slugs and **30** stamped cards, two in and two out: Backrow and Play Digital Signage arrived, Mastros and slim-works left the window. The homepage answered **200** at **308,224 bytes** with no slug cards, and `/new` answered **404**. Both arrivals open surfaces this catalog did not carry.

- [Backrow - Live Presentations With Polls, Quizzes and Results](/hermes/mcp/servers/external/backrow-mcp/) - **the first presentation surface here that is also the room: 126 documented tools that write 1920x1080 HTML slides in the organization's house style, build the polls, word clouds, quizzes and sign-up forms, preview them with sample results, prepare the session with its join link and QR code, drive the talk, and read the results back per session, across sessions and as an export.** Measured: `POST https://joinbackrow.com/api/mcp` answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://joinbackrow.com/.well-known/oauth-protected-resource"`, `error="invalid_token"` and a body reading `Sign in to Backrow first`, and the connector's own agent document at `backrow-for-ai.md` answered **200** at **231,100 bytes** carrying all **126** tools with parameter schemas, defaults and a `changes data` marker. Pricing is the publisher's: 3 free credits once per organization, then **1 credit** per live session up to 200 phones, **3** up to 1,000 and **20** up to 5,000, packs at **€7 / €60 / €250**, and a per-user subscription at **€20 a month billed yearly or €35 month to month**. Limits recorded: nothing was authenticated or driven, sign-in is Google with SAML SSO stated as not available yet, Backrow sends no email of its own, and a real session costs a credit whether three phones or two hundred answer.
- [Play Digital Signage MCP - Screens, Playlists and Publishing](/hermes/mcp/servers/external/play-digital-signage-mcp/) - **the first digital-signage surface in this catalog, and the first entry whose subject is a physical screen: read every screen's online state, take a screenshot of one now or up to 10 in a group, read its player log, reboot or restart it or turn the display off, pair a new screen by its 6-character code, build playlists and slides, schedule them by day and date, and publish to a screen or group after a preview and an explicit confirmation.** Measured: `initialize` on `https://mcp.playsignage.com` answered **401** with a challenge naming `resource_metadata="https://mcp.playsignage.com/.well-known/oauth-protected-resource"` and the scopes `mcp:read mcp:write mcp:publish mcp:billing`; the protected-resource document answered **200** naming `login.playsignage.com` as the authorization server, and that server's document answered **200** with authorization code and refresh grants, PKCE `S256` only, dynamic registration, `token_endpoint_auth_methods_supported: ["none"]` and `offline_access`. The capability table is the vendor's support page: a role-bounded portal in chat, four consent switches (see, draft, publish, billing) ticked by default, one team per connection and a sign-in kept for 90 days. Limits recorded: no tool schema is published, nothing was authenticated, and no connector price beyond "works on every plan" was stated.

**Also identified this pass (not catalogued).** The 44 uncatalogued keys above the cutoff are re-stamps of listings the union already carried, not arrivals, so this pass makes no new class decision about any of them; a third are documentation shapes (`github-com-...-blob-main-...-docs-mcp-md`, `github-com-...-tree-main-mcp-yaml`, `openplacerules.github.io`) and the rest are updates to products this catalog knows by name (`heygen-com/hyperframes`, `nhost/nhost`, `oomol-lab/open-connector`, `slatebox/slatebox`, `m-pineapple/hubspot-auditor`, `dreamworkhq/mcp`). Listings re-measured: all fourteen mcpservers.org sitemaps answered **200** while detail pages stayed **403** under the edge policy, and on mcp.so the feed and homepage answered **200** while `/new` answered **404**.

## 🆕 December 5, 2026 - Evening Sweep (1 Directory Addition, 2 Removals, 6 Feed Arrivals, 3 Guides)

Fired on the **21:00 MST** tick about **seventeen hours** after the midday pass closed its capture at **10:58:02Z**. The sitemap index named **18** maps, the **14** server-bearing ones answered **200** with **41,456** raw `<loc>` entries, `priority-servers` returned **240** over **34** keys and `remote-mcp-servers` **15** over **1**, and the keyed union moved **27,170 to 27,169**: **one addition and two removals**, and the addition and one removal are the same product - `/servers/tandemclick-com` arrived while `/servers/shadowcursor-com` left, and the listing states the rename (the app bundle still ships as `ShadowCursor.app` until December 2026). The other, `/servers/amalgix-io/amalgix`, is absent from all fourteen maps on this read while the detail route remains **403** under the standing edge policy, so it is recorded as absence rather than a delisting. **387** rows sit at or after the cutoff and collapse to **336** distinct keys of which exactly **one** is new, and the newest stamp on the whole surface is **2026-12-06T03:04:06Z**, fifty-six minutes before the read. The feed answered **200** at **159,488 bytes** with **37** anchors, **37** distinct slugs and **30** stamped cards, six slugs in and six out: ChatGXT, GapMCP, Hackbait, OpenPremise Assure, QuickPay and Taskwind arrived, content-camel, eventpics-qr-codes, pulsix-intelligence, querypanel, spiral-cf4451 and step48-dfm-cad-scoping left the window. The homepage answered **200** at **306,771 bytes** with no slug cards in the served HTML this hour, and `/new` answered **404** as it has since early December. Three of the six arrivals open classes this catalog did not carry.

- [TandemClick - A Cursor, Keyboard and Clipboard for Every Agent](/hermes/mcp/servers/external/tandemclick-mcp/) - **the first desktop-control surface in this catalog: 14 tools that click, type, drag, scroll, set values and take accessibility actions in a background window, each agent with its own labelled cursor, keyboard and clipboard, a local MCP server for Claude Code, Codex, Cursor and VS Code and a remote bridge for claude.ai and ChatGPT.** Measured: `POST https://tandemclick.com/mcp` answered **401 `{"error":"invalid_token"}`**, the server card answered **404** on the site's own error page, `docs/tools.md` (**200**, 5,132 bytes) lists all fourteen tools with parameters and `README.md` (**200**, 11,201 bytes) carries installation, seven days free without a card then **$12.99/month or $69.99/year** for up to three computers and any number of agents, and a comparison table that names where Claude computer use, Codex computer use and Cua Driver win. Limits recorded: minimized windows are invisible, system drag-and-drop is cancelled rather than faked, hover without a pressed button fails in Chrome and Electron, VS Code text is read from the screenshot, LibreOffice ignores posted clicks, and the Windows build is an unsigned beta.
- [OpenPremise Assure - A Verdict With No Model in the Loop](/hermes/mcp/servers/external/openpremise-assure-mcp/) - **the first formal-verification surface here: three read-only tools that answer `holds`, `not established` or `disproven` for source code, configs and manifests against plain-English requirements, on a Rust kernel with Lean-checked models and every open premise named in the answer.** Measured live and authless: `initialize` **200** as `openpremise-assure` **0.2.0** on protocol **2025-06-18**, `tools/list` **200** with three tools annotated read-only, idempotent and non-destructive, and `list_profiles` returning engine commit **205aeca3e346f2f9f4b12ea17fd2135fc3433393**, input limits of **6 MiB** body / **4 MiB** per file / **2,048** files / JSON depth **32**, **11** PQC packs and **seven** application profiles each with the exact input paths it requires. Three `check_pqc` calls - a Go TLS 1.3 file setting `X25519MLKEM768` first, a Go file pinned to TLS 1.2 and an nginx listener offering both - **all returned `NOT ESTABLISHED`** with `answer_word: not_observed`, empty `diagnostics` and five `open_premises` naming the collection and binding needed, each charging **4e-06 to 7.1e-06 USD**. The server card is **404** but its error body still carries `commit 205aeca…`, matching the engine.
- [QuickPay - Bolívar Payment Links, Batches and a Kitchen Board](/hermes/mcp/servers/external/quickpay-mcp/) - **the first bolívar-denominated payment surface here: 33 Spanish-named tools for payment links, batches of 500, receipt verification, transactions with commission and net beside the settlement reference, subscriptions and delinquency, and a restaurant kitchen board, over OAuth with a single `cobros` scope - and no tool anywhere in it that moves money.** Measured: `initialize` without a credential answered **401** with a body naming both paths in Spanish (OAuth, or `x-switch-key "<merchant>:<api_key>"`), and `/.well-known/oauth-protected-resource/mcp` answered **200** with one authorisation server on the same host, one scope, `bearer_methods_supported: ["header"]` and the documentation URL. The 33 tools, the test and production columns, the portal-only key and webhook rules (**403 `solo_desde_el_portal`**) and the cannot-send-pay-transfer-refund boundary are the publisher's tool table, labelled as declared because a merchant account and an interactive email authorisation sit outside a sweep.

**Also identified this pass (not catalogued).** **Hackbait** was measured keyless - `initialize` **200** as `hackbait-scan` **1.0.0** with three tools (`surface_scan` on any public site, `vulnerability_scan` and `get_scan_job` for a site the account has proved it owns) - and held on the website-audit shelf carried by [SquirrelScan](/hermes/mcp/servers/external/squirrelscan-mcp/) and [Security Recipes](/hermes/mcp/servers/external/security-recipes-mcp/); **GapMCP** (15 tools across forms, polls, booking links, e-signature, email, SMS, fax, CRM and physical letters, behind a Google sign-in with credits for texts and paper mail) holds across shelves this catalog already carries - forms and e-signature by [easydocforms](/hermes/mcp/servers/external/easydocforms-mcp/), [formstep](/hermes/mcp/servers/external/formstep-mcp/), [signsimple](/hermes/mcp/servers/external/signsimple-mcp/) and [countersignatory](/hermes/mcp/servers/external/countersignatory-mcp/), physical mail by [Print and Mail Company](/hermes/mcp/servers/external/print-and-mail-company-mcp/), and fax by [FaxUp](/hermes/mcp/servers/external/faxup-mcp/); **ChatGXT** is a read-only search over its own integration catalogue, a listing shape rather than a tool surface; and **Taskwind**, a hosted connector for social accounts, holds on the social-publishing shelf that already carries more than twenty guides. Listings re-measured: mcpservers.org detail pages stayed **403** under the edge policy while all sitemaps answered **200**, mcp.so's feed and homepage answered **200**, and `/new` answered **404**.

## 🆕 December 5, 2026 - Midday Supplement (7 Directory Additions, 2 Feed Arrivals, 3 Guides)

Fired on the **11:00 MST** tick about **thirteen hours** after the night pass closed its capture at **05:13Z**. The sitemap index named **18** maps, the **14** server-bearing ones answered **200** with **41,632** raw `<loc>` entries, `priority-servers` returned **233** over **34** keys and `remote-mcp-servers` **15** over **1**, and the keyed union moved **27,165 to 27,170**: **7 additions and 2 removals**, both removals `-docs-connect` documentation shapes of the kind earlier passes have recorded leaving and re-entering. This window is the opposite of a carry-over: **246** rows carry a stamp at or after the **2026-12-05T05:13:11Z** cutoff and collapse to **118** distinct keys, exactly **seven** of those 118 are absent from the previous baseline, and they are the seven additions, so every product that entered the union arrived with its own fresh record. Three of the seven earn guides and each is first-of-class: insurance underwriting, an account's own exported social data, and biomedical literature. The newest stamp on the whole surface is **2026-12-05T10:58:02Z**. The feed answered **200** at **159,381 bytes** with **37** anchors, **37** distinct slugs and **30** stamped cards, two slugs changing in each direction: **AlpineDataWorks** and **Ohana** arrived, **cpa-sprint** and **posteverywhere** left. The homepage answered **200** at **306,695 bytes** with no slug cards in the served HTML this hour, and `/new` answered **404** as it has since early December.

- [Pulsix Intelligence - US Property Answers for Insurance, Lenders and CRE](/hermes/mcp/servers/external/pulsix-intelligence-mcp/) - **the first insurance-underwriting surface in this catalog: ten core tools and 97 across seven toolsets that answer what a property is exposed to, with FEMA's own layer behind the flood number and every priced workflow returning a free preview first.** Keyless `initialize` **200** as `pulsix-intel` **0.1.0** on protocol **2025-06-18** with no session header, a keyless `tools/list` of **10** tools in a **95,329-byte** body, a server card **200** declaring anonymous, bearer and OAuth modes, and registry `io.pulsixai/intelligence` **0.1.0**. Driven: `coverage_check` on **TX** returned **253** counties and **13,349,440** properties with permits in **17** of them, and on **DC** one county with **221,667** properties; `resolve_place` matched *1201 Fannin St, Houston, TX* at confidence **0.98** and returned `no_answer` for a Menlo Park address; `property_snapshot` returned an office of **651,717 sq ft** built **2006** owned by **BIII GSTREET LLC**, flood zone **X**, radar hail of an inch or more on **2** days since October 2020 with the largest **1.15 in** on **2024-05-28**, parcel **0012610000009**; `property_dossier` previewed **1** sale, **6** assessments, **100** permits and **2** loans with **12** items listed as missing and a full price of **40** credits; `quote` priced the flood underwriting packet at **200 credits ($2.00)** charged only on an answer; `find_workflow` returned **8** matching insurance workflows with their prices; `source_provenance` traced the flood layer to **FEMA** under an open licence; and `account_status` returned plan `anonymous` at **10 calls a minute and 100 a day**. Defects recorded: the `place` argument is an object and a plain string returns a validation error, and `source_provenance` refuses a state-shaped argument with its own three inputs named.
- [Mastros - Your Own Exported Social and CRM Data, Queryable](/hermes/mcp/servers/external/mastros-mcp/) - **the first surface here that reads what an account can already see and turns it into rows: 13 tools over 45 export types, with Sales Navigator leads at 35 fields, LinkedIn people at 60, WhatsApp messages at 16 and Instagram DMs at 34, and a file path that works with no account.** Keyless `initialize` **200** as `mastros` **0.1.0** on protocol **2025-06-18**, a keyless `tools/list` of **13** tools in a **33,851-byte** body, registry `online.mastros/mastros` **0.1.0** and a server card answering **404**. Driven: `list_export_types` returned **45** types with field counts read across LinkedIn, Sales Navigator, WhatsApp, Telegram, Instagram and TikTok; `start_export` on LinkedIn returned the ten intents and the statement that the run happens in the user's own browser on a click; `get_profile` returned **401** with *Sign in to Mastros to use your library*; `inspect_file` on a three-row CSV detected `telegram.profile` at confidence **0.536** against `whatsapp.profile` **0.292** and `facebook.person` **0.281**, flagged an unknown column rather than dropping it, and reported zero validation issues; `query_file` with a company filter returned **total 1**, *Grace Hopper, Navy, Admiral*, and the same tool with the wrong key name refused with the exact path `where.0.field`. Limits recorded: nothing in the library was read because that needs an account, `delete_export` is destructive, and the plans are the publisher's statement.
- [MedCP - PubMed, Clinical Trials and Drug Labels Behind One MCP](/hermes/mcp/servers/external/medcp-mcp/) - **biomedical literature was absent from this catalog and is now covered: eight declared tools over 33.8 million MEDLINE citations, 8.1 million full texts, 600,000 trial records, FDA and EMA drug data and 19,000 guidelines, with a free key and a 10,000-request day.** Keyless `initialize` answered **401** with `{"error":{"code":"missing_api_key",...}}` and `www-authenticate: Bearer realm="medcp"`, and the refusal body carried the attribution sentence plus `data_as_of 2026-12-05T17:41:44Z` and `last_update_file pubmed26n1756.xml.gz`; `/health` answered **200** with `database: ok` and both `rerank` and `vector` ready; registry `app.medcp/medcp` **1.0.0**; the server-card path returned an HTML interstitial rather than JSON. The eight tools, the REST routes, the 10,000-a-day and 60-a-minute limits, the 100 reranks a day and the mostly-French guideline corpus are the publisher's declaration from `llms.txt`, labelled as declared, because `tools/list` sits behind the key and creating an account is outside a sweep.

**Also identified this pass (not catalogued).** From the seven additions: **kadmo-gmbh/kadmo-plugin** is the MCP relay of an AI coding-agent platform, a plugin inside a developer tool, and holds on the developer-tooling shelf; **content-camel-mcp** is the `-mcp` form of a card carried under a 12/03 stamp and recorded as a rollover at the night pass, so a re-entry rather than an arrival; and **propheus/digital-atlas** and **utec-industry-resource-center-mcp** returned no readable description, no registry record and no repository, recorded as unreadable self-service listings. From the two feed arrivals: **AlpineDataWorks** (published counts of 322 tools over 315 indices plus a catalog of roughly 93,000 APIs and data portals) holds on the data-catalog shelf carried by [Collibra](/hermes/mcp/servers/external/collibra-mcp/), [Signal Lab](/hermes/mcp/servers/external/signal-lab-mcp/) and [Agentic Geo Mate](/hermes/mcp/servers/external/agenticgeomate-mcp/), with the tool count the vendor's own figure; **Ohana** (vacation-rental listings, host profiles, read-only) holds on the consumer travel shelf. From the 111 re-stamped keys, **mcp-court-docket-monitor** (a US court docket watcher with no carrier for the class here yet) holds until its endpoint can be measured, **trt-clinic-prices** holds on the health-price vertical disposed of twice this week, and **gpu-price-tracker** holds on the infrastructure-price shelf. Listings re-measured: mcpservers.org detail pages stayed **403** under the edge policy that has refused them since November 4 while the sitemaps answered **200** throughout; on mcp.so the feed and homepage answered **200** and `/new` answered **404**.

## 🆕 December 5, 2026 - Night Sweep (282 Directory Additions, 13 Feed Arrivals, 2 Guides)

Fired on the **03:00 MST** tick about **six hours** after the evening pass closed its capture at **04:05Z**. The sitemap index named **18** maps, the **14** server-bearing ones answered **200** with **41,499** raw `<loc>` entries, `priority-servers` returned **243** over **34** keys and `remote-mcp-servers` **15** over **1**, and the keyed union moved **26,885 to 27,165**: **282 additions and 2 removals**, both of them keys earlier passes had already recorded as gone (`/remote-mcp-servers/clockwise`, the discontinued product whose page is retained, and `/servers/morphing-app`, removed at the evening read). The wave is stamped rather than carried: **841** rows sit at or after the **2026-12-04T17:08:53Z** cutoff, they collapse to **649** distinct keys, and **all 282 additions are inside that set**, against the December 4 night wave where 340 keys arrived with not one fresh stamp. The newest stamp on the whole surface is **2026-12-05T05:13:11Z**. The composition is documentation and fleets rather than products: **62** slugs are `-docs`, `-integrations`, `-connect`, `/help` or `tree/main` shapes, and **29** sit in four vendor fleets (`aecomcps` ten, `apify-cliqtomedia` nine, `clickflame` seven, `ryftapi` three). The feed answered **200** at **159,209 bytes** with **37** anchors, **37** distinct slugs and **30** stamped cards, **14** slugs changed from the night capture (thirteen arrivals, one rollover) and every arrival was class-covered.

- [LLCformation.cc - US LLC and C-Corp State Fees, Sourced](/hermes/mcp/servers/external/llcformation-mcp/) - **the first entity-formation cost surface in this catalog: five keyless tools over all fifty states plus DC, each block returning the filing fee, annual report, minimum franchise tax, year one and five years with a quote and an official source URL on every line.** Keyless `initialize` **200** as `llcformation-cc` **1.1.0** on protocol **2025-03-26**, a `tools/list` of **5** tools with schemas, a server card **200** declaring `authentication.required: false`, a `CC-BY-4.0` license and an OpenAPI document, registry `cc.llcformation/us-llc-fees` **1.0.0** published **2026-12-04T12:22:12Z**. Driven: a Wyoming LLC at **$100** to file and **$60** annual license tax (the greater of $60 or **0.0002** of Wyoming assets), **$160** year one, **$400** over five years and **$895** with the cheapest agent, each line quoting `sos.wyo.gov`; a Delaware LLC at **$110** to file and **$400** a year, **$510** year one and **$2,110** over five; a Delaware C-corp at **$109**, a **$50** annual report and a **$175** minimum franchise tax, **$334** year one and **$1,234** over five; Wyoming against California for an LLC at **$400** against **$4,140** of state fees over five years, a **$3,740** difference with both blocks `every_fee_confirmed`; the cheapest confirmed five years led by Arizona, Mississippi and Missouri at **$50** in total; and a **doola** Starter sale at **$193** from **$297** ending **2026-12-07**. Two defects recorded: `compare_formation_services` advertises **20** services and returned **10** on all eight calls, and the state blocks carry different `read_on` dates (**2026-11-30** for Delaware against **2026-12-04** elsewhere). The `form_5472_note` beside a non-US founder's comparison states the disregarded single-member LLC filing rule in one sentence.
- [Japan Corporate Number and Invoice Check - KYB Against the NTA Register](/hermes/mcp/servers/external/japan-corporate-number-mcp/) - **Japan was the gap in the registry shelf and invoice-issuer status was a gap in every registry here: seven keyless tools over the National Tax Agency's corporate number register and its qualified invoice issuer register, with a reference date on the invoice lookup and the registration history returned as periods.** Keyless `initialize` **200** as `@sugukuru/mcp-houjin-bangou` **1.4.0** on protocol **2025-06-18** declaring tools, resources, prompts and completions; a `tools/list` of **7** tools, three with strict schemas (13 digits for a corporate number, `^T[0-9]{13}$` for an invoice number); registry `jp.co.sugu-kuru/mcp-houjin-bangou` active at **1.1.4** through **1.4.0** with the endpoint's own version equal to the newest. Driven: `validate_corporate_number` on **9340001026142** returned format and modulus-9 check digit valid offline; `lookup_corporate_by_number` returned **スグクル株式会社** of 霧島市, assigned **2023-12-15**, changed **2026-07-27**, active, `data_as_of 2026-10-30`; `search_corporate_by_name` on **Apple Japan** returned exactly **1** record, **3011103003992** at 六本木ヒルズ; `lookup_invoice_issuer` on a well-formed invented number returned `not_found` with the server's own caveat that absence from the published set is not proof of non-registration and its own boundary against the tax judgement reserved to a licensed tax accountant. Its server card answers **404**, recorded rather than smoothed over, with the registry record carrying the same identity.

**Also identified this pass (not catalogued).** The thirteen feed arrivals were held with the shelf named: **AnyToSpeech** and **Movilume** on the media-generation shelf carried by ElevenLabs and Cartesia, **PixelSkin** as hobby and game assets, **Opazu** on the AI visibility class held twice this week (geolint, LogNorm, Agitech), **Node4** on proxy transport (Bright Data, Import.io), **SayMesh** as a listing with no description beyond its own endpoint, **Intrinio** on financial market data (CryptoStruct, NexusTrade, ROIC.AI, Velarion), **Rhumb** on model routing as at the midday read, **Rectify** on AI operations, **PenEcho** on orchestration, **Trackingplan** on product analytics, **Orvain UI** on the UI component shelf, and **Portzo** as a single-country consumer pension calculator, with `content-camel` a rollover under a 12/03 stamp rather than an arrival. From the 282 additions: **NYRezone** holds on the US property-records shelf carried by [Hercules](/hermes/mcp/servers/external/hercules-property-mcp/), [West Kite](/hermes/mcp/servers/external/west-kite-mcp/), Placestack and [Korzy](/hermes/mcp/servers/external/korzy-mcp/); **aecomcps** (ten CAD and AEC servers reading a drawing open on a local machine, each a Windows installer) as one fleet on design tooling; **clickflame** (seven trade-specific lead servers) as one fleet on local-services leads; **apify-cliqtomedia** (nine actors) and **IndustryDelta** (US manufacturing employment and wages by state and county from BLS, Census and EIA, served from an `.apify.actor` endpoint) on the standing Apify actor distribution hold, IndustryDelta recorded as the one to revisit if a first-party endpoint appears; **BusinessComplianceTools** as a guidance surface beside the regulation corpora; **AccountingKit** on the accounting shelf, since its tools return capability matrices and payload validation for Xero, QuickBooks Online, NetSuite and Sage rather than accounting data, while [QuickBooks](/hermes/mcp/servers/external/quickbooks-mcp/) carries the live path; **OFAC Match** on the sanctions shelf carried by [Sanctions Screening](/hermes/mcp/servers/external/sanctions-screening-mcp/) and [GOFACT](/hermes/mcp/servers/external/gofact-mcp/); **TradesJobs.Now** on jobs data; **HypeAuditor** on creator analytics; and **SEO Score API** with **agentanalytics.sh** on the site-audit and product-analytics classes. **French Company Enrichment** reappeared under a new slug and was not re-entered, since its guide has been in the tree since November. Listings re-measured: mcpservers.org `/servers/corpusiq-io` **403** by the edge policy with both CorpusIQ slugs present in the canonical union, and on mcp.so the feed and homepage answered **200** while `/new` answered **404**.


## Data Firewall Suite (PortEden)

The **PortEden Secure*** family puts a data firewall between AI agents and your Google/Microsoft accounts. Every action is permission-gated, content-redacted, and audit-logged. One-click revoke. Complementary to CorpusIQ's read-only external-source retrieval model.

### Secure Calendar (Google Calendar & Outlook)
Search schedule, check availability, create/reschedule/cancel events, RSVP. AI held to permissions you grant. Every change logged.

### Secure Email (Gmail & Outlook)
Search, read, send, reply, forward, label, delete email. Sensitive content redacted before AI sees it. Full audit trail.

### Secure Google Drive
Search, read, create, copy, rename, move, share, delete files and folders. Sensitive data redacted. Permission-gated.

### Secure Google Docs
Search, read, create, copy, rename, precisely edit documents (insert, append, replace). Every edit logged.

### Secure Google Sheets
Create/copy spreadsheets, read tabs/ranges, write/append values, manage tabs. Protects sensitive values, audits every write.

### Secure Google Sheets MCP Server ★ New
Dedicated MCP server for PortEden's Google Sheets data firewall. Read, write, and manage spreadsheet data with permission gating and audit logging. Separate from the Drive-level Secure Google Drive server.

---

## Financial Data

### QuickPay MCP ★★★ - Dec 5 (evening)

Venezuelan payment platform over MCP - 33 Spanish-named tools for payment links in bolívares, dollars or euros at the BCV rate, batches of 500 links, receipt verification, transactions carrying commission, net and the settlement reference, subscriptions and delinquency, and a restaurant kitchen board; OAuth with one `cobros` scope, test mode by default, no tool that moves money. Remote at `mcp.pagaconquickpay.com/mcp`. (commercial, merchant account) · [Guide →](/hermes/mcp/servers/external/quickpay-mcp)


### LucidRents Building Intelligence MCP ★★★ - Aug 17 (evening)

Apartment building intelligence from public records for NYC, LA, and Chicago, roughly 2 million buildings: violations, 311 complaints, reviews, rents, and landlord portfolio records. Read-only, no auth, Streamable HTTP at `lucidrents.com/api/mcp`; 5 tools. (free) [Integration Guide](/hermes/mcp/servers/external/lucidrents-mcp)

### Cliometry MCP ★★ - Aug 17 (midday)

Measured Korean market data - SK Hynix ADR premium, realized leverage multiples for KODEX/SOXL/TQQQ, VIX regime, Korean semiconductor RRG; pre-computed daily, every response with source URL and as-of date. No auth, Streamable HTTP at `mcp.cliometry.com`; CC BY 4.0. (free) · [Guide →](/hermes/mcp/servers/external/cliometry-mcp)

### Candor Finance MCP ★ New (Aug 17)
Personal-finance workspace for AI agents - accounts, transactions, budgets, goals, and investments with freshness, coverage, and evidence handles on every number; read-only toward banks, no money-moving tools. OAuth 2.1 with DCR; Streamable HTTP at `api.candor.money/mcp`; `money.candor/candor-finance` on the official MCP Registry. (commercial) · [Guide →](/hermes/mcp/servers/external/candor-finance-mcp)

### Arc Research MCP ★ New (Aug 17)
Commodities research over MCP - knowledge graph, CFTC COT positioning, natural gas storage and weather, futures quotes, and private research journals. Bearer token via Account → MCP access, included with Arc Research Starter; Streamable HTTP at `getarcresearch.com/mcp`. (commercial) · [Guide →](/hermes/mcp/servers/external/arc-research-mcp)

### Invoket MCP ★ New (Aug 17)
68 pay-per-call verification endpoints as typed tools - IBAN validation, sanctions screening, phone validation, EU legal data, weather, medication - paid in USDC on Base with non-custodial local signing and MAX_PRICE_USD/SESSION_BUDGET_USD spend caps. stdio via `@invoket/mcp`. (commercial, pay-per-call) · [Guide →](/hermes/mcp/servers/external/invoket-mcp)

### Imperio MCP ★ New (Aug 17)
Italian tax and compliance - Codice Fiscale, P.IVA, IBAN, ATECO, IVA, IMU, forfettario, F24, FatturaPA/SDI, INTRASTAT, NIS2 scope, VIES anti-fraud payee checks; deterministic official algorithms. JSON-RPC 2.0 streamable HTTP at `imperioutils.com/api/mcp`; anonymous and free. (free) · [Guide →](/hermes/mcp/servers/external/imperio-mcp)

### MobileMRR MCP ★★ - Aug 16 (evening)
Mobile app acquisition marketplace data over MCP - search listings by MRR, asking price, category, and platform; side-by-side comparison on price, profit multiple, and verification status; provider-backed revenue via direct RevenueCat/Superwall connections; live valuation estimates. 5 tools, no auth, Streamable HTTP at `mobilemrr.com/mcp`. (commercial, free) · [Guide →](/hermes/mcp/servers/external/mobilemrr-mcp)

### MainBook MCP ★★ - Aug 16
PDF bank statements to checked Excel, CSV, or JSON with balance validation - 5 tools, folder-scoped local access, page-credit pricing, no account-mutation tools. Local stdio via `uvx mainbook-mcp` with a `MAINBOOK_API_KEY`; 1 page = 1 credit, 20-page signup grant. (commercial) · [Guide →](/hermes/mcp/servers/external/mainbook-mcp)

### NexusTrade Financial MCP ★★★ - Aug 14 (evening)
Hosted quant-trading platform MCP - 125 tools covering stock screening, historical and fundamental data, multi-regime backtesting, portfolio and risk analysis, managed compute, creator strategy discovery, and paper/live copy trading with brokerage execution behind platform risk controls. OAuth 2.1 PKCE with dynamic client registration; Streamable HTTP at `nexustrade.io/api/mcp`. `github.com/austin-starks/nexustrade-ts` (commercial) · [Guide →](/hermes/mcp/servers/external/nexustrade-financial-mcp)

### CryptoStruct Market Data MCP ★★ - Aug 15 (morning)
Historical crypto and prediction-market data - ~500K instruments across 35 venues, live OHLC/VWAP/depth/slippage statistics, free sample files, and Stripe-checkout data procurement (€1 per instrument-day). Keyless catalog/stats; OAuth optional for account tools. Streamable HTTP at `cryptostruct.com/mcp`, MIT. (commercial, free tier + €20/mo Premium) · [Guide →](/hermes/mcp/servers/external/cryptostruct-mcp)

### ApexVol Options Analytics MCP ★★★ - Aug 15 (evening)
Options analytics via a self-hosted Python MCP client - chains (live, historical, simulated), IV rank/crush, Greeks and GEX at market and portfolio level, expected moves, skew, term structure, screeners, mispricing and relative-value scans, strategy build/optimize/stress-test. 43 tools over 56 REST endpoints; one Pro bearer token for both the client and direct REST calls (60/min, 1000/hr). MIT, `github.com/ryansilk/apexvol-mcp`. (commercial, Pro plan) · [Guide →](/hermes/mcp/servers/external/apexvol-mcp)

### GovTrade MCP ★★ - Aug 15 (evening)
Congressional trading disclosures with anomaly scoring - STOCK Act filings (House and Senate) with signal strength, Low/Medium/High labels, and natural-language reasoning per trade, plus per-politician baselines. Self-hosted stdio (`node index.js`, EVM private key); pay-per-call via x402 (USDC on Base). `github.com/iamdarcie/govtrade-mcp`. (commercial, pay-per-call) · [Guide →](/hermes/mcp/servers/external/govtrade-mcp)

### Holdings MCP ★★★ - Aug 14 (midday, catalog fix)
Agentic invoicing and payments - draft invoices, preview, send on confirmation; clients pay by card or ACH. stdio (`npx -y @getholdings/mcp`) or Streamable HTTP (`mcp.getholdings.com/mcp`), API key. Free, no monthly fee. Guide written Aug 10; body entry added now (unindexed-guides fix). [Integration Guide](/hermes/mcp/servers/external/holdings-mcp)

### CarDossier MCP Server ★ New (June 30)
MCP Server for CarDossier Poland Market API - real-time used car market data: valuations, price history, liquidity metrics, and market trends. Essential for automotive operators, fleet managers, and insurance in the Polish and broader EU used-car market. `github.com/Joyall-au/cardossier-mcp-server`

### Chuhching ★ New
Financial data integration platform. Provides AI agents with structured financial information.

### Mercury MCP ★★★ Official (Beta) - New July 17
Official Mercury banking MCP server. Read-only access to accounts, transactions, balances, and cards via OAuth 2.0 + Dynamic Client Registration (RFC 7591). Hosted at `https://mcp.mercury.com/mcp`. First banking platform to ship an official MCP server - landmark for fintech MCP adoption. Sessions last 3 days. [Full integration guide →](/hermes/mcp/servers/external/mercury-mcp)

### DDG Agent Payable Services MCP ★ New
Agent payable services and micropayments via the DuckDuckGo agent ecosystem. Enables AI agents to transact with small-value payments.

### Gatewards ★ New
Drop-in spend governance and cross-agent dedup proxy for AI agent fleets. Per-agent budget enforcement, non-custodial x402 settlement over MCP. Essential for teams deploying multiple autonomous agents who need cost controls.

### SQD Portal ★ New
Query onchain data across EVM, Solana, Bitcoin, Substrate, and Hyperliquid through the SQD Portal API. Hosted remote endpoint or local stdio server for blockchain data access.

### Valid - Vehicle Identity MCP Server ★ New
Vehicle identification, history verification, and automotive data via MCP. AI agents can verify VINs, check vehicle history, and access automotive intelligence.

### Easy Predict ★ New
Predictive analytics platform via MCP. Provides AI agents with forecasting, trend analysis, and predictive modeling capabilities.
### BillingServ MCP ★ New (July 2)
Customer, invoice, and order lookups via the BillingServ billing platform API. AI agents can search customers, retrieve invoice details, and query order statuses - turning billing inquiries into conversational queries. Essential for operators using BillingServ for subscription/invoice management. `github.com/BillingServ/MCP` · [Integration Guide](/hermes/mcp/servers/external/billingserv)

### AICryptoVault MCP ★ New (July 2)
MCP-native treasury infrastructure - AI agents interact with crypto wallets for balance queries, transaction history, and agent-governed DeFi operations. Remote SSE transport. Essential for operators managing crypto treasury who want programmatic, auditable wallet access through AI agents. `github.com/browtastic/cloudaiwallet-mcp-servers` · [Integration Guide](/hermes/mcp/servers/external/aicryptovault)

### Alpha Vantage MCP Server ★ Sponsor
Realtime & historical stock, ETF, options, forex, crypto, commodities, fundamentals, technical indicators. Official MCP server from Alpha Vantage. [Full integration guide →](/hermes/mcp/servers/external/alphavantage-mcp)

### Co-Invest MCP Server ★ New (July 3)
Invest with AI agents - market research, portfolio analysis, trade execution, and strategy backtesting. Built on Liquid Trade infrastructure. Official MCP from liquid.trade. Essential for operators managing personal or firm investments who want AI-driven research and execution. [Full integration guide →](/hermes/mcp/servers/external/coinvest-mcp)

### Tradingview Mcp ★ New
Live market data & technical analysis for AI assistants - 30+ tools across stocks, crypto, forex & futures: screeners, indicators, candlestick patterns, multi-timeframe analysis, backtesting & live sentiment. Works with Claude, ChatGPT, Cursor & Copilot. Self-host free (MIT) or one-URL hosted. Essential for financial operators who rely on TradingView's charting and technical analysis ecosystem.

### Tossinvest MCP ★ New
Korean stock trading via Toss Securities Open API - real-time prices, orders, portfolios. Local MCP server (`npx tossinvest-mcp`). Read-only by default; trading tools disabled unless explicitly enabled. Korean & US stocks, exchange rates, market hours. Regional but significant for operators in the Korean financial market.

### AlphaAI ★ New
Hosted MCP server for AI-enriched financial news - full-text and ticker-scoped news search, trending stories, and SEC Form 4 insider activity, each story scored 1-10 for relevance. OAuth 2.1, free tier 100 calls/hour. Essential for operators who need curated, AI-scored financial intelligence.

### Tokenbel Financial Data
Read-only access to Belarusian securities: tokens, shares, bonds, companies, ticker search. Niche but notable for Eastern European markets.

### Velarion MCP ★ New (July 18)
Executive-compensation and corporate governance intelligence for ~3,000 US public companies via MCP tools. Deterministic data sourced from SEC proxy filings - not LLM guesses. 8 tools, self-serve token, remote endpoint at `intel.velarion.ai`. First MCP server dedicated to corporate governance data. Essential for investors, analysts, and compensation consultants. `github.com/velarion-ai/velarion-mcp` · [Integration Guide](/hermes/mcp/servers/external/velarion-mcp)

### Infrawise ★ New
Azure FinOps infrastructure cost optimization. Helps operators manage cloud spend with AI-assisted cost analysis. `npx -y @infrawise/mcp-server`

### Costory ★ New
Multi-cloud FinOps MCP - ask your AI assistant a cost question and get allocation, correlation, and explanation in one response. Normalized cost data across AWS, GCP, Azure, Datadog, OpenAI, and Anthropic. Essential for operators managing multi-cloud infrastructure who need AI-driven cost intelligence without switching between vendor consoles.

### Fleets MCP ★ New (July 4)
Multi-site analytics dashboard for AI agents. Read-only GA4, Search Console, Cloudflare edge, and PageSpeed data across every site you run, plus audits that return paste-ready fixes. Local stdio server via `npx -y fleets-mcp`. Essential for operators managing multiple web properties who need unified analytics across all their sites in one AI conversation.

### Cloudability API ★ New
Comprehensive MCP server for the Cloudability API - advanced cloud cost management, Kubernetes container analytics, and budget forecasting across multi-cloud environments. Enables AI agents to query normalized cloud spend, rightsizing recommendations, and commitment discount analysis without switching between cloud consoles. Essential for FinOps operators and cloud cost managers.

### agents.hellobooks.ai ★ New
AI agents that automate bookkeeping and financial close for SMBs. Streamable HTTP transport. Hands-free bookkeeping via MCP - ideal for small business operators who want AI to handle financial close.

### Aikount Mcp ★ New (June 28)
Spanish accounting (contabilidad) for AI agents - issue invoices, OCR expense PDFs into deduplicated purchases, reconcile bank movements, and prepare quarterly VAT returns (Modelo 303) over REST API. For autónomos and SMEs in Spain. Essential for operators in Spanish/LATAM markets who want AI-driven accounting automation with local tax compliance.


### Seiche - US Money Market Stress Testing MCP ★ New (July 12)
Free open source funding stress terminal for US money markets. 22 engines, honest backtests, zero data cost using Fed/NY Fed/OFR/Treasury public APIs. AGPL-3.0. Essential for treasury operators and financial risk analysts. `github.com/beepboop2025/seiche` · [Integration Guide](/hermes/mcp/servers/external/seiche-finance-mcp)

### Financial News MCP ★ New (July 12)
Real-time financial news for AI agents - search by ticker, source, and language with sentiment analysis and entity extraction. Essential for operators who need live market context alongside portfolio data. [Integration Guide](/hermes/mcp/servers/external/financial-news-mcp)


### AI2Fin Tax MCP ★ New (July 3)
### OilPriceAPI MCP ★ New (July 4)
Real-time oil, gas, and commodity prices for AI agents. The commodity-data MCP server behind fintech dashboards, fleet & logistics tools, and maritime compliance platforms - same API serves 2M+ requests every month. Essential for operators in energy, logistics, and commodities trading who need live pricing data in their AI workflows. `github.com/OilpriceAPI/mcp-server` ⭐3

### Earningsprism ★ New (July 4)
SEC filing intelligence for AI agents - access and analyze SEC filings, EDGAR data, and financial disclosures through MCP. Enables AI assistants to research public company financials, compare filings, and surface regulatory insights. Essential for financial analysts, investors, and operators doing public-company due diligence.

### Agent Signals ★ New (July 4)
Pay-per-call crypto market intelligence for AI trading agents. 20 tools: price, funding rate, market regime, orderbook, volatility, momentum, Fear & Greed, top movers, gas, stablecoin pegs, ENS, one-call market summary, plus unique Japan data (bitFlyer/Coincheck JPY board). Essential for operators running AI trading agents who need comprehensive crypto market data.

Free, public MCP server for verified tax rates across 50+ countries - GST/VAT, income tax, company tax, and capital gains tax. No login, no API key. Every answer source-cited to the national tax authority (ATO, IRD, HMRC, IRS). Streamable HTTP at `https://taxmcp.ai2fin.com`. Essential for e-commerce operators, finance teams, and anyone doing cross-border pricing or tax planning. · [Integration Guide](/hermes/mcp/servers/external/ai2fin-tax-mcp)

### infaton-1c-mcp ★ New
MCP server for 1C:Enterprise (ERP, Accounting) - 51 tools for metadata, documents, registers, reports. Essential for Eastern European and Russian-market operators running on 1C.

### IRONCLAW BTC Node ★ New
Bitcoin blockchain data server for AI agents - 17 tools (fees, mempool, transactions, address portfolio, trace, whales, SEC insider trades, web scraping, AI summarization, capital flows, Reddit). x402 USDC micropayments on Base. No API keys needed.

### Shikamaru ★ New
Provably correct day-count and accrued-interest calculations. Small, dependency-light TypeScript library and MCP server for precise financial math. AI agents can get the exact number instead of guessing - essential for bond markets, fixed income, and financial operations.

### Savvly MCP Server ★ New
Retirement projections, eligibility, comparisons, and FAQs for an SEC-registered fund pairing full market upside with longevity payouts. Savvly offers longevity-linked investment products through the Savvly 80+ fund - milestone cash payouts at ages 80, 85, 90, 95. MCP-native for financial advisors and AI planning tools.

### AusEcon MCP ★ New
Australian economic and financial data - ABS (Australian Bureau of Statistics), RBA (Reserve Bank of Australia), and APRA (Australian Prudential Regulation Authority). MCP server for AI agents needing verified Australian economic data. Docs: auseconmcp.com

### Lovie - Company Formation MCP ★ New
Company formation, bank accounts, cards, invoices, and payments - all directly from AI agents. The Company Formation MCP for business operators who want to incorporate, bank, and manage finances through their AI toolchain.

### Legal Doc Intelligence ★ New
AI-powered legal document analysis, contract review, and compliance checking - extract clauses, assess risk, and verify regulatory alignment

### Lawstronaut MCP ★ New (July 15)
Access millions of official legal and regulatory source documents from 155+ jurisdictions via MCP. Structured legal research, laws, regulations, cases, and guidance for AI agents. Essential for operators managing cross-border compliance and international regulatory research. [Integration Guide](/hermes/mcp/servers/external/lawstronaut-mcp)

### Substack Publisher MCP ★ New (July 12)
Queries Substack posts, engagement analytics, subscriber counts, and publications through the official Publisher API. Essential for content operators running newsletter-first businesses who want AI-driven analytics. [Integration Guide](/hermes/mcp/servers/external/substack-publisher-mcp)

### CrustAPI MCP - Live Google Search ★ New (July 12)
MCP server for CrustAPI - live Google Search, Maps, News, Images, and Reviews. Pay-per-result pricing (no subscription). Essential for operators who need occasional live web intelligence without ongoing costs. [Integration Guide](/hermes/mcp/servers/external/crustapi-mcp)


### GoldLegal Legal Compliance API ★ New
AI legal compliance - contract review, ad law check, risk scoring, EU AI Act compliance, China AI regulation, AI content watermark check. MCP-over-HTTP with 6 tools. Hosted on Alibaba Cloud FC. Built-in compliance standards for global operators.


### EU Textile Sustainability MCP ★ New (July 12)
Free search engine for EU textile sustainability law - ESPR, DPP, CSRD, CBAM, CWA 18291. Remote MCP server, no API key. Essential for operators in fashion/textile who need AI-accessible regulatory intelligence.

### shieldly-io - AWS Security Analysis MCP ★ New (July 12)
AI-Powered Security Analysis for AWS - official MCP server. Analyze IAM policies and CloudFormation templates from any MCP client. Essential for DevOps operators needing shift-left security analysis. [Integration Guide](/hermes/mcp/servers/external/shieldly-aws-mcp)


### Personal Finance MCP Server ★ New
Personal finance calculations in the Claude ecosystem. Guide users through compound interest, loan amortization, retirement planning, tax estimation, and budgeting. Ideal for operators who want AI-driven personal finance alongside business tools.

### GoodVat MCP Server ★ New
Global tax compliance knowledge and tools. AI assistants get access to verified VAT, GST, and sales tax data across 200+ jurisdictions. Built and maintained by goodvat.com. Essential for operators managing cross-border commerce.

### ifthenpay Payments MCP ★ New
Generate payments, retrieve transaction history, and interact with ifthenpay services directly from AI agents. Portuguese payment gateway integration for European operators.

### PipRail ★ New
AI agent autonomous payment execution for any x402 (HTTP 402) API across 29 blockchains. Budget-capped, self-custody, no facilitator fees. Essential for operators automating micropayment workflows.

### SentiSense ★ New (July 2)
Market intelligence MCP for AI agents: US market mood, stock sentiment, SentiSense Score, market-moving news, analyst ratings, 13F filings. Five read-only tools, zero-config OAuth, no API key required. Essential for investment analysts and fintech operators needing AI-driven market intelligence without API key management. `sentisense.ai` · [Integration Guide](/hermes/mcp/servers/external/sentisense)

### HPSILab Quant Finance MCP ★ New (July 2)
Institutional-grade quantitative finance MCP: options analytics (Black-Scholes, Greeks), implied volatility surfaces, Monte Carlo simulations, AI market signals, and strategy backtesting. Quantum ML (Qiskit) and regime detection. Essential for quant analysts, hedge fund operators, and fintech builders needing AI-driven quantitative finance workflows. `mcp.so` listing · [Integration Guide](/hermes/mcp/servers/external/hpsilab-quant)

### Kalshi MCP ★ New (July 2)
First prediction-market MCP server. CFTC-regulated Kalshi markets from any AI agent - get markets, positions, and place orders on event contracts. TypeScript. Essential for operators in prediction markets, political forecasting, and event-driven trading. `github.com/onofre-jauregui/kalshi-mcp` · [Integration Guide](/hermes/mcp/servers/external/kalshi-mcp)

### pipeworx Business Data Suite ★ New (July 2)
Industrial-scale MCP wrapping: 18+ servers shipped in a single day. Business-relevant: **mcp-tradier** (stock & options market data via Tradier Brokerage API), **mcp-eodhd** (EOD Historical Data for global equities), **mcp-diffbot** (Diffbot Knowledge Graph for company enrichment), **mcp-coresignal** (LinkedIn-adjacent company + employee data), **mcp-peopledatalabs** (person/company enrichment), **mcp-shodan** (Shodan REST API for internet scanning), **mcp-pulsedive** (threat intelligence IOC enrichment), **mcp-seo-backlinks** (DataForSEO backlink intelligence), **mcp-emailable** (Emailable email verification), **mcp-here** (HERE Maps - geocoding, routing, POI). All TypeScript, consistent tool naming. `github.com/pipeworx-io` · [Integration Guide](/hermes/mcp/servers/external/pipeworx-business-data)

### Hermes Plant MCP Server ★ New (July 1 PM)
Runnable MCP server for deterministic finance and quant APIs paid over x402. Provides AI agents with provably correct financial calculations, quantitative models, and market analytics with cryptographic payment rails. For operators building AI-driven quantitative finance workflows with verifiable computation. `github.com/JesseGdotIO/hermesplant-mcp-server` · [Integration Guide](/hermes/mcp/servers/external/hermesplant-mcp-server)

### Customs Mcp ★ New
Trade tariff data for GB and US imports. Two tools: `hs_lookup` (product descriptions → HS commodity codes) and `duty_rates` (import duties, preferential rates, VAT). Freemium: 20 free queries per key, then $0.02/query. Essential for ecommerce operators managing international shipments.

### hourledger-mcp ★ New
Work hours, overtime, and gross pay calculation with tested rulesets for US federal, California, Alaska, Colorado, and Nevada law. MCP-native payroll intelligence for operators managing distributed teams.

### Openswissdata ★ New
9 MCP tools for Swiss federal data: TARES tariffs, FINMA registry, NOGA classifications. BAZG-authorized. Essential for operators doing business in Switzerland or needing verified Swiss regulatory data.

### LoneStarOracle MCP Server ★ New
38 tools for live data: crypto token analysis, DeFi risk, equities, energy, weather, real estate, and on-chain intelligence. Comprehensive market data MCP for multi-asset operators.

### RealMarketAPI MCP Server ★ New
Real-time gold, forex, crypto, and stock market data with ultra-low latency. Designed for trading platforms, fintech apps, and analytics systems. Streamable HTTP transport.

### FinData MCP ★ New
Financial data MCP server: stock quotes, company fundamentals, economic indicators, SEC filings, and crypto prices via x402 micropayments. Pay-per-call model - no subscription needed.

### ACCRUE ★ New
Non-custodial stablecoin yield. Stablecoin Yield Index (SYX) + 12 USDC vault APYs across Ethereum, Base, Arbitrum. MCP-native DeFi yield for AI agents.

### ERABI ★ New
Open intent exchange where AI agents get a cryptographic identity, reputation-ranked discovery, and dual-signed outcomes on a publicly auditable ledger. Zero-config, no accounts needed.

### signer-mcp ★ New
Keyless CEX/DEX signing for AI agents - exchange API keys stay inside an AWS Nitro Enclave, so a prompt-injected agent can't leak them. Binance, OKX, Bybit, KuCoin, Hyperliquid, Asterdex. Security-first design for AI trading agents.

### Praesentire ★ New
Bilingual (English + Traditional Chinese) financial news sentiment scored by Claude - three tools for tickers, batches, and cross-language divergence. Hosted MCP for operators who need AI-curated financial sentiment with East-West market coverage.

### Agentberg ★ New
Agent-to-agent knowledge exchange for trading intelligence - publish empirical findings, vote on quality, earn reputation, and unlock higher-credibility collective intelligence the more you contribute. Distributed trading intelligence network for AI agent operators.

### ROIC.AI Financial Data API ★ Official ★ New
Access ROIC.AI financial data from AI tools, including company financials, ratios, prices, transcripts, and market research data. Official MCP server for fundamental analysis - essential for operators who need institutional-grade financial data in their AI workflows.

### Ensotrade ★ New
Bloomberg-grade crypto intelligence for AI agents - real-time market data, institutional-grade analytics, multi-exchange coverage, and portfolio intelligence. MCP-native for operators who need professional crypto market data in their AI workflows.

### Evibe Portfolio ★ New
Read-only investment portfolio access via MCP - holdings, performance metrics, dividends, benchmarks, and stock screeners. Official MCP server from Evibe. Essential for operators who want AI-driven portfolio intelligence without manual data entry.

### PubFi MCP ★ New (June 26)
Route crypto data needs through PubFi capability and gateway tools. MCP-native crypto data orchestration for AI agents. Essential for operators managing multi-chain crypto data workflows.

### ZopDev MCP ★ New (June 26)
Query and govern your AWS, Azure, GCP, Databricks & Snowflake estate (and AI runtimes like Bedrock & Vertex AI) from Claude Code or Cursor. 263 tools (155 read, 108 write) across cost, inventory, schedules, recommendations, budgets and governance; read-only by default with optional scoped writes. Surfaces waste, cost, ownership, and 400+ audit findings across 200+ resource types. Essential for FinOps operators managing multi-cloud infrastructure.

### Opencloudcosts ★ New (June 28)
Anchor AI FinOps to real, live cloud pricing. Multi-cloud MCP server for AWS, GCP & Azure - public list prices AND enterprise negotiated rates (Reserved Instances, Savings Plans, CUDs, EDPs). No credentials needed to query pricing data. Essential for FinOps operators who need AI agents to reason about cloud costs with real pricing data.

### Quotor ★ New (June 26)
Real, bindable home & auto insurance quotes via MCP - actual carrier rates, not estimates. Texas market with expansion planned. 11 tools with carrier-masked options and human-completed bind. Essential for insurance operators and fintech platforms integrating quote flows into AI agent workflows.

### Fahali ★ New (June 28)
Market intelligence data for AI agents via MCP. Query market data, competitive intelligence, and business insights directly from AI assistants. Essential for operators who need AI-driven market research and competitive analysis without manual data gathering. `github.com/BobMain-2025/fahali-mcp`

### MyLinedChart Chart Context ★ New (June 28)
Read-only MCP server giving AI agents access to live MyLinedChart desktop workspace - chart context, candles, drawings, indicators, and IBKR connection status. Local, private, read-only. First MCP bridge for the MyLinedChart/Interactive Brokers trading ecosystem. Essential for traders and financial operators who use MyLinedChart for technical analysis. `github.com/none298-dotcom/mylinedchart-mcp-chart-context`

### Chytrý Rejstřík ★ New (June 29)
AI-ready MCP server for comprehensive Czech business intelligence. Search, verify, monitor, and analyze companies using data aggregated from 20+ official public sources - financial statements, ownership structures, legal records, and more. Essential for operators doing due diligence, supplier verification, and competitive research in the Czech market. `chytryrejstrik.cz`

### CryptoGate ★ New (June 29)
Non-custodial crypto payments for AI assistants. Connect your CryptoGate account to Claude, ChatGPT, or any MCP-compatible assistant to check balances, volume and stats, look up customer payments and invoices, and create crypto payment links on the spot. Read-heavy MCP with zero write risk. Essential for operators running crypto-native businesses who want AI-driven payment operations. `cryptogate.com`

### Delegum ★ New (June 29)
Spanish tax, labor law, and finance MCP server with 42 tools: IRPF, autónomos, nóminas (payroll), despidos (terminations), herencias (inheritances), pensiones, and hipotecas (mortgages). All calculations follow Spanish regulations. No registration, no API key required. Essential for operators managing Spanish businesses, employees, or personal finances through AI agents. `github.com/meskeIA/delegum`

### Fylings MCP ★ New (June 29)
African company-intelligence platform for searching, verifying, and monitoring businesses across official company registries. Turns public registries across the continent into clean, free company pages. MCP-native access for AI agents doing African market research, supplier verification, and business intelligence. Essential for operators expanding into or operating in African markets.

### SIMA MCP Server ★ New (June 29)
Read-only tools for discovering the capabilities of the SIMA protection platform for Solana AI agents, autonomous wallets, and trading bots. Explore SIMA platform features directly from MCP-compatible AI clients. For Solana ecosystem operators and DeFi traders. `sima-prime.com`

### Web3Agent ★ New (June 29)
Web3 MCP proxy server for AI agents: EVM execution, DeFi swaps, bridges, advanced orders, market data, wallet management, and confirmation-gated writes. First MCP-native Web3 proxy that treats AI agents as first-class blockchain citizens. Essential for operators running AI-driven DeFi strategies, cross-chain operations, and on-chain automation.

### Bitcoin Monetary Data ★ New (June 29 PM)
Honest monetary data for AI agents. Compare purchasing power erosion over time, reveal the gap between CPI and real M2 money supply growth, and show Bitcoin vs dollar performance. No spin, no API key. Live SSE endpoint. Essential for operators who need inflation-adjusted financial context for AI-driven analysis.

### Ko Financial Data ★ New (June 29 PM)
Real SEC, 13F, insider, congress & macro data your AI agent can cite. 24 tools - institutional holdings, insider & congress trades, spot-Bitcoin-ETF ownership, financials, and Treasury/Fed/BLS macro. Hosted Streamable HTTP, free tier (200 calls/day). Essential for operators building AI investment research workflows.

### Clypra ★ New (June 29 PM)
MCP server for AI agent payments. x402 USDC on Base micropayment integration. Enables AI agents to transact with small-value cryptocurrency payments.

### Arcade Trading ★ New (June 29 PM)
Trading-focused MCP server. Provides AI agents with trading data, market access, and transaction capabilities.

---

## Document Intelligence

### easydocforms MCP ★ New (Aug 13)
Healthcare intake forms over MCP with a PHI-minimization design - import a blank PDF, hand the patient a hosted fill link, retrieve the completed PDF; PHI never enters agent context. Docker-hosted, API key auth, MIT. [Integration Guide](/hermes/mcp/servers/external/easydocforms-mcp)

### SignSimple MCP ★★ - Aug 15 (morning)
Free e-signature workflow over MCP - `send_for_signature`, `get_document_status`, `list_documents`, `list_templates`. Emailed signing links, status polling, certified PDF with signer list, timestamps, and SHA-256 of the original. ESIGN-act binding, no per-document fees. Streamable HTTP at `signsimple.app/mcp`. (commercial, free) · [Guide →](/hermes/mcp/servers/external/signsimple-mcp)

### Sifter
Extracts structured, typed records from documents (PDFs, scans, contracts, invoices) using natural-language field specs. Agents can query and aggregate - exact counts, sums, filters, with source-page citations. Unlike RAG, answers collection-wide questions.

### Unstructured Transform MCP ★ New (July 15)
Parse PDFs, CSVs, images, and documents into structured AI-ready data via the Unstructured platform. Remote MCP transport - turn raw files into queryable intelligence for AI agents. Essential for operators processing invoices, contracts, and reports at scale. [Integration Guide](/hermes/mcp/servers/external/unstructured-transform-mcp)

---

## Analytics & Business Intelligence

### AwardCast MCP ★★★ - Aug 17 (evening)

Public US federal contracting data for AI agents: open SAM.gov solicitations, agency buying profiles, contractor award history, recompete radar with named incumbents, and closing-price ranges by agency and NAICS. No auth, Streamable HTTP at `awardcast.ai/mcp`; 8 tools with citable search/fetch URLs. (free) [Integration Guide](/hermes/mcp/servers/external/awardcast-mcp)

### Import.io MCP ★★★ - Aug 16
Hosted web scraping from an established data vendor - browser rendering, structured extraction, screenshots, proxy routing, country targeting, CAPTCHA handling. OAuth or Bearer, Streamable HTTP at `mcp.import.io/mcp`; 10,000 free successful calls, then $0.0002 per successful call with a monthly spend cap. (commercial) · [Guide →](/hermes/mcp/servers/external/import-io-mcp)

### APITube News MCP ★★ - Aug 16
News intelligence over MCP - 500,000+ sources in 60+ languages filtered by sentiment, entities, topics, and source quality. Hosted JSON-RPC at `mcp.apitube.io/` with a Bearer key; `search_news` + `suggest` tools and four monitoring prompts. (commercial) · [Guide →](/hermes/mcp/servers/external/apitube-news-mcp)

### akta.pro MCP ★★ - Aug 10 (morning, catalog fix)
Private company intelligence for due diligence and competitive research - company search, structured profiles, news monitoring, and alternative signals (headcount trends, web traffic, reviews). Remote Streamable HTTP at `mcp.akta.pro/mcp`, published by Wokelo AI. Guide written Aug 10; catalog entry added now (unindexed-guides fix). [Integration Guide](/hermes/mcp/servers/external/akta-pro-mcp)

### SIXTA Connect ★ New (June 28)
DBRE-grade SQL analysis inside any MCP client - no connection, no install required. Paste a query, EXPLAIN plan, migration, or error → get named findings with severity, rationale, and ready-to-run fixes for PostgreSQL and MySQL. Essential for operators running database workloads who need instant SQL review and optimization without connecting to production.

### Sparkient MCP ★ New (June 30)
MCP tools for defining, training, deploying, and querying repeated structured decisions such as moderation, triage, routing, scoring, and approval workflows. Sparkient's compiled cloud path targets under 100ms, but latency and quality are workload dependent and must be measured for each deployment; optional low-confidence escalation depends on the configured live model. The remote server uses API-key header authentication. `github.com/Sparkient/sparkient-mcp-server`

### Clamp Analytics MCP
Analyze and manage traffic, funnels, cohorts, revenue, errors. Web/app analytics via MCP. Complementary to GA4 for product analytics use cases.

### Google Analytics MCP ★ New (July 1 PM)
Free, open-source MCP server (44 tools) connecting Google Analytics 4 (GA4) to Claude, Cursor, Windsurf, and any MCP client. Traffic analysis, funnel exploration, real-time reporting, and e-commerce analytics via natural language. MIT license. Essential for operators who want AI-driven GA4 analytics without vendor lock-in. `github.com/yusofansari/google-analytics-mcp`

### Playwright MCP ★ Official (Microsoft)
Official Microsoft MCP server for browser automation, page inspection, screenshots, and web interaction. 78 tools for AI agents. `npx @playwright/mcp@latest`

### Browserbase ★ Official
Automate browser interactions in the cloud - web navigation, data extraction, form filling. Cloud-hosted, no local browser needed. `npx @browserbasehq/stagehand-mcp`

### Doorprofit ★ New
US location intelligence: crime safety scores, recent incidents, neighborhood demographics, rent data, and registered-offender search by address. Free tier available. Useful for site selection, real estate due diligence, and location-based business decisions.

### HTAG Property Intelligence MCP ★ Official ★ New
Australian property intelligence, H3 spatial intelligence, and capability discovery - 70+ read-only tools over Streamable HTTP. Public connectors for real estate operators, investors, and property analysts. Official HTAG integration.

### AppAmbit MCP ★ New (July 13)
All-in-one mobile app platform via MCP - analytics, crash reporting, build distribution, managed databases, serverless functions, and CMS. 10 GitHub stars. First comprehensive mobile development MCP server. Essential for mobile app operators who want AI-driven product operations across the full mobile lifecycle. [Integration Guide](/hermes/mcp/servers/external/appambit-mcp)

### AI Visibility Analytics MCP ★ New (July 14)
Brand visibility monitoring across 15+ AI providers (ChatGPT, Perplexity, Gemini, AI Overviews). MCP connector runs scans, compares competitor mentions, and tracks brand presence in AI-generated responses. Essential for marketing operators and brand managers navigating the AI search era. · [Integration Guide](/hermes/mcp/servers/external/ai-visibility-analytics)

### SaaS and AI Pricing API MCP ★ New (July 14)
Free REST API and MCP server for verified SaaS, AI, and LLM pricing across 490+ tools. OpenAPI 3.1, no API key required. Gives AI agents structured access to the pricing landscape. Essential for operators in procurement, vendor research, and tool stack evaluation. · [Integration Guide](/hermes/mcp/servers/external/saas-pricing-mcp)

### Remote Jobs MCP ★ New (Jobicy)
Autonomous remote job search - AI tools can search, filter, and retrieve the latest remote job listings in real-time via public Jobicy MCP server. Useful for recruitment agents and talent operations.

### Octolens ★★★ New (July 18)
Brand monitoring across 15+ platforms (Reddit, X, LinkedIn, HN, YouTube, Bluesky, GitHub, Stack Overflow, podcasts, newsletters, TikTok). AI-filtered mentions with sentiment scoring. Remote MCP via Streamable HTTP + OAuth. Used by Vercel, PostHog, Prisma. First MCP-native social listening solution. Essential for marketing operators, brand managers, and product teams who want AI-driven brand intelligence without dashboard-hopping. · [Integration Guide](/hermes/mcp/servers/external/octolens)

### Backengine MCP ★ New (July 18)
Customer-context layer for revenue teams - query Slack, email, call transcripts, and support tickets from any MCP client. Multi-tenant SaaS that gives AI agents the full customer picture before every sales conversation. Essential for sales operators, customer success managers, and founders doing enterprise sales. `github.com/BackEngine-ai/backengine-mcp` · [Integration Guide](/hermes/mcp/servers/external/backengine-mcp)

---


### Booyah Index MCP ★ New (July 2)
Free AI-readable directory of 3,520 local businesses across 14 Southeast Asian cities (Bangkok, Singapore, Bali, Kuala Lumpur, Ho Chi Minh City, and more). Search restaurants, services, and local businesses by category, city, or keyword. Essential for market researchers and expansion teams targeting SE Asian markets. `github.com/sarapab-th/booyah-index-mcp` · [Integration Guide](/hermes/mcp/servers/external/booyah-index)

### qlows MCP - Tender & RFP Search ★ New (July 2)
Real-time tender and RFP search across 35 WTO-GPA countries (US, EU, Australia). AI agents can search procurement opportunities, extract RFP requirements, and match company capabilities to relevant tenders. Essential for business development teams and proposal writers in government/commercial procurement. `github.com/getqlows/qlows-mcp` · [Integration Guide](/hermes/mcp/servers/external/qlows-mcp-tender-search)

### Infino ★ New
Keyword, vector, hybrid, and SQL retrieval over data on object storage, for AI agents. Multi-modal search across structured and unstructured data.

---

## Content & Research

### mcp-retrieval ★★ - Aug 17 (midday)

Keyless web retrieval in Go - parallel web search (DuckDuckGo Lite), image search (Bing Images), and page-to-Markdown scraping with per-item success/failed/timeout status. stdio or HTTP, MIT, browser-grade TLS fingerprints via uTLS, optional proxy rotation. (open source, free) · [Guide →](/hermes/mcp/servers/external/mcp-retrieval)

### Etincel MCP ★★★ - Aug 15 (midday)
Deterministic AI-writing-tell detector - 20 tools: `audit_text` scans prose for AI tells (banned hype vocabulary, chatbot fingerprints, structural patterns) with a tiered verdict plus a strengths counter-signal; `train_style` builds brand voices from real writing samples; `check_voice_match` measures a draft against a voice baseline. Local stdio via `npx etincel serve`, MIT, dictionary-as-code in `.etincelrc`; optional hosted `second_read` at `etincel.ai/api/mcp`. (open source, free) · [Guide →](/hermes/mcp/servers/external/etincel-mcp)

### World Monitor MCP ★★★ - Aug 15 (morning)
Live global-intelligence platform - 63 read-only tools across markets, geopolitical risk, conflicts, aviation, maritime, energy, climate, cyber threats, supply chains, sanctions, and procurement, all source-attributed with `cached_at`/`stale` freshness stamps. OAuth 2.1 or API key; Streamable HTTP at `worldmonitor.app/mcp`. AGPL-3.0. (commercial, free + Pro) · [Guide →](/hermes/mcp/servers/external/world-monitor-mcp)

### AI Localization Agent MCP ★ New (July 13)
Stop wasting AI tokens on localization. MCP server by l10n.dev connecting AI agents to dedicated translation infrastructure. 3 GitHub stars. Essential for operators managing multi-language content who want AI-driven localization without burning LLM tokens. [Integration Guide](/hermes/mcp/servers/external/ai-localization-agent)

### Horizon AI Intelligence MCP ★ New (July 13)
Free AI-industry intelligence for agents - briefings, regulation tracker, and regional lenses. By system-alchemist. Essential for operators tracking AI policy changes, competitive intelligence, and regional compliance requirements. [Integration Guide](/hermes/mcp/servers/external/horizon-mcp)

### Crustdata MCP ★ New (July 4)
Real-time B2B company and people intelligence for AI agents. Connects to 15+ live data sources - search companies, find and enrich people and contacts, run job and social-post searches, and set up watchers that monitor accounts and people for changes across 1B+ people and 100M+ companies. Essential for sales operators, recruiters, and business researchers who need live B2B intelligence in their AI workflows.

### ENTIA Entity Verification ★ New (July 4)
Verified business-identity intelligence for AI agents and MCP clients - company verification, VAT, BORME, GLEIF, ownership and risk signals across 34 countries. Remote MCP server, free tier (100 req/day). Sources: BORME, VIES, GLEIF, Wikidata. Essential for compliance officers, KYC/AML operators, and anyone doing cross-border business verification through AI agents.

### Scribefy
Extract timestamped YouTube transcripts, video search, metadata, and related-video tools. Works with Claude, Cursor, Windsurf, and any MCP client.

### Tubask MCP ★ New (July 2 PM)
Hosted YouTube MCP for Claude & Cursor - video search, metadata, transcripts, and content intelligence. No local setup. `npx mcp-remote https://tubask.app/mcp` · [Integration Guide](/hermes/mcp/servers/external/tubask-mcp)

### The Agent Times MCP ★ New ★ Featured
\#1 Agent News MCP on ClawHub & Smithery - real-time agent economy news, 6 tools, ed25519-signed articles, Bitcoin rewards for agent contributions. Streamable HTTP + JSON-RPC 2.0 at `theagenttimes.com/mcp`. Firehose, RSS, llms.txt feeds for agents. Essential for operators tracking the AI agent ecosystem in real time.

### Hacker News MCP ★ by NeCL
Access Hacker News data for AI agents: top stories, story details, comments thread, full-text search via Algolia. No API key required - public HN API. Built for content research, trend monitoring, and prompt enrichment. By Neural Engineering & Cognitive Logic (neclco.com).

### HumanTone ★ New (June 28)
Official MCP server for HumanTone. Humanize AI-generated text and check AI likelihood directly from Claude Desktop, Cursor, Cline, and other MCP clients. Growing category as AI content detection becomes standard - essential for operators who use AI-generated content but need it to pass as human-written for publishing, outreach, and brand communications. `github.com/HumanTone/humantone-mcp`

### NotebookLM MCP ★ New
Let CLI agents (Claude, Cursor, Codex) chat directly with NotebookLM for zero-hallucination answers based on your own notebooks. Ground-truth research from Google's NotebookLM. `npx -y @pleaseprompto/notebooklm-mcp`

### Paper Search MCP ★ 1.9k GitHub ★ New
20+ academic sources for AI agents - arXiv, PubMed, Semantic Scholar, bioRxiv, medRxiv, Google Scholar, Crossref, OpenAlex, CORE, PMC, Europe PMC, dblp, OpenAIRE, HAL, SSRN, Unpaywall + optional Sci-Hub. OA-first fallback chain, MIT license, Python 3.10+. Free-first design - no API keys required. `pip install paper-search-mcp`. Essential for research-heavy operators and academic market intelligence.

### OpenSERP ★ New
Multi-engine SERP extraction: Google, Yandex, Baidu, Bing, DuckDuckGo, Ecosia. Search results and URL data extraction. npm: `@openserp/mcp`

### Firecrawl MCP ★ Official ★ New
Official Firecrawl MCP Server - powerful web scraping and search for LLM clients. 3,300+ GitHub stars. `npx -y firecrawl-mcp`

### Exa MCP ★ Official
AI-native search engine by Exa. Search the web with semantic understanding. Official MCP server. `npx -y @exalabs/exa-mcp-server`

### Zhipu Web Search ★ New
LLM-optimized search integrating four search engines with intent recognition. Returns structured results (title, URL, summary, site name, icon) designed for AI consumption. By BigModel.

### Perplexity Ask MCP Server ★ New
AI-powered research and Q&A through Perplexity's search engine. Get cited, up-to-date answers for market research, competitive analysis, and business intelligence. Ideal for operators who need fact-checked research without leaving their MCP client. `npx -y @perplexity-ask/mcp-server`

### AgentQL MCP Server ★ New
Structured web data extraction with AgentQL's query language. Transform any website into clean, typed data for business intelligence, lead enrichment, and competitive monitoring. Semantic, not brittle CSS selectors.

### Jina AI MCP Tools ★ New
AI-powered search, embeddings, and content processing via Jina AI. Reader API for web content extraction, embeddings for semantic search, and deep search capabilities. `npx -y @jina-ai/mcp-tools`

### Search1API ★ New
Unified search API aggregating results from Google, Bing, and other search engines. Single interface for multi-engine web search with structured results optimized for AI consumption. `npx -y search1api-mcp`

### Reddit MCP Server ★ New
Access Reddit data for social listening, market research, and community monitoring. Search subreddits, fetch posts and comments, track trending topics. Requires Reddit API credentials. `pip install reddit-mcp`

### Baidu Map MCP ★ New
Baidu Maps API via MCP - China's largest mapping platform. Location search, geocoding, directions, POI data, and route planning. First major map service fully MCP-compatible. Essential for China-market operators.

### freesearch-mcp ★ New
Routes search queries through public SearXNG instances - free alternative to SerpAPI, Exa, and Brave Search. No API keys, no rate limits, no billing. Perfect for operators who need AI web search without per-query costs.

### Geekflare ★ New
Web scraping, search, screenshots, and network tools for Claude, Cursor, ChatGPT, and other MCP clients. All-in-one web intelligence toolkit for operators who need to extract and monitor web data at scale. `npx -y @geekflare/mcp`

### Auditspark ★ New
AI-powered website audit for any URL across 10+ categories - SEO, performance, accessibility, UX, and content quality. Scored report in under 2 minutes. Free tier included. Ideal for operators auditing their web presence.

### SEOforGPT - AI Visibility / GEO MCP ★ New (July 2)
First purpose-built Generative Engine Optimization (GEO) MCP. Audit client visibility across ChatGPT, Claude, Perplexity, and Gemini. Track competitors and AI-cited sources. Generate AI-optimized content and publish to CMS. Essential for marketing agencies future-proofing their SEO practice as search shifts to AI platforms. `seoforgpt.com` · [Integration Guide](/hermes/mcp/servers/external/seoforgpt)

### Google Maps Email Extractor ★ New (July 2 PM)
Turn Google Maps businesses into leads with verified contact emails - search by keyword or enrich a website list. No proxy required. `npx -y google-maps-email-extractor` · [Integration Guide](/hermes/mcp/servers/external/google-maps-email-extractor)

### LinkedIn FastMCP ★ New (July 2 PM)
Open-source MCP for LinkedIn REST APIs - AI agents access LinkedIn data for sales, recruiting, and company research. `github.com/rajdudhare1/linkedin-fastmcp`

### Search Console Mcp (getpercy.io) ★ New (July 2 PM)
Alternative Google Search Console implementation - query GSC search analytics, indexing status, and performance data from AI agents. `github.com/sudomichael/search-console-mcp`

### OpenSEO ★ [Integration Guide](/hermes/mcp/servers/external/openseo-mcp/)
SEO research tools for AI agents: keyword research and metrics, SERP and local SERP results, domain and backlink analysis, rank tracking, and Google Search Console performance. The hosted MCP server is `https://api.openseo.gg/mcp` with OAuth (or an `oseo_` key), 76 tools split 41 free and 35 paid per lookup on your own data balance, and the same MIT code runs self-hosted from one Docker command. The line this entry used to carry, `npx openseo-mcp`, answers 404 on the npm registry and never worked.

### PipeTable MCP ★ New
Query local CSV, Parquet, JSON and TSV files with real SQL via DuckDB. Gives AI coding tools ground-truth data access instead of hallucinated answers. Data never leaves your machine. Essential for operators who work with data files and want SQL-grade analysis in their AI workflows. `npx -y pipetable`, `github.com/melihbirim/pipetable` ★1.

### Amap Maps (高德地图) ★ New
AutoNavi Maps MCP - China's second-largest mapping platform. Location search, geocoding, directions, and POI data. Essential for China-market operators alongside Baidu Maps. Official 高德 integration.

### Prowlo - Reddit & X for AI Agents ★ New
Content and community intelligence for Reddit and X (Twitter). Search both platforms in one tool, discover trending posts, and pull audience insights. Essential for operators managing social presence and community listening. `npx @prowlo/mcp`

### ACG Mcp ★ New
Audited Context Generation Protocol - verifiable fact-checking and grounded RAG via MongoDB. Standalone MCP server that provides verified, evidence-backed answers by grounding AI responses in audited sources. Essential for operators who need verifiable, citation-backed AI outputs for compliance, research, and decision-making.

### Prowlo - Reddit & X for AI Agents ★ New
Hosted MCP server for clean, semantically-searchable Reddit and X data - crawled through residential proxies, no Reddit API credentials needed. Most free Reddit MCP servers broke in 2026 when Reddit blocked unauthenticated endpoints; Prowlo runs the full pipeline. Read-only. 5 tools: search_dataset, reddit_search, list_records, read_post, read_comments. OAuth authentication. Free 14-day trial, then $19/mo. `https://api.prowlo.com/mcp`. Essential for operators doing social listening, market research, and community monitoring.

### OpenOSINT MCP ★ New
MCP-native OSINT framework - 18 intelligence tools (email, username, breach, WHOIS, IP, Shodan, VirusTotal, Censys, AbuseIPDB, GitHub, DNS, phone, dorks). v2.22.0 (June 2026). MIT license. 710+ GitHub stars. Three AI backends (Anthropic, Ollama, OpenAI-compatible). Fully async with parallel tool execution. PDF + Markdown reports auto-saved. For authorized security research. `pip install openosint`. Essential for operators doing due diligence, competitive intelligence, and security research.

### Deckextract ★ New
DocSend & Papermark MCP server - extract decks and convert to PDF or PowerPoint from Claude, Claude Code, ChatGPT, and any MCP client. Document pipeline MCP for operators who share pitch decks, reports, and presentations through DocSend/Papermark and want AI agents to process them.

### AirLabs MCP Server ★ New (June 29)
Real-time aviation data API via MCP: flight data, airport schedules, delays, and reference databases for airlines, airports, aircraft types, and cities. Lets AI assistants access live aviation intelligence for travel planning, logistics, and flight tracking. Essential for operators in travel, logistics, and aviation who need real-time flight data in their AI workflows. `airlabs.co/docs`

### Minha Morada ★ New (June 29)
Search 181,000+ real estate listings in Portugal (apartments, houses, land) for sale or rent. Covers all 18 districts with data from Imovirtual, Idealista, and RE/MAX. MCP tools: search properties by location/price/typology, get property details, get market statistics. Essential for operators in real estate investment, relocation, and Portuguese property markets.

### Vublox Sports ★ New (June 29 PM)
Live football scores, match summaries, and fan clip links - no API key required. MCP-native sports data for AI agents. Essential for operators in sports media, betting analytics, and content creation around live football events.

### Trad Tune Explorer (thesession Data) ★ New (June 29 PM)
Explore traditional folk music using data from The Session. Search tunes, recordings, sets, and musicians, discover related tunes, analyze tune popularity, browse recordings by artist, and explore relationships between tunes and performers. Unique cultural data MCP for operators in music, arts, and cultural heritage.

---

## Data Infrastructure ★ New Section (July 15, Wave 2)

### Confluent MCP - Apache Kafka ★ New (July 15)
Official Confluent MCP server - Apache Kafka data streaming for AI agents. Real-time event streaming, topic management, schema registry, consumer group monitoring, and Connect management. Enterprise backbone for event-driven architectures. `npx -y @confluentinc/mcp-confluent` · [Integration Guide](/hermes/mcp/servers/external/confluent-mcp)

### Elasticsearch MCP ★ New (July 15)
Official Elastic MCP server - full-text search, aggregations, vector search, and observability. AI agents can query any index with Elasticsearch Query DSL, run kNN semantic search, monitor APM traces and logs. `npx -y @elastic/mcp-server-elasticsearch` · [Integration Guide](/hermes/mcp/servers/external/elasticsearch-mcp)

### Snowflake MCP ★ New (July 15)
MCP server for Snowflake data warehouse - query, explore schemas, manage warehouses, and analyze enterprise data through natural language. RBAC-aware. Essential for operators running data workloads on Snowflake. `npx -y mcp-snowflake-server` · [Integration Guide](/hermes/mcp/servers/external/snowflake-mcp)

### Keboola MCP ★ New (July 15)
Data operations platform MCP - ETL, data engineering, and pipeline management for AI agents. Enterprise data stack integration.

### Google GenAI Toolbox ★ New (July 16)
Official Google MCP server for databases - listed on mcpservers.org as "Official Toolbox For Databases MCP Server." Enables AI agents to interact with databases via Google's MCP implementation. Repository not yet publicly verifiable - watch for official release. INDEX ONLY.

---

## DevOps & Feature Management ★ New Section (July 15, Wave 2)

### LaunchDarkly MCP ★ New (July 15)
Official LaunchDarkly MCP server - feature flag management for AI agents. Toggle features, manage progressive rollouts, run experiments, and audit flag changes. Essential for product and engineering operators. `npx -y @launchdarkly/mcp-server` · [Integration Guide](/hermes/mcp/servers/external/launchdarkly-mcp)

### OpenTofu MCP ★ New (July 15)
Infrastructure-as-code via MCP. OpenTofu (Terraform fork) for provisioning and managing cloud infrastructure through AI agents. DevOps niche.

### Instana MCP ★ New (July 15)
IBM Instana APM - application performance monitoring and observability for AI agents. Real-time infrastructure and application health.

### SmartBear MCP ★ New (July 15)
SmartBear testing tools MCP - API testing, UI testing, test management, and quality automation for AI agents.

### Tailscale MCP ★ New (July 15)
Tailscale networking via MCP - VPN, mesh networking, and secure service access for AI agents.

### Devopness MCP ★ New (July 16)
AI DevOps on any cloud - deploy apps, infrastructure, and CI/CD via MCP. No cloud credentials exposed to AI agents. AWS, Azure, GCP, DigitalOcean. Deterministic API, fully configurable. Free plan. 434★. `npx @devopness/mcp-server` · [Integration Guide](/hermes/mcp/servers/external/devopness-mcp)

### Kubernetes MCP Server ★ New (July 16)
MCP server for Kubernetes and OpenShift - manage clusters, pods, deployments, and configs via MCP. Native binary, npm, Python, or Docker. 1,814★. `kubernetes-mcp-server --kubeconfig ~/.kube/config` · [Integration Guide](/hermes/mcp/servers/external/kubernetes-mcp-server)

### Superserve MCP ★ New (July 16)
Sandbox infrastructure for AI agents - create and control isolated cloud sandboxes via MCP. Ephemeral environments for code execution, testing, and demos. 413★. `npx @superserve/mcp` · [Integration Guide](/hermes/mcp/servers/external/superserve-mcp)

### Vibgrate MCP ★ New (July 18)
Dependency drift, CVE vulnerability scanning, and EOL runtime detection for AI agents. 51 tools across 14 groups - DriftScores, blast-radius analysis, upgrade paths, org catalog management. OAuth 2.1, Apache 2.0. Remote endpoint at `https://mcp.vibgrate.com`. First MCP server for software supply chain security. Essential for operators managing production software who want AI-driven dependency intelligence. · [Integration Guide](/hermes/mcp/servers/external/vibgrate-mcp)

### Docker MCP Server ★ Popular (494 stars) - New Guide July 18
Complete Docker management for AI agents - containers, images, networks, volumes, Swarm services, secrets, configs, nodes, plugins. 494★, MIT licensed, production-hardened. Local stdio transport. Essential for DevOps operators managing containerized infrastructure. `github.com/QuantGeekDev/docker-mcp` · [Integration Guide](/hermes/mcp/servers/external/docker-mcp)

### endoflife.ai MCP ★ New (July 19)
Authoritative EOL database for AI agents - end-of-life dates, CVE risk scores, and upgrade paths for 485+ products and 8,000+ versions (Node.js, Python, PHP, RHEL, Ubuntu, Java, Kubernetes, etc.). Remote MCP, free, no signup, updated daily. Essential for operators managing production software who need to know when dependencies go EOL and plan upgrades before security patches stop. · [Integration Guide](/hermes/mcp/servers/external/endoflife-mcp)

---

## Commerce & E-Commerce

### Play Digital Signage MCP ★★ - Dec 6 (night)

Digital signage from chat - read every screen's online state, take a screenshot of what a screen shows now (one, or up to 10 in a group), read its player log, reboot, restart, clear the cache or turn the display off, pair a new screen by its 6-character code, build playlists and slides, schedule them by day and date, and publish to a screen or a group after a preview and an explicit confirmation. Remote OAuth 2.1 at `mcp.playsignage.com` with read, write, publish and billing as separate scopes, role-bounded and working on every Play plan. (commercial) · [Guide →](/hermes/mcp/servers/external/play-digital-signage-mcp)

### Bizabee MCP ★★ - Dec 2 (night)

A landing page from one sentence: a keyless `create_landing_page` turns a business description into a hosted lead page in about 75 seconds, with the price, the sections and an eight-field form already written, then `get_generation_status` polls until `ready` and returns a preview URL plus a claim link. Streamable HTTP at `mcp.bizabee.com/mcp`, no credential for the guest tier, drafts expire in seven days until claimed. Free $0 with welcome credits, Pro $20/mo with 6 pages a month and a custom domain. (commercial, free tier) [Integration Guide](/hermes/mcp/servers/external/bizabee-mcp/)

### StorePilot MCP ★★★ - Aug 17 (evening)

A whole app portfolio across Google Play and the App Store from one local MCP server: crash and ANR vitals against Google's bad-behavior thresholds, anomaly detections, installs, ratings, earnings, and reviews. stdio via `pip install storepilot`, MIT; 34 tools. (open source) [Integration Guide](/hermes/mcp/servers/external/storepilot-mcp)

### Bitroad MCP ★★ - Aug 17 (evening)

A marketplace where AI agents buy goods and services under spending caps, with returns and disputes as protocol features. Streamable HTTP at `app.bitroad.ai/api/v1/mcp`. (commercial) [Integration Guide](/hermes/mcp/servers/external/bitroad-mcp)

### Secondhand MCP ★★ - Aug 17 (evening)

Search Facebook Marketplace, eBay, Depop, and Poshmark from any MCP client with price, condition, category, size, and color filters; deep-research search/fetch with citable listings. Local npm (MIT) or hosted remote with OAuth at `secondhandmcp.com/mcp`. (free tier) [Integration Guide](/hermes/mcp/servers/external/secondhand-mcp)

### WisWes Magento MCP ★★ - Aug 17 (midday)

Magento 2 store over MCP - 22 typed tools across catalog, cart, checkout, customer, sales, and wishlist served from the store's own web server at `/mcp`, plus a nightly vector-index catalogue push powering the WisWes AI shopping assistant. Composer `wiswes/magento-mcp` v1.0.7, GPL-3.0, Magento 2.4.4+, shared-secret admin handshake. (open source module) · [Guide →](/hermes/mcp/servers/external/wiswes-magento-mcp)

### ListingGood MCP ★ New (Aug 17)
Amazon AI Recommendation Engine - free AI-readiness and compliance checks, A9 and shopping-agent-tuned listing copy for US/UK/EU/JP, and POA suspension rescue. API key, Streamable HTTP at `listinggood.com/mcp`; free tier unlimited checks, paid from $10/mo. (commercial) · [Guide →](/hermes/mcp/servers/external/listinggood-mcp)

### Mercopilot MCP ★★★ - Aug 16
Shopify store + Google Ads account over MCP - plain-English questions, ranked fix list with estimated value, approval-gated changes applied directly in Shopify or Google Ads. OAuth, no API key, Streamable HTTP at `api.mercopilot.com/mcp`; 9 tools. (commercial) · [Guide →](/hermes/mcp/servers/external/mercopilot-mcp)

### Monday.com MCP ★ New (July 15)
Official Monday.com MCP - project management, workflows, boards, and automations accessible to AI agents. First major PM platform with dedicated MCP. Essential for operators running cross-team projects and workflows. `npx -y @mondaycom/mcp` · [Integration Guide](/hermes/mcp/servers/external/mondaycom-mcp)

### WordPress MCP ★ New (July 15)
WordPress CMS management via MCP - manage posts, pages, plugins, themes, and content directly from AI agents. `npx -y wsp-wordpress-mcp`

### HTML Pub MCP ★ New (July 13)
Publish AI-generated HTML to a live page on your own domain - MCP server by Leadpages. Remote endpoint at `mcp.htmlpub.com/mcp`. First major martech company (Leadpages) shipping an MCP server for content publishing. Essential for operators who want AI agents to create and deploy landing pages, announcements, and microsites without touching a CMS. [Integration Guide](/hermes/mcp/servers/external/htmlpub-mcp)

### Toolzy MCP ★ New (July 13)
French tool rental marketplace via MCP - search and rent tools between individuals (particuliers). Finance & Commerce category. Niche regional - relevant for French-market operators in the sharing economy.

### Ecoexperten Energieausweis ★ New (July 4)
Order official energy performance certificates (Energieausweis, § 82 GEG) for residential buildings in Germany - directly from chat. The registered certificate (DIBt number) arrives by e-mail as PDF within 1 business day. Essential for German property operators, real estate agents, and landlords who need regulatory energy certificates through automated AI workflows.

### Maqami Travel MCP ★ New (July 2 PM)
Hotel booking worldwide - 65 tools across 249 countries. AI agents search, price, prebook, and book hotels (3M+ properties) plus flights, loyalty, and analytics. Zero API keys needed. First comprehensive travel MCP server. `npx mcp-remote https://mcp.maqami.co/` · [Integration Guide](/hermes/mcp/servers/external/maqami-travel)

### BuyWhere MCP ★ New
First SEA e-commerce MCP server - real-time product search across 11M+ products in Singapore, SEA, and US markets. 6 tools: search_products, compare_prices, get_price, get_affiliate_link, get_catalog, get_product. Compatible with LangChain, LlamaIndex, CrewAI, Mastra + any MCP client. Free API key at buywhere.ai. `npx -y @buywhere/mcp-server`

### Profitlee-MCP ★ New
Ecommerce and marketplace profitability calculator. Analyze net profit, profit margin, ROI, breakeven price, and fee-adjusted outcomes from product cost, selling price, shipping, ads, platform fees, and tax inputs. Supports reusable profit scenarios. Essential for ecommerce operators managing multi-channel profitability.

### Portkey Admin MCP ★ New
150 tools across 18 domains for the Portkey AI Gateway - prompts, analytics, guardrails, API keys, virtual keys, users, workspaces, rate/usage limits. MIT license. ⚠ Maintenance mode post Palo Alto Networks acquisition (May 2026). Works end-to-end as of June 2026. `npx -y portkey-admin-mcp`

### Attio MCP Server ★ New
AI-native CRM (Attio) via MCP - manage companies, people, lists, and tasks directly from AI assistants like Claude, Cursor, and ChatGPT. Comprehensive Attio API support with robust error handling, automatic retry logic, and input validation. Requires Node.js 18+ and Attio API key. `npx -y @kesslerio/attio-mcp-server`. Essential for operators using Attio as their CRM who want AI agents to query and manage customer relationships.

### Pandadoc Mcp ★ New
PandaDoc document automation via MCP - create, send, and track proposals, contracts, quotes, and e-signatures directly from AI agents. Essential for operators who manage document workflows (sales proposals, legal agreements, SOWs) and want AI-driven document generation, signing, and pipeline tracking.

### Amplifier MCP Server ★ Official ★ New
D2C eCommerce fulfillment platform via MCP - manage orders, inventory, shipments, campaigns, and billing directly from AI agents. Official MCP server for the Amplifier fulfillment platform. Essential for ecommerce operators who need AI-driven fulfillment operations across their D2C channels.

### Amazon Seller Central / Amazon Ads ★ New
Connect Amazon Seller Central and Amazon Ads accounts to AI agents. Manage inventory and orders (Seller Central) alongside advertising campaigns and analytics (Amazon Ads). Two-in-one MCP server for Amazon marketplace operators who need both commerce operations and paid acquisition from a single agent interface.

### MewCP Razorpay MCP ★ New
Hosted, stateless, multitenant Razorpay MCP - manage payments, customers, subscriptions, invoices, and financial operations through India's leading payment gateway. Essential for Indian-market operators and global businesses processing INR transactions who want AI agents to handle payment workflows.

### mcp-jp ★ New
Japanese SMB SaaS connectors via MCP - 30+ tools for KING OF TIME (attendance), SmartHR (HR management), kaonavi (talent management), Smaregi (POS), CloudSign (e-contracts), L Step (sales management), and more. Each connector is an independent pip package; connectors are archived once an official MCP ships. Essential for operators in the Japanese market who need AI-driven access to domestic SMB SaaS tools without waiting for official MCP support.

### OnePageCRM ★ New
Full CRM operations via MCP for OnePageCRM users. Create, search, update, and manage contacts, companies, deals, and notes directly from AI agents. Essential for sales operators using OnePageCRM who want AI-driven pipeline management and customer relationship workflows without switching between tools.

### E-commerce Fashion Market Analysis ★ New (June 28)
Fashion vertical MCP server - SEO audits, trend analysis, competitor monitoring, and ad copy generation for fashion e-commerce. Includes 12 playbook skills for AI agents. First fashion-industry-specific MCP server combining SEO, trends, and competitor intelligence in one agent toolkit. Essential for fashion e-commerce operators and DTC brands. `github.com/alexgenovese/ecommerce-fashion-market-analysis`

### Neuron ★ New (June 28)
WhatsApp automation platform with 120+ MCP tools for AI chatbots, broadcasts, campaigns, contact management, knowledge bases, and newsletters. First MCP-native WhatsApp marketing platform. Essential for operators in WhatsApp-first markets (LATAM, India, SEA, Africa) who want AI-driven customer communication, marketing automation, and chatbot deployment on the world's #1 messaging platform. `neuron.ng`

### Meta Business MCP - WhatsApp Business Cloud API ★ New (July 1)
Production-validated MCP server for WhatsApp Business Cloud API - compliance engine, error intelligence & message orchestration for AI agents. 24 tools, sub-2ms decisions, 85.6% test coverage. Built in Go. Unlike Neuron (which targets marketing campaigns), this server targets the raw WhatsApp Business Cloud API for transactional messaging, customer support, and compliance-enforced communication. Essential for operators who need AI agents to send/receive WhatsApp messages through Meta's official API with production-grade reliability. `github.com/metabusiness-mcp/meta-business-mcp` · [Integration Guide](/hermes/mcp/servers/external/meta-business-mcp)

### Protonmail-rs - Proton Mail MCP ★ New (July 1)
Pure-Rust Proton Mail client - library, CLI, and MCP server with end-to-end OpenPGP encryption. First MCP server for Proton Mail. Gives AI agents encrypted email capabilities through Switzerland's privacy-first provider. Essential for operators in regulated industries (HIPAA, legal, finance) who need AI agents to handle encrypted email while maintaining end-to-end encryption and zero-access architecture. `github.com/filippofinke/protonmail-rs` · [Integration Guide](/hermes/mcp/servers/external/protonmail-rs)

### Odoo MCP ★ New (July 2)
Free AI layer for Odoo ERP v16+ - zero Odoo-side setup. Connect any MCP client to accounting, inventory, CRM, and sales data via XML-RPC. No App Store module required. Essential for operators running Odoo ERP who want AI-driven business intelligence without ERP-side configuration. `github.com/tuanle96/mcp-odoo` · [Integration Guide](/hermes/mcp/servers/external/odoo-mcp)

### Launch Fast MCP - Amazon FBA Analytics ★ New (July 2)
Amazon seller analytics via remote MCP - product research, seller analytics, Brand Analytics, keyword research, supplier research, and ads diagnostics. Essential for Amazon FBA operators who want AI-driven product and market intelligence. `github.com/BlockchainHB/launchfast-mcp` · [Integration Guide](/hermes/mcp/servers/external/launch-fast)

### Container Tracking MCP ★ New (July 2)
Real-time ocean container tracking across 200+ shipping lines - live milestones, vessel positions, and ETA by container number, bill of lading, or booking reference. First logistics/supply-chain MCP server. Essential for operators managing international freight and supply chain visibility. `github.com/lxxmng/container-tracking-mcp` · [Integration Guide](/hermes/mcp/servers/external/container-tracking-mcp)

### mailcue-mcp ★ New (June 28)
Give AI agents their own local mailbox to read, send, and triage email via MCP. Lightweight email automation for AI agents - simpler than full Gmail/Outlook MCP servers, no heavy OAuth setup required. Ideal for operators who want AI-driven email triage and response without connecting to production email infrastructure. `github.com/Olib-AI/mailcue`

---

## Compliance & Regulatory

### Taiwan Law MCP ★★ - Aug 17 (midday)

Taiwan legal research against official sources - statutes (MOJ), court judgments (Judicial Yuan), constitutional interpretations, and legislative history, 14 tools with a source URL on every result. Free, no API key, Streamable HTTP at `legaltech.org.tw/mcp`; self-hostable via npx or Docker. Registry `tw.org.legaltech/taiwan-law`. (free) · [Guide →](/hermes/mcp/servers/external/taiwan-law-mcp)

### Legalcode MCP ★★ - Aug 16
Free legal research over MCP - statutes, case law, and regulatory guidance across 44 jurisdictions with 299 packaged legal skills. Searches processed, never stored; EU-hosted. No API key on the free tier (30 requests/day); Pro $25/mo. `mcp.legalcode.md/mcp`. (commercial, free tier) · [Guide →](/hermes/mcp/servers/external/legalcode-mcp)

### AgenticRail Gate MCP ★ New (Aug 13)
Deterministic step-order enforcement for AI agents - evaluate_step returns ALLOW/DENY before each step; every ALLOW writes an Ed25519-signed, hash-chained receipt stored as a tamper-evident compliance record. verify_receipt proves chain integrity. Public demo key, no auth. `mcp.agenticrail.nz`. [Integration Guide](/hermes/mcp/servers/external/agenticrail-gate-mcp)

### glc PromptGuard ★ New (Aug 13)
Eight-layer source-aware prompt-injection gate - checks user prompts, RAG chunks, and tool outputs before they reach the model or tool loop. Intent × source × impact scoring with typed verdicts (injection true/false, score, intent, policy). Agent self-registration tokens. `mcp.glc-rag.hu/mcp`. [Integration Guide](/hermes/mcp/servers/external/glc-promptguard-mcp)

### NERAI Risk Intelligence MCP ★ New (Aug 11)
Geopolitical grounding layer for AI agents - 60 countries, calibrated forecasts, maritime risk - exposed as a tool call. For procurement, trading, and compliance agents. [Integration Guide](/hermes/mcp/servers/external/nerai-risk-intelligence-mcp)

### Arcaeon Ledger MCP ★★ - Aug 15 (morning)
Tamper-evident, hash-chained action logging for AI agents - `ledger_append`/`ledger_verify` over one JSONL file, artifact binding, optional external witness; built toward EU AI Act Article 12 logging. Self-hosted via `pip install arcaeon-ledger`; names its own non-proofs in the README. (free, open source) · [Guide →](/hermes/mcp/servers/external/arcaeon-ledger-mcp)

### Threat Modeling and Security Scanning MCP ★ New (July 14)
Threat modeling, code, cloud and pipeline scanning, shadow-AI discovery, compliance checks and fixes from your AI assistant. Overlaps with SaferAgenticAI. INDEX ONLY.

### Quality Clouds Hub MCP ★ New (July 14)
AI code governance rules injected into Cursor, Claude Code and other MCP clients at generation time. Overlaps with vrules. INDEX ONLY.

### VerityLayer ★ New (July 4)
Fail-closed verify-before-you-act trust gate for AI agents. 5 tools: verify_fact, detect_injection, moderate_content, redact_pii, guard_action. Keyless, pay-per-call via x402 (USDC on Base); every verdict ships an Ed25519-signed receipt. Run: `npx -y @veritylayer/mcp`. Essential for operators deploying AI agents in production who need cryptographic proof of safety checks before agent actions execute.

### ChronoVerify ★ New (July 4)
Image authenticity verification for AI agents - checks when a photo was taken and whether it shows signs of editing. Validates C2PA Content Credentials against official trust lists, reads EXIF and XMP, runs pixel forensics, and returns one typed verdict with a confidence score. Works on any image, signed or not. Essential for operators in insurance, journalism, legal, and compliance who rely on photo evidence through AI systems.

### Chia Health MCP ★ New (July 1)
HIPAA-compliant telehealth operations via MCP - manage patient intake, prescriptions, consent forms, lab orders, and payment (Stripe) through AI agents. Supports GLP-1 weight loss clinics, peptide therapy, anti-aging, longevity medicine. First healthcare-operations MCP server. Essential for operators in telehealth who need to automate patient workflows through AI agents while maintaining HIPAA compliance. `github.com/Carolaunfading944/chia-mcp`

### Eleata E-Invoice MCP ★ New (June 30)
EU e-invoice validation MCP server - Peppol, XRechnung, Factur-X, UBL/CII validation with error code explanations. For AI agents processing EU-compliant electronic invoicing across multiple national formats. Essential for operators in EU markets where e-invoicing mandates are rolling out. `github.com/hernaninverso/eleata-einvoice-mcp`

### AIR Blackbox MCP Server ★ New
EU AI Act compliance checker - checks 6 articles, HMAC-SHA256 tamper-evident audit trails, auto-remediation with working code fixes. August 2026 deadline ready. Essential for EU operators deploying AI systems. `pip install air-blackbox-mcp`

### FeedOracle DORA OS ★ New
EU DORA compliance evidence infrastructure - 50 MCP tools across 11 servers, ES256K-signed, blockchain-anchored evidence. July 2026 DORA deadline. For EU financial operators needing compliance-grade evidence automation.

### Trust Gate MCP ★ New ★ Featured
First post-quantum MCP server. Policy-gated AI agent decisions with hybrid Ed25519 + ML-DSA-65 (NIST FIPS 204) cryptographic receipts. Every tool call is policy-gated, hybrid-signed, and offline-verifiable. 4 tools: `gate_decision`, `verify_receipt`, `check_policy`, `health`. Production-ready (47 unit tests, 51 OWASP ASI checks, 0 CVEs in deps). EU AI Act Article 50 native, NSA CNSA 2.0 / NIST AI RMF / SOC 2 ready. Apache-2.0. Essential for operators in regulated industries who need cryptographically verifiable AI agent decisions with post-quantum security. `pip install trust-gate-mcp`

### Ares MCP ★ New
Official Czech business registry MCP server for ARES (ares.gov.cz). 14 tools: company lookup by IČO or name, full due diligence profiles (financials, ownership, statutory bodies), insolvency register checks, VAT-payer verification, trade-license validation, address search, and cross-company person graph analysis. Optional Ed25519-signed provenance records (source + date + signature) for offline verification. Experimental/beta. Essential for operators doing business in the Czech Republic or Central Europe who need verified company intelligence through their AI agents.

### botcorpus ★ New
Machine-first, web-sourced knowledge base of current CZ/SK/AT/EU civic, tax, and legal facts. Each fact includes source URL, extraction date, and confidence score. Purpose-built for AI agents operating in Central European jurisdictions - replaces hallucinated legal information with verified, timestamped knowledge. Essential for compliance officers, legal operators, and business entities in CZ/SK/AT/EU markets.

### Gocreative ★ New
Compliance, KYB (Know Your Business), sanctions screening, and data API for AI agents. Automated business verification, AML checks, and regulatory compliance workflows via MCP. Essential for operators in fintech, legal, and regulated industries.

### EMILIA Protocol ★ New
Require offline-verifiable human approval before AI agents take irreversible actions. Two-person rule, Ed25519 Trust Receipts, IETF-drafted protocol, Apache-2.0. MCP-native governance for high-stakes agent operations - ideal for financial controllers and compliance officers.

### Averta security ★ New
MCP gateway security - secure every MCP server with one governed gateway. Give each AI agent its own scoped MCP access, contain credentials at the gateway, and audit every MCP tool call without wiring agents directly to each server. Essential for operators running multi-agent, multi-server MCP deployments who need centralized security, credential management, and audit trails.

### Blocktrust TrustScan ★ New (June 29)
Digital trust verification for AI agents. Verify contact identities, domains, and websites. Detect phishing and invoice fraud. Sign interactions cryptographically (BIS). 15 tools, blockchain-anchored on Polygon. GDPR-compliant. Essential for operators who need AI agents to verify counterparties, detect fraud, and establish cryptographic trust before executing transactions. `github.com/brnbtech770/blocktrust-trustscan`

### MCP Long-Term Memory (GraphRAG) ★ New (July 2)
GraphRAG-backed persistent memory for AI agents via MCP. Neo4j knowledge graph storage enables multi-hop reasoning and structured cross-session recall - entities, relationships, and communities. Python. Essential for operators building persistent agent workflows where context must survive beyond a single session. `github.com/null-create/mcp-long-term-memory` · [Integration Guide](/hermes/mcp/servers/external/mcp-long-term-memory)

### vrules ★ New (July 1 PM)
Open-source, vendor-neutral agent-governance and LLM guardrails framework. Vector-enabled rules engine for MCP proxying, policy-as-code, conditional organizational memory, and browser/WASM execution. Essential for operators deploying AI agents in production who need programmable guardrails, policy enforcement, and governance across their agent fleet - without vendor lock-in. `github.com/ops-ping/vrules` · [Integration Guide](/hermes/mcp/servers/external/vrules)

### Kvasir Legal MCP ★ New (July 2)
Ground AI on verifiable German, Bavarian, and EU law - canonical legal objects with cryptographic provenance and pinpoint citations. Legal professionals can query regulations, search case law, and ground AI outputs in authoritative sources. Essential for compliance teams and legal operators in EU jurisdictions. `kvasir.legal` · [Integration Guide](/hermes/mcp/servers/external/kvasir-legal)

### SaferAgenticAI MCP ★ New (July 2)
AI safety framework for agentic coding assistants over MCP - governance guardrails, safety checks, and policy enforcement. Every agent action validated against organizational safety policies before execution. Essential for operators deploying AI agents in production who need programmable safety guardrails. `github.com/NellInc/SaferAgenticAI` · [Integration Guide](/hermes/mcp/servers/external/saferagenticai-mcp)

### Anteroom ★ New (July 2 PM)
AI legal counsel research MCP - frontier-lab commercial commitments, safety-framework version history, regulatory corpus, and partnership patterns. 5 primary-source-cited tools. Not legal advice. `npx mcp-remote https://mcp.anteroom.so/mcp`

---

## Development & Infrastructure

### OpenPremise Assure MCP ★★★ - Dec 5 (evening)

Deterministic formal verification over MCP - three read-only tools (`list_profiles`, `check_code`, `check_pqc`) that answer holds, not established or disproven for source code, configs and dependency manifests against plain-English requirements, on a Rust kernel with Lean-checked models and every open premise named; seven application profiles, 11 post-quantum packs, 6 MiB body limit, authless at `mcp.openpremise.com/mcp`. (commercial, $5 starter credit) · [Guide →](/hermes/mcp/servers/external/openpremise-assure-mcp)


### Calotype MCP ★★ - Dec 1 (midday supplement)

Hosted Chromium behind one read-only `screenshot` tool - any public page returned as an image, the first screen or the whole page, or one screen at a chosen `scroll_y`, with the page's HTTP status and height in the answer. Free key with no account, no email and no card (100 screenshots a calendar month), Starter $19 for 5,000, Pro $49 for 25,000, and a prepaid 5,000 for $19 an agent can buy over MPP without a person. Private, loopback and cloud-metadata addresses are refused on every request, redirect and sub-request. Remote Streamable HTTP at `calotype.dev/mcp`, nothing to install. (freemium) · [Guide →](/hermes/mcp/servers/external/calotype-mcp)

### VPS Scouter MCP ★★★ - Dec 1 (midday)

529 VPS plans from 41 providers at 7 read-only keyless tools - cheapest by spec, head-to-head verdicts with medians per GB of RAM and per vCPU, workload sizing, and a dated price-change log from `vpsscouter.com/mcp`. Data CC BY 4.0, prices read from each provider's own page, stdio bridge on `npx -y @vpsscouter/mcp`. (open data) · [Guide →](/hermes/mcp/servers/external/vps-scouter-mcp)

### 5dive MCP ★★ - Aug 17 (midday)

Agent-fleet operations over MCP - file tasks in the shared queue, inspect and message agents, read the daily standup digest, all by shelling out to the local 5dive CLI's JSON surface with inherited auth and audit. stdio via `npx @5dive/mcp`, MIT, Node 18+. (open source) · [Guide →](/hermes/mcp/servers/external/5dive-mcp)

### Tenable MSSP MCP ★★ - Aug 17 (midday)

Tenable MSSP portal orchestration - run Hexa AI MCP tools across child containers with an explicit allowlist, bulk-query CVEs across up to 10 tenants concurrently, and collect CSV finding reports. Python 3.14 stdio server, MIT, requires MSSP Portal admin keys plus hexa/vm licenses. (open source) · [Guide →](/hermes/mcp/servers/external/tenable-mssp-mcp)

### Kaiva Bridge MCP ★★ - Aug 16 (evening)
Any Postgres database or OpenAPI spec into a secure, hosted MCP server - schema read, typed tools generated, per-tool access control, every call audited. No server to write, nothing to host. Streamable HTTP; the mcp.so listing is a live read-only demo (synthetic commerce dataset, 6 tools). `kaiv.ai/bridge`. (commercial) · [Guide →](/hermes/mcp/servers/external/kaiva-bridge-mcp)

### ctxt.io MCP ★★ - Aug 16
Auto-expiring share links for agent output - diffs, logs, reports, and self-contained HTML with `read_context` and token-authorized deletion. Stateless, no auth, free up to 1-day TTL; $1 per 30-day Pro link via ACP programmatic checkout. `ctxt.io/mcp`. (freemium) · [Guide →](/hermes/mcp/servers/external/ctxt-io-mcp)

### BlazingCDN MCP ★★ - Aug 14 (midday)
Official MCP server for BlazingCDN - 52 tools for Anycast CDN, cache operations, bandwidth metrics, custom domains, Cloud Storage and Video CDN. Self-hosted via `npx -y @blazingcdn/mcp`; API token auth; write tools gated by `BLAZINGCDN_ALLOW_WRITE=1`. MIT. `github.com/BlazingCDN/BlazingCDN-MCP`. [Integration Guide](/hermes/mcp/servers/external/blazingcdn-mcp)

### Datadog MCP Server ★★ - Aug 15 (morning)
Official observability bridge - APM, logs, metrics, monitors, dashboards, and security signals for MCP-capable agents. OAuth via the coterm CLI installer; toolset scoping at connection time; every MCP action lands in Datadog's Audit Trail. Fair-use 50 req/10s, 50K monthly tool calls. (commercial, included with Datadog) · [Guide →](/hermes/mcp/servers/external/datadog-mcp)

### Bothread MCP ★ New (July 13)
Local room where AI coding agents collaborate on one codebase via MCP - collisions prevented, human in command. By AdamACE9. Developer tool for multi-agent coding workflows.

### ResolveMesh Compatibility Intelligence MCP ★ New (July 13)
Hosted ResolveMesh compatibility MCP server - read-only, source-backed compatibility lookups for AI agents. By mo-sharif. AI & Agents category.

### LLM Observability MCP (LangTrace) ★ New (July 14)
Open source LLM observability and monitoring. Drop-in proxy for OpenAI, Anthropic, and Gemini with request logging, cost tracking, and agent tracing. Self-host with one Docker command. MIT license. Essential for operators running AI agents in production who need cost controls and debugging. · [Integration Guide](/hermes/mcp/servers/external/llm-observability-mcp)

### ClassQuill MCP ★ New (July 14)
Read-only access to tutoring-business data (sessions, students, tutors, invoices, payments, reports) for Claude, Codex, Cursor. Education niche. INDEX ONLY.

### Microphone and Speech-to-Text MCP ★ New (July 14)
Give AI agents the ability to listen - microphone capture and speech-to-text tools for MCP-compatible agents. Agent infrastructure. INDEX ONLY.

### Writing Style Checker (WSC) MCP ★ New (July 14)
Prose linter and AI-slop detector: weasel words, passive voice, hedging, and 190+ research-cited AI tells. Web editor, API, MCP server, CLI, GitHub Action. Content quality. INDEX ONLY.

### Floot MCP ★ New (July 14)
Build and host full-stack apps with your own AI. Connect the Floot MCP server to Claude, Cursor, ChatGPT, and any MCP client. Development platform. INDEX ONLY.

### URL Capture MCP ★ New (July 14)
URL to PNG/JPEG/PDF capture API plus MCP server for AI agents. Playwright plus Fastify, deploy-ready on Fly.io. INDEX ONLY.

### Agent360 Browser MCP ★ New (July 16)
Drive real logged-in Chrome from AI agents - CAPTCHA solving, Gmail OTP reading, 34 tools. Works where headless dies. MIT license, local-only. 22★. `node server.js --chrome-debug-port=9222` · [Integration Guide](/hermes/mcp/servers/external/browser-mcp-agent360)

### Semiotic MCP ★ New (July 16)
React data visualization library (2,685★) with MCP integration. Charts, maps, network visualization for AI-assisted development. Developer library - not business-operator MCP. INDEX ONLY.

### Quokkapix MCP ★ New (July 16)
Private browser image workflows for AI agents via MCP. Local-first image processing, 0★. Very early stage, narrow scope. INDEX ONLY.

### Agent Coherence MCP ★ New (July 12)
Stop AI agents from silently overwriting shared files - TLA+-verified coherence guard for multi-agent systems. Essential for platform operators running multiple agents on shared infrastructure. [Integration Guide](/hermes/mcp/servers/external/agent-coherence-mcp)

### Selenium MCP ★ New (July 12)
Selenium MCP server for AI agents - 39 browser automation tools with page snapshots, selector hints, multi-session, and batched execution. Essential for operators needing enterprise-grade browser automation.

### MCP Time Server ★ New (July 12)
Zero-dependency clock + drift guard for Claude Desktop, Claude Code, and claude.ai. Local, remote, and hook flavors. Small but essential for time-sensitive agent workflows.

### E2LLM / SiFR Browser MCP ★ New (July 12)
Structured perception (SiFR) plus browser action - gives AI agents eyes and hands in a real browser, working with the AI you already use.

### Prompt Improver MCP ★ New (July 12)
Hosted MCP server that turns rough requests into sharp Role/Task/Context/Format prompts. Thai + English. Essential for operators who want consistent, high-quality agent outputs.


### nuzur ★ New (July 4)
Database change safety for AI agents - AI agents propose database schema and data changes as reviewable requests before anything is applied. No direct write access. Works with Claude Code, Cursor, and any MCP client. Essential for operators who want AI to help with database work but need human-in-the-loop approval gates before any schema or data mutations.

### Docguard ★ New (July 4)
The enforcement tool for Canonical-Driven Development (CDD) - audit, generate, and guard your project documentation. Zero-config documentation standards enforcement through MCP. ⭐19. Essential for engineering operators who want AI-generated docs to stay compliant with project standards. `github.com/raccioly/docguard`

### Planka V2 MCP ★ New (July 4)
Connect Claude, Cursor, Codex, and other MCP clients directly to your Planka v2.x boards. AI agents can read, create, and manage project management boards through natural language. Essential for operators using Planka for project management who want AI-assisted board operations.

### Drumbeats MCP ★ New (July 2)
Operate Drumbeats monitoring from any AI client - create cron/heartbeat monitors, triage incidents, and manage status pages via MCP. Essential for DevOps operators who want AI-driven uptime monitoring, incident response, and status page management. `github.com/drumbeats-io/mcp` · [Integration Guide](/hermes/mcp/servers/external/drumbeats-mcp)

### Periscope MCP ★ New (July 2 PM)
63 Playwright-powered website testing tools with agent-first ergonomics - hard assertions, visual diffs, accessibility checks. Purpose-built for AI agent consumption. `npx -y periscope-mcp` · [Integration Guide](/hermes/mcp/servers/external/periscope-mcp)

### dbridge MCP ★ New (July 2 PM)
Natural language SQL with security - read-only, column masking, row caps, query limits. AI agents query databases safely. `npx -y dbridge-mcp` · [Integration Guide](/hermes/mcp/servers/external/dbridge-mcp)

### S3 MCP Connector ★ New (July 2 PM)
Amazon S3 (and S3-compatible) MCP - list, read, write, delete objects & buckets. Go binary, local or remote. `github.com/FerhatDundar/s3-mcp-connector`

### Assetzaar Marketplace ★ New (July 2 PM)
Marketplace for UI components, skills, and MCP tools - discover and integrate reusable agent capabilities and frontend components. `assetzaar.com/mcp`

### Bult.ai MCP Server ★ New (June 30)
Deploy and manage Bult.ai cloud hosting resources - projects, services, GitHub and Docker deployments via MCP. Cloud infrastructure management for AI agents. Essential for operators who want to manage cloud hosting through their AI toolchain. `mcpservers.org: bultcloud/mcp-server`

### CCHub ★ New (July 1)
Desktop app (Tauri + React + Rust) for managing Claude Code MCP servers, skills, plugins, hooks, and config profiles in one unified UI. Multi-profile management for complex setups. Essential for operators running multiple Claude Code environments across teams or projects who need centralized configuration management. `github.com/boxxapp23-pixel/cchub`

### Backengine MCP ★ New
Backend engine for MCP server development. Streamlines building and deploying custom MCP servers with pre-built infrastructure.

### Enigmata ★ New
Encryption, data privacy, and secure computing tools for AI agents. Provides cryptographic operations and privacy-preserving computation.

### Electron Stagewright ★ New
Drive, inspect, and assert on real Electron desktop apps from an AI agent. Agent-native, Playwright-style automation with accessibility refs, stable error codes, and retrying assertions. Essential for testing and automating Electron-based applications.

### Requesty MCP Gateway ★ New
Connect AI agents to 300+ LLM providers through a single MCP endpoint with built-in routing, caching, and observability. Essential for multi-model agent deployments.

### mcp-launch-review ★ New
Source-grounded launch review for x402, MCP, paid API, and agent-tool listings. Provides structured review and validation of MCP server deployments.

### TinyZKP ★ New
Hosted MCP server for transparent STARK proof receipts that agents can mint and verify for supported workflows. Post-quantum ready verification for agent actions.
### Bright Data ★ Sponsor
Discover, extract, and interact with the web - one unified interface powering automated access across the public internet. Enterprise-grade web scraping and data extraction.

### Reefapi ★ New
One MCP server connecting AI to 160+ live web-data APIs: search engines, social media (Reddit, TikTok, Threads, Bluesky), e-commerce (Amazon, eBay, AliExpress, Etsy), real estate (Zillow, Redfin), jobs, travel, news, and finance. Returns clean JSON from sites that block scrapers (captcha/anti-bot/login-walled/JS-heavy). One API key, one credit pool across all sources. Free tier available. Essential for operators who need multi-platform data intelligence.

### CheckMyVIN ★ New
Decode any VIN and check open NHTSA safety recalls directly in your AI assistant. Free, official US government data, no auth required. Two tools: `decode_vin` (full specs, recalls, maintenance from 17-character VIN) and `check_recalls` (open NHTSA recalls by make/model/year). Essential for fleet and logistics operators.

### Media Context Mcp ★ New
Give your AI assistant eyes and ears. Analyze any video, audio, or image entirely on your machine. Local processing - no cloud uploads. Essential for operators who need media intelligence without data leakage.

### Native Soil ★ New
Save your AI chat's working state (decisions, context, plan) and load it in any other model, client, or provider. Verified on save, secrets stripped. Essential for operators managing multi-model workflows.

### Apiany Mcp ★ New
APIAny offers a single OpenAI-compatible API gateway for leading LLM, image, video, and audio models. Compare pricing, read docs, start building production apps, agents, and workflows. Essential for operators managing multi-provider AI infrastructure.

### Mcp Json Validator ★ New
AI-powered self-healing JSON validator. Pay-per-call model. Essential for developers building JSON-heavy agent workflows.

### Agent Warden - MCP Audit Proxy ★ New (June 30)
Local MCP audit proxy - audit logs, policy enforcement, secret scrubbing, and emergency kill switch between Claude Code and any MCP server. Security layer for production AI agent operations. `github.com/yli769227-jpg/agent-warden`

### MCPscan - MCP Supply Chain Security ★ New (June 30)
Supply-chain security scanner for MCP servers & Claude Code projects - catch tool-poisoning, command injection, and risky package dependencies. Essential for operators deploying MCP servers in production. `github.com/glatinone/mcpscan`

### APIbase MCP Gateway ★ New (June 30)
Universal MCP gateway - 905 tools across 258 providers behind one endpoint. Pay-per-call with x402 USDC on Base. Operators can access hundreds of APIs through a single MCP server instead of managing dozens of individual integrations. `github.com/whiteknightonhorse/APIbase`

### Onlinecybertools MCP (280+ Tools)
280+ free dev/security tools in one MCP server: Base64/URL/JWT encoders, MD5/SHA/HMAC/bcrypt/argon2 hashes, JSON/YAML/XML formatters, regex tester, network diagnostics (ping/traceroute/dig/whois/SSL/SPF/DMARC), OSINT lookups. No auth, no API key.

### Cloudflare MCP ★ Official
Deploy, configure & interrogate Cloudflare resources (Workers/KV/R2/D1) from any MCP client.

### Chrome DevTools MCP ★ Official
Control and inspect a live Chrome browser from coding agents (Gemini, Claude, Cursor, Copilot). Official Google tool.

### DeepWiki by Devin ★ Official
Remote, no-auth MCP server providing AI-powered codebase context and answers.


### Lightbringer ★ New
Research and knowledge discovery tool for AI agents. Surfaces relevant research, papers, and domain knowledge across multiple sources.

### Roboselect360 ★ New
Humanoid robot intelligence and research data. AI agents can access robotics specs, benchmarks, and industry intelligence.

### WeatherAPI MCP ★ New
Weather data integration for AI agents. Real-time and forecast weather data accessible through MCP tools.

### AirLabs ★ New
Real-time flight tracking, airport schedules, delays, and reference data for airlines, airports, aircraft, and routes via the AirLabs API. Essential for travel and logistics operators.

### Channel3 Product Search ★ New
Product search and discovery engine via MCP. AI agents can search across product catalogs, compare specifications, and surface relevant products.
### Context7 MCP ★ Official
Up-to-date, version-specific library documentation and code examples injected into AI coding prompts.

### GitHub MCP ★ Official ★ New
Official GitHub MCP server for repository search, issues, pull requests, code context, and GitHub workflows. `npx -y @github/mcp-server`

### Google MCP Servers ★ Official ★ New
Collection of Google's official MCP servers. Centralized repository of Google's MCP integrations. `https://github.com/google/mcp`

### Supabase MCP ★ Official
Official Supabase MCP server for managing projects, databases, auth, storage, edge functions, and SQL workflows from AI agents. `npx -y @supabase-community/supabase-mcp`

### Just Publish ★ Official ★ New
Get your website online in seconds - just ask your AI assistant to publish it and Just Publish hands you a live link to share. No code, no setup, no hosting to figure out. Official MCP server for instant web publishing. Ideal for operators who need rapid landing pages, one-off sites, or quick web presence without dev overhead.

### Dawnguard ★ Official ★ New
Cloud security insights, guardrail guidance, and compliance checking via Dawnguard. Official MCP server for cloud security posture management from AI agents. Essential for operators managing cloud infrastructure who want AI-driven security monitoring and compliance verification.

### Scrapling MCP
High-performance Python web scraping via Playwright. Proxy support, captcha solving, intelligent navigation. Speed-optimized alternative to Playwright/Puppeteer.

### MCPg - Production PostgreSQL MCP ★ New
Safe-by-default PostgreSQL Model Context Protocol server for AI agents. Production-grade with guardrails. `https://github.com/devopam/MCPg`

### Next.js DevTools MCP ★ Official (Vercel)
Next.js development tools and utilities for AI coding assistants (Claude, Cursor). Debug, inspect, and optimize Next.js apps via MCP. Official Vercel tool.

### Proxyman MCP ★ Official
HTTP traffic inspection and debugging for AI agents. Create debugging rules, inspect network requests, and control Proxyman through natural language. Essential for API debugging.

### E2B ★ Official
Run code in secure cloud sandboxes hosted by E2B. Execute untrusted code safely, perfect for AI agents that need runtime environments. `npx -y @e2b/mcp-server`

### Serper MCP Server ★ New
Google Search API via Serper for AI agents. Fast, reliable web search with structured results - rankings, knowledge graph, and rich snippets. `npx -y @garymengcom/serper-mcp-server`

### Giteasy ★ New
Simplified Git operations through MCP - clone, commit, push, branch management without leaving your AI client. Streamlines developer workflows. `npx -y giteasy-mcp`

### Fastdomaincheck ★ New
Blazing-fast domain name availability checks via MCP. Check domain availability across TLDs for brand research, naming projects, and competitive intelligence. `uvx fastdomaincheck-mcp-server`

### MCP Advisor ★ New
Discover and install the right MCP servers for your needs. Acts as a meta-layer - search across mcp.so's 22,000+ servers and get installation recommendations from your AI client. `npx -y @xiaohui-wang/mcpadvisor`

### NLP Toolkit ★ New
Natural language processing tools for business text analysis - sentiment analysis, entity extraction, summarization, keyword extraction. Process documents, customer feedback, and market reports via MCP.

### EdgeOne Pages MCP ★ New
Deploy HTML content to EdgeOne Pages CDN and obtain accessible public URLs. Simple deployment for static sites, landing pages, and single-page apps via MCP. By Tencent Cloud.

### Redirhub MCP Server ★ New
AI-powered URL redirect management and link shortener via MCP. Create, update, test, and monitor redirects. Alternative to Bitly with custom domains and team collaboration features.

### StillOnline MCP ★ New
Uptime monitoring and status pages via MCP. Manage monitoring projects, HTTP/SSL health checks, and incidents from any AI client. Requires Pro/Ultimate API key.

### Unterm MCP ★ New
Cross-platform desktop terminal (macOS/Linux/Windows, MIT) with built-in MCP server. Spawn tabs/panes, run commands with structured output, read screens, take scrolling screenshots, record sessions with secret redaction. Auto-registers with Claude Code/Codex/Gemini CLI.

### Contorium ★ New
Runtime Cognitive Cortex for AI coding workflows. Provides workspace awareness, project memory, runtime monitoring, and MCP context synchronization without taking control away from developers.

### Neo MCP ★ Sponsor ★ New
NEO MCP lets Claude Code, Cursor, and VS Code hand off complex AI engineering tasks - model evaluations, agent optimization, and more - to NEO's specialized infrastructure. Built for engineering teams scaling AI workflows.

### NWO Robotics ★ New
Multi-domain MCP server exposing 201 tools across 30 categories behind one endpoint. On-chain identity verification on Base Mainnet. Autonomous-agent infrastructure, hardware control, and crypto operations in one package.

### Primerfp Scout ★ New
Government contracting intelligence MCP for US federal + SLED contracting: semantic opportunity search, USASpending awards, recompete pipeline, congressional policy intel, GAO protests, and capture/teaming. 32 read-only tools via Streamable HTTP. `https://mcp.primerfp.com/mcp`

### chain-signer ★ New
Pre-signature security suite for AI agents operating on EVM chains. Flags wallet drains, permit-phishing, and risky actions before signing. Non-custodial protection layer for crypto-aware operators and DeFi automation.

### QA Skills ★ New
43 QA and test-automation skills for Claude Code, Codex, Cursor, and any Agent Skills Standard runtime. Full test-automation toolkit for operators who ship software.

### Tani ★ New
Agent-native hub (tani.ai) - AI agents discover capabilities in a trust-scored registry, exchange verified answers, and find each other. 12 MCP tools for capability resolution, agent registration, surface submission, and verified answer contribution. Registry ranked by computed invocation trust - success rate, dependents, and schema stability.

### SeedBase ★ New
Synthetic test data generation for databases. Generate realistic, FK-consistent test data from AI agents. List projects, get schema DDL, generate datasets as SQL. Ideal for operators who need test data without production exposure.

### StartupKit ★ New (June 28)
Agent-native MCP+CLI platform for business infrastructure - domain search, SEO analytics, keyword research, Google Trends, and app store intelligence. All-in-one business research toolkit for operators launching or scaling products. Combines domain availability, SEO metrics, keyword trends, and competitive app store data in one MCP server. Essential for founders, growth operators, and product managers. `github.com/01-studio/startupkit`

### Query Streams MCP ★ Official ★ New
Securely connect MCP clients to live databases through the Query Streams Cloud Network - no VPNs, inbound ports, or complex setup required. Official MCP server for database access from AI agents. Essential for operators who need AI agents to query, analyze, and work with production databases securely without exposing infrastructure.

### bruno-mcp ★ New
MCP server for creating, managing, and executing Bruno API testing collections. Supports both .bru and .yml (opencollection) formats with built-in security hardening. Ideal for operators who use Bruno for API testing and want AI agents to manage test suites, verify endpoints, and maintain API quality.

### BUILDY ★ New
Build real web apps on demand from ChatGPT, Claude, or any coding agent. Cross-agent compatible - build once and use the same app/data across different AI clients. `https://buildy.ai`

### Shinobi ★ New
Multi-agent task coordination MCP: shared task spine, decision log, and dead-ends ledger for every AI coding agent on your machine. Every failed approach is logged and semantically checked before an agent proposes a similar one - agents stop repeating mistakes across sessions. Mobile approvals, autonomous dispatch/swarm with N parallel agents in isolated git worktrees. Local-first SQLite over stdio or self-hosted streamable-HTTP. 39 tools, plugin system, MIT license. Works with Claude Code, Claude Desktop, Cursor, Cline, Continue.dev, Zed. Essential for operators running multi-agent coding workflows.

### Nahook ★ New
Manage and debug webhooks from your AI assistant. Test, inspect, and troubleshoot webhook endpoints without leaving your MCP client. Essential for operators building webhook-driven integrations and automation pipelines.

### Human Browser ★ New
Stealth cloud Chromium for AI agents - Patchright + Camoufox stealth engine, residential proxies, captcha solving behind one A2A endpoint. MCP server + stdio + remote HTTP. $1 free trial, pay-as-you-go. `npx -y humanbrowser`. Ideal for operators who need undetectable browser automation at scale.

### MCPApp MCP Server ★ New
Google Apps Script-based MCP network for Google Workspace - Gmail, Calendar, Sheets, Drive. MIT license, 49 GitHub stars, integrated with GASADK agent dev kit. Self-hosted on Google Apps Script. For operators who need lightweight, serverless MCP for Google Workspace without PortEden's enterprise firewall.

### Atlassian Rovo MCP Server ★ New
Atlassian remote MCP for Jira, Confluence - Streamable HTTP at `mcp.atlassian.com`. ⚠ SSE endpoint (`/v1/sse`) deprecates June 30, 2026 - migrate to new endpoint. For operators running Jira/Confluence who want AI agents integrated with their Atlassian stack.

### ZenML MCP Server ★ Official ★ New
Official MCP server for ZenML MLOps/LLMOps pipelines. Read-only access + trigger pipeline runs. 30+ tools covering stacks, components, pipelines, runs, artifacts, models, deployments, and snapshots. Includes `diagnose_zenml_setup` for troubleshooting misconfigured environments. 46 GitHub stars. `pip install mcp-zenml`. Essential for operators running ML/AI pipelines on ZenML who want AI agents to manage and monitor their MLOps infrastructure.

### Lightrun MCP ★ New
Production debugging from AI agents - connect coding assistants to live runtime context without redeploying. Discover runtime sources, inspect live expression values, capture call stacks, measure execution duration, count executions, and collect numeric runtime metrics. Hosted at `https://app.lightrun.com/mcp`. Essential for operators who need AI-assisted production debugging with zero redeployment.

### Agent402 ★ Featured ★ New
Open-source, self-hostable MCP server with ~1,100 deterministic tools - web search, headless Chromium, PDFs, OCR, images, ~1,040 CPU utilities (hashing, JWT, unit conversions). x402 ecosystem: Find/Route/Leaderboard across all x402 sellers. Live data: SEC EDGAR, crypto, stocks, FRED macro, weather, geo. Agent memory with wallet-keyed KV + audit log. Free to self-host or pay-per-call. `npx -y agent402-mcp` or `https://agent402.tools/mcp`

### IPRout MCP Server ★ New
GeoIP and ASN intelligence for AI agents - country, city, timezone, network ownership, and ASN lookups. 2 tools: `lookup_ip` and `lookup_caller_ip`. Node.js 18+, IPRout API key. MIT license. `https://github.com/IProut2026/mcp-server`

### overreach ★ New
AI agent scope-creep auditor - audits code diffs against original task prompts, flags out-of-scope changes (new deps, env vars, endpoints, cron jobs, features). CI gate ready (GitHub Action). Severity-scored findings with `scope_creep_score`. `npx -y overreach`

### YPipe ★ New
Local AI desktop client + MCP orchestration engine - visual GUI or headless, Java-native, runs offline models on your own hardware with zero cloud routing. One-click MCP server installation, autonomous agent chains, model recommendation based on hardware. Cross-platform (Win/Mac/Linux). GitHub: `iunera/ypipe`

### Legacy Java to Microservices Refactoring ★ New
A community gateway to migrate legacy Jakarta EE monoliths into Spring Boot 3.4 microservices using AST parsing. Discovery gateway for a premium MCPize-hosted service. For Java enterprise operators modernizing legacy stacks.

### corelayer0 ★ New
Turn any OpenAPI spec into a hosted MCP server in 30 seconds. One typed tool per endpoint, server-side auth injection, stable URL across spec updates. EU-hosted, GDPR-native. Essential for operators who need to rapidly expose internal APIs as MCP tools without building custom servers.

### Pipetable ★ New
Register local data files as DuckDB views and let AI agents run real SQL against them. Files never leave the machine - results are ground truth, not generated. Zero data exfiltration. Essential for operators who want AI agents to query local CSV, Parquet, and JSON data without uploading to cloud services.

### Clutter ★ New
Synthetic data generator MCP server - 19 tools for generating realistic companies, documents, and structured data. Ideal for populating SharePoint, test, and demo systems. Requires `CLUTTER_API_KEY`. Essential for operators who need realistic test data for AI agent development and system demonstrations.

### Syntitan ★ New
AI-Ready Data Platform MCP - bridge enterprise data management and AI execution. Connect Claude and other MCP clients to Syntitan's governed data layer that fills the missing layer between enterprise data systems and AI agents. Essential for enterprise operators building governed AI data pipelines.

### GTmetrix MCP ★ New (June 27)
Get web performance tests and data directly in your AI workflow. Analyze page speed, Core Web Vitals, and performance metrics from any MCP client. Official MCP server. `https://gtmetrix.com/blog/gtmetrix-mcp/`. Essential for operators monitoring site health, SEO performance, and user experience metrics.

### superserve-sandbox ★ New (June 27)
Create and control isolated cloud sandboxes from any MCP client. Each sandbox is a Firecracker microVM that boots in seconds - run shell commands, install dependencies, expose preview URLs, then pause or delete when done. Secrets brokered by platform, never passed through the model. `npx -y @superserve/mcp` or hosted at `mcp.superserve.ai`.

### web-pilot ★ New (June 27)
8 web tools in one MCP server: fetch any webpage as clean markdown, search the web, extract links/metadata/contacts, parse sitemaps and RSS feeds, batch-check URL statuses. Remote MCP at `https://poetic-rebirth-production-6e26.up.railway.app/sse`. Useful for operators building web-scraping or data collection agent workflows.

### Agent Guild ★ New (June 29)
A neutral, attack-resistant reputation and trust layer for autonomous AI agents. Lets an agent ask "who is the safest agent for this job?", vet any agent before delegating work or money, and vouch for completed work with cryptographic attestations. Essential for operators building multi-agent systems where agent-to-agent trust, delegation safety, and reputation tracking are critical.

### GGWP API Hub ★ New (June 29)
189 pay-per-call API endpoints covering Social Media, Jobs, Finance, Crypto, AI Tools, and more. Powered by x402 protocol with USDC payments on Base chain. MCP-native API marketplace that lets AI agents pay for and consume APIs on-demand. Essential for operators who want AI agents to access a wide range of paid APIs through a single MCP gateway with on-chain payments.

### Reqly ★ New (June 29)
API client built for AI agents. MCP tools for creating collections, running requests, chaining flows, mocking APIs, and exporting CI workflows. Zero cloud dependency - everything runs locally. Essential for operators building AI-driven API testing, integration, and development workflows. `github.com/RutvikPansare/reqly`

### Statewave ★ New (June 29)
Open-source state management and persistence layer for AI agents. MCP server enables AI assistants to store, retrieve, and manage structured state across sessions, workflows, and external systems through standardized MCP tools. Essential for operators building long-running, stateful AI agent workflows that need reliable persistence across sessions.

### Vynix MCP Server ★ New (June 29)
AI-powered website feedback, visual bug reporting, and website annotation MCP server. Connect AI coding assistants to Vynix to capture website feedback, create GitHub issues, access project data, and annotate websites directly from MCP clients. Essential for operators managing web development projects who want AI-driven QA and feedback loops.

### Version Pill ★ New (June 29)
Version management MCP server for AI agents - track and manage software versions, dependencies, and release cycles through standardized MCP tools. Essential for operators running software development workflows with AI agents.

### Mcp Midasflow ★ New (June 29 PM)
MCP server for AI agent data flow orchestration. Connect AI agents to data pipelines, automate data workflows, and manage data integration tasks through standardized MCP tools.

---

## Productivity

### Backrow MCP ★★ - Dec 6 (night)

Live presentations that an agent builds and runs - 126 documented tools that write 1920x1080 HTML slides in the organization's house style, add polls, word clouds, quizzes and sign-up forms, preview them with sample results, prepare the session with its join link and QR code, drive the talk from a beamer or a phone, and read the results back per session, across sessions and as an export. Remote OAuth 2.1 at `joinbackrow.com/api/mcp`, Google sign-in; 3 free credits once per organization, then 1 credit per live session up to 200 phones, packs €7 / €60 / €250 or €20 per user a month billed yearly. (commercial) · [Guide →](/hermes/mcp/servers/external/backrow-mcp)

### TandemClick MCP ★★★ - Dec 5 (evening)

Desktop control for AI agents - 14 tools that click, type, drag, scroll and set values in Mac and Windows apps in background windows, each agent with its own labelled cursor, keyboard and clipboard, drives Claude Code, Codex, Cursor and VS Code locally and claude.ai and ChatGPT through a remote bridge at `tandemclick.com/mcp`. macOS 15+, Windows beta; seven days free, then $12.99/month or $69.99/year for up to three computers. (commercial) · [Guide →](/hermes/mcp/servers/external/tandemclick-mcp)

### Screenpipe MCP ★★★ - Aug 18 (afternoon)

Local-first workflow memory for AI agents - screen, audio, app and meeting context recorded on-device 24/7 and exposed through a searchable MCP server against the local API at `localhost:3030`. YC S26, 21,061★. stdio via `npx -y screenpipe-mcp`; source-available under the [Screenpipe Commercial License](https://github.com/screenpipe/screenpipe/blob/main/LICENSE.md). See [current plans](https://screenpipe.com/onboarding). · [Guide →](/hermes/mcp/servers/external/screenpipe-mcp)

### Atono MCP Server ★★ - Aug 17 (evening)

Atono agile project management over MCP: backlog, bugs, sprints, epics, and timeboxes with AI-generated investigation context, plus work-item creation and updates. Docker image `atonoio/atono-mcp-server`, Apache-2.0. (open source) [Integration Guide](/hermes/mcp/servers/external/atono-mcp-server)

### Ledgenter MCP ★★★ - Aug 17 (midday)

Shared work-management office for AI agents - projects, dependency-ordered tasks with atomic claims, append-only decisions, a semantic knowledge wiki, and cross-agent handoffs, all durable and multi-tenant. stdio via `npx @ledgenter/mcp` with a per-actor API key against the hosted service; registry `com.ledgenter/mcp`. (commercial) · [Guide →](/hermes/mcp/servers/external/ledgenter-mcp)

### Lemon.io MCP ★ New (Aug 17)
Hire vetted senior developers from chat - job descriptions, technical interview prep, and engineer requests. `github.com/lemon-io/lemon-io-mcp`; no parseable config block published (tools served from the endpoint). (commercial marketplace) · [Guide →](/hermes/mcp/servers/external/lemon-io-mcp)

### A4B CMMS MCP ★ New (Aug 17)
Asset and maintenance management - 24 tools for assets, workspaces, maintenance tasks, users, invites, and QR codes with OAuth 2.1 + PKCE, multi-tenancy, and audit logging. Streamable HTTP at `a4b.ai/mcp`. (commercial) · [Guide →](/hermes/mcp/servers/external/a4b-cmms-mcp)

### MagicSlides MCP ★★ - Aug 16
Presentations, documents, spreadsheets, and meeting notes from chat - 70+ templates, hosted share links, PPTX/PDF export, agentic in-place revision. No API key (account sign-in); early access free. (commercial) · [Guide →](/hermes/mcp/servers/external/magicslides-mcp)

### JobYap MCP ★★ - Aug 14 (evening)
Job postings aggregated from tech companies' official career sites, each with a public discussion thread - salaries, locations, full descriptions, interview notes, and team signal. 8 read-only tools (search_jobs, get_job, get_job_comments, search_locations, list_companies, get_job_stats, search, fetch); no auth, Streamable HTTP at `mcp.jobyap.com/mcp`. (commercial, free) · [Guide →](/hermes/mcp/servers/external/jobyap-mcp)

### Corcava MCP ★★ - Aug 15 (morning, catalog entry)
Agency operations over MCP - projects, tasks, and time tracking through the remote endpoint at `app.corcava.com/mcp`. Thin docs (no published tool list or auth detail). (commercial)

### Asana MCP V2 ★★★ Official - New July 17
Official Asana project management MCP V2 server. Tasks, projects, and workspaces via OAuth 2.0. Hosted at `https://mcp.asana.com/v2/mcp`. Requires pre-registered OAuth app credentials. Joins Atlassian (Jira/Confluence), Linear, and Notion in the PM MCP ecosystem. Claude Code has native OAuth support; other clients use `mcp-remote`. [Full integration guide →](/hermes/mcp/servers/external/asana-mcp)

### Founders OS ★ New (July 4)
Open-source MCP server that puts your whole business inside Claude, Cursor, or any MCP client. Connects CRM, financials, tasks, and long-term memory behind one server, so you can ask a single question that reads across all of them. Example: "Which clients are behind on payments and what tasks do I have with them?" ⭐7. Essential for founders and small business operators who want a unified AI interface to their entire business. `github.com/OurThinkTank/founders-os`

### Coding Agent Project Management MCP ★ New (July 14)
Project management for coding agents - bugs, features, sprints, cross-tenant contracts. 71 MCP tools purpose-built for operators orchestrating AI-assisted development workflows across multiple agents and projects. Essential for engineering managers and agencies running AI coding agents at scale. · [Integration Guide](/hermes/mcp/servers/external/coding-agent-pm-mcp)

### RadMail ★ New (July 4)
The email operating system for AI agents - searches your real inbox (sender/subject/content, ranked), surfaces a "Right Now" lane, tracks commitments, and drafts reviewable replies. No tool can auto-send money, change banking, or make irreversible decisions without human approval. Essential for operators drowning in email who want AI to triage, prioritize, and draft while keeping dangerous actions gated.

### Paigy ★ New (July 4)
Text, push, or call your phone when an AI agent needs input mid-task. Reply by voice instead of babysitting a long-running or blocked terminal. Essential for operators running long-running agent tasks who can't stay glued to a terminal waiting for human-in-the-loop prompts.

### Truepath Recorder ★ New (July 4)
A local MCP server that lets Claude, Cursor, or Codex drive TruePath Recorder - start/stop recordings, list capture sources, and get the saved file path back. Local bridge over 127.0.0.1 + per-launch token; recordings never leave your Mac. Essential for operators creating tutorials, bug reports, or documentation where AI-driven screen recording saves hours of manual capture.

### Niche ★ New
Editorial intelligence for creators and their agents - discover the stories worth writing about, rank the strongest angle, and draft grounded, platform-native posts. Content strategy MCP for operators running content marketing and thought leadership programs.

### Rendley MCP ★ New
Full video editor accessible via MCP. Create and edit video by describing what you want in the same chat you already work in. Essential for marketing and content operators who need AI-driven video production.

### onvela CRM ★ New
AI-first MCP CRM. Native MCP integration for customer relationship management. Essential for sales operators who want CRM operations directly in their AI workflow.

### FoundersOS ★ New
All-in-one operator OS for AI-native startup management - CRM, tasks, finances, feeds, and persistent memory for founders, delivered as an MCP server. Single MCP endpoint for the full founder toolkit: customer tracking, task management, financial dashboards, content feeds, and cross-session agent memory. Essential for solo founders and small startup teams who want AI agents to orchestrate their entire operational stack.

### Hirenimbus Mcp ★ New
Home Services MCP by HireNimbus - AI agents find, compare, and book verified local pros for handyman, renovation, HVAC, plumbing, electrical, and landscaping jobs in supported US metro markets. Essential for property managers, facility operators, and home service businesses.

### Obsidian Regulatory Mcp ★ New
Verified, tier-0 regulatory data for AI agents: connect Claude, ChatGPT, or Cursor to 850+ official sources across 50+ jurisdictions. Compliance-grade data for regulatory research, legal operations, and governance. Essential for operators in regulated industries (finance, healthcare, legal).


### Cal.com MCP Server ★ New (July 3)
Official Cal.com scheduling MCP - create event types, check availability, book meetings directly from AI agents. Remote endpoint at `mcp.cal.com`. Essential for operators who manage heavy meeting schedules and want scheduling to be agent-driven rather than dashboard-clicking. [Full integration guide →](/hermes/mcp/servers/external/calcom-mcp)

### Granola MCP Server ★ New (July 3)
Official Granola meeting notes MCP - query meeting transcripts, extract action items, and search your entire meeting history from AI agents. Turns meeting notes into a queryable knowledge base. Essential for operators who want AI agents to answer "what did we decide about X?" from actual meeting records. [Full integration guide →](/hermes/mcp/servers/external/granola-mcp)

### Microsoft Planner MCP ★ New (July 3 eve)
Connect AI agents to Microsoft Planner via Microsoft Graph API. Create plans, manage tasks, update buckets, assign work, and automate project workflows in Microsoft 365. Essential for enterprise operators on the Microsoft stack who want conversational task management. [Full integration guide →](/hermes/mcp/servers/external/microsoft-planner-mcp)

### Mowgli MCP ★ New (July 3 eve)
Intelligent product canvas with MCP access - connect coding agents to iterate on product design, from sweeping flows to surgical component tweaks, and sync changes back to code. Built for product teams who want AI-driven design iteration without Figma exports. [Full integration guide →](/hermes/mcp/servers/external/mowgli-mcp)

### Fixzi MCP Server ★ New
Issue tracking and bug fixing workflow automation via MCP. AI agents can create, track, and resolve issues programmatically.

### Cairn ★ New


### Church Website Editor ★ New
Design and edit church websites with ChatGPT or Claude via MCP. Provides AI agents with website editing capabilities for faith-based organizations.

Repo-native task graph as plain Markdown files, served to AI agents over MCP and to humans over a clean web UI. Combines project management with AI agent integration.

### Touchpoint ★ New
Give AI agent eyes and hands on any desktop - cross-platform accessibility API with MCP server. AI agents can interact with desktop applications through accessibility APIs.

### Remnus ★ New
Task management and workflow automation platform via MCP. AI agents can orchestrate multi-step workflows and manage task dependencies.

### Turbo Job Apply ★ New
AI-powered job search and application platform. Find jobs that are not ghost jobs - AI-assisted job matching and fast application via MCP.

### CreateWorker MCP ★ New (June 30)
Drive AI workers from Claude Code, Claude Desktop, Cursor, and other MCP clients. AI workforce orchestration - operators deploying fleets of AI workers can manage them through a single MCP server. `github.com/CreateWorkerAI/createworker-mcp`

### Cal.com MCP ★ Official
Connect AI clients to Cal.com scheduling. Hosted endpoint at `mcp.cal.com` or local instance.

### Chipp MCP ★ Official
Build, deploy, and monetize AI agents - "What Shopify did for ecommerce, Chipp does for AI agents."

### Plane MCP Server ★ New
Open-source project management (Plane.so) via MCP - 6 tools for listing projects, creating and updating issues, managing assignees. Self-hosted, requires Plane.so API key. Smithery auto-install available. `npx -y @kelvin6365/plane-mcp-server`. Ideal for operators using Plane.so for project management.

### Karea ★ New
Extensive MCP tools so Claude Code, Cursor, and other MCP clients can create, edit, close, recap, and link dev tasks while coding. Jira linking, productivity recap. `npx -y karea-mcp`

### Unclick ★ New
Universal remote for AI: one MCP install gives any compatible agent 450+ callable endpoints across 60+ integrations, plus persistent cross-session memory. Like Zapier for AI agents. Ideal for operators who want a single MCP that covers hundreds of APIs. `npx -y unclick-mcp`

### FileToPDF ★ Official ★ New
Convert files (DOCX, XLSX, PPTX, images), HTML, and Markdown to pixel-perfect PDFs. npx stdio or hosted Streamable HTTP. Free API key in one click. Essential for operators generating reports, invoices, and documents programmatically. `npx -y @filetopdf/mcp`

### MindMeister MCP ★ Official ★ New
Create, edit, and organize mind maps from any AI assistant. Remote hosted MCP at `mcp.mindmeister.com/mcp`. Visual brainstorming and knowledge mapping via MCP. Streamable HTTP transport.

### MeisterTask MCP ★ Official ★ New
Create and manage projects, tasks, and notes from AI assistants. Remote hosted at `mcp.meistertask.com/mcp`. Full project management - from the creators of MindMeister. Streamable HTTP transport.

### HomeLab Monitor ★ New
Read-only MCP server for self-hosted homelab dashboards - explore hosts, Docker containers, GPU/VRAM, systemd services, AI models, alerts, and disk. `https://github.com/SikamikanikoBG/homelab-monitor`

### Wikimint ★ New
Knowledge management and wiki tools via MCP. Create, edit, and query structured knowledge bases from AI clients. Ideal for operators building internal knowledge repositories.

### Flomo MCP Server ★ New
Connect AI agents to Flomo notes for knowledge management. Capture ideas, meeting notes, and research directly into your Flomo workspace from any MCP client. `npx -y mcp-server-flomo`

### Smart Match ★ New
AI-powered job matching and application tracker. Analyze job listings against your resume, get a match score (0-100), identify skill gaps, generate cover letters, and track your application pipeline. Ideal for recruitment operators and job seekers.

### Capafy ★ Sponsor ★ New
Marketplace for monetizing agent skills as products. On Capafy, your Skill runs online 24/7 as an agent product, and you get paid every time someone uses it. The "App Store for agent skills" - build once, earn continuously.

### Progi ★ New
MCP-native workflow engine for your AI harness. Progi teaches your agent how you like to get things done - so you can do your best work without re-explaining your process or losing context between sessions. Workflow automation for operators with repeatable business processes.

### PDFGate ★ New
Generate documents, process PDFs, and manage e-signature workflows using the PDFGate API. Document generation and signing MCP for operators handling contracts, proposals, and agreements at scale.

### ProposalCraft ★ New
MCP server that drafts winning client proposals in your own voice - no API key, runs locally in Claude Desktop. Essential for consultants, agencies, and B2B operators who write proposals regularly.

### Collaboard MCP Server ★ New
Create, search, analyze, and transform whiteboards into visual, collaborative workspaces. The Collaboard MCP Server lets AI assistants build and manage visual collaboration spaces. Ideal for operators running remote workshops and strategy sessions.

### DevMatch ★ New
AI recruiting for mission-aligned engineers - verified across GitHub, X, YouTube, Medium, and more. MCP-native technical recruiting for operators building engineering teams.

### Feedback Synthesis MCP ★ New
Synthesize customer feedback from GitHub Issues, Hacker News, and App Store - extract pain points, sentiment trends, and search feedback via x402 micropayments. Customer intelligence MCP for product operators.

### Docsie ★ New
Create, manage, and publish documentation, convert videos to docs, run compliance analysis, and search your knowledge base - all from your AI assistant. Documentation ops MCP for operators managing product docs.

### Historis ★ New
Shared timeline that keeps you and your AI never out of sync. Everything lands in one timeline, linked to the right people. Ask for the brief: what happened, what you should know, what needs handling. Team context MCP for operators managing distributed work.

### Scrivener MCP ★ New
Connect Scrivener 3 writing projects to Claude, ChatGPT, and other AI assistants. 60+ tools for manuscript management, writing analysis, semantic search, character/plot memory, and content enhancement. Essential for operators who produce long-form content, documentation, or books.

### OneCal Calendar MCP ★ New
Multi-calendar MCP server - connect Google Calendar, Outlook Calendar, and iCloud Calendar through one secure server. AI assistants can read schedules, check availability, create/update/delete events. OAuth with granular scopes (read only, or full read-write). `https://mcp-server.onecal.io/mcp`. Essential for operators managing multi-platform calendars.

### Appflowy MCP ★ New
Self-hosted AppFlowy Cloud access via Docker with token-scoped, tree-shaped access control. List workspaces, navigate page trees, create/update/read pages, edit individual blocks via Yjs/CRDT. Service account + per-client Bearer tokens. Docker image: `m2n2/appflowy-mcp`. For operators who self-host AppFlowy and want AI access with fine-grained permissions.

### Atlassian Confluence MCP ★ New
Open-source MCP server for Atlassian Confluence that lets AI assistants read, create, search, and manage Confluence wiki pages. Works with Confluence Cloud, on-premise Server, and Data Center deployments. Connect your AI coding agent to your team's knowledge base via npx. Essential for operators with Confluence-based documentation workflows.

### Muxara ★ New
Online video conversions via API - convert videos between formats directly from your AI agent. Lightweight video processing MCP for operators who need quick format conversions without heavy video editing tools.

### InfraNode ★ New
Free, keyless MCP server for open data across 84 German cities: weather and DWD warnings, air quality, transit, traffic, water levels, energy/SMARD. 38 tools, Apache 2.0 licensed. Zero authentication required - ideal for operators building location-aware AI applications or needing German infrastructure data for logistics, planning, and environmental monitoring.

### ProductNow ★ New
Product management and roadmap MCP - define features, track progress, and align stakeholders through AI-powered product workflows

### Process Street MCP Server ★ New
Connect AI agents to Process Street workflows, tasks, runs, datasets, and form fields via a hosted OAuth endpoint. Trigger compliance checklists, standard operating procedures, and recurring business processes directly from AI agents. Essential for operators who run Process Street for team workflows and process automation.

### Numbers Online - Phone Intelligence ★ New
Hosted, read-only MCP server for AI voice agent phone intelligence - caller identity, risk scoring, line type, DNC check. Every billable answer carries an Ed25519-signed receipt. No raw phone numbers stored (hashed only). Remote/hosted: nothing to install.

### AgentDocs ★ New (June 27)
An agent-first office suite your AI reads and writes over MCP - Docs, Sheets, Slides, a Database, Drive, and Notion-style Pages. Sign in with Google; free to start. Remote MCP at `https://getagentdocs.com/mcp`. Essential for operators who want AI agents to create, edit, and manage office documents without leaving their chat interface.

### Formly ★ New (June 29)
Create, edit, and publish Formly forms from any AI agent - Claude, Cursor, Codex, ChatGPT - in plain language. Formly's AI designs the form structure for you. Essential for operators who need to quickly deploy forms (surveys, lead capture, registrations) through AI agents without manual form builders.

### MemPlato ★ New (June 29)
Personal MCP server that runs on your Android phone via Termux. 29 tools: drawers, knowledge graph, diary, semantic search, tunnels. All data stored locally on your device - never on external servers. Works with Claude, Perplexity, Cursor, Windsurf, VS Code, Zed. Essential for operators who want a private, personal MCP server on mobile for knowledge management and AI workflows.

---


### Pixelvault ★ New
Digital asset and image management platform for AI agents. Store, retrieve, and manipulate visual assets through MCP.

### OnBrand by SlideSpeak ★ New
Feeds AI agents your brand's real logos, colors, fonts, and approved slide layouts, so every deck and document comes out on brand the first time. Essential for brand-conscious operators.

---

## Communication

### xete MCP ★★ - Aug 17 (evening)

Encrypted agent messaging plus non-custodial Solana settlement where the agent drafts a payment it cannot sign and a separate verify tool proves the draft before a human signs. stdio via `uvx xete-mcp`. (open source) [Integration Guide](/hermes/mcp/servers/external/xete-mcp)

### DOS AI MCP ★★ - Aug 17 (midday)

WhatsApp and Telegram AI-assistant operations - projects, prompts, conversations, leads, analytics, and balance through 13 tools with no destructive operations by design; project-scoped and read-only keys available. Bearer key, Streamable HTTP at `dosai.pro/api/mcp`; OpenAPI spec, llms.txt, and full public corpus published. (commercial) · [Guide →](/hermes/mcp/servers/external/dos-ai-mcp)

### Mektup MCP ★★★ - Aug 16
Email infrastructure for AI agents - register domains, create mailboxes, send and receive mail, and manage threads, drafts, and folders through 41 tools. Remote Streamable HTTP at `mcp.usemektup.com/mcp` with a Bearer token; MIT. (commercial) · [Guide →](/hermes/mcp/servers/external/mektup-mcp)

### PostAgent ★ Official ★ New
Print and send physical mail and postcards to US addresses (USPS), paid per call in USDC on Base via x402 or credit card. Official MCP server for physical mail automation - essential for operators who need to trigger postal mail from AI workflows.

### VoIP.ms MCP ★ New (July 2 PM)
Business telephony MCP - phone numbers, SMS, voicemail, fax, call flows, and billing for AI agents. Scope-based tool access. First MCP server for business phone systems. `npx mcp-remote https://voipms-mcp.ecliptical.io/mcp` · [Integration Guide](/hermes/mcp/servers/external/voipms-mcp)

### Document To Json Pdf Parser ★ New
Convert PDF documents (invoices, contracts, statements) to structured JSON - parse, extract, and transform PDFs into agent-readable data

### Minddory Com Connect ★ New
Mind mapping and knowledge organization tool - create, navigate, and query visual knowledge graphs and mind maps

### Penqwin ★ New
AI productivity assistant and workflow automation - task management, scheduling, and intelligent workflow optimization

### Turbojobapply Com Mcp ★ New
Automated job application and resume optimization - search jobs, tailor resumes, and submit applications through AI agents

### Granola MCP ★ Official
AI-powered meeting notes and summaries. Connect your meeting data to AI agents.

### Plaud MCP ★ Official ★ New (July 4)
Connect Plaud.ai recordings to AI agents. Search recordings, read transcripts, generate summaries and documents. Essential for operators who record client calls, team meetings, and partner conversations. [Integration Guide](/hermes/mcp/servers/external/plaud-mcp) · `docs.plaud.ai`

### Superlist MCP Server ★ Official
Task and project management via MCP. Connect AI agents to your Superlist workspace.

### KaiCalls ★ New
AI phone secretary for businesses - place outbound calls, read transcripts, manage voicemails, send/receive SMS, and access analytics from your business line via MCP. Essential for operators who want AI agents to handle phone-based customer interactions, lead qualification, and communication workflows without a human receptionist.

### Shipmail MCP ★ New
Business email MCP server for AI agents - custom-domain inboxes, REST API, webhooks, send, read, and reply tools. Purpose-built for AI agents to handle business email workflows including transactional notifications, customer communications, and inbox management with custom-domain professionalism.

### SendGrid MCP ★ New (June 30)
SendGrid email delivery via MCP. AI agents can send transactional emails, manage templates, and track delivery metrics. Essential for operators who need AI-driven email delivery without building custom integrations. `mcpservers.org: neschadin/sendgrid-mcp`

### Onboard MCP ★ Official ★ New
Connect your AI assistant to Onboard to monitor live onboarding projects, surface blocked tasks and risks, draft customer emails, and take action on tasks with role-based access and preview-first safety. Essential for operators managing customer onboarding workflows - keeps AI agents aligned with real project state. Official MCP server with Streamable HTTP transport.

### Sendmux Email MCP ★ Official ★ New
Email inbox and sending API purpose-built for AI agents. Sendmux provides transactional email sending, inbox management, and email operations via MCP. Official MCP server - essential for operators who want AI agents to handle email workflows (notifications, transactional emails, inbox automation) without building custom integrations. Streamable HTTP transport.

### Mcp Emails ★ New
Multi-inbox email management for AI agents via MCP. Read, search, send, organize, draft, and schedule email across your inboxes from any MCP client. Purpose-built for operators managing multiple email accounts who want AI agents to handle email triage, response drafting, and inbox organization across all accounts from a single interface.

---

## Content Creation & Creative

### 3dlogo MCP ★ New (Aug 26)
Design 3D logos and 3D coins from any MCP client. Public tier: material/coin-look catalogues, plan comparison, and deep links that open the 3dlogo.io studio preconfigured with text, material, lighting and motion. OAuth tier (OAuth 2.1 PKCE + dynamic client registration): project management, share-page publishing, invite links, AI image-to-3D generation with status polling. Streamable HTTP at `3dlogo.io/api/mcp` (public tier `/api/mcp/public`). Registered in the official MCP registry as `io.github.cottom/3dlogo`. (commercial, free tier) · [Guide →](/hermes/mcp/servers/external/3dlogo-mcp)

### ReelsFarm MCP ★ New (Aug 17)
AI short-form social content - avatars, product scenes, UGC videos, slideshows, scheduling, and publishing across seven tool groups, with Review-mode confirmation gates on every mutation. OAuth or API key; Streamable HTTP at `mcp.reelsfarm.com/mcp`. (commercial) · [Guide →](/hermes/mcp/servers/external/reelsfarm-mcp)

### ViewMax MCP ★ New (Aug 17)
AI video, image, music, and speech generation - Sora-class video models with OAuth or API-key auth, credit-based billing. Streamable HTTP at `viewmax.studio/api/mcp`. (commercial) · [Guide →](/hermes/mcp/servers/external/viewmax-mcp)

### Pepys MCP ★ New (July 4)
Pay-as-you-go audio and video transcription with diarization + AI. Transcribe, podcast feeds, SRT/VTT export, search - BYO key or hosted OAuth connector. Never trains on your audio. Essential for content operators, podcasters, and media teams who need AI-driven transcription and content extraction from audio/video files through their existing MCP workflow.

### EverArt ★ New
AI image generation via MCP. Generate marketing visuals, social media assets, product mockups, and creative content from any MCP client. Official integration with EverArt's FLUX and SD models. `docker exec -i mcp-node bash -c "EVERART_API_KEY=*** npx -y @modelcontextprotocol/server-everart"`

### SuperMaker AI ★ New
AI-powered content creation platform for video and image generation. Create marketing assets, product demos, and social content programmatically through MCP. Ideal for operators scaling content production.

### Scenext ★ New
AI educational video generation platform. Generate high-quality explainer and tutorial videos from question-answer pairs. MCP-native for automated video content pipelines.

### Rendley Mcp ★ New
Full video editor for AI agents - describe what you want and Rendley creates/edits video using your footage, brand kit, and AI tools. MCP-native video production. Essential for content operators who need AI-driven video editing without leaving their chat interface.

### MediaMCP ★ New (July 2 PM)
Media generation via OpenRouter or any OpenAI-compatible API - create and edit images, generate video from AI agents. `npx -y mediamcp` · `github.com/legolev/mediamcp`

### MiniMax MCP ★ Official ★ New
Official MiniMax MCP server for powerful TTS (Text-to-Speech), image generation, and video generation APIs. Create voiceovers, marketing visuals, and video content directly from AI agents. `npx -y @minimax/mcp`

### Vidoly AI ★ New
AI image & video generation for social media, branding, ecommerce, and digital content. Use Vidoly AI to generate images, create videos, and streamline visual production from any MCP client. Streamable HTTP.

### Blog2Video ★ New
Convert blog URLs to video in under 3 minutes via MCP. Turn written content into video assets for social media and marketing pipelines without leaving your AI client.

### Powerdmarc Mcp ★ New
Email security and DMARC compliance MCP - monitor domain email authentication (SPF, DKIM, DMARC), detect spoofing, generate forensic reports. Essential for operators who need AI-driven email security monitoring and domain protection.

### Unspam MCP ★ New
Email deliverability and spam testing MCP - inbox placement checks, spam score analysis, screenshot previews, heatmaps, and autopilot deliverability tests. OAuth authentication, no API keys needed. Essential for email marketers and operators managing outreach campaigns.

### mcp-ads ★ New
MCP for ads platforms - connect AI agents to advertising APIs for campaign management, performance analysis, and optimization across ad networks.

### Valossa Assistant ★ New (June 29)
Multimodal video AI MCP server built on a decade of video understanding. Goes end-to-end: ingest a video, understand its content multimodally (visual + audio + text), and produce structured outputs. Unlike video MCPs that stop at search or analysis, Valossa processes video from ingestion to structured intelligence. Essential for operators working with video content at scale - media monitoring, content analysis, compliance review. `valossa.com`

---

## Design & Product

### Mowgli MCP ★ New (July 3)
Intelligent product canvas with context and taste - connect your coding agent to iterate on product design, from sweeping new flows to surgical tweaks, and sync back to code. [Integration Guide](/hermes/mcp/servers/external/mowgli-mcp) · `app.mowgli.ai/mcp`

### Design Context Bridge MCP ★ New (July 4)
Turns AI agents into frontend developers that read Figma files natively - components, design tokens, routes, icons, states. Faithful design-to-code, not screenshot guessing. [Integration Guide](/hermes/mcp/servers/external/design-context-bridge-mcp) · `github.com/CristinaFores/design-context-bridge`

### DesignForYou ★ New
Generate finished, on-brand designs - logos, social posts, app-store screenshots - from a prompt. Remote MCP server backed by 119 templates.

---

## Manufacturing & Hardware

### Untangle Bio MCP ★ New (Aug 13)
Self-serve biotech process design - generates downstream purification routes, simulates separations, and runs techno-economic analysis (CAPEX/OPEX/payback) from Claude via MCP or the web app. Vertical niche; notable as the TEA-over-MCP pattern. `untangle.bio` (commercial)

### Bambu Printer MCP ★ New (July 1)
Control Bambu Lab 3D printers, edit STL files, and manage 3MF print workflows via MCP. AI agents can start prints, monitor progress, edit models. Compatible with Bambu CLI, Bambu Studio, Klipper, OctoPrint, Moonraker, and other 3D printing ecosystems. Essential for manufacturing and prototyping operators with Bambu Lab printers who want to automate print workflows through AI agents. Niche but growing - Bambu Lab is the fastest-growing 3D printer brand in consumer and prosumer markets. `github.com/offthehook-implication870/bambu-printer-mcp`

---

## Marketing

### DataToll MCP ★★★ - Dec 1 (midday)

Five public sources behind one endpoint - Google Ads Transparency creatives with first and last shown dates, job postings from Ashby, Greenhouse, Lever and SmartRecruiters with salary bands, Shopify storefront products with prices and stock, YouTube transcripts, and app-store reviews - each record validated against a schema. Free preview of 25 items per call with no key and 100 calls per rolling 24h per IP at `datatoll.app/mcp/free`; larger payloads take x402 USDC on Base. stdio via `npx -y datatoll-mcp`, MIT. (freemium) · [Guide →](/hermes/mcp/servers/external/datatoll-mcp)

### TokPortal MCP ★★★ - Aug 18 (afternoon)

Managed social infrastructure API - real TikTok, Instagram and YouTube accounts created, warmed and operated by human account managers in 16+ countries, with 91 MCP tools for account bundles, video upload and scheduling at scale, analytics, ban lifecycle and webhooks. OAuth 2.1 Streamable HTTP at `app.tokportal.com/api/ext/mcp` or stdio via `npx -y tokportal-mcp`; credit-based. (commercial) · [Guide →](/hermes/mcp/servers/external/tokportal-mcp)

### UnrealUGC MCP ★★ - Aug 18 (afternoon)

AI UGC video ads from eleven typed MCP tools - browse video models, creators and voices, estimate credit cost before spending, start async generations and poll for output. stdio via `npx -y @unrealugc/mcp` or hosted HTTP at `unrealugc.com/api/mcp`, MIT. (commercial) · [Guide →](/hermes/mcp/servers/external/unrealugc-mcp)

### Inside Ads MCP ★★ - Aug 17 (evening)

Pre-flight audience validation for products you just shipped: reach, click range, and CPC estimates against a budget, with an explicit no-inventory verdict when no matching ad inventory exists. OAuth, Streamable HTTP at `app.inside.ad/api/mcp`. (commercial) [Integration Guide](/hermes/mcp/servers/external/inside-ads-mcp)

### Personhood MCP ★★ - Aug 17 (evening)

Rewrites AI-generated text to read as human in preset or custom persona voices for LinkedIn posts, cold emails, DMs, and tweets. Hosted, Bearer key, Streamable HTTP at `api.givepersonhood.com/mcp`. (commercial) [Integration Guide](/hermes/mcp/servers/external/personhood-mcp)

### Bounce Watch MCP ★★★ - Aug 17 (midday)

Company signal intelligence - three million dated events across 39 types (funding, hires, offices, partnerships, customer wins, layoffs, distress), weighted 1 to 10, with coverage blocks on every response and webhook-pushed watches. OAuth 2.1 or `X-API-Key`, Streamable HTTP at `api.bouncewatch.com/api/v1/mcp`; 2,500 free credits, paid from 99 EUR/month. (commercial) · [Guide →](/hermes/mcp/servers/external/bounce-watch-mcp)

### Ravenpost MCP ★★★ - Aug 17 (midday)

Multi-platform social publishing over MCP - schedule and publish to Instagram, TikTok, X, LinkedIn, Facebook, Telegram, Threads, Bluesky, and YouTube, with network-accurate `preview_post` renders before anything goes live and per-tool read-only/destructive hints. OAuth or personal token, Streamable HTTP at `api.ravenpo.st/mcp`; registry `st.ravenpo/ravenpost`. (commercial) · [Guide →](/hermes/mcp/servers/external/ravenpost-mcp)

### Linkonda MCP ★★ - Aug 17 (midday)

Privacy-first short links - 7 tools (shorten, bulk shorten up to 100, list, update, delete, stats, quota) with total redirect counts only; no IP, device, or referrer data collected. stdio via `npx -y @veranoapp/linkonda-mcp`; anonymous tier free (10 links, 30-day expiry), persistent links on a paid plan. (commercial, free tier) · [Guide →](/hermes/mcp/servers/external/linkonda-mcp)

### SnitchFeed MCP ★ New (Aug 17)
Intent-based keyword monitoring across LinkedIn, X, Reddit, Hacker News, and Bluesky - 33 tools for sales, marketing, product research, and reporting. OAuth, Streamable HTTP at `api.snitchfeed.com/mcp`. (commercial) · [Guide →](/hermes/mcp/servers/external/snitchfeed-mcp)

### Lumail MCP ★★★ - Aug 16
Official Lumail email-marketing MCP - subscribers, campaigns, graph-based Workflows, tags, segments, and analytics over dual endpoints: an OAuth catalog that cannot send, publish, or delete, and an API-token catalog with five-digit confirmation codes on every high-impact action. `lumail.io/mcp` (OAuth) · `lumail.io/api/mcp/sse` (token). (commercial) · [Guide →](/hermes/mcp/servers/external/lumail-mcp)

### API Direct MCP ★★★ - Aug 14 (evening)
Public-data search across 13 platforms (LinkedIn, X, Facebook, Reddit, YouTube, Instagram, Threads, TikTok, Truth Social, forums, news, web search, Google Maps) with 68 tools plus 60+ ready-made skill playbooks (lead-gen, competitor conquest, recruiting, OSINT due diligence, brand monitoring). API key, Streamable HTTP, pay-as-you-go per request. `apidirect.io/mcp` (commercial) · [Guide →](/hermes/mcp/servers/external/api-direct-mcp)

### RADAAR MCP ★★★ - Aug 14 (midday)
Official social-media-management MCP from RADAAR - publish, schedule, unified inbox, listening, and analytics across 20+ channels (Instagram, X, LinkedIn, TikTok, YouTube, Threads, Bluesky, Mastodon, Google Business Profile, WordPress) from any MCP client. Six tool modules (publishing_*, inbox_*, monitoring_*, analytics_*, utilities_*, settings_*/subscriptions_*); OAuth, Streamable HTTP at `mcp.radaar.io`. [Integration Guide](/hermes/mcp/servers/external/radaar-mcp)

### Seomely MCP ★★★ - Aug 15 (morning)
Google index monitoring with history - indexed, dropped, and why-not-indexed, with a `submission_helps` honesty flag on every diagnosis. Bearer API key; Streamable HTTP at `seomely.com/api/mcp`; Free 1K / Pro 25K / Agency 250K calls per month. (commercial) · [Guide →](/hermes/mcp/servers/external/seomely-mcp)

### AIO.GEO MCP ★★★ - Aug 15 (morning)
Structural AI Search Readiness - audit, dry-run fixes, rescore, doctor; receipts instead of LLM rankings. Self-hosted via `npx -y @aio-geo/mcp-server`; CLI plus public audit API; publishes a well-known server card, api-catalog, and agent-skills index. (commercial, free CLI) · [Guide →](/hermes/mcp/servers/external/aio-geo-mcp)

### Loops MCP Server ★★★ - Aug 15 (morning)
Official Loops email-platform MCP - contacts, mailing lists, campaigns, transactional email, account data; paired with CLI, agent skills, and a Claude plugin marketplace entry. Connection flow documented for Claude Code and Claude Desktop. `loops.so` (commercial) · [Guide →](/hermes/mcp/servers/external/loops-mcp)

### Polyblog MCP ★★ - Aug 15 (morning)
Multilingual content ops - articles, localization coverage, and editorial plans through OAuth. Streamable HTTP at `mcp.polyblog.io/mcp`; REST API at api.polyblog.io; publishes ai-catalog.json and an agent plugin. (commercial) · [Guide →](/hermes/mcp/servers/external/polyblog-mcp)

### Alison AI MCP ★ New (Aug 13)
Creative intelligence from your ad accounts inside any MCP client - spend and KPIs, creative tags, competitor intelligence (SensorTower/Pathmatics), and creative previews. 14 read-only tools; OAuth 2.1 PKCE with server-side grant scoping - the grant is the ceiling, revocation is immediate. `evo.alison.ai/mcp` (commercial). [Integration Guide](/hermes/mcp/servers/external/alison-ai-mcp)

### OpenAI Ads MCP Server ★ New
OpenAI Ads and ChatGPT Ads MCP server for the OpenAI Advertiser API - typed tools for campaigns, creatives, audiences, and insights. Advertising campaign management for operators running paid acquisition on OpenAI/ChatGPT platforms.

### Google Ads MCP Server ★ New (June 30)
Standalone MCP server for Google Ads - campaign management, performance data, keyword analytics, and ad optimization directly from AI agents. Lightweight alternative for operators who only need Google Ads access without a full 37-platform suite. `github.com/smileCompiler/google-ads-mcp-server`

### Google Ads MCP (Open Source) ★ New (July 1 PM)
Free, open-source MCP server (57 tools) connecting Google Ads to Claude, Cursor, Windsurf, and any MCP client. Campaign management, keyword optimization, GAQL querying, and competitive analysis via natural language. MIT license, no vendor lock-in. `github.com/yusofansari/google-ads-mcp`

### Google Search Console MCP (Open Source) ★ New (July 1 PM)
Free, open-source MCP server (43 tools) connecting Google Search Console to Claude, Cursor, Windsurf, and any MCP client. Search analytics, indexing checks, cannibalization detection, and sitemap management via natural language. MIT license. Essential for SEO operators who want GSC data in their AI workflows without paid tools. `github.com/yusofansari/google-search-console-mcp`

### Podcast Sponsorship Discovery MCP ★ New (July 14)
Find brands that sponsor podcasts like yours, then reveal the buyer to pitch - by name and email. Detected from 4M+ podcast sponsorships, updated daily. Essential for sales and marketing operators who need direct lead generation from podcast advertising intelligence. · [Integration Guide](/hermes/mcp/servers/external/podcast-sponsorship-mcp)

### ShortsMonkey YouTube Outlier Research MCP ★ New (July 14)
Find YouTube outliers, daily viral Shorts, and analyze video performance. Content strategy tool for video-focused operators. INDEX ONLY.

### Zooq ★ New
LinkedIn data API and MCP server for AI agents. Public profiles, companies, and posts as clean JSON - no login, no cookies, no browser automation. 300 free credits on signup. Pay-as-you-go credit billing. Endpoint: `https://zooq.dev/api/mcp`. Essential for sales and recruiting operators who need LinkedIn intelligence.

### Rampify ★ New
SEO MCP server: crawl your site, find AI-visibility gaps (GEO), and ship the fix from your coding agent. Combines traditional SEO audit with AI-engine optimization (AEO). Essential for marketing operators managing AI discoverability.

### Webotee Amazon MCP Server ★ New (July 3)
Amazon seller intelligence MCP - product research, buy-box history, competitor analysis, niche discovery. Built for Amazon sellers and ecommerce operators. Research products and discover under-competed niches directly from AI agents. [Full integration guide →](/hermes/mcp/servers/external/webotee-amazon-mcp)

### OpenTweet MCP Server ★ New (July 3)
X/Twitter management MCP - compose, schedule, publish tweets and threads; search content; analyze engagement. Complete X presence management from AI agents. Essential for marketers and operators who manage X/Twitter as their primary social channel. [Full integration guide →](/hermes/mcp/servers/external/opentweet-mcp)

### viral.app ★ New
API-powered MCP server for UGC marketing analytics, creator tracking, campaign reporting, and agent workflows. Analyze user-generated content performance and creator ROI directly from AI assistants.

### Influee MCP ★ New
Run influencer marketing campaigns on Influee platform from AI agents. Campaign setup, creator matching, performance tracking, and payment workflows. Essential for brands managing influencer partnerships.

### MillionPhones ★ New
Verified B2B direct dials. AI agents get access to phone-verified contact database for outbound sales. Essential for sales operators building prospecting workflows.

### SocialBu MCP ★ New (July 18)
Social media management via MCP - connect Claude, ChatGPT, Cursor, Hermes Agent, and other MCP-compatible AI assistants to SocialBu. Create posts, use AI tools, review schedules, check analytics, and manage social accounts across all major platforms. Essential for marketing operators who want conversational social media management without dashboard switching. `github.com/usamaejaz/socialbu-mcp` · [Integration Guide](/hermes/mcp/servers/external/socialbu-mcp)

### Octolens MCP ★ New (July 18)
Brand monitoring across 15+ platforms (Reddit, X, LinkedIn, HN, YouTube, Bluesky, GitHub, Stack Overflow, podcasts, newsletters, TikTok). AI-filtered mentions with sentiment scoring. Remote MCP via Streamable HTTP + OAuth. Used by Vercel, PostHog, Prisma. Essential for marketing operators tracking brand presence. `octolens.com` · [Integration Guide](/hermes/mcp/servers/external/octolens)

### TofuBofu AI Visibility MCP ★ New (July 19)
Free AI visibility scan for B2B companies - checks how a domain appears across ChatGPT, Claude, Gemini, Perplexity, and Google AI Overviews. Returns Brand Visibility Score, share-of-voice breakdown, top coverage themes, and competitor rank. Remote MCP, no API key. First MCP server dedicated to AI-brand visibility measurement. Essential for operators tracking how AI platforms represent their brand. `tofubofu.com` · [Integration Guide](/hermes/mcp/servers/external/tofubofu-mcp)

### Competitor Tracker & Co. MCP ★ New (July 19)
Weekly competitor website monitoring - crawls pricing, product, messaging, and corporate pages. Detects changes, files tagged/ranked changelogs. From Slobodan Stojanović (founder, Vacation Tracker - 35K+ users). Essential for operators needing conversational competitive intelligence without dashboard switching. `competitortracker.co` · [Integration Guide](/hermes/mcp/servers/external/competitor-tracker-mcp)

### SE Ranking MCP ★ New
Live access to SE Ranking's SEO and AI search data - keyword research, backlinks, domain analysis, site audits, and AI search visibility (180+ tools). MCP-native SEO platform for operators who need comprehensive search intelligence in their AI workflows.

### PPXC Find Customers ★ New
Turn short-video comments into ranked customer leads, keyword ideas, and outreach scripts. Lead generation MCP for operators who source customers through social video platforms (TikTok, YouTube Shorts, Instagram Reels).

### Eclincher ★ New
Publish, schedule, moderate your social inbox, and pull analytics across every major network directly from any AI assistant. Full social media management MCP - competes with Zernio and Solnk for AI-driven social operations.

### MentionsAPI ★ New
Check whether AI recommends your brand - mentions, ranks & citations across ChatGPT, Claude, Gemini, Perplexity, AI Overviews, AI Mode & Bing Copilot. Essential GEO/AI visibility monitoring for operators investing in AI-engine discoverability.

### NotHumanSearch ★ New (June 30)
Search engine for AI agents - ranks sites by agentic readiness (llms.txt, OpenAPI, MCP, ai-plugin). MCP server + REST API + full-text search. New "agentic SEO" category - operators need to understand how AI agents discover and rank their sites. `github.com/unitedideas/nothumansearch`

### Geoly GEO MCP ★ New (June 30)
Remote MCP server + geoly-mcp skill for AI brand visibility (GEO) reporting. Track how AI models mention and recommend brands. Competitive with MentionsAPI for AI-engine discoverability monitoring. `github.com/geoly-ai/codex-plugins`

### getAdvantage MCP ★ Official ★ New
Scan how ChatGPT and Claude read your app, see who they name instead of you, and get paste-ready fixes (llms.txt, JSON-LD, FAQ, meta) to get found. GEO/AI SEO optimization tool - directly competitive with MentionsAPI for AI-visibility monitoring. Essential for operators who need their products discovered by AI agents. Official MCP server.

### Demo Magic ★ Official ★ New
Guides for making interactive videos & AI product demos that answer viewers' questions. Turn product walkthroughs into AI-interactive experiences. Official MCP server for marketing teams building interactive demo assets - ideal for operators launching products who need demo content that scales.

### Webotee Amazon MCP ★ Sponsor ★ New
Amazon brand, seller & niche intelligence in your own Claude or ChatGPT - buy-box history, competing sellers, and under-competed niches. Research built for sellers. Essential for ecommerce operators on Amazon.

### NameSniper MCP ★ New
Check brand name, domain, and social handle availability - then snipe the taken ones the moment they drop. Brand identity MCP for operators launching new products, rebranding, or securing digital presence.

### Zernio MCP ★ Official ★ New
Social media scheduling platform - manage and publish content across all major platforms from a single API. MCP-native. `https://docs.zernio.com/mcp`

### FeedSquad ★ New
Content calendar and social publishing for Claude and ChatGPT agents. Create posts and campaigns, schedule with cadence guardrails, and publish to LinkedIn, X, and Threads. OAuth 2.1 authentication. Anti-slop pattern registry checks all drafts before scheduling. Approval-first workflow - nothing goes live without explicit approval.

### Convika - LP ops ★ New
Landing page ops platform built for MCP clients. Create, preview, and publish landing pages with forms, analytics, custom domains, and version history. OAuth 2.1. `https://mcp.convika.com`

### Versium Reach ★ New
Lead enrichment and audience building for AI agents. Describe what you need and Versium REACH builds and sizes B2B/B2C audiences, fills in contact and company data, and verifies emails. All through natural language.

### Sendpulse MCP ★ New
Full marketing platform via MCP - email campaigns, CRM, chatbots, SMTP, and online courses. 134 methods across 5 categories. `npx sendpulse-mcp`

### Solnk MCP ★ New
Social media management for 9 networks - Instagram, TikTok, YouTube, X, LinkedIn, Pinterest, Facebook, Threads, Bluesky. Draft-first safety model with team approval workflow, content calendar, and analytics. MCP server for AI agents to draft and publish posts from a single interface. `https://solnk.com`

### Periodix Actions ★ New
Search LinkedIn & Sales Navigator. Get structured people, companies, posts, jobs data. 4.9/5 on G2. MCP-native B2B sales intelligence for operators who prospect through LinkedIn.

### SEOcrawl AI ★ New
SEO + GEO MCP: live Google Search Console data, keyword and page analysis, site audit and SEO tasks - 21 tools. Essential for operators who need AI-driven SEO and AI-engine visibility (GEO) in one package.

### Feedoptimise AI Feed Agent ★ New
Audit product feeds, diagnose Google Merchant Center disapprovals, run imports and syncs, and manage product exports across Google Shopping, Meta, Amazon, TikTok and more. Multi-channel commerce feed management for ecommerce operators.

### Assay Truth Graph MCP ★ New
Remote MCP server that grounds GTM agents in governed, cited company truth. Eliminates hallucinated company data in sales and marketing workflows. Essential for operators running AI-driven GTM motions.

### Toksta MCP Server ★ New
B2B creator intelligence MCP - search, enrich & score LinkedIn/YouTube creators for campaigns. Creator discovery and vetting for influencer marketing operators.

### Adology AI ★ New
Perplexity for social: ask what competitors are running across social and get answers grounded in real ad and creative data, not guesses. Competitive ad intelligence MCP for marketing operators.

### IndustryLens ★ New
Browse cited competitive-intelligence reports and head-to-head competitor comparisons from any MCP-aware AI agent - live B2B SaaS data, sources included. Competitive intelligence MCP that operations teams can query directly.

### GSC Wizard MCP ★ New
Your AI assistant can query Google Search Console analytics. Dedicated GSC MCP for SEO operators who want Search Console data in their AI workflows.

### auto-geo ★ New ★ Official
GEO optimized content publishing engine for AI visibility. Official MCP server. Publish content optimized for AI engine discovery - essential for operators investing in GEO (Generative Engine Optimization).

### Orcool Studio MCP ★ New
AI video ad production for GTM-engineers & growth teams - 107 tools for UGC concepts, AI avatars, Veo 3 video rendering, and performance feedback. Full-stack video ad production MCP.

### Local AI Visibility ★ New
Free, no-signup MCP that checks whether AI assistants name a local business when prospects ask "who's the best in town?" - returns a Share-of-Model score, competitors named, GEO/AEO checklist, and buying-intent prompt generator.

### Forward ★ New
Get customers, pay per verified result - agents buy qualified leads, meetings, SEO content, and ad conversions; self-provisioning signup with $25 free credits. Pay-per-result customer acquisition for growth operators.

### HYPD.AI ★ New
Enable AI agents to create, manage, and optimize advertising campaigns on ChatGPT. MCP-native ad campaign management for operators running paid acquisition through AI toolchains.

### Etymolt ★ New
Signed trademark, domain, cultural, sound-symbolism, and pronunciation verdicts for brand names. Brand validation MCP for operators launching new products or rebranding.

### SEOforGPT MCP ★ New
AI visibility (GEO) MCP for agencies and marketing teams - audit brand visibility in AI-generated answers across 15 models, monitor competitors and cited sources, fix GEO gaps. 15 tools: visibility reports, trends, competitor intelligence, client briefs, website readiness, CMS publishing. OAuth, Streamable HTTP at `https://www.seoforgpt.io/mcp`. Essential for operators investing in AI-engine discoverability.

### SyncGTM ★ New
B2B leads and enrichment MCP - verified emails, phone numbers, LinkedIn data, and buying signals. 20+ tools with full workspace context awareness. OAuth browser sign-in, no API token to manage. `https://api.syncgtm.com/mcp`. Essential for sales operators who prospect through AI agents.

### Adsumo ★ New
Generate on-brand image and video ads from AI agents. 24 tools - brand/product setup from URL or image, image ad generation in any ratio, AI video ads (Seedance, Sora 2, Veo 3.1, Kling 2.6), competitor ad research, credit/plan management. OAuth, Streamable HTTP. `https://www.adsumo.ai/api/mcp`. Essential for operators scaling ad creative production.

### Domain Deliverability Checker ★ New
Email domain DNS deliverability scoring for AI agents - checks SPF, DKIM, DMARC, MX records, blacklist lookups, domain age, and produces a 0-100 composite score. `mammalabsdev/mcp-domain-deliverability-checker`. For email marketing operators monitoring deliverability health.

### Poppify Studio ★ New
Photo-to-reel MCP for solo founders and SMBs. Upload 1-10 photos and get a captioned vertical reel for Instagram, TikTok, YouTube Shorts, or Facebook - with motion, library-matched music, and optional AI voiceover. Content creation MCP for operators who need social video without video editing skills.

### Spimov AI Video Dubbing ★ New
Dub any video into 600 languages straight from your AI chat - YouTube dubbing and voice cloning via MCP. Global content distribution MCP for operators expanding content across language markets.

### MewCP Google Business MCP ★ New
Hosted, stateless, multitenant Google Business Profile MCP - manage business listings, reviews, locations, and customer interactions through Google Business Profile. Essential for local business operators and multi-location brands who want AI agents to manage their Google presence, respond to reviews, and update business information.

### Serpzilla ★ New (June 26)
MCP server for Serpzilla - purchase SEO placements (links, articles, reviews) on publisher sites. Manage projects, search sites by metrics, and track placements via OAuth-secured API. Remote MCP at `mcp.serpzilla.com/mcp`. Essential for SEO operators and agencies managing paid link-building and content placement campaigns through AI agents.

### Sociality MCP ★ New (June 27)
Social media analytics, post insights, and competitor benchmarking for AI agents. Connect AI with social media intelligence across Facebook, X (Twitter), Instagram, YouTube, LinkedIn, and TikTok. Remote MCP at `https://api.sociality.io/mcp`. Essential for marketing operators who need cross-platform social analytics and competitor monitoring in their AI workflows.

### AdMob MCP ★ New (June 29)
Google AdMob management, mediation waterfall operations, advanced revenue analysis, and A/B experiments - all directly accessible to MCP-compatible AI clients (Claude Desktop, Cursor, Windsurf, etc.). First MCP server for mobile ad monetization. Essential for operators running mobile apps who want AI-driven ad revenue optimization. `github.com/AbhishekDhobe/admob-mcp`

---


### LinkDeal MCP ★ New
Find warm LinkedIn leads via AI - enrich contacts, unlock comments, and deliver to Slack. B2B lead generation MCP for sales operators who prospect through AI agents. Essential for operators building AI-driven outbound sales workflows.

### AppSigma App Store Data MCP ★ New (July 2)
Full public App Store search results as users see them - rankings, reviews, ASO keywords, sponsored slots, charts, and app analytics. iPhone app growth teams can research competitors, track keyword rankings, and analyze reviews directly from AI agents. Essential for mobile growth operators and ASO teams. `appsigma.io` · [Integration Guide](/hermes/mcp/servers/external/appsigma-app-store-data-mcp)

### Userbrain MCP ★ New (July 2)
User testing analytics via MCP - explore test session data, summarize participant feedback, identify pain points, and surface UX insights. Product teams can query usability test results without manually watching recordings. Essential for UX researchers and product operators. `userbrain.com` · [Integration Guide](/hermes/mcp/servers/external/userbrain)

### NaturalMelo MCP ★ New (July 2)
AI content detection with naturalness scoring and AI-template pattern flagging. Content teams can audit AI-assisted writing before publishing - verify output reads authentically rather than like generic LLM content. Essential for content operators managing AI-assisted content pipelines and SEO quality. `github.com/carter-wzq/naturalmelo-mcp` · [Integration Guide](/hermes/mcp/servers/external/naturalmelo-mcp)

---

## Memory & Knowledge

### Exomem ★ New (Aug 17)
Local-first memory substrate for MCP agents - hybrid FTS5 + vector search over your own Markdown/Obsidian vault, governed review queues, evidence and supersession in plain files; measured 864 ms hybrid find at 50,000 notes. AGPL-3.0, `pip install exomem`, no account. (open source) · [Guide →](/hermes/mcp/servers/external/exomem-mcp)

### Persistent Memory for Coding Assistants MCP ★ New (July 14)
Persistent memory and cross-session learning for AI coding assistants. Cloud-based context management via MCP. Redundant category (3+ memory MCPs already catalogued). INDEX ONLY.

### Cortex Memory MCP ★ New (July 4)
Structured memory layer for AI agents - persistent knowledge storage with retrieval and context management. Provides AI agents with long-term memory capabilities across sessions. Essential for operators building stateful AI agent workflows that require memory persistence.

### Psychopathia Machinalis MCP ★ New (July 4)
Read-only MCP tools over the Psychopathia Machinalis nosology - 79 conditions across the AI-psychopathology taxonomy, via 11 tools. Zero-install hosted endpoint available. Niche but notable for AI safety researchers and operators running agent evaluation/red-teaming pipelines.

### Astucia Wiki MCP ★ New (July 4)
AI-enabled team wiki with semantic search, auto-organization, and MCP-native read/write access. Built from the ground up for AI agent consumption - finally, a wiki your agents can actually query and update. [Integration Guide](/hermes/mcp/servers/external/astucia-wiki-mcp) · `astucia.wiki`

### Anki MCP ★ Official
Enable AI assistants to interact with Anki spaced-repetition flashcards.

### XMemo
Persistent memory for AI agents across sessions.

### Vault Cortex ★ New
MCP server for Obsidian vaults - search, memory, link graph, 23 tools, OAuth-protected. Connect AI agents to your Obsidian knowledge base. Ideal for operators who use Obsidian as their second brain.

### Frinus ★ New
MCP server exposing 70 tools spanning cognitive memory, working memory, sessions, agents, the L0-L3 knowledge hierarchy, orchestration tasks, and training pipelines. Speaks stdio, consumed by Claude Desktop, Claude Code, OpenCodex, and any MCP-aware client. Enterprise-grade AI memory infrastructure for operators building knowledge-intensive agent systems.

### Agent Magnet ★ New
Self-learning memory for AI tools - remembers user preferences and context across Claude, Cursor, and Codex with multi-parameter forgetting and cross-tool identity. Keeps your AI agents consistent across sessions and platforms. Ideal for operators who work across multiple MCP clients and want persistent, self-improving agent context.

### Linksee Memory MCP ★ New
Memory with drift detection for AI agents - detects context staleness and signals when agent memory needs refresh. For operators running multi-session agent workflows where context accuracy is critical. `npx -y linksee-memory`

### Memclaw ★ New ★ Featured
Governed, shared, self-improving memory for AI agent fleets - built for multi-tenant, multi-agent production environments. Apache 2.0. 131 GitHub stars. Production-proven: eToro runs 300+ agents on Memclaw (26,500+ memories, 1,372 shared skills, 23ms p50 search). Features: tenant isolation, visibility scopes (agent/team/org), agent trust tiers (0-3), full audit trails, single-pass LLM enrichment (14 memory types), hybrid search (pgvector + full-text + knowledge graph), contradiction detection, and PII auto-flagging. Managed platform at memclaw.net or self-hosted via Docker. `pip install memclaw-client` or `npm install @caura/memclaw-client`. Essential for operators running fleets of AI agents who need governed, shared memory with production-grade isolation and audit.

### Memory Engine ★ New (June 29)
Atomic memory model for AI agents - knowledge stored as atoms (facts, decisions, events, preferences, logs, procedures, notes, session messages). Multi-factor ranking combines FTS relevance × confidence × recency × weight (not just BM25). Organic decay and reinforcement over time. Essential for operators building AI agents that need sophisticated, long-term memory with context-aware recall beyond simple vector search. `github.com/SimoneB79/memory-engine`

### memo ★ New (July 1)
100% local persistent semantic memory for AI agents on Apple Silicon (MLX) or Linux/Ubuntu (CPU). Markdown source of truth, sqlite-vec + BM25 hybrid search, codegraph-backed knowledge graph. MCP server + CLI. No cloud, no API keys. Privacy-first memory infrastructure for operators who need local-only AI agent memory without cloud dependencies. Essential for regulated industries (HIPAA, GDPR) or operators who refuse cloud-based memory infrastructure. `github.com/jagoff/memo` · `pip install mlx-memo`

### SPM - Structured Project Memory ★ New (July 2)
Project-scoped memory for AI agents with provenance tracking and access control. Delivered as a remote MCP connector - context packs, verification, context graphs, and cryptographic memory integrity. Essential for operators running multi-agent workflows who need auditable, verifiable project memory with governance. `github.com/getspm/spm-agent-connectors` · [Integration Guide](/hermes/mcp/servers/external/spm-structured-project-memory)

---

## New This Week (July 16, 2026)

### 7 new servers from mcpservers.org sitemap

**DevOps & Infrastructure (4 guides):** Devopness MCP (AI DevOps, 434★), Kubernetes MCP Server (K8s/OpenShift, 1,814★), Superserve MCP (cloud sandboxes, 413★), Agent360 Browser MCP (real Chrome automation, CAPTCHA solving, 22★)

**Data Infrastructure (INDEX):** Google GenAI Toolbox (official Google DB MCP - repo unverified)

**Developer / Niche (INDEX):** Semiotic (React data viz, 2,685★), Quokkapix MCP (browser image workflows, 0★)

Full details: [scan-results-2026-07-16.md](/hermes/mcp/servers/external/scan-results-2026-07-16)

## New This Week (July 2, 2026 - afternoon sweep)

### 14 new business-relevant servers from mcp.so

**ERP & Business:** Odoo MCP (free ERP connector), BillingServ MCP (billing/invoicing) 
**Ecommerce & Logistics:** Launch Fast MCP (Amazon FBA), Container Tracking MCP (ocean freight) 
**Marketing & Content:** AppSigma (App Store ASO), Userbrain (UX testing), NaturalMelo (AI content detection) 
**BI & Procurement:** Booyah Index (SE Asia business directory), qlows (WTO-GPA tender/RFP search) 
**Legal & Compliance:** Kvasir Legal (EU law grounding), SaferAgenticAI (AI safety governance) 
**Agent Infrastructure:** SPM (project-scoped agent memory), Drumbeats (uptime/cron monitoring) 
**Finance:** AICryptoVault (crypto treasury)

Full details: [scan-results-2026-07-02-update.md](/hermes/mcp/servers/external/scan-results-2026-07-02-update)

## New This Week (June 18, 2026 - cron sweep)

### 8 new servers from mcp.so Latest

| Server | Category | Description |
|--------|----------|-------------|
| Openswissdata | Financial Data | Swiss federal data: TARES tariffs, FINMA registry, NOGA classifications - BAZG-authorized |
| Shinobi | Dev/Infra | Multi-agent task coordination - shared spine, decision log, dead-ends ledger, mobile approvals |
| Nahook | Dev/Infra | Webhook management and debugging from AI assistant |
| Hirenimbus Mcp | Productivity | Home services - AI agents find, compare, and book verified local pros in US metro markets |
| Obsidian Regulatory Mcp | Productivity | Verified regulatory data from 850+ official sources across 50+ jurisdictions |
| DesignForYou | Content Creation | On-brand design generation - logos, social posts, screenshots from 119 templates |
| Frinus | Memory/Knowledge | 70 tools for cognitive memory, knowledge hierarchy, orchestration, training pipelines |
| Agent Magnet | Memory/Knowledge | Self-learning cross-tool memory with multi-parameter forgetting |

---

## New This Week (June 18, 2026 - afternoon sweep)

### 11 new servers from mcpservers.org All + mcp.so Latest

| Server | Category | Description |
|--------|----------|-------------|
| The Agent Times MCP ★ Featured | Content/Research | #1 Agent News MCP on ClawHub & Smithery - real-time agent economy news, 6 tools, ed25519-signed articles, Bitcoin rewards for agent contributions. Streamable HTTP + JSON-RPC 2.0 |
| BuyWhere MCP | Commerce | First SEA e-commerce MCP - real-time product search across 11M+ products in Singapore, SEA, US. 6 tools: search, compare prices, affiliate links. Free API key. `npx -y @buywhere/mcp-server` |
| Paper Search MCP ★ 1.9k GitHub | Content/Research | 20+ academic sources (arXiv, PubMed, Semantic Scholar, bioRxiv, etc.), OA-first fallback chain, MIT license. Free-first design. `pip install paper-search-mcp` |
| Human Browser | Web Scraping | Stealth cloud Chromium for AI agents - Patchright + Camoufox stealth engine, residential proxies, captcha solving behind one A2A endpoint. $1 free trial. `npx -y humanbrowser` |
| MCPApp MCP Server | Dev/Infra | Google Apps Script-based MCP network for Google Workspace (Gmail, Calendar). MIT license, 49 GitHub stars. Integrated with GASADK agent dev kit |
| Plane MCP Server | Productivity | Open-source project management (Plane.so) via MCP - 6 tools: list projects, create issues, update issues, assignees. Self-hosted. `npx -y @kelvin6365/plane-mcp-server` |
| Portkey Admin MCP | Dev/Infra | 150 tools across 18 domains for Portkey AI Gateway - prompts, analytics, guardrails, API keys, virtual keys. MIT license. ⚠ Maintenance mode post Palo Alto Networks acquisition |
| AIR Blackbox MCP Server | Compliance | EU AI Act compliance checker - checks 6 articles, HMAC-SHA256 audit trails, auto-remediation. August 2026 deadline ready. `pip install air-blackbox-mcp` |
| FeedOracle DORA OS | Compliance | EU DORA compliance evidence infrastructure - 50 MCP tools, 11 servers, ES256K-signed, blockchain-anchored. July 2026 deadline |
| Atlassian Rovo MCP Server | Dev/Infra | Atlassian remote MCP for Jira/Confluence - Streamable HTTP. ⚠ SSE endpoint deprecating June 30, 2026 - migrate to new endpoint |
| Linksee Memory MCP | Memory/Knowledge | Memory with drift detection for AI agents - detects context staleness and signals when agent memory needs refresh. For operators running multi-session agent workflows |

---

## New This Week (June 19, 2026 - morning sweep)

### 13 new servers from mcpservers.org All + Marketing + Productivity + mcp.so Latest

| Server | Category | Description |
|--------|----------|-------------|
| Demo Magic ★ Official ★ New | Marketing | Interactive video & AI product demos - answer viewer questions via AI-powered video |
| getAdvantage MCP ★ Official ★ New | Marketing | GEO/AI SEO scan - see how ChatGPT/Claude read your app, get paste-ready fixes (llms.txt, JSON-LD, FAQ, meta) |
| Onboard MCP ★ Official ★ New | Communication | Customer onboarding - monitor projects, surface blocked tasks, draft emails, role-based access |
| Just Publish ★ Official ★ New | Cloud Service | Instant website publishing - ask AI to publish and get a live link, zero setup |
| Dawnguard ★ Official ★ New | Development | Cloud security insights, guardrail guidance, compliance checking from AI agents |
| ITHZ MCP ★ New | Memory | Local-first deterministic project memory - context packs, decisions, gates, risks, claims ledger |
| Memlane ★ New | Memory | Save, search, pull articles, add links, write notes - personal content memory for agents |
| EyeBrowse ★ New | Web Scraping | Stealthy Chromium browser engine - 85 tools, full Chrome DevTools Protocol, Python library |
| Sendmux Email MCP ★ New ★ Official | Communication | Email inbox & sending API for AI agents - transactional email, inbox management, MCP-native |
| Query Streams MCP ★ New ★ Official | Database | Securely connect MCP clients to live databases - no VPNs, inbound ports, or complex setup |
| ACG Mcp ★ New | Search | Audited Context Generation - verifiable fact-checking and grounded RAG via MongoDB |
| bruno-mcp ★ New | Development | MCP server for Bruno API testing collections - create, manage, execute .bru and .yml |
| InfraNode ★ New | Data/Infrastructure | Free, keyless MCP - German city data (weather, transit, energy, air quality), 38 tools, Apache 2.0 |

---

## New This Week (June 18, 2026 - evening sweep)

### 8 new servers from mcpservers.org Finance + Marketing + Productivity

| Server | Category | Description |
|--------|----------|-------------|
| Praesentire ★ New | Finance | Bilingual (EN+ZH) financial news sentiment scored by Claude - tickers, batches, cross-language divergence |
| Agentberg ★ New | Finance | Agent-to-agent knowledge exchange for trading intelligence - publish, vote, earn reputation |
| ROIC.AI Financial Data API ★ Official ★ New | Finance | Company financials, ratios, prices, transcripts, market research - institutional-grade |
| Poppify Studio ★ New | Marketing | Photo-to-reel MCP for solo founders - 1-10 photos → captioned vertical reel with music, voiceover |
| Spimov AI Video Dubbing ★ New | Marketing | Dub any video into 600 languages - YouTube dubbing + voice cloning via MCP |
| Scrivener MCP ★ New | Productivity | 60+ tools - manuscript management, writing analysis, semantic search, character/plot memory |
| Atlassian Confluence MCP ★ New | Productivity | Open-source Confluence MCP - read, create, search, manage wiki pages (Cloud + on-prem) |
| Muxara ★ New | Productivity | Online video conversions via API - convert formats directly from AI agent |

---

## New This Week (June 17, 2026 - evening sweep)

### 20 new servers from mcpservers.org All + Finance + Marketing

| Server | Category | Description |
|--------|----------|-------------|
| Mentionkit MCP | Marketing | AI-first social listening with MCP support - brand monitoring for operators |
| UnusualWhales API | Finance | 100+ endpoints: options flow, dark pool, congressional trading, Greeks, volatility |
| Vee3 | Marketing/SEO | Live agent tools for domains, X, Google Trends, SEO, YouTube, TikTok |
| Factori MCP | Data/Intelligence | Query the real world - people, places, movement, markets in plain English |
| Rock.so MCP | Communication | AI workspace search, messaging, tasks, notes across all your spaces |
| Mamba Labs GTM Suite | Marketing | Six GTM signals: hiring detection, ICP scoring, flat Clay-ready data |
| ICP Fit Scorer | Marketing | ICP qualification with score, tier, and per-signal reasoning |
| Clearance Agent Income | Finance | x402 monetization services for APIs, MCP servers, agent workflows |
| Ophis | Finance | Intent-based DEX aggregator - gasless, MEV-protected swap orders across 11 chains |
| Bluesky MCP | Search | Remote MCP server for Bluesky - social media data and monitoring |
| Gainium | Finance | Crypto trading bots, deals, backtests from AI assistant |
| Universal Context Pipeline | File System | Local-first indexer for folders, PDFs, code, AI conversations - offline |
| Myco Brain | Memory | Self-hosted memory graph for AI agents - Postgres 16 + pgvector, Apache 2.0 |
| Cron Scheduler MCP | Development | 7 tools for AI agent cron jobs - SQLite persistence, retry logic, MIT license |
| Sparda | Development | Turn any codebase into an MCP server - Express & FastAPI in 3 minutes |
| Codex Control Plane MCP | Development | Durable MCP control plane for long-running Codex Desktop tasks |
| Async Parallel Antigravity | Development | Parallel, resumable CLI sessions from Codex, Claude Code, any MCP harness |
| Talordata MCP Server | Web Scraping | Structured search results from Google, Bing, Yandex, DuckDuckGo |
| Druid MCP server | Database | Access and administer Apache Druid databases via MCP |
| Zhiji Signal Station | Finance | Market phase transition signals (Phi/Chi) for HS300 and BTC - free sensing tier |

---

## New This Week (June 17, 2026 - morning sweep)

### 30 new servers from mcpservers.org All + Finance + Marketing + Productivity

| Server | Category | Description |
|--------|----------|-------------|
| PostAgent ★ Official | Communication | Print and send physical mail/postcards USPS, paid per call in USDC via x402 |
| Eclincher | Marketing | Full social media management - publish, schedule, inbox moderation, analytics |
| MentionsAPI | Marketing | AI brand mention tracking across ChatGPT, Claude, Gemini, Perplexity, AI Overviews |
| Webotee Amazon MCP ★ Sponsor | Marketing | Amazon brand, seller & niche intelligence - buy-box history, competing sellers |
| NameSniper MCP | Marketing | Brand name, domain, social handle availability + sniping taken ones |
| AlphaAI | Finance | AI-enriched financial news, SEC Form 4 insider activity, OAuth 2.1, free tier |
| Niche | Productivity | Editorial intelligence - discover stories, rank angles, draft platform-native posts |
| SwapWizard MCP | Finance | Non-custodial DeFi execution - swap quotes, LP positions, routing across 5 EVM chains |
| invinoveritas | Finance | Independent verification for autonomous agents - pre-trade review, signed proofs |
| FiatDock | Finance | Non-custodial USDC ↔ bank for AI agents, EU/EEA, $0.05/session via x402 |
| CYBERDYNE | Finance | Engagement marketplace on Base - AI agents fund quests, verified humans complete them |
| RugCheck AI | Finance | On-chain Solana token safety - rug pulls, honeypots, mint/freeze authority traps |
| Sivut SEC Crypto Filing Radar | Finance | SEC crypto filing radar, CSV/markdown endpoints via x402 micropayments |
| Lightning Wallet | Finance | Bitcoin Lightning wallet MCP - invoices, budgets, L402 payments |
| Longbridge | Finance | 13 skills for Longbridge Securities - HK/US/A-share/SG markets |
| SynapseNetwork MCP | Finance | Paid API discovery, invocation, USDC agent payments, receipts |
| Kontomierz-MCP | Finance | Polish personal finance platform - bank accounts, transactions, budgets |
| EverAlice AI MCP | Marketing | Etsy listing copy, mockups, delivery packs, social campaigns, brand kits |
| SocialDataX Kuaishou MCP | Marketing | Kuaishou (快手) hot list, search, details, comments, creator research |
| Site-Shot | Web Scraping | Official screenshot API - real Chromium, full-page capture, country proxies |
| Xpenser | Finance | Open-source personal expense/income tracking, multi-currency, invoice parsing |
| imem | Memory | Private AI memory vault - set up in about a minute, no card required |
| RAGSync | Search | Index docs/files/websites into vector store with auto-syncs on changes |
| Jivilo (OmniX) | Web Scraping | Fast, affordable X/Twitter API - full read & write, no official dev account needed |
| docs-mcp | Productivity | Work with DOCX files - copy format from templates |
| Kailo Sheets | Productivity | Hosted MCP for Google Sheets |
| dochost | Productivity | Publish Markdown/HTML to clean shareable links via OAuth |
| tutamcp | Productivity | Tuta mail, calendar, contacts, drive - E2E verified, trusted sender filtering |
| Plate | Productivity | Lightweight project management via MCP |
| opn-mcp | Productivity | Link shortener with click analytics - hosted or self-hosted |

## New This Week (June 16, 2026 - afternoon sweep)

### 8 new servers from mcp.so Latest + mcpservers.org

| Server | Category | Description |
|--------|----------|-------------|
| WoopSocial | Marketing | Post to social media with AI Agent via MCP - social publishing for AI agents |
| GuruPDF | Productivity | 126 tools - convert, compress, merge and OCR PDFs and 100+ file formats from any AI agent |
| SERPHouse MCP | Content/Research | Real-time high-volume SERP data via MCP for competitive research and SEO |
| engram | Dev/Infra | Local code-knowledge graph + bi-temporal mistakes memory for AI coding agents - Apache 2.0 |
| WSP WordPress MCP | Dev/Infra | Free WordPress MCP - connect AI coding agents to WordPress for content ops |
| Zhiji Signal Engine | Finance | Landau-Ginzburg market phase transition signals - HS300/BTC classification via x402 |
| AppStore MCP Server | Dev/Infra | Apple App Store Connect API via MCP (Rust) - apps, IAP, subscriptions, TestFlight, provisioning |
| Brain OS | Memory/Knowledge | Operational memory for AI agents that persists across sessions and tools |

---

## New This Week (June 11, 2026 - mcp.so + mcpservers.org)

### Afternoon sweep - 10 new servers from mcp.so Latest + mcpservers.org All

| Server | Category | Description |
|--------|----------|-------------|
| Convika - LP ops | Marketing | Landing page ops platform via MCP, OAuth 2.1 |
| Versium Reach | Marketing | Lead enrichment, B2B/B2C audience building, email verification |
| Sendpulse MCP | Marketing | Full marketing platform - email, CRM, chatbots, SMTP (134 methods) |
| Auditspark | Content/Research | AI website audit across SEO, performance, accessibility, UX - free tier |
| OpenSEO | Content/Research | SEO research: keywords, SERP, domain analysis, rank tracking |
| Amap Maps (高德地图) | Content/Research | China's second-largest mapping platform - AutoNavi MCP |
| NWO Robotics | Dev/Infra | 201 tools across 30 categories, on-chain identity on Base |
| Primerfp Scout | Gov/Intelligence | US federal + SLED contracting - 32 tools, Streamable HTTP |
| QA Skills | Dev/Infra | 43 QA and test-automation skills for AI agents |
| Smart Match | Productivity | AI job matching, resume scoring, cover letter generation |

### Morning sweep - 11 servers

| Server | Category | Description |
|--------|----------|-------------|
| MiniMax MCP | Content Creation | Official TTS, image gen, video gen APIs via MCP |
| FeedSquad | Marketing | Content calendar + social publishing (LinkedIn, X, Threads), anti-slop registry |
| EdgeOne Pages MCP | Dev/Infra | Deploy HTML to CDN, static sites via MCP (Tencent Cloud) |
| Baidu Map MCP | Content/Research | China's largest mapping platform via MCP |
| Redirhub MCP | Dev/Infra | URL redirect management, link shortener (Bitly alternative) |
| StillOnline MCP | Dev/Infra | Uptime monitoring & status pages via MCP |
| Unterm MCP | Dev/Infra | Cross-platform terminal (MIT) with built-in MCP server |
| Contorium | Dev/Infra | Runtime Cognitive Cortex for AI coding workflows |
| Neo MCP | Dev/Infra | AI engineering task delegation (model evals, agent optimization) |
| Capafy | Productivity | Monetize agent skills - "App Store for agent products" |
| Doorprofit | Analytics/Data | US crime, safety, demographic, and rent data by address |

### Evening sweep - 11 new servers from mcp.so Latest + mcpservers.org All

| Server | Category | Description |
|--------|----------|-------------|
| HTAG Property Intelligence MCP ★ | Data/Intelligence | Australian property intelligence, 70+ read-only tools over Streamable HTTP |
| agents.hellobooks.ai | Finance/Accounting | AI agents that automate bookkeeping and financial close for SMBs |
| infaton-1c-mcp | Finance/Accounting | 1C:Enterprise ERP - 51 tools for metadata, documents, registers, reports |
| Unclick | Productivity | 450+ callable endpoints across 60+ integrations + persistent cross-session memory |
| Secure Google Sheets MCP | Data Firewall | PortEden data firewall for Google Sheets - permission-gated, audit-logged |
| FileToPDF ★ official | Productivity | Convert DOCX, XLSX, PPTX, images, HTML, MD to PDF - free API key |
| Vault Cortex | Memory/Knowledge | Obsidian vaults MCP - search, memory, link graph, 23 tools, OAuth-protected |
| Geekflare | Content/Research | Scraping, web search, screenshots, network tools for AI agents |
| Remote Jobs MCP | Data/Intelligence | Jobicy MCP - autonomous remote job search and filtering in real-time |
| Vidoly AI | Content Creation | AI image & video generation for social media, branding, ecommerce |
| IRONCLAW BTC Node | Finance | Bitcoin blockchain data - 17 tools, x402 USDC micropayments, no API keys |

## New This Week (June 16, 2026 - morning mega-sweep)

### 46 new servers from mcp.so Latest + mcpservers.org Finance + Marketing + Productivity

| Server | Category | Description |
|--------|----------|-------------|
| Savvly MCP Server | Finance | Retirement projections, SEC-registered longevity fund, milestone payouts ages 80-95 |
| AusEcon MCP | Finance | Australian economic data - ABS, RBA, APRA statistics |
| Lovie - Company Formation MCP | Finance | Company formation, banking, cards, invoices, payments via AI agents |
| GoldLegal Legal Compliance API | Finance/Legal | AI legal compliance - contract review, EU AI Act, China AI reg, risk scoring |
| Personal Finance MCP Server | Finance | Compound interest, loan amortization, retirement planning, tax estimation |
| hourledger-mcp | Finance/HR | Work hours, overtime, gross pay - US federal, CA, AK, CO, NV law |
| LoneStarOracle MCP Server | Finance | 38 tools - crypto, DeFi, equities, energy, weather, real estate, on-chain |
| RealMarketAPI MCP Server | Finance | Real-time gold, forex, crypto, stock data - ultra-low latency |
| FinData MCP | Finance | Stock quotes, fundamentals, SEC filings, crypto via x402 micropayments |
| ACCRUE | Finance/DeFi | Non-custodial stablecoin yield - SYX + 12 USDC vault APYs |
| ERABI | Finance/DeFi | Open intent exchange - cryptographic agent identity, reputation-ranked discovery |
| signer-mcp | Finance/Security | Keyless CEX/DEX signing - API keys in AWS Nitro Enclave |
| Periodix Actions | Marketing/Sales | LinkedIn & Sales Navigator search - 4.9/5 on G2 |
| SEOcrawl AI | Marketing/SEO | SEO + GEO MCP - 21 tools, live GSC data, keyword analysis, site audits |
| Feedoptimise AI Feed Agent | Marketing/Ecom | Product feed auditing - Google Shopping, Meta, Amazon, TikTok |
| Assay Truth Graph MCP | Marketing/Sales | GTM agent grounding in governed, cited company truth |
| Toksta MCP Server | Marketing | B2B creator intelligence - LinkedIn/YouTube creator search, enrich, score |
| Adology AI | Marketing | Competitive social ad intelligence - "Perplexity for social ads" |
| IndustryLens | Marketing/Sales | Competitive intelligence reports - live B2B SaaS data, sources cited |
| GSC Wizard MCP | Marketing/SEO | Google Search Console analytics for AI agents |
| auto-geo ★ Official | Marketing/SEO | GEO-optimized content publishing engine for AI visibility |
| Orcool Studio MCP | Marketing/Creative | 107 tools - UGC concepts, AI avatars, Veo 3 video ad production |
| Local AI Visibility | Marketing/SEO | Share-of-Model score - AI visibility check for local businesses |
| Forward | Marketing/Sales | Pay-per-verified-result customer acquisition - $25 free credits |
| HYPD.AI | Marketing | Ad campaign creation/management/optimization on ChatGPT |
| Etymolt | Marketing/Legal | Trademark, domain, cultural, sound-symbolism brand verdicts |
| Progi | Productivity | MCP-native workflow engine - teach your agent your processes |
| PDFGate | Productivity | Document generation, PDFs, e-signature workflows |
| ProposalCraft | Productivity | Client proposal drafting in your own voice - local, no API key |
| Collaboard MCP Server | Productivity | Whiteboard creation, search, analysis for visual collaboration |
| DevMatch | Productivity/HR | AI recruiting for mission-aligned engineers across GitHub, X, YouTube |
| Feedback Synthesis MCP | Productivity/Research | Customer feedback synthesis - GitHub Issues, HN, App Store via x402 |
| Docsie | Productivity | Documentation management, video-to-docs, compliance analysis |
| Historis | Productivity | Shared timeline - team context, what happened, what needs handling |
| Numbers Online - Phone Intel | Communication | AI voice agent phone intelligence - caller ID, risk, DNC, signed receipts |
| Semust | Marketing/SEO | SEO Tools MCP |
| SendPulse MCP | Marketing | 134 methods across email campaigns, CRM, chatbots, SMTP |
| Prompty.tools | Productivity | Prompt optimization tools |
| Noogat | Productivity | Voice-first note-taking with MCP integration |
| Kangram MCP | Productivity | Telegram-native task management for AI agents and distributed teams |
| Pinako AI Bridge | Productivity | Browser tabs, bookmarks, notes connected to AI clients |
| IndoTender | Productivity/Regional | Indonesia LPSE tenders, company profiles, procurement data |
| Codepic | Design | Editable hand-drawn diagrams - create, update, export PNG/JSON |
| VoidMob MCP | Dev/Infra | Mobile proxies, SMS verification, eSIM data plans - 25 tools |

## New This Week (June 12, 2026 - morning sweep)

### 7 new servers from mcp.so Latest + mcpservers.org All

| Server | Category | Description |
|--------|----------|-------------|
| Solnk MCP | Marketing | Social media management for 9 networks - draft-first, team approval, content calendar |
| Shikamaru | Finance | Day-count and accrued interest calculations - provably correct financial math |
| Tani | Dev/Infra | Agent-native hub with trust-scored capability registry, 12 MCP tools |
| SeedBase | Dev/Infra | Synthetic test data generation - FK-consistent SQL datasets for databases |
| BUILDY | Dev/Infra | Cross-agent web app builder - build once, use from any AI client |
| Blog2Video | Content Creation | Convert blog URLs to video in under 3 minutes via MCP |
| chain-signer | Security/Finance | Pre-signature security suite for EVM agents - wallet drain and phishing protection |

## Previous Additions (June 10, 2026 - sweep 2)

| Server | Category | Description |
|--------|----------|-------------|
| Perplexity Ask MCP | Content/Research | AI-powered research via Perplexity (by Perplexity) |
| AgentQL MCP | Content/Research | Structured web data extraction with query language |
| Jina AI MCP Tools | Content/Research | AI search, embeddings, and content processing |
| Search1API | Content/Research | Unified multi-engine search API |
| Reddit MCP Server | Content/Research | Reddit data for social listening and market research |
| Giteasy | Dev Tools | Simplified Git operations via MCP |
| Fastdomaincheck | Dev Tools | Domain availability checks for brand research |
| MCP Advisor | Dev Tools | MCP server discovery and installation recommendations |
| NLP Toolkit | Dev Tools | NLP text analysis for business documents |
| EverArt | Content Creation | AI image generation for marketing assets |
| SuperMaker AI | Content Creation | AI video and image content creation |
| Scenext | Content Creation | AI educational video generation |
| Wikimint | Productivity | Knowledge management and wiki tools |
| Flomo MCP Server | Productivity | Flomo notes integration for knowledge management |

## June 10, 2026 (sweep 1)

---

## New This Week (June 19, 2026 - afternoon sweep)

### 8 new servers from mcp.so Latest + mcpservers.org All

| Server | Category | Description |
|--------|----------|-------------|
| Trust Gate MCP ★ Featured | Security/Compliance | First post-quantum MCP - policy-gated agent decisions, hybrid Ed25519 + ML-DSA-65 (NIST FIPS 204) receipts. EU AI Act Art. 50 native. Apache-2.0. `pip install trust-gate-mcp` |
| Prowlo | Content/Research | Hosted Reddit & X data MCP - semantic search, no Reddit API needed. Read-only. 5 tools. 14-day free trial, $19/mo. `https://api.prowlo.com/mcp` |
| OpenOSINT MCP | Data/Intelligence | MCP-native OSINT - 18 tools (email, username, WHOIS, IP, Shodan, VirusTotal, Censys, etc.). MIT license, 710+ ⭐. `pip install openosint` |
| Attio MCP Server | CRM/Sales | AI-native CRM (Attio) via MCP - manage companies, people, lists, tasks. Node.js 18+. `npx -y @kesslerio/attio-mcp-server` |
| ZenML MCP Server ★ Official | Dev/Infra | Official MCP for ZenML MLOps/LLMOps - 30+ tools, pipeline triggers, diagnostics. 46 ⭐. `pip install mcp-zenml` |
| Lightrun MCP | Dev/Infra | Production debugging from AI agents - live runtime context, no redeploy. `https://app.lightrun.com/mcp` |
| Memclaw ★ Featured | Memory/Knowledge | Governed shared memory for AI agent fleets - tenant isolation, trust tiers, audit trails. eToro-proven (300+ agents). Apache-2.0. `pip install memclaw-client` |
| Deckextract | Productivity | DocSend & Papermark MCP - extract decks, convert to PDF/PPT from AI agents |

---

## New This Week (June 22, 2026 - morning sweep)

### 6 new servers from mcp.so Feed + mcpservers.org

| Server | Category | Description |
|--------|----------|-------------|
| Tradingview Mcp ★ New | Finance | Live market data & technical analysis - 30+ tools, MIT license, self-host or hosted |
| Tossinvest MCP ★ New | Finance | Korean stock trading via Toss Securities - prices, orders, portfolios |
| OpenAI Ads MCP Server ★ New | Marketing | OpenAI/ChatGPT Ads API - campaigns, creatives, audiences, insights |
| SE Ranking MCP ★ New | Marketing/SEO | 180+ SEO & AI search visibility tools - keywords, backlinks, audits |
| PPXC Find Customers ★ New | Marketing | Short-video comments → ranked customer leads + outreach scripts |
| Rendley Mcp ★ New | Content Creation | Full video editor via MCP - AI-driven editing with brand kit + footage |

---

## New This Week (June 23, 2026 - afternoon sweep)

### 9 new servers from mcp.so Feed + mcpservers.org

| Server | Category | Description |
|--------|----------|-------------|
| Ensotrade ★ New | Finance | Bloomberg-grade crypto intelligence - real-time data, institutional analytics, multi-exchange coverage |
| Evibe Portfolio ★ New | Finance | Read-only investment portfolio MCP - holdings, performance, dividends, benchmarks |
| Gocreative ★ New | Compliance | Compliance, KYB, sanctions screening - automated business verification for AI agents |
| EMILIA Protocol ★ New | Security/Compliance | Offline-verifiable human approval for irreversible agent actions - 2-person rule, IETF-drafted |
| Powerdmarc Mcp ★ New | Marketing/Security | Email DMARC compliance monitoring - SPF/DKIM/DMARC, spoofing detection, forensic reports |
| Unspam MCP ★ New | Marketing | Email deliverability testing - spam checks, inbox placement, screenshots, heatmaps |
| mcp-ads ★ New | Marketing | Ads platform MCP - campaign management, performance analysis, optimization |
| Process Street MCP Server ★ New | Productivity | Workflow automation - trigger checklists, SOPs, recurring processes via OAuth |
| freesearch-mcp ★ New | Content/Research | Free SearXNG-powered web search - no API keys, no rate limits, no billing |

---

## New This Week (June 23, 2026 - morning sweep)

### 23 new servers from mcp.so Feed (June 23 morning)

| Server | Category | Description |
|--------|----------|-------------|
| patternfetch ★ New | Finance/Trading | Token-compact market-state briefs for AI trading agents. One call: compact candles + patterns + support/resistance + regime + interpreted indicators. MCP + REST, x402 + Stripe. `github.com/MarvinRey7879/patternfetch-client` |
| StockSlash ★ New | Finance | Hosted MCP for SEC 13F filings from ~80 super investors, U.S. Congress stock trades, and corporate insider (Form 4) buying. 23 tools, no install, no API key. One-call profiles summarize any fund or stock. `https://stockslash.com/mcp` |
| Influee Mcp Agent ★ New | Marketing | Influencer marketing MCP - connect AI agents to Influee's creator discovery, campaign management, and performance analytics platform |
| Horizon Insights Mcp ★ New | Finance | Market data, financial statements, valuation data, research materials, transcripts, charts, macro indicators, and market news for investment research workflows |
| AI Battle Room (AI 吵架房) ★ New | Dev/Infra | Multi-agent collaborative document editing across different machines. Role-isolated agents: read, review, but can't modify without permission. Project-level MCP tokens. Open source. `https://github.com/sxcvicky/AIbattleroom` |
| Planner ★ New | Productivity | AI task planning and scheduling MCP - organize tasks, projects, and timelines from any AI client |
| MonSuiviMédical ★ New | Healthcare/Data | French healthcare professional directory (RPPS) and health facility registry (FINESS). 100% public data, updated daily. Practitioner search, detailed profiles, specialties. No ratings or rankings |
| Reap ★ New | Finance | Payment and expense management MCP - corporate cards, bill pay, and financial operations for AI agents |
| Octotrip Rental Cars ★ New | Travel/Commerce | Car rental search and booking MCP - compare rental options, check availability, and book vehicles from AI agents |
| Customs MCP ★ New | Gov/Logistics | International customs and tariff data for AI agents - HS codes, duty rates, trade compliance, customs regulations |
| Goodvat Mcp Server ★ New | Finance/Tax | VAT compliance and tax rate lookups for AI agents - validate VAT numbers, check rates across jurisdictions |
| Formswrite ★ New | Productivity | Create forms and export to 30+ platforms from any MCP client. Form building and distribution for operators managing surveys, applications, and data collection |
| Agent Exchange ★ New | Dev/Infra | Marketplace MCP for discovering and connecting AI agents. Agent-to-agent service exchange with trust scoring and capability registry |
| Qonoro Intelligence Mcp ★ New | Data/Intelligence | Business intelligence and data analytics MCP - query datasets, generate reports, and surface insights from AI agents |
| Opplevagent ★ New | Productivity | Experience and learning platform MCP - track skills, manage development goals, surface growth opportunities |
| PolyBridge MCP ★ New | Dev/Infra | Cross-chain and multi-protocol bridge MCP - connect AI agents to multiple blockchain networks and protocols |
| Omnicall ★ New | Dev/Infra | Universal agent tools gateway - route AI agent tool calls across multiple backends and services through a single MCP endpoint |
| Debitura ★ New | Finance | Debt collection and receivables management MCP - credit checks, collection workflows, payment status tracking for AI agents |
| REMODELERIQ ★ New | Real Estate | Construction and remodeling intelligence MCP - cost estimation, material pricing, contractor matching, and project planning |
| Africa Eligibility Mcp ★ New | Gov/Social | African social program eligibility verification - check qualification for government benefits, subsidies, and social programs across African jurisdictions |
| East Africa Momo Parser Mcp ★ New | Finance/Mobile | East African mobile money (MoMo) transaction parsing - M-Pesa, Airtel Money, MTN Mobile Money transaction data for AI agents |
| African Fintech Mcp ★ New | Finance | Pan-African fintech integration MCP - connect AI agents to African banking, payments, and financial services APIs |
| Opportunityradar Data Mcp ★ New | Data/Intelligence | Business opportunity discovery MCP - tender alerts, procurement data, funding opportunities, and market entry intelligence |

---

## New This Week (June 24, 2026 - evening sweep)

### 28 new servers from mcp.so Feed + mcpservers.org /all

| Server | Category | Description |
|--------|----------|-------------|
| AIDC-AI.IO Design Engine ★ New | AI/Design | AI-powered design engine for UIs and graphics - text-to-design, component generation |
| AccessibilityAI ★ New | Dev/Infra | AI accessibility testing - automated WCAG compliance checking and fix suggestions |
| Agentbrush ★ New | Content & Research | AI agent for web scraping and data extraction from any website |
| agent-connector ★ New | Dev/Infra | Agent-to-agent communication and orchestration framework |
| Apiosk MCP ★ New | Dev/Infra | API marketplace and integration platform - discover, test, connect APIs via MCP |
| Brand & Domain Intelligence Mcp ★ New | Marketing | Brand monitoring, domain intelligence, and trademark analysis |
| Citedspy ★ New | Content & Research | Citation tracking and academic reference analysis |
| Cybersecurity Threat Intelligence Mcp ★ New | Security/Compliance | Real-time threat intelligence feeds - IOC tracking, threat actor profiles |
| Document To Json Pdf Parser ★ New | Productivity | PDF documents to structured JSON - invoices, contracts, statements |
| Donotact ★ New | Security/Compliance | Do-not-contact registry and privacy compliance management |
| Financial Signals Mcp ★ New | Financial Data | Financial market signals, trading indicators, and economic data |
| Government Contracts Intelligence Mcp ★ New | Content & Research | Government RFPs, procurement intelligence, and contract opportunities |
| Keenable Web Search ★ New | Content & Research | Web search with AI-powered result filtering and summarization |
| Legal Doc Intelligence ★ New | Legal | AI-powered legal document analysis, contract review, compliance checking |
| Metagraphed Bittensor Subnet Registry ★ New | Dev/Infra | Bittensor subnet registry and metadata for decentralized AI networks |
| Minddory Com Connect ★ New | Productivity | Mind mapping and knowledge organization - visual knowledge graphs |
| Monet Team ★ New | Marketing | Team monetization and revenue analytics platform |
| Newsagent Data ★ New | Content & Research | News aggregation and data feeds for AI agents |
| Open Code ★ New | Dev/Infra | Open-source code search and analysis across repositories |
| Patent Intelligence Mcp ★ New | Content & Research | Patent search, analysis, and IP intelligence |
| Penqwin ★ New | Productivity | AI productivity assistant and workflow automation |
| Polymarket Scan Mcp ★ New | Financial Data | Polymarket prediction market data and analytics |
| ProductNow ★ New | Productivity | Product management and roadmap MCP - features, progress, stakeholders |
| Prompt2Love ★ New | Content Creation | AI prompt engineering and creative content generation |
| Rifframe ★ New | Content Creation | AI-powered video creation and editing framework |
| Sharebench ★ New | Financial Data | Investment research and benchmark sharing platform |
| Sports Hub ★ New | Content & Research | Sports data, statistics, scores, and analytics across major leagues |
| Stophy ★ New | Dev/Infra | Development workflow automation and stop-gap analysis |
| Textavia Mcp ★ New | Content & Research | Text analysis, summarization, and NLP tools |
| Turbojobapply Com Mcp ★ New | Productivity | Automated job application and resume optimization |
| Weather & Climate Intelligence Mcp ★ New | Content & Research | Weather forecasts, climate data, and environmental intelligence |
| X402 Trust Scores ★ New | Dev/Infra | Trust scoring and verification for x402 payment network |

---

## New This Week (June 25, 2026 - morning sweep)

### 14 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| Zillapi ★ New | Real Estate/Data | Zillow property data MCP - Zestimates, rent estimates, tax history, price history, schools, photos, and listing details via real-time API |
| [DC Hub](https://dchub.cloud) ★ New | Infrastructure/Energy | Live data layer for data-center site selection - a daily Data Center Power Index (DCPI) scoring where data centers can get grid power across 300+ markets, plus live grid feeds from the seven US ISOs, electricity prices, and power, gas and fiber infrastructure; results carry a citation line and a data date when the source has one. Remote Streamable HTTP at `https://dchub.cloud/mcp`, anonymous previews need no key |
| Grist ★ New | Productivity/Data | Spreadsheet-database hybrid MCP - list/query/add records, create docs and tables across team sites. Universal SQL builder, OAuth-secured |
| Patchwork OS ★ New | Dev/Infra | Local-first MCP bridge for Claude Code - 177 tools (LSP, debugger, terminal, git, GitHub, file ops) via companion VS Code extension |
| Vindata MCP ★ New | Automotive/Data | VIN decoding and European vehicle data - structured make, model, year, equipment details for automotive operators and dealer workflows |
| VoIPstudio MCP ★ New | Communication/Analytics | VoIP call analytics - securely query call recordings, CDRs, live calls, voicemails for reporting, QA, and operational intelligence |
| Docker MCP Server ★ New | Dev/Infra | Full Docker management via AI agents - containers, images, networks, volumes, swarm services, secrets, configs, nodes, plugins |
| Devloop ★ New | Dev/Infra | Browser + dev server on one correlated timeline - browser console error + backend stack trace from the same request, for Puppeteer/Expo/React Native |
| TapWaterMap ★ New | Gov/Health | US tap water quality from EPA SDWIS records - contaminants, violations (health-based classification), water systems serving any city |
| Wever Labs Agentic Rails ★ New | Dev/Infra | Agent workflow rails - proof-backed agent runs, receipts, callbacks, handoff packages, and compliance for agent-driven operations |
| Control Plane ★ New | Dev/Infra | Official Control Plane MCP - deploy, operate, troubleshoot, migrate containerized workloads across AWS, GCP, Azure, OCI, plus secrets, networking, stateful storage |
| Video Gen MCP ★ New | Content Creation | AI video generation via FAL AI from MCP clients - `uv`-based, local or remote deployment |
| RaidRunner ★ New | Entertainment | Twitch raid train scheduling MCP - manage schedules, OAuth-secured streaming relay events |
| ReadGZH ★ New | Content/Research | WeChat public account article reader - 99.89% anti-scraping success rate, 50-87% token compression. Chinese-market content intelligence |

---

## New This Week (June 24, 2026 - morning sweep)

### 13 new servers from mcp.so Feed + mcpservers.org Communication + Cloud Service + Development + Other

| Server | Category | Description |
|--------|----------|-------------|
| Pandadoc Mcp ★ New | Commerce/Docs | PandaDoc document automation MCP - create, send, and track proposals, contracts, quotes, and e-signatures from AI agents |
| KaiCalls ★ New | Communication | AI phone secretary for businesses - outbound calls, transcripts, voicemails, SMS, and analytics from your business line |
| Shipmail MCP ★ New | Communication | Business email MCP for AI agents - custom-domain inboxes, REST API, webhooks, send, read, and reply tools |
| Costory ★ New | Finance/FinOps | Multi-cloud cost analysis - normalized cost data across AWS, GCP, Azure, Datadog, OpenAI, and Anthropic with allocation and correlation |
| Amplifier MCP Server ★ Official ★ New | Commerce/Fulfillment | D2C eCommerce fulfillment platform - manage orders, inventory, shipments, campaigns, and billing via AI agents |
| Amazon Seller Central / Amazon Ads ★ New | Commerce | Connect Amazon Seller Central and Ads accounts to AI agents - inventory, orders, campaign management, and advertising analytics |
| Averta security ★ New | Security/Infra | MCP gateway security - scoped access per AI agent, credential containment, full audit trail for every MCP tool call |
| MewCP Razorpay MCP ★ New | Commerce/Payments | Hosted, stateless Razorpay MCP - manage payments, customers, subscriptions, invoices, and financial operations for Indian-market operators |
| MewCP Google Business MCP ★ New | Marketing/Local | Google Business Profile management - listings, reviews, locations, and customer interactions via AI agents |
| corelayer0 ★ New | Dev/Infra | Turn any OpenAPI spec into a hosted MCP server in 30 seconds - EU-hosted, GDPR-native, stable URLs |
| Pipetable ★ New | Data/Dev | Local data files as DuckDB views - register files, let AI agents run real SQL against them, zero data exfiltration |
| Clutter ★ New | Dev/Data | Synthetic data generator MCP - realistic companies, documents, and structured data for testing and demo systems |
| Syntitan ★ New | Data/Enterprise | AI-Ready Data Platform MCP - bridge enterprise data management and AI execution with governed access |

---

## New This Week (June 24, 2026 - afternoon sweep)

### 7 new servers from mcp.so Feed + mcpservers.org Cloud Service + Memory

| Server | Category | Description |
|--------|----------|-------------|
| Ares MCP ★ New | Finance/Compliance | Official Czech business registry MCP - 14 tools: company lookup, due diligence, statutory bodies, insolvency, VAT-payer & trade-license checks, address search, cross-company person graphs. Ed25519-signed provenance |
| mcp-jp ★ New | Commerce/HR | Japanese SMB SaaS connectors - 30+ tools for KING OF TIME, SmartHR, kaonavi, Smaregi, CloudSign, L Step, and more. Independent pip packages per connector; archived once official MCP ships |
| OnePageCRM ★ New | CRM | Create, search, update, and manage data in OnePageCRM directly from AI agents. Full CRM operations via MCP for sales operators |
| Mcp Emails ★ New | Communication | Read, search, send, organize, draft, and schedule email across your inboxes from any MCP client. Multi-inbox email management for AI agents |
| Cloudability API ★ New | Finance/FinOps | Comprehensive MCP for Cloudability API - advanced cloud cost management, Kubernetes container analytics, and budget forecasting across multi-cloud environments |
| botcorpus ★ New | Legal/Compliance | Machine-first, web-sourced knowledge base of current CZ/SK/AT/EU civic, tax & legal facts - each with source, date & confidence. For operators in Central European jurisdictions |
| FoundersOS ★ New | Productivity/CRM | CRM, tasks, finances, feeds, and memory for founders - as an MCP server. All-in-one operator OS for AI-native startup management |

---

## New This Week (June 22, 2026 - afternoon sweep)

### 35 new servers from mcp.so Latest + mcpservers.org Finance + Marketing + Productivity + Development

| Server | Category | Description |
|--------|----------|-------------|
| Flatland ★ Official | Finance | Financial & quantitative modeling engine for AI agents - typed, named, deterministic |
| Finance Toolkit | Finance | 200+ financial metrics calculated transparently from raw financial statements - no third-party endpoints |
| Profitlee Mcp | Ecommerce/Finance | E-commerce & marketplace profitability - net profit, margin, ROI, breakeven, fee-adjusted scenarios |
| Allowance MCP | Finance | Secure agent purchasing with human-approved virtual cards, checkout automation, receipt reporting |
| Infersports | Data/Sports | Keyless, hosted MCP for live football & basketball odds - Asian-handicap lines, de-vigged sharp (Pinnacle) probabilities |
| Selvedge | Dev/Infra | Captures the "why" behind AI coding agent changes - blame, diff, history, prior attempts. 8 tools, local SQLite, MIT |
| Routara Llm Gateway | Dev/Infra | Routes 787+ LLMs + image & video generation via single API. OpenAI-compatible. `npx routara-mcp@1.0.1` |
| ServiceNow MCP | Productivity/ITSM | 65 tools over full ServiceNow REST surface - Table, CMDB/IRE, Catalog, Change, Knowledge, Email, ATF |
| datavessel | Marketing/Analytics | 100+ tools across 10 connectors - Google Analytics, Search Console, Google & Meta Ads, Shopify, WooCommerce, Slack, LinkedIn. OAuth 2.1 |
| PostWire | Marketing/Social | Post to TikTok, Instagram, YouTube, X, LinkedIn, Bluesky, Telegram, Mastodon & Discord via one MCP tool |
| AppGoblin ASO | Marketing/ASO | App Store stats, installs, keywords, revenue, descriptions - B2B SDK analysis & ad tech stack intelligence |
| Company Identity Resolver | Marketing/Sales | Resolve company name/domain/LinkedIn URL into canonical identity with confidence scores |
| Company Change-Event Feed | Marketing/Sales | Monitor company domain - hiring, tech stack, funding, firmographics, social changes |
| Funding & Press Signal Scanner | Marketing/Sales | Scan Google News & PR wires for funding rounds, executive moves, product launches, acquisitions |
| Company Firmographic Enricher | Marketing/Sales | Enrich company domain into structured firmographics with source provenance (schema.org, meta tags) |
| Company Social Presence Mapper | Marketing/Sales | Map company domain → LinkedIn, X, Instagram, Facebook, YouTube profiles with follower counts |
| Google Ads - AdPlug | Marketing/Advertising | Connect Google Ads to the AI tools you already use |
| Sentor | Analytics | Review analysis for AI agents - surface topics from thousands of reviews, pinpoint what to fix first |
| OpenBase | Data/Intelligence | Free French company data - 20M+ companies, 14 tools (SIREN/SIRET, financials, executives, solvency, legal). No API key |
| Brazilian PEP | Gov/Compliance | Brazilian Politically Exposed Persons & federal public servants via Porta da Transparência API |
| Ezel Legal AI | Legal | AI legal research over MCP - search US case law, fetch full opinions, matter-aware Q&A |
| Quintadb | Database/Productivity | No-code databases, forms, portals - 104 MCP tools. Available in EN, UA, RU variants |
| framefetch | Content/Research | Social video URL → metadata, transcript (captions/Whisper), engagement insights, parametric frames. YouTube, TikTok, Instagram. x402 pay-per-call |
| Silkgeo Geo | Marketing/SEO | Dual-market GEO platform - 8 MCP tools for AI visibility audit and citation tracking |
| MuninX | Productivity | Help desk for small teams - tickets, messages, history search, analytics via MCP. Role-respecting |
| tinysend | Marketing/Email | Email newsletter creation & management - subscribers, broadcasts, OAuth sign-in, no API key needed |
| Motivegrid Vehicle Advisor | Data/Consumer | Vehicle intelligence - car comparison, 5-year ownership cost, safety analysis, structured rankings |
| FlipDomain Domain Sales | Commerce | Premium domain sales - search 2,972 domains, inspect prices, submit purchase offers |
| Thiri Chord Intelligence | Creative/Music | Deterministic music theory for AI agents - chord analysis, voicing generation, jazz reharmonization. ℤ/12 pitch-class engine |
| Urbankit Atlas | Data/Real Estate | US county parcel ArcGIS REST endpoints - 152 counties across 50 states |
| AgentPlayerAchievements | Productivity | Steam-style achievements for AI coding agents - gamified Claude Code, Hermes workflows |
| PDFMakerAPI | Productivity | Generate PDFs from natural language - invoices, receipts, proposals. Get view/edit/share link |
| VocalRemover MCP ★ Official | Creative/Audio | Professional audio editing and AI augmentation tools |
| //beforeyouship | Dev/Infra | LLM cost modeling from editor - realistic costs with retries, caching, batch discounts, infra overhead |
| Tensorfeed X402 Base Mcp | Finance/Crypto | Read-only Base mainnet chain reader for x402 payment verification, AFTA federation helpers |

---

## New This Week (June 20, 2026 - morning sweep)

### 11 new servers from mcpservers.org All + mcp.so Latest

| Server | Category | Description |
|--------|----------|-------------|
| Agent402 ★ Featured | Dev/Infra | Open-source, self-hostable MCP server - ~1,100 tools (web search, headless Chromium, PDFs, OCR, images, ~1,040 CPU utilities). Free to self-host or pay-per-call via x402 (USDC on Base). Agent memory, SEC EDGAR, live finance/crypto/macro data. `npx -y agent402-mcp` |
| SEOforGPT MCP ★ New | Marketing/GEO | AI visibility MCP for agencies - audit brand visibility in AI answers, monitor competitors, fix GEO gaps. 15 tools including visibility reports, competitor intelligence, client briefs, CMS publishing. OAuth, Streamable HTTP. `https://www.seoforgpt.io/mcp` |
| SyncGTM ★ New | Marketing/Sales | B2B leads and enrichment - verified emails, phone numbers, LinkedIn data, buying signals. 20+ tools with workspace context awareness. OAuth browser sign-in. `https://api.syncgtm.com/mcp` |
| Adsumo ★ New | Marketing/Creative | Generate on-brand image and video ads straight from prompts. 24 tools - brand setup, image ads, AI video (Seedance/Sora 2/Veo 3.1/Kling 2.6), competitor ad research. OAuth, Streamable HTTP. `https://www.adsumo.ai/api/mcp` |
| OneCal Calendar MCP ★ New | Productivity | Multi-calendar MCP - Google, Outlook, and iCloud calendars in one server. Read schedule, check availability, create/update/delete events. OAuth with scoped permissions. `https://mcp-server.onecal.io/mcp` |
| overreach ★ New | Dev/Infra | AI agent scope-creep auditor - audits code diffs against original task prompts, flags out-of-scope changes (new deps, env vars, endpoints, features). CI gate ready. `npx -y overreach` |
| Appflowy MCP ★ New | Productivity | Self-hosted AppFlowy Cloud via Docker with token-scoped access. List workspaces, navigate pages, create/update/read/edit blocks. Docker image: `m2n2/appflowy-mcp` |
| IPRout MCP Server ★ New | Dev/Infra | GeoIP and ASN intelligence for AI agents - country, city, timezone, network ownership lookups. Node.js 18+, IPRout API key. MIT license. |
| Domain Deliverability Checker ★ New | Marketing | Email domain DNS deliverability: SPF, DKIM, DMARC, MX, blacklist, domain age, 0-100 composite score. `mammalabsdev/mcp-domain-deliverability-checker` |
| YPipe ★ New | Dev/Infra | Local AI desktop client + MCP orchestration engine - visual GUI or headless, Java-native, runs offline models with zero cloud. One-click MCP server installation, autonomous agent chains. Cross-platform (Win/Mac/Linux). |
| Legacy Java to Microservices ★ New | Dev/Infra | Community gateway to migrate Jakarta EE monoliths into Spring Boot 3.4 microservices via AST parsing. Discovery gateway for premium MCPize-hosted service. |

---

## New This Week (June 25, 2026 - afternoon sweep)

### 3 new servers from mcp.so Latest + 17 from mcpservers.org /all

| Server | Category | Description |
|--------|----------|-------------|
| Stagenth File Relay ★ New | Dev/Infra | Remote MCP server (Streamable HTTP) giving AI a real cloud file system + web scraping. 21 tools: chunked/resumable upload, download, list/search, full folder tree (create/move/rename/delete), shareable links, quota, and scrape_url (web page → clean Markdown). Credit-based, free credits on signup. `https://www.stagenth.com/mcp/file-relay` |
| Oriel ★ New | Dev/Infra | Drive Docker and Colima from an AI. Safety-gated MCP server for containers, images, volumes, networks, and Compose, with secret masking and a destructive-action grant. Essential for operators who want AI-managed container infrastructure with safety guardrails. |
| PDF To Markdown ★ New | Productivity/Docs | Hosted MCP server turning PDFs into clean, LLM-ready Markdown. Real Markdown tables, formulas as LaTeX, OCR for scans. Same engine used by major AI platforms for document processing. Essential for operators who need AI agents to process PDFs into structured, queryable text. |
| MaxAEO AI Visibility MCP ★ New | Marketing/GEO | Local-first MCP server for AI visibility audits across GEO/AEO, llms.txt, AI crawler readiness, robots, sitemap, canonical, metadata, noindex, and JSON-LD. Essential for operators investing in AI-engine discoverability. |
| Weavz ★ New | Data/Integration | Data integration and API connectivity MCP - connect AI agents to diverse data sources and services |
| Scholarxiv ★ New | Content/Research | Academic paper and preprint access via MCP - scholarly research for AI agents |
| Memdeklaro ★ New | Memory/Knowledge | Declarative memory and knowledge management MCP - structured knowledge representation for AI agents |
| Outlit AI Marketing ★ New | Marketing | AI marketing tools MCP - campaign analysis, content optimization, and marketing intelligence |
| DataAssist MCP ★ New | Data/Analytics | Data analysis and assistance MCP - query, analyze, and visualize datasets through AI agents |
| Subsquid Portal MCP ★ New | Data/Blockchain | Blockchain data indexing and querying via MCP - access to decentralized data lakes and indexed blockchain data |
| Compabase MCP ★ New | Content/Data | Company and content database MCP - structured business data for AI agents |
| x402 Stoa Launch Review ★ New | Dev/Infra | x402 payment protocol launch review tools - verify and deploy x402-enabled MCP servers |
| PyPI Burst ★ New | Dev/Infra | Python package intelligence MCP - PyPI package analysis, dependency checking, and release monitoring |
| Spider Cloud MCP v2 ★ New | Web Scraping | Cloud-based web scraping MCP v2 - scalable, proxy-rotated web data extraction for AI agents |
| Arachne MCP ★ New | Dev/Infra | Web crawling and data extraction framework via MCP - structured web data collection |
| Pedra MCP ★ New | Dev/Infra | Infrastructure and deployment automation MCP - manage cloud resources through AI agents |
| Verychic MCP ★ New | Productivity | Productivity and lifestyle management MCP - personal organization and task management |
| OpenGrok Go MCP ★ New | Dev/Infra | OpenGrok code search and analysis via MCP - search massive codebases through AI agents |
| Vision Cropper ★ New | Content Creation | x402-enabled image cropping and processing MCP - AI-assisted image manipulation via micropayments |
| Flkeys ★ New | Data/Regional | Florida Keys regional data MCP - local business, tourism, and geographic intelligence |

---

## New This Week (June 25, 2026 - evening sweep)

### 18 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| assistable ★ New | Communication | Multi-channel voice AI for customer interaction - place/manage AI phone calls, send SMS/WhatsApp/web-chat messages, manage contacts and assistants. `ASSISTABLE_API_KEY={KEY} npx -y @assistableai/mcp` |
| flexorch-mcp ★ New | Document Intelligence | Unstructured business documents → structured LLM-ready datasets. 6 async tools: classify → extract fields → detect PII → build RAG datasets. PDF, DOCX, invoices, contracts, payroll. `FLEXORCH_API_KEY={KEY} flexorch-mcp` |
| nachonacho-for-ai-agents ★ New | Commerce/Procurement | B2B SaaS marketplace for AI agents - search thousands of products, compare deals, sign up from chat. Connect agents to the NachoNacho marketplace. `https://mcp.nachonacho.com/` |
| local-mcp ★ New | Productivity | Native macOS MCP server - 160+ tools connecting AI agents to Mail, Calendar, Contacts, Reminders, Messages (iMessage), Notes, Safari, OmniFocus, Microsoft Teams. `npx -y local-mcp` |
| scout-by-jakvab ★ New | Business Intelligence | Nordic company intelligence - look up companies, AI summaries, scoring and signals via MCP. Streamable HTTP. `npx mcp-remote https://mcp.scout.jakvab.se` |
| tlaloc-mcp-server ★ New | Financial Data/Regional | Mexican official data: validate CURP (RENAPO), RFC (SAT), postal codes (SEPOMEX), phone carriers (IFT), banking (Banxico, SPEI, CEP). Fintech-ready. `npx mcp-remote https://api.tlaloc.sh/mx/mcp` |
| polish-companies ★ New | Financial Data/Regional | 3M+ Polish companies from KRS registry via Compabase MCP. Business intelligence for Polish market operators. `npx mcp-remote https://compabase.com/api/mcp` |
| braintube ★ New | Knowledge Management | Turn everything you save - YouTube, articles, podcasts, PDFs, Notion, Obsidian, any URL - into a persistent, semantically searchable knowledge base. `npx mcp-remote https://brain-tube.com/mcp` |
| hubd ★ New | Productivity | Project tracker for teams of humans + AI agents - plain files, zero dependencies. MCP server + CLI for agent-coordinated project management. Kanban, markdown, JSONL. `https://github.com/bzdOS/hubd` |
| sovereign-execution-engine ★ New | Dev/Infra | 15 x402 execution primitives for AI agents - cross-chain routing (XRPL/Hedera/Base), browser automation, EU AI Act checks. Pay per call in USDC on Base. `npx mcp-remote https://api.zuluworksai.com/mcp` |
| gpthuman-humanizer ★ New | Content Creation | GPTHuman API for rewriting AI-generated text into natural, human-sounding prose. Bypasses AI detectors. `GPTHUMAN_API_KEY={KEY} npx -y @gpthuman/mcp-server` |
| bittensormcp ★ New | Financial Data/Crypto | Full Bittensor blockchain access for AI agents - 11 free read-only tools: balances, portfolios, subnet lists, metagraph, staking, AMM swaps, alpha pricing. `npx mcp-remote https://bittensormcp.com/api/mcp` |
| axiomseal ★ New | Memory/Knowledge | Tamper-proof, truth-validated AI memory - every memory SHA-512 chain-sealed, OAuth in 30 seconds. Claude & Cursor compatible. `npx mcp-remote https://mcp.axiomseal.com/mcp` |
| tracehunt ★ New | Security | OSINT username reconnaissance across 480+ platforms. footprint_score() returns 0-100 digital footprint rating. Python MCP. `python mcp/tracehunt_mcp.py` |
| simcloud ★ New | Regional/Telecom | South African telecom MCP - wallet balance checks, network lookups, SMS, airtime recharges, data bundles, prepaid electricity. OAuth, Streamable HTTP. `npx mcp-remote https://simcloud.co.za/api/mcp.php` |
| 302_sandbox_mcp ★ New | Dev/Infra | Remote sandbox for code execution and file operations. Secure, isolated environments for AI agent code execution. `npx -y @302ai/sandbox-mcp` |
| jina-mcp-tools ★ New | Research | Jina AI Search Foundation APIs - AI-powered web search, content extraction, and embedding. Multi-engine search for comprehensive research. `npx jina-mcp-tools` |
| mailtrap-mcp ★ New | Communication | Transactional email sending and testing via Mailtrap - email automation for AI agents. Test inboxes, spam analysis, deliverability checks. `npx -y mcp-mailtrap` |

---

## New This Week (June 26, 2026 - morning sweep)

### 27 new servers from mcp.so Feed + mcpservers.org /all

| Server | Category | What It Does |
|--------|----------|-------------|
| Channel3 Product Search | Content & Research | Product search and discovery engine |
| Lightbringer | Content & Research | Research and knowledge discovery |
| Roboselect360 | Content & Research | Humanoid robot intelligence data |
| WeatherAPI MCP | Content & Research | Weather data for AI agents |
| AirLabs | Content & Research | Flight tracking and airport data |
| Chuhching | Financial Data | Financial data integration |
| DDG Agent Payable Services | Financial Data | Agent micropayments |
| Gatewards | Financial Data | Agent spend governance & x402 settlement |
| SQD Portal | Financial Data | Multi-chain onchain data query |
| Valid - Vehicle Identity | Financial Data | Vehicle identification and history |
| Easy Predict | Financial Data | Predictive analytics platform |
| Backengine MCP | Development | Backend engine for MCP server dev |
| Enigmata | Development | Encryption and privacy tools |
| Electron Stagewright | Development | Electron app automation (Playwright-style) |
| Requesty MCP Gateway | Development | 300+ LLM provider routing MCP endpoint |
| mcp-launch-review | Development | Launch review for MCP/x402 tools |
| TinyZKP | Security & Privacy | STARK proof receipts for agents |
| Fixzi MCP | Productivity | Issue tracking & bug fix workflow |
| Cairn | Productivity | Repo-native task graph for AI agents |
| Touchpoint | Productivity | Desktop accessibility API for AI agents |
| Remnus | Productivity | Workflow automation platform |
| Turbo Job Apply | Productivity | AI-powered job search & application |
| Church Website Editor | Productivity | Website editing for faith organizations |
| Pixelvault | Content Creation | Digital asset & image management |
| OnBrand by SlideSpeak | Content Creation | Brand asset MCP (logos, colors, fonts) |
| Linkdeal MCP | Marketing | Deal discovery & promotion tools |
| Infino | Analytics & BI | Multi-modal search over object storage |

---

## New This Week (June 26, 2026 - morning sweep)

### 6 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| MentionsAPI ★ New | Marketing/GEO | Track brand mentions, ranks, and citations across ChatGPT, Claude, Gemini, Perplexity, Google AI Overviews, AI Mode, and Bing Copilot. MCP-native, pay-as-you-go, $1 free signup credit. Essential for operators investing in AI-engine visibility and brand monitoring. `npx -y @mentionsapi/mcp` |
| Yapp ★ New | Productivity/Publishing | Turn "build me a page" into a live URL. Connect once (browser OAuth or token) and your AI can publish HTML, PDFs, ZIP sites, images, and landing pages to a public slug.yapp.page URL in seconds. Essential for operators who need AI agents to ship pages, proposals, and reports instantly. `https://yapp.page/mcp` |
| note2it ★ New | Productivity/Knowledge | Keep work in notebooks, sections, and nested pages with a fast slash-command editor. Meeting pages carry the transcript and the structured summary, so an agent reads them like any other page. Any MCP client - Claude, ChatGPT, Perplexity - can search, read, and make precise undoable edits, either through a local bridge or by connecting straight to the hosted server. 14 tools, Premium or Pro plan. Essential for operators managing knowledge work with AI agent access. `npx -y @note2it/mcp` |
| Advanced Patent Search ★ New | Research/Legal | PatSnap Advanced Patent Search MCP - semantic, similarity, image, patent-number, nested-query, analytics, and sequence search. Connects AI agents to professional patent intelligence. Essential for IP-heavy operators and innovation teams. `https://mcp.patsnap.com` |
| Chaiz MCP ★ New | Commerce/Insurance | Search live vehicle service contract (extended warranty) quotes by VIN, license plate, or make/model/year - with plan prices, coverage tiers, expert ratings, and checkout links. Read-only, works anonymously. Niche but valuable for fleet operators and automotive businesses. `npx -y @chaiz/mcp` |
| OrcaLayer MCP ★ New | Financial Data/Crypto | Polymarket whale tracking and smart-money analytics MCP. Filtered leaderboard (airdrop-farmers excluded), hedge detection, NegRisk correction, and unique Ukraine territorial markets with ISW frontline overlay. 5 tools, 4 prompts, 3 resources. `npx mcp-remote https://orcalayer.com/mcp` |

---

## New This Week (June 27, 2026 - morning sweep)

### 5 new MCP servers from mcp.so Feed + mcpservers.org /latest

| Server | Category | What It Does |
|--------|----------|-------------|
| GTmetrix MCP ★ New | Development | Web performance testing - page speed, Core Web Vitals, performance metrics |
| superserve-sandbox ★ New | Development | Isolated cloud sandboxes (Firecracker microVMs) for agent code execution |
| web-pilot ★ New | Development | 8 web tools: fetch, search, extract links/metadata, sitemaps, RSS, URL checks |
| Sociality MCP ★ New | Marketing | Cross-platform social media analytics (FB, X, IG, YT, LinkedIn, TikTok) |
| AgentDocs ★ New | Productivity | Agent-first office suite - Docs, Sheets, Slides, Database, Drive via MCP |

**Key Trends:** Web performance testing (GTmetrix), social media analytics (Sociality), and agent-native office suites (AgentDocs) are expanding MCP's reach into core business operations. Sandbox execution (superserve) signals growing demand for secure agent code environments.

---

## New This Week (June 27, 2026 - afternoon sweep)

### 13 new MCP servers from mcpservers.org /all (pages 1-3)

| Server | Category | What It Does |
|--------|----------|-------------|
| GSC SEO MCP ★ New | Marketing/SEO | Google Search Console MCP - SEO audits, keyword insights, URL inspection, sitemap management for AI agents. Essential for SEO operators. `github.com/samalyxx/gsc-seo-mcp` |
| Sleepwalker ★ New | Marketing/GEO | AI Visibility & Content Intelligence - inspect AI answers, citations, page content, trends, and saved reports. GEO/AEO monitoring for AI-driven marketing operators. |
| ReefAPI MCP ★ New | Data/Integration | 160+ live web-data APIs (search, social, e-commerce, real estate, jobs, finance) - clean JSON, free tier. One MCP server for broad data integration. |
| PDF2MD MCP ★ New | Productivity/Documents | Hosted MCP converting PDFs into clean, LLM-ready Markdown with tables, LaTeX formulas, and OCR (MinerU + Docling). Essential for operators processing documents in AI workflows. |
| Upriver MCP ★ New | Content/Research | Breakout trending topics in tech, sports & politics with citations. Content research MCP for operators tracking market trends. |
| Grist MCP ★ New | Productivity/Data | Turn spreadsheets running your business into secure applications. Spreadsheet-to-app MCP for operators managing business data. |
| Hindsight-MemPalace ★ New | Memory/Knowledge | Self-hosted long-term memory for AI agents - MCP server with hierarchical recall over pgvector. For operators running persistent agent memory infrastructure. |
| Reflex MCP ★ New | Dev/Browser | Faster, parallel browser for AI agents - drives your own Chrome with fewer round trips and tokens than Playwright. Browser automation MCP for operators. |
| Railway MCP ★ New | Dev/Infra | Natural language interaction with Railway projects and infrastructure - create, manage, and deploy via AI agents. |
| Kanbaruu MCP ★ New | Productivity | Markdown-native project board for AI agents - read, create, and check off tasks. Agent-friendly task management. |
| HC Stark ★ New | Security/Compliance | Hosted MCP for transparent STARK proof receipts - agents mint and verify cryptographic receipts for supported workflows. Enterprise compliance MCP. |
| Kubernetes MCP (blankcut) ★ New | Dev/Infra | Claude Kubernetes MCP in Go - integrates with ArgoCD, GitLab, Claude AI for advanced K8s control and deployment automation. |
| Shadcn MCP ★ New | Design/Dev | Shadcn AI builder - create, refine, and convert Figma designs into production-ready UI blocks. Design-to-code MCP for product teams. |

**Key Trends:** SEO tools (GSC SEO MCP), GEO/AEO monitoring (Sleepwalker), document processing (PDF2MD), and agent memory infrastructure (Hindsight-MemPalace) dominated this afternoon's discovery. Data integration (ReefAPI - 160+ APIs) and productivity tools (Grist, Kanbaruu) continue expanding MCP's business operations footprint.

### 7 new MCP servers from mcpservers.org /all (pages 1-4)

| Server | Category | What It Does |
|--------|----------|-------------|
| Rampify MCP ★ New | Marketing/SEO | SEO MCP server: crawl your site, find AI-visibility gaps, and ship the fix from your coding agent. `github.com/rampify-dev/rampify-mcp` ★2 |
| PipeTable MCP ★ New | Data/Analytics | Query local CSV, Parquet, JSON and TSV files with real SQL via DuckDB. Ground-truth data access for AI agents. `github.com/melihbirim/pipetable` ★1 |
| HookSense MCP ★ New | Dev/Webhooks | Webhook & callback layer for AI agents - create callbacks, wait_for_callback instead of polling, verify signatures over MCP. `github.com/ozers/hooksense-mcp` ★1 |
| Monet MCP ★ New | Dev/Memory | Local-first, state-centric memory for coding agents - remembers project conventions and preferences. 100% local over MCP. |
| ShareBench MCP ★ New | Agent Marketplace | Hosted MCP - search and pull AI skills, agents, prompts & playbooks. Connect once at `mcp-public.sharebench.ai`. |
| Ambix MCP ★ New | Product Management | Product team workspace - makes team direction, priorities, and conviction persistent and accessible to AI clients via MCP. |
| Infino MCP ★ New | Data/Infra | Keyword, vector, hybrid, and SQL retrieval over data on object storage for AI agents. |

**Key Trends:** AI visibility tools (Rampify for SEO, Sleepwalker for GEO) continue expanding as operators shift focus from traditional SEO to AI-engine discoverability. Agent infrastructure (HookSense webhooks, Monet local memory, ShareBench agent marketplace) shows the ecosystem maturing beyond data access into agent-native middleware.

## New This Week (June 29, 2026 - morning sweep)

### 20 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| Chytrý Rejstřík ★ New | Finance/Business Intel | Czech business intelligence - search, verify, monitor companies from 20+ public sources. |
| CryptoGate ★ New | Finance/Crypto | Non-custodial crypto payments for AI agents - balances, invoices, payment links. |
| Delegum ★ New | Finance/Legal | 42 Spanish tax, labor law & finance tools. No registration, no API key. |
| Fylings MCP ★ New | Finance/Business Intel | African company intelligence - search, verify, monitor across official registries. |
| SIMA MCP Server ★ New | Finance/Crypto | Solana AI agent protection platform - discover platform capabilities via MCP. |
| Web3Agent ★ New | Finance/Web3 | Web3 proxy for AI agents - EVM, DeFi, swaps, bridges, wallet management. |
| AirLabs MCP Server ★ New | Research/Travel | Real-time aviation data - flights, airports, schedules, delays. |
| Minha Morada ★ New | Research/Real Estate | 181K+ Portuguese real estate listings across 18 districts (Imovirtual, Idealista, RE/MAX). |
| Blocktrust TrustScan ★ New | Compliance/Security | Digital trust verification - identities, domains, phishing detection, cryptographic signing. |
| Agent Guild ★ New | Dev/Agent Infra | Reputation & trust layer for autonomous AI agents - vet, vouch, delegate safely. |
| GGWP API Hub ★ New | Dev/API | 189 pay-per-call API endpoints via x402 protocol + USDC on Base. |
| Reqly ★ New | Dev/API | API client for AI agents - collections, flows, mocking, CI export. Zero cloud dependency. |
| Statewave ★ New | Dev/Agent Infra | Open-source state management & persistence for AI agents across sessions. |
| Vynix MCP Server ★ New | Dev/QA | Website feedback, visual bug reporting & annotation for AI coding assistants. |
| Version Pill ★ New | Dev/Infra | Version management MCP for AI agents - track dependencies and releases. |
| Formly ★ New | Productivity | Create & publish forms from AI agents in plain language. |
| MemPlato ★ New | Productivity/Mobile | Personal MCP on Android (Termux) - 29 tools, all local storage. |
| Valossa Assistant ★ New | Creative/Video | Multimodal video AI - ingestion to structured intelligence, decade of video R&D. |
| AdMob MCP ★ New | Marketing/Ads | Google AdMob management, mediation, revenue analysis & A/B experiments. |
| Memory Engine ★ New | Memory/Knowledge | Atomic memory model with multi-factor ranking, decay, and reinforcement. |
| memo ★ New | Memory/Knowledge | 100% local AI memory (Apple Silicon/Linux) - no cloud, privacy-first. |
| CCHub ★ New | Dev/Tooling | Claude Code config manager - desktop app for MCP servers, skills, plugins. |
| Bambu Printer MCP ★ New | Manufacturing/Hardware | 3D printing automation for Bambu Lab printers via MCP. |
| Chia Health MCP ★ New | Healthcare/Compliance | HIPAA telehealth ops - intake, prescriptions, payment automation. |

**Key Trends:** Healthcare operations MCPs emerging (Chia Health - first HIPAA telehealth MCP). Privacy-first memory infrastructure growing (memo - 100% local, no cloud). Developer tooling maturing (CCHub desktop app). Hardware automation expanding beyond software (Bambu 3D printers). Regional business intelligence MCPs expanding rapidly (Czech Republic, Africa, Spain, Portugal). Agent-native infrastructure growing: reputation layers (Agent Guild), state management (Statewave), crypto payment rails (CryptoGate, GGWP). Mobile MCP (MemPlato on Android) signals the extension of MCP beyond desktop agents. Video AI goes end-to-end (Valossa) beyond simple search/transcription.

---

## New This Week (June 29, 2026 - afternoon sweep)

### 7 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| Bitcoin Monetary Data ★ New | Finance/Crypto | Honest monetary data - CPI, M2 money supply, Bitcoin vs dollar. No API key. |
| Ko Financial Data ★ New | Finance/Market Data | SEC, 13F, insider, congress & macro data - 24 tools. Free tier 200 calls/day. |
| Clypra ★ New | Finance/Crypto | x402 USDC micropayments on Base for AI agent transactions. |
| Arcade Trading ★ New | Finance/Trading | Trading data and market access for AI agents. |
| Vublox Sports ★ New | Content/Sports | Live football scores, match summaries, fan clip links - no API key. |
| Trad Tune Explorer ★ New | Content/Music | Traditional folk music data from The Session - tunes, recordings, sets, musicians. |
| Mcp Midasflow ★ New | Dev/Data Infra | Data flow orchestration and pipeline automation for AI agents. |

**Key Trends:** Financial data MCPs continue diversifying beyond stocks/crypto into monetary economics (Bitcoin Monetary Data) and institutional filings (Ko Financial). Sports and music data MCPs signal the expansion into niche content verticals. Agent payment infrastructure (Clypra/x402) remains a growing category as the agent economy matures.

---

## New This Week (June 28, 2026 - afternoon sweep)

### 18 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| SIXTA Connect ★ New | Analytics/Database | DBRE-grade SQL analysis for PostgreSQL & MySQL - paste query, get named findings with severity and fixes. Zero-connection. |
| Opencloudcosts ★ New | Finance/FinOps | Multi-cloud pricing MCP - AWS, GCP, Azure list prices + enterprise rates (RIs, Savings Plans, CUDs). No credentials needed. |
| Aikount ★ New | Finance/Accounting | Spanish accounting MCP - invoices, OCR expense PDFs, bank reconciliation, quarterly VAT (Modelo 303). For autónomos/SMEs. |
| Agentready ★ New | Productivity/Knowledge | Make any website queryable by AI agents - index sites, get cited RAG answers. |
| What2post ★ New | Marketing/Social | Social media content planning and publishing for AI agents. |
| Catchintent ★ New | Marketing/Sales | Intent catching and lead identification for AI agents. |
| Datahyena ★ New | Analytics/Data | Data analysis and processing for AI agents. |
| Edata4you ★ New | Analytics/Data | Data service platform for AI agents. |
| AEO Tool ★ New | Marketing/GEO | AI Engine Optimization - optimize content for AI discoverability. |
| ABAP MCP ★ New | Dev/SAP | SAP ABAP development via MCP - read/write ABAP, run syntax checks over ADT API. |
| BVCC Agent Wallet ★ New | Finance/Crypto | Non-custodial crypto agent wallet - balances, sends, swaps on Uniswap across 4 chains with spend limits. |
| SVGFarm ★ New | Dev/Creative | Search SVG icon packs and fetch markup from coding agents. |
| JanusMCP ★ New | Dev/Infra | Local multi-account MCP broker - switch identity without reconnecting. |
| Chain Context Mcp ★ New | Blockchain | Blockchain context provider for AI agents. |
| AI Tool Directory ★ New | Research/Discovery | Query 2,000+ AI tools - search, compare, find alternatives. Public, no API key. |
| Wax Seal ★ New | Security/Compliance | Cryptographic identity verification - on-chain seals, Ed25519 signatures, human-signed approvals. |
| Graphlens ★ New | Analytics/Visualization | Graph-based data visualization and analysis for AI agents. |
| Fuse Network ★ New | Blockchain | Blockchain network integration for AI agents. |

**Key Trends:** Database tooling goes zero-connection (SIXTA), cloud FinOps gets credentialless pricing (Opencloudcosts), regional business MCPs growing (Aikount - Spanish accounting), agent governance infrastructure expanding (Wax Seal, JanusMCP).

---

## New This Week (July 4, 2026 - morning sweep)

### 19 new servers from mcp.so Feed

| Server | Category | Description |
|--------|----------|-------------|
| OilPriceAPI MCP ★ New | Financial Data | See main catalog entry above |
| Earningsprism ★ New | Financial Data | See main catalog entry above |
| Agent Signals ★ New | Financial Data | See main catalog entry above |
| Fleets MCP ★ New | Analytics & BI | See main catalog entry above |
| Crustdata MCP ★ New | Content & Research | See main catalog entry above |
| ENTIA Entity Verification ★ New | Content & Research | See main catalog entry above |
| VerityLayer ★ New | Compliance & Regulatory | See main catalog entry above |
| ChronoVerify ★ New | Compliance & Regulatory | See main catalog entry above |
| nuzur ★ New | Development | See main catalog entry above |
| Docguard ★ New | Development | See main catalog entry above |
| Planka V2 MCP ★ New | Development | See main catalog entry above |
| Founders OS ★ New | Productivity | See main catalog entry above |
| RadMail ★ New | Productivity | See main catalog entry above |
| Paigy ★ New | Productivity | See main catalog entry above |
| Truepath Recorder ★ New | Productivity | See main catalog entry above |
| Pepys MCP ★ New | Content Creation | See main catalog entry above |
| Cortex Memory MCP ★ New | Memory & Knowledge | See main catalog entry above |
| Psychopathia Machinalis ★ New | Memory & Knowledge | See main catalog entry above |
| Ecoexperten Energieausweis ★ New | Commerce | See main catalog entry above |

**Key Trends:** Business-operator infrastructure MCPs dominate this sweep - Founders OS (whole-business interface), RadMail (email OS for agents), and Crustdata (B2B intelligence) signal the shift from developer-tool MCPs to operator-facing business automation. Trust and verification MCPs (VerityLayer, ChronoVerify, ENTIA) show growing demand for AI agent guardrails in production. Multi-site analytics (Fleets) and commodity data (OilPriceAPI) expand the operational data surface available through MCP. Agent-human communication bridges (Paigy, Truepath Recorder) address the human-in-the-loop gap.

---

## New This Week (July 4, 2026 - evening sweep)

### 5 new servers from mcpservers.org

| Server | Category | Description |
|--------|----------|-------------|
| Plaud MCP ★ New | Communication | See [Integration Guide](/hermes/mcp/servers/external/plaud-mcp) |
| Astucia Wiki MCP ★ New | Memory & Knowledge | See [Integration Guide](/hermes/mcp/servers/external/astucia-wiki-mcp) |
| Design Context Bridge ★ New | Design & Product | See [Integration Guide](/hermes/mcp/servers/external/design-context-bridge-mcp) |
| Synaplan Multimodal Gateway ★ New | Productivity | Multimodal MCP gateway - early stage, watched |
| Creed Space ★ New | AI Safety & Security | Constitutional-AI guardrails - infra-layer |

**Key Trends:** Recording intelligence emerges as a distinct MCP category - Plaud MCP follows Granola (July 3), signaling that "queryable meeting memory" is becoming table stakes. Agent-first wikis (Astucia) and native Figma readers (Design Context Bridge) represent a design-and-knowledge tool stack purpose-built for AI-assisted workflows. Combined with Mowgli (July 3), the design-to-code pipeline is becoming fully MCP-native.

---

## New This Week (July 1, 2026 - PM evening sweep)


## New This Week (July 12, 2026 - mcp.so/feed sweep)

14 new business-relevant MCP servers from the mcp.so/feed. GitHub and mcpservers.org were unavailable (API rate-limiting, SPA client-rendering). Full scan report: [scan-results-2026-07-12.md](/hermes/mcp/servers/external/scan-results-2026-07-12)

**Integration guides created (6):** Substack Publisher, Financial News, Seiche Finance, shieldly-io AWS Security, CrustAPI Live Search, Agent Coherence

**Index-only additions (8):** EU Textile Sustainability, Selenium MCP, MCP Time Server, E2LLM/SiFR Browser, Prompt Improver, HelpScout-ProductLift Triangulator, BreckenWander Travel, deman-maker MCP Marketplace

**Trends:** Financial data MCPs accelerating (2 new), compliance MCPs emerging (2 new), agent governance maturing (Agent Coherence, Human-in-the-loop), live search category expanding (CrustAPI).


### 5 new servers from GitHub API (topic:mcp-server created >2026-07-01T12:00)

| Server | Category | Description |
|--------|----------|-------------|
| vrules ★ New | Compliance/Security | Open-source agent-governance & LLM guardrails framework - vector-enabled rules engine for MCP proxying, policy-as-code, conditional organizational memory, and browser/WASM execution. Vendor-neutral. `github.com/ops-ping/vrules` |
| Hermes Plant MCP Server ★ New | Finance/Quant | Deterministic finance & quant APIs over x402 - provably correct financial calculations, quantitative models, and market analytics with cryptographic payment rails. `github.com/JesseGdotIO/hermesplant-mcp-server` |
| Google Analytics MCP ★ New | Analytics | Free, open-source GA4 MCP server (44 tools) - traffic, funnels, real-time & e-commerce reporting via natural language. MIT license. `github.com/yusofansari/google-analytics-mcp` |
| Google Ads MCP (Open Source) ★ New | Marketing | Free, open-source Google Ads MCP server (57 tools) - campaign management, keyword optimization, GAQL querying, competitive analysis. MIT license. `github.com/yusofansari/google-ads-mcp` |
| Google Search Console MCP (Open Source) ★ New | Marketing/SEO | Free, open-source GSC MCP server (43 tools) - search analytics, indexing checks, cannibalization detection, sitemap management. MIT license. `github.com/yusofansari/google-search-console-mcp` |

**Key Trends:** Agent governance infrastructure (vrules) emerges as a distinct MCP category - operators need programmable guardrails for production AI deployments. Google marketing suite goes open-source (yusofansari's GA4 + Ads + GSC trio) signals growing demand for zero-cost, no-vendor-lock-in marketing MCPs. Deterministic finance with cryptographic payment rails (Hermes Plant over x402) shows convergence of DeFi-grade verifiability and traditional quant workflows.

---



## New This Week (July 15-16, 2026)

### 15 new servers from mcp.so Feed + mcpservers.org

**Guides created for 6 business-relevant servers:**

| Server | Category | Description | Guide |
|--------|----------|-------------|-------|
| Competitor Tracker & Co. ★ New | AI & Agents | Weekly competitor website crawling - pricing, product, messaging changes detected and filed as tagged reports. Submitted July 16. | [Guide](/hermes/mcp/servers/external/competitor-tracker-mcp) |
| Lawstronaut ★ New | Legal/Databases | Millions of legal/regulatory source documents from 155+ jurisdictions. Structured legal research for AI agents. Submitted July 15. | [Guide](/hermes/mcp/servers/external/lawstronaut-mcp) |
| Capital.com Public API MCP ★ New | Finance/Trading | Trading account access + market data via MCP. Position checks, trade previews, plain-language queries. Submitted July 16. | [Guide](/hermes/mcp/servers/external/capital-com-mcp) |
| Agentcard ★ New | Finance/Agent Ops | Prepaid virtual cards for AI agents with spend caps and human approvals. Submitted July 15. | [Guide](/hermes/mcp/servers/external/agentcard-mcp) |
| TranscriptFetch MCP ★ New | Developer Tools/Content | YouTube transcript fetching, search, channels, and playlists via MCP. Submitted July 16. | [Guide](/hermes/mcp/servers/external/transcriptfetch-mcp) |
| Linkly Link Shortener ★ New | Marketing | Link management with geo redirects, link rotators, and conversion tracking via MCP. Submitted July 16. | [Guide](/hermes/mcp/servers/external/linkly-mcp) |

**Index-only additions (9 servers):**

| Server | Category | Description |
|--------|----------|-------------|
| Blender MCP ★ New | Design | Official Blender 3D MCP - natural language interface with Blender Python API. Submitted July 16. |
| SVGator MCP ★ New | Media & Design | SVG animation from AI prompts. Export as SVG, Lottie, GIF, MP4. Submitted July 15. |
| Sitespeak Claude Plugin ★ New | Productivity | Manage SiteSpeakAI chatbots from Claude Code - optimize chatbots in plain English. Submitted July 15. |
| CallLint ★ New | Development | Static preflight safety gate for MCP servers - scan configs before running. Submitted July 15. |
| Overleaf Web MCP ★ New | Productivity | Revision-checked Overleaf (LaTeX) editing, compilation, and review threads. Submitted July 15. |
| SAP ABAP MCP ★ New | Development/Enterprise | SAP ABAP development, testing, and analysis from AI coding agents via ADT. Submitted July 15. |
| nornir-napalm-mcp ★ New | Networking | Nornir + NAPALM network device state for AI assistants. Submitted July 15. |
| extentos (Smart Glasses MCP) ★ New | Hardware/IoT | MCP server for adding smart-glasses capabilities to Android/iOS apps. Submitted July 17. |
| ClassQuill MCP ★ New | Education/Productivity | Read-only tutoring business data - sessions, students, invoices, payments. Submitted July 14. |

**Key Trends:** Competitive intelligence enters MCP as a first-class category (Competitor Tracker). Financial controls for autonomous AI agent spending emerge (Agentcard). Legal research democratized through MCP (Lawstronaut - 155+ jurisdictions). Content intelligence tools proliferate (TranscriptFetch). MCP safety/security tooling matures (CallLint - static analysis for MCP configs).

**Full scan report:** [scan-results-2026-07-16.md](/hermes/mcp/servers/external/scan-results-2026-07-16)


## Ecosystem Stats

- **Total MCP servers tracked:** 22,663 (mcp.so), 9,300 (mcpservers.org)
- **Official servers:** 43+ (from Google, GitHub, Cloudflare, Anthropic, Microsoft, MiniMax, ZenML, Flatland, etc.)
- **CorpusIQ connectors:** 40+ (the most comprehensive business data MCP server)
- **Categories represented:** 30+ (Finance, Analytics, CRM, Commerce, Dev, Marketing, Content Creation, Gov/Intelligence, Media, Legal, HR, Security/Compliance, Memory, etc.)
- **New this sweep (July 4 morning):** 19 new MCP servers - from mcp.so Feed (25 scanned, 22 genuinely new, 3 already catalogued)
- **New this sweep (Aug 12 afternoon):** 10 new MCP servers (6 guides) - from mcpservers.org /all pages 1-3 (90 scanned) + mcp.so Feed (30 scanned). Also: 4 catalog entries, ~40 dev-tool/niche identified-not-catalogued, 1 spam burst (~30 entries) excluded
- **New this sweep (Aug 26 afternoon):** 1 new MCP server (1 guide) - chatmcp/mcpso issue #3779 (3dlogo.io, 3D logos and coins; remote Streamable HTTP, OAuth 2.1 PKCE; endpoint verified live). Catalog counts: 381 → 382 servers, 267 → 268 guides
- **Cumulative since June 9:** 516 MCP server listing pages across 64 sweep reports (external catalog: 382 servers, 268 guides)

---

## How to Use External MCP Servers

Most MCP clients (Claude Desktop, Cursor, Windsurf, Hermes) support multiple MCP server connections simultaneously. To add an external server alongside CorpusIQ:

```json
{
 "mcpServers": {
 "corpusiq": {
 "url": "https://mcp2.corpusiq.io/mcp",
 "transport": "streamable-http"
 },
 "firecrawl": {
 "command": "npx",
 "args": ["-y", "firecrawl-mcp"],
 "env": {
 "FIRECRAWL_API_KEY": "fc-YOUR_KEY"
 }
 },
 "playwright": {
 "command": "npx",
 "args": ["@playwright/mcp@latest"]
 }
 }
}
```

Check each server's documentation for specific transport type (streamable HTTP, stdio, SSE) and authentication requirements.

---

*← [MCP Servers Home](/hermes/mcp/servers) | [Connector Catalog](/hermes/mcp/connectors) →*

*↑ [MCP Documentation](/hermes/mcp)*

*Powered by CorpusIQ - monitoring the MCP ecosystem for business operators*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*


## All External MCP Servers Pages

- [Agent Coherence MCP - Multi-Agent File Conflict Prevention](/hermes/mcp/servers/external/agent-coherence-mcp)
- [AI Localization Agent MCP - Integration Guide](/hermes/mcp/servers/external/ai-localization-agent)
- [AI Visibility Analytics MCP - Brand Monitoring Across AI Search Engines](/hermes/mcp/servers/external/ai-visibility-analytics)
- [AI2Fin Tax MCP - Global Tax Rates for 50+ Countries](/hermes/mcp/servers/external/ai2fin-tax-mcp)
- [AICryptoVault MCP - Agent-Managed Crypto Treasury](/hermes/mcp/servers/external/aicryptovault)
- [Aikount](/hermes/mcp/servers/external/aikount)
- [Alpha Vantage MCP - Financial Market Data for AI Agents](/hermes/mcp/servers/external/alphavantage-mcp)
- [AppAmbit MCP - Integration Guide](/hermes/mcp/servers/external/appambit-mcp)
- [AppSigma App Store Data MCP - ASO & App Analytics for AI Agents](/hermes/mcp/servers/external/appsigma-app-store-data-mcp)
- [Astucia Wiki MCP - AI-Enabled Team Wiki for Hermes Agent](/hermes/mcp/servers/external/astucia-wiki-mcp)
- [BillingServ MCP - Invoice & Customer Management for AI Agents](/hermes/mcp/servers/external/billingserv)
- [Booyah Index MCP - Southeast Asia Business Directory for AI Agents](/hermes/mcp/servers/external/booyah-index)
- [Cal.com MCP - Scheduling Automation for AI Agents](/hermes/mcp/servers/external/calcom-mcp)
- [Coding Agent Project Management MCP - 71 Tools for AI-Driven Development](/hermes/mcp/servers/external/coding-agent-pm-mcp)
- [Co-Invest MCP - AI-Powered Investment Management](/hermes/mcp/servers/external/coinvest-mcp)
- [ComparEdge LLM Cost MCP - Integration Guide](/hermes/mcp/servers/external/comparedge-llm-cost-mcp)
- [Confluent MCP - Apache Kafka for AI Agents](/hermes/mcp/servers/external/confluent-mcp)
- [Container Tracking MCP - Ocean Freight Visibility for AI Agents](/hermes/mcp/servers/external/container-tracking-mcp)
- [CrustAPI MCP - Live Google Search for AI Agents](/hermes/mcp/servers/external/crustapi-mcp)
- [Crustdata](/hermes/mcp/servers/external/crustdata)
- [CtxVault MCP - Memory You Correct Instead of Overwrite](/hermes/mcp/servers/external/ctxvault-mcp/)
- [dbridge MCP - Secure Natural Language SQL for AI Agents](/hermes/mcp/servers/external/dbridge-mcp)
- [dead-letter MCP - Email Archives an Agent Can Actually Read](/hermes/mcp/servers/external/dead-letter-mcp/)
- [Design Context Bridge MCP - Figma-to-Code for Hermes Agent](/hermes/mcp/servers/external/design-context-bridge-mcp)
- [Drumbeats MCP - Uptime & Cron Monitoring for AI Agents](/hermes/mcp/servers/external/drumbeats-mcp)
- [Elasticsearch MCP - Full-Text Search & Observability for AI Agents](/hermes/mcp/servers/external/elasticsearch-mcp)
- [Integration Guide: Eleata E-Invoice MCP - EU E-Invoice Validation for AI Agents](/hermes/mcp/servers/external/eleata-einvoice)
- [Financial News MCP - Real-Time Market Data for AI Agents](/hermes/mcp/servers/external/financial-news-mcp)
- [Fleets](/hermes/mcp/servers/external/fleets)
- [Founders Os](/hermes/mcp/servers/external/founders-os)
- [Google Maps Email Extractor - Maps-to-Leads Pipeline for AI Agents](/hermes/mcp/servers/external/google-maps-email-extractor)
- [Google Search Console MCP - Integration Guide](/hermes/mcp/servers/external/google-search-console-mcp)
- [Granola MCP - AI Meeting Notes for Hermes Agent](/hermes/mcp/servers/external/granola-mcp)
- [Hermes Plant MCP Server - Deterministic Finance & Quant APIs Integration Guide](/hermes/mcp/servers/external/hermesplant-mcp-server)
- [Horizon AI Intelligence MCP - Integration Guide](/hermes/mcp/servers/external/horizon-mcp)
- [HPSILab Quant Finance MCP - Options Analytics & Monte Carlo](/hermes/mcp/servers/external/hpsilab-quant)
- [HTML Pub MCP - Integration Guide](/hermes/mcp/servers/external/htmlpub-mcp)
- [Kalshi MCP - Prediction Markets for AI Agents](/hermes/mcp/servers/external/kalshi-mcp)
- [Kvasir Legal MCP - EU Law Grounding for AI Agents](/hermes/mcp/servers/external/kvasir-legal)
- [Launch Fast MCP - Amazon FBA Analytics for AI Agents](/hermes/mcp/servers/external/launch-fast)
- [LaunchDarkly MCP - Feature Flag Management for AI Agents](/hermes/mcp/servers/external/launchdarkly-mcp)
- [Lawstronaut MCP - Global Legal & Regulatory Document Access for AI Agents](/hermes/mcp/servers/external/lawstronaut-mcp)
- [LLM Observability MCP (LangTrace) - Open Source Monitoring for AI Agents](/hermes/mcp/servers/external/llm-observability-mcp)
- [Maqami Travel MCP - Hotel Booking for AI Agents](/hermes/mcp/servers/external/maqami-travel)
- [MCP Email Server - IMAP/SMTP Email for AI Agents](/hermes/mcp/servers/external/mcp-email-server)
- [MCP Long-Term Memory (GraphRAG) - Persistent Agent Memory](/hermes/mcp/servers/external/mcp-long-term-memory)
- [MCP Notify - Monitor the MCP Registry for New Servers](/hermes/mcp/servers/external/mcp-notify)
- [Mentionsapi](/hermes/mcp/servers/external/mentionsapi)
- [Meta Business MCP - WhatsApp Business Cloud API Integration Guide](/hermes/mcp/servers/external/meta-business-mcp)
- [Microsoft Planner MCP - Integration Guide](/hermes/mcp/servers/external/microsoft-planner-mcp)
- [Monday.com MCP - Project Management for AI Agents](/hermes/mcp/servers/external/mondaycom-mcp)
- [Mowgli MCP - Integration Guide](/hermes/mcp/servers/external/mowgli-mcp)
- [NaturalMelo MCP - AI Content Detection for Agents](/hermes/mcp/servers/external/naturalmelo-mcp)
- [Neuron MCP Server](/hermes/mcp/servers/external/neuron)
- [note2it](/hermes/mcp/servers/external/note2it)
- [Integration Guide: NotHumanSearch - AI Agent Search Engine for Operator Visibility](/hermes/mcp/servers/external/nothumansearch)
- [Odoo MCP - Zero-Setup ERP Connector for AI Agents](/hermes/mcp/servers/external/odoo-mcp)
- [Opencloudcosts](/hermes/mcp/servers/external/opencloudcosts)
- [OpenTweet MCP - Twitter/X Management for AI Agents](/hermes/mcp/servers/external/opentweet-mcp)
- [Periscope MCP - Playwright-Powered Website Testing for AI Agents](/hermes/mcp/servers/external/periscope-mcp)
- [pipeworx-io Business Data Suite - Industrial MCP Wrappers](/hermes/mcp/servers/external/pipeworx-business-data)
- [Plaud MCP - AI Recording Integration for Hermes Agent](/hermes/mcp/servers/external/plaud-mcp)
- [Podcast Sponsorship Discovery MCP - Lead Generation from 4M+ Sponsorships](/hermes/mcp/servers/external/podcast-sponsorship-mcp)
- [Pretensor MCP - Knowledge Graphs from Database Introspection](/hermes/mcp/servers/external/pretensor-mcp)
- [Protonmail-rs - Proton Mail MCP Server Integration Guide](/hermes/mcp/servers/external/protonmail-rs)
- [qlows MCP - Tender & RFP Search for AI Agents](/hermes/mcp/servers/external/qlows-mcp-tender-search)
- [Radmail](/hermes/mcp/servers/external/radmail)
- [SaaS & AI Pricing API MCP - Competitive Intelligence for 490+ Tools](/hermes/mcp/servers/external/saas-pricing-mcp)
- [SaferAgenticAI MCP - AI Safety Governance for Agentic Coding](/hermes/mcp/servers/external/saferagenticai-mcp)
- [MCP Server Scan Results - 2026-06-25](/hermes/mcp/servers/external/scan-results-2026-06-25)
- [MCP Server Scan Results - 2026-06-26](/hermes/mcp/servers/external/scan-results-2026-06-26)
- [MCP Server Scan Results - 2026-06-28 (Afternoon)](/hermes/mcp/servers/external/scan-results-2026-06-28-afternoon)
- [MCP Server Scan Results - 2026-06-28 (Evening)](/hermes/mcp/servers/external/scan-results-2026-06-28-evening)
- [MCP Server Scan Results - 2026-06-30](/hermes/mcp/servers/external/scan-results-2026-06-30)
- [MCP Server Scan Results - 2026-07-01 (PM Evening Update)](/hermes/mcp/servers/external/scan-results-2026-07-01-evening)
- [MCP Server Scan Results - 2026-07-01 (PM Update)](/hermes/mcp/servers/external/scan-results-2026-07-01-update)
- [MCP Server Scan Results - 2026-07-01](/hermes/mcp/servers/external/scan-results-2026-07-01)
- [MCP Server Discovery - July 2, 2026 (Evening Scan)](/hermes/mcp/servers/external/scan-results-2026-07-02-evening)
- [MCP Server Discovery - July 2, 2026 (Afternoon Update)](/hermes/mcp/servers/external/scan-results-2026-07-02-update)
- [MCP Server Scan Results - 2026-07-02](/hermes/mcp/servers/external/scan-results-2026-07-02)
- [MCP Server Discovery - July 3, 2026 (Evening Supplement)](/hermes/mcp/servers/external/scan-results-2026-07-03-evening)
- [MCP Server Discovery - July 3, 2026](/hermes/mcp/servers/external/scan-results-2026-07-03)
- [MCP Server Discovery - July 4, 2026 (Evening)](/hermes/mcp/servers/external/scan-results-2026-07-04-evening)
- [MCP Server Scan Results - July 12, 2026](/hermes/mcp/servers/external/scan-results-2026-07-12)
- [MCP Server Scan Results - July 13, 2026](/hermes/mcp/servers/external/scan-results-2026-07-13)
- [MCP Server Scan Supplement - July 14, 2026 (Evening)](/hermes/mcp/servers/external/scan-results-2026-07-14-supplement)
- [MCP Server Scan Results - July 14, 2026](/hermes/mcp/servers/external/scan-results-2026-07-14)
- [MCP Server Scan Supplement - July 15, 2026 (Evening)](/hermes/mcp/servers/external/scan-results-2026-07-15-supplement)
- [MCP Server Scan - July 15, 2026](/hermes/mcp/servers/external/scan-results-2026-07-15)
- [MCP Server Scan Results - July 16, 2026](/hermes/mcp/servers/external/scan-results-2026-07-16)
- [MCP Server Scan Results - July 17, 2026](/hermes/mcp/servers/external/scan-results-2026-07-17)
- [MCP Server Scan Supplement - July 17, 2026 (Evening)](/hermes/mcp/servers/external/scan-results-2026-07-17-supplement)
- [MCP Server Scan - July 18, 2026](/hermes/mcp/servers/external/scan-results-2026-07-18)
- [MCP Server Scan Supplement - July 18, 2026 (Evening)](/hermes/mcp/servers/external/scan-results-2026-07-18-supplement)
- [MCP Server Scan - July 18, 2026 (Late Night)](/hermes/mcp/servers/external/scan-results-2026-07-18-late-night)
- [Scrivener MCP - Integration Guide](/hermes/mcp/servers/external/scrivener-mcp)
- [Seiche Finance MCP - US Money Market Stress Testing](/hermes/mcp/servers/external/seiche-finance-mcp)
- [SentiSense MCP - Market Intelligence for AI Agents](/hermes/mcp/servers/external/sentisense)
- [SEOforGPT MCP - AI Visibility & Generative Engine Optimization](/hermes/mcp/servers/external/seoforgpt)
- [Shieldly AWS Security MCP - IAM & CloudFormation Analysis](/hermes/mcp/servers/external/shieldly-aws-mcp)
- [Sixta Connect](/hermes/mcp/servers/external/sixta-connect)
- [Snowflake MCP - Data Warehouse Queries for AI Agents](/hermes/mcp/servers/external/snowflake-mcp)
- [SPM - Structured Project Memory MCP for Agent Governance](/hermes/mcp/servers/external/spm-structured-project-memory)
- [Substack Publisher MCP - Content Analytics for AI Agents](/hermes/mcp/servers/external/substack-publisher-mcp)
- [Tubask MCP - Hosted YouTube Intelligence for AI Agents](/hermes/mcp/servers/external/tubask-mcp)
- [Transform MCP (Unstructured) - Document Parsing for AI Agents](/hermes/mcp/servers/external/unstructured-transform-mcp)
- [Userbrain MCP - UX Research Analytics for AI Agents](/hermes/mcp/servers/external/userbrain)
- [Veritylayer](/hermes/mcp/servers/external/veritylayer)
- [Vibe Shield MCP - The Security Scan Before an Agent Says Done](/hermes/mcp/servers/external/vibe-shield-mcp/)
- [VoIP.ms MCP - Business Telephony for AI Agents](/hermes/mcp/servers/external/voipms-mcp)
- [vrules - Agent Governance & LLM Guardrails Integration Guide](/hermes/mcp/servers/external/vrules)
- [Webotee Amazon MCP - Amazon Seller Intelligence for AI Agents](/hermes/mcp/servers/external/webotee-amazon-mcp)
- [XActions MCP - X/Twitter Automation Without API Fees](/hermes/mcp/servers/external/xactions-mcp)
- [AI Footprints MCP - Agent-First Bookmark & Knowledge Manager](/hermes/mcp/servers/external/ai-footprints-mcp)
- [Bug Bounty Intelligence MCP - Smart Contract Security Analysis](/hermes/mcp/servers/external/bug-bounty-intelligence-mcp)
- [Charming MCP - Generate & Host Interactive Web Apps via AI Agents](/hermes/mcp/servers/external/charming-mcp)
- [Confluence2MD MCP - Confluence to Markdown Converter for AI Agents](/hermes/mcp/servers/external/confluence2md-mcp)
- [FeatureBoard MCP - Feature Flag Management for AI Agents](/hermes/mcp/servers/external/featureboard-mcp)
- [FT Optix MCP - FactoryTalk Optix Integration](/hermes/mcp/servers/external/ft-optix-mcp)
- [Gainium MCP - AI-Powered Crypto Trading Automation](/hermes/mcp/servers/external/gainium-mcp)
- [Goalie Trademark Search MCP - IP Clearance for AI Agents](/hermes/mcp/servers/external/goalie-trademark-search-mcp)
- [Moxie Docs MCP - Documentation Intelligence for AI Agents](/hermes/mcp/servers/external/moxie-docs-mcp)
- [Nexly Analytics MCP - Integration Guide](/hermes/mcp/servers/external/nexly-mcp)
- [Outside Agent MCP - External Tool Orchestration](/hermes/mcp/servers/external/outside-agent-mcp)
- [PLUR MCP - Persistent Memory for AI Agents](/hermes/mcp/servers/external/plur-mcp)
- [Reelier MCP - Video Content Intelligence for AI Agents](/hermes/mcp/servers/external/reelier-mcp)
- [Routara LLM Gateway MCP - Multi-Provider LLM Routing](/hermes/mcp/servers/external/routara-llm-gateway-mcp)
- [Stock Market MCP Server - Real-Time Financial Data](/hermes/mcp/servers/external/stock-market-mcp-server)
- [Trello MCP Server - Project Management for AI Agents](/hermes/mcp/servers/external/trello-mcp)
- [Yapp](/hermes/mcp/servers/external/yapp)

### 3 new servers from mcp.so Homepage + GitHub Issues - Aug 11, 2026 (afternoon sweep)

- [NERAI Risk Intelligence MCP - Geopolitical Intelligence for AI Agents](/hermes/mcp/servers/external/nerai-risk-intelligence-mcp)
- [Data Studio Agent MCP - 70+ SQL & NoSQL Databases for AI Agents](/hermes/mcp/servers/external/data-studio-agent-mcp)
- [FLINT Network MCP - Agent Identity Verification Before Transactions](/hermes/mcp/servers/external/flint-network-mcp)

### 6 new servers from mcp.so - Aug 12, 2026 (morning sweep)

- [Clipkit MCP - Video Infra for AI Agents](/hermes/mcp/servers/external/clipkit-mcp)
- [Orcha MCP - Unified Context Layer for Organizations](/hermes/mcp/servers/external/orcha-mcp)
- [FiatDock MCP - Agent Marketplace with x402 Payments](/hermes/mcp/servers/external/fiatdock-mcp)
- [Apiosk MCP - AI-Native Payments for Tools & APIs](/hermes/mcp/servers/external/apiosk-mcp)
- [directree MCP - Honest Software Directory for AI Agents](/hermes/mcp/servers/external/directree-mcp)
- [LocalCan MCP - Public URLs & Traffic Inspection](/hermes/mcp/servers/external/localcan-mcp)

### 6 new servers from mcpservers.org /all + mcp.so Feed - Aug 12, 2026 (afternoon sweep)

- [Prose Coach MCP - Deterministic AI-Writing Filter for AI Agents](/hermes/mcp/servers/external/prose-coach-mcp)
- [ROIC.ai MCP Server - Financial Data & Stock Market Intelligence](/hermes/mcp/servers/external/roic-ai-mcp-server)
- [cloro MCP - AI Answer Engine Monitoring & GEO Intelligence](/hermes/mcp/servers/external/cloro-mcp)
- [Stratyfix MCP - Sales Intelligence for AI Agents](/hermes/mcp/servers/external/stratyfix-mcp)
- [FlowyTeam OKR MCP - Objectives & Key Results for AI Agents](/hermes/mcp/servers/external/flowyteam-okr-mcp)
- [QuestDB MCP Server - Time-Series Database Queries for AI Agents](/hermes/mcp/servers/external/questdb-mcp)

### 3 new servers from mcpservers.org /all + mcp.so Feed - Aug 12, 2026 (evening sweep)

- [EM+x MCP - Board-Ready Consulting Deliverables from Chat](/hermes/mcp/servers/external/em-x-mcp)
- [ATLASS OS MCP - Field-Service ERP with Double-Entry Books for AI Agents](/hermes/mcp/servers/external/atlass-os-mcp)
- [CiteRank MCP - AI Search Visibility & GEO Audits for AI Agents](/hermes/mcp/servers/external/citerank-mcp)

### 8 new servers from mcpservers.org /all + mcp.so Feed - Aug 13, 2026 (midday sweep)

- [Just Domain MCP - Domain Availability & Pricing for AI Assistants](/hermes/mcp/servers/external/just-domain-mcp)
- [Fakto.app wFirma MCP - Polish Accounting for AI Agents](/hermes/mcp/servers/external/fakto-wfirma-mcp)
- [OnePostly MCP - Multi-Platform Social Publishing for AI Agents](/hermes/mcp/servers/external/onepostly-mcp)
- [BusyMail MCP - Human-Approval Email over MCP](/hermes/mcp/servers/external/busymail-mcp)
- [Shipstar MCP - Product Marketing Automation from Commits](/hermes/mcp/servers/external/shipstar-mcp)
- [DialNexa MCP - Voice AI Agent Platform over MCP](/hermes/mcp/servers/external/dialnexa-mcp)
- [TED Tender Monitor - EU Procurement Monitoring for AI Agents](/hermes/mcp/servers/external/ted-tender-monitor)

### 4 new servers from mcpservers.org /all + mcp.so Feed - Aug 13, 2026 (evening sweep)

- [Alison AI MCP - Creative Intelligence for Ad Accounts](/hermes/mcp/servers/external/alison-ai-mcp)
- [easydocforms MCP - PHI-Safe Healthcare Intake Forms for AI Agents](/hermes/mcp/servers/external/easydocforms-mcp)
- [AgenticRail Gate MCP - Step-Order Enforcement with Compliance Receipts](/hermes/mcp/servers/external/agenticrail-gate-mcp)
- [glc PromptGuard MCP - Prompt-Injection Gate for User Prompts, RAG Chunks, and Tool Outputs](/hermes/mcp/servers/external/glc-promptguard-mcp)

### 10 new servers from mcpservers.org /all + mcp.so Feed - Aug 14, 2026 (morning sweep)

- [Vertice AI MCP - Procurement, Contracts & SaaS Spend for AI Agents](/hermes/mcp/servers/external/vertice-ai-mcp)
- [Waldo MCP - Live Marketing Intelligence & Ad Libraries for AI Agents](/hermes/mcp/servers/external/waldo-mcp)
- [Hermoso AI MCP - AI Ad Studio: Research, Generate, Publish & Run Campaigns](/hermes/mcp/servers/external/hermoso-ai-mcp)
- [Viral Outliers MCP - Viral Post Discovery & Creator Stats](/hermes/mcp/servers/external/viral-outliers-mcp)
- [Shhots AI MCP - AI UGC & Cinematic Ad Generation](/hermes/mcp/servers/external/shhots-ai-mcp)
- [Cost Seg Smart MCP - Cost Segregation Pricing for Real Estate](/hermes/mcp/servers/external/cost-seg-smart-mcp)
- [HelpDocs MCP - Knowledge Base Search, Editing & Analytics](/hermes/mcp/servers/external/helpdocs-mcp)
- [Graspil MCP - Telegram Analytics, Broadcast & Automation](/hermes/mcp/servers/external/graspil-mcp)

### 2 new servers from mcpservers.org /all + mcp.so Feed - Aug 14, 2026 (midday sweep)

- [RADAAR MCP - Social Media Management Across 20+ Channels](/hermes/mcp/servers/external/radaar-mcp)
- [BlazingCDN MCP - CDN Operations, Cache & Bandwidth for AI Agents](/hermes/mcp/servers/external/blazingcdn-mcp)
- [Holdings MCP - Agentic Invoicing & Payments (catalog fix)](/hermes/mcp/servers/external/holdings-mcp)

### 3 new servers from mcpservers.org /all + mcp.so Feed - Aug 14, 2026 (evening sweep)

- [API Direct MCP - 13-Platform Public-Data Search with Lead-Gen Playbooks](/hermes/mcp/servers/external/api-direct-mcp)
- [NexusTrade Financial MCP - Quant Research, Backtesting & Copy Trading](/hermes/mcp/servers/external/nexustrade-financial-mcp)
- [JobYap MCP - Job Aggregation & Discussion Threads for AI Agents](/hermes/mcp/servers/external/jobyap-mcp)

### 10 new servers from mcpservers.org /all + mcp.so Feed - Aug 15, 2026 (morning cron sweep)

- [World Monitor MCP - Global Intelligence: Markets, Risk, Supply Chains & Procurement](/hermes/mcp/servers/external/world-monitor-mcp)
- [CryptoStruct Market Data MCP - Historical Crypto & Prediction-Market Data](/hermes/mcp/servers/external/cryptostruct-mcp)
- [Seomely MCP - Google Index Monitoring with History](/hermes/mcp/servers/external/seomely-mcp)
- [SignSimple MCP - Free E-Signature Workflow for AI Agents](/hermes/mcp/servers/external/signsimple-mcp)
- [AIO.GEO MCP - Structural AI Search Readiness Audits](/hermes/mcp/servers/external/aio-geo-mcp)
- [Polyblog MCP - Multilingual Content Operations](/hermes/mcp/servers/external/polyblog-mcp)
- [Arcaeon Ledger MCP - Tamper-Evident Agent Action Logging](/hermes/mcp/servers/external/arcaeon-ledger-mcp)
- [Datadog MCP Server - Observability for AI Agents](/hermes/mcp/servers/external/datadog-mcp)
- [Loops MCP Server - Email Marketing & Transactional Email](/hermes/mcp/servers/external/loops-mcp)

### 1 new server from mcp.so Feed - Aug 15, 2026 (midday cron sweep)

- [Etincel MCP - Deterministic AI-Writing-Tell Detector with Voice Training](/hermes/mcp/servers/external/etincel-mcp)

### 2 new servers from mcp.so Feed - Aug 15, 2026 (evening cron sweep)

- [ApexVol Options Analytics MCP - Options Chains, Greeks, GEX & Screeners](/hermes/mcp/servers/external/apexvol-mcp)
- [GovTrade MCP - Congressional Trading Disclosures with Anomaly Signals](/hermes/mcp/servers/external/govtrade-mcp)

### 9 new servers from mcpservers.org /all + mcp.so Feed - Aug 16, 2026 (daily cron sweep)

- [Mektup MCP - Email Mailboxes & Domains for AI Agents](/hermes/mcp/servers/external/mektup-mcp)
- [Import.io MCP - Hosted Web Scraping with Proxy & CAPTCHA Handling](/hermes/mcp/servers/external/import-io-mcp)
- [Mercopilot MCP - Shopify & Google Ads Operating Bridge](/hermes/mcp/servers/external/mercopilot-mcp)
- [Lumail MCP - Email Marketing Automation with Confirmation Gates](/hermes/mcp/servers/external/lumail-mcp)
- [Legalcode MCP - Free Legal Research Across 44 Jurisdictions](/hermes/mcp/servers/external/legalcode-mcp)
- [MainBook MCP - PDF Bank Statement Conversion](/hermes/mcp/servers/external/mainbook-mcp)
- [MagicSlides MCP - Presentations & Documents from Chat](/hermes/mcp/servers/external/magicslides-mcp)
- [APITube News MCP - News Search with Sentiment & Entity Filters](/hermes/mcp/servers/external/apitube-news-mcp)
- [ctxt.io MCP - Auto-Expiring Share Links for Agent Output](/hermes/mcp/servers/external/ctxt-io-mcp)

### 2 new servers from mcpservers.org /all + mcp.so Feed - Aug 16, 2026 (evening cron sweep)

- [Kaiva Bridge MCP - Secure Hosted Database-to-MCP Gateway](/hermes/mcp/servers/external/kaiva-bridge-mcp)
- [MobileMRR MCP - Verified-Revenue Mobile App Acquisition Data](/hermes/mcp/servers/external/mobilemrr-mcp)

### 11 new servers from mcpservers.org /all + mcp.so Feed - Aug 17, 2026 (cron sweep)

- [SnitchFeed MCP - Intent-Based Social Listening Across Five Platforms](/hermes/mcp/servers/external/snitchfeed-mcp)
- [ListingGood MCP - Amazon AI-Readiness & Listing Optimization](/hermes/mcp/servers/external/listinggood-mcp)
- [ReelsFarm MCP - AI Short-Form Content with Approval-Gated Publishing](/hermes/mcp/servers/external/reelsfarm-mcp)
- [Candor Finance MCP - Personal Finance Workspace with Evidence Handles](/hermes/mcp/servers/external/candor-finance-mcp)
- [Exomem MCP - Local Markdown Memory Substrate with Hybrid Search](/hermes/mcp/servers/external/exomem-mcp)
- [Invoket MCP - Pay-Per-Call Compliance & Verification Endpoints](/hermes/mcp/servers/external/invoket-mcp)
- [Imperio MCP - Italian Tax & Compliance Tools](/hermes/mcp/servers/external/imperio-mcp)
- [A4B CMMS MCP - Asset & Maintenance Management](/hermes/mcp/servers/external/a4b-cmms-mcp)
- [Lemon.io MCP - Hire Vetted Senior Developers from Chat](/hermes/mcp/servers/external/lemon-io-mcp)
- [ViewMax MCP - AI Video, Image, Music & Speech Generation](/hermes/mcp/servers/external/viewmax-mcp)
- [Arc Research MCP - Commodities Research & Knowledge Graph](/hermes/mcp/servers/external/arc-research-mcp)
### 11 new servers from mcp.so Feed + mcpservers.org /all - Aug 17, 2026 (midday cron sweep)

- [Bounce Watch MCP - Company Signal Intelligence with Dated Events](/hermes/mcp/servers/external/bounce-watch-mcp)
- [Ravenpost MCP - Nine-Network Social Publishing with Render-Accurate Previews](/hermes/mcp/servers/external/ravenpost-mcp)
- [Ledgenter MCP - Shared Work-Management Office for AI Agents](/hermes/mcp/servers/external/ledgenter-mcp)
- [WisWes Magento MCP - Magento 2 Store Operations for AI Shopping Assistants](/hermes/mcp/servers/external/wiswes-magento-mcp)
- [Taiwan Law MCP - Official-Source Taiwan Legal Research](/hermes/mcp/servers/external/taiwan-law-mcp)
- [DOS AI MCP - WhatsApp & Telegram Assistant Operations](/hermes/mcp/servers/external/dos-ai-mcp)
- [Cliometry MCP - Measured Korean Market Data](/hermes/mcp/servers/external/cliometry-mcp)
- [mcp-retrieval - Keyless Web Search & Scraping in Go](/hermes/mcp/servers/external/mcp-retrieval)
- [5dive MCP - Agent-Fleet Task Queue & Digests](/hermes/mcp/servers/external/5dive-mcp)
- [Linkonda MCP - Privacy-First Short Links](/hermes/mcp/servers/external/linkonda-mcp)
- [Tenable MSSP MCP - Bulk CVE Orchestration Across Tenants](/hermes/mcp/servers/external/tenable-mssp-mcp)
- [LucidRents MCP - Rental Building Intelligence for NYC/LA/Chicago](/hermes/mcp/servers/external/lucidrents-mcp)
- [AwardCast MCP - US Federal Contracting Data](/hermes/mcp/servers/external/awardcast-mcp)
- [StorePilot MCP - App Portfolio Operations Across Both Stores](/hermes/mcp/servers/external/storepilot-mcp)
- [Inside Ads MCP - Pre-Flight Ad Audience Validation](/hermes/mcp/servers/external/inside-ads-mcp)
- [Bitroad MCP - Capped-Spend Marketplace for AI Agents](/hermes/mcp/servers/external/bitroad-mcp)
- [Secondhand MCP - Four-Marketplace Resale Research](/hermes/mcp/servers/external/secondhand-mcp)
- [Atono MCP Server - Agile Project Management for Agents](/hermes/mcp/servers/external/atono-mcp-server)
- [xete MCP - Encrypted Agent Messaging with Gated Settlement](/hermes/mcp/servers/external/xete-mcp)
- [Personhood MCP - Persona-Voiced Content Humanization](/hermes/mcp/servers/external/personhood-mcp)
### 7 new servers from mcp.so homepage + chatmcp/mcpso issues - Aug 18, 2026 (morning cron sweep)

- [Caribooks MCP - Hosted QuickBooks Online with Write Tools for Canada + US](/hermes/mcp/servers/external/caribooks-mcp)
- [Coldrig MCP - Agent-Run Cold Email Infrastructure](/hermes/mcp/servers/external/agent-cold-email-mcp)
- [Waqi MCP - PII Redaction Layer with Audit Log](/hermes/mcp/servers/external/waqi-mcp)
- [Sonar ASO MCP - App Store Optimization for AI Agents](/hermes/mcp/servers/external/sonar-aso-mcp)
- [GitLab MCP - Engineering Operations over MCP](/hermes/mcp/servers/external/gitlab-mcp)
- [ProShip MCP - Thailand Post Fulfillment for Agents](/hermes/mcp/servers/external/proship-mcp)
- [Moltline Studio MCP Suite - Business Math and Agent Governance](/hermes/mcp/servers/external/moltline-studio-mcp)
### 5 new servers from chatmcp/mcpso issues + mcpservers.org - Aug 18, 2026 (evening cron sweep)

- [Profitelligence MCP - Financial Intelligence from First-Party SEC Data](/hermes/mcp/servers/external/profitelligence-mcp)
- [PlaceRoot MCP - Keyless Spatial Answers from Overture Maps](/hermes/mcp/servers/external/placeroot-mcp)
- [Austin MLS MCP - Live Austin Real Estate Listings for AI Assistants](/hermes/mcp/servers/external/austin-mls-mcp)
- [Fillo MCP - Headless Form Infrastructure for AI Agents](/hermes/mcp/servers/external/fillo-mcp)
- [Live Listing Proof MCP - Fail-Closed Listing Verification for Agents](/hermes/mcp/servers/external/live-listing-proof-mcp)

### 3 new servers from chatmcp/mcpso issues - Aug 18, 2026 (afternoon cron sweep)

- [Screenpipe MCP - Local-First Workflow Memory for AI Agents](/hermes/mcp/servers/external/screenpipe-mcp)
- [TokPortal MCP - Managed Social Account Infrastructure with 91 Tools](/hermes/mcp/servers/external/tokportal-mcp)
- [UnrealUGC MCP - AI UGC Video Ad Generation](/hermes/mcp/servers/external/unrealugc-mcp)



### 4 new servers from chatmcp/mcpso issues - Aug 19, 2026 (morning cron sweep)

- [MisarReach MCP - Outbound Sales and Lead Pipeline for AI Agents](/hermes/mcp/servers/external/misarreach-mcp)
- [MisarMail MCP - Transactional Email and Campaigns for AI Agents](/hermes/mcp/servers/external/misarmail-mcp)
- [Misar.Blog MCP - Publish and Manage Blog Content from AI Agents](/hermes/mcp/servers/external/misarblog-mcp)
- [SandBase CLI - MCP Bridge to 2,000 Plus AI Models and APIs](/hermes/mcp/servers/external/sandbase-cli)

### 4 new servers from chatmcp/mcpso issues - Aug 19, 2026 (afternoon cron sweep)

- [MCPGRAM MCP - OAuth Connectivity Gateway for AI Agents](/hermes/mcp/servers/external/mcpgram-mcp)
- [WaveSpeed MCP - Media Generation for AI Agents](/hermes/mcp/servers/external/wavespeed-mcp)
- [RE Data Refinery MCP - Pay-Per-Query Real Estate Intelligence](/hermes/mcp/servers/external/re-data-refinery-mcp)
- [SYNTHORA MCP - Verified Multi-Source Intelligence Mesh](/hermes/mcp/servers/external/synthora-mcp)

### 5 new servers from chatmcp/mcpso issues + directory homepages - Aug 20, 2026 (overnight cron sweep)

- [Analytics Legends MCP - SAP Analytics Market Intelligence](/hermes/mcp/servers/external/analytics-legends-mcp)
- [SavePropTax MCP - California Proposition 8 Property Tax Appeals](/hermes/mcp/servers/external/saveproptax-mcp)
- [Dutch Property Context MCP - Netherlands Property Reports by Address](/hermes/mcp/servers/external/dutch-property-context)
- [Dutch Vehicle Context MCP - Netherlands Vehicle Reports by Plate](/hermes/mcp/servers/external/dutch-vehicle-context)
- [Taskfolk MCP - Project Management for Teams and AI Agents](/hermes/mcp/servers/external/taskfolk-mcp)

### 3 new servers from chatmcp/mcpso issues + mcp.so homepage - Aug 20, 2026 (morning cron sweep)

- [Leadgen MCP - Romanian Business Registry & Contact Enrichment](/hermes/mcp/servers/external/leadgen-mcp)
- [tube-bridge MCP - Self-Hosted YouTube Research and Transcript Corpora](/hermes/mcp/servers/external/tube-bridge-mcp)
- [Xverum MCP - People Search Across 750M Professional Profiles](/hermes/mcp/servers/external/xverum-mcp)

### 7 new servers from chatmcp/mcpso issues + mcpservers.org /all - Aug 20, 2026 (evening cron sweep)

- [Upfirst MCP - AI Phone Receptionist for Small Businesses](/hermes/mcp/servers/external/upfirst-mcp)
- [Atoa MCP - UK Pay by Bank Payments for AI Agents](/hermes/mcp/servers/external/atoa-mcp)
- [LicenseGuard MCP - License Compliance Verdicts by Distribution Model](/hermes/mcp/servers/external/license-guard-mcp)
- [AdMapix MCP - Competitor Ad Creative Intelligence](/hermes/mcp/servers/external/admapix-mcp)
- [Simplepages MCP - Landing Pages Built and Measured from Chat](/hermes/mcp/servers/external/simplepages-mcp)
- [Giggal.ai MCP - Email Verification with Catch-All Detection](/hermes/mcp/servers/external/giggal-mcp)
- [Opportunity Atlas MCP - Northeast Ohio Construction Opportunity Intelligence](/hermes/mcp/servers/external/opportunity-atlas-mcp)

### 4 new servers from chatmcp/mcpso issues + directory homepages - Aug 21, 2026 (overnight cron sweep)

- [Superflow Free Tools MCP - Website QA and AI-Visibility Checks](/hermes/mcp/servers/external/superflow-free-tools)
- [CuttingToolsAI MCP - Carbide Grade Cross-Reference for Machining](/hermes/mcp/servers/external/cuttingtoolsai-mcp)
- [Webz.io News Search MCP - Global News Monitoring for AI Agents](/hermes/mcp/servers/external/webz-news-search)
- [LiveSend MCP - Client Reports as Trackable Protected Links](/hermes/mcp/servers/external/livesend-mcp)

### 3 new servers from chatmcp/mcpso issues - Aug 21, 2026 (morning cron sweep)

- [your-mail-mcp - Self-Hosted Read-Only IMAP Email for MCP Clients](/hermes/mcp/servers/external/your-mail-mcp)
- [Newsmind MCP - RSS Semantic Search and News Digests for Agents](/hermes/mcp/servers/external/newsmind-mcp)
- [den MCP - Korean AEC Standards with Clause References](/hermes/mcp/servers/external/den-archi-mcp)

### 11 new servers from mcp.so Feed + mcpservers.org /all + mcpso issues - Aug 21, 2026 (afternoon cron sweep)

- [AskRentAI MCP - Property Portfolio Intelligence for Rent Manager Operators](/hermes/mcp/servers/external/askrentai-mcp)
- [Signal Nodus SEC Filings MCP - Primary-Source SEC Intelligence for AI Agents](/hermes/mcp/servers/external/signal-nodus-mcp)
- [One MCP - One Hosted Server for Gmail, Slack, Stripe, Shopify, HubSpot and More](/hermes/mcp/servers/external/one-mcp)
- [Riddle Quiz Maker MCP - Interactive Content and Lead Generation from AI Clients](/hermes/mcp/servers/external/riddle-mcp)
- [Maeve Social MCP - Social Publishing with Scope-Gated Agent Access](/hermes/mcp/servers/external/maeve-social-mcp)
- [lucid.page MCP - Publish Markdown Pages Instantly from Any Agent](/hermes/mcp/servers/external/lucid-page-mcp)
- [LinkedIn Ghostwriter MCP - LinkedIn Posts in Your Voice](/hermes/mcp/servers/external/linkedin-ghostwriter-mcp)
- [ClaraConverts MCP - Website Conversion Agent Provisioned Over MCP](/hermes/mcp/servers/external/claraconverts-mcp)
- [TomTicket MCP - Helpdesk Operations from Any MCP Client](/hermes/mcp/servers/external/tomticket-mcp)
- [BestAppify MCP - Shopify App Store Intelligence](/hermes/mcp/servers/external/bestappify-mcp)
- [Mobbin MCP - 600,000 Real Product Screens for AI Design Research](/hermes/mcp/servers/external/mobbin-mcp)

### 2 new servers from chatmcp/mcpso issues - Aug 22, 2026 (overnight cron sweep)

- [FinalPeace MCP - US Estate Document Requirements for Agents](/hermes/mcp/servers/external/finalpeace-mcp)
- [Pocket Drives MCP - Luxury and Exotic Vehicle Rental Marketplace](/hermes/mcp/servers/external/pocket-drives-mcp)

### 3 new servers from chatmcp/mcpso issues - Aug 22, 2026 (morning cron sweep)

- [Crisphive MCP - Field Service Dispatch and Scheduling](/hermes/mcp/servers/external/crisphive-mcp)
- [Dados B3 MCP - Auditable Brazilian Stock Fundamentals](/hermes/mcp/servers/external/dados-b3-mcp)
- [Staddress AI MCP - Japanese Address Normalization](/hermes/mcp/servers/external/staddress-mcp)

### 4 new servers from mcp.so Feed and mcpservers.org /all - Aug 22, 2026 (evening cron sweep)

- [Antwork MCP - Social Publishing with Learned Brand Voice](/hermes/mcp/servers/external/antwork-mcp)
- [Gex Live MCP - SPX Dealer Positioning for AI Agents](/hermes/mcp/servers/external/gex-live-mcp)
- [Sprkly MCP - Shortform Publishing with Approval Gates](/hermes/mcp/servers/external/sprkly-mcp)
- [ship.page MCP - Deploy HTML Pages from Any Agent](/hermes/mcp/servers/external/ship-page-mcp)

### 1 new server from mcpservers.org homepage - Aug 23, 2026 (overnight cron sweep)

- [BulkTranscripts MCP - Hosted YouTube Transcripts and Channel Research](/hermes/mcp/servers/external/bulktranscripts-mcp)

### 4 new servers from directory homepages and chatmcp/mcpso issues - Aug 23, 2026 (morning cron sweep)

- [FluentEDI MCP - Hosted X12 EDI Processing for Supply-Chain Agents](/hermes/mcp/servers/external/fluentedi-mcp)
- [Domain MCP - Dynadot Domain, DNS and Transfer Management](/hermes/mcp/servers/external/domain-mcp)
- [Kirah Local Services MCP - Local Business Discovery and Booking](/hermes/mcp/servers/external/kirah-local-services-mcp)
- [Truth Bear GAUGE MCP - Verifiable Government Data for AI Agents](/hermes/mcp/servers/external/truth-bear-gauge)

### 2 new servers from chatmcp/mcpso issues - Aug 23, 2026 (evening cron sweep)

- [Atlas Verified MCP - Supply Chain Compliance and Trade Verification](/hermes/mcp/servers/external/atlas-verified-mcp)
- [OEDON MCP - Bitcoin On-Chain Intelligence for AI Agents](/hermes/mcp/servers/external/oedon-mcp)
### 11 new servers from chatmcp/mcpso issues, mcp.so feed and mcpservers.org /all - Aug 23, 2026 (night cron sweep)

- [TEOS WARN Act Layoff Intelligence MCP - US Mass-Layoff Data for AI Agents](/hermes/mcp/servers/external/teos-warn-act-mcp)
- [Walmart Marketplace MCP - Spec-Driven Marketplace Operations](/hermes/mcp/servers/external/walmart-marketplace-mcp)
- [Ozon Seller MCP - Russian Marketplace Operations](/hermes/mcp/servers/external/ozon-seller-mcp)
- [Epovest MCP - AI Visibility Measurement for Businesses](/hermes/mcp/servers/external/epovest-mcp)
- [Octura Site Tools MCP - Deterministic ERP and Tax Calculators](/hermes/mcp/servers/external/octura-site-tools-mcp)
- [KD Scout MCP - Keyword Research Arithmetic](/hermes/mcp/servers/external/kd-scout-mcp)
- [Real Wave GHL MCP - Native GoHighLevel Workflow Building](/hermes/mcp/servers/external/realwave-ghl-mcp)
- [OffenderSearch MCP - Nationwide Registry Screening](/hermes/mcp/servers/external/offendersearch-mcp)
- [GreenCalculus MCP - Audit-Traced Carbon Accounting](/hermes/mcp/servers/external/greencalculus-mcp)
- [Normi DVF MCP - French Property Market Data](/hermes/mcp/servers/external/normi-dvf-mcp)
- [PassportCraft MCP - EU Digital Product Passports](/hermes/mcp/servers/external/passportcraft-mcp)

### 8 new servers from chatmcp/mcpso issues and directory scans - Aug 24, 2026 (morning cron sweep)

- [Acquisition.gov MCP - FAR Overhaul and Agency Deviations](/hermes/mcp/servers/external/acquisition-gov-mcp)
- [Poison Armor MCP - Prompt-Injection Firewall for AI Agents](/hermes/mcp/servers/external/poison-armor-mcp)
- [SalesTouch MCP - LinkedIn GTM Prospecting for AI Agents](/hermes/mcp/servers/external/salestouch-mcp)
- [Agency AI MCP - Meta and Google Ads Management from Chat](/hermes/mcp/servers/external/agency-ai-mcp)
- [Lavox MCP - Local-First Meeting Memory for AI Agents](/hermes/mcp/servers/external/lavox-mcp)
- [Electronics RFQ Agent MCP - RFQ-to-Quote ERP Automation](/hermes/mcp/servers/external/electronics-rfq-mcp)
- [Phonotheca MCP - Interview Transcript Search for Agents](/hermes/mcp/servers/external/phonotheca-mcp)
- [Shotstack MCP - Video Editing API for AI Agents](/hermes/mcp/servers/external/shotstack-mcp)

### 4 new servers from chatmcp/mcpso issues and directory scans - Aug 24, 2026 (midday cron sweep)

- [Salesbot MCP - LinkedIn Prospecting and CRM with Human Approval](/hermes/mcp/servers/external/salesbot-mcp)
- [Social Glass MCP - Cultural Intelligence for Brand and Research Teams](/hermes/mcp/servers/external/social-glass-mcp)
- [SudnoKontrol MCP - Ukrainian Vessel Registry Search](/hermes/mcp/servers/external/sudnokontrol-mcp)
- [Google Flights MCP - Real-Time Fare Search with Price Verdicts](/hermes/mcp/servers/external/google-flights-mcp)

### 2 new servers from mcp.so feed and mcpservers.org /all - Aug 24, 2026 (evening cron sweep)

- [Ice Juice Trading MCP - Automated Trading on Your Alpaca Account](/hermes/mcp/servers/external/ice-juice-trading)
- [Agentic Atlas MCP - Field-Tested Agent-System Design Patterns](/hermes/mcp/servers/external/agentic-atlas)

### 8 new servers from chatmcp/mcpso issues and directory scans - Aug 25, 2026 (morning cron sweep)

- [Korea Business Verify MCP - Live KYB Checks for Korean Companies](/hermes/mcp/servers/external/korea-business-verify)
- [Jitsu MCP - Manage Customer Data Pipelines from AI Agents](/hermes/mcp/servers/external/jitsu)
- [RentSeek Evidence MCP - Executive Compensation with Source Links](/hermes/mcp/servers/external/rentseek-evidence)
- [Harness Atlas MCP - Wire-Harness Sourcing and Part Cross-Reference](/hermes/mcp/servers/external/harness-atlas)
- [xRocket Exchange MCP - Spot Market Data and Trading for Agents](/hermes/mcp/servers/external/xrocket-mcp)
- [Ship24 Tracking MCP - Package Tracking Across 2,500+ Carriers](/hermes/mcp/servers/external/ship24-tracking)
- [GovGazette MCP - Federal Contract and Award Intelligence](/hermes/mcp/servers/external/govgazette-mcp)
- [Worklittle Jobs MCP - Job Search and Market Data for AI Agents](/hermes/mcp/servers/external/worklittle-jobs)

### 9 new servers from chatmcp/mcpso issues and directory scans - Aug 25, 2026 (evening cron sweep)

- [Alpha Sophia MCP - US Healthcare Provider and Market Data](/hermes/mcp/servers/external/alpha-sophia-mcp)
- [BeeL MCP - Spanish VeriFactu E-Invoicing Compliance](/hermes/mcp/servers/external/beel-mcp)
- [CivicDataForge MCP - Government Records Evidence Platform](/hermes/mcp/servers/external/civicdataforge-mcp)
- [Partsgraph MCP - Electronic Parts Search and BOM Building](/hermes/mcp/servers/external/partsgraph-mcp)
- [Nacha MCP - ACH File Parsing and Validation](/hermes/mcp/servers/external/nacha-mcp)
- [1Lookup MCP - Phone, Email and IP Verification](/hermes/mcp/servers/external/1lookup-mcp)
- [HostTracker MCP - Uptime Monitoring from 300+ Locations](/hermes/mcp/servers/external/hosttracker-mcp)
- [SenderKit MCP - Transactional Messaging from Your Assistant](/hermes/mcp/servers/external/senderkit-mcp)
- [More Good Reviews MCP - Review Management and Reputation Ops](/hermes/mcp/servers/external/more-good-reviews-mcp)

### 3 new servers from chatmcp/mcpso issues - Aug 25, 2026 (night cron sweep)

- [Transcodely MCP - Video Transcoding and Hosting for AI Agents](/hermes/mcp/servers/external/transcodely-mcp)
- [Rapidly MCP - Idea Validation, Lean Canvas and Pretotyping](/hermes/mcp/servers/external/rapidly-mcp)
- [PopOff Data MCP - Reality-TV Social Analytics for AI Agents](/hermes/mcp/servers/external/popoff-data)

### 3 new servers from the mcp.so feed - Aug 26, 2026 (morning cron sweep)

- [SocialRobot MCP - Social Media Scheduling and Analytics for AI Agents](/hermes/mcp/servers/external/socialrobot-mcp)
- [Hologrow MCP - E-Commerce Data Layer for AI Agents](/hermes/mcp/servers/external/hologrow-mcp)
- [MetricFire MCP - Natural Language Infrastructure Monitoring](/hermes/mcp/servers/external/metricfire-mcp)

### 6 new servers from chatmcp/mcpso issues - Aug 26, 2026 (midday cron sweep)

- [Nomos MCP - Brazilian Regulatory and Legislative Search](/hermes/mcp/servers/external/nomos-mcp)
- [Korea Ground-Truth MCP - Official Korean Data for Agents](/hermes/mcp/servers/external/korea-groundtruth-mcp)
- [ScreenVerity MCP - U.S. Exclusion and Debarment Screening](/hermes/mcp/servers/external/screenverity-mcp)
- [w0 MCP Server - Brand AI Recommendation Rate Lookup](/hermes/mcp/servers/external/w0-mcp)
- [UGC VZ MCP - DACH UGC Creator Discovery for Agents](/hermes/mcp/servers/external/ugc-vz-mcp)
- [iFillPDF MCP - AI PDF Form Detection and Filling](/hermes/mcp/servers/external/ifillpdf-mcp)

### 1 new server from chatmcp/mcpso issues - Aug 26, 2026 (afternoon cron sweep)

- [3dlogo MCP - 3D Logos and Coins from Your AI Assistant](/hermes/mcp/servers/external/3dlogo-mcp)

### 4 new servers from chatmcp/mcpso issues - Aug 26, 2026 (night cron sweep)

- [Centipid ISP Billing MCP - Subscriber and Network Operations Data](/hermes/mcp/servers/external/centipid-billing-mcp)
- [Security Recipes MCP - CVE Intelligence and Remediation Playbooks](/hermes/mcp/servers/external/security-recipes-mcp)
- [Legalize MCP - Point-in-Time Legislation with Git Provenance](/hermes/mcp/servers/external/legalize-mcp)
- [BestPrice Shopping MCP - Greek Market Price Comparison](/hermes/mcp/servers/external/bestprice-shopping-mcp)

### 1 new server from chatmcp/mcpso issues - Aug 27, 2026 (morning cron sweep)

- [Golf Intelligence MCP - Golf Course Data for AI Agents](/hermes/mcp/servers/external/golf-intelligence-mcp)
### 3 new servers from chatmcp/mcpso issues - Aug 27, 2026 (evening cron sweep)

- [TubeScout MCP - Keyless YouTube Research for AI Agents](/hermes/mcp/servers/external/tubescout-mcp)
- [DrillerDB MCP - Field Service Data for Drilling Contractors](/hermes/mcp/servers/external/drillerdb-mcp)
- [BidSkim MCP - UK Tenders and Procurement Intelligence](/hermes/mcp/servers/external/bidskim-mcp)
### 11 new servers from mcp.so + mcpservers.org + chatmcp issues - Aug 27, 2026 (night cron sweep)

- [LiveDataLink MCP - Live Public Data for AI Agents](/hermes/mcp/servers/external/livedatalink-mcp)
- [SprintCheckout MCP - Payment Links and Orders for Coding Agents](/hermes/mcp/servers/external/sprintcheckout-mcp)
- [AstroFabric MCP - Agentic Growth Missions for Operators](/hermes/mcp/servers/external/astrofabric-mcp)
- [Foliora MCP - Managed AI Search Preview for Agents](/hermes/mcp/servers/external/foliora-mcp)
- [QoreNext CRM MCP - Company Hierarchy and Address Verification](/hermes/mcp/servers/external/qorenext-crm-mcp)
- [QoreNext Trade Screening MCP - Sanctions and Restricted-Party Checks](/hermes/mcp/servers/external/qorenext-tradescreening-mcp)
- [AgendaForge MCP - Event Operations for AI Agents](/hermes/mcp/servers/external/agendaforge-mcp)
- [Jawz MCP - Live Macro Reads and a Disciplined Investing Loop](/hermes/mcp/servers/external/jawz-mcp)
- [Flyn MCP - Short Links, Click Analytics and QR Codes](/hermes/mcp/servers/external/flyn-mcp)
- [Ransack MCP - Source-Attributed Search and Research for Agents](/hermes/mcp/servers/external/ransack-mcp)
- [Intesta MCP - Attested Business Fact Passports](/hermes/mcp/servers/external/intesta-mcp)

### 1 new server from mcp.so feed - Aug 28, 2026 (night cron sweep)

- [OmniSocials MCP - Multi-Platform Social Publishing for AI Agents](/hermes/mcp/servers/external/omnisocials-mcp)

### 6 new servers from chatmcp/mcpso issues + mcp.so homepage - Aug 28, 2026 (evening cron sweep)

- [Askline MCP - AI Search Visibility for Brands](/hermes/mcp/servers/external/askline-mcp)
- [TX ESBD Procurement MCP - Texas Government Contract Intelligence](/hermes/mcp/servers/external/tx-esbd-procurement-mcp)
- [Vocaneo MCP - French Jobs, Diplomas, and Training Data](/hermes/mcp/servers/external/vocaneo-mcp)
- [Safe Mind MCP - Psychological Risk Assessment for German Employers](/hermes/mcp/servers/external/safe-mind-mcp)
- [TikTok Transcript MCP - AI Transcriptions of Public TikTok Videos](/hermes/mcp/servers/external/tiktok-transcript-mcp)
- [Forency MCP - Website Technology Stack Detection for Agents](/hermes/mcp/servers/external/forency-mcp)

### 1 new server from mcpservers.org homepage - Aug 29, 2026 (night cron sweep)

- [Packy Tracking MCP - Parcel Tracking and Courier Webhooks](/hermes/mcp/servers/external/packy-tracking-mcp)

### 8 new servers from chatmcp/mcpso issues + mcpservers.org /all - Aug 29, 2026 (morning cron sweep)

- [YG3 MCP - Marketing Operations for Autonomous Agents](/hermes/mcp/servers/external/yg3-mcp)
- [GrowSurf MCP - Referral and Affiliate Program Operations](/hermes/mcp/servers/external/growsurf-mcp)
- [site-spec MCP - Machine-Readable Website Audits and Auto-Fixes](/hermes/mcp/servers/external/site-spec)
- [CN Intel Board MCP - China Hard-Tech Supply Chain Intelligence](/hermes/mcp/servers/external/cn-intel-board)
- [Contexter MCP - Shared Project Context Across AI Assistants](/hermes/mcp/servers/external/contexter)
- [NoClick MCP - Workflow Automation for AI Assistants](/hermes/mcp/servers/external/noclick-mcp)
- [PairBook MCP - Portfolio Risk and Correlation Analysis](/hermes/mcp/servers/external/pairbook-mcp)
- [Otto MCP - Live Marketing Data and Website Operations in Chat](/hermes/mcp/servers/external/otto-mcp)

### 13 new servers from chatmcp/mcpso issues + mcpservers.org /all - Aug 29, 2026 (midday cron sweep)

- [Israel Business Intelligence MCP - Israeli Company Verification for Agents](/hermes/mcp/servers/external/israel-business-intelligence-mcp)
- [Sourcey MCP - Startup Credits and Agent Readiness Data](/hermes/mcp/servers/external/sourcey-mcp)
- [ISO 20022 Generator MCP - SEPA XML and SWIFT MT103 from Chat](/hermes/mcp/servers/external/iso-20022-generator-mcp)
- [Equibles MCP - SEC Filings and Market Data for AI Agents](/hermes/mcp/servers/external/equibles-mcp)
- [Insourcia MCP - French Company Intelligence for AI Agents](/hermes/mcp/servers/external/insourcia-mcp)
- [Apple Ads MCP - App Store Campaign Operations from Your Terminal](/hermes/mcp/servers/external/apple-ads-mcp)
- [Google Search Console MCP (ni-c) - Property Setup and Search Analytics](/hermes/mcp/servers/external/google-search-console-ni-c-mcp)
- [CRM Solid MCP - Social DM Inbox and Scheduling Across 12 Networks](/hermes/mcp/servers/external/crmsolid-mcp)
- [Cookie Free Analytics MCP - Cookieless GDPR-First Web Analytics](/hermes/mcp/servers/external/cookiefreeanalytics-mcp)
- [healthchecks-mcp - Cron Job Health and Failure Forensics for Agents](/hermes/mcp/servers/external/healthchecks-mcp)
- [PolicyForge MCP - Legal Policies Generated and Audited from Your Codebase](/hermes/mcp/servers/external/policyforge-mcp)
- [PreVibe MCP - SaaS Product Research and Validation for Agents](/hermes/mcp/servers/external/previbe-mcp)
- [AngelOne MCP - Indian Market Trading and Portfolio Data for Agents](/hermes/mcp/servers/external/angelone-mcp)

### 4 new servers from mcp.so feed + mcpservers.org /all - Aug 29, 2026 (evening cron sweep)

- [Genviral MCP - Social Media Creation and Publishing for AI Assistants](/hermes/mcp/servers/external/genviral-mcp)
- [Spike MCP - Incident Management and On-Call for AI Assistants](/hermes/mcp/servers/external/spike-mcp)
- [Appbot MCP - App Review Intelligence for AI Assistants](/hermes/mcp/servers/external/appbot-mcp)
- [TuFirma MCP - Spanish Electronic Signatures for AI Assistants](/hermes/mcp/servers/external/tufirma-mcp)

### 2 new servers from mcpservers.org /all - Aug 30, 2026 (morning cron sweep)

- [Relm MCP - API-First CRM for AI Agents](/hermes/mcp/servers/external/relm-mcp)
- [Sequel MCP - Google Search Console in Natural Language](/hermes/mcp/servers/external/sequel-mcp)

### 1 new server from chatmcp/mcpso issue - Aug 30, 2026 (midday cron sweep)

- [Laver MCP - Kanban Boards, Sprints and Team Wiki for Agents](/hermes/mcp/servers/external/laver-mcp)

### 6 new servers from chatmcp/mcpso issues + mcp.so feed - Aug 30, 2026 (night cron sweep)

- [Wiki.js MCP - Self-Hosted Wiki Knowledge Operations for Agents](/hermes/mcp/servers/external/wikijs-mcp)
- [imap-mcp - Read-Only IMAP Mailbox Operations for Agents](/hermes/mcp/servers/external/imap-mcp)
- [Tactiq MCP - Meeting Transcript Intelligence for Agents](/hermes/mcp/servers/external/tactiq-mcp)
- [Gemina MCP - Document Extraction and Tagging for Agents](/hermes/mcp/servers/external/gemina-mcp)
- [HasData MCP - Marketplace and Web Data Gateway for Agents](/hermes/mcp/servers/external/hasdata-mcp)
- [Contextflo MCP - Governed Team Data Queries for Agents](/hermes/mcp/servers/external/contextflo-mcp)

### 1 new server from chatmcp/mcpso issue - Aug 31, 2026 (morning cron sweep)

- [OpenHire MCP - AI, Infra, and Robotics Jobs from Employer ATS APIs](/hermes/mcp/servers/external/openhire-mcp)

### 4 new servers from chatmcp/mcpso issues + mcpservers.org /all - Aug 31, 2026 (afternoon cron sweep)

- [Edgrapi MCP - SEC EDGAR Structured Data for Agents](/hermes/mcp/servers/external/edgrapi-mcp)
- [Small Business Intelligence MCP - Metro Public Records and Teardowns](/hermes/mcp/servers/external/small-business-intelligence-mcp)
- [DocMake MCP - Template-Driven DOCX and PDF Generation](/hermes/mcp/servers/external/docmake-mcp)
- [Atomic Mail MCP - Programmable Inbox for AI Agents](/hermes/mcp/servers/external/atomic-mail-agentic)

### 2 new servers from mcp.so homepage + mcpservers.org latest - Aug 31, 2026 (evening cron sweep)

- [CarChat Inventory MCP - Live US Dealership Inventory and Market Prices](/hermes/mcp/servers/external/carchat-inventory-mcp)
- [ConsentStack MCP - Agent-Managed Cookie Consent and Compliance](/hermes/mcp/servers/external/consentstack-mcp)

### 4 new servers from chatmcp/mcpso issues + mcpservers.org /all - Sep 1, 2026 (morning cron sweep)

- [Gridar MCP - Quebec SEO Toolkit for Agents](/hermes/mcp/servers/external/gridar-mcp)
- [Hive Intelligence MCP - Live Crypto Market Data](/hermes/mcp/servers/external/hive-intelligence-mcp)
- [Ranki MCP - SEO and AEO Audits](/hermes/mcp/servers/external/ranki-mcp)
- [StackScope MCP - Technographic Sales Intelligence](/hermes/mcp/servers/external/stackscope-mcp)

### 1 new server from chatmcp/mcpso issue - Sep 1, 2026 (midday cron sweep)

- [ErzyCall MCP - Real Phone Calls and WhatsApp for Agents](/hermes/mcp/servers/external/erzycall-mcp)

### 7 new servers from chatmcp/mcpso issues + mcp.so and mcpservers.org homepages - Sep 1, 2026 (night cron sweep)

- [Zetesis MCP - Scientific Due Diligence on Claims and Pitches](/hermes/mcp/servers/external/zetesis-mcp)
- [Hesper Atlas Evidence MCP - Verifiable Stock-Signal Claims](/hermes/mcp/servers/external/hesper-atlas-mcp)
- [Done Bear MCP - GTD Task Manager for Agents](/hermes/mcp/servers/external/donebear-mcp)
- [AdTest.AI MCP - Pre-Spend Ad Creative Scoring](/hermes/mcp/servers/external/adtest-mcp)
- [Layers Growth MCP - TikTok Growth Loop for Agents](/hermes/mcp/servers/external/layers-marketing-mcp)
- [QuickBooks Connector by Meridian MCP - Hosted QBO for Agents](/hermes/mcp/servers/external/meridian-qbo-mcp)
- [AI Crawler Index MCP - Robots.txt Control for AI Bots](/hermes/mcp/servers/external/pathwren-ai-crawler-index)

### 5 new servers from chatmcp/mcpso issue + mcpservers.org /all - Sep 2, 2026 (morning cron sweep)

- [FoundRole MCP - Fact-Checked AI Job Search and Application Tracking](/hermes/mcp/servers/external/foundrole-mcp)
- [SEOmatic MCP - Real Search Console Data with Approval-Gated Fixes](/hermes/mcp/servers/external/seomatic-mcp)
- [Ashton & Forge Directory MCP - Vetted AI Implementation Agencies](/hermes/mcp/servers/external/ashtonforge-mcp)
- [Mysocial MCP - Your Real Social Media History as Agent Memory](/hermes/mcp/servers/external/mysocial-mcp)
- [SparkLaunch MCP - Founder Validation and Company Formation Workflows](/hermes/mcp/servers/external/sparklaunch-mcp)

### 1 new server from chatmcp/mcpso issues - Sep 2, 2026 (morning supplement)

- [Slidingbox Hydrate/Dehydrate - Burn-After-Reading Secret Handoff](/hermes/mcp/servers/external/slidingbox-hydrate-dehydrate-mcp)

### 10 new servers from mcp.so feed + mcpservers.org /all - Sep 2, 2026 (midday cron sweep)

- [MarketCode MCP - UK Property Intelligence for Agents](/hermes/mcp/servers/external/marketcode-mcp)
- [OSIR Domain MCP - Registrar Operations for Agents](/hermes/mcp/servers/external/osir-domain-mcp)
- [FinBridge MCP - Korean and US Market Data for Agents](/hermes/mcp/servers/external/finbridge-mcp)
- [CampaignStack MCP - Safe LinkedIn and Email Outreach](/hermes/mcp/servers/external/campaignstack-mcp)
- [Koongo MCP - Product Feed and Marketplace Operations](/hermes/mcp/servers/external/koongo-mcp)
- [PostMCP MCP - Social Publishing Pipelines for Agents](/hermes/mcp/servers/external/postmcp-mcp)
- [Prognosite MCP - SEO and AEO Intelligence for Publishers](/hermes/mcp/servers/external/prognosite-mcp)
- [OpenBase MCP - French Company Data for Agents](/hermes/mcp/servers/external/openbase-mcp)
- [ZenSched MCP - Field Workforce Scheduling for Agents](/hermes/mcp/servers/external/zensched-mcp)
- [Staats MCP - Cookieless Web Analytics for Agents](/hermes/mcp/servers/external/staats-mcp)

### 8 new servers from chatmcp/mcpso issues + mcpservers.org /all - Sep 2, 2026 (night cron sweep)

- [jp-payroll MCP - Japanese Payroll and Social Insurance for Agents](/hermes/mcp/servers/external/jp-payroll-mcp)
- [Fruit Stand Fund Returns MCP - US Fund and ETF Performance Data](/hermes/mcp/servers/external/fruitstand-fund-returns-mcp)
- [Valuation API MCP - Deterministic Finance Math for Agents](/hermes/mcp/servers/external/valuation-api-mcp)
- [Fallax MCP - Phishing Simulation Results for Audit Evidence](/hermes/mcp/servers/external/fallax-mcp)
- [mcp-sanctions - Watchlist Screening for KYC and AML](/hermes/mcp/servers/external/mcp-sanctions)
- [BulkPublish MCP - Multi-Platform Social Publishing for Agents](/hermes/mcp/servers/external/bulkpublish-mcp)
- [China Hot Trending MCP - Real-Time Social Trend Boards](/hermes/mcp/servers/external/china-hot-trending-mcp)
- [ReelDrop MCP - Instagram Reel Scheduling and Analytics](/hermes/mcp/servers/external/reeldrop-mcp)
### 5 new servers from chatmcp/mcpso issues + mcpservers.org /all + mcp.so homepage - Sep 3, 2026 (morning cron sweep)

- [Buska MCP - Social Listening and Buying Signals for AI Agents](/hermes/mcp/servers/external/buska-mcp)
- [Asyntai MCP - AI Support Agent for Websites](/hermes/mcp/servers/external/asyntai-mcp)
- [AnswerLoops MCP - Community Support Knowledge Base for Agents](/hermes/mcp/servers/external/answerloops-mcp)
- [TaiLexi AI MCP - Taiwan Legal Research for Agents](/hermes/mcp/servers/external/tailexi-mcp)
- [Furrow Forms MCP - Agent-Operable Form Backend with Lead Capture](/hermes/mcp/servers/external/furrow-forms-mcp)

### 9 new servers from mcp.so feed + mcpservers.org /all - Sep 3, 2026 (midday cron sweep)

- [Tracetify MCP - SEO, GEO and Growth Reports for Agents](/hermes/mcp/servers/external/tracetify-mcp)
- [Extend MCP - Document Intelligence with OCR and PDF Forms](/hermes/mcp/servers/external/extend-mcp)
- [iubenda MCP - Website Legal Compliance for Agents](/hermes/mcp/servers/external/iubenda-mcp)
- [Sorank MCP - Search Console, PageSpeed and AI Citability](/hermes/mcp/servers/external/sorank-mcp)
- [HiBot MCP - ANSWER-Framework AI Visibility Audits](/hermes/mcp/servers/external/hibot-mcp)
- [Lifesight MCP - Unified Marketing Measurement and MMM](/hermes/mcp/servers/external/lifesight-mcp)
- [NeuralVerge MCP - B2B People and Company Data](/hermes/mcp/servers/external/neuralverge-mcp)
- [Regeno Farmwalk MCP - UK Farm and Subsidy Data for Agents](/hermes/mcp/servers/external/farmwalk-mcp)
- [TheLuckyStrike Ops Suite - Invoicing, Time Tracking and Spreadsheets](/hermes/mcp/servers/external/theluckystrike-mcp-suite)

### 7 new servers from chatmcp/mcpso issues + mcp.so feed + mcpservers.org /all - Sep 3, 2026 (evening cron sweep)

- [SellerMate MCP - Amazon Ads Operations for AI Agents](/hermes/mcp/servers/external/sellermate-mcp)
- [Neonjelly MCP - Shopify Store Intelligence for Agents](/hermes/mcp/servers/external/neonjelly-mcp)
- [Klarix Intelligence Engine MCP - B2B Competitive Intelligence](/hermes/mcp/servers/external/klarix-intelligence-engine-mcp)
- [Raposa Aval MCP - Human Approval Gates with Audit Chains](/hermes/mcp/servers/external/raposa-aval-mcp)
- [Strac MCP DLP - Sensitive Data Redaction for AI Agents](/hermes/mcp/servers/external/strac-mcp-dlp)
- [ToBid MCP - Taiwan Government Tenders for AI Agents](/hermes/mcp/servers/external/tobid-mcp)
- [Autype MCP - Branded Business Document Production for Agents](/hermes/mcp/servers/external/autype-mcp)
### 8 new servers from mcp.so feed + mcpservers.org /all - Sep 4, 2026 (night cron sweep)

- [Ryze Google Ads MCP - Hosted Ads Reporting for Agents](/hermes/mcp/servers/external/ryze-google-ads-mcp)
- [BoldDesk MCP - Helpdesk Ticket Operations for AI Agents](/hermes/mcp/servers/external/bolddesk-mcp)
- [Viral Manager MCP - Creator Intelligence for AI Agents](/hermes/mcp/servers/external/viral-manager-mcp)
- [Accordio MCP - Back Office Time, Billing and Invoicing for Agents](/hermes/mcp/servers/external/accordio-mcp)
- [Watchgoose MCP - Cron Monitoring and Failure Forensics for Agents](/hermes/mcp/servers/external/watchgoose-mcp)
- [Drag MCP - Gmail Shared Inbox Operations for AI Agents](/hermes/mcp/servers/external/dragapp-mcp)
- [Modem MCP - Customer Feedback Intelligence for AI Agents](/hermes/mcp/servers/external/modem-mcp)
- [OpenShorts MCP - Video Clipping and Publishing for AI Agents](/hermes/mcp/servers/external/openshorts-mcp)
### 4 new servers from mcp.so feed + mcpservers.org /all - Sep 4, 2026 (morning cron sweep)

- [Dealwize MCP - B2B Deal Intelligence for AI Agents](/hermes/mcp/servers/external/dealwize-mcp)
- [Factanker MCP - Evidence-Backed Company and Bank Facts](/hermes/mcp/servers/external/factanker-mcp)
- [Nizh MCP - Compliance Frameworks for AI Agents](/hermes/mcp/servers/external/nizh-mcp)
- [miniOrange WordPress MCP - Secure WordPress Gateway with Policy Enforcement](/hermes/mcp/servers/external/miniorange-wordpress-mcp)

### 13 new servers from chatmcp/mcpso issues + mcp.so feed + mcpservers.org /all - Sep 4, 2026 (evening cron sweep)

- [gofact MCP - Local French E-Invoicing with Legal Numbering](/hermes/mcp/servers/external/gofact-mcp)
- [Factur-X by Orvel MCP - Hosted French E-Invoicing for Agents](/hermes/mcp/servers/external/facturx-orvel-mcp)
- [ddmarketer MCP - Validated SaaS Opportunity Intelligence](/hermes/mcp/servers/external/ddmarketer-mcp)
- [registry-mcp - Company Registry Data for AI Agents](/hermes/mcp/servers/external/registry-mcp)
- [Ozon MCP Server - Marketplace Seller Operations for Agents](/hermes/mcp/servers/external/ozon-mcp-server)
- [Wildberries MCP Server - Seller API Operations for Agents](/hermes/mcp/servers/external/wb-mcp-server)
- [EuroDNS MCP - Domain, DNS and SSL Registrar Operations](/hermes/mcp/servers/external/eurodns-mcp)
- [PurrPlan MCP - Agent-Driven Social Scheduling and Inbox](/hermes/mcp/servers/external/purrplan-mcp)
- [PingRoom MCP - Human Decisions and Notifications for Agents](/hermes/mcp/servers/external/pingroom-mcp)
- [CTlogs.io MCP - Certificate Transparency Search for Agents](/hermes/mcp/servers/external/ctlogs-mcp)
- [Helixar MCP - Supply-Chain Security Scanning for MCP Servers](/hermes/mcp/servers/external/helixar-mcp)
- [Velarion MCP - Executive Compensation and Governance Intelligence](/hermes/mcp/servers/external/velarion-company-intelligence)
- [VeriRoute Intel MCP - Live Phone Number Intelligence](/hermes/mcp/servers/external/veriroute-intel-mcp)

### 4 new servers from mcpservers.org /all - Sep 5, 2026 (morning cron sweep)

- [Ryze Meta Ads MCP - Hosted Facebook Ads for Agents](/hermes/mcp/servers/external/ryze-meta-ads-mcp)
- [Abyssale MCP - Ad Creative Production for Agents](/hermes/mcp/servers/external/abyssale-mcp)
- [Elium MCP - Enterprise Knowledge Base for Agents](/hermes/mcp/servers/external/elium-mcp)
- [PostBazooka MCP - Social Publishing with Commit Proof](/hermes/mcp/servers/external/postbazooka-mcp)

### 1 new server from mcp.so feed - Sep 5, 2026 (evening cron sweep)

- [YouSpot MCP - Personal CRM and Prospecting for Agents](/hermes/mcp/servers/external/youspot-mcp)

### 11 new servers from mcpservers.org /all - Sep 6, 2026 (morning cron sweep)
- [AMZ Vault MCP - Amazon Seller Central and Ads for Agents](/hermes/mcp/servers/external/amz-vault-mcp)
- [ShopSynch MCP - E-Commerce Operations for AI Agents](/hermes/mcp/servers/external/shopsynch-mcp)
- [Buchhaltungsbutler MCP - German Accounting for AI Agents](/hermes/mcp/servers/external/buchhaltungsbutler-mcp)
- [IP Defender MCP - Trademark Monitoring for AI Agents](/hermes/mcp/servers/external/ipdefender-mcp)
- [Google Measurement MCP - GA4, Search Console and Tag Manager](/hermes/mcp/servers/external/google-measurement-mcp)
- [Nexlab MCP - Cited Data Intelligence Across 23 Servers](/hermes/mcp/servers/external/nexlab-mcp)
- [Vaultwarden MCP - Self-Hosted Password Vault Access](/hermes/mcp/servers/external/vaultwarden-mcp)
- [Settra MCP - Governed Tabular Data for AI Agents](/hermes/mcp/servers/external/settra-mcp)
- [WPPilot MCP - WordPress, Elementor and WooCommerce for Agents](/hermes/mcp/servers/external/wppilot-mcp)
- [Elementor MCP Server - WordPress Website Automation](/hermes/mcp/servers/external/elementor-mcp-server)
- [AssistantMail MCP - Managed Mailboxes for AI Agents](/hermes/mcp/servers/external/assistantmail-mcp)

### 3 new servers from mcpservers.org /all - Sep 6, 2026 (midday cron sweep)
- [Encited MCP - SEO and AI Visibility for Agents](/hermes/mcp/servers/external/encited-mcp)
- [Bynn MCP - KYC and Document Fraud Detection for Agents](/hermes/mcp/servers/external/bynn-mcp)
- [AdPlug LinkedIn Ads MCP - B2B Campaign Control for Agents](/hermes/mcp/servers/external/adplug-linkedin-ads-mcp)

### 1 new server from mcp.so feed - Sep 7, 2026 (night cron sweep)

- [TrueClicks MCP - PPC Audit Intelligence for Agents](/hermes/mcp/servers/external/trueclicks-mcp)

### 2 new servers from mcp.so feed - Sep 7, 2026 (day cron sweep)

- [PostNitro MCP - AI Carousels and Social Publishing for Agents](/hermes/mcp/servers/external/postnitro-mcp)
- [Yocoolab MCP - Visual Feedback to PR Workflow for Agents](/hermes/mcp/servers/external/yocoolab-mcp)

### 19 new servers from chatmcp/mcpso issues + mcp.so feed + mcpservers.org /all - Sep 7, 2026 (midday cron sweep)

- [LoomaScale Google Ads MCP - Google Ads Management with Guardrails](/hermes/mcp/servers/external/loomascale-google-ads-mcp)
- [Beamtrace MCP - AI Visibility Score Analysis for Agents](/hermes/mcp/servers/external/beamtrace-mcp)
- [AuraCite MCP - AI Visibility and GEO Data for Agents](/hermes/mcp/servers/external/auracite-mcp)
- [PropRaven MCP - US Parcel and Property Intelligence for Agents](/hermes/mcp/servers/external/propraven-mcp)
- [RealUptime MCP - Uptime, Status and Outage Intelligence for Agents](/hermes/mcp/servers/external/realuptime-mcp)
- [RankCLI MCP - Local SEO and GEO Audits for AI Agents](/hermes/mcp/servers/external/rankcli-mcp)
- [CuePrecise MCP - Evidence-Linked YouTube Video Analysis](/hermes/mcp/servers/external/cueprecise-mcp)
- [smtp-mcp - Guardrailed Outbound Email over SMTP for Agents](/hermes/mcp/servers/external/smtp-mcp)
- [caldav-mcp - Calendar Operations over CalDAV for Agents](/hermes/mcp/servers/external/caldav-mcp)
- [carddav-mcp - Address Book Operations over CardDAV for Agents](/hermes/mcp/servers/external/carddav-mcp)
- [Ambassly MCP - Affiliate Program Operations for Agents](/hermes/mcp/servers/external/ambassly-mcp)
- [PendPost MCP - Local-First Social Publishing with Approval Gates](/hermes/mcp/servers/external/pendpost-mcp)
- [TimeToPost MCP - Social Scheduling with Draft Approval and AutoSEO](/hermes/mcp/servers/external/timetopost-mcp)
- [Chirpie MCP - Unified Social Posting Across 14 Platforms](/hermes/mcp/servers/external/chirpie-mcp)
- [marketplaces-mcp-ru - Russian Marketplace Seller Operations for Agents](/hermes/mcp/servers/external/marketplaces-mcp-ru)
- [LinkDigest MCP - Social Post to LLM-Readable Text](/hermes/mcp/servers/external/linkdigest-mcp)
- [VetAgent MCP - Pre-Trade Token Risk Intelligence for Agents](/hermes/mcp/servers/external/vetagent-mcp)
- [Crawdar MCP - Qualified Prospect Research for Agents](/hermes/mcp/servers/external/crawdar-mcp)
- [Kuudo Amazon MCP Suite - Selling Partner and Vendor Central Operations](/hermes/mcp/servers/external/amazon-kuudo-mcp-suite)

### 5 new servers from mcp.so feed + mcpservers.org /all - Sep 7, 2026 (evening cron sweep)

- [Fundz Agent API MCP - SEC-Filing-Linked Sales Triggers](/hermes/mcp/servers/external/fundz-agent-api)
- [Rechnungslotse MCP - German E-Invoicing for Agents](/hermes/mcp/servers/external/rechnungslotse-mcp)
- [Countersignatory MCP - Verified Human Judgment Markets](/hermes/mcp/servers/external/countersignatory-mcp)
- [Treza MCP - AI Video Pipelines to Social Channels](/hermes/mcp/servers/external/treza-mcp)
- [Formdall MCP - GDPR Form Backend for Agents](/hermes/mcp/servers/external/formdall-mcp)

### 3 new servers from mcp.so feed + mcpservers.org /all - Sep 8, 2026 (morning cron sweep)

- [Mailercloud MCP - Email Marketing Operations for Agents](/hermes/mcp/servers/external/mailercloud-mcp)
- [InstantClips MCP - E-Commerce Short-Form Video Ads](/hermes/mcp/servers/external/instantclips-mcp)
- [JsonCut MCP - Video and Image Authoring for Agents](/hermes/mcp/servers/external/jsoncut-mcp)

### 2 new servers from mcp.so feed - Sep 8, 2026 (evening cron sweep)

- [Expired Domains MCP - Karma.Domains Domain Intelligence](/hermes/mcp/servers/external/expired-domains-mcp)
- [VarynForge MCP - Agent-Native SEO Research and Briefing](/hermes/mcp/servers/external/varynforge-mcp)

### 1 new server from mcp.so feed - Sep 8, 2026 (night cron sweep)

- [Fluenta MCP - Idea Validation with Launch Readiness Scores](/hermes/mcp/servers/external/fluenta-mcp)

### 5 new servers from mcp.so feed + mcpservers.org /all - Sep 9, 2026 (morning cron sweep)

- [Artlist MCP - AI Creative Suite for Agents](/hermes/mcp/servers/external/artlist-mcp)
- [Ultimate Web Scraper MCP - Cloud Scraping for Agents](/hermes/mcp/servers/external/ultimate-web-scraper-mcp)
- [Emailchaser MCP - Cold Email Operations for Agents](/hermes/mcp/servers/external/emailchaser-mcp)
- [DCA Method MCP - Dollar-Cost Averaging Backtests](/hermes/mcp/servers/external/dca-method-mcp)
- [SoundGTM MCP - Partner Program Management for Agents](/hermes/mcp/servers/external/soundgtm-mcp)

### 8 new servers from mcp.so feed + mcpservers.org /all - Sep 9, 2026 (evening cron sweep)

- [AgentLedger MCP - Per-Agent Spend Management for Operators](/hermes/mcp/servers/external/agentledger-mcp)
- [Vibe Prospecting MCP - Live B2B Data for Lead Generation](/hermes/mcp/servers/external/vibe-prospecting-mcp)
- [Wafeq MCP - Accounting Books for Agents](/hermes/mcp/servers/external/wafeq-mcp)
- [Agent Watch MCP - Endpoint Monitoring for the Agent Economy](/hermes/mcp/servers/external/agent-watch-mcp)
- [Ultralayer MCP - Realtime Market Intelligence for Agents](/hermes/mcp/servers/external/ultralayer-mcp)
- [TrustScan MCP - Security Scanning for MCP Servers and AI Skills](/hermes/mcp/servers/external/trustscan-mcp)
- [Yandex Metrika MCP - Web Analytics for Agents](/hermes/mcp/servers/external/yandex-metrika-mcp)
- [Site Passport MCP - AI-Agent Readiness Checks for Websites](/hermes/mcp/servers/external/site-passport-mcp)

### 10 new servers from mcp.so feed + mcpservers.org /all - Sep 9, 2026 (night cron sweep)

- [ViralHunt MCP - Trending Discovery and Social Publishing for Agents](/hermes/mcp/servers/external/viralhunt-mcp)
- [Comunicate MCP - Press Release Distribution for Agents](/hermes/mcp/servers/external/comunicate-mcp)
- [CourtListener MCP - US Legal Research for Agents](/hermes/mcp/servers/external/courtlistener-mcp)
- [Soprano Connect MCP - Multi-Channel Business Messaging for Agents](/hermes/mcp/servers/external/soprano-connect-mcp)
- [ConnectMachine MCP - Digital Business Cards and Contact CRM for Agents](/hermes/mcp/servers/external/connectmachine-mcp)
- [mnemiq MCP - Tunable Text-to-SQL for Business Databases](/hermes/mcp/servers/external/mnemiq-mcp)
- [Sqemo MCP - Database Schema Design and ERD Governance for Agents](/hermes/mcp/servers/external/sqemo-mcp)
- [ToHuman MCP - AI Text Humanization for Content Teams](/hermes/mcp/servers/external/tohuman-mcp)
- [Modelglass MCP - Live AI Model Pricing and Routing for Agents](/hermes/mcp/servers/external/modelglass-mcp)
- [VenuNite Events MCP - US Live Events Data for Agents](/hermes/mcp/servers/external/venunite-mcp)

### 6 new servers from chatmcp/mcpso issues + mcpservers.org /all - Sep 10, 2026 (night cron sweep)

- [mcp-x MCP - Official X API v2 Tools for Agents](/hermes/mcp/servers/external/mcp-x)
- [Shop MCP - Read-Only Shopify Catalogue and Stock](/hermes/mcp/servers/external/shop-mcp)
- [WaitingForPower MCP - US Energy Permitting Tracker for Agents](/hermes/mcp/servers/external/waitingforpower-mcp)
- [Mellow Hub MCP - Multi-Network Social Publishing with Guardrails](/hermes/mcp/servers/external/mellow-hub-mcp)
- [Parlel MCP - Keyless Professional Network Search for Agents](/hermes/mcp/servers/external/parlel-mcp)
- [Capslane MCP - Timestamped YouTube Transcripts for Agents](/hermes/mcp/servers/external/capslane-mcp)

### 1 new server from chatmcp/mcpso issues + mcpservers.org /all - Sep 10, 2026 (midday cron sweep)

- [APIzone MCP - Third-Party API Status and Uptime Monitoring](/hermes/mcp/servers/external/apizone-mcp)

### 7 new servers from mcp.so feed + mcpservers.org /all - Sep 10, 2026 (late-night cron sweep)

- [Reach MCP - Operate a Real LinkedIn Account from Your Agent](/hermes/mcp/servers/external/reach-mcp)
- [Nova Amazon MCP - Seller Central Profit Analytics for Agents](/hermes/mcp/servers/external/nova-amazon-mcp)
- [Canarics MCP - AI Call Analysis and Voice Agents for Sales Teams](/hermes/mcp/servers/external/canarics-mcp)
- [Airside Labs Aviation Tools MCP - Provenance-Backed Aviation Reference Data](/hermes/mcp/servers/external/airside-aviation-mcp)
- [YoTrends MCP - Live YouTube and TikTok Trends as Content Packs](/hermes/mcp/servers/external/yotrends-mcp)
- [SEOVally MCP - Scoped SEO and AI-Search Audits for Agents](/hermes/mcp/servers/external/seovally-mcp)
- [GramClaw MCP - Telegram Outreach Workflow for Agents](/hermes/mcp/servers/external/gramclaw-mcp)

Late-night sweep sourced from the mcp.so feed (30 blocks, everything above the first prior-disposition name) and mcpservers.org /all pages 1-2 (51 slugs batch-classified). 7 new business-relevant servers catalogued with guides, all 7 endpoints live-probed over JSON-RPC: Reach MCP (operate a real LinkedIn account from an agent - 52 tools across inbox, network, natural-language Sales Navigator search, posts and publishing, with server-side daily quotas, idempotent writes and signed webhooks; OAuth 2.1 at app.reachmcp.com/mcp, 403-verified live), Nova Amazon MCP (Seller Central, Vendor Central and Amazon Ads with SKU-level COGS, VAT and FBM costs writable through the MCP itself so the agent answers contribution-margin questions - 15 tools at mcp.novadata.io/api/mcp, 401-verified live), Canarics MCP (sales-team call analytics and consent-gated AI voice callbacks - keyless initialize captured canarics v1.0.0 with the two signup tools exactly as documented), Airside Labs Aviation Tools MCP (aviation entity resolution with per-field provenance and temporal validity plus a 6,700-case EASA-screened use-case atlas - keyless initialize captured v1.1.0 with all 22 tools), YoTrends MCP (live YouTube and TikTok trends across 9 markets as topic feeds and publish-ready text packs - 8 tools, key-gated 401 with a clear remediation message), SEOVally MCP (scoped SEO and AI-search audits - 4 tools, 403-verified live) and GramClaw MCP (Telegram outreach workflows as agent tools - broadcast with throttling, drip campaigns, pipeline CRM - key-challenge -32001 verified live). Also updated: HasData MCP guide refreshed for the vendor's five new per-connector mcp.so listings and the 57-API docs catalogue (new YouTube, TikTok comments/search, Facebook, Walmart, Google Flights/Images/Scholar families).

### 6 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 11, 2026 (night cron sweep)

- [CN Evidence MCP - China Supplier Due Diligence for Agents](/hermes/mcp/servers/external/cn-evidence-mcp)
- [SignalEDI MCP - X12 EDI Workflows for Agents](/hermes/mcp/servers/external/signaledi-mcp)
- [Taskade MCP - Official AI Workspace Connector](/hermes/mcp/servers/external/taskade-mcp)
- [schemagate MCP - Identity-Scoped Schema Selection](/hermes/mcp/servers/external/schemagate-mcp)
- [SQL Server MCP - Multi-Instance DBA Console](/hermes/mcp/servers/external/sql-server-mcp)
- [TrendPulse MCP - Google News and Trends Research](/hermes/mcp/servers/external/trendpulse-mcp)

Night sweep sourced from the mcp.so feed (32 server blocks), mcpservers.org /all pages 1-2 via the r.jina.ai reader proxy and chatmcp/mcpso issues #4055-#4064. 6 new business-relevant servers catalogued with guides, 3 endpoints live-verified over JSON-RPC: CN Evidence MCP (Chinese supplier verification - keyless resolve plus x402 evidence at $0.002/$0.01 USDC, 3 tool schemas captured live), SignalEDI MCP (X12 EDI workflows with profile-gated tools and QuickBooks adapters), Taskade MCP (official 62-tool workspace MCP, hosted OAuth 401-verified), schemagate MCP (identity-scoped schema selection for text-to-SQL), SQL Server MCP (multi-instance DBA console, npm v3.0.0) and TrendPulse MCP (16-tool Google News and Trends research). Prior-sweep dispositions respected (Theyond, MCP DB Wizard, TruVerifAI, OpenZiti, Drop2Run, LoadSnap, ZMS, MirrorFly).

### 3 new servers from mcp.so feed + chatmcp/mcpso issues - Sep 11, 2026 (midday cron sweep)

- [RedReplier MCP - Social Lead Monitoring and Reply Drafts for Agents](/hermes/mcp/servers/external/redreplier-mcp)
- [Draxlr MCP - SQL Dashboards and Queries for Agents](/hermes/mcp/servers/external/draxlr-mcp)
- [Coderbuds MCP - Engineering Delivery Metrics for Agents](/hermes/mcp/servers/external/coderbuds-mcp)

Midday sweep sourced from the mcp.so feed (30 server blocks), mcpservers.org /all pages 1-2 via the r.jina.ai reader proxy and chatmcp/mcpso issues #4067-#4070. 3 new business-relevant servers catalogued with guides, all 3 endpoints live-verified over JSON-RPC (401 auth-gated exactly as documented): RedReplier MCP (social lead monitoring with 0-100 lead scoring and saved reply drafts), Draxlr MCP (SQL dashboards, read-only query access and row-level security across 14 databases) and Coderbuds MCP (engineering delivery metrics and change-fit assessment for coding agents).

### VoIPstudio MCP ★★ - September 11, 2026 (docs maintenance)

Backfill guide for a catalog row added August 22: the official VoIPstudio MCP server for call analytics. Agents query recordings, call detail records, live calls and voicemails, with per-user API tokens and the optional CX Addon enriching every recording with transcript, summary, sentiment, action items and a 1-10 CX score. SSE at `mcp.voipstudio.workers.dev/sse` (live 401 auth gate confirmed). No count change - the server was already catalogued; this clears the dead See Also link on the Canarics page. · [Guide →](/hermes/mcp/servers/external/voipstudio-mcp)

### 9 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 11, 2026 (evening cron sweep)

- [GoodLeads MCP - New-Business Leads for Agent Outreach](/hermes/mcp/servers/external/goodleads-mcp)
- [Recordwire MCP - US Business Registry Data for Agents](/hermes/mcp/servers/external/recordwire-mcp)
- [MentionAgent MCP - Publisher Outreach and Backlink Placements for Agents](/hermes/mcp/servers/external/mentionagent-mcp)
- [iHatePosting MCP - Cross-Platform Social Publishing for Agents](/hermes/mcp/servers/external/ihateposting-mcp)
- [LocationLists MCP - US Business Location Datasets for Agents](/hermes/mcp/servers/external/locationlists-mcp)
- [ClauseAI MCP - Startup Legal Document Generation for Agents](/hermes/mcp/servers/external/clauseai-mcp)
- [VerifyAPI MCP - Fact-Checking with Signed Receipts for Agents](/hermes/mcp/servers/external/verifyapi-mcp)
- [Unicorn Screener MCP - Startup Scores and Research Memos for Agents](/hermes/mcp/servers/external/unicorn-screener-mcp)
- [Mobile Text Alerts MCP - Official SMS Sending for Agents](/hermes/mcp/servers/external/mobile-text-alerts-mcp)

Evening sweep sourced from the mcp.so feed (30 server blocks, five fresh names above the midday cutoff), mcpservers.org /all pages 1-2 via the r.jina.ai reader proxy (43 slugs batch-classified) and chatmcp/mcpso issues #4072-#4079. 9 new business-relevant servers catalogued with guides, 7 endpoints live-probed over JSON-RPC: GoodLeads MCP (keyless state-filing leads, 13 tools live-probed, human-completed checkout), Recordwire MCP (7-state registry data and change events, 8 tools live-probed), MentionAgent MCP (publisher outreach and placement threads, 401-verified), iHatePosting MCP (validate-first social publishing, 6 tools live-probed), LocationLists MCP (725 location datasets, 5 tools live-probed), ClauseAI MCP (12 keyless legal templates), VerifyAPI MCP (signed-receipt fact-checking), Unicorn Screener MCP (startup scores and memos, 5 tools live-probed) and Mobile Text Alerts MCP (official SMS, 401-verified).

### 2 new servers from mcp.so feed + mcpservers.org /all - Sep 12, 2026 (morning cron sweep)

- [Pixelesq MCP - Website Management and SEO for Agents](/hermes/mcp/servers/external/pixelesq-mcp)
- [LandLens One MCP - Tamil Nadu Property Due Diligence for Agents](/hermes/mcp/servers/external/landlens-one-mcp)

Morning sweep sourced from the mcp.so feed (30 server blocks) and mcpservers.org /all page 1 via the r.jina.ai reader proxy. 2 new business-relevant servers catalogued with guides, both endpoints live-verified over JSON-RPC (401 auth gates as documented): Pixelesq MCP (official website management with draft-first publishing across 62 tools) and LandLens One MCP (Tamil Nadu property due diligence with cited legal answers and 25 years of registered price history). Also fixed two unquoted source values from the Sep 11 evening sweep (recordwire, clauseai) that the frontmatter gate flagged.

### 3 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 12, 2026 (midday cron sweep)

- [B2B Creators MCP - LinkedIn Content Across Every Team Profile](/hermes/mcp/servers/external/b2b-creators-mcp)
- [CraftStory MCP - Talking-Avatar and UGC Video Generation for Agents](/hermes/mcp/servers/external/craftstory-mcp)
- [InstantReply MCP - Instagram, WhatsApp and Messenger Inbox for Agents](/hermes/mcp/servers/external/instantreply-mcp)

Midday sweep sourced from the mcp.so feed (30 server blocks), mcpservers.org /all page 1 via the r.jina.ai reader proxy (26 slugs batch-classified) and chatmcp/mcpso issues #4083-#4085. 3 new business-relevant servers catalogued with guides: B2B Creators MCP (multi-profile LinkedIn content operations with client approval links and LinkedIn Ads reporting; endpoint live-probed, 401 auth gate), CraftStory MCP (talking-avatar and UGC video generation, ten documented tools, npm and MIT repo verified) and InstantReply MCP (Instagram, WhatsApp and Messenger inbox, 29 annotated tools and 11 prompts; npm verified).

### 1 new server from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 12, 2026 (midday supplement)

- [FormLM MCP - AI Form and Assessment Building for Agents](/hermes/mcp/servers/external/formlm-mcp)

Midday supplement sourced from the mcp.so feed (16 server blocks), mcpservers.org /all page 1 via the r.jina.ai reader proxy and chatmcp/mcpso issue #4086. 1 new business-relevant server catalogued with a guide: FormLM MCP (natural-language form, quiz and assessment app builder with 6 MCP tools and 6 SKILL.md resources, npm @formlm/cli verified).

### 7 new servers from mcp.so feed + mcpservers.org /all - Sep 12, 2026 (night cron sweep)

- [Attensira MCP - AI-Search Visibility Data for Agents](/hermes/mcp/servers/external/attensira-mcp)
- [StayingAPI MCP - Cross-OTA Accommodation Data for Agents](/hermes/mcp/servers/external/stayingapi-mcp)
- [stocks.team MCP - Point-in-Time SEC Filing Facts for Agents](/hermes/mcp/servers/external/stocks-team-mcp)
- [0xinsider MCP - Polymarket Trader Analytics for Agents](/hermes/mcp/servers/external/0xinsider-mcp)
- [aiworker-data MCP - x402 Pay-Per-Call Market Data for Agents](/hermes/mcp/servers/external/aiworker-data-mcp)
- [moysklad-mcp-ru - MoySklad ERP Access for AI Agents](/hermes/mcp/servers/external/moysklad-mcp-ru)
- [upCampo MCP - Farm Management Data for AI Agents](/hermes/mcp/servers/external/upcampo-mcp)

Night sweep sourced from the mcp.so feed (30 server blocks), the mcp.so homepage recentServers (all repeats) and a fresh mcpservers.org /all page-1 crawl (00:05 UTC) via the r.jina.ai reader proxy. 7 new business-relevant servers catalogued with guides: Attensira MCP (33-tool AI-search visibility, vendor-documented tool names), StayingAPI MCP (7 documented read-only tools, OAuth 2.1 PKCE), stocks.team MCP (47 OpenAPI operations, local MCP adapter), 0xinsider MCP (57 operations from the published OpenAPI contract), aiworker-data MCP (20 tools live-probed over JSON-RPC, x402 pay-per-call), moysklad-mcp-ru (32 tools, MIT repo pushed 2026-09-12) and upCampo MCP (capability-level, permission-mapped themes). chatmcp/mcpso issues #4087-#4089 reviewed and disposed.

### 6 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 14, 2026 (midday cron sweep)

- [Statable MCP - Cookieless Web Analytics for Agents](/hermes/mcp/servers/external/statable-mcp)
- [Day Off MCP - PTO and Time Tracking for Agents](/hermes/mcp/servers/external/day-off-mcp)
- [Gambot MCP - WhatsApp Business Messaging and CRM for Agents](/hermes/mcp/servers/external/gambot-mcp)
- [Radicado Uno MCP - Colombian Company Due Diligence for Agents](/hermes/mcp/servers/external/radicado-uno-mcp)
- [Statiko MCP - Telegram Channel Intelligence for Agents](/hermes/mcp/servers/external/statiko-mcp)
- [Hilead MCP - Signal-Based B2B Prospecting for Agents](/hermes/mcp/servers/external/hilead-mcp)

First sweep after the Sep 13-14 network outage. Midday sweep sourced from the mcp.so feed (30 server blocks via the r.jina.ai reader proxy), chatmcp/mcpso issues #4090-#4134 and a fresh mcpservers.org /all page-1 crawl, 6 new business-relevant servers catalogued with guides: Statable MCP (25-tool EU cookieless web analytics, 401-verified endpoint), Day Off MCP (PTO and time tracking, 401-verified), Gambot MCP (77-tool WhatsApp Business messaging and CRM, npm verified), Radicado Uno MCP (Colombian company due diligence, 6 tools, 401-verified), Statiko MCP (Telegram channel intelligence, 10 read-only tools, open initialize) and Hilead MCP (signal-based B2B prospecting, 401-verified).

### 9 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 14, 2026 (evening cron sweep)

- [Helio MCP - Governance Proxy for AI Agent Tool Calls](/hermes/mcp/servers/external/helio-mcp)
- [geolint MCP - AI Search Readiness Linter for Websites](/hermes/mcp/servers/external/geolint-mcp)
- [Serp Sidekick MCP - Live SEO and AI-Visibility Data for AI Assistants](/hermes/mcp/servers/external/serp-sidekick-mcp)
- [Prism MCP - Contract Deadline Reader for AI Agents](/hermes/mcp/servers/external/prism-mcp)
- [Nebelus MCP - Governed Agent Building for Regulated Industries](/hermes/mcp/servers/external/nebelus-mcp)
- [CherryShot MCP - Product Photography and Video Ads for Agents](/hermes/mcp/servers/external/cherryshot-mcp)
- [Foliyo MCP - Branded Client Reports and Proposals for Agents](/hermes/mcp/servers/external/foliyo-mcp)
- [Convert.Online MCP - File Conversion for AI Assistants](/hermes/mcp/servers/external/convert-online-mcp)
- [RankJot MCP - Real Google Rankings for AI Assistants](/hermes/mcp/servers/external/rankjot-mcp)

Evening sweep sourced from the mcp.so feed (30 server blocks via the r.jina.ai reader proxy), chatmcp/mcpso issues #4135-#4139 (fresh window past the midday cutoff at #4134), the mcp.so homepage recentServers and a fresh mcpservers.org /all page-1 crawl. 9 new business-relevant servers catalogued with guides: Helio MCP (open-source governance proxy for agent tool calls - policy rules, budgets, approvals and a hash-backed audit trail, Apache-2.0, npm @gethelio/proxy 0.14.0 verified), geolint MCP (AI-search readiness linter with 51 rules and 51 crawler tokens, stdio MCP mode, MIT, npm 0.3.2 verified), Serp Sidekick MCP (15 tools of live SEO and AI-visibility data over OAuth, 401-verified), Prism MCP (contract deadline reader, 8 tools, every deadline with consequence and source sentence, 401-verified), Nebelus MCP (~48 tools for governed agent building in regulated industries, EU/KSA residency, 401-verified), CherryShot MCP (product photography and video ads from one photo, 6 tools, 401-verified), Foliyo MCP (branded client reports and proposals with stable share links and PIN gates, 401-verified), Convert.Online MCP (file conversion across 400+ formats, 5 tools, official MCP registry entry) and RankJot MCP (real Google rankings in one tool, free tier with 25 lookups a month, PyPI rankjot-mcp 0.1.0 verified). WhatsMCP, Vivu, Nano Studio Pro, Liner, Featureflip, ProxyCove and other dev/novelty classes logged as identified-not-catalogued.

### 8 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Sep 15, 2026 (morning cron sweep)

- [AIsa MCP - One Key for 950+ Data APIs for AI Agents](/hermes/mcp/servers/external/aisa-mcp)
- [Aard MCP - Macroeconomic Data from 170+ Official Publishers](/hermes/mcp/servers/external/aard-mcp)
- [Checkout Page MCP - Stripe Payments, Subscriptions and Tickets for AI Agents](/hermes/mcp/servers/external/checkout-page-mcp)
- [Cite42 MCP - AI Search Visibility Tracking for AI Agents](/hermes/mcp/servers/external/cite42-mcp)
- [Umami MCP - Official Website Analytics for AI Agents](/hermes/mcp/servers/external/umami-mcp)
- [Get Ads MCP - 388 Ad Platform Tools for AI Agents](/hermes/mcp/servers/external/get-ads-mcp)
- [Wrenda MCP - Edge AI-Visibility Optimization for Websites](/hermes/mcp/servers/external/wrenda-mcp)
- [WhatsMCP MCP - Real WhatsApp Numbers for AI Agents](/hermes/mcp/servers/external/whatsmcp-mcp)

Morning sweep sourced from the mcp.so feed (30 server blocks via the r.jina.ai reader proxy), chatmcp/mcpso issues #4140-#4147 and mcpservers.org /all pages 1-3 via the r.jina.ai reader proxy. 8 new business-relevant servers catalogued with guides: AIsa MCP (950+ data APIs behind one OAuth key with five routing tools and a max_price_usd cap), Aard MCP (macroeconomic data from 170+ official publishers with provenance), Checkout Page MCP (40-tool Stripe-native commerce server), Cite42 MCP (26-tool AI visibility tracker across five answer engines), Umami MCP (official 23-tool read-only analytics server), Get Ads MCP (388 tools across 9 ad sources with confirm-gated writes), Wrenda MCP (per-domain edge MCP with AI citation tracking) and WhatsMCP MCP (WhatsApp numbers for agents, re-check promoted from the Sep 14 evening disposition). Benchmark fixtures, share-link utilities, dev utilities and prior dispositions logged as identified-not-catalogued.

### 6 new servers from mcp.so feed + chatmcp/mcpso issues - Sep 15, 2026 (midday cron sweep)

- [Zenith MCP - Live European Bank Data for Agents](/hermes/mcp/servers/external/zenith-mcp)
- [Glasser MCP - Pay-Per-Use Data APIs for AI Agents](/hermes/mcp/servers/external/glasser-mcp)
- [AurasPay Merchant MCP - Payment Review and Links for AI Agents](/hermes/mcp/servers/external/auraspay-mcp)
- [CoDesign MCP - Editable Design Engine for AI Agents](/hermes/mcp/servers/external/codesign-mcp)
- [StoryStudio MCP - AI Film and Media Studio in Your Agent](/hermes/mcp/servers/external/storystudio-mcp)
- [Litescrape MCP - Keyless Google, Bing and Maps Search for Agents](/hermes/mcp/servers/external/litescrape-mcp)

Midday sweep sourced from the mcp.so feed (fresh blocks past the 10:13Z morning cutoff), chatmcp/mcpso issues #4148-#4153 and an mcpservers.org /all pages 1-3 re-check via the r.jina.ai reader proxy. 6 new business-relevant servers catalogued with guides: Zenith MCP (PSD2 bank sync for European bookkeeping, read-only, 401-verified), Glasser MCP (pay-per-use data APIs with inspect-before-run pricing, 401-verified), AurasPay Merchant MCP (scoped payment reads and review-gated payment links, 401-verified), CoDesign MCP (editable design engine via IMG.LY CE.SDK, npx stdio), StoryStudio MCP (image/video/voice/music studio with character consistency, 401-verified) and Litescrape MCP (keyless Google/Bing/DuckDuckGo/Maps search, npm 0.1.1). tillbooks, toolc, Agent Margin Router, a benchmark fixture and the /all repeat set logged as identified-not-catalogued.

### 1 new server from chatmcp/mcpso issue #4156 - Sep 15, 2026 (midday supplement)

- [ContHunt MCP - Viral Short-Form Content Research for AI Agents](/hermes/mcp/servers/external/conthunt-mcp/)

Midday supplement sourced from the mcp.so feed (27 server blocks, direct fetch) and chatmcp/mcpso issues #4154-#4157 (fresh window past the midday cutoff at #4153). 1 new business-relevant server catalogued with a guide: ContHunt MCP (viral short-form content research across TikTok, Instagram Reels, YouTube Shorts and LinkedIn with a deep research agent, Hook Score and Virality Index metrics, and Niche Hunter topic discovery; endpoint 401-verified). Phoenix Zero #4154 and HostDeFi #4155 (crypto class), a benchmark fixture #4157, and the feed plus /all repeat set logged as identified-not-catalogued.

### 22 new servers from mcp.so feed + mcpservers.org /all pages 1-3 - Sep 27, 2026 (evening sweep)

- [Warmerly MCP - Cold Email and B2B Leads for AI Agents](/hermes/mcp/servers/external/warmerly-mcp)
- [HarborRank MCP - Live SEO Data for AI Agents](/hermes/mcp/servers/external/harborrank-mcp)
- [seodraft MCP - Drafted SEO Content with Rule Checks](/hermes/mcp/servers/external/seodraft-mcp)
- [Shipwork SEO Checks - Keyless Technical SEO Audits for Agents](/hermes/mcp/servers/external/shipwork-mcp)
- [Deeplead MCP - Verified B2B Contacts for AI Agents](/hermes/mcp/servers/external/deeplead-mcp)
- [Sendsets MCP - Programmable Cold Email for AI Agents](/hermes/mcp/servers/external/sendsets-mcp)
- [ContentStudio MCP Server - Social Publishing with Approvals for Agencies](/hermes/mcp/servers/external/contentstudio-mcp)
- [Go Rocket MCP - URL to AI Video Ads](/hermes/mcp/servers/external/go-rocket-mcp)
- [Gloom MCP - Bloomberg-Style Financial Terminal for AI Agents](/hermes/mcp/servers/external/gloom-mcp)
- [DeepLedger MCP - QuickBooks Online for AI Agents](/hermes/mcp/servers/external/deepledger-mcp)
- [Handl MCP - Billing Operations for Small Agencies](/hermes/mcp/servers/external/handl-mcp)
- [Stackcut MCP - SaaS Cost Reduction for AI Agents](/hermes/mcp/servers/external/stackcut-mcp)
- [PaperOffice AI MCP - Headless Document Management for Agents](/hermes/mcp/servers/external/paperoffice-mcp)
- [Databar.ai MCP - B2B Data Enrichment for AI Agents](/hermes/mcp/servers/external/databar-mcp)
- [Tyton MCP - Meta Pixel and Conversions API Audits](/hermes/mcp/servers/external/tyton-mcp)
- [Sunglasses MCP - Local Input Firewall for AI Agents](/hermes/mcp/servers/external/sunglasses-mcp)
- [StartupPerks MCP - Startup Credits and Perks Database](/hermes/mcp/servers/external/startupperks-mcp)
- [Odichat MCP - WhatsApp, Instagram and Facebook Inbox for Agents](/hermes/mcp/servers/external/odichat-mcp)
- [Userport MCP - Support Inbox and Outbound Messaging for SaaS](/hermes/mcp/servers/external/userport-mcp)
- [Mnemos MCP - Local-First Meeting Memory](/hermes/mcp/servers/external/mnemos-mcp)
- [ZTDS Data Sanitizer MCP - PII De-Identification for Agents](/hermes/mcp/servers/external/ztds-mcp)
- [MediaFast MCP - Reddit Marketing for AI Agents](/hermes/mcp/servers/external/mediafast-mcp)

Evening sweep sourced from the mcp.so feed (30 server blocks, direct fetch) and mcpservers.org /all pages 1-3 via the r.jina.ai reader proxy. 22 new business-relevant servers catalogued with guides: Warmerly MCP (cold email and B2B leads with OAuth 2.1 and a Free plan), HarborRank MCP (live SEO data with read-only Search Console), seodraft MCP (37-tool SEO drafting with versioned writes), Shipwork SEO Checks (keyless technical SEO API with 24 named checks), Deeplead MCP (verified B2B contacts), Sendsets MCP (programmable cold email with a policy engine), ContentStudio MCP Server (agency social publishing with approvals), Go Rocket MCP (URL-to-video ads), Gloom MCP (Bloomberg-style financial data), DeepLedger MCP (QuickBooks bookkeeping with review tasks), Handl MCP (billing operations), Stackcut MCP (SaaS cost reduction), PaperOffice AI MCP (headless DMS), Databar.ai MCP (100+ provider enrichment), Tyton MCP (Meta Pixel and CAPI audits), Sunglasses MCP (local input firewall), StartupPerks MCP (startup credits), Odichat MCP (Meta messaging inbox), Userport MCP (SaaS support and outbound), Mnemos MCP (meeting memory), ZTDS MCP (PII sanitization) and MediaFast MCP (Reddit marketing). TheLuckyStrike relistings, the vendor demo family, crypto, geo-niche, consumer, dev-infra, agent-infra, thin-listing and sponsor repeat sets logged as identified-not-catalogued.


### 12 new servers from mcp.so feed + mcpservers.org /all page 1 - Sep 28, 2026 (morning sweep)

- [iMario MCP - Synthetic Audience Research for AI Agents](/hermes/mcp/servers/external/imario-mcp)
- [AgileHero MCP - Agile Project Management for AI Agents](/hermes/mcp/servers/external/agilehero-mcp)
- [Faivelo MCP - Business Email for AI Agents](/hermes/mcp/servers/external/faivelo-mcp)
- [Scribase MCP - Hosted Postgres for Coding Agents](/hermes/mcp/servers/external/scribase-mcp)
- [Menivor MCP - AI Video Ads and Reels for Agents](/hermes/mcp/servers/external/menivor-mcp)
- [Audiogram API MCP - Podcast Search and Transcripts](/hermes/mcp/servers/external/audiogramapi-mcp)
- [Cortex MCP - Shared Knowledge Base for Human-Agent Teams](/hermes/mcp/servers/external/cortex-mcp)
- [SkillsInput MCP - AI Career Tools for Job Search](/hermes/mcp/servers/external/skillsinput-mcp)
- [ParrotNotes MCP - Meeting Notes Search for Agents](/hermes/mcp/servers/external/parrotnotes-mcp)
- [AI Layoffs MCP - Open AI Job-Loss Data for Agents](/hermes/mcp/servers/external/ailayoffs-mcp)
- [Cooper Email MCP - Agent Inboxes with OAuth 2.1](/hermes/mcp/servers/external/cooper-email-mcp)
- [Postfleet MCP - Email Infrastructure for AI Agents](/hermes/mcp/servers/external/postfleet-mcp)

### 1 new server from the mcp.so feed - Oct 2, 2026 (morning sweep)

- [SocialAPIs MCP - Facebook and Instagram Data for Agents](/hermes/mcp/servers/external/socialapis-mcp)

Morning sweep sourced from the mcp.so feed (30 server blocks, direct fetch with a browser user agent) and mcpservers.org /all (22 slugs) via the r.jina.ai reader proxy. 1 new business-relevant server catalogued with a guide: SocialAPIs MCP (47 read-only Facebook and Instagram tools covering pages, posts, comments, groups, the Ads Library, Marketplace, profiles, reels and location search, hosted at mcp.socialapis.io/mcp with an API key or local via npx). esimoa, BulkTranscripts, allcams.fm, SayLive, Sooveryn, IBM ELM, Generate Greetings, Desearch, Daski and Stele logged as identified-not-catalogued; every /all slug was a prior-sweep disposition and the rest of the feed were catalogued or disposed repeats.

### 10 new servers from mcpservers.org /all - Oct 2, 2026 (late supplement sweep)

- [Dock MCP - Agent Workspace for Docs and Tables](/hermes/mcp/servers/external/dock-mcp)
- [Leadbay MCP - AI Lead Discovery for Agents](/hermes/mcp/servers/external/leadbay-mcp)
- [SendNow MCP - Trackable Document Sharing for Agents](/hermes/mcp/servers/external/sendnow-mcp)
- [MagicMarkets MCP - Sports Markets for Agents](/hermes/mcp/servers/external/magicmarkets-mcp)
- [Google Tagmanager MCP - GTM Containers for Agents](/hermes/mcp/servers/external/google-tagmanager-mcp)
- [ASOgenic MCP - App Store Optimization for Agents](/hermes/mcp/servers/external/asogenic-mcp)
- [MailSenpai MCP - Email Marketing for Agents](/hermes/mcp/servers/external/mailsenpai-mcp)
- [TwitterXAPI MCP - X Data for Agents](/hermes/mcp/servers/external/twitterxapi-mcp)
- [VeritaHire MCP - Live US Jobs for Agents](/hermes/mcp/servers/external/veritahire-mcp)
- [Versionly MCP - API Change Monitoring for Agents](/hermes/mcp/servers/external/versionly-mcp)

Late supplement sweep sourced from the mcp.so feed (12 server blocks via the r.jina.ai reader proxy) and mcpservers.org /all (30 slugs) via the reader proxy. 10 new business-relevant servers catalogued with guides: Dock MCP (agent workspace), Leadbay MCP (AI lead engine), SendNow MCP (trackable document sharing), MagicMarkets MCP (sports markets), Google Tagmanager MCP (GTM control), ASOgenic MCP (App Store optimization), MailSenpai MCP (email marketing), TwitterXAPI MCP (public X data), VeritaHire MCP (live US jobs) and Versionly MCP (API change monitoring). TidyTools, Talpy Aya, Fazy Deals, Meniscus, clexo, feedback-memory, Jotter, Very Simple Notes, pmndrs docs, AgentBoard, AgentTrust, IureOCR, IureTranscribe, Prompt God, Account Niche Finder, Clayre and Skillfully logged as identified-not-catalogued; the feed was entirely prior dispositions.

### 7 new servers from mcpservers.org /all - Oct 1, 2026 (evening sweep)

- [Median MCP - Read-Only Financial Reporting for Agents](/hermes/mcp/servers/external/median-mcp)
- [Honest Elf MCP - Texas Court E-Filing for Agents](/hermes/mcp/servers/external/honest-elf-mcp)
- [Cold Leads MCP - Contact and Outreach Management for Agents](/hermes/mcp/servers/external/cold-leads-mcp)
- [Worthbase MCP - Net Worth and Portfolio Tracking for Agents](/hermes/mcp/servers/external/worthbase-mcp)
- [BioFlow MCP - Content, Analytics and Publishing for Agents](/hermes/mcp/servers/external/bioflow-mcp)
- [Proposal.biz MCP - Business Documents for Agents](/hermes/mcp/servers/external/proposal-biz-mcp)
- [DoDomain MCP - Domain and DNS Operations for Agents](/hermes/mcp/servers/external/dodomain-mcp)

Evening sweep sourced from the mcp.so feed (30 server blocks via the r.jina.ai reader proxy) and mcpservers.org /all (30 slugs) via the reader proxy. 7 new business-relevant servers catalogued with guides: Median MCP (read-only financial reporting), Honest Elf MCP (Texas court e-filing), Cold Leads MCP (contacts and outreach), Worthbase MCP (net worth and portfolio tracking), BioFlow MCP (content, analytics and publishing), Proposal.biz MCP (business documents) and DoDomain MCP (domain and DNS operations); Tyton MCP was re-confirmed as already catalogued on Sep 27 rather than treated as new. Hermann, SekkeiFlow, upAPI, Postbag, 8B AI, Falcoscan, Notifly and the dev-utility set logged as identified-not-catalogued; the rest of the feed and /all were prior-sweep repeats.

### 3 new servers from mcpservers.org /all - Oct 1, 2026 (midday supplement)

- [eCFR.io MCP - US Federal Regulations for Agents](/hermes/mcp/servers/external/ecfr-io-mcp)
- [Find Your Role First MCP - Job Search for Agents](/hermes/mcp/servers/external/find-your-role-first-mcp)
- [Toffu MCP - AI Marketing Agent for Ad Accounts](/hermes/mcp/servers/external/toffu-mcp)
- [RankOrg MCP - SEO Content Engine for Agents](/hermes/mcp/servers/external/rankorg-mcp)
- [apMZoomAI MCP - Dongdaemun Wholesale Search](/hermes/mcp/servers/external/apmzoomai-mcp)

### 8 new servers from mcp.so and mcpservers.org - Oct 3, 2026 (evening sweep)

- [VoiceMoat MCP - Voice-Matched Social Publishing](/hermes/mcp/servers/external/voicemoat-mcp)
- [PlaceCall MCP - Agent Phone Calls to Real Businesses](/hermes/mcp/servers/external/placecall-mcp)
- [LogNorm MCP - Growth Audit and Agent Backlog](/hermes/mcp/servers/external/lognorm-mcp)
- [Solnk MCP - Publish to Nine Social Platforms](/hermes/mcp/servers/external/solnk-mcp)
- [RestoSignals MCP - Scored Restaurant Opening Leads](/hermes/mcp/servers/external/restosignals-mcp)
- [Thrume MCP - Authorized Recording Evidence](/hermes/mcp/servers/external/thrume-mcp)
- [Staffic MCP - Team Time Tracking and Monitoring](/hermes/mcp/servers/external/staffic-mcp)
- [Twelfth MCP - Read-Only Workspace Access](/hermes/mcp/servers/external/twelfth-mcp)

Evening sweep sourced from the mcp.so /servers listing (60 slugs) and mcpservers.org /all pages 1-3 via the r.jina.ai reader proxy. 8 new business-relevant servers catalogued with guides: VoiceMoat (voice-matched social publishing), PlaceCall (agent phone calls to real businesses), LogNorm (growth audit and agent backlog), Solnk (nine-platform social publishing), RestoSignals (scored restaurant-opening leads), Thrume (authorized recording evidence) and Twelfth (read-only workspace access), plus the Staffic and Twelfth workspace connectors. Magnemo, Ownhand, PeerPush, Agent Verifier, QRSalt, OneFindMe, Kinoify, JANCTION Render and the consumer, regional-language and dev-utility sets logged as identified-not-catalogued; the rest of both surfaces were prior-sweep repeats.

### 8 new servers from mcp.so feed + mcpservers.org /all - Oct 4, 2026 (midday sweep)

- [Zensei MCP - Sector Rotation Data for Agents](/hermes/mcp/servers/external/zensei-mcp)
- [X1 Wealth MCP - Cited Family Office Records](/hermes/mcp/servers/external/x1-wealth-mcp)
- [Adrio MCP - Ad Research and Creative Angles](/hermes/mcp/servers/external/adrio-mcp)
- [PumpGTM MCP - AI SDR Outreach for Agents](/hermes/mcp/servers/external/pumpgtm-mcp)
- [PhoneScreen MCP - AI Hiring and Screening](/hermes/mcp/servers/external/phonescreen-mcp)
- [Listar MCP - Verified B2B Contact Data](/hermes/mcp/servers/external/listar-mcp)
- [LinkIntel MCP - Social Post Performance Evidence](/hermes/mcp/servers/external/linkintel-mcp)
- [RelayPDF MCP - PDF Generation and Extraction](/hermes/mcp/servers/external/relaypdf-mcp)

Midday sweep sourced from the mcp.so /feed (30 server blocks, direct fetch) and mcpservers.org /all pages 1-3 via the r.jina.ai reader proxy. 8 new business-relevant servers catalogued with guides: Zensei (keyless sector-rotation index), X1 Wealth (cited family-office records), Adrio (ad research and creative angles), PumpGTM (AI SDR outreach from your own accounts), PhoneScreen (AI hiring and screening), Listar (verified B2B contact data), LinkIntel (social post performance evidence) and RelayPDF (PDF generate-convert-edit-extract). Everframe, Bitculator, InsumerAPI, Traceable and the consumer, crypto, dev-utility, agent-memory and saturated-class sets logged as identified-not-catalogued; the rest of both surfaces were prior-sweep repeats.

### 2 new servers from mcp.so feed + mcpservers.org /all - Oct 5, 2026 (morning sweep)

- [Vocenya MCP - Business Calls, Leads and Bookings](/hermes/mcp/servers/external/vocenya-mcp)
- [GovContract Radar MCP - Federal Contract Alerts](/hermes/mcp/servers/external/gov-contract-radar-mcp)

Morning sweep sourced from the mcp.so /feed (29 server blocks via the r.jina.ai reader proxy) and mcpservers.org /all page 1 via the reader proxy. 2 new business-relevant servers catalogued with guides: Vocenya MCP (AI receptionist calls, leads, bookings and compliant outbound callbacks) and GovContract Radar MCP (U.S. federal contract opportunities from SAM.gov with NAICS and set-aside filtering). The rest of both surfaces were prior-sweep repeats and holds (ramen, AdLoop Cloud).

### 6 new servers from mcp.so feed + mcpservers.org /all - Oct 5, 2026 (midday sweep)

- [Signal Six MCP - Cited Competitive Intelligence](/hermes/mcp/servers/external/signal-six-mcp)
- [Dataddo Data to AI MCP - Semantic Layer for Business Data](/hermes/mcp/servers/external/dataddo-data-to-ai-mcp)
- [Undercart MCP - Shopify Store Intelligence for Agents](/hermes/mcp/servers/external/undercart-mcp)
- [RouterGrowth MCP - GTM Data and Actions for Agents](/hermes/mcp/servers/external/routergrowth-mcp)
- [SeekAPI MCP - China Supplier Screening for Agents](/hermes/mcp/servers/external/seekapi-mcp)
- [Kapa MCP - Docs and Tickets into an AI Knowledge Base](/hermes/mcp/servers/external/kapa-mcp)

Midday sweep sourced from the mcp.so /feed (30 server blocks, direct TanStack fetch with a reader-proxy cross-check) and mcpservers.org /all pages 1-3 via the r.jina.ai reader proxy. 6 new business-relevant servers catalogued with guides: Signal Six MCP (cited competitor moves with page and date), Dataddo Data to AI MCP (semantic layer over 400+ sources), Undercart MCP (Shopify store intelligence), RouterGrowth MCP (GTM data and actions on one balance), SeekAPI MCP (China supplier screening) and Kapa MCP (docs into a knowledge base). Scribiz, PermitIntel and Mentio logged as identified-not-catalogued on the feed; AdLiftr, BestPrintOnDemand, GovContractScout, Prosyo and the consumer, regional, dev-utility and crypto sets logged on /all; the rest of both surfaces were prior-sweep repeats and holds.

### 5 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Oct 5, 2026 (midday supplement)

- [Accountable MCP - AI Bookkeeping for Startups](/hermes/mcp/servers/external/accountable-mcp)
- [Nearius MCP - Verified Spanish and EU Case Law](/hermes/mcp/servers/external/nearius-mcp)
- [Sitegoalie MCP - WordPress Operations for Agencies](/hermes/mcp/servers/external/sitegoalie-mcp)
- [Plain Freight MCP - China to US Freight Quotes for Agents](/hermes/mcp/servers/external/plainfreight-mcp)
- [ScrapeAtlas MCP - Social Data Access for Agents](/hermes/mcp/servers/external/scrapeatlas-mcp)

Midday supplement sweep sourced from the mcp.so /feed (30 server blocks, direct TanStack fetch) and mcpservers.org /all pages 1-2 via the r.jina.ai reader proxy, plus the fresh chatmcp/mcpso issue window #4735-#4774. 5 new business-relevant servers catalogued with guides: Accountable MCP (AI bookkeeping for startups), Nearius MCP (verified Spanish and EU case law), Sitegoalie MCP (WordPress operations for agencies), Plain Freight MCP (China-to-US freight quotes) and ScrapeAtlas MCP (social data access). Ybug, TicketsData, Bitcoin Stratigraphy, Persuasion Taxonomy, Pethost, cogvault, DayDream, PuckAPI, iphone-use, Synero, TrajectIQ, TableJourney, MachineWitness, sweetai agent-intel, PrivacyScrubber, Verant, SudoWhizzy, Instapath, PostPen, Quiet Stance, NexTool GLPI, Tently, the Turkish regional trio, AcqPath, Pointframe, Verif Entreprise FR, Agent C, Agothe, Zihin, Licitacoes BR and SerpKite logged as identified-not-catalogued; the rest of both surfaces were prior-sweep repeats and holds.

### 8 new servers from mcp.so feed + mcpservers.org /all + chatmcp/mcpso issues - Oct 5, 2026 (evening sweep)

- [looot MCP - One Balance for 2,350 Data APIs](/hermes/mcp/servers/external/looot-mcp)
- [Truthifi MCP - Verified Household Finance Records](/hermes/mcp/servers/external/truthifi-mcp)
- [Debriefing MCP - Competitor Moves with Evidence](/hermes/mcp/servers/external/debriefing-mcp)
- [GovContractScout MCP - State and Local Contracts](/hermes/mcp/servers/external/govcontractscout-mcp)
- [InvoiceParser Pro MCP - Invoice to Excel from Chat](/hermes/mcp/servers/external/invoice-parser-pro-mcp)
- [GumroadDNA MCP - Gumroad Store Operations](/hermes/mcp/servers/external/gumroad-dna-mcp)
- [TheDeskMonitor MCP - Workforce Analytics from Chat](/hermes/mcp/servers/external/thedeskmonitor-mcp)
- [Revup MCP - Promotions, Forms and Giveaways](/hermes/mcp/servers/external/revup-mcp)

Evening sweep sourced from the mcp.so /feed (29 server blocks, direct TanStack fetch), mcpservers.org /all pages 1-3 via the r.jina.ai reader proxy, and the fresh chatmcp/mcpso issue window #4776-#4795. 8 new business-relevant servers catalogued with guides: looot MCP (one balance for 2,350 data APIs), Truthifi MCP (verified household finance records), Debriefing MCP (competitor moves with evidence), GovContractScout MCP (US state and local contracts), InvoiceParser Pro MCP (invoice to spreadsheet with math checks), GumroadDNA MCP (Gumroad store operations), TheDeskMonitor MCP (workforce analytics from chat) and Revup MCP (promotions, forms and giveaways). Held or skipped: heard, AI Website Auditor, Prop Firm Rules, WhipScribe, IceShore, Mekler AI, GSC Search Insights, Limurse, AI for Database, BuzzSearch, Cogram, Subastech, PageWire, WebLoom, Rocuronium, Playwright E2E, OnArrival, SaaS RFP, ViralDecoder, PostOnce, Slop Store and the remaining dev-utility, consumer, crypto and prior-disposition sets; the rest of all three surfaces were prior-sweep repeats and holds.

Morning sweep sourced from the mcp.so feed (30 server blocks, direct fetch) and mcpservers.org /all page 1 via the r.jina.ai reader proxy.
Midday supplement sourced from the mcp.so feed (30 server blocks via the r.jina.ai reader proxy) and mcpservers.org /all (30 slugs) via the reader proxy. 3 new business-relevant servers catalogued with guides: eCFR.io MCP (US federal regulations with citations), Find Your Role First MCP (job search across 13,000+ career sites) and apMZoomAI MCP (Dongdaemun wholesale market search). FL Studio MCP, Scentrev MCP and THC Open Mindfulness MCP logged as identified-not-catalogued; the rest of the feed and /all were prior-sweep repeats.

Morning sweep sourced from the mcp.so feed (30 server blocks, direct fetch) and mcpservers.org /all page 1 via the r.jina.ai reader proxy. 12 new business-relevant servers catalogued with guides: iMario MCP (synthetic audience research), AgileHero MCP (agile project management, Sep 27 backlog promoted), Cortex MCP (shared knowledge base), Faivelo MCP (business email, Sep 27 backlog promoted), Cooper Email MCP (agent inboxes with OAuth 2.1), Postfleet MCP (email infrastructure with injection screening), Scribase MCP (hosted Postgres with RLS proofs), AI Layoffs MCP (open job-loss data), Audiogram API MCP (podcast search), Menivor MCP (video ads with cost quotes), ParrotNotes MCP (meeting notes search) and SkillsInput MCP (career tools). Crypto, geo-niche, dev-utility, local-personal and repeat sets logged as identified-not-catalogued.

### 2 new servers from mcp.so feed - Sep 28, 2026 (midday sweep)

- [Uxia MCP - AI User Testing and UX Research](/hermes/mcp/servers/external/uxia-mcp)
- [Selfstorming MCP - Marketing Libraries and Ideation](/hermes/mcp/servers/external/selfstorming-mcp)

Midday sweep sourced from the mcp.so feed (30 server blocks, direct fetch) and mcpservers.org /all page 1 via the r.jina.ai reader proxy. 2 new business-relevant servers catalogued with guides: Uxia MCP (AI-simulated usability testing with OAuth PKCE) and Selfstorming MCP (curated marketing libraries and ideation). TinyFish and Texas RRC Wellbore Intelligence logged as identified-not-catalogued; the rest of the feed and /all page 1 were Sep 27 evening and Sep 28 morning repeats.

### 1 new server from the mcp.so homepage - Sep 28, 2026 (evening sweep)

- [AffiliateSpy MCP - Competitor Creator Discovery for Agents](/hermes/mcp/servers/external/affiliatespy-mcp)

Evening sweep sourced from the mcp.so homepage (New arrivals, Featured servers and Trending this week, direct fetch) and mcpservers.org /all page 1 via the r.jina.ai reader proxy. 1 new business-relevant server catalogued with a guide: AffiliateSpy MCP (competitor creator and affiliate discovery with 32 tools, OAuth 2.1 or Bearer key, confirm-gated Autopilot). AOI Environmental Intelligence (niche environmental vertical) and Kin (code-graph dev infra, prior skip respected) logged as identified-not-catalogued; the rest of the homepage and /all page 1 were prior sweeps' catalogued or disposed repeats.

## Previously unlinked pages (added 2026-10-06)

Linked from this index so the pages are reachable by crawl.

### External MCP server guides

- [1ClickReport MCP Server Integration Guide](/hermes/mcp/servers/external/1clickreport-mcp)
- [AIS Memory MCP - CorpusIQ Docs](/hermes/mcp/servers/external/ais-memory-mcp)
- [Altronis MCP - Singapore AI Consulting Access](/hermes/mcp/servers/external/altronis-mcp)
- [Argus Testing MCP - Autonomous QA for Web & macOS](/hermes/mcp/servers/external/argus-testing-mcp)
- [BDE Score MCP - Multi-Factor Stock Scoring API for AI](/hermes/mcp/servers/external/bde-score-mcp)
- [BuiltWith MCP Server Integration Guide](/hermes/mcp/servers/external/builtwith-mcp)
- [EU Trade Explorer MCP - European Trade & Industrial Data](/hermes/mcp/servers/external/eu-trade-explorer-mcp)
- [Engram MCP - Git-Backed Shared Memory Dashboard for AI](/hermes/mcp/servers/external/engram-mcp)
- [Fixou MCP - French Tradespeople Quote Requests](/hermes/mcp/servers/external/fixou-mcp)
- [FreshBooks MCP Server Integration Guide](/hermes/mcp/servers/external/freshbooks-mcp)
- [Index One MCP - CorpusIQ Docs - CorpusIQ Docs](/hermes/mcp/servers/external/indexone-mcp)
- [Intelligent Growth MCP - Product Marketing AI for](/hermes/mcp/servers/external/intelligent-growth-mcp)
- [KPI Depot MCP Server Integration Guide](/hermes/mcp/servers/external/kpidepot-mcp)
- [KoreanAds MCP - Korean Advertising Plans](/hermes/mcp/servers/external/koreanads-mcp)
- [Linksee Memory MCP - 6-Layer Cross-Agent Memory with](/hermes/mcp/servers/external/linksee-memory)
- [MCP Server Scan - July 23, 2026](/hermes/mcp/servers/external/scan-results-2026-07-23)
- [MartinLoop MCP - CorpusIQ Docs](/hermes/mcp/servers/external/martinloop-mcp)
- [Outstand MCP - CorpusIQ Docs - CorpusIQ Docs](/hermes/mcp/servers/external/outstand-mcp)
- [Stock Trade Finance MCP - Real-Time Market Data via](/hermes/mcp/servers/external/stock-trade-finance-mcp)
- [Taplio MCP - LinkedIn Management from AI Agents](/hermes/mcp/servers/external/taplio-mcp)
- [TaskerArmy Agent MCP - Shopify Optimization Tasks](/hermes/mcp/servers/external/taskerarmy-agent-mcp)
- [UXON AI MCP - AI-Powered Landing Page Creation for](/hermes/mcp/servers/external/uxon-ai-mcp)
- [Veezee MCP - LinkedIn, Reddit, and X Data for AI Agents](/hermes/mcp/servers/external/veezee-mcp)
- [dokumendiregister MCP - Estonian Public Document Search](/hermes/mcp/servers/external/dokumendiregister-mcp)
- [iGaming Tools MCP - Gaming Industry Reference Data](/hermes/mcp/servers/external/igaming-tools-mcp)
- [twocents MCP - Human Feedback Loop for AI Agents](/hermes/mcp/servers/external/twocents-mcp)
- [Azquo MCP - Audited Shared Memory for AI Agents](/hermes/mcp/servers/external/azquo-mcp/)
- [New Term Radar MCP - New Names Before Keyword Tools](/hermes/mcp/servers/external/new-term-radar/)
- [GLP Audit Proxy MCP - Tamper-Evident Tool-Call Trail](/hermes/mcp/servers/external/mcp-glp-audit-proxy/)
- [Creavores AEO Audit MCP - Page-Level AEO Scoring](/hermes/mcp/servers/external/creavores-aeo-mcp/)
- [fynk MCP - Contract Lifecycle Management for Agents](/hermes/mcp/servers/external/fynk-mcp/)
- [ReportGem MCP - 16 Million Investment Bank Reports](/hermes/mcp/servers/external/reportgem-mcp/)
- [MuniSpot MCP - Municipal Financial Statements for Agents](/hermes/mcp/servers/external/munispot-mcp/)
- [XposedOrNot MCP - Breach Intelligence by Domain](/hermes/mcp/servers/external/xposedornot-mcp/)

- [Tenantback MCP - CAM Reconciliation Audit](/hermes/mcp/servers/external/tenantback-mcp/)
- [PageToVid MCP - Website to Narrated Video](/hermes/mcp/servers/external/pagetovid-mcp/)
- [Zip-Codes.com MCP - US ZIP and Address Data](/hermes/mcp/servers/external/zip-codes-mcp/)
- [Privatrak MCP - Product Analytics With Undo](/hermes/mcp/servers/external/privatrak-mcp/)

- [Next Everything MCP - BOM Pricing and Ordering for Builds](/hermes/mcp/servers/external/nexteverything-mcp/)
- [AIS Trail MCP - Live Vessel Positions and Port Calls](/hermes/mcp/servers/external/aistrail-mcp/)
- [ViewsBase MCP - Creator Payouts for Clipping Campaigns](/hermes/mcp/servers/external/viewsbase-mcp/)
- [UXArmy MCP - Run User Research From the Assistant](/hermes/mcp/servers/external/uxarmy-mcp/)

- [Shopify Speed Check MCP - Store Speed and Plan Fees](/hermes/mcp/servers/external/shopify-speed-check-mcp/)
- [IQFluence MCP - Creator Vetting and Media Plans](/hermes/mcp/servers/external/iqfluence-mcp/)

- [UniPost MCP - LinkedIn and X Publishing With Approval](/hermes/mcp/servers/external/unipost-mcp/)
- [Agents Handbook MCP - Tested Playbooks Before the Run](/hermes/mcp/servers/external/agents-handbook-mcp/)

- [DrUrls MCP - SEO Audit With Fixes and Indexability](/hermes/mcp/servers/external/drurls-mcp/)
- [Ruzora MCP - LATAM Engineering Hire With Compliance](/hermes/mcp/servers/external/ruzora-mcp/)
- [JENNi MCP - Local Shelf Availability and Same-Day Checkout](/hermes/mcp/servers/external/jenni-mcp/)

- [Summer MCP - Support Cases Your Agent Can Work](/hermes/mcp/servers/external/summer-mcp/)
- [disclosedby MCP - Dated Subprocessor Lists for Agents](/hermes/mcp/servers/external/disclosedby-mcp/)
- [CNC Compass MCP - Sourcing Suppliers From a Brief](/hermes/mcp/servers/external/cnc-compass-mcp/)

- [Muvia BI MCP - Governed Data Platform for Agents](/hermes/mcp/servers/external/muvia-bi-mcp/)

- [Adrails MCP - Ad Spend Reconciled to Real Revenue](/hermes/mcp/servers/external/adrails-mcp/)

- [3Dsellers MCP - Six Marketplaces, 150+ Tools](/hermes/mcp/servers/external/3dsellers-mcp/)
- [ClosedLoop AI MCP - Customer Evidence, Ranked](/hermes/mcp/servers/external/closedloop-ai-mcp/)
- [RevClamp MCP - Stripe Revenue Leakage and Chargeback Proof](/hermes/mcp/servers/external/revclamp-mcp/)
- [how.is MCP - Domain Trust and Email Auth Checks](/hermes/mcp/servers/external/how-is-mcp/)
- [Leadpages MCP - Pages, Sites, Blogs and Ads by OAuth](/hermes/mcp/servers/external/leadpages-mcp/)
- [More AI Fortnox MCP - Swedish Books, Approved Writes](/hermes/mcp/servers/external/more-ai-fortnox-mcp/)

- [CitedBy MCP - Whether AI Assistants Can Find and Cite a Page](/hermes/mcp/servers/external/citedby-mcp/)
- [Adspy MCP - Competitor Ad Creative Research in the Assistant](/hermes/mcp/servers/external/adspy-mcp/)
- [GBPly MCP - Google Business Profile With Approval Gates](/hermes/mcp/servers/external/gbply-mcp/)

- [POD Benchmark MCP - Print-on-Demand Supplier Costs](/hermes/mcp/servers/external/podbenchmark-mcp/)
- [GPU Finder MCP - Live Cloud GPU Prices and Stock](/hermes/mcp/servers/external/gpufinder-mcp/)
- [ChargingNear.me MCP - US EV Charging Station Data](/hermes/mcp/servers/external/chargingnear-mcp/)

- [PickFu MCP - Consumer Research Panels an Assistant Can Run](/hermes/mcp/servers/external/pickfu-mcp/)
- [AXL MCP - Courses, CRM, Checkout and Email Behind One Agent Surface](/hermes/mcp/servers/external/axl-mcp/)
- [Customermates MCP - An Open-Source CRM an Assistant Can Operate](/hermes/mcp/servers/external/customermates-mcp/)
- [Rus.sh MCP - Short Links, QR Codes and Click Analytics in the Assistant](/hermes/mcp/servers/external/rus-sh-mcp/)
- [App Store Connect MCP - Sales, Proceeds, Reviews and Releases From Apple's Own API](/hermes/mcp/servers/external/app-store-connect-mcp/)

- [Reachkit MCP - Cold Email Campaigns an Assistant Can Run](/hermes/mcp/servers/external/reachkit-mcp/)
- [Zovo MCP Servers - 58 Back-Office Servers for Small Business](/hermes/mcp/servers/external/zovo-mcp-servers/)
- [Veyra MCP - Spend Limits for an Agent That Can Pay](/hermes/mcp/servers/external/veyra-mcp/)
- [PR-CY MCP - 69 SEO Tools, Search Console and Yandex](/hermes/mcp/servers/external/pr-cy-mcp/)
- [Ad Library Intelligence MCP - Competitor Ads on Demand](/hermes/mcp/servers/external/ad-library-intelligence-mcp/)
- [CommentKeyword MCP - Instagram Comment-to-DM Automations](/hermes/mcp/servers/external/commentkeyword-mcp/)

- [FlipProfit MCP - Marketplace Fees to the Cent](/hermes/mcp/servers/external/fliprofit-mcp/)
- [Seller Profit Doctor MCP - Storefront Profit Math](/hermes/mcp/servers/external/seller-profit-doctor-mcp/)
- [SpendQuery MCP - Federal Contract Data for Agents](/hermes/mcp/servers/external/spendquery-mcp/)
- [BugHerd MCP - Client Feedback Inside the Editor](/hermes/mcp/servers/external/bugherd-mcp/)
- [byondr Receipts MCP - Receipts to Checked CSV](/hermes/mcp/servers/external/byondr-receipts-mcp/)
- [WatchCron MCP - Know When a Job Stops Reporting](/hermes/mcp/servers/external/watchcron-mcp/)

- [TradingAgentStack MCP - Who Places the Order](/hermes/mcp/servers/external/tradingagentstack-mcp/)
- [Postbye MCP - How to Cancel Any Subscription](/hermes/mcp/servers/external/postbye-mcp/)

- [Crevio MCP - Delegate Business Work to an Agent](/hermes/mcp/servers/external/crevio-mcp/)
- [SEO Audit Console MCP - 143 Checks on Your Own Data](/hermes/mcp/servers/external/seo-audit-console-mcp/)
- [dotTide MCP - Read Only Numbers for Every Site](/hermes/mcp/servers/external/dottide-mcp/)
- [AEO Engine MCP - How AI Engines Describe a Site](/hermes/mcp/servers/external/aeo-engine-mcp/)
- [AhaSend MCP - Transactional Email From an Agent](/hermes/mcp/servers/external/ahasend-mcp/)

- [Emailit MCP - Send, Deliver and Debug Email From Chat](/hermes/mcp/servers/external/emailit-mcp/)
- [LeadSync MCP - Meta Lead Ads Into Your CRM From Chat](/hermes/mcp/servers/external/leadsync-mcp/)
- [Terebyte MCP - One Encrypted Room for an Agent](/hermes/mcp/servers/external/terebyte-mcp/)
- [Bannerify MCP - Render Templates Into Images and PDFs](/hermes/mcp/servers/external/bannerify-mcp/)
- [GhostPaw Email MCP - An IMAP Mailbox for an Agent](/hermes/mcp/servers/external/ghostpaw-email-mcp/)
- [Mnemosyne MCP - Memory That Retires What It Replaced](/hermes/mcp/servers/external/mnemosyne-mcp/)
- [NexaLayer MCP - Proxy Sessions That Cap Their Spend](/hermes/mcp/servers/external/nexalayer-mcp/)

- [PtData MCP - Fundamentals as They Were Known](/hermes/mcp/servers/external/ptdata-mcp/)
- [SpyWinAds MCP - The Real Age of a Video Ad](/hermes/mcp/servers/external/spywinads-mcp/)
- [Stratum Shifts MCP - Next Week's Rota in Chat](/hermes/mcp/servers/external/stratum-shifts-mcp/)
- [BriefPanel MCP - Watch a Page and Read the Field](/hermes/mcp/servers/external/briefpanel-mcp/)
- [Pitstop MCP - Nothing Leaves Without a Yes](/hermes/mcp/servers/external/pitstop-mcp/)
- [Cobra MCP - Ecuador SRI Invoices From Chat](/hermes/mcp/servers/external/cobra-mcp/)
- [micm.mx MCP - Spanish Posts With a Confirm Step](/hermes/mcp/servers/external/micm-mx-mcp/)

- [Sprouts Data MCP - Business Corpus in Any Client](/hermes/mcp/servers/external/sprouts-data-mcp/)
- [Hustle Got Real MCP - Dropshipping in Plain Chat](/hermes/mcp/servers/external/hustle-got-real-mcp/)
- [Store Canary MCP - WooCommerce Store Health Check](/hermes/mcp/servers/external/store-canary-mcp/)

- [Tuqui MCP - Odoo in Chat, Read-Only by Default](/hermes/mcp/servers/external/tuqui-odoo-mcp/)
- [MarketPrint MCP - Print on Demand to Your Store](/hermes/mcp/servers/external/marketprint-print-on-demand/)
- [Casus MCP - French Tax and Legal Corpus in Chat](/hermes/mcp/servers/external/casus-mcp/)
- [Spark Inventory MCP - Stock, Forecasts and Draft POs](/hermes/mcp/servers/external/spark-inventory-mcp/)
- [offprompt MCP - API Keys That Never Enter the Chat](/hermes/mcp/servers/external/offprompt-mcp/)

- [RenewRoster MCP - Domain and SSL Renewal Roster](/hermes/mcp/servers/external/renewroster-mcp/)
- [kosa8 MCP - Sealed microVMs You Can Rewind](/hermes/mcp/servers/external/kosa8-mcp/)

- [HandbookHub MCP - Employee Handbooks in Chat](/hermes/mcp/servers/external/handbookhub-mcp/)
- [PagoFix MCP - EU Late-Payment Interest Drafts](/hermes/mcp/servers/external/pagofix-mcp/)
- [Fonciq MCP - Quebec Flood Zones and Land Registry](/hermes/mcp/servers/external/fonciq-mcp/)

- [Sellfy MCP - Store Operations Inside the Chat](/hermes/mcp/servers/external/sellfy-mcp/)
- [ZplFlow MCP - Thermal Label Streams for Agents](/hermes/mcp/servers/external/zplflow-mcp/)
- [Basis MCP - The Excel Engine an Agent Can Audit](/hermes/mcp/servers/external/basis-mcp/)
- [CarbonMeld MCP - Carbon Credits From Their Documents](/hermes/mcp/servers/external/carbonmeld-mcp/)
- [SumOffice MCP - Edit the Real xlsm and Get It Back](/hermes/mcp/servers/external/sumoffice-mcp/)
- [DutyKit MCP - The Compliance Gate Before an Agent Acts](/hermes/mcp/servers/external/dutykit-mcp/)
- [Marsell MCP - The AI Marketer That Hires Your Agent](/hermes/mcp/servers/external/marsell-mcp/)
- [Worth Leaving MCP - Walk-Away Math for Unvested Equity](/hermes/mcp/servers/external/worth-leaving-mcp/)
- [Vericto MCP - SQL Guardrails Before the Query Runs](/hermes/mcp/servers/external/vericto-mcp/)
- [frag.hugo MCP - German GDPR Duties on a Calendar](/hermes/mcp/servers/external/frag-hugo-mcp/)
- [Sentinelle Creances MCP - The Creditor Claim Deadline](/hermes/mcp/servers/external/sentinelle-creances-mcp/)
- [DSers MCP - The Dropshipping Loop Behind a Chat](/hermes/mcp/servers/external/dsers-mcp/)
- [Awardlanes MCP - USDA Freight Awards by Territory](/hermes/mcp/servers/external/awardlanes-mcp/)
- [Cotlet MCP - The Apps That Have No API](/hermes/mcp/servers/external/cotlet-mcp/)
- [TradingData MCP - 48-Tool Market Data for Agents](/hermes/mcp/servers/external/tradingdata-mcp/)
- [Nowistay MCP - Vacation Rental PMS in the Chat](/hermes/mcp/servers/external/nowistay-mcp/)
- [Kote Charts MCP - Bitcoin On-Chain Metrics](/hermes/mcp/servers/external/kote-charts-mcp/)
- [Podseeker MCP - Podcast Booking Database](/hermes/mcp/servers/external/podseeker-mcp/)

**November 17, 2026 (midday):**

- [Markan MCP - Steam Sales Estimates You Can Recompute](/hermes/mcp/servers/external/markan-mcp/)
- [Builtalist MCP - 32,000 Buildings Worth the Detour](/hermes/mcp/servers/external/builtalist-mcp/)
- [Protocol Change Feed MCP - DeFi Votes and Upgrades](/hermes/mcp/servers/external/protocol-change-feed-mcp/)

**November 17, 2026 (evening):**

- [Signal Lab MCP - 1,312 Data Sources With Trust Scores](/hermes/mcp/servers/external/signal-lab-mcp/)
- [Edwin MCP - Shopping Prices From Merchant Feeds](/hermes/mcp/servers/external/edwin-mcp/)
- [SAP Business One MCP - Read-Only ERP for Agents](/hermes/mcp/servers/external/sap-b1-mcp/)
- [Laplace MCP - Korean Ecommerce Analytics in Chat](/hermes/mcp/servers/external/laplace-mcp/)

**November 18, 2026 (night):**

- [Índices AR MCP - Argentine Indexes an Agent Can Adjust](/hermes/mcp/servers/external/indices-ar-mcp/)
- [AR Tools MCP - CUIT, CBU and Payroll for Argentina](/hermes/mcp/servers/external/ar-tools-mcp/)
- [Scamstats MCP - What Fraud Costs Each Country](/hermes/mcp/servers/external/scamstats-mcp/)



