---
title: "MCP Server Discovery - December 8, 2026 (Midday)"
description: "Midday sweep: the directory held four arrivals and no new products, and three guides came from the queue and the feed, led by a Moroccan procurement market."
category: "Research"
added: 2026-12-08
source: "mcpservers.org /sitemap.xml and its fourteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-08 from 17:02Z and diffed against the 10:02Z capture on disk; mcp.so /feed read 2026-12-08 at 17:06Z and diffed against the saved 03:03 MST feed; the chatmcp/mcpso queue window #9196-#9230 read at 17:08Z; POST initialize, tools/list and tools/call on https://firmy.ai/mcp, https://formulaaudit.com/mcp, https://marchesdumaroc.com/mcp, https://appspy.nubri.co/mcp, https://vaultguard.nubri.co/mcp and https://api.nomado24.de/api/public/v1/mcp"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-08"
---

# MCP Server Discovery - December 8, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the night pass closed its capture at 10:02Z. The directory held four arrivals and one removal with no new product among them, and all three ships came from the queue: a Moroccan procurement market with price bands, an Excel formula audit, and the App Store review feed.**

```text
Window:     2026-12-08T10:02Z to 2026-12-08T17:02Z, about seven hours
Canonical:  14 numbered maps + priority + remote, all 200
Raw:        42,564 <loc> against 42,569; priority 268, remote 15
Union:      27,710 keys against 27,707, 4 additions and 1 removal
Feed:       200 at 157,962 bytes, 35 anchors, 35 distinct slugs, 30 stamps, 7 in and 6 out
Queue:      #9196-#9230, 35 filings beyond the 40-row read
Shipped:    3 servers with guides
```

## Canonical: four arrivals, none of them a product

All **16** server-bearing maps answered **200**. The fourteen numbered shards returned **42,281** raw `<loc>` entries against **42,286** at the night read, `priority-servers.xml` **268** and `remote-mcp-servers.xml` **15**, so the raw total moved from **42,569** to **42,564** while the keyed union rose from **27,707** to **27,710**.

| Per-map | Raw | Distinct |
|---|---|---|
| servers/1 | 4,151 | 1,987 |
| servers/2 | 2,516 | 1,990 |
| servers/3 | 2,981 | 1,994 |
| servers/4 | 3,178 | 1,999 |
| servers/5 | 3,318 | 1,996 |
| servers/6 | 2,896 | 2,000 |
| servers/7 | 5,896 | 2,000 |
| servers/8 | 2,752 | 2,000 |
| servers/9 | 2,627 | 2,000 |
| servers/10 | 2,575 | 2,000 |
| servers/11 | 2,518 | 2,000 |
| servers/12 | 2,405 | 2,000 |
| servers/13 | 2,396 | 2,000 |
| servers/14 | 2,072 | 1,709 |
| priority-servers | 268 | 34 |
| remote-mcp-servers | 15 | 1 |

The four additions are `echowave-video-mcp`, `sleuth-insights-mcp`, `snapshotarchive-mcp` and `stay-partners-mcp`. The first two are prior dispositions, not arrivals: a sweep page already recorded `echowave-video-mcp` as class-covered on media generation and `sleuth-insights` as a biopharma hold carried by Zetesis, Alpha Sophia and MedCP. The other two are bare slugs with no registry record and no detail route readable from this host, so they are recorded unattributed rather than inferred into products. The single removal is `github-com-htmlradar-htmlradar-tree-main-packages-mcp`, a repository-path form that already has a November 11 disposition.

**337 `lastmod` rows sit at or after the 10:02Z cutoff** and collapse to a much smaller key set, almost all of them restamps of long-held infrastructure listings (Browserbase, Opik, Convex, Coresignal, Cloud Run, logfire, Mailgun, globalping, Couchbase). None of the stamped keys is a new product.

## Feed: seven arrivals, six departures

The feed answered **200** at **157,962 bytes**, **35** anchors over **35** distinct `/servers/` slugs, **30** stamps and one `/agents/` card. Against the stored 03:03 MST document seven slugs arrived and six left:

- in: `careerboom` (16:13Z), `filesokay` (16:08Z), `mattering` (15:56Z), `snaptrade-portfolio` (15:36Z), `upwink` (15:20Z), `goop` (12:53Z), `endavu-mcp` (11:16Z)
- out: `3dstudio-co-ai-render`, `firmable-f55e90`, `freebeat-mcp`, `islam-museum-knowledge-graph`, `paara-connector-audit`, `vape-laws-tax-tools`

