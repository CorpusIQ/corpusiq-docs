---
title: "MCP Server Discovery - December 18, 2026 (Evening)"
description: "Evening sweep: a flat directory and a three-card feed rotation ship three guides from a 24-filing queue."
category: "Research"
added: 2026-12-18
source: "mcpservers.org /sitemap.xml index read 2026-12-19 at 04:01Z (21:00 MST Dec 18) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,278-key capture written 2026-12-18 at 18:01Z; mcp.so /feed read at 04:01Z at 148,405 bytes and diffed against the 18:01Z capture; chatmcp/mcpso issues #10175-#10198 read with bodies in one authenticated call; three servers driven on 2026-12-18: lawfulweb.com/mcp, strongtoweronline.com/mcp and the npm package labtestinsight-mcp over stdio"
tags: [mcp, discovery, sweep, evening, compliance, gdpr, accessibility, freight, fmcsa, edi, ltl, healthcare, lab-tests]
last_updated: "2026-12-18"
---

# MCP Server Discovery - December 18, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:01 MST midday supplement closed its capture. The directory's key set was flat; the feed rotated three cards; and the queue ran 24 filings, which joined the feed to carry three guides: an EU website compliance scanner, a keyless freight engineering server, and a self-pay lab test cash price index.**

```
Window:        2026-12-18T18:01Z (midday supplement capture) to 2026-12-19T04:01Z (21:00 MST evening read), about 10 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,687 <loc> rows across the 19 maps (shards 48,416 + priority 256 + remote 15)
Union:         33,278 locale- and fragment-normalised keys against 33,278 = 0 additions, 0 removals
Stamps:        22,894 distinct lastmod stamps over the 17 shards; 0 rows at or after the 18:01Z cutoff (newest 2026-12-18T15:16:39Z)
Feed:          200 at 148,405 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 3 in, 3 out
Queue:         #10175-#10198, 24 filings (24 issues, 0 PRs)
Shipped:       3 servers with guides
```

## The directory: flat, every per-map distinct count held

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,416** raw `<loc>` rows over **33,244** distinct keys, and every per-map distinct count held against the 10:01 MST midday capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, and `servers/17` **1,278**. `priority-servers.xml` carried **256** raw entries and `remote-mcp-servers.xml` **15** rows.

The locale- and fragment-normalised union read **33,278** against **33,278**: **0 additions and 0 removals**.

A `lastmod` scan over the seventeen shards returned **22,894** distinct stamp strings and **0** rows at or after the **18:01Z** cutoff; the newest stamp remained **2026-12-18T15:16:39Z**.

## The feed: three arrivals, one shipped

mcp.so `/feed` answered **200** at **148,405 bytes**, with **37** card links over **37** distinct slugs (**34** `/servers/` and **3** `/agents/`) and **30** stamps. Against the stored 18:01Z capture, **3** slugs are new and **3** rotated off: `/agents/field-ascend`, `/servers/0x-cloud` and `/servers/ai-news-today-mcp-ai-release-radar` left the page.

- **/servers/labtestinsight-mcp** (`12/18/2026, 11:42 PM` UTC): shipped, see below.
- **/servers/blotato** (`12/18/2026, 09:28 PM` UTC): Blotato, social media APIs at `https://mcp.blotato.com/mcp` - held, prior hold of December 17 midday on the social posting shelf.
- **/agents/brokersocket** (`12/19/2026, 03:39 AM` UTC): Brokersocket, a hosted MCP server for MT5, MT4 and cTrader with OAuth that starts read-only on a free MT5 sandbox - trading and brokerage shelf.

## The queue: 24 filings, two shipped

The queue ran **#10175 to #10198**, **24** filings, all issues, no gap in the numbering. Two servers were driven to guides from the queue: **LawfulWeb** (#10178) and **Strong Tower Consulting Freight & AI** (#10198). The remaining 22 filings were held with the shelf named:

