---
title: "MCP Server Discovery - December 22, 2026 (Midday)"
description: "Midday sweep: eight directory arrivals held on named shelves, five feed rotations, a 15-filing queue and two guides - JointLib and PatchGuard."
category: "Research"
added: 2026-12-22
source: "mcpservers.org /sitemap.xml index read 2026-12-22 at 17:00Z (10:00 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,257-key capture written 2026-12-22 at 10:01Z; mcp.so /feed read at 17:00Z at 145,892 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10472-#10486 read with bodies in one authenticated call; endpoints driven on 2026-12-22: https://jointlib.com/mcp (keyless, fifteen tools, twenty-six calls), node bin/patchguard.js mcp over stdio (five tools, six calls), and initialize probes on eleven candidate endpoints"
tags: [mcp, discovery, sweep, midday, engineering, eurocode, security, supabase, reference]
last_updated: "2026-12-22"
---

# MCP Server Discovery - December 22, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:01 MST night capture. The directory moved by six keys across eight additions and two removals, all held on named shelves except two queue filings. Two guides came out of the window: a keyless Eurocode calculator catalogue with a 66-id catalogue, and an offline Supabase RLS security PR guard.**

```
Window:        2026-12-22T10:01Z (03:01 MST night read) to 2026-12-22T17:00Z (10:00 MST midday read), about 7 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,615 shard <loc> rows plus priority 230 and remote 15 (was 50,675 + 239 + 15)
Union:         35,264 raw keys (35,263 after %23 normalisation) against 35,257 = 8 additions, 2 removals
Stamps:        50,615 lastmod rows, 24,856 distinct stamps; 227 rows at or after the 10:01Z cutoff over 148 keys (8 arrivals, 140 restamps); newest 2026-12-22T14:38:57.989Z
Feed:          200 at 145,892 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 5 in, 5 out
Queue:         #10472-#10486, 15 filings (all issues)
Shipped:       2 servers with guides
```

## The directory: six keys in, two slugs out

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,615** raw `<loc>` rows (was 50,675), `priority-servers.xml` carried **230** raw entries (was 239) and `remote-mcp-servers.xml` **15** rows over **1** key.

Per-map distinct counts held everywhere except two shards: `servers/6` **1,999 to 2,000** and `servers/18` **1,257 to 1,263**. The rest read `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/7` to `servers/17` **2,000** each. The locale- and fragment-normalised union read **35,263** against **35,257**: **8 additions and 2 removals**.

**Added (8):** `actionbook-mcp`, `ets-power-editor-mcp`, `ganttpro-mcp`, `hostmcpserver`, `mirra-mcp`, `skipmatch-mcp`, `sparkray-mcp`, `youtubetranscript-mcp`. Two are renames or repeats already dispositioned: `ganttpro-mcp` replaces the removed `usefulapi-io-ganttpro` (the listing held on the project-management shelf on December 21), and `sparkray-mcp` is the `/servers/` form of the `sparkray` agent card held on the AI video shelf the same day. The other six were probed and held on named shelves (below).

**Removed (2):** `usefulapi-io-ganttpro` (slug rename to `ganttpro-mcp`) and `www-izlx-de`, the domain-slug listing for **FlightScout**, already catalogued as [flight-scout-mcp](/hermes/mcp/servers/external/flight-scout-mcp/) at `https://www.flightscout.fly/mcp` and registry `de.izlx/flight-scout` 1.1.0.

A `lastmod` scan over the eighteen server maps returned **50,615** rows and **24,856** distinct stamp strings, with **227** rows at or after the **10:01Z** cutoff over **148** distinct keys: the **8** additions plus **140** restamps. The newest stamp on any map was **2026-12-22T14:38:57.989Z**.

## The feed: five in, five out

