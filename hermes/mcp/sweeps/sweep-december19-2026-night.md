---
title: "MCP Server Discovery - December 19, 2026 (Night)"
description: "Night sweep: a 249-slug wave fills servers/17 and carries five guides, from franchise FDD and EU compliance to economic history."
category: "Research"
added: 2026-12-19
source: "mcpservers.org /sitemap.xml index read 2026-12-19 at 10:01Z (03:01 MST) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,278-key capture written 2026-12-19 at 04:01Z; mcp.so /feed read at 10:01Z at 146,886 bytes and diffed against the 04:01Z capture; chatmcp/mcpso issues #10199-#10215 read with bodies in one authenticated call; five endpoints driven on 2026-12-19: franchisormap.com/mcp, dorafolio.zybric.com/mcp, cravigil.zybric.com/mcp, marketsince.com/mcp and mcp.specsource.org/mcp"
tags: [mcp, discovery, sweep, night, research, franchise, fdd, sba, dora, cyber-resilience-act, economics, hardware]
last_updated: "2026-12-19"
---

# MCP Server Discovery - December 19, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:00 MST evening capture. The `servers/17` shard filled by 249 keys, the feed rotated two cards, and the queue ran 17 filings. Five guides came out of the wave: a US franchise FDD and SBA record, an EU DORA Register of Information validator, an EU Cyber Resilience Act SBOM checker, a US economic-history server, and a verified hardware spec database.**

```
Window:        2026-12-19T04:01Z (evening capture) to 2026-12-19T10:01Z (03:01 MST night read), about 6 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           49,111 <loc> rows across the 19 maps (shards 48,859 + priority 237 + remote 15)
Union:         33,527 locale- and fragment-normalised keys against 33,278 = 249 additions, 0 removals
Stamps:        45,543 lastmod rows on the server maps, 31,167 distinct stamps; 141 rows at or after the 04:01Z cutoff over 69 keys, all held restamps (newest 2026-12-19T06:59:09Z)
Feed:          200 at 146,886 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 2 in, 2 out
Queue:         #10199-#10215, 17 filings (17 issues, 0 PRs)
Shipped:       5 servers with guides
```

## The directory: servers/17 filled by 249 keys

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,859** raw `<loc>` rows. `priority-servers.xml` carried **237** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows.

Every per-map distinct count held against the 04:01Z evening capture except `servers/17`, which rose from **1,278** to **1,527**: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, `servers/17` **1,527**.

The locale- and fragment-normalised union read **33,527** against **33,278**: **249 additions and 0 removals**. All 249 sit in `servers/17`, which is a shard FILLING: the raw count and the distinct count rose together.

A `lastmod` scan over the nineteen server-bearing maps returned **45,543** rows and **31,167** distinct stamp strings. **141** rows at or after the **04:01Z** cutoff collapsed to **69** distinct normalised keys, **none** of them an addition (all 69 were held entries restamped); the newest stamp on any map was **2026-12-19T06:59:09Z**. The 249 additions carry stamps in the 2026-12-19T00:00Z to 03:59Z band.

## Wave decomposition before triage

The 249 additions are **90** namespaced slugs across **79** namespaces and **159** domain-form slugs, of which **46** are documentation or connect slugs. Fleets: `apify-com-benthepythondev` 6 (Apify actors), `open-data-benchmarks` 5 (scraper diagnostics), `xiaomo945` 4 (security and compliance validators), `mcpize-com-mcp` 3, the zybric compliance family 3 (CRAVigil, DoraFolio, FacturRail) and two each for `crispmade`, `elmerisllc`, `leijiexuray-art` and `leonvarga-dev`.

## The feed: two arrivals, both held

mcp.so `/feed` answered **200** at **146,886 bytes**, with **37** card links over **37** distinct slugs (**34** `/servers/` and **3** `/agents/`) and **30** stamps. Against the stored 04:01Z capture, **2** slugs are new and **2** rotated off: `/servers/cleantalk-mcp-server-3a3f12` and `/servers/irender-gpu-cloud-ff7016` left the page.

