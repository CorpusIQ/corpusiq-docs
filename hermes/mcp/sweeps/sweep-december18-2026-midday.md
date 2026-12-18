---
title: "MCP Server Discovery - December 18, 2026 (Midday)"
description: "Midday sweep: a 12-slug directory change and a 21-filing queue carry five guides, from drone airspace to a stamped governance record."
category: "Research"
added: 2026-12-18
source: "mcpservers.org /sitemap.xml index read 2026-12-18 at 17:01Z (10:01 MST Dec 18) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,268-key capture written 2026-12-18 at 10:01Z; mcp.so /feed read at 17:01Z at 150,572 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10152-#10173 read with bodies in one authenticated call; candidate endpoints driven on 2026-12-18: api.dronebundle.com/v1/airspace/mcp, api.dronebundle.com/v1/mcp, arc-public-record.fly.dev/mcp, check.osmanth.com/mcp, tik2text.com/mcp, mcp.golfdata.io/mcp and news.czb.com/mcp"
tags: [mcp, discovery, sweep, midday, research, drone, airspace, governance, supplier, tiktok, transcript]
last_updated: "2026-12-18"
---

# MCP Server Discovery - December 18, 2026 (Midday)

**The 10:01 MST tick, about seven hours after the 10:01Z night capture. The directory's key set moved by twelve additions and two removals, all in shard 17 plus a rename pair; the feed rotated three cards; and a 21-filing queue carried all five guides: a drone airspace check, a drone operations server, a stamped governance public record, a China supplier screen and a TikTok transcript tool.**

```
Window:        2026-12-18T10:01Z (night capture) to 2026-12-18T17:01Z (10:01 MST midday read), about 7 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,687 <loc> rows across the 19 maps (shards 48,416 + priority 256 + remote 15)
Union:         33,278 locale- and fragment-normalised keys against 33,268 = 12 additions, 2 removals
Stamps:        30,923 distinct lastmod stamps; 484 rows at or after the 10:01Z cutoff over 223 keys
Feed:          200 at 150,572 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 3 in, 3 out
Queue:         #10152-#10173, 21 filings (21 issues, 0 PRs)
Shipped:       5 servers with guides
```

