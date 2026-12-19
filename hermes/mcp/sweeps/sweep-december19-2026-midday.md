---
title: "MCP Server Discovery - December 19, 2026 (Midday)"
description: "Midday sweep: a flat directory, six feed cards, 23 queue filings and four guides, from a failure-injection sandbox to film stills search."
category: "Research"
added: 2026-12-19
source: "mcpservers.org /sitemap.xml index read 2026-12-19 at 17:01Z (10:01 MST) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,526-key capture written 2026-12-19 at 10:01Z; mcp.so /feed read at 17:01Z at 145,736 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10216-#10238 read with bodies in one authenticated call; four endpoints driven on 2026-12-19: api.nodox.ai/mcp, vibeframes.app/mcp, educatedbets.net/mcp and mcp.prefy.com/"
tags: [mcp, discovery, sweep, midday, research, testing, film, sports, travel]
last_updated: "2026-12-19"
---

# MCP Server Discovery - December 19, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:00 MST night capture. The directory was flat to the key, the feed rotated six cards, and the queue ran 23 filings. Four guides came out of the window: a Stripe and Slack sandbox that fails on command, a film stills library, a sports research server with a graded record, and a keyless travel search.**

```
Window:        2026-12-19T10:01Z (night capture) to 2026-12-19T17:01Z (10:01 MST midday read), about 7 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           49,084 <loc> rows across the 19 maps (shards 48,841 + priority 228 + remote 15)
Union:         33,526 locale- and fragment-normalised keys against 33,526 = 0 additions, 0 removals
Stamps:        48,841 lastmod rows on the server maps, 23,137 distinct stamps; 3 rows at or after the 10:01Z cutoff over 3 keys, all held restamps (newest 2026-12-19T10:18:36Z)
Feed:          200 at 145,736 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 6 in, 6 out
Queue:         #10216-#10238, 23 filings (23 issues, 0 PRs)
Shipped:       4 servers with guides
```

## The directory: flat to the key

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,841** raw `<loc>` rows against 48,859 at the night capture; `priority-servers.xml` carried **228** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held against the 10:01Z capture except `servers/17`, which read **1,526** against **1,527**: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, `servers/17` **1,526**. The key that left shard 17 was present elsewhere in the union, so the union set is identical on both bases.

The locale- and fragment-normalised union read **33,526** against **33,526**: **0 additions and 0 removals** (**33,527** with the remote map unioned in). A `lastmod` scan over the nineteen server-bearing maps returned **48,841** rows and **23,137** distinct stamp strings. **3** rows at or after the **10:01Z** cutoff collapsed to **3** distinct normalised keys, all held entries restamped: `asobeast/asobeast` (AsoBeast, held October 28), `nodewright-llc/mcp-registry` (held December 11), `relaticle/relaticle` (Relaticle, held October 30). The newest stamp on any map was **2026-12-19T10:18:36Z**.

## The feed: six arrivals, all held

mcp.so `/feed` answered **200** at **145,736 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, **6** slugs are new and **6** rotated off: `/servers/caspian`, `/servers/chatbooks`, `/servers/labour-hire-solutions`, `/servers/multi-trades-recruitment`, `/servers/spec72-security-scanners` and `/servers/wayposts` left the page. All six arrivals carry stamps at or after the cutoff.

- **/servers/orkosi** (`12/19/2026, 04:39 PM` UTC): Orkosi, a website builder that works on the site a business already has and builds new web apps, 28 tools; endpoint `https://orkosi.com/api/v1/public/mcp`, repository `Orkosi/orkosi-mcp` - website-builder shelf.
- **/servers/placefeed** (`12/19/2026, 12:57 PM` UTC): Placefeed, a hosted MCP server for local business data ("dentists in Austin, TX"), endpoint `https://api.placefeed.io/mcp` - local business directory shelf carried by Quilco Marketplace.
- **/servers/pbn-ltd**, **/servers/zinn-digital** and **/servers/zinn-hub** (`12/19/2026, 11:50 AM` UTC, three cards in one minute): one author, Zinn-Digital. PBN.LTD and Zinn Digital expose hosting account management, and Zinn Hub is a tech and SEO services marketplace where an assistant can hire freelancers and buy SEO services - a three-card fleet held on the web hosting management and SEO services marketplace shelves.
- **/agents/allswap** (`12/19/2026, 12:26 PM` UTC): AllSwap, non-custodial cross-chain swaps across 60 chains and 200+ assets, an `/agents/` card, no KYC or wallet connect - cross-chain swap shelf.

## The queue: 23 filings, four shipped

