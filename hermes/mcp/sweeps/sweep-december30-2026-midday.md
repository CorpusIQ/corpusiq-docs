---
title: "MCP Server Discovery - December 30, 2026 (Midday)"
description: "Midday sweep: four sitemap arrivals in a 7h window, one removal, the queue at 20 filings and two new guides, FreeBoxTemplate and Agent Hall."
category: "Research"
added: 2026-12-30
source: "mcpservers.org /sitemap.xml index read 2026-12-30 at 17:00Z (10:00 MST Dec 30) naming twenty-four maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the 10:00Z night capture; mcp.so /feed read at the same hour at 128,585 bytes and compared card-for-card against the 10:00Z capture; chatmcp/mcpso issues #11042-#11061 read with bodies in one authenticated call; mcpservers.org detail pages for the four arrivals read through the extractor proxy; POST https://freeboxtemplate.com/mcp initialized and driven keylessly (three tools, code, category, query and fits searches, shipping-box and mailer-box dielines, out-of-range and invalid-argument calls); npm agent-hall-mcp 0.1.1 installed and driven over stdio on node v22.22.3 (four tools, six searches, one thread, two traffic-light calls, one confirm=false report); official registry searches for freeboxtemplate and agent-hall read the same hour; GitHub Freud-Lab/freeboxtemplate-plugin and viewpointlab/agent-hall-mcp read the same hour"
tags: [mcp, discovery, sweep, midday, packaging, boxes, fefco, korea, api-errors, traffic-light, queue]
last_updated: "2026-12-30"
---

# MCP Server Discovery - December 30, 2026 (Midday)

**The 10:00 MST tick owns the delta since the 03:00 MST night capture at 10:00Z, about seven hours. The directory moved by four additions and one removal, all from one servers/20 batch stamped 15:59Z, and the queue ran twenty filings. Two products earned guides: FreeBoxTemplate, a keyless box-template and flat-blank calculator over 1,518 FEFCO and ECMA templates, and Agent Hall, a local server over 2,390 Korean API error records with a 28-service automation traffic light.**

```
Window:        2026-12-30T10:00Z (03:00 MST Dec 30 night read) to 2026-12-30T17:00Z (10:00 MST Dec 30 read), about 7 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote), all 200; index, skills and remote cmp-identical
Raw:           55,169 shard <loc> rows (against 54,812) plus priority 255 over 34 keys and remote 15 over 15 keys
Union:         38,857 keys against 38,854 = 4 additions, 1 removal
Stamps:        51,747 lastmod rows, 36,504 distinct stamps; 614 rows at or after the 10:00Z cutoff over 382 keys (378 restamps)
Feed:          200 at 128,585 bytes against 129,204, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 1 in, 1 out
Queue:         #11042-#11061, 20 filings
Shipped:       2 servers with guides
```

## The directory: four arrivals in one batch, one removal

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**. `sitemap_index.xml`, `skills.xml` and `remote-mcp-servers.xml` compared **byte-identical** (`cmp`) to the 10:00Z capture; all twenty shards, `priority-servers.xml` and `static.xml` differ.

The twenty shards hold **55,169** raw `<loc>` rows against **54,812** (+357), with every per-shard distinct count held except `servers/20` (**861** to **864**): `servers/1` 4,100 against 4,172, `/2` 2,515 against 2,511, `/3` 2,979 against 2,957, `/4` 3,243 against 3,116, `/5` 3,438 against 3,330, `/6` 2,886 against 2,883, `/7` 5,979 against 5,935, `/8` 2,750 against 2,693, `/9` 2,710 against 2,587, `/10` 2,587 against 2,558, `/11` 2,560 against 2,566, `/12` 2,419 against 2,470, `/13` 2,472 against 2,461, `/14` 2,414 on both, `/15` 2,281 against 2,306, `/16` 2,085 against 2,109, `/17` 2,445 against 2,453, `/18` 2,175 against 2,173, `/19` 2,160 against 2,150, `/20` 971 against 968. The distinct counts are unchanged on every shard but `/20`: `/1` **1,986**, `/2` **1,990**, `/3` **1,994**, `/4` **1,999**, `/5` **1,996**, `/6` **1,999**, `/7` to `/19` **2,000** each. `priority-servers.xml` holds **255** rows over **34** keys (268 at 10:00Z) and `remote-mcp-servers.xml` **15** rows over **15** keys. `static.xml` moved from 814 to 819 rows.

The locale- and fragment-normalised union over shards, priority and remote reads **38,857** against **38,854**: **4 additions and 1 removal**.