All seven arrivals were cross-referenced against the catalog index, the guide tree and every sweep page: zero hits on all three surfaces. They are recorded as holds below rather than shipped, because four of the seven are finance or jobs surfaces already deep in this catalog.

## Queue: #9196-#9230, 35 filings

The newest 40 issues read at 17:08Z carried **#9191-#9230**; everything above **#9195** is inside this window. The pass shipped three of them and held the rest with the shelf named.

## Shipped: three servers with guides, every one driven keylessly

**Marchés du Maroc** (issue **#9204**) - the first Moroccan procurement surface here, and the largest data set this catalog has taken from one endpoint. `initialize` **200** as `marches-du-maroc` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **14** tools, `platform_info` returning **4,641** open tenders, **150,820** tenders since **2017-11-19**, **329,145** purchase-order awards since **2024-01-01**, **17,754** companies and **4,325** buyers, `list_sectors` returning **41** sectors with open and total counts, `search_tenders` on `informatique` returning **461** matches with deadlines and the official `marchespublics.gov.ma` link on each row, `recent_awards` returning three awards published within three minutes (29,622 MAD over 7 quotes, 149,460 MAD over 25 quotes, 46,825.8 MAD over 15 quotes), `market_overview` on software returning **2,583** tenders worth **7,590,298,137.42 MAD** estimated with **107** open now, and `price_benchmark` returning two distinct bands: awarded purchase orders at p25 **12,000** / median **31,195.2** / p75 **80,158.87 MAD** over **2,216** samples, and tender estimates at p25 **336,000** / median **804,000** / p75 **2,040,000 MAD** over **2,296** samples. Limits recorded: an independent mirror whose own payload says only the official notice binds, awards only from 2024, French labels, and two populations that must not be mixed.

**Formula Audit XL** (issue **#9201**) - the first spreadsheet-structure audit here. `initialize` **200** as `formula-audit-xl` **1.0.0**, `tools/list` **200** with **3** tools, `list_checks` returning six named checks with the reason each matters, `audit_formulas` on a 13-cell P&L returning **9 findings in 5 checks** (a `G5 -> G6` loop, `[Budget.xlsx]` at `F5`, four hardcoded values including a typed `900` pasted over a formula at `D6`, `BrokenTotal = #REF!`, and two unused names), and `audit_workbook` on a hand-built **1,667-byte** .xlsx returning **7 findings in 4 checks** through the base64 path. Two schema refusals recorded as teaching: "Every cell needs a sheet name of 1 to 31 characters" then "Every cell needs an A1 address string". Limits recorded: reads formulas as stored, never calculates, 5 MB and 50,000 cells, .xlsx and .xlsm only.

**AppSpy** (issue **#9223**) - one keyless tool over Apple's public review feed. `initialize` **200** as `appspy` **1.0.0**, `tools/list` **200** with **1** tool, `app_store_reviews` on Duolingo returning a lifetime **4.72** from **5,674,227** ratings against a newest-hundred average of **3.79** (52/18/5/7/18 star mix), and on QuickBooks returning a lifetime **4.74** from **282,828** ratings against a newest-hundred average of **2.91** with per-version averages sliding to **2.3** on the current release, plus five specific one-star complaints dated 2026-12-03 and 2026-12-04. Limits recorded: newest-hundred only for the mix, per-country stores, no sentiment or topic clustering.

**Also catalogued by repair, not by discovery:** `firmy.ai` (Polish KRS and financial statements, issue **#9224**) already had a guide from **2026-11-03** but no entry in the catalog index, so the pass added the missing index row rather than a second guide. The driven re-test on the same endpoint returned **8** tools, `get_account` reporting `mode: free, authenticated: false` with Pro mode "not yet available", `search_companies` on CD Projekt returning **10** companies across active and deregistered entities, `get_company` on KRS **0000006865** returning NIP **734-286-71-48**, REGON **492707333**, share capital **99,910,510 PLN**, PKD **62.10.A**, **2024 revenue 985 mln zł**, **14** officers, **29** documents and sanctions and KNF clean while marking VAT, bankruptcy, beneficial owners and public aid `missing`, and `rank_companies` on revenue returning ORLEN at **294,976,000,000 PLN** with `revenue_basis` distinguishing sales from total.

## Held, with the shelf named

- **Finance shelf:** `endavu-mcp`, `snaptrade-portfolio`, `goop`, `upwink` (feed arrivals); **Cerfaless DPAE / INPI / DSNap** (**#9211-#9213**, French payroll and company-formation trio behind OAuth); **Aurum** and the **quantforge** hub (**#9229**, four local tools plus sandboxes).
- **Jobs shelf:** `careerboom`, **Nomado24 Remote Jobs** (**#9208**, keyless but the hiring shelf is the deepest in this catalog), **SuperKeep** notes and **TabiBuddy** travel are adjacent productivities.
- **Media and design generation:** `echowave-video-mcp`, **ImagineArt** (**#9199**), **Launch Videos** (**#9205**), **BrollBase** (**#9222**), **ShotLingo** (**#9202**).
- **Developer tooling:** **quantforge-mcp-hub** (**#9229**), **WireDag** (**#9209**), **KeepFix** (**#9203**), **SlopTotal** (**#9214**), **E-ROE Website Check-up** (**#9225**), **Keyless AI** (**#9215**).
- **Saturated or out of scope by precedent:** **Oriancy Sovereign B2B suite** (**#9226**, Apify-actor distribution, a standing hold class), **OLEG** (**#9218**, x402 pay-per-call), **OpenData** style x402 fleets, **battle-training-ladder** (**#9230**, games), **Cuba CAD** (**#9220**, Windows-only), **Sandchart** (**#9200**, crypto charting), **Zolid** (**#9193**, 3D generation), **TrailRunner Mini** (**#9210**, outdoor routing).
- **OAuth-gated with nothing driven:** **Chatporch** (**#9206**), **Eventory** (**#9207**), **Septena** (**#9216**), **Meetsh** (**#9198**), **Stridee** (**#9228**), **Treina Nóis Tickets** (**#9221**).
- **Driven and held on substance:** **VaultGuard** (**#9219**) answered keylessly as a single security-header grader, which the web-quality shelf already covers; **madOS** (**#9197**) is an AGPL CRM requiring a local install, so it stays a local-tier hold; **Marchés du Maroc's sibling "Nomado24"** answered keylessly with 3 tools and was held on the jobs shelf rather than on access.

## Listings: the named-target audit

- **mcpservers.org: LISTED.** Both slugs sit in this capture's union, `servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`, inside `servers/5.xml`. The detail route returned **403** with the Cloudflare interstitial on this read, which is the edge policy recorded since November 4 rather than a delisting; the last direct **200** on that route was December 7 at **78,312** bytes.
- **mcp.so: LISTED.** `/servers/corpusiq-docs` answered **200** at **855,987** bytes with the title "Corpusiq Docs MCP Server: Tools, Setup & Config". Filing **#3537** stays open since 2026-08-12 and was not refiled.
- **Glama: LISTED.** `/mcp/connectors/io.corpusiq/multi-source-mcp` answered **200** at **549,661** bytes, title "CorpusIQ - MCP Connector | Glama". The unclaimed servers surface and its stale "37+" description remain FLAG_MANUAL from the December 7 audit.
- **Smithery: RECORD PRESENT, PUBLIC PAGE CLOSED.** The registry record answered **200** at **214,127** bytes (`qualifiedName benoit-p/Cprusiq`, `displayName CorpusIQ`). The human routes remain 404 since the October 31 replatform; this is not a listing loss and not re-submittable.
- **Official MCP Registry: LIVE.** Four immutable records `io.corpusiq/multi-source-mcp` **1.0.0** through **1.0.3**, with **1.0.3** `isLatest` and the 40+ description.
- **Anthropic Connector Directory: NOT LISTED, UNCHANGED.** `anthropic_directory_watch.py` exit **0**, `scanned=1293 pages=3 total_reported=1293 listed=False hits=0`. Review status still lives only in the portal.
- **New-directory leg: dry, seventh consecutive measurement.** One web search returned seven results, all already tracked (McpFinder, mcp.directory, pickaplugin.com, sourceweft.com, mcptoplist.com, two editorial guides on advancelabs.dev and venturelist.app with no submission lane). No submission was typed into a repeat intake.

## Gates and records

Frontmatter validated across the tree before the push, the meta-description cap and page-metadata gate read on all three guides, the sweep index link check across every batch page, and the progress counts synced after staging. The `.last-sweep` ledgers in all four locations were appended, never rewritten.