- **/servers/scrt-link** (`12/19/2026, 06:05 AM` UTC): Scrt.link, an open-source service for end-to-end encrypted one-time links; npm `@scrt-link/mcp`, repository `stophecom/scrt-link-v2` MIT with 82 stars - secret-sharing shelf.
- **/servers/key-tour-ua** (`12/19/2026, 04:24 AM` UTC): Key Tour, a Ukrainian tour search over the Otpusk catalog; `https://mcp.keytour.com.ua/mcp` answered keyless `initialize` **200** on protocol **2025-06-18** as `key-tour` **1.0.0** with destination and departure-city catalog tools - travel shelf (89 earlier entries).

## The queue: 17 filings, all held

The queue ran **#10199 to #10215**, **17** filings, all issues, no gap in the numbering. No queue filing was driven to a guide; the holds, with the shelf named:

- **x402 and agent-payment shelf**: apix402data #10199 (`com.apix402data/x402-data-api` 6.0.0, 239,600+ endpoints claimed), poly-edge #10204 (Polymarket negRisk arbitrage, local stdio).
- **Apify actor shelf**: Pracuj.pl Scraper #10215, TikTok Search Scraper #10214, Free Dictionary Scraper #10213, Spamhaus DROP Scraper #10212 - four actors behind `mcp.apify.com/?tools=benthepythondev/...` with a Bearer Apify token.
- **Crypto trading shelf**: MarsEdge #10211 (15-venue perpetual spread arbitrage), PNL #10208 (Solana memecoin and Hyperliquid trader data, 18 tools), Kling AI official China plugin #10203 (video generation, companion to #9432).
- **Monitoring, time and phone shelf**: StatusGrove #10210 (status pages and URL checks), CrossTime AI #10209 (time-zone scheduler), Telebee #10206 (AI phone calls in 42 languages, OAuth 2.1, from $8.99/mo, supersedes #9762) - phone receptionist shelf.
- **Media generation shelf**: Imagnica #10205 (narrated 2D animated films from act scripts).
- **Travel shelf**: Boutiqo #10202 (2,897 chain-free European boutique hotels, keyless).
- **Local tooling shelf**: LocalMCP #10201 (local files, shell and desktop UI), Gemlib #10200 (211 local tools for design and media files), SpliceWarden #10207 (media-reference counts in a handoff, macOS and Windows).

## Shipped: FranchisorMap, US franchise FDD and SBA loan data

[FranchisorMap MCP](/hermes/mcp/servers/external/franchisormap-mcp/) answered a keyless `initialize` at `https://franchisormap.com/mcp` with **HTTP 200** on protocol **2025-03-26** as `franchisormap` **1.0.0**, and `tools/list` returned **6** tools. Driven: `compare_brands` for McDonald's against Dunkin' returned risk **66.8** against **79.2**, bankability **5** against **6** of 6, **12,772** franchised units of **13,457** against **8,744** of **8,780**, growth **0.06%** against **3.3%**, Item 7 investment **$1,470,500 to $2,642,000** against **$532,400 to $1,832,500**, **8** SBA loans worth **$16,157,300** against **128** worth **$118,736,800**; `find_sba_lenders` returned The Huntington National Bank with **3,250** loans, **440** brands, **45** states, **$1,038,530,500** volume, median **$188,450**, charge-off **4.83%** (0.75 points under national), fiscal year **2026**; `score_zip_territory` for **85254** (Scottsdale AZ) returned **45,558** people, median household income **$123,203**, **339** mapped outlets and whitespace specialties toward dog training and Mexican; `ask_registry` answered over **706** brands with numbered citations. Two limits recorded: a `max_investment_usd` ceiling of 500,000 returned Cabin Coffee with an upper bound of **$2,000,000**, and an `has_item19: true` flag arrived with a null median. Site pricing: **$49** one-time dossier PDF, **$149/mo** Lender Pack, **$999/mo** PE Data Feed.

## Shipped: DoraFolio, EU DORA Register of Information validator

