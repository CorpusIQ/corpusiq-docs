---
title: "MCP Server Discovery - December 19, 2026 (Evening)"
description: "Evening sweep: a flat directory, three feed cards, 33 queue filings and four guides, from accounting standards to trading card sales."
category: "Research"
added: 2026-12-19
source: "mcpservers.org /sitemap.xml index read 2026-12-20 at 04:01Z (21:01 MST) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,526-key capture written 2026-12-19 at 18:01Z; mcp.so /feed read at 04:01Z at 144,341 bytes and diffed against the 18:01Z capture; chatmcp/mcpso issues #10242-#10274 read with bodies in one authenticated call; six endpoints driven on 2026-12-20: mcp.aurgus.com/api/mcp, mcp.thecardapi.com/api/mcp, eikino.com/mcp, atlas-worker.hosamhosaam5.workers.dev/mcp/public, mcp.so listings and the official registry"
tags: [mcp, discovery, sweep, evening, accounting, trading-cards, media, csv]
last_updated: "2026-12-19"
---

# MCP Server Discovery - December 19, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:01 MST midday supplement capture. The directory was flat to the key, the feed rotated three cards, and the queue ran 33 filings. Four guides came out of the window: an ASC 606 and 842 calculator with paragraph citations, a trading-card sales dataset, a media geolocation and AI-detection check, and a CSV pre-import QA pass.**

```
Window:        2026-12-19T18:01Z (midday supplement capture) to 2026-12-20T04:01Z (21:01 MST evening read), about 10 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,962 <loc> rows across the 19 maps (shards 48,705 + priority 242 + remote 15)
Union:         33,526 locale- and fragment-normalised keys against 33,526 = 0 additions, 0 removals
Stamps:        48,705 lastmod rows on the server maps, 23,137 distinct stamps; 159 rows at or after the 18:01Z cutoff over 115 keys, all held restamps (newest 2026-12-19T23:06:47Z)
Feed:          200 at 144,341 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out
Queue:         #10242-#10274, 33 filings (33 issues, 0 PRs)
Shipped:       4 servers with guides
```

## The directory: flat to the key, raw trimmed

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,705** raw `<loc>` rows against 48,841 at the 11:01 MST capture (-136 raw); `priority-servers.xml` carried **242** raw entries over **34** distinct keys (raw 228 to 242, distinct held) and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held against the 11:01 MST capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, `servers/17` **1,526**. The raw totals inside the maps moved both ways while the distinct counts stood still (`servers/3` 2,954 to 2,889, `servers/10` 2,514 to 2,552, `servers/1` 4,130 to 4,071): a URL-form reflow, not an arrival or a removal.

The locale- and fragment-normalised union read **33,526** against **33,526**: **0 additions and 0 removals** (**33,527** with the remote map unioned in). A `lastmod` scan over the nineteen server-bearing maps returned **48,705** rows and **23,137** distinct stamp strings. **159** rows at or after the **18:01Z** cutoff collapsed to **115** distinct normalised keys, every one present in the baseline (restamps of existing listings); the newest stamp on any map was **2026-12-19T23:06:47Z**.

## The feed: three arrivals, all held

mcp.so `/feed` answered **200** at **144,341 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 18:01Z capture, **3** slugs are new and **3** rotated off: `/servers/rocket-sloth`, `/servers/taxsale-intelligence` and `/servers/traceroot` left the page.

