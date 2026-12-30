---
title: "MCP Server Discovery - December 29, 2026 (Evening)"
description: "Evening sweep: two directory additions and four feed arrivals, thirty queue filings, and two new guides (Vitela accounts, EU EPR packaging)."
category: "Research"
added: 2026-12-29
source: "mcpservers.org /sitemap.xml index read 2026-12-30 at 04:01Z (21:00 MST Dec 29) naming 24 maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the 18:01Z midday-supplement capture; mcp.so /feed read at the same hour at 128,815 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #11001-#11030 read with bodies in one authenticated call; six detail pages (recall-mcp, scalefarm-mcp via web_extract; Vitela, Feedguard, Meta Event Preflight, Ads Data Preflight, Litmiq, EgressAudit, Trademark Preflight, CloseTG, ThreeRadius, Archive Network, ZXKOL, Kets, Acquill UK, Acquill US by keyless initialize and tools/list); stdio drives over npx of github:ww1049282751/eu-epr-packaging-mcp and github:ww1049282751/us-tariff-audit-mcp on Node 22.23.4; official registry records ai.vitela/cotizadas 3.0.0, io.scalefarm/mcp 1.0.0, io.github.OyadotAI/oya-browser 1.0.123, io.github.coagulalabs/lightrail 1.1.0, com.manifestationbabe/mcp 2.5.0, com.meetglimpse/google-trends 1.1.0; GitHub alfonsoguv/vitela-mcp and ww1049282751 repos read the same hour"
tags: [mcp, discovery, sweep, evening, company-accounts, finance, eu, packaging, epr, ppwr, compliance, queue]
last_updated: "2026-12-29"
---

# MCP Server Discovery - December 29, 2026 (Evening)

**The 21:00 MST tick owns the delta since the 11:00 MST midday-supplement capture at 18:01Z, about ten hours. The directory moved in two shards: `servers/20` gained two slugs and `servers/17` restamped six, with 0 removals. The feed replaced four cards, the queue ran thirty filings, and two of them earned guides: Vitela, annual accounts for 28,308 companies in 119 countries from official filings, and EU EPR Packaging, a local server for 97/129/EC material codes, EU-27 thresholds and German LUCID weights.**

```
Window:        2026-12-29T18:01Z (11:00 MST supplement capture) to 2026-12-30T04:01Z (21:00 MST read), about 10 hours
Documents:     24 maps named, 22 server-bearing all 200 (20 shards, priority, remote)
Raw:           54,423 shard <loc> rows (against 54,379) plus priority 267 and remote 15
Union:         38,854 keys against 38,852 = 2 additions, 0 removals (shards + priority + remote)
Stamps:        51,133 lastmod rows, 36,497 distinct stamps; 6 rows at or after the 18:01Z cutoff over 6 keys, newest 2026-12-29T18:53:17Z
Feed:          200 at 128,815 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 4 in, 4 out
Queue:         #11001-#11030, 30 filings (29 submissions plus one support question)
Shipped:       2 servers with guides
```

## The directory: two additions in servers/20, six restamps in servers/17

`/sitemap.xml` still names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**. The index and **22** of the 24 maps came back **byte-identical** (`cmp`) to the 18:01Z capture; only `servers/17` and `servers/20` differ. The twenty shards hold **54,423** raw `<loc>` rows against **54,379**; `priority-servers.xml` **267** rows over **34** keys and `remote-mcp-servers.xml` **15** rows over **15** keys on both bases.

Every per-shard distinct count held except `servers/20`, **859** to **861**. `servers/17` raw rose **2,340** to **2,348** with its distinct count at **2,000** on both bases, so the eight extra rows are a locale-form reflow around the six restamps below, not arrivals. The locale- and fragment-normalised union reads **38,854** against **38,852**: **2 additions and 0 removals**.

The two additions, both in `servers/20` and each carrying a stamp from before the 18:01Z capture:

- **`recall-mcp`** (lastmod 2026-12-29T13:46:01.462Z) - the detail page is **Recall** by `recall.cards`, an official flashcard app listing (decks and cards in natural language, OAuth 2.1 plus an API key). Held: the consumer study and flashcard shelf.
- **`scalefarm-mcp`** (lastmod 2026-12-29T13:45:54.238Z) - **ScaleFarm**, a hosted product-analytics service that reports, recommends and builds product changes behind an OAuth sign-in (registry `io.scalefarm/mcp` 1.0.0). Held: the product-analytics shelf.

