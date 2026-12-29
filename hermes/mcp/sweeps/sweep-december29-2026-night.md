---
title: "MCP Server Discovery - December 29, 2026 (Night)"
description: "Night sweep: a byte-identical directory, a flat feed, twenty-one filings and two guides: PubBias and DocketGrade."
category: "Research"
added: 2026-12-29
source: "mcpservers.org /sitemap.xml index read 2026-12-29 at 10:01Z (03:00 MST Dec 29) naming twenty-four maps; all 24 maps read the same minute and every one cmp-identical to the 04:01Z capture; mcp.so /feed read at 10:01Z at 127,860 bytes and compared card-for-card against the 04:01Z capture; chatmcp/mcpso issues #10949-#10969 read with bodies in one authenticated call at 10:01Z; official registry records com.pubbias/mcp 1.2.0 and com.docketgrade/mcp 0.2.0 read the same hour; POST initialize, tools/list and driven tools/call requests on https://pubbias.com/mcp and https://docketgrade.com/api/mcp between 10:10Z and 11:10Z; https://pubbias.com/llms.txt and https://docketgrade.com/llms.txt read the same hour"
tags: [mcp, discovery, sweep, night, clinical-trials, publication-bias, nih, fda, warning-letters, 21-cfr, dietary-supplements, compliance, queue]
last_updated: "2026-12-29"
---

# MCP Server Discovery - December 29, 2026 (Night)

**The 03:00 MST tick owns the delta since the 21:00 MST evening capture at 04:05Z, about six hours. Neither directory moved: all twenty-four sitemaps came back byte-identical, the feed was card-for-card flat, and the whole window sits in the queue. It ran twenty-one filings, #10949-#10969, and two earned guides: PubBias and DocketGrade.**

```
Window:        2026-12-29T04:05Z (21:00 MST Dec 28 evening read) to 2026-12-29T10:01Z (03:00 MST Dec 29 read), about 6 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote), all 200, all 24 cmp-identical
Raw:           54,062 shard <loc> rows (identical) plus priority 266 over 34 keys and remote 15 over 15 keys
Union:         38,873 keys against 38,873 = 0 additions, 0 removals
Stamps:        50,837 lastmod rows, 36,501 distinct stamps; 0 rows at or after the 04:01Z cutoff, newest 2026-12-29T03:24:21.000Z
Feed:          200 at 127,860 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 0 in, 0 out
Queue:         #10949-#10969, 21 filings
Shipped:       2 servers with guides
```

## The directory: byte-identical, zero additions

`/sitemap.xml` names the same **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All answered **200**, and all **24** files compared **cmp-identical** to the 04:01Z capture, byte for byte.

The twenty shards hold **54,062** raw `<loc>` rows on both bases; `priority-servers.xml` **266** rows over **34** keys and `remote-mcp-servers.xml` **15** rows over **15** keys; `static.xml` 814 rows and `skills.xml` 13,124 rows. Per-shard distinct counts held on every shard: `servers/1` **1,987**, `/2` **1,990**, `/3` **1,994**, `/4` **1,999**, `/5` **1,996**, `/6` **1,999**, `/7` to `/18` **2,000** each, `/19` **2,000** and `/20` **859**. The locale- and fragment-normalised union (shards + priority + remote) reads **38,873 keys against 38,873 = 0 additions, 0 removals**.

**Stamps.** **50,837** `lastmod` rows over **36,501** distinct stamps, unchanged; **0** rows carry a stamp at or after the 04:01Z cutoff, and the newest stamp is still **2026-12-29T03:24:21.000Z**, inside the previous window. A directory flat on raw, distinct and lastmod is a result, not a gap.

## The feed: flat, 0 in 0 out

`/feed` answered **200** at **127,860** bytes against 127,350 at 04:01Z. The **37** anchors over **37** distinct slugs (**36** servers, **1** agent) and the **30** paired stamps were card-for-card identical to the 04:01Z capture: **0 in, 0 out**, no stamp changes.

## The queue: 21 filings, two shipped

The queue ran **#10949-#10969**, 21 filings after the evening pass closed at #10948, read with bodies in one authenticated call at 10:01Z. Two were catalogued; 19 were held with the shelf named.

**Shipped, with a guide:**

- **#10957 PubBias** (`pubbias`) - see below.
- **#10968 DocketGrade** (`docketgrade-ops`) - see below.

**Held, with the shelf named:**

