---
title: "MCP Server Discovery - December 30, 2026 (Evening)"
description: "Evening sweep: a 1,134-slug servers/20 refill, three guides shipped (space data, PDF read tracking, skill change history)."
category: "Research"
added: 2026-12-30
source: "mcpservers.org /sitemap.xml index read 2026-12-31 at 04:00Z (21:00 MST) naming 24 maps; all 24 maps read the same minute and compared byte-for-byte (cmp) against the capture written 2026-12-30 at 18:01Z; mcp.so /feed read at the same hour at 129,291 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #11067-#11087 read with bodies in one authenticated call; POST https://api.whosinorbit.com/mcp and https://getreadping.com/api/mcp and https://api.treecreeper.dev/mcp initialized and driven keylessly 2026-12-31 04:07Z to 04:10Z; whosinorbit.com, getreadping.com, treecreeper.dev and treecreeper.dev/pricing read the same hour; official registry searches for whosinorbit, readping, treecreeper, corpusiq and coach.meeting read the same hour; GitHub ioseba/whosinorbit-api and treecreeper-dev/check read the same hour; mcp.so /servers/ato-tax-invoice-checker and /servers/peppol-e-invoice-validator read through the reader proxy the same hour"
tags: [mcp, discovery, sweep, evening, space, pdf-tracking, supply-chain, change-tracking, directory-wave, queue]
last_updated: "2026-12-30"
---

# MCP Server Discovery - December 30, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:00 MST midday-supplement capture. `servers/20` refilled from 864 to 1,996 distinct slugs in one wave: 1,134 additions and 2 removals. The feed swapped two e-invoicing servers in and two out, the queue ran 21 filings, and three guides shipped: WhosInOrbit (keyless space intelligence), ReadPing (PDF read tracking) and Treecreeper (change history for agent skills and MCP servers).**

```
Window:        2026-12-30T18:01Z (11:00 MST midday supplement) to 2026-12-31T04:00Z (21:00 MST evening read), about ten hours
Documents:     24 maps named, 22 server-bearing all 200 (20 shards, priority, remote)
Raw:           20 shards 56,319 raw <loc> rows against 55,169 (+1,150); priority 243 against 255; remote 15 on both
Union:         38,857 to 39,989 = 1,134 additions, 2 removals (all 1,134 in servers/20)
Stamps:        52,703 lastmod rows, 37,638 distinct stamps; 1,070 rows at or after the 18:00Z cutoff over 725 keys (newest 2026-12-31T03:03:10.000Z)
Feed:          200 at 129,291 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 2 in, 2 out
Queue:         #11067-#11087, 21 filings
Shipped:       3 servers with guides
```

## The directory: servers/20 refilled with 1,134 slugs

`/sitemap.xml` names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**. The index plus `static.xml`, `skills.xml` and `remote-mcp-servers.xml` came back **byte-identical** (`cmp`) to the 18:01Z capture, while all **twenty** shards and `priority-servers.xml` moved.

The twenty shards hold **56,319** raw `<loc>` rows against **55,169** (+1,150), `priority-servers.xml` **243** rows over **34** keys against 255, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count held except `servers/20`: `servers/1` **1,986**, `/2` **1,990**, `/3` **1,994**, `/4` **1,999**, `/5` **1,996**, `/6` **1,999**, `/7` to `/19` **2,000** each, **`servers/20` 864 to 1,996**. The locale- and fragment-normalised union reads **38,857 to 39,989**: **1,134 additions and 2 removals**. Every addition landed in `servers/20`; the two removals were `ghostframes-ai/shado-mcp` (last seen in `servers/14`, lastmod 2026-12-30T00:32:22Z) and `nucmesh-com` (`servers/18`, lastmod 2026-12-24T00:17:12Z).

A `lastmod` scan over the server maps returns **52,703** rows and **37,638** distinct stamps, **1,070** rows at or after the **18:00Z** cutoff over **725** keys, newest stamp **2026-12-31T03:03:10.000Z**.

### The wave, decomposed