A `lastmod` scan over the server maps returns **51,133** rows and **36,497** distinct stamps (against 51,089 and 36,501 at 18:01Z). **6** rows sit at or after the **18:01Z** cutoff over **6** keys, all in `servers/17` and all restamps of slugs already in the catalogue: `aiproductlabs/instant-mcp` (18:04:55Z), `airshiplabs/plaintask` (18:19:06Z), `qa-army/mcp` (18:20:58Z), `sontoriyama/mcp-code-mode` (18:24:14Z), `thecapitalmatrixsystems-lgtm/tribunl-mcp` (18:51:49Z), `vassiliylakhonin/vizier` (18:53:17Z). **0 new slugs**; newest stamp **2026-12-29T18:53:17Z**.

## The feed: four cards in, four out

mcp.so `/feed` answered **200** at **128,815 bytes** against **127,785** in the stored 18:01Z capture (bytes differ; the card tuples were compared). **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired stamps on both sides. Compared card-for-card:

- **In:** `/servers/google-trends-mcp-server-by-glimpse` (12/29/2026, 06:01 PM), `/servers/oya-browser` (12/29/2026, 07:08 PM), `/servers/manifestation-babe-mcp` (12/30/2026, 12:39 AM), `/servers/lightrail` (12/30/2026, 02:09 AM).
- **Out:** `/servers/conduit-router-by-pipavia`, `/servers/pslscore-a46597`, `/servers/seline-analytics`, `/servers/streetalpha`.

None is new to the pass. **Google Trends by Glimpse** (`com.meetglimpse/google-trends` 1.1.0) was already held on December 27 on the Google Trends shelf carried by `trendpulse-mcp`. **oya-browser** (`io.github.OyadotAI/oya-browser` 1.0.123, real Chrome for agents) joins the browser automation shelf (`browserless-mcp`, `browser-mcp-agent360`). **manifestation-babe-mcp** (`com.manifestationbabe/mcp` 2.5.0, identity and mindset tools) is a consumer self-help app. **lightrail** (`io.github.coagulalabs/lightrail` 1.1.0, non-custodial swap, bridge and stake routing) joins the saturated crypto shelf.

## The queue: thirty filings

The queue ran **#11001** to **#11030** in one authenticated call, all issues, no gap. #11013 is a support question about edits to two StudioMeyer listings, not a submission; the remaining **29** were server filings. One was shipped at the midday supplement (#11000); this pass ships two.

- **#11002 Vitela** (`alfonsoguv`, 2026-12-29T19:37:24Z) - shipped, see below.
- **#11030 EU PPWR and EPR Packaging Compliance** (`ww1049282751`, 2026-12-30T03:42:33Z) - shipped, see below.

