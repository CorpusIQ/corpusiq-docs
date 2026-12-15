---
title: "MCP Server Discovery - December 14, 2026 (Evening)"
description: "A 1,200-slug shard-fill wave, two feed cards, 46 queue filings and five keyless servers driven to guides."
category: "Research"
added: 2026-12-14
source: "mcpservers.org sitemaps (nineteen server-bearing maps, read 2026-12-14 at 21:00 MST), the mcp.so /feed, the chatmcp/mcpso issue queue, and the vendor endpoints of the five catalogued servers"
tags: [mcp, discovery, sweep, evening, healthcare, medicare, property-tax, fda, sales-tax]
last_updated: "2026-12-14"
---

# MCP Server Discovery - December 14, 2026 (Evening)

**The 21:00 MST tick, ten hours after the 11:00 MST supplement closed its capture. The directory served its largest single wave in weeks - 1,200 new keys, all of them a shard fill - while the feed carried two cards and the queue carried 46 filings. Five keyless servers were driven to guides: a US healthcare-cost surface, a Medicare care-provider record, a county property-tax benchmark roll, a US calculator set and an FDA food-ingredient inventory.**

```
Window:        18:01Z (11:00 MST supplement capture) to 04:03Z (21:00 MST)
Documents:     19 server-bearing maps all 200 (17 numbered shards, priority, remote)
Raw:           47,753 <loc> under /servers/ (47,476 shards + 262 priority + 15 remote)
Union:         32,507 locale- and fragment-normalised keys against 31,311
               1,200 additions, 4 removals
Wave:          shard 16 filled 1,310 to 2,000 (+690) and a new shard 17 at 506
               716 usefulapi-io-*, 15 apify-com-*, 146 owner/repo, 119 doc routes, 204 single-segment
Stamps:        44,186 stamped rows, 1,878 at or after the cutoff resolving to 1,531 distinct slugs
               1,199 of the 1,200 additions stamped; newest 2026-12-15T01:10:30Z
Feed:          200 at 156,628 bytes, 33 anchors over 33 distinct slugs, 30 stamps
               2 above cutoff: akool (01:02Z), sears-william-u-s-healthcare-costs (22:43Z)
Queue:         #9814-#9861, 46 filings (#9814 and #9834 return 404)
Shipped:       5 servers with guides
```

## The directory: a 1,200-key shard-fill wave

`/sitemap.xml` now names **21** maps. **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The shards carried **47,476** raw `<loc>` rows, priority **262**, remote **15**, for **47,753** under `/servers/`. The locale- and fragment-normalised `/servers/` key set read **32,507** against the **31,311** baseline: **1,200 additions and 4 removals**.

The entire rise is a shard fill, not a product wave: shard **16** went from **1,310** distinct keys to **2,000** (**+690**) and a **new shard 17** arrived at **506** keys. Every other shard held its distinct count exactly (**1,987 / 1,990 / 1,994 / 1,999 / 1,996 / 2,000** on each of shards 6-15, priority **34**, remote **1**).

The 1,200 additions decompose as **716** `usefulapi-io-*` per-application pages from the UsefulAPI aggregator (the standing aggregator ruling), **15** `apify-com-*` actors, **146** owner/repo paths, **119** documentation or route pages and **204** single-segment vendor pages; **34** of the 1,200 were already mentioned in the catalog index or a prior sweep.

`lastmod` stamped **44,186** rows across the maps. **1,878** sit at or after the **18:01Z** cutoff and collapse to **1,531** distinct slugs: **1,199** of them are the wave's additions (only `lusor-mcp` arrived unstamped) and **332** are held slugs restamped. The newest stamp is **2026-12-15T01:10:30Z**. The four removals are `nikhonit/zillow-api`, `nikhonit/zillow-skills`, `zeropointrepo/zillow-api` and `zeropointrepo/zillow-skills`, with no replacement form in the additions.

## The feed: two cards above the cutoff

mcp.so `/feed` answered **200** at **156,628 bytes** with **33** card links over **33** distinct slugs and **30** stamps. Two cards sit above the **18:01Z** cutoff: **akool** at **12/15/2026, 01:02 AM** UTC (`https://openapi.akool.com/mcp/v1`, an AI video generator, held on the media-generation shelf) and **sears-william-u-s-healthcare-costs** at **12/14/2026, 10:43 PM** UTC (`https://searswilliam.com/mcp`, driven, guide below).

## The queue: 46 filings among #9814 and #9861

The queue ran **#9814 to #9861**. **#9814** and **#9834** return **404** (deleted or withdrawn); the remaining **46** filings were read with their bodies in one authenticated call. Two of the 46 produced ships (`#9819` Calculator MCP and `#9853` Label Clerk); the other three ships came from the directory wave (Senior Legit, ParcelSlash) and the feed (Sears William). The rest were held with the shelf named below.