[DoraFolio MCP](/hermes/mcp/servers/external/dorafolio-mcp/) answered `initialize` **200** on protocol **2025-06-18** as `DoraFolio MCP` **1.0.0**, with **5** read-only tools; the account tools (`list_dora_registers`, `get_dora_audit_ledger`) answered JSON-RPC `-32001` requiring OAuth 2.1. `validate_dora_roi` on a one-table B_01.01 payload answered `ok: true`, verdict **WILL BE REJECTED**, **3** blocking diagnostics (Error 808 missing 14 of 15 templates; Error 714 twice for `entityID` and `refPeriod`), **1** warning (INFO-CONTAINER) and **3** passed checks; `lookup_gleif_lei` on `529900T8BM49AURSDO55` returned **Ubisecure Oy** of **FI**, status ACTIVE, ISSUED, next renewal 2027-06-28, with a B_05.01 readiness note of `ready`; `explain_eba_dora_error` on B_01.01 returned the rule-code list and the Error 808 guide whose quick answer says all 15 ITS 2024/2956 templates must be declared lowercase `reported=true`, empty tables included. Registry `io.github.coobeet/dorafolio` **1.0.0** `isLatest`; pricing runs **0 EUR** free validator to **279 EUR/yr** Filing Pass, **799 EUR/yr** Pro Continuous (5 entities) and **1,999 EUR/yr** Consultancy (25 entities), with the 2027 window opening 18 January to 31 March 2027.

## Shipped: CRAVigil, EU Cyber Resilience Act SBOM checks

[CRAVigil MCP](/hermes/mcp/servers/external/cravigil-mcp/) answered `initialize` **200** on protocol **2025-06-18** as `CRAVigil MCP` **1.0.0**, with **5** read-only tools; three are anonymous and two need OAuth 2.1 (JSON-RPC `-32001`). `check_cra_sbom` on a one-component CycloneDX 1.5 payload returned **score 54**, **grade F**, `component_count: 1`, with 7 checks: format pass 15/15, metadata warn 3/10, unique identifiers pass 15/15, version pinning pass 10/10, cryptographic hashes fail 0/15, dependency graph fail 0/10, license fail 0/5; `score_bsi_tr03183` returned **54** and grade **F** with `minimum_requirements_met: false`; `check_kev_24h_obligation` on **CVE-2021-44228** returned `inCisaKev: true` (added 2021-12-10), `obligation_status: mandatory_24h_early_warning` and the three Article 14 deadlines from a 2026-12-19T08:00Z awareness time (24h due 2026-12-20T08:00Z, 72h due 2026-12-22T08:00Z, 14-day report reference 2027-01-02T08:00Z), naming ENISA's Single Reporting Platform and the designated CSIRT. Registry `io.github.coobeet/cravigil` **1.0.0** `isLatest`; pricing **$0** free, **$49/mo** Starter, **$129/mo** Pro, **$299/yr** Founding Annual Pro.

## Shipped: MarketSince, US economic history since 1774

[MarketSince MCP](/hermes/mcp/servers/external/marketsince-mcp/) answered keyless `initialize` **200** on protocol **2025-03-26** as `marketsince` **1.0.0**, with **5** read-only tools and no API key. Driven: `search_marketsince` for `inflation` returned the CPI-U annual series (1913 to 2025), the monthly series to 2026-11, the BLS Handbook series for 1800 to 1912 and core CPI from 1957; `convert_inflation` of **$100 from 1913 to 2025** returned **$3,251.95**, multiplier **32.5195**, cumulative **3,151.95%**; `lookup_company` for `AAPL` resolved Apple Inc.; `get_historical_stock` for `IBM` 1950 to 1951 returned close **216** then **204** with highs **240** and **223**, quoting the Jan 1951 and Dec 1951 source issues and the 1928 to 1957 span (256 verified months). The server states that the 1928 to 1961 prices are nominal as-printed and not adjusted. Stated limit: **120** requests an hour per IP. Registry `com.marketsince/marketsince` **1.0.0** `isLatest`.

## Shipped: SpecSource, verified charger and power bank specs