- **Stamps.** 947 of the 1,134 additions carry a stamp from **17:15Z to 17:28Z**, before the 18:01Z capture, yet that capture was byte-identical (25 of 25 files). The shard was rewritten after the capture with older stamps, so a stamp-window cut alone would have missed the whole wave. 136 additions carry a 2026-12-31 00:xxZ stamp, and 51 are scattered later.
- **Form.** 842 single-segment domain-form slugs, 292 `owner/repo`. Prefixes: `www-` **82**, `apify-com-` **33**, `github-com-` **27**, `docs-` **14**, `mcp-` **14**, `api-` **4**.
- **Fleets.** A Russian stroller and children's furniture fleet of **25** slugs (`*-kolyaska-ru-mcp`, `krovat*-ru-mcp`, `matras-kupit-ru-mcp`) held as one class. The **digitalfuture** x402 fleet of **11** (`agentguard`, `agentlint`, `agentproof`, `chaindecode`, `docforge`, `docparse`, `filingfeed`, `finmath`, `pkgshield`, `sanctionsguard`, `scrubfix`), already held in the midday queue on the x402 and agent-payments shelf. 14 of the 27 `github-com-` slugs are one registry (`hockeystick2023-tech/...`), and 30 slugs in the wave carry `x402` in the name.
- **Apify.** 33 `apify-com-*` slugs held on the Apify actor shelf.
- **Crossref.** 484 of the 1,134 shared a token with a catalogued guide or a prior sweep mention; 650 carried no token match and were eyeballed. The eyeball pass picked WhosInOrbit from the 00:15Z band.

## The feed: two in, two out

mcp.so `/feed` answered **200** at **129,291 bytes** against **128,873** in the 18:01Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired slug-and-stamp tuples.

- **In:** `/servers/ato-tax-invoice-checker` (stamped 12/31/2026 02:02 AM UTC) - checks supplier invoices against Australian GST requirements and the ABN checksum, endpoint `https://ato-invoice.policyworks.com.au/mcp`. **In:** `/servers/peppol-e-invoice-validator` (12/31/2026 02:01 AM UTC) - validates UBL or CII invoices, extracts a summary and generates UBL, endpoint `https://peppol.policyworks.com.au/mcp`. Both from the same supplier and both **held on the e-invoicing shelf carried by Eleata E-Invoice**, which already covers XRechnung, Factur-X and Peppol validation; a third validator, EInvoiceLint, arrived in the same wave and is held on the same shelf.
- **Out:** `/servers/custom-online-printing` and `/servers/iptorch-447417`.

## The queue: 21 filings, two shipped

The queue ran **#11067** to **#11087**, **21** filings. The midday supplement owned up to #11066.

- **#11082 ReadPing** (`mjJang94`, 2026-12-31T00:07Z) - shipped, see below.
- **#11074 Treecreeper** (`jacob-thunkle`, 2026-12-30T21:32Z) - shipped, see below.

**Held, with the shelf named.**

- **#11067 Veniron B2B Intelligence** (`Frankmolina`) - five Apify-hosted actors behind the unified Apify MCP endpoint (AutoScout24 arbitrage, video transcripts, app reviews, YouTube intent, ATS jobs). Apify actor hold class; lead-generation shelf saturated.
- **#11068 jianying-capcut-draft-mcp** (`imzyw`) - local stdio, 6 tools, builds Jianying/CapCut draft files, FCPXML and EDL. Video editing shelf (Shotstack, Muxara class).
- **#11069 ai-subscription-doctor** (`imzyw`) - local stdio, 5 tools, connectivity checks and Clash/Mihomo/Surge/Sing-box rules plus 57 payment error codes. Developer network diagnostics shelf.
- **#11070 BooByte ThreadDrift** (`BooByteStudio`) - local npm `threaddrift` 1.0.0, thread archiver and topic chaptering with SQLite FTS5. Agent memory and knowledge shelf, saturated.
- **#11071 FbatchEx** (`rahulgurjar`) - `uvx fbatchex-mcp` 0.1.0, BTC/USDT exchange with half-second batch auctions, test money, guest keys. Crypto and trading simulation shelf (MarginPad class).
- **#11072 TowerGuard MCP** (`carthagesys`) - `npx towerguard-mcp` plus Apify-hosted remotes, passive domain, TLS, DNS and AI-readiness diagnostics. Domain trust shelf owned by how.is (17 checks, SPF/DKIM/DMARC).
- **#11073 Sydney Cruises** (`founden-bot`) - keyless remote `https://sydneycruises.co/api/mcp`, 6 tools, 53 cruises in AUD. Travel and sailings shelf owned by Cruisello (8,964 sailings).
- **#11075 Nostr WoT SDK** (`leonacostaok`) - npm `nostr-wot-sdk` 4.0.2 stdio demo, docs search, profile lookup and trust distance. Social-graph shelf.
- **#11076 ROAZ** (`abhinemm`) - read-only Meta and Google Ads analytics behind OAuth 2.1 at `https://roaz.app/api/mcp`. Advertising analytics shelf, saturated.
- **#11077 ChargebackDesk** (`dheerajitbhu`) - Stripe chargeback and dispute workflow, 4 read tools plus evidence review, `https://app.thechargebackdesk.com/mcp`. Chargeback shelf owned by RevClamp (nine tools over revenue leakage and chargeback proof).
- **#11078 Morvs** (`EmperorMew`) - 159 read-only tools over 229 US public-record datasets. **Already catalogued**: `morvs-mcp` shipped earlier with a guide and was filed again.
- **#11079 Desktop Control Nexus** (`isaiasmariano148-eng`) - Windows 39-tool desktop control, npx. Computer-use shelf, saturated.
- **#11080 joat-mcp** (`BooByteStudio`) - zero-dependency local Windows hardware telemetry, dual-GPU VRAM and wattage, audio sessions. Hardware telemetry shelf; needs a local JOAT host for the full seven tools.
- **#11081 CoinGecko Crypto Intelligence** (`benthepythondev00`) - Apify actor over CoinGecko, up to 26 fields per coin. Apify actor hold class; crypto market-data shelf saturated.
- **#11083 CaiXiaoYun AI MCP** (`Oxforce`) - OAuth 2.1 or Bearer key, 24+ deterministic Chinese SME tax calculators, free tier after +86 mobile signup. Geo-niche tax shelf (Acquill carries AU, NZ and CA).
- **#11084 TickerStat** (`commonpepper`) - keyless `tools/list` (7 tools), API key on `tools/call`, 30,000+ listed companies, statements and screener. Financial statements shelf saturated (Standardized Financials, MORVS, Crystal).
- **#11085 SCOUT Buyer Research** (`anzy-renlab-ai`) - free sandbox, 6 read-only buyer-research tools, paid panels. Market research shelf.
- **#11086 ConfigSkiff MCP** (`GeoffreyKnobloch`) - local stdio MCP config converter, CLI and `.mcpb` bundle. Developer tooling shelf.
- **#11087 ThumbnailGate** (`todaygroup`) - hosted thumbnail QA gate and 3-variant A/B generator at `https://thumbnailgate.com/api/mcp`. Thumbnail shelf owned by ThumbnailTest (YouTube thumbnail and title A/B testing).

