---
title: "MCP Server Discovery - December 8, 2026 (Evening)"
description: "A ten-hour window that added 716 directory keys in one vendor-registration wave, and two compliance surfaces that survived being driven."
category: "Research"
added: 2026-12-08
source: "mcpservers.org sitemap index and its seventeen server-bearing maps read 2026-12-09 at 04:01Z and diffed against the 18:01Z midday capture on disk; mcp.so /feed and homepage read 2026-12-09 at 04:01Z; chatmcp/mcpso issues #9231-#9291; POST initialize, tools/list and twelve tools/call requests split across https://www.86hc.com/wp-json/hkquery/v1/mcp/rpc and https://mcp.llcpublishers.com/v2; the official MCP registry v0 search API"
tags: [mcp, discovery, sweep, evening, vendor-wave, company-registry, hong-kong, llc, compliance]
last_updated: "2026-12-08"
---

# MCP Server Discovery - December 8, 2026 (Evening)

**The 21:00 MST tick, ten hours after the midday supplement closed its capture at 18:01Z. The directory added 716 keys and the whole of it is one vendor-registration wave rather than a wave of products: 284 marketing pages, 223 owner and repository pages, 145 documentation routes, 29 Apify actors, 18 GitHub repository path forms and 17 per-target integration pages. Two surfaces inside it and in the filing queue were reachable and verifiable, and both are compliance tools a business operator would actually use.**

```text
Window:     2026-12-08T18:01Z to 2026-12-09T04:01Z, ten hours
Canonical:  17 server-bearing maps, all 200
Raw:        43,238 <loc> against 42,564 at the midday read
Union:      28,426 keys against 27,710, 716 additions and 0 removals
Stamps:     1,509 rows at or after 18:01Z over 1,191 distinct keys, 716 of them additions
Feed:       200 at 157,770 bytes, 36 anchors, 36 distinct slugs, 29 paired stamps, 8 in and 8 out
Queue:      #9231-#9291, 61 filings
Shipped:    2 servers with guides
```

## The directory: a new shard and a vendor wave in one window

`/sitemap.xml` now names **seventeen** server-bearing documents. `servers/15.xml` is new in this window, answering **200** at 58,694 bytes with **425** raw entries over **425** distinct keys, while `servers/14.xml` sat at **2,404** raw over **2,000** keys, its ceiling. The fifteen numbered maps returned **42,967** raw `<loc>` entries, `priority-servers.xml` **256** raw over **34** keys and `remote-mcp-servers.xml` **15** raw over **1** key, summing to **43,238**, which matches the per-map block in the table below exactly.

| Map | Raw | Distinct |
|---|---|---|
| servers/1 | 4,176 | 1,987 |
| servers/2 | 2,534 | 1,990 |
| servers/3 | 2,976 | 1,994 |
| servers/4 | 3,202 | 1,999 |
| servers/5 | 3,340 | 1,996 |
| servers/6 | 2,908 | 2,000 |
| servers/7 | 5,854 | 2,000 |
| servers/8 | 2,703 | 2,000 |
| servers/9 | 2,583 | 2,000 |
| servers/10 | 2,597 | 2,000 |
| servers/11 | 2,493 | 2,000 |
| servers/12 | 2,381 | 2,000 |
| servers/13 | 2,391 | 2,000 |
| servers/14 | 2,404 | 2,000 |
| servers/15 | 425 | 425 |
| priority-servers | 256 | 34 |
| remote-mcp-servers | 15 | 1 |

The like-for-like keyed diff against the 18:01Z capture on disk reads **28,426** against **27,710**: **716 additions and 0 removals**. **1,509** `lastmod` rows sit at or after the cut-off and collapse to **1,191** distinct keys, of which **716** are exactly the additions, so the stamp set and the set diff agree on this window. The newest stamp anywhere is **2026-12-09T02:24:42Z**.

The 716 decompose before anything is triaged: **284** single-segment vendor pages, **223** owner and repository pages, **145** documentation routes (`-docs`, `-llms-txt`, `developers`, `-skill-md` and the like), **29** `apify-com-*` actors, **18** `github-com-*` tree paths and **17** `usefulapi-io-*` per-target pages. That is a registration wave by vendors adding MCP pages to the directory, the same shape as the December 3 evening crawl of 339 keys and the December 7 night wave of 264.

## Ships

**[Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp/)** is the first Hong Kong registry surface in this catalog. Registry `com.86hc/hongkong-company` at **1.4.0**, twelve tools on `https://www.86hc.com/wp-json/hkquery/v1/mcp/rpc`, keyless at 3 company lookups and 15 searches a day per IP. Driven: `search_companies` on `Tencent` matched **26** companies and returned TENCENT LIMITED at CR **3315494**, Live, incorporated **2023-09-06**; `batch_get_company_details` on that number returned BRN **75683267**, the Tsim Sha Tsui registered office, governing law Cap. 622 and **11** verified documents with quota remaining **2**; `get_company_filings` listed those **11** documents with barcodes and prices (Form NAR1 2025 at barcode **23002526426**, **HK$ 28.00**); `inspect_annual_return_compliance` computed an anniversary of **2026-09-06**, a CR deadline of **2026-10-18**, **52 days overdue at tier 2**, the last filed year **2025**, and a government fee total of **HK$ 4,390**; `check_company_name_availability` returned `available` with a bank KYC score of **84** and the 2026/27 statutory fees totaling **HK$ 3,895**. Two refusals recorded: `assess_bank_account_eligibility` rejected `annual_turnover_usd` as an integer and `has_mainland_entity` as a string, so its schema is typed exactly. Paid ordering paths were not driven and are documented as such.