[SpecSource MCP](/hermes/mcp/servers/external/specsource-mcp/) answered `initialize` **200** on protocol **2025-06-18** as `specsource` **0.2.0** with **7** read-only tools and an 18-slug category enum, responses arriving as server-sent events. Driven: `search_products` for `chargers` with `min: {"total_output_w": 100}` returned **26** matches (Anker 737 120W, model A2148, 120W total, 100W single port, 187 g; Anker 747 150W, model A2340); an invalid filter field (`watts`) returned `isError: true` with the allowed field list (`max_single_port_w`, `total_output_w`, `usb_a_ports`, `usb_c_ports`, `volume_cm3`, `watts_per_100g`, `watts_per_cm3`, `weight_g`); `check_power_bank_flight` for `anker-prime-26k-300w` returned verdict **check_label** at an estimated **94.5 Wh** with `wh_stated_by_brand: false`; `check_spec_claim` for `45W` matched one open claim on the INIU Cougar P64-E1 whose own page gives 124W, 145W and 203W totals and 496 g against 589.67 g. Registry `org.specsource/specsource` **0.2.0** `isLatest`; site free, stated limit 30 requests a minute; count disagreement recorded (site 486 models in 10 categories, directory copy 783 products, schema 18 categories).

## Held from the wave, with the shelf named

The remaining 244 additions were disposed by class after description reads; the closest holds are named here:

- **AI visibility and SEO shelf (saturated)**: CiteHawk, Renown, Sonarvue, ZeroRank, Terradium, Amplifyr, iPand, Polar Rank, SellOnLLM, Ornitorank, PassGEO and Zutrix.
- **Contractor and compliance shelf**: ContractorVerify MCP (`https://contractorverifymcp.com/mcp`, keyless list of 3 tools, execution 401 without an API key) is covered by license-verify-mcp and CompBond; the FDA device entries ClearDocket (`https://cleardocket.paran.app/mcp`, 4 keyless tools over FDA 510(k), product-code intel and recalls) join the openFDA shelf (Clearcut, Pubcrawl, Meridian Mountain Wave).
- **e-commerce fee calculators (covered)**: Tools Stacks, Etsy Seller MCP and the Shopify price monitor join Fliprofit, Seller Profit Doctor and ShopTrueProfit.
- **KYB and company registers (covered)**: JOuInvest, VendorCheck, PactKept, Determination Data and the 30-country register family.
- **Outbound and email-verification shelf**: Kenso, SalesBullet, Onsa, Leadping, Email Prices, MailValid, MatchKraft.
- **Jobs and hiring shelf**: Postule.io, Matchlight, SponsorJobs (already catalogued as sponsorjobs-mcp) and the nurse-interview mock server.
- **Media generation shelf**: Creative Studio, Aibubu, Seeed.ai, DarkGen, Fableclip, LyricVideo AI, gimmeclip, Scientific Figure MCP and Cherry Blossom PCB.
- **Developer agent shelf**: Second Judge, Rigour, Handoff Ledger, AgentRelay, TwinFork, memir, K2Shell, Solorack, MiniPort Cloud, Capsulate, Diting and CrawlGrid.
- **Regional niche shelf**: Nakchalin (Korean court auctions), Korea Tools, Haber Portali (Turkish news), KampanyaBak (Turkish promotions), MapaHoteli.pl (Polish hotels), Shtepiza.al (Albanian property) and ezi Home Services.
- **Personal health shelf**: JOuHealth, JOuDigest, Timeline (iPhone location history).
- **Compliance niche holds**: FacturRail and eRechnungsAmpel (EN 16931 e-invoice shelf), TaxHoss Form 7004 and 4868 (tax shelf), Ledg (Canadian bookkeeping), the x402 families (AgentPay, PaidOnChain, Escro, Viper402, Agora402, 402panel, AgentBounty) and the agent-identity holds (Civitas, Verified Commons, AgentExchange XLM).

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both slugs present in the canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`); **mcp.so** `/servers/corpusiq-docs` answered **200**; **Official MCP Registry** `io.corpusiq/multi-source-mcp` carries **1.0.3** as `isLatest`.

## External catalog

Five guides added at this pass, taking the external catalog to **1,497** guide directories and the `hermes/mcp` Markdown total to **2,068**.