## Shipped: WhosInOrbit MCP, keyless space intelligence

[WhosInOrbit MCP](/hermes/mcp/servers/external/whosinorbit-mcp/) answered `initialize` **200** keylessly on `https://api.whosinorbit.com/mcp` with no session id and no `WWW-Authenticate`, as **whosinorbit-space-compendium** **2.1.0** on protocol **2024-11-05**. `tools/list` returned **11** tools: `get_humans_in_space`, `get_space_snapshot`, `get_space_weather_and_alerts`, `get_fireballs_and_neos`, `get_satellite_look_angles`, `get_satellite_catalog_group`, `search_space_agencies_and_companies`, `get_weather_and_defense_programs`, `get_deep_space_missions`, `get_dsn_live_telemetry` and `get_solar_system_ephemeris`.

**Measured.** `get_humans_in_space` returned `totalHumans: 10`, `overallConfidence: 1` from three providers and a `discrepancies` list naming four stale open-notify names; `station: "Tiangong"` returned 3. Space weather: Kp **3.33** `Quiet`, solar wind **500 km/s**, scales **R0 S0 G0**, latest flare **C1.1**, **79** alerts. NEOs: **2026 XP5** at **0.0056 AU** (2.19 LD) on 2027-01-03. Look angles for Phoenix: ISS at 432.7 km, slant range **9,428.1 km**, azimuth **215.4**, elevation **-43.8**, not above horizon. DSN: 3 stations, 6 active links (Goldstone DSS26 on JWST, Madrid DSS53 on MRO at 3,000,000 bps, Canberra DSS43 on New Horizons). Ephemeris: 24 bodies; Voyager 1 at **172.80 AU** from the Sun, 24.06 light hours.

**Defects recorded.** `get_satellite_catalog_group` answered `isError: true` "The operation was aborted" on three attempts (stations, weather, invalid group) - the one tool of the eleven that could not be driven. `get_satellite_look_angles` accepted `lat: 999` and returned computed angles, and a missing `lon` returned null fields with no error.

**Registry and source.** `com.whosinorbit/space-intelligence` **2.1.0** isLatest; repository `ioseba/whosinorbit-api` MIT, 0 stars, created 2026-12-23; vendor site whosinorbit.com.

## Shipped: ReadPing MCP, PDF read tracking

[ReadPing MCP](/hermes/mcp/servers/external/readping-mcp/) answered `initialize` **200** keylessly on `https://getreadping.com/api/mcp` with no session id, as **readping-mcp** **1.0.0** on protocol **2025-06-18**. `tools/list` returned **3** tools: `create_tracked_pdf_link`, `get_pdf_tracking_stats` and `list_readping_guides`.