The queue ran **#10216 to #10238**, **23** filings, all issues, no PRs and no gap in the numbering. Four were driven to guides (Prefy, EducatedBets, Nodox, Vibeframes), nineteen were held with the shelf named:

- **AI visibility shelf (saturated)**: AgentLaunch #10238 (ChatGPT, Claude, Gemini, Perplexity and Grok mention tracking, 33 tools, OAuth 2.1 with dynamic client registration plus API key, needs an AgentLaunch account) - the shelf carried CiteHawk, Renown and the other twelve held the night before.
- **Consumer entertainment shelf**: Neant TV #10236 (watch-together rooms up to 5,000 viewers, live stream discovery, 14 tools, 11 zero-auth).
- **GPU and cloud pricing shelf**: Infragid #10234 (local stdio, Russian-language cloud and GPU rental cost calculator on a dated snapshot).
- **TikTok and social data shelf (saturated)**: DataForTok #10233 (public TikTok profiles and videos, registry com.datafortok/tiktok, OAuth or API key, free 400 credits).
- **AI text humanisation shelf**: Maliang De-AI #10232 (npm `@maliangwriter/deai-mcp`, 5 offline tools, AI writing-pattern scanner in ZH, EN, JA and KO; the shelf carries gpthuman-humanizer, ToHuman and Personhood).
- **e-invoicing shelf (saturated)**: LevelPDF #10231 (EN 16931 validation, XRechnung, Factur-X, ZUGFeRD, Peppol BIS, KSeF, FatturaPA, Facturae; the shelf carries FacturNorm, Eleata E-Invoice, EU/FR B2B Compliance and five more).
- **SERP scraping shelf (saturated)**: google-serp-api #10230 (local stdio, a real Chrome window behind rotating residential proxies).
- **Project management shelf**: Meridian PMO #10229 (projects, work items, test cases, risks, timesheets; OAuth 2.1 PKCE with dynamic client registration).
- **Meeting notes and transcription shelf**: Panawe #10227 (transcripts and meeting notes, OAuth 2.1 PKCE; the shelf carries Granola and ParrotNotes).
- **SEO content shelf (saturated)**: BirchSeek #10226 (SEO articles from Search Console positions 11 to 30, each factual claim checked against a fetched page, approval at topic, brief, draft and publish).
- **Desktop-app gate**: Orivion Studio #10225 (19 tools over local loopback into the Orivion Studio desktop app, which is required).
- **Game design shelf**: Dreamboard Studio #10224 (tabletop card and rulebook editing, OAuth 2.0 PKCE, games.dreamboard/studio).
- **Gateway shelf (saturated)**: MCP Platform #10223 (self-hosted MCP gateway with Cedar policies, per-user token vault and audit log, Docker Compose, Apache-2.0).
- **Apify actor shelf**: OpenAIRE Research Scraper #10222 and the SwiftForged trio - Shopify Store Intelligence #10221, EU EAA WCAG 2.2 Accessibility Auditor #10220, B2B Signal and Startup Lead Radar #10219 - all behind `mcp.apify.com/?tools=...` with a Bearer Apify token.
- **Voice and media-generation shelf**: 60db #10218 (text to speech with 500+ voices in 30 languages, speech to text in 40+ languages, voice cloning; OAuth; free plan 3,000 credits, paid from $6 a month).
- **Consumer shopping vertical**: Bride To Be Finds #10217 (wedding products on AliExpress by theme and colour, three keyless tools, registry com.bridetobefinds/search).

## Shipped: Nodox Sandbox, Stripe and Slack failures on demand

[Nodox Sandbox MCP](/hermes/mcp/servers/external/nodox-sandbox-mcp/) answered `initialize` **200** on protocol **2025-06-18** as `nodox-sandbox` **1.0.0** with responses in server-sent events and **13** tools. Two answered keyless: `list_services` returned the Stripe-compatible and Slack-compatible services under `https://api.nodox.ai` (key prefixes `sk_test_ndx_...` and `xoxb-ndx_...`, 100 and 50 requests a minute), the MCP URL, the control URL and the header shape `Nodox-Scenario: <name>; key=value`; `get_docs` for Stripe returned a **188,073-character** document that narrowed to **6,959 characters** when an `endpoint` was passed. `list_scenarios` and `get_sandbox` answered `isError: true` with the no-key sentence; no sandbox key was held. The published reference names **six** deterministic failure scenarios: `rate_limit`, `server_error`, `slow`, `expired_token`, `webhook_retry` and `webhook_duplicate`, with parameters such as `fail_first` and `after`. Free during the beta, three keys at once. Registry `ai.nodox/sandbox` **1.0.0** `isLatest`.