- **/servers/promptsaver** (`12/19/2026, 10:15 PM` UTC): PromptSaver, saved and improved prompts inside Claude, ChatGPT and other MCP apps, endpoint `https://promptsaver.com/api/mcp`, OAuth sign-in (initialize **401**, `-32001` "Sign in to PromptSaver to use this connector.") - prompt manager shelf (Promethic precedent, held).
- **/servers/bluebnc-yachting-luxury-yacht-charter-61b22b** (`12/19/2026, 09:35 PM` UTC): Bluebnc Yachting, luxury yacht charter search and availability for Mallorca, the French Riviera, the Bahamas, St Barth and the British Virgin Islands, 9 read-only tools, endpoint `https://www.bluebnc.com/mcp`, keyless `initialize` **200** as `bluebnc-yacht-charter` **1.9.0** - consumer travel and charter shelf (The Charter Desk #6506 held).
- **/servers/heyalgo** (`12/19/2026, 08:58 PM` UTC): HeyAlgo by Algominds, a hosted OAuth 2.1 server for B2B sales, buying-signal prospecting and verified work email enrichment, endpoint `https://app.heyalgo.ai/api/mcp`, **401** with `resource_metadata="https://app.heyalgo.ai/.well-known/oauth-protected-resource"` - B2B GTM and lead-generation shelf (SyncGTM, Leadbay, Deeplead, Vibe Prospecting).

## The queue: 33 filings, four shipped

The queue ran **#10242 to #10274**, **33** filings, all issues, no PRs and no gap in the numbering. Four were driven to guides (Aurgus, The Card API, Eikino, ATLAS), twenty-nine were held with the shelf named:

- **Exam-prep shelf**: PTE Mate #10242 (PTE Academic and Core practice, marking, visa score tables and PTE-to-IELTS conversion, 8 keyless tools - the shelf carried Gavel Prep).
- **Consumer fitness shelf**: Seto Coach #10243 and seto #10258 (personal-trainer briefings and a gym workout tracker, OAuth 401 both - the shelf carried Rutin and Kaizer).
- **Desktop-app gate**: Devtop #10244 (Mac app runs local dev projects, macOS only, local stdio) and Zush #10270 (closed-source file renamer; macOS and Windows apps required).
- **Local home-services shelf**: Flathead Pressure Washing & Soft Wash #10245 (4 keyless read-only tools for one company - the shelf carried usa-carpet-couch-cleaning and placefeed).
- **Agent-security shelf**: lelu-mcp #10246 (policy allow, deny, human review or redirect before an agent acts; prompt-injection scan and tool-definition pinning; local stdio, MIT - the shelf carried glc PromptGuard and Poison Armor).
- **Property data shelf**: CurbScoop #10247 (NYC deeds, mortgages and violations; **401** Bearer realm CurbScoop, account and connection key; the shelf carried PropRaven, DFX and Placestack).
- **Rental and housing shelf**: RentReboot #10248 (13 tools, public NYC asking-rent percentile data keyless beside OAuth renter tools; the shelf carried AskRentAI and the rent-roll class).
- **Prior disposition**: Wine Labs #10249 (held in the October 21-23 sweeps).
- **Memory and knowledge-capsule shelf**: clonemy #10250 (local stdio capsule reader and projector; the shelf carried Corveil and the memory entries).
- **Regional legal shelf**: Laws.sg #10252 (**403** Cloudflare challenge on probe), MyLaw.my #10253, BruneiLaws #10254 and SriLaws #10255 (**401** each) - one Aturio four-country law fleet, held on the regional legal shelf (LEGAION, aka-recht, Specter Cite, Zitierfest).
- **x402 paid shelf**: SOLQUANT-402 #10256 (12 read-only tools, discovery keyless, paid per call in USDC on Base or Solana).
- **Crypto swap and bridge shelf**: AgentRoute #10257 (8 keyless tools, 59 chains, bridge and DEX quotes and unsigned transactions - the shelf carried MarsEdge, PNL and XRPLHub).
- **Monitoring shelf**: Moni Watch Cloud #10259 (9 keyless tools: webhook bins, mock endpoints, HTTP security probe, MCP endpoint probe with a schema hash, DNS/email audit, page diff - the shelf carried RealUptime, Drumbeats, HostTracker, StillOnline, APIzone, StatusGrove and Telebee).
- **Apify actor shelf**: E-commerce Price Monitor #10260 (Amazon, eBay and Shopify actor behind `mcp.apify.com`, publisher `benthepythondev00`).
- **Regional events shelf**: Pulse #10262 (live Israel event data, 20 tools, discovery keyless, calls need an x-api-key from `POST /v1/keys` or OAuth).
- **Social posting shelf**: SNS Crosspost #10263 (X, Instagram and Threads posting via Buffer, local - the shelf carried Blotato and ViceVox).
- **Music and score utility shelf**: musicxml-transposer-mcp #10264 (zero-dependency local stdio MusicXML transposer).
- **Agent infrastructure shelf**: RetrySafe #10266 (idempotency wrapper and double-action test tool for agent calls).
- **Computer-use shelf**: localdive #10267 (local screen, input and voice tools with local models - the shelf carried NullG, computer-use-mini and TandemClick).
- **Astrology shelf**: Ascendant Chart #10268 (3 keyless tools over 98 astrology calculators - the shelf carried JYOTISH.info, Soul Yatri and fatesign-bazi).
- **Media utility shelf**: Spork #10269 (**401** with `resource_metadata="https://mcp.spork.run/.well-known/oauth-protected-resource/mcp"`, scope `tools:read tools:execute`; screenshots, markdown, PDF, whisper and image generation - the shelf carried Varosity and Superpowers).
- **Prior hold**: battle.training #10272 (a sixth filing, held on the gaming shelf at #10156).
- **API-hub aggregator shelf**: Zyla API Hub Catalogue #10273 (44 tools rewriting 38 Zyla API Hub listings on Listingrail, publisher `benthepythondev00`; the standing aggregator ruling).
- **Engineering verification toolkit shelf**: Teleion Org Brain #10274 (7 keyless tools: SOP compile, CAD/BOM verify, Pareto frontier, an audit-rule kernel and a verified permit corpus search of 15,043 records - a deterministic toolkit behind an org-brain name).

## Shipped: Aurgus, ASC 606 and ASC 842 calculators with citations

[Aurgus MCP](/hermes/mcp/servers/external/aurgus-mcp/) answered `initialize` **200** on protocol **2025-06-18** as `aurgus` **1.0.2** (build `a73994b`) with **5** tools (`calculate`, `explain`, `help`, `request_real_run`, `aurgus`). Driven keyless: `calculate` for a 36-month lease at **$3,000** a month and **6%** returned a **$98,613.05** lease liability and right-of-use asset with a 36-period schedule (period 1 interest **$493.07**, ROU amortisation **$2,506.93**, closing liability **$96,106.12**; the present value reproduces by hand); `revenue_606` allocated **$100,000** as **$60,000** and **$40,000**; `trade_spend_606` split a **$5,000** payment into **$3,000** expense and **$2,000** revenue reduction (**ASC 606-10-32-26 / 705-20-25-2**); `explain` returned `reduction_of_revenue` for a customer rebate with **ASC 606-10-32-25**; `commission_340_40` stopped at `needs_input` asking whether the cost is recoverable. Registry **com.aurgus/aurgus 1.0.1** `isLatest` (server reports 1.0.2); self-serve Pro **$600 a month**, first close free.

## Shipped: The Card API, trading card sold prices

[The Card API MCP](/hermes/mcp/servers/external/thecardapi-mcp/) answered keyless `initialize` **200** on **2025-06-18** as `thecardapi-mcp` **2.0.0** with **4** tools: `find_catalog_cards` (query, set, number, year, limit 12), `search_sales` (title or `ucid`/`cfid`/`usid`/`urid` ids, grader, grade, platform, listing type, dates, limit 100), `get_sale` and `get_catalog_card` (market block: 30/90/365-day sales counts, last sale, raw and per-grade medians, 90-day trend). Both `find_catalog_cards` and `search_sales` answered **HTTP 200** with `isError: true` and `structuredContent {"status": 401}` - key required at https://www.thecardapi.com/pricing. Vendor claims **44M+ sales** and **16.7M+ cards**; new keys get **14 days of Builder** then Free (**2,000 rows a day, 30-day history**); platforms listed on the status page include eBay, Fanatics Collect, Goldin, TCGplayer and Yahoo Auctions Japan. Registry **io.github.etsafe11/thecardapi-mcp 2.0.1** `isLatest` (endpoint reports 2.0.0).

## Shipped: Eikino, photo geolocation and AI-media checks

[Eikino MCP](/hermes/mcp/servers/external/eikino-mcp/) answered keyless `initialize` **200** on **2025-06-18** as `eikino` **1.0.0** with **3** tools: `locate_media` (place, country, coordinates, confidence and radius for a photo or 1 to 4 frames; 1 check when found, 0 when unknown), `detect_ai_media` (1 to 6 frames, likelihood, 0 to 100 score, AI artifacts and real-footage signs; 1 check) and `get_credits`. `get_credits` and `locate_media` without a key returned **HTTP 401** `{"error": "unauthorized", "message": "Send an API key: Authorization: Bearer <key>"}` with no `WWW-Authenticate`. Docs: key at `/account/api`, checks from **$4.90 for 25** valid 365 days, **120 requests a minute** per key. Registry **com.eikino/eikino 1.0.1** `isLatest` (endpoint reports 1.0.0).

## Shipped: ATLAS, CSV pre-import QA

[ATLAS MCP](/hermes/mcp/servers/external/atlas-data-qa-mcp/) answered keyless `initialize` **200** on **2025-06-18** as `io.github.hosamhosaam5-ops/atlas` **1.0.1** with **8** tools. `atlas_preview_qa` on a dirty 4-row CSV returned **rows_in 4, rows_out 2**, `dropped_empty_rows 1`, `duplicates_removed 1`, `cells_trimmed 2`, `cells_emptied_to_null 5` with the cleaned preview and change log; a 4-field row under a 3-column header was refused (`CSV_ROW_WIDTH_MISMATCH`, `charged: false`). `atlas_verify_preview` rejected `alice@example.com` as `reserved_domain` and returned `mail_readiness: review` for `corpusiq.io` (MX, SPF and DMARC present; flag `rdap_not_registered_but_dns_present`). Paid tiers are x402 only in USDC on Base: **trial $0.01 / 200 rows** once per customer, **agent $1 / 1,000 rows**, **standard $15 / 5,000 rows**; `atlas_data_qa_x402` returned a live x402 v2 challenge. Registry **io.github.hosamhosaam5-ops/atlas 1.0.1** `isLatest`.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both detail pages answered **200** (75,814 bytes, 57 mentions; 95,583 bytes, 166 mentions); **mcp.so** `/servers/corpusiq-docs` answered **200** at 858,080 bytes (176 mentions), `/server/corpusiq` **404**; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 192,368 bytes (219 mentions); **smithery** registry query returned a non-JSON response and the page **404** (routing, not resubmitted); the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`.

## External catalog

Four guides added at this pass, taking the external catalog to **1,505** guide directories and the `hermes/mcp` Markdown total to **2,078**.