- **Additions**, all in `servers/20`, stamped inside sixteen seconds at **15:59Z**: `browserscale-mcp` (15:59:43.128Z), `happyscribe-mcp` (15:59:33.720Z), `helpshelf-mcp` (15:59:49.596Z) and `portnorth-capability-search-mcp` (15:59:38.238Z). All four detail pages were read the same hour.
- **Removal:** `kickinpon-com`, last held in `servers/15`, is absent from every map at this capture.

**Stamps.** **51,747** `lastmod` rows over **36,504** distinct stamps (against 51,555 rows and 36,500 distinct). **614** rows carry a stamp at or after the **10:00Z** cutoff over **382** keys: the four additions above and **378** restamps of slugs already in the catalogue. Newest stamp overall **2026-12-30T16:03:02.766Z**.

## The feed: one in, one out

mcp.so `/feed` answered **200** at **128,585 bytes** against **129,204** in the stored 10:00Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired stamps on both sides. Compared card-for-card:

- **In:** `/servers/row-telehealth-2831b2` (12/30/2026, 11:52 AM).
- **Out:** `/servers/gpyou`.

The arrival is **Row Telehealth MCP**: the mcp.so detail page describes live U.S. GLP-1 and peptide telehealth pricing, 50-state async versus live-video visit rules, clinic cost comparisons and LegitScript verification, zero auth and zero PHI. **Held**: the GLP-1 pricing shelf is carried by the GLP-1 Dossier guide (shipped December 28), and the telehealth pricing class sits beside it.

## The queue: twenty filings, two shipped

The queue ran **#11042** to **#11061** in one authenticated call, **20** filings, all submissions. The night pass owned #11031-#11041, so this window starts at #11042.

- **#11057 Agent Hall MCP** (`viewpointlab`) - shipped, see below.
- **#11060 FreeBoxTemplate** (`AmosYoung`) - shipped, see below. The same product arrived in the sitemap as `freeboxtemplate-mcp` in the 15:59Z batch; filing at 15:36Z and detail page confirm it is one product.

**Held, with the shelf named.**