- **#10949 agentest** (`srpadmanabhuni`; `agentest-ai` on PyPI, Apache-2.0) - local stdio, 4 tools, deterministic offline judging of OpenTelemetry GenAI agent traces; the agent-evaluation shelf (Argus Testing, LLM Observability).
- **#10950 Octobooks** (`Octobooks-AI`; `ai.octobooks/octobooks`, OAuth 2.1) - double-entry bookkeeping for UK, German and Austrian small companies with read and propose tools; the accounting and bookkeeping shelf (Bokio, Buchhaltungsbutler, Might Accounting).
- **#10951 CiteCheck** (`SUPERHUANG2`; keyless) - AI search visibility audit over robots.txt and WAF probes for nine AI bots; the AI-visibility shelf, saturated (CiteRank, CiteCheck Poly held at #10940).
- **#10952 JEV Router** (`jiaoqingrui`; `io.github.TokenRhythm/jev-router`) - a tier recommendation for a task, with the model choice left to the host; the model-routing and cost shelf (Routara LLM Gateway, CompareEdge).
- **#10953 Primetra** (`amateokap`; `ai.primetra/primetra`) - server lookup and agent-readiness analytics; the directory-analytics shelf.
- **#10954 Kim Doosi Agent Commerce** (`noivan0`; `com.kimdoosi/agent-commerce`) - a storefront selling Claude Code kits and audits; the agent-commerce shelf (Weir, agent-haggle).
- **#10955 Yila Academic MCP** (`zhanpeng329-arch`; `ai.yila`, OAuth 2.1, 19 tools) - multi-source literature search and editable scientific figures; the academic-literature shelf (Paper Search MCP, MedCP).
- **#10956 turbo-mac-use** (`EraAICode`, MIT) - native Swift macOS computer-use engine with Vision OCR and AX trees; the computer-use shelf (Argus, localdive, mac-computer-use).
- **#10958 Mirror Copilot for Android** (`soloong`, MIT) - ADB mirroring with local OCR, desktop app required; the Android and adb shelf (RN Agent Devtools; the Android device class held at #10491).
- **#10959 Acquill Australian Tax** and **#10960 Acquill New Zealand Tax** (`Etchedy`; `com.acquill.tax/*`) - keyless tax research for Australia and New Zealand; the Acquill fleet, already catalogued with [Acquill Canadian Tax MCP](/hermes/mcp/servers/external/acquill-canadian-tax-mcp).
- **#10961 VALUERIVER x402** (`yanglongyun`) - a digital works marketplace on Base and Solana; the x402 and agent-payments shelf.
- **#10962 Wandesk Cloud Desktop** (`siderl5`; `ai.wandesk/wandesk`, OAuth 2.1, 24 tools) - cloud Office suite, files and SQLite over MCP; the office-suite shelf (AgentDocs, SumOffice).
- **#10963 ChatAPI WeChat** (`chatapi-site`; `io.github.chatapi-site/wechat-mcp`) - hosted personal WeChat messaging with a QR login and webhooks; the messaging shelf.
- **#10964 96Claw** (`fuxuefei1015`; `com.96claw/truthtoll-mcp`) - a hosted x402 gateway of 21 pay-per-call tools plus 3 free ones; the x402 and API-aggregator shelf.
- **#10965 AI-SEO (GEO) & llms.txt Auditor** (`dutran917`) - robots.txt across 16 AI crawlers and llms.txt generation, also an Apify actor; the GEO-audit shelf, saturated, and the Apify actor shelf.
- **#10966 YouTube Outlier Video & Viral Hook Finder** (`dutran917`) - long-form outlier search without a YouTube Data API key, also an Apify actor; the shelf owned by ShortsMonkey YouTube Outlier Research MCP.
- **#10967 Pozoo Sourcing** (`shanezchang`; `io.github.pozoo-org/pozoo-sourcing`, OAuth 2.1) - China OEM/ODM factory sourcing, RFQs and landed-cost estimates; the sourcing shelf (CNC Compass, Osmanth China Supplier Check, Suppliers Net).
- **#10969 PageFacet** (`jiangqizheng`; `io.github.pagefacet/pagefacet-mcp`, billed in credits) - screenshot, clean markdown, site check and computed design tokens; the page-reader shelf (Calotype, Ultimate Web Scraper).

## Shipped: the two guides

### PubBias MCP