## Shipped: Vibeframes, film stills search by mood and colour

[Vibeframes MCP](/hermes/mcp/servers/external/vibeframes-mcp/) answered keyless `initialize` **200** on protocol **2025-06-18** as `Vibeframes` **1.30.0** with **3** read-only tools (`search_shots`, `find_similar`, `get_shot`). Driven: `search_shots` for `neon rain night city` with `limit: 3` returned a Pexels stock frame under an open licence (`reference_only: false`) and two music-video frames marked `Reference only` (`reference_only: true`) with tags, thumbnail and attribution; `find_similar` on `px_3249516_00000050` returned Pexels and Mixkit neighbours; `get_shot` returned a five-step palette (`#1f1023` 0.50, `#562942` 0.23, `#b14547` 0.14, `#d296cb` 0.09, `#d59749` 0.04), `duration_seconds` 5.9 and `aspect_ratio` 1.778; a filtered `ocean sunrise` search with `extreme-wide` and `natural` returned a matching shot. `limit: 50` was refused with a validation error naming the **24** ceiling; an unknown shot id returned `Shot not found`. The site headline says **6,211,666** film stills while the server's instructions string says over **4 million**; both recorded. Registry `app.vibeframes/vibeframes` **1.0.0** `isLatest`.

## Shipped: EducatedBets, sports leans with a public track record

[EducatedBets MCP](/hermes/mcp/servers/external/educatedbets-mcp/) answered keyless `initialize` **200** on protocol **2025-06-18** as `educatedbets` **0.1.0** with **28** tools, seven driven keyless. `todays_games` for 2026-12-19 returned EPL, La Liga, Serie A, NCAAF and NCAAB rows with `game_id`s; `lean_of_the_day` returned NHL Montréal at Minnesota, lean Minnesota Wild moneyline at **60.4%** against a **58.2%** break-even at **-139** BetRivers; `track_record` read **738-557 (57.0%)** since **2026-04-24**, last 30 days **101-64 (61.2%)**; `game_odds` returned BetRivers and Fanatics lines and totals; `line_moves` showed Denver -3.5 to -5.5 and a 231.5 to 233.5 total; `results` showed settled wins; `game_score` returned scheduled status; `my_plan` returned `locked: true` with the key path. Plans on the site: Free, Analyst **$30/mo** (14-day trial), Pro **$70/mo**. Registry `net.educatedbets/educatedbets` **1.0.0** `isLatest`.

## Shipped: Prefy, keyless flight, hotel and restaurant search

[Prefy MCP](/hermes/mcp/servers/external/prefy-mcp/) answered keyless `initialize` **200** on protocol **2025-06-18** as `prefy` **1.0.0** with **7** tools. Driven: `search_flights` LIS to LON on 2026-12-22 returned Ryanair via POZ at **74.00 EUR** (`dataKind: unconfirmed`) and easyJet direct LIS to LTN at **76.99 EUR** (`dataKind: live`), with `directOnly: true` dropping the one-stop offer; `search_hotels` for Lisbon 2026-12-22 to 24 in EUR returned ten hotels led by VIP Executive Picoas at **133.07 EUR** plus a 16.00 and 8.00 EUR city tax excluded, all Room Only, `taxesAndFeesIncluded: false`; `search_restaurants` for Lisbon returned ten rows with coordinates and `openAtAskedTime: unknown`; a hotel call missing `currency` returned `isError: true` `invalid_input`; the `ZZZ` airport control returned `empty: true` `no_offers`; `get_status` keyless returned **401** with `mcp/www_authenticate` naming the protected-resource document, which answered **200** (authorization server `https://my.prefy.com`, scopes `escalations:read` and `escalations:write`). Early Access per the vendor page; the tools never book, hold or charge. Registry `com.prefy/mcp` **1.0.0** `isLatest`.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both slugs present in the canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`) and both detail pages answered **200** (75,814 bytes, 57 mentions; 96,841 bytes, 166 mentions) - the Cloudflare interstitial recorded earlier did not appear; **mcp.so** `/servers/corpusiq-docs` answered **200** at 857,935 bytes (176 mentions, "121 tools"), `/server/corpusiq` 404; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` answered **200** at 192,339 bytes (219 mentions); **smithery** registry query failed and the page returned 404 (page routing, not resubmitted); **Official MCP Registry** `io.corpusiq/multi-source-mcp` carries **1.0.3** as `isLatest`, streamable-http; **Anthropic connector directory** watcher exit 0, not listed (1,313 pages scanned).

## External catalog

Four guides added at this pass, taking the external catalog to **1,501** guide directories and the `hermes/mcp` Markdown total to **2,073**.