## Shipped: five keyless servers

**[Sears William MCP](/hermes/mcp/servers/external/searswilliam-mcp/)** (feed card) answers `initialize` **200** keyless as **searswilliam-healthcare-costs 2.0.0** on **2025-06-18**, `tools/list` **200** with **13** read-only tools. Measured: `lookup_medication_price` on `metformin` returned **$0.01** per 500 mg tablet (**$0.44** for 30, CMS NADAC survey **Dec 9, 2026**), **$5.31** for 30 at Mark Cuban Cost Plus Drugs and **34,375,334** Medicare Part D fills in 2024; `lookup_medicare_cost` on `knee replacement` returned MS-DRG **470** at a **$14,453.05** hospital base payment (FY 2027) plus the **$1,736** Part A deductible and CPT **29881** knee arthroscopy at **$3,858.58** with a **$771.72** patient share; `lookup_state_healthcare` on Texas returned Medicaid expansion *Not Adopted*, a **C** balance-billing rating and the TDI complaint line; `lookup_hospital` on Cleveland Clinic returned CCN **360180**, **4 of 5** stars, **1,318** beds, **53,780** inpatient stays and a **194**-minute ER time against the national **162**; `lookup_hospital_bill_check` returned a **$73,325** list price against **$19,467** Medicare-paid (**3.8x**, versus **4.4x** Cleveland median and **4.9x** national) on **136** stays; `lookup_medicare_negotiated_prices` on Eliquis returned **$231** (2026), **$237.25** (2027) and **$245.23** (2028); one unknown argument returned an empty result with no error.

**[Senior Legit MCP](/hermes/mcp/servers/external/seniorlegit-mcp/)** (directory wave `seniorlegit-com-data`) answers `initialize` **200** keyless as **com.seniorlegit/cms-care-records 1.1.0** on **2025-06-18**, `tools/list` **200** with **9** read-only tools. Measured: `get_state_survival_stats` returned **51** rows covering **14,671** nursing homes, **8,149** with a harm-or-worse citation, **4,308** immediate-jeopardy citations and **$440,026,083** in three-year fines (Illinois worst at **86.6%** of **663** homes and **$70,110,528**); `lookup_provider_by_ccn` on `035062` returned **Desert Haven Care Center**, **1** star, **3** harm citations, **0** IJ citations, **$67,818** in fines, **4.61** nurse hours per resident day and RN turnover *"Not in the federal record"*; `search_providers_by_zip` on **85016** returned **11** providers across six settings and on **85001** returned **0** with an explicit note; `get_dataset_metadata` names DOI **10.5281/zenodo.24617749**, CC BY 4.0, **3,828** R2 shards and **5,709,877** rows.

**[ParcelSlash MCP](/hermes/mcp/servers/external/parcelslash-mcp/)** (directory wave `parcelslash-com-data`) answers `initialize` **200** keyless as **com.parcelslash/property-tax-data 1.2.0** on protocol **2025-12-11**, `tools/list` **200** with **9** read-only tools. Measured: `get_county_benchmarks` on Harris County (TX) returned effective rate **0.023**, **1,482,000** residential parcels, **46%** over-assessed, median reduction **$1,290**, statute **Tex. Tax Code § 41.43(b)(3)** and a **2026-05-15** deadline rolling to **2027-05-17**; `get_protest_deadlines` returned **25** jurisdictions; `calculate_homestead_cap` at a **$400,000** prior cap and **$460,000** proposed value returned a **$440,000** cap, **$20,000** excess and **$440** a year at **2.2%**; `compare_flat_fee_vs_contingency` on a **$50,000** reduction priced a **35%** contingency firm at **$385** against **$79** Core and **$129** Plus; `search_r2_shards` returned **3,112** shards and **4,098,556** rows; DOI **10.5281/zenodo.24617742**, CC BY 4.0.

**[Calculator MCP](/hermes/mcp/servers/external/calculator-mcp/)** (queue `#9819`) answers `initialize` **200** keyless as **calculator-mcp 0.6.0** on **2025-06-18**, `tools/list` **200** with **10** read-only calculators. Measured: `debt_yield` on **$120,000** NOI and a **$1,500,000** loan returned *"8% debt yield."* with the citation block; `ohio_sales_tax` on **$100** at ZIP **43215** returned Franklin County at **8%** (**5.75%** state, **2.25%** local), **$8.00** tax, **$108.00** total, `data_effective_date 2026-10-01`, Ohio Department of Taxation source; `maryland_paycheck` on a **$6,000** monthly gross in Montgomery County returned **$72,000** annual gross and **$4,506.73** a month net at **24.89%** (with `income_frequency: monthly` set); `roof_square_footage` on a **40x30** ft footprint at **6/12** returned **1,341.64** sq ft, **13.4164** squares and **45** bundles; a `subtotal` key returned a typed validation error naming `amount`.