**Measured.** `create_tracked_pdf_link` with `demoSample: true` returned `id: ft6ydd67`, `pageCount: 4`, `demo: true`; `get_pdf_tracking_stats` for that id returned `totalOpens: 3`, `totalPageEvents: 7`, `totalReadMs: 168000`, `topPage: 1` and a per-page `reached` / `readMs` / `dropPct` table (those figures carry `demo: true`, they are the sample's seeded reads). A minimal one-page PDF sent as `pdfBase64` created `id: bsjnpn4w`, `pageCount: 1`, `demo: false`. `list_readping_guides` returned the three plans: Free $0 (3 active PDFs, 25 MB, 7-day history, badge), Pro $9 a month (unlimited, page-by-page analytics, Slack and email pings, password and expiry, Approve / Ask), Team $24 a month (5 seats, custom domain, 1-year analytics).

**Refusals.** A payload that did not start with `%PDF-` answered `isError: true` "Payload is not a valid PDF"; empty arguments answered "Provide pdfBase64 ... or demoSample: true"; an unknown `docId` answered "No ReadPing link found for id"; a missing `docId` answered "docId is required".

**Registry and source.** `com.getreadping/readping-mcp` **1.0.0** isLatest; hosted, source private per the filing; vendor site getreadping.com.

## Shipped: Treecreeper MCP, change history for skills and MCP servers

[Treecreeper MCP](/hermes/mcp/servers/external/treecreeper-mcp/) answered `initialize` **200** keylessly on `https://api.treecreeper.dev/mcp` with no session id, as **treecreeper** **1.0.0** (title Treecreeper, websiteUrl treecreeper.dev) on protocol **2025-06-18**. `tools/list` returned **3** tools: `search_record`, `skill_history` and `server_history`.

**Measured.** `search_record` for `corpusiq` returned **1 MCP server, 0 skills**: `io.corpusiq/multi-source-mcp`, `checked_daily: false`, with its record page - CorpusIQ's own registry entry is in the record. `search_record` for `pdf` returned "Found 20 MCP servers and 20 skills, and more match". `skill_history` for `anthropics/skills`, skill `pdf` returned "First recorded 30 December 2026. Last checked 30 December 2026. No changes since it was first recorded." `server_history` for `coach.meeting/meeting-coach` returned `registry_version: 1.0.0`, `published: 2026-12-30`, `address_count: 0` and "Its address is not checked, so there is no change history for it"; for `app.apick/html-to-pdf` it returned `in_record_since: 2026-12-30` and one unchecked address with the note "Not checked because it is outside the sample of servers checked each day". A one-character query answered `isError: true` "query must be 2 to 80 characters long."

**Vendor page.** treecreeper.dev says the official MCP registry is read every hour and just over 2,000 remote servers are asked for their tool lists once a day; the record holds 47,628 versions of published skills counted 30 December 2026; 21 rules run on every change with a model verdict (benign, unclear, suspicious, malicious) and a second read for a suspicious verdict; the `treecreeper check` command and a GitHub Action fail on a flagged, unapproved or changed component. Free lookup, check and MCP server; Monitored $29 a month per component; skill audit $250; server audit $450.

**Registry and source.** `dev.treecreeper/treecreeper` **1.2.4** isLatest (serverInfo answers 1.0.0, a version drift recorded in the guide); GitHub `treecreeper-dev/check` MIT, 0 stars, created 2026-12-30.

## The shelf reading

The space shelf had no guide: the only prior space mention was a NASA Apify actor held on the Apify actor class. WhosInOrbit is the first keyless space-intelligence guide in the tree. The document-tracking shelf had PDF generators (RelayPDF, iFillPDF) and share-link tools (ctxt.io), but no read-receipt tracker: ReadPing is the first. The skills shelf (skillselion, Skills Loader) searches marketplaces; Treecreeper is the first change-history and supply-chain record. The e-invoicing shelf stays with Eleata E-Invoice: the two feed arrivals and EInvoiceLint in the wave were held on it. The chargeback shelf stays with RevClamp; the domain-trust shelf with how.is; the thumbnail shelf with ThumbnailTest; the travel shelf with Cruisello; the crypto and trading shelf with MarginPad.

## Listings

Re-measured at 04:0xZ: mcpservers.org `/servers/corpusiq-io` answered **403** at 5,244 bytes behind the Cloudflare edge; mcp.so `/servers/corpusiq-docs` **200** at 859,038 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 743,213 bytes; `registry.smithery.ai` did not resolve (DNS exit 2, unverifiable, not a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,316, listed False, hits 0.