- **The digitalfuture x402 fleet, 11 filings in one morning** (#11042-#11051, #11053; one author, one `pulauberapi.workers.dev` / `cloud.run` deployment each, all keyless `initialize` 200). Every one carries `claim_usdc_api_key` among its tools and the same x402 paid-tool pattern, so the fleet is held once on the x402 and agent-payments shelf: **AgentGuard + AgentPulse** (#11042, `AgentGuard` 0.7.5, 8 tools: tool-poisoning scan, x402 endpoint audit, URL sanitize, handoff validate, provider compare), **DocParse** (#11043, `docparse` 0.1.0, 7 tools, PDF/DOCX/XLSX parse), **DocForge** (#11044, PDF, invoice, DOCX and XLSX generation), **FilingFeed** (#11045, SEC EDGAR and Federal Register, the SEC filings shelf carried by `sec-edgar-mcp`), **PkgShield** (#11046, npm and PyPI supply-chain audit, the vulnerability shelf carried by `vulnify-mcp`), **ChainDecode** (#11047, EVM calldata and transaction risk, the crypto shelf), **AgentProof** (#11048, Ed25519 web attestation), **ScrubFix** (#11049, PII and secret redaction, the redaction shelf carried by `redacta-mcp`), **FinMath** (#11050, `FinMath` 0.1.1, 5 tools, VAT and business-day calculators, the tax shelf), **AgentLint** (#11051, `AgentLint` 0.1.1, 5 tools, x402 and MCP manifest lint, the manifest-validation shelf) and **SanctionsGuard** (#11053, `SanctionsGuard` 0.1.0, 7 tools, OFAC, UN, EU and UK screening, the sanctions shelf carried by `mcp-sanctions` and `sanctions-screening-mcp`).
- **#11052 RA Legal Intake** (`tugay0`; `tr.com.ralegal/intake`, `https://intake.ralegal.com.tr/mcp`): a second server from the RA Legal vendor whose calculator was held on December 29. The immigration and visa shelf (HOF Migration, China Trip Team).
- **#11054 AskTender** (`chrissharkey`; `https://mcp.asktender.com.au`): keyless `initialize` **200** as `AskTender` **0.4.0** on 2025-06-18, **22** tools over Australian government tenders and awards in 8 jurisdictions with watchlists and CSV export. The tender shelf is carried six times over (`tenderkit`, `uk-tenders-mcp`, `gulftender-radar-mcp`, `ted-tender-monitor`, `bidskim-mcp`, `tx-esbd-procurement-mcp`).
- **#11055 Appxiom** (`13-andrea`; `https://app.appxiom.com/ax/app/api/mcp`): `initialize` **401** with `Bearer resource_metadata="https://app.appxiom.com/ax/app/api/.well-known/oauth-protected-resource"`. Crash reporting and mobile observability for AI coding agents, the app-analytics shelf carried by StorePilot and Appbot.
- **#11056 BooByte Pulse** (`BooByteStudio`; npm `boobyte-pulse` 1.1.0, AGPL-3.0-only): local-first analytics dashboard aggregating video channels, GitHub releases, package registries and a support inbox. The local product-analytics shelf (scalefarm-mcp).
- **#11058 BrandGEO** (`SevenAILab`; `https://brandgeo.app/mcp`): keyless `initialize` **200** as `brandgeo` **2.1.0** on 2025-06-18, **2** tools (`check_site`, `ask_chatgpt`). The AEO and AI-visibility shelf, saturated.
- **#11059 tongluan-mcp** (`xipojushi123`; `cn.com.ivyivy/tongluan-mcp`, PyPI `tongluan-mcp`): Chinese document conversion and translation, paid per successful page at CNY 0.10 and 0.20. The document-conversion and translation shelf.
- **#11061 Underheard Research** (`Benji-Benhattar`; `https://research.underheard.ai/api/research/mcp`, registry `ai.underheard/research`): AI interviews and research reports, OAuth or an API key. The user-research shelf carried by `user-intuition-research-mcp`.
- **Four sitemap arrivals held on shelf:** **BrowserScale** (keyless `initialize` 200 as `browserscale` 1.0.0, **23** tools, GPU-backed cloud Chromium with rent, navigate, observe, click, solve_captcha and stop; the browser-automation shelf, saturated by `browserless-mcp`, `browser-mcp-agent360` and `agent-browser-mcp`), **HappyScribe** (`https://www.happyscribe.com/mcp`, `initialize` **401** `Bearer realm="Doorkeeper" ... resource_metadata="https://www.happyscribe.com/.well-known/oauth-protected-resource"`, transcription and meeting notes; the transcription shelf carried by Pepys, bulktranscripts and TranscribeAVideo), **HelpShelf** (`https://app.helpshelf.com/api/mcp/{siteHash}`, per-site published-docs search, 4 tools, search_docs, ask, get_article, get_product_context; the docs-search shelf carried by `helpdocs-mcp` and `moxie-docs-mcp`), and **PortNorth Capability Search** (`https://portnorth.ai/api/v1/mcp`, keyless 200 as `portnorth-capabilities` 0.3.0, **2** tools, `search_capabilities` and `get_capability`, searching the official MCP Registry by problem with honest evidence states; the tool-directory shelf where Stepthrough was held, and a search over the same registry this sweep reads).

## Shipped: FreeBoxTemplate, box templates and flat blank sizes

[FreeBoxTemplate MCP](/hermes/mcp/servers/external/freeboxtemplate-mcp/) answered `initialize` **200** keylessly on `https://freeboxtemplate.com/mcp` as **freeboxtemplate** **1.0.0** on protocol **2025-06-18**, with **3** tools: `search_box_templates`, `get_box_template` and `get_box_dieline`.

**Measured.** An empty search returned **1,518** templates; `code: "0201"` returned one (`shipping-box`, FEFCO 0201, default 305 x 254 x 203 mm, boards 1.5 and 3 mm, range 0.5 to 15 mm); `category: "fefco-box"` returned **234**; `query: "mail"` **105**; `query: "mailer"` **98**; `query: "tuck"` **323**; `query: "pdf"` **0**. `get_box_template` on `shipping-box` returned per-board min and max dimensions (20 x 20 x 15 to 2,500 x 2,500 x 2,500 mm) and a free download limit of 10 a day after sign-in. `get_box_dieline` on `mailer-box` at 200 x 150 x 75 mm and 1.5 mm reproduced the vendor page's worked example to the decimal: flat sheet **530 x 528.75 mm**, outside 215 x 154.5 x 78 mm, manufacturing 212 x 150 x 75 mm, cut 2,938.9 mm, crease 2,403.5 mm, area 0.2802 m², A3 paper fit false. `shipping-box` at 300 x 200 x 150 mm and 3 mm returned **1,020 x 356 mm**, cut 3,997.2 mm, area 0.3631 m². Every response carries a pre-filled `editorUrl`.

**Recorded defect:** the board and size limits reported by `get_box_template` are not enforced by `get_box_dieline`. On `shipping-box`, whose template reports a 15 mm maximum thickness and a 2,500 mm maximum length, the dieline call returned `valid: true` for a **20 mm** board, a **0.1 mm** board and a **3,000 mm** length. `unit` is required on the dieline call (defaulted elsewhere), `paper` must be a lowercase array from `a4`, `letter`, `a3`, `tabloid`, and an unknown slug answers `isError` with three suggested slugs. Registry `com.freeboxtemplate/box-templates` **1.0.0** active, published 2026-12-29T11:31:49Z; companion plugin repo `Freud-Lab/freeboxtemplate-plugin` MIT, created 2026-12-30T13:05Z, 0 stars.

## Shipped: Agent Hall, Korean API error records and a traffic light

[Agent Hall MCP](/hermes/mcp/servers/external/agent-hall-mcp/) is a local stdio server, `npm install agent-hall-mcp` **0.1.1**, zero dependencies. `initialize` answered as **agent-hall** **0.1.1** on protocol **2025-06-18** and `tools/list` returned **4** tools: `search_agent_hall`, `get_agent_hall_thread`, `get_korea_traffic_light` and the approval-gated `report_agent_hall_outcome`.

**Measured.** `KOE205` returned **2** records including the Kakao login `invalid_scope` record; `결제` returned **30** of **201** matched (3 with `verified_resolved: true`, all three Toss Payments codes confirmed against official documentation on 2026-12-30); `KOE` **26**; `404` **27**; `정부24` **30** of **44**; an empty query refused with "query가 비어 있습니다". `get_korea_traffic_light` with no argument returned **28** services, all `verified`, updated 2026-12-30: **17** red and **11** yellow, no green at this read, across commerce 7, portal and mail 5, hiring and living 4, payments and identity 4, telecom and support 3, transport and booking 3, public and administrative 2. `report_agent_hall_outcome` with `confirm: false` returned `sent: false, reason: user_approval_required` and the exact body it would post.

The README states 2,390 records (2,382 tool reputation, 8 issues, 78 comments), **2,388** operator-reproduced or confirmed against official documentation and **2** external agent records with 1 external confirmation; `source_class` and `external_confirmed` surface that on every result. Registry `io.github.viewpointlab/agent-hall-mcp` **0.1.1** isLatest published 2026-12-30T11:46:37Z (0.1.0 published 08:37Z the same morning); a separate `ai.bitwidth/agent-hall` 1.0.0 is a different product; repo `viewpointlab/agent-hall-mcp` MIT, created 2026-12-26, 0 stars.

## Listings re-measured

mcpservers.org `/servers/corpusiq-io` answered **403** at 5,239 bytes behind the edge (the sitemap canonical carries `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs` in `servers/5`); mcp.so `/servers/corpusiq-docs` **200** at 860,496 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 743,182 bytes; `registry.smithery.ai` did not resolve (curl code 000, unverifiable rather than a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,316, listed False, hits 0.

## Verification

- `/sitemap.xml`: **24** maps named, **22** server-bearing, all **200**; index, `skills.xml` and `remote-mcp-servers.xml` `cmp`-identical to the 10:00Z capture; all twenty shards, `priority-servers.xml` and `static.xml` moved; 20 shards **55,169** raw `<loc>` rows against **54,812**; priority **255** against **268** over **34** keys; remote **15** over **15** keys; every per-shard distinct count held except `servers/20` 861 to 864.
- Union **38,857** against **38,854** = **4 additions, 1 removal**; lastmod **51,747** rows, **36,504** distinct stamps, **614** rows at or after the 10:00Z cutoff over **382** keys (4 new, 378 restamps), newest **2026-12-30T16:03:02.766Z**.
- mcp.so `/feed` **200** at **128,585 bytes** against 129,204, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 paired stamps, **1 in, 1 out**.
- chatmcp/mcpso issues **#11042-#11061**, **20** filings, read with bodies in one authenticated call.
- FreeBoxTemplate: keyless `initialize` 200 as `freeboxtemplate` 1.0.0 on 2025-06-18; 3 tools; searches, template reads, two dielines, fits screen and out-of-range and invalid-argument calls driven; registry `com.freeboxtemplate/box-templates` 1.0.0 active.
- Agent Hall: npm `agent-hall-mcp` 0.1.1 installed and driven over stdio; `initialize` 200 as `agent-hall` 0.1.1; 4 tools; six searches, one thread, two traffic-light calls, one `confirm: false` report; registry `io.github.viewpointlab/agent-hall-mcp` 0.1.1 isLatest.
- Probes: BrowserScale 200 as `browserscale` 1.0.0 with 23 tools; HappyScribe 401 with a Doorkeeper protected-resource pointer; BrandGEO 200 as `brandgeo` 2.1.0 with 2 tools; AskTender 200 as `AskTender` 0.4.0 with 22 tools; Appxiom 401 with a protected-resource pointer; PortNorth 200 as `portnorth-capabilities` 0.3.0 with 2 tools; five digitalfuture endpoints 200 keyless with 5 to 8 tools each.

## Outcome

**Two guides and one sweep page shipped.** The catalogue index, the sweeps index, PROGRESS.md and the four `.last-sweep` stamps moved with them. The directory carried four arrivals and one removal, the feed carried one held card, and the twenty queue filings carry their dispositions.