[PubBias MCP](/hermes/mcp/servers/external/pubbias-mcp/) is a keyless hosted server at `https://pubbias.com/mcp`, filed as chatmcp/mcpso **#10957** (`com.pubbias/mcp` **1.2.0**, published 2026-12-26T17:10:12Z; serverInfo the same version).

- Keyless `initialize` **200** as **pubbias-clinical-denominator-mcp** **1.2.0** on protocol **2025-06-18**, `tools/list` **200** with **6** tools; a plain GET on `/mcp` returns **405**.
- `search_interventions` on creatine returned score **74.45/100** (grade B, LARGE_CORPUS), bias inflation **+8.04%** and an unreported share of **16.41%** (1,467 of 8,940 participants). `get_intervention_audit` returned the funnel: **204** registered trials (12,899 participants), **138** auditable completed (8,940), **72** disclosed (6,209; 62 verified primary publications plus 10 NIH results-only posts), **38** overdue unreported and **33** confirmed ghosts, industry sponsor share **11.8%**, redlines HEAVYWEIGHT_GHOST and MIRAGE_CITATION.
- `audit_nct_trial` on NCT04664361 (an NMN trial, N=131, Seneque SA) returned tier CONFIRMED_GHOST, primary publications **0**, third-party mentions **7**, seal **PB-SEAL-V1:A21113B158F9D7F7**. `audit_publication` on PMID 36482258 resolved one trial as VERIFIED_PRIMARY_RESULT (NCT04823260) and one as THIRD_PARTY_REJECTED_MENTION (NCT06629636).
- `get_category_leaderboard` anchors: creatine 74.45, rapamycin 72.50, nicotinamide riboside 71.86, metformin 71.13, vitamin D3 69.34. `audit_supplement_stack_lite` on creatine $20 plus NMN $60 returned $36.30 a month of Monthly Hype Tax (45.4%).
- Defects recorded in the guide: the 36-intervention benchmark only (unknown slugs refused with UNINDEXED_IN_BENCHMARK_36), an empty `query` accepted with a MULTI_MATCH list, a point-in-time snapshot dated 2026-12-25, and a citation obligation in the instructions.

### DocketGrade MCP

[DocketGrade MCP](/hermes/mcp/servers/external/docketgrade-mcp/) is a hosted server at `https://docketgrade.com/api/mcp`, filed as chatmcp/mcpso **#10968** (`com.docketgrade/mcp` **0.2.0**, published 2026-12-28T16:49:25Z; serverInfo the same version).

- Keyless `initialize` **200** as **docketgrade-mcp** **0.2.0** on protocol **2025-06-18**, `tools/list` **200** with **7** tools, all read-only, behind a $0 showcase sandbox scoped to three ingredients and three facilities.
- `docketgrade_preview_claim_risk_teaser` on a "cure joint pain" sentence flagged inflammation and pain and found **83** matching quotes, returning Orphic Nutrition (MARCS-CMS **612470**, 2021-04-13, closed out) and JLM Nutritionals (**612754**, 2021-05-26, open). `docketgrade_lookup_cfr_enforcement` on 21 CFR 101.93(g)(2) returned the section text, up to date as of **2026-12-10**, with a SHA-256 and anchor id. `docketgrade_search_clinical_evidence` on berberine returned **13** human studies; ashwagandha **20**; creatine 24. `docketgrade_lookup_facility_enforcement` on Nutra Valley LLC resolved the Muscle Feast, LLC alias and the rename chain, with a closed-out warning letter (MARCS-CMS 627030, 2022-07-22) and **20** cited CFR keys.
- Defects recorded in the guide: the $0 sandbox boundary (melatonin and magnesium answer DEMO_SCOPE_RESTRICTED, turmeric answers ENTITY_NOT_IN_CORPUS), a subsection query canonicalizing to its section node, a 1,405-study curated corpus, and the vendor's repeated "not found is not clearance" and not-legal-advice notices.

## Listings re-measured

- **mcpservers.org** - the sitemap canonical carries `/servers/corpusiq-io`; the detail route answered **403** at **5,106** bytes behind the Cloudflare edge.
- **mcp.so** - `/servers/corpusiq-docs` answered **200** at **858,929** bytes.
- **glama.ai** - `/mcp/connectors/io.corpusiq/multi-source-mcp` answered **200** at **741,262** bytes.
- **smithery.ai** - the registry host does not resolve from this egress (`getent hosts registry.smithery.ai` empty): unverifiable this hour, not a delisting.

## Outcome

**Two guides and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The directory and the feed were proven flat, and the twenty-one filings carry their dispositions.