mcp.so `/feed` answered **200** at **145,892 bytes** (was 143,491), with **37** card links over **37** distinct slugs (**32** `/servers/` and **5** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, **5** slugs are new and **5** rotated off.

- **In:** `/agents/amanda-ai` (Amanda AI autonomous advertising), `/servers/browse-ai-b68e0a` (Browse AI scraping and monitoring, `https://mcp.browse.ai/mcp`), `/servers/incogniton` (antidetect browser, 25 tools), `/servers/instasent` (RCS and SMS marketing), `/servers/scrapenow` (scrapers and proxies, `https://mcp.scrapenow.io/mcp`). All five held on existing shelves named below.
- **Out:** `/agents/brokersocket`, `/servers/blotato`, `/servers/key-tour-ua`, `/servers/labtestinsight-mcp`, `/servers/niro-code-map-for-coding-agents`.

## The queue: 15 filings, two shipped

The queue ran **#10472 to #10486**, **15** filings, all issues, no gap in the numbering, all read with bodies in one authenticated call. Two were driven to guides: **PatchGuard #10472** and **JointLib #10480**. The other 13 are held, with the shelf named, at the end of this page.

## Shipped: JointLib, Eurocode calculators behind one keyless endpoint

[JointLib MCP](/hermes/mcp/servers/external/jointlib-mcp/) at `https://jointlib.com/mcp` answered a keyless `initialize` **200** (text/event-stream) on protocol **2025-06-18** as **JointLib 1.0** with **15** tools; fourteen are annotated read-only and the fifteenth is `footing_design`. `find_calculator` reports `total_in_catalog` **66**; the seven domain queries returned **60** distinct ids at the 10-row cap. Driven keyless: `run_calculator` on `steel_flexural_buckling` (HEB 200, S355, 300 kN) returned `N_b,z,Rd` **1,880 kN**, governing mode **z**, utilisation **0.16**, verdict **OK**; `rebar_anchorage_lap_length` returned `l_bd` **497 mm** and lap `l_0` **703 mm**; `rc_section_capacity` returned `M_Rd` **114 kNm** against a 150 kNm moment (**NOT OK**, utilisation **1.32**); `bearing_capacity_ec7` returned `q_ult` **1,460 kPa** and `R_k` **5,840 kN**; `slope_stability` returned **FS 1.47** (marginal); `earth_pressure_coefficients` returned `Ka` **0.333** and `K0` **0.5**; an unknown calculator id returned a clean `isError`. The studio endpoint at `https://jointlib.com/mcp/studio` answered **401** with resource metadata and scope `mcp.geo`. Registry `com.jointlib/jointlib` **1.1.0** isLatest, published **2026-12-22T13:29:20Z**.

## Shipped: PatchGuard, an offline Supabase RLS PR guard over stdio

[PatchGuard MCP](/hermes/mcp/servers/external/patchguard-mcp/) (`github.com/zaca-afk/patchguard`, MIT, **0.2.1**, Node.js 20+, zero runtime dependencies) was cloned and `node bin/patchguard.js mcp` driven over stdio: `initialize` answered on protocol **2024-11-05** as `patchguard` **0.2.1**, and `tools/list` returned **5** tools (`scan_repository`, `check_supabase_rls`, `check_edge_functions`, `check_secrets_and_mcp`, `generate_rls_fix_sql`). On the repository's own `test/fixtures/vulnerable-app` (12 files): `scan_repository` returned **13 critical, 15 high, 3 medium**, total **31**, score **0**, verdict **BLOCK**; `check_supabase_rls` named `public.orders` without row level security; `check_edge_functions` named `admin-wipe` with `verify_jwt = false` and `service_role`; `check_secrets_and_mcp` found a GitHub PAT and a hardcoded MCP env secret; `generate_rls_fix_sql` returned a migration that enables RLS and sets `security_invoker = true` on a view. A second scan of a **5,984-file** repository took **1,760 ms** and returned **1** finding (`PG-SEC-004`, `.gitignore` lacks `.env`, score **90**, **FIX_FIRST**). The npm name `patchguard` answers **404**; install is `npx -y github:zaca-afk/patchguard#v0.2.1 mcp`.

## Directory arrivals and feed cards, held with the shelf named

- **Actionbook `actionbook-mcp`**: `initialize` **401** with resource metadata at `https://edge.actionbook.app/mcp`; drives the signed-in Chrome tabs through an extension; held on the browser-control shelf carried by the browser and Chrome DevTools servers already catalogued.
- **ETS Power Editor `ets-power-editor-mcp`**: ETS 5 and ETS 6 app with a local MCP server (KNX projects, devices, group addresses); held as platform-bound (requires the ETS desktop application, not drivable from this host).
- **HostMCPServer `hostmcpserver`**: `initialize` **401** with resource metadata and scope `mcp` at `https://app.hostmcpserver.com/mcp`; the AI builds a hosted app in chat; held on the app-builder shelf (Buildy, FormLM).
- **Mirra `mirra-mcp`**: `initialize` **401** with resource metadata and scope `read write` at `https://app.mirra.page/api/mcp`; SEO, AI visibility, PageSpeed, security and A/B tests; held on the saturated SEO shelf.
- **Skipmatch `skipmatch-mcp`**: `initialize` **401** with resource metadata at `https://skipmatch.com/mcp` and message "A valid SkipMatch API key is required."; skip trace property owners, pay per match; held on the property-data shelf (Zillapi, Curbscoop).
- **YouTubeTranscript `youtubetranscript-mcp`**: `initialize` **401** with realm `youtubetranscript-mcp` at `https://mcp.youtubetranscript.net/mcp`; YouTube transcript API with timestamps; held on the video-transcript shelf (TranscribeAVideo #10443, TranscriptFetch, BulkTranscripts, Tik2Text).
- **Amanda AI `/agents/amanda-ai`**: autonomous advertising platform; held on the ads operations shelf.
- **Browse AI `browse-ai-b68e0a`**: scraping and monitoring at `https://mcp.browse.ai/mcp`; held on the web-scraping shelf.
- **Incogniton `incogniton`**: antidetect browser, 25 tools; held on the anti-detect browser shelf (Donut Browser #10148, TabGecko #10137).
- **Instasent `instasent`**: RCS and SMS marketing messaging; held on the SMS and messaging shelf.
- **ScrapeNow `scrapenow`**: scrapers and proxies at `https://mcp.scrapenow.io/mcp`; held on the web-scraping shelf.

## Held from the queue, with the shelf named

- **DEPIX #10473**: `initialize` **401** with resource metadata at the Cloud Run endpoint; design, image and video generation paid in DEPIX tokens; held on the AI media-generation shelf.
- **Nexus Protocol #10474**: local stdio server for HTTP 402 / x402 micropayments, spend caps and Ed25519 agent DIDs; held on the x402 shelf (Sciame.io x402 #10393, x402hub #10356).
- **FacturCheck #10475**: EU e-invoice validator (EN 16931, XRechnung 3.0, ZUGFeRD 2.3, Factur-X, Peppol BIS 3.0/3.1) with a hosted sandbox; held on the saturated e-invoicing shelf (InvoiceSpec #10326, LevelPDF #10231, Facturnorm, Eleata).
- **Pipe2.ai #10476**: `initialize` **401** at `https://mcp.pipe2.ai/mcp`; chat-first AI video editor; held on the AI video shelf.
- **Hunazo #10477**: keyless `initialize` **200** at `https://hunazo.com/mcp` as `com.hunazo/marketplace` **1.0.0** with **3** read-only tools (`search_listings`, `get_listing`, `how_to_trade`); its own instructions tell clients to treat listing text as data, not instructions; held on the agent marketplace shelf carried by [FiatDock MCP](/hermes/mcp/servers/external/fiatdock-mcp/).
- **PePbMap #10478**: `initialize` **401** ("Missing or invalid Bearer MCP token", no challenge header) at `https://pepbmap.com/mcp`; 10-year financial statements and PE / PB bands across 2,069 equities behind a paid pass; held on the saturated stock-research shelf.
- **VfxSmith #10479**: `initialize` **401** with resource metadata and scope `assets:read` at `https://vfxsmith.com/mcp`, body "Agent access is temporarily unavailable."; pixel-art VFX presets for 2D game developers; held on the game-asset shelf (PixelArtVFX #9946, SpriteCanvas #10366).
- **Firmlore #10481**: `initialize` **401** with resource metadata and scope `mcp` at `https://firmlore.tech/mcp`; company memory for Claude and ChatGPT; held on the memory shelf.
- **Vellcor Physical Auth #10482**: hosted `https://mcp.vellcor.com/mcp` answered **401** with resource metadata; the repository's `mcp-server.mjs` is an introspection stub whose `tools/call` returns only the remote URL and an auth note (read from source); USPS physical mailing with 4 tools; held as a physical-mail service whose local entry does not execute.
- **engram-cortex #10483**: local, self-hosted stdio server over Docker Compose with Memgraph; held on the memory shelf.
- **Victoria Gateway #10484**: self-hosted Go binary behind Prometheus Alertmanager, three read-only tools over an incident history the user runs; held on the alerting and incident shelf (Spike incident management, Sitepulse).
- **FateDial BaZi #10485**: local stdio npm `fatedial-bazi-mcp` **1.0.0**, 6 Chinese-calendar tools; held on the astrology shelf (BaZi Brief #10446, Ascendant Chart #10268).
- **DeelFlows #10486**: `initialize` **401** with resource metadata and scopes `profile email user:org:read` at `https://mcp.deelflows.com/mcp`; WhatsApp templates, broadcasts and inbox; held on the WhatsApp shelf.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** detail pages answered **403** with the Cloudflare interstitial on three slugs (edge policy; our mirror is freshly stamped in the canonical); **mcp.so** `/servers/corpusiq-docs` answered **200** at 859,178 bytes; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 192,595 bytes; the **Smithery** registry host did not resolve; the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`; the **Anthropic connector directory** watch scanned 1,315 pages and reported `listed=False hits=0` (unchanged).

## External catalog

Two guides added at this pass, taking the external catalog to **1,532** guide directories and the `hermes/mcp` Markdown total to **2,114**.