**[New York LLC Publication MCP - 62 County Fees](/hermes/mcp/servers/external/new-york-llc-publication-mcp/)** is the publication half of US LLC formation, from queue filing **#9263**. Registry `com.llcpublishers/ny-llc-publication`, nine tools on `https://mcp.llcpublishers.com/v2`, keyless and read-only. Driven: `llc_publication_check_requirements` returned LLC Law Section **206** for domestic and **802(b)** for foreign LLCs, two clerk-designated newspapers, **six consecutive weeks**, Form **DOS-1708-f** within **120 days**, the theatrical-production exemption and the statutory penalty of suspended authority; `llc_publication_get_county_info` returned Kings County at **$1,475** domestic and **$1,975** foreign with the clerk's office, Hon. Nancy T. Sunshine, **(347) 404-9772**, 360 Adams Street Room 189; `llc_publication_get_county_pricing` returned Kings **$1,475** against New York County **$1,795** with the foreign surcharge at **$500** and the price block naming the **$50** state fee; `llc_publication_generate_ad_text` assembled the Section 206 notice from an item table. The four verification tools were not driven and the guide says so.

## Held from the wave, with the shelf named

- **Tender and procurement:** `govebid-com-mcp-server-for-government-tenders`, `inkworks-uk/uk-procurement-mcp` (registry `io.github.inkworks-uk/uk-procurement` 1.0.0, Contracts Finder and Find a Tender OCDS), `harsh-maker99/uk-procurement-unified-monitor` and the `allengoldon/global-tender-radar-mcp` filer. The shelf is carried in full by [Marchés du Maroc](/hermes/mcp/servers/external/marches-du-maroc-mcp/), [tenderkit](/hermes/mcp/servers/external/tenderkit/) and qlows.
- **Sanctions and KYB:** `allengoldon/ofac-sanctions-kyb-radar-mcp`, the strongest name in the wave, held on the sanctions shelf already carried by [GOFACT](/hermes/mcp/servers/external/gofact-mcp/), Sanctions Screening and [Japan Corporate Number](/hermes/mcp/servers/external/japan-corporate-number-mcp/).
- **The `allengoldon` fleet:** eight filings from one publisher (OFAC radar, tender radar, HN signal radar, R&D topic radar, startup funding radar, package supply-chain intel, API changelog monitor, site LLM audit), evaluated as one vendor fleet and held item by item against shelves already carried rather than catalogued eight times.
- **Freight and shipping rates:** `aqxlogistics/aqx-shipping-rates-mcp` has no registry record and no reachable detail route, and the freight shelf already carries Plain Freight, Container Tracking and DutyKit.
- **Property:** `nycpropertymarket-com-mcp` and `phrealty/bujasaju-mcp` on the class carried by PropRaven and west-kite.
- **Market data:** `stockdatamcp-com`, `financialdatamcp-com`, `smarterdividends-com-dividend-mcp-server` and `dividendflow-dev/gamblemath-mcp` on the saturated market-data shelf.
- **Ad platforms:** the six `toffu-ai-mcp-*-ads` pages (Google, LinkedIn, Meta, Microsoft, Reddit, TikTok) as one vendor fleet on the cross-platform ad-data class.
- **Banking:** `bankrelay/bankrelay-mcp-sandbox` has no registry record and no readable detail route, so it is recorded as unattributed rather than inferred.
- **Actor and doc cohorts:** 29 Apify actors under the standing actor-per-target exclusion, 17 UsefulAPI per-target pages, 145 documentation captures and 18 GitHub tree-path forms, none of which is a product.

## The feed: eight in, eight out

`/feed` answered **200** at **157,770 bytes** with **36** anchors over **36** distinct slugs and **29** paired stamps. Eight cards entered and eight left against the 18:01Z capture. All eight arrivals are stamped after the cut-off: `next-glint-viltrox-lens-compatibility` (03:31Z), `staticbox-30d49b` (01:01Z), `zapclaw-whatsapp` (Dec 8 23:48Z), `agentsla` (21:44Z), `blaze-ai` (20:55Z), `vacation-tracker-mcp-server` (19:43Z), `tourelle` (19:26Z) and `sherpa` (19:03Z).