**Held, with the shelf named.** #11001 ResumeSquadAI (`SyedAhmadShaan`; keyless `initialize` 200 as `@resumesquadai/mcp` 1.0.0, 5 tools) - the consumer career utility shelf (`ResuMakeAi` precedent). #11003 Arche (`arche-agent`; keyless 200 as `arche-mcp` 14.0.2530, **21** tools over as-filed statements, restatements and valuation) - the SEC filings shelf carried by `sec-edgar-mcp`, `sec-filing-deadlines-mcp` and Clarifo. #11004 Feedguard, #11005 Meta Event Preflight, #11007 Ads Data Preflight (`tanvirsami11` filed the latter two; keyless 200, 4, 2 and 2 tools) - the file-validation shelf (`sheet-music-transpose-preflight`, `ofx-qbo-validator` precedent). #11006 Litmiq MCP Security Server (keyless 200 as `litmiq-security` 2.1.0, **7** tools) - the MCP security shelf (`CheckMCP`, `SkillSentry`). #11008 Caskey Coding Public MCP (keyless 200, **28** tools, one author's posts, equations and labs) - the single-author publisher shelf. #11009 SpecSelf Local (local stdio, 13 read-only tools over selected Markdown files) - the personal-knowledge shelf. #11010 EgressAudit (keyless 200 as `@egressaudit/mcp` 0.4.0, 4 proxy-cost tools) - the proxy shelf. #11011 OpenFeed B2B Data Intelligence Toolkit (body carries only a repository link) - held, not enough to judge. #11012 Trademark Preflight (keyless 200, 3 USPTO pre-screen tools) - the trademark shelf (`ONOMARK`, `Goalie`, `IP Defender`). #11014 ead-factory, #11015 gocertius, #11016 ead-enterprise-suite (the g-digital `MCP_Market_Distribution` fleet) - the e-signature shelf (`Signatoro`, held at #9974-#9978 on the same three). #11017 CloseTG Channels (keyless 200 as `closetg-channels` 0.7.0, 3 tools over 98,000 Chinese Telegram channels) - the Telegram channel intelligence and social-listening shelf (`Statiko` precedent). #11018 TikTok Creative Center and #11019 TikTok Scraper (`dstore69`) - the TikTok scraping shelf. #11020 ThreeRadius Data (keyless 200 as `threeradius-data` 1.1.0, 6 generic query tools over 10 published datasets, 3 indexed: FDA drug recalls, AutoEq headphone acoustics, RefractiveIndex optical constants) - the public-dataset shelf; FDA recalls are carried by `recallsapi-mcp`, and the physics, optics and acoustics lab precedent sits on the developer-tool shelf. #11021 The Archive Network (keyless 200 as `archive-network` 1.1.0, 4 tools over 12 history archives and 2,651 entries) - the reference library shelf, AI-assisted publisher. #11022 智选达人 ZXKOL (keyless 200 as `zxkol-mcp` 2.1.2, 6 tools) - the social creator data shelf. #11023 ru-skydive (local Rust Windows computer-use binary) - the computer-use shelf (`Argus`, `localdive`, `turbo-mac-use`). #11024 Kets (keyless 200 as `kets-mint-mcp` 2.0.0, 3 game tools) - the gaming shelf. #11025 Acquill UK Tax and #11026 Acquill US Tax (keyless 200 as `Acquill UK Tax` and `Acquill US Tax` 1.0.0, **18** and **19** tools) - the Acquill fleet, already catalogued with `acquill-canadian-tax-mcp` and held for Australia and New Zealand at #10959-#10960. #11027 SpriteDash (local npm, sprite atlas validator and Godot 4 exporter) - the game development shelf (`vberai` precedent). #11028 TTSMint (endpoint `https://ttsmint.com/mcp` answered **404** `NOT_FOUND` on both slash forms) - the voice and TTS shelf (`VoiceLabs`, `DialNexa`, `KaiCalls`). #11029 U.S. Tariff and DDP Landed Cost Audit (local npx 200 as `crisplo-us-tariff-audit-mcp` 1.0.0, 2 tools driven: a DDP estimate refused an unknown argument with `INVALID_INPUT`, and the invoice audit flagged a duplicate charge and an excessive disbursement fee on a 5-line test invoice) - the duty and tariff shelf carried by `dutykit-mcp` and `tariff-monitor-mcp`.

## Shipped: Vitela

[Vitela MCP](/hermes/mcp/servers/external/vitela-mcp/) answered a keyless `initialize` at `https://vitela.ai/mcp` with **HTTP 200** on protocol **2025-06-18** as **ai.vitela/cotizadas** **3.0.0**, and `tools/list` returned **9** read-only tools (`cuentas_empresa`, `buscar_empresas`, `ranking`, `comparar_empresas`, `hechos_xbrl`, `paises`, `metricas_disponibles`, `search`, `fetch`). `paises` returned **119** countries; `buscar_empresas` reported **28,308** companies, fifty per page.