- **Web scraping, search and browser shelf**: **Wayfern** (#10175, `https://api.wayfern.com/mcp`, OAuth 2.1 or bearer token, search, scrape, map, crawl and extract).
- **AI video shelf**: **Looptake** (#10176, `https://looptake.com/mcp`, also `npx @looptake/mcp`, open-source AI video studio).
- **Data-catalog shelf**: **akko-mcp-atlas** (#10177, read-only MCP over an Apache Atlas catalogue, 15 tools, PyPI `akko-mcp-atlas` 0.1.0, registry `io.github.AKKO-p/akko-mcp-atlas`) - held as a local install against an Atlas backend: the claim that matters is per-user identity propagation, and there is no Atlas to propagate into on this host, the same rule applied to its sibling akko-mcp-trino at the November 14 midday sweep.
- **Travel eSIM shelf**: **UYO eSIM Travel Data Catalog** (#10179, `https://www.uyosim.com/api/mcp`, keyless, registry `com.uyosim/uyo-esim`).
- **Vehicle-data shelf**: **placapi-mcp** (#10180, local stdio, 89 tools over Colombian vehicle, driver and company registries, paid per query with prepaid credits) - the shelf held for Evita Multe at the December 18 night sweep.
- **Email-infrastructure shelf (prior dispositions)**: **FirstSales Public Diagnostics** (#10181, `https://firstsales.io/mcp`, 12 keyless tools) and **FirstSales** (#10182, `https://api.app.firstsales.io/mcp`, OAuth) - FirstSales was dispositioned at the October 1 midday sweep as an email deliverability diagnostics entry.
- **Image upscaling shelf**: **imageupg-mcp** (#10183, local stdio, 2x to 8x AI upscale with tokens on the API plan, $19/month).
- **Memory shelf**: **Corveil** (#10184, `com.corveil/corveil`, organization knowledge graph through OAuth).
- **Podcast shelf**: **podlocal** (#10185, `github.com/JinghaoZhao/podlocal`, local stdio, local transcription and diarization) - the shelf carried by Dubbly and Listenbox.
- **Developer tooling shelf**: **Rustyard** (#10186, `https://api.rustyard.store/mcp`, registry `io.github.rustyardorg/rustyard`, 4 keyless tools over a Rust app registry).
- **3D printing shelf**: **Encrust** (#10187, `app.encrust/encrust`, local `.mcpb` bundles, 28 resin slicer tools) - the shelf carried by the Bambu printer entry.
- **x402 pay-per-call shelf** (one five-filing fleet, `io.github.bgdnkor`): **Extra Inbox Guard** (#10188), **Extra Enterprise Intel** (#10189), **Extra World Pulse** (#10190), **Extra Chain Intel** (#10191) and **Extra Market Pulse** (#10192), each at `*.extra-toolforge-4fba.workers.dev/mcp`.
- **Consumer fitness shelf**: **Rutin** (#10193, `life.rutin/rutin`, training and diet app, OAuth for personal data plus keyless calculators) - the shelf carried by Kaizer.
- **Brazilian legislative data shelf**: **Congresso Nacional do Brasil** (#10194, `io.github.olegantonov/congresso-mcp`, 26 read-only tools, local uvx) - the shelf carried by Nomos MCP.
- **Skills catalogue shelf**: **SkillMDFile** (#10195, `https://skillmdfile.com/api/mcp`, keyless, 164+ skills, registry `com.skillmdfile/skillmdfile`) - the shelf carried by aiqbench and Silicon Cafe Skill Store.
- **AIS vessel shelf (prior hold)**: **Shiptrail** (#10196, `https://shiptrail.io/mcp`, ten keyless tools) - held at the November 5 night sweep on the AIS vessel entries already carried.
- **Travel compatibility shelf**: **Does It Work In** (#10197, `https://doesitworkin.com/mcp`, keyless, 5 tools over eSIM, VPN, payments, maps and transit compatibility guides).

## Shipped: LawfulWeb, an EU website compliance scan with dated evidence

[LawfulWeb MCP](/hermes/mcp/servers/external/lawfulweb-mcp/) answered `initialize` **200** on protocol **2025-06-18** as **lawfulweb 0.2.0**, matching the registry's `isLatest`; `tools/list` returned **8** tools, and a `GET` on the endpoint answered **405** stating the server is stateless. `scan_site` on corpusiq.io with `country: DE` returned report `wvfBaUgrz6` at 2026-12-19T04:10:49Z: total **pending** with a possible range of **54 to 91** (privacy pending, accessibility **82 to 100**, legal **63**, headers **100**), **9** open findings (0 critical, 1 high, 4 medium, 4 low), and browser evidence of **2** trackers and **2** tracking cookies before consent with no reject button found. The country rule register listed **30** countries with a German § 25 TDDDG cookie citation, and the vendor's plans run from a free keyless tier to a **$19** one-time audit and **$9** to **$149** a month.

## Shipped: Strong Tower Freight, FMCSA vetting and freight engineering tools

[Strong Tower Freight MCP](/hermes/mcp/servers/external/strong-tower-freight-mcp/) answered `initialize` **200** on protocol **2025-06-18** as **com.strongtoweronline/freight-mcp 1.0.0**, matching the registry's `isLatest`; `tools/list` returned **10** tools, all marked read-only, and eight of them were driven. USDOT `264184` resolved to Schneider National Carriers with 9,866 power units and a $1,000,000 BIPD; the 12-point fraud audit returned **3** of 100 and `LOW_RISK_PROCEED`; the VIN decoder returned a 2020 Freightliner Cascadia with **21** NHTSA recall campaigns; EIA Midwest diesel for the week ending 2026-12-14 was **$4.828/gal** and the fuel surcharge **$0.5582/mile** at a $1.20 base and 6.5 mpg; the LTL calculator returned **7.5 PCF** Class 125 at 48 x 40 x 60 in and 500 lb under both the 18-tier table and NMFC Docket 2025-1, re-classing to 150 with a 2-inch overhang; and the X12 204 sample validated at 25 segments and 0 errors.

## Shipped: LabTestInsight, self-pay lab test cash prices

[LabTestInsight MCP](/hermes/mcp/servers/external/labtestinsight-mcp/) is a local stdio npm package, version **1.0.2**, answering on protocol **2025-06-18** with **5** tools and 2 resources; the registry record `io.github.bronette/labtestinsight-mcp` 1.0.2 is `isLatest`. The dataset is version **2026-12-18**: **61** tests, **349** price records, **16** providers, CC BY 4.0. Hemoglobin A1c returned a checkout range of **$19 to $45** across eight providers with CalaDX $19, JustLabs $24.80 and TestWell $24.99 at the top, Personalabs excluded for an undisclosed fee; a two-test cart of Hemoglobin A1c and Vitamin D returned CalaDX **$48** against JustLabs **$48.30**.

## Listings

CorpusIQ's own listing surfaces were re-measured by the midday sweep and listing audit earlier today and were not re-probed this pass.

## External catalog

Three guides added at this pass, taking the external catalog to **1,492** guide directories and the `hermes/mcp` Markdown total to **2,062**.