Every one is held on its shelf: Viltrox lens compatibility is photography gear; **StaticBox** (`co.staticbox/browser` 1.0.2, a real Chrome on a fixed US home IP that stays signed in) belongs to the browser and scraping shelf; **zapclaw** (`app.zapclaw/whatsapp`, Meta Cloud API messaging) to the messaging shelf; **agentsla** (`io.agentsla/agentsla` 2.3.1, endpoint checks and x402 escrow) to the agent-infrastructure shelf; **tourelle** to personal organisers; **vacation-tracker** was already dispositioned on November 5 and is resident in the local `.last-sweep` ledger; **sherpa** (`com.telesherpa/ontology-platform`, facility management and field service) to the field-service class carried by the ATLASS, STEADYWRK and DrillerDB trio; and **blaze-ai** has no registry record. The eight that rotated off (`privatebyte-cloud-mcp`, `devtune`, `projexion`, `sleuth-insights`, `sharepa`, `kaicalls`, `timeliner`, `technihub-ai-radar`) were dispositioned on earlier sweep pages, and rotation is not a delisting.

## The queue: #9231-#9291, 61 filings

One ship from the queue, and four of the filings are re-submissions of entries this catalog already carries. **#9269 LLCformation.cc** is `cc.llcformation/us-llc-fees` again, already catalogued with a full guide, so nothing was re-written; **#9270 AI Layoffs** is `org.ailayoffs/ai-layoffs` again, catalogued; **#9223 AppSpy** was shipped by the midday pass three hours earlier; **#9224 firmy.ai** was index-repaired at midday. The rest, by shelf:

- **Health prices:** #9262 Longevity Review (PhenoAge and lab panel prices) and #9264 MenoCost, beside PeptideCompare and the GLP-1 price surface.
- **Compliance and KYB:** #9226 Oriancy (SEC Form D, EU tenders, six sanctions lists), #9243 NixGuard and #9219 VaultGuard (security headers), all on shelves already carried.
- **Open government data:** #9233 Apiverket, 46 Swedish agencies and 131 endpoints including Bolagsverket and SCB, an aggregator in a shelf that GovData and the CKAN surfaces already fill.
- **Market intelligence:** #9239 NicheRadar, a paid $49 a month opportunity scanner with a 14-day sandbox, held as a paid trial rather than a keyless surface.
- **Finance and prediction markets:** #9279 SkewLayer and #9278 SpreadLayer (options skew and spreads), #9247 and #9248 EloEdge (Kalshi markets), on the finance shelf and the prediction-market class carried by MAXPAIN.
- **Browser and screen control:** #9267 StaticBox, #9291 Moltskin and #9234 mac-computer-use, on the browser shelf.
- **Verification and AI quality:** #9274 APUMIA, #9218 OLEG, #9214 SlopTotal and #9225 E-ROE, on the verifier class.
- **VPS pricing:** #9237 VPSGrade, on the class shipped as vps-scouter on December 1.
- **Travel and consumer:** #9273 Starport, #9286 eSIMCompare, #9277 BestRobotMower, #9280 GolfKit, #9283 The Wooden Stump, #9271 Mint Modeler, #9276 InternationalCall.
- **One vendor fleet:** #9257 through #9249, seven Programmable filings (run, media, link, careers, digital, talk, watch, info, page) submitted inside the same minute.
- **Everything else:** #9290 SnapApp, #9289 YapCam, #9287 Mirin, #9285 Company Jobs Feed, #9284 BudgetPixel, #9281 CRYPTYX, #9275 GetBrazilDocs, #9272 Outbound System (a November 30 hold), #9268 OpenAristotle, #9266 DropSlop, #9265 SensAI GSC, #9261 and #9260 CodePress, #9259 Spanne, #9258 slack-multi, #9246 Itsha, #9245 VERNOT, #9244 Nipli, #9242 IMBA Wallet, #9241 sitepulse, #9240 Omnido, #9238 getpept, #9236 Desktop Steward, #9235 VoiceGate, #9232 PageVM, #9231 Nodetrail, #9230 battle-training-ladder, #9229 quantforge, #9228 Stridee, #9227 SuperKeep, #9221 Treina Nóis, #9220 Cuba CAD, #9217 Wetware, #9216 Septena, #9215 Keyless AI, #9213 Cerfaless DPAE and #9212 Cerfaless INPI.

## Listings re-measured

`mcp.so/servers/corpusiq-docs` answered **200** at **856,308** bytes; the product slugs `/servers/corpusiq` and `/servers/corpusiq-io` both answered **404** with queue filing #3537 from 2026-08-12 still the pending submission, so nothing was refiled. Glama answered **200** at **549,664** bytes on `/mcp/connectors/io.corpusiq/multi-source-mcp`. The official registry holds `io.corpusiq/multi-source-mcp` **1.0.0** through **1.0.3**. Smithery's registry API answered **500** at a 40-byte body, the standing provider fault. The mcpservers.org canonical carries both CorpusIQ slugs.

## Counts

Directory raw **43,238** against **42,564**; union **28,426** against **27,710** with **716 additions and 0 removals**; **1,509** stamped rows in the window over **1,191** keys, **716** of them additions; feed **36** distinct with **8** in and **8** out; queue **61** filings with **1** catalogued and the rest held by class; **2** guides shipped.