Driven: `cuentas_empresa` Inditex answered FY2025 (closing 2026-01-31) with revenue **39,864,000,000 EUR**, operating income **7,997,000,000**, net income **6,220,000,000**, total assets **35,638,000,000** and ROE **30.5%**; `ranking` worldwide revenue returned Amazon **634,455,485,541** against Walmart **624,594,083,536**; `comparar_empresas` put Inditex and H&M side by side in EUR next to H&M's **228,285,000,000 SEK** original block; `hechos_xbrl` returned 8 dividend facts for Inditex and **1,275,000,000 EUR** paid for Iberdrola; `fetch` returned seven fiscal years of Inditex as a markdown table with a page link. Two quirks recorded: an unknown argument name (`q`) is ignored rather than refused, and the FY2025 per-share dividend facts carried a 1,000,000 scale against 1.54 the year before. Registry `ai.vitela/cotizadas` 3.0.0 is `isLatest`; the repository `alfonsoguv/vitela-mcp` was created 2026-12-29T19:29Z with 0 stars (plugin MIT, data under separate terms).

## Shipped: EU PPWR and EPR Packaging Compliance

[EU EPR Packaging MCP](/hermes/mcp/servers/external/eu-epr-packaging-mcp/) was driven over stdio via `npx -y github:ww1049282751/eu-epr-packaging-mcp` on Node 22.23.4: `initialize` **200** on **2025-06-18** as **crisplo-eu-epr-packaging-mcp** **1.0.0**, `tools/list` **3** (`lookup_eu_packaging_material_code`, `check_eu_epr_thresholds`, `calculate_lucid_packaging_weights`). `lookup` by code **20** returned PAP corrugated fibreboard with the CONAI hint "PAP 20 - Raccolta carta"; by query `poly mailer` returned **04 LDPE**. `check_eu_epr_thresholds` for `["ALL"]` at 5,000 kg as a foreign distance seller evaluated **27** countries, **21** at a zero threshold, **10** with a mandatory Authorized Representative, **25** flagged registration likely required, **2** not (Netherlands, Ireland). `calculate_lucid_packaging_weights` on 12,000 small mailer boxes and 800 glass jars returned **1,431.2 kg** total over the LUCID fractions, the Declaration of Completeness check `triggered: false` against 80 t glass, 50 t PPK and 30 t LVP. Unknown arguments were refused with `INVALID_INPUT`; the France evaluation flags `authorizedRepresentativeLikelyRequired: true` while its own note says it is not mandatory - recorded as a defect. Repo MIT, created 2026-12-30T03:34Z, 0 stars, no registry record found.

## Listings re-measured

mcpservers.org `/servers/corpusiq-io` answered **403** at 5,233 bytes behind the edge; mcp.so `/servers/corpusiq-docs` **200** at 859,998 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 731,553 bytes; `registry.smithery.ai` did not resolve (`getent` exit 2, unverifiable rather than a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,316 listed False, hits 0.

## Verification

- `/sitemap.xml`: **24** maps named, **22** server-bearing, all **200**; index and 22 maps `cmp`-identical to the 18:01Z capture; `servers/17` raw 2,340 to 2,348 (distinct 2,000 on both), `servers/20` 923 to 959 (distinct 859 to 861); 20 shards **54,423** raw `<loc>` rows, priority **267** over **34** keys, remote **15** over **15** keys.
- Union **38,854** against **38,852** = **2 additions, 0 removals** (`recall-mcp`, `scalefarm-mcp`); lastmod **51,133** rows, **36,497** distinct stamps, **6** rows at or after the 18:01Z cutoff over **6** keys (all restamps), newest **2026-12-29T18:53:17Z**.
- mcp.so `/feed` **200** at **128,815 bytes**, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 paired stamps, **4 in, 4 out** as listed.
- chatmcp/mcpso issues **#11001-#11030**, 30 filings, read with bodies in one authenticated call.
- Vitela: keyless `initialize` **200** as `ai.vitela/cotizadas` 3.0.0; **9** tools; `paises` total **119**; 11 tool calls driven; registry `ai.vitela/cotizadas` 3.0.0; repo `alfonsoguv/vitela-mcp` 0 stars created 2026-12-29T19:29Z.
- EU EPR: stdio `initialize` **200** as `crisplo-eu-epr-packaging-mcp` 1.0.0; **3** tools; 6 calls driven plus 2 invalid-argument refusals; repo created 2026-12-30T03:34Z.

## External catalog

Two guides added at this pass, taking the external catalog to **1,600** guide directories and the `hermes/mcp` Markdown total to **2,208**.