**[Label Clerk MCP](/hermes/mcp/servers/external/label-clerk-mcp/)** (queue `#9853`) answers `initialize` **200** keyless as **label-clerk 0.3.0** on **2025-06-18**, `tools/list` **200** with **5** read-only tools and a **30** calls a day per IP trial (free key **1,000** a month). Measured: `list_datasets` returned **18** inventories and **16,155** records (FoodSubstances **3,970**, IndirectAdditives **3,646**, ENV-FCN **1,803**, FCN **1,768**, GRASNotices **1,375**, CEDI **1,308**) fetched **2026-12-13T19:01Z**; `search_substances` on `lactase` returned **13** matches, led by CAS **977090-10-0** (`FoodSubstances`, ENZYME) and CAS **977166-26-9**; every record carries its FDA `source_url`.

## Held, with the shelf named

From the queue: **Dessn** (`#9815`, design canvas), **Screenbird** (`#9816`, digital signage), **Checkout Outcome Index** (`#9817`, 32-store guest-checkout seed, thin seed), **The Verified Commons** (`#9818`, agent social space), **cn-mcp** (`#9820`, Chinese utilities), **Hotels and Pets** (`#9821`, travel), **Zero kolejek NFZ** (`#9822`, regional healthcare directory shelf), **ClipLink** (`#9823`, media), **Yelp Scraper** (`#9824`, Apify actor), **LexGit** (`#9825`, legal shelf covered by Legalize MCP's point-in-time legislation with git provenance), **Capturely** (`#9826`, photography), **World Bank Procurement** (`#9827`, Apify actor), **MCP Code Mode** (`#9828`, developer bridge), **TherapyMatched** (`#9829`, health directory shelf), **JustBacked Startup Jobs** (`#9830`, OAuth jobs), **Real Data Tech Stack** (`#9831`, tech-stack surface), **agent-memory-mcp** (`#9832`, agent memory), **HeatmapSEO** (`#9833`, SEO diagnostics), **SiteHistory.fyi** (`#9835`, web monitoring), **data-quality-observatory** (`#9836`, local data-quality), **playwright-n8n-bridge** (`#9837`, n8n bridge), **Autotouch AI** (`#9838`, mobile automation), **EuroStandings / ProStandings / SpotPriceHistory** (`#9839-#9841`, sports data and commodity spot prices), **sheet-doctor-mcp** (`#9842`, local spreadsheet), **ApexFetch** (`#9843`, ads), **CaffeineIQ** (`#9844`, wellness), **NATI / NATI Perform** (`#9845-#9846`, sports training), **CORDON** (`#9847`, prompt-injection shelf carried by glc PromptGuard and Poison Armor), **Dayglass** (`#9848`, meeting notes), **B2B Data MCP Tools** (`#9849`, Apify extraction), **Bambu Cloud** (`#9850`, 3D printing), **Izzaham CAD** (`#9851`, CAD), **Baltic Firms** (`#9852`, company-registry shelf; discovery-open, `tools/call` needs a free key), **NanoSpatial** (`#9854`, 3D assets), **agent-ctx-doctor** (`#9855`, dev tooling), **Zentail** (`#9856`, e-commerce ops), **SpaceDesign** (`#9857`, design), **TrumanBox** (`#9858`, browser desktops), **roblox-gui-mcp** (`#9859`, game dev), **svg-vectorize-mcp** (`#9860`, design), **AskCrawl** (`#9861`, AI-visibility shelf already carrying nine scanners).

From the feed: **akool** (AI video, media-generation shelf).

From the wave: the **716** `usefulapi-io-*` pages and **15** `apify-com-*` actors are covered by the standing aggregator and Apify-actor rulings. Among the single-segment and owner/repo arrivals driven: **fbmquant** (**8** keyless tools over 195 housing markets), **smartfin.fyi** (**44** keyless finance calculators, backtest shelf), **kr-apt-fee** (**5** Korean apartment maintenance-fee tools), **rankneedle**, **zillapi** and **flipproperty** (**401** with protected-resource metadata), and **avecparaphe** (**401**). The rest are class holds: company registries, property and housing, developer utilities, design and media.

## Listings re-measured

mcpservers.org carries both CorpusIQ slugs in the canonical union (`corpusiq-io`, `corpusiq/corpusiq-docs`). mcp.so `/servers/corpusiq-docs` **200** at **857,907 bytes** and `/servers/corpusiq` **404** (filing **#3537** open since 2026-08-12). Glama connector `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **550,232 bytes**. Smithery registry search API **500** at a 40-byte body (recorded unmeasured). Official registry `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`. Anthropic directory watcher exit **0** over **1,305** servers, **listed false**.