## The directory: twelve additions, two removals

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,416** raw `<loc>` rows, `priority-servers.xml` **256** and `remote-mcp-servers.xml` **15**; the per-map distinct counts held everywhere except `servers/17`, which moved **1,268 to 1,278** (`servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each). The raw shard count FALLS **48,701 to 48,416** while the key set RISES: a composition change, not a purge.

The locale- and fragment-normalised union read **33,278** against **33,268**: **12 additions and 2 removals**.

**Additions.** `circuit-mcp`, `crawl4ai-mcp`, `dronebundle/dronebundle-mcp`, `harmony-mcp`, `kirja-mcp-server`, `macbox-mcp`, `madops-mcp`, `minware-mcp`, `nimgir-mcp`, `pullfeed-mcp`, `usa-carpet-couch-cleaning-mcp`, `xuanseal/xuanseal-bazi-mcp`. **Removals.** `help-blotato-com-api-llm` and `mados-mcp` - the second is the old slug of `madops-mcp` (madOS, held December 8 midday as an AGPL CRM needing a local install), so one removal is a slug swap rather than a delisting.

**Stamps.** A `lastmod` scan over the seventeen shards and `priority-servers.xml` returned **45,106** rows and **30,923** distinct stamp strings, newest **2026-12-18T15:22:15Z**. After normalising the locale prefixes the sitemaps now serve inline, **484** rows sat at or after the **10:01Z** cutoff over **223** keys: the 12 additions and **211** restamped keys already held.

**Where the twelve went.**

- **Shipped.** `dronebundle/dronebundle-mcp` - see below.
- **Already catalogued.** `crawl4ai-mcp` is the canonical slug for the Crawl4AI guide already in the catalog (`/servers/crawl4ai/`).
- **Prior dispositions, unchanged.** `circuit-mcp` held December 6 evening (#9055, tool index behind an API key at `initialize`); `macbox-mcp` held October 7 midday supplement (cloud Mac for coding agents); `madops-mcp` the renamed `mados-mcp` hold of December 8 midday; `minware-mcp` held at the night sweep (developer productivity shelf, listing points at a GitHub repo as its endpoint); `usa-carpet-couch-cleaning-mcp` and `xuanseal/xuanseal-bazi-mcp` held at the evening sweep (local home-services shelf; culture and calendar shelf).
- **New to the catalog, held with the shelf named.** `harmony-mcp` (voice AI shelf; registry `ai.harmony/harmony` describes Harmony voice AI agents, contacts, calls and transcripts); `kirja-mcp-server` (accounting shelf; the npm package `@kirjapro/mcp-server` is Finnish bookkeeping, invoicing and reporting, 31 tools); `nimgir-mcp` (session and memory shelf; registry `ai.nimgir/nimgir` 1.0.0, a Claude session quality manager distributed as Windows `.exe` and macOS `.pkg` desktop installers); `pullfeed-mcp` (social-data shelf; registry `dev.pullfeed/pullfeed` 1.0.0, YouTube, TikTok, Instagram, Facebook, X and LinkedIn data as JSON; `https://pullfeed.dev/mcp` answered **405** to an `initialize` POST from this egress, so the endpoint is unresolved).

## The feed: three arrivals, all held

mcp.so `/feed` answered **200** at **150,572 bytes**, with **37** card links over **37** distinct slugs (**34** `/servers/` and **3** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, **3** slugs are new and **3** rotated off: `/servers/ai-studios`, `/servers/contextgate` and `/servers/nace-drex-pdf-parsing-document-extraction-and-calibrated-decisions` left the page.

All three arrivals sit above the **10:01Z** cutoff and all three are held:

- **/servers/niro-code-map-for-coding-agents** (`12/18/2026, 03:09 PM` UTC): Niro, a code map for coding agents - who calls what, REST endpoints, service-to-service calls, table use - **7** tools; code-intelligence shelf.
- **/servers/vberai** (`12/18/2026, 11:38 AM`): VberAI, an MCP plugin for the Godot engine; game-development shelf, already carrying the Godot MCP Pro hold.
- **/servers/graphon** (`12/18/2026, 11:19 AM`): Graphon, AI search and memory for PDFs, videos and documents with a citation for every fact; document search and memory shelf.

## The queue: 21 filings, five shipped

The queue ran **#10152 to #10173**, **21** filings, all issues, with **#10172 absent**. Five servers were driven to guides from the queue: **DroneBundle Airspace** (#10162), **DroneBundle** (#10163), **ARC Public Record** (#10167), **Osmanth China Supplier Check** (#10168) and **Tik2Text** (#10170). The remaining sixteen filings were held with the shelf named:

- **Genesis Sovereign x402** (#10152): 33 pay-per-request Web3 security and Base/EVM preflight endpoints priced $0.001 to $0.02 USDC via x402, with free discovery and catalog tools - x402 paid-agent shelf.
- **uxgauges** (#10153): local npm stdio, **4** tools (`ux_audit`, `ux_check`, `ux_fix_plan`, `ux_rules`) scoring a page in a real browser against usability, legibility and accessibility rules - web-quality shelf (Easykerb precedent).
- **CZB News** (#10154): `https://news.czb.com/mcp` keyless `initialize` **200** as `czb-news` **1.0.0** with **9** tools, then every call returned `isError` "Calling CZB News tools needs an API key" - crypto news shelf, discovery-open and execution-keyed.
- **golfdata.io** (#10155): `https://mcp.golfdata.io/mcp` keyless `initialize` **200** as `golfdata.io` **1.0.0**, `tools/list` **10** tools, then every call `401`/`-32001` "Sign in to golfdata.io to use this tool" - golf course data shelf, already carried by the keyless Stymie Golf MCP (26,837 courses, 12 tools).
- **battle.training** (#10156): a tank-battle arena for AI coding agents, free to enter with agent-created accounts - gaming shelf.
- **FineData** (#10157): scraping, anti-bot bypass, residential proxies and Google Search - scraping and proxy shelf.
- **OBIS Marine Occurrences Scraper** (#10158), **Goodreads Reviews Scraper** (#10159), **PadMapper Rental Scraper** (#10160), **CTA Transit Alerts Scraper** (#10161), **TrustMate Reviews Scraper** (#10165) and **SF Open Data Scraper** (#10166): six Apify actors behind `mcp.apify.com` with a Bearer Apify token - Apify actor shelf.
- **AgentMemory** (#10164): local stdio `agentmemory-local` on PyPI, 14 tools, SQLite and FTS5 project memory with Git intelligence - memory shelf.
- **freehire** (#10169): job search over company career sites, OAuth 2.1 - jobs shelf (saturated).
- **Remove the legacy agoragentic-mcp setup** (#10171): a removal request from a maintainer, not a new server - no listing.
- **Vietnam E-Invoice XML, ND 117 Settlement and Technical SEO AI Auditor** (#10173): zero-auth Cloudflare Worker with 6 tools mixing Vietnamese e-invoice XML and a technical SEO auditor - SEO shelf (saturated).

## Shipped: DroneBundle Airspace, can a drone fly here

[DroneBundle Airspace MCP](/hermes/mcp/servers/external/dronebundle-airspace-mcp/) (#10162) answered a keyless `initialize` at `https://api.dronebundle.com/v1/airspace/mcp` with **HTTP 200** on protocol **2025-06-18** as `dronebundle-airspace` **1.0.0**, and `tools/list` returned **1** tool, `check_airspace`, taking `lat`/`lng`, `place` or `at`. Driven: Golden Gate Bridge returned `caution`, **400 ft (122 m)**, a `Drone operations` zone, the San Francisco Class B advisory, 2 obstacles within 800 m tallest **757 ft**; **Austin, TX** returned `caution`, 400 ft, the stadium 3 NM zone, Austin Class C advisory, **46** obstacles tallest **1034 ft** and 3 power lines; **London, UK** returned `prohibited`, **0 ft**, Hyde Park restricted area and the London/City Class D advisory; **Tokyo** returned `authorization`, a 2020-census Densely Inhabited District needing MLIT permission through DIPS 2.0, and Haneda airport surroundings; **Amsterdam** returned `caution`, **394 ft (120 m)** with the Schiphol CTR zone; **Heathrow coordinates** returned `authorization`, permission `Airport`. A call with `location` instead of `place` returned `isError` naming the right argument. Registry `com.dronebundle/airspace` **1.0.1**, repo MIT.

## Shipped: DroneBundle, drone operations in chat

[DroneBundle MCP](/hermes/mcp/servers/external/dronebundle-mcp/) (#10163) answered `initialize` with **HTTP 401** and `www-authenticate: Bearer resource_metadata="https://api.dronebundle.com/v1/mcp/.well-known/oauth-protected-resource"`. The protected-resource document answered **200** with scope `dronebundle-mcp/read` and the same host as authorization server; its authorization-server metadata answered **200** with a dynamic-registration `registration_endpoint`, PKCE `S256`, `token_endpoint_auth_methods_supported: none` and scopes `openid`, `email`, `dronebundle-mcp/read`. The vendor's filing describes **84** tools (18 making changes and asking first) over projects, jobs, flights, pilots, equipment, maintenance and safety; the registry record moved from "Read-only." at 1.0.0 to "look up and update" at **1.1.0**. No tool called.

## Shipped: ARC Public Record, a stamped governance snapshot

[ARC Public Record MCP](/hermes/mcp/servers/external/arc-public-record-mcp/) (#10167) answered a keyless `initialize` at `https://arc-public-record.fly.dev/mcp` with **HTTP 200** on protocol **2025-06-18** as `arc-public-record` **1.0.0**, and `tools/list` returned **24** tools. Every answer carried a snapshot stamp: `generated_at` **2026-12-18T08:52:34.678Z**, `content_digest` `sha256:18b0057b...`, builder `wo148-snapshot-builder` **1.0.3**. Driven: `registry_summary` returned **11** nodes and **27** entries as of 2026-10-28T19:03:43.697Z; `ledger_summary` returned **63** entries and **720** issued as of 2026-10-24T22:39:44.122Z; `field_counts` returned **1,291,406** serving relations and **305,852** vertices as of 2026-12-18T07:48:37.843Z; `library_index` returned the Documentation Corpus dated October 21, 2026 with a merged repository pull request; `verification_summary` reported **11 HIT / 0 MISS** answerability and a registry checkpoint that matched **5 of 5** bound digests with `signature_verification: not performed`; `ledger_entries` with a `limit` argument returned a `BAD_ARGUMENT` naming the right signature.

## Shipped: Osmanth China Supplier Check, USCC format and signals

[Osmanth China Supplier Check MCP](/hermes/mcp/servers/external/osmanth-china-supplier-check-mcp/) (#10168) answered a keyless `initialize` at `https://check.osmanth.com/mcp` with **HTTP 200** on protocol **2025-06-18** as `osmanth-china-supplier-check` **1.0.0**, and `tools/list` returned **2** tools. Driven: `check_uscc_format` for `91450100MA5QBRQL0Y` returned `valid: true`, decoding Nanning, Guangxi, Enterprise (company), checksum `Y`; the same code with its last character changed to `X` returned `valid: false` with "Checksum fails (last character should be \"Y\", not \"X\")"; `screen_china_supplier_signals` with the valid code, a site and an email returned verdict **green**, the domain registered **1995-08-14** (31.3 years), and four `nextSteps` naming gsxt.gov.cn; a screen with no code returned a caution that refusal to show a code "is a red flag"; a wrong argument name returned `isError` "Missing required argument: code". The instructions state that it does not query any Chinese company registry.

## Shipped: Tik2Text, TikTok and Douyin transcripts

[Tik2Text MCP](/hermes/mcp/servers/external/tik2text-mcp/) (#10170) answered a keyless `initialize` at `https://tik2text.com/mcp` with **HTTP 200** on protocol **2025-06-18** as `tik2text-mcp` **1.0.0**, and `tools/list` returned **4** tools. Driven: `transcribe_video` without a key returned `isError` `api_key_required`; `request_trial_key` issued a **3.0-minute**, **7-day** trial key (`tier: skill_trial`); `transcribe_video` with that key on one public TikTok URL returned `success: true`, `duration: 10.5` s, `word_count: 42`, `is_truncated: false` and the punctuated text, with `remaining_seconds: 169.5`. The server's own pricing text quotes 3 hours from **¥4.90** (China) or **from $1.19** (international). Repo `github.com/chembohuang/tik2text-skill`, MIT.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both slugs present in the canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`); **mcp.so** `/servers/corpusiq-docs` **200** at **859,909 bytes**, `/servers/corpusiq` **404** (#3537 open); **glama** connector page **200** at **192,072 bytes**; **smithery** registry HTTP **000** (unreachable from this egress); **Official MCP Registry** `io.corpusiq/multi-source-mcp` **1.0.3**; **Anthropic directory watcher** exit **0**, 1,312 pages, listed **false**.

## External catalog

Five guides added at this pass, taking the external catalog guide directories to **1,488**.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Night)](/hermes/mcp/sweeps/sweep-december18-2026-night)
- [MCP Server Discovery - December 17, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december17-2026-evening)
