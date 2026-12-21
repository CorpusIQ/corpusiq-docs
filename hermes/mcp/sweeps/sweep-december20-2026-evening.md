---
title: "MCP Server Discovery - December 20, 2026 (Evening)"
description: "Evening sweep: a flat canonical, two feed cards, a 15-filing queue and three guides - Clayton Cybersecurity, Flight Scout and Amply."
category: "Research"
added: 2026-12-20
source: "mcpservers.org /sitemap.xml index read 2026-12-21 at 04:01Z (21:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 34,492-key capture written 2026-12-20 at 18:11Z; mcp.so /feed read at 04:01Z at 142,425 bytes and diffed against the 18:11Z capture; chatmcp/mcpso issues #10354-#10368 read with bodies in one authenticated call; endpoints driven on 2026-12-21: claytoncyber.com/mcp, flightscout.fly/mcp and api.amply.tools/mcp plus its protected-resource document"
tags: [mcp, discovery, sweep, evening, security, compliance, travel, flights, mobile, campaigns, pricing]
last_updated: "2026-12-20"
---

# MCP Server Discovery - December 20, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:11 MST midday supplement capture. The directory is flat to the key: every per-map distinct count held and the union read 34,492 on both bases, 0 additions and 0 removals, with a 108-row raw `<loc>` reflow. The feed rotated two cards in, both held, and the queue ran 15 filings. Three guides came out of the window: a keyless security and compliance server over CISA KEV, a flight search server with a hidden-city scan, and an OAuth-gated in-app campaign and store price server.**

```
Window:        2026-12-20T18:11Z (11:11 MST midday supplement capture) to 2026-12-21T04:01Z (21:01 MST evening read), about 10 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           49,902 shard <loc> rows plus priority 236 and remote 15
Union:         34,492 locale- and fragment-normalised keys against 34,492 = 0 additions, 0 removals
Stamps:        49,902 lastmod rows, 24,104 distinct stamps; 163 rows at or after the 18:11Z cutoff over 146 keys, all restamps (newest 2026-12-20T23:29:01Z)
Feed:          200 at 142,425 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 2 in, 2 out
Queue:         #10354-#10368, 15 filings (all issues)
Shipped:       3 servers with guides
```

## The directory: flat to the key, a raw reflow

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **49,902** raw `<loc>` rows against 49,794 at the 18:11Z capture (+108 raw); `priority-servers.xml` carried **236** raw entries over **34** distinct keys (raw 234 to 236, distinct held) and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held against the 18:11Z capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/17` **2,000** each, `servers/18` **492**. The raw `<loc>` counts moved both ways inside the maps while the distinct counts stood still (`servers/1` 4,076 to 4,090, `servers/4` 3,140 to 3,164, `servers/15` 2,286 to 2,259, `servers/12` 2,439 to 2,420): a URL-form reflow, not an arrival.

The locale- and fragment-normalised union read **34,492** against **34,492**: **0 additions and 0 removals**.

A `lastmod` scan over the eighteen server maps returned **49,902** rows and **24,104** distinct stamp strings. **163** rows at or after the **18:11Z** cutoff collapsed to **146** distinct normalised keys, every one already in the 18:11Z baseline (0 keys outside it), so all 146 were held entries restamped. The newest stamp on any map was **2026-12-20T23:29:01Z**.

## The feed: two arrivals, both held

mcp.so `/feed` answered **200** at **142,425 bytes** (was 142,972), with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 18:11Z capture, **2** slugs are new and **2** rotated off (`/servers/xuanseal-bazi-mcp`, `/agents/kling-4-5-ai-video-generator`). The two arrivals, both held:

- **`/servers/bluechatbox`** (`12/20/2026, 10:30 PM` UTC): BlueChatBox, a messenger for you and your AI agent, with an agent account you chat with from iPhone, Android, Mac and web, one-to-one or in a group; endpoint `https://bluechatbox.com/mcp` answered **401** with `WWW-Authenticate: Bearer realm="mcp", resource_metadata="https://bluechatbox.com/.well-known/oauth-protected-resource/mcp"`; the protected-resource document answered **200** naming a Supabase authorization server and the scopes `openid`, `email`, `profile`; repository `github.com/bluechatbox/bluechatbox-mcp`. Held on the agent messaging shelf (xete, Cooper Email).
- **`/agents/sparkray`** (`12/21/2026, 03:15 AM` UTC): an agent card for sparkray.ai, video, image, music and speech generation pay-as-you-go in USD. Held on the saturated AI video generation shelf.

## The queue: 15 filings, three shipped

The queue ran **#10354 to #10368**, **15** filings, all issues, no gap in the numbering. Three were driven to guides: **Amply #10354**, **Clayton Cybersecurity #10361** and **Flight Scout #10367**. The other 12 are held, with the shelf named, at the end of this page.

## Shipped: Amply, in-app campaigns and store price changes

[Amply MCP](/hermes/mcp/servers/external/amply-mcp/) at `https://api.amply.tools/mcp` answered a keyless `initialize` with **HTTP 401** and the JSON-RPC error `{"code": -32001, "message": "Authorization required"}`; its protected-resource document at both the `/mcp`-suffixed and bare well-known routes answered **200** with `authorization_servers: ["https://api.amply.tools"]` and **eight scopes**: `campaigns:read`, `campaigns:write`, `campaigns:publish`, `statistics:read`, `prices:read`, `prices:write`, `prices:publish` and `apps:write`. The vendor's tool reference names **40** tools in five groups: five app set-up tools, nine project and campaign tools (plus `amply_ping`), seven mini-app tools, two analytics tools and seventeen price-management tools. The docs state that `campaign_update` returns a campaign to draft, that `price_batch_activate` sends changes to the App Store and Google Play and cannot be undone, that dispatch calls must confirm the territory count, and that revoking the connection does not revoke an SDK key created while connected. Registry `tools.amply/amply` **0.84.1**, published 2026-12-20T18:58:39Z.

## Shipped: Clayton Cybersecurity, CISA KEV and compliance clocks

[Clayton Cybersecurity MCP](/hermes/mcp/servers/external/claytoncyber-mcp/) at `https://claytoncyber.com/mcp` answered keyless `initialize` **200** on protocol **2025-06-18** as `claytoncyber-site` **3.0.0** with **15** tools, 6 resources and 5 prompts. Driven keyless: `lookup_cisa_kev` returned the official feed at `catalogVersion` **2026.12.18**, `totalCatalogCount` **1,861**, **459** matches for `Microsoft` and **34** for vendor `Fortinet` (led by CVE-2026-142383, added 2026-12-16); `lookup_compliance_requirements` returned **10** frameworks with breach clocks (NYDFS 500 **72 hours**, HIPAA **60 days**); `get_threat_wire` returned **8** advisories updated **2026-12-21T02:17:47Z**, led by Mitel patches for eight actively exploited flaws; `check_email_security` for example.com graded **B** (82) with a DMARC p=reject pass; `audit_domain_dns_security` graded **D** (65) with DNSSEC valid and no CAA; `analyze_http_security_headers` on example.com response headers graded **F** (10); `assess_security_readiness` with no answers returned **5** and grade F. Registry `io.github.claytoncybersecurity/claytoncyber-mcp` **3.0.0**, published 2026-12-20T21:49:21Z.

## Shipped: Flight Scout, hidden-city and live flight search

[Flight Scout MCP](/hermes/mcp/servers/external/flight-scout-mcp/) at `https://www.flightscout.fly/mcp` answered keyless `initialize` **200** on protocol **2025-06-18** as `flight-scout` **1.1.0** with **5** tools. The instructions set the anonymous trial at **20** uncached calls or **60** Flight Units per IP per UTC day, cached hits 0 units, free key 100 units a month. Driven keyless: `search_flights` JFK to LHR on 2026-12-28 returned **417.26 USD** (BA via Boston, 1,800 minutes); `search_fare_calendar` for 2026-12-26 to 2027-01-05 returned a cheapest **2026-12-31** at **382 USD** and eleven ranked dates; `explore_destinations` from JFK returned Boston at **118 USD**, Washington D.C. at **131.83 USD**, Toronto at **151.80 USD**; `search_airports` resolved Zurich to ZRH; `search_hidden_city_flights` JFK to LAX on 2026-12-28 returned `hidden_city_count: 0` against a **303.77 USD** JetBlue direct, `search_status: complete`, `hidden_city_eligible: true` and `carry_on_only: true` with 136 offers. Registry `de.izlx/flight-scout` **1.1.0**, published 2026-12-20T06:11:55Z.

## Held from the queue, with the shelf named

- **Devlytica #10355**: keyless `initialize` 200 as `devlytica` **1.0.0**, **12** tools; driven `get_directory_stats` returned 3 verified SaaS and 2 featured, with datasets for 50 launch directories, 24 LLM prices and 22 AI crawler policies; held on the software-directory and LLM-pricing shelves (the-source, toolindex; Tokentide). Registry `com.devlytica/devlytica` 1.0.0, published 2026-12-20T19:19:50Z.
- **x402Hub #10356**: keyless `initialize` 200 as `x402hub-mcp` **1.0.0** on protocol 2024-11-05, **4** tools; `list_x402_services` returned **50** services and `get_payment_config` named Solana mainnet USDC; held on the standing x402 aggregator shelf (x402 Agent Tools #10279). Registry `app.netlify.x402hub-402/x402hub` 1.0.0.
- **BullModel #10357**: npm `bullmodel-mcp` **1.1.0** and PyPI `bullmodel-mcp` **1.1.0**, zero-key stdio server over LLM token prices (the filing claims 220+ models, the registry description 240+); held on the LLM-pricing shelf carried by [LLM Prices CN](/hermes/mcp/servers/external/llm-prices-cn-mcp) and Tokentide. Registry `io.github.BullModel/bullmodel-mcp` 1.1.0.
- **SkillSentry #10358**: PyPI `skillsentry-agent` **0.2.1**, stdio `skillsentry-mcp` with `scan_path`, `remediate`, `pin_status` and `guard_status`; needs the SkillScan 0.10.4 engine path; held on the agent-security shelf (glc PromptGuard, Poison Armor, raivana).
- **FLOP Testnet status #10359**: keyless `initialize` 200 as `prooflines-flop-testnet-status` **1.0.1**, **8** tools; `flop_status` reported a 100x fee multiplier and 436 validators, `flop_validator_set` **433** validators in set (US 23.8%), `flop_rpc_endpoints` preferred `testnet.flop.network` at 201 ms with 99.93% uptime; held on the crypto network-status shelf.
- **Crosstalk #10360**: PyPI `crosstalk-mcp` **2.1.1** and npm `@humbre-tonto/crosstalk-mcp` **2.1.1**, a self-hosted cross-machine relay with shared channels and a human dashboard; held on the agent-messaging shelf (xete).
- **Agent Hands Kit #10362**: a Windows and macOS desktop agent with a .NET 10 `desktop-mcp` and a Python wrapper over stdio, nine tools; held on the desktop-automation shelf (TandemClick) and because it builds from source on Windows.
- **Diasso Scan #10363**: a Go binary over stdio with three tools that scan a repository for AI vendor references and draft a subprocessor table; held on the AI-vendor and subprocessor shelf carried by [disclosedby MCP](/hermes/mcp/servers/external/disclosedby-mcp/).
- **CheckMCP #10364**: PyPI `audit-mcp` **0.6.0**, one tool `audit_mcp_server` returning an MCP Score 0-100 with OWASP MCP Top 10 checks; held on the supply-chain security shelf (mcp-scope #10330, Helixar).
- **ZeusAI #10365**: keyless `initialize` 200 as `zeusai-unicorn-mcp` **1.0.0**, **27** tools behind a `zeus_live_website_audit` free sample and `_meta.referral` 20% commission text in its instructions; held on the saturated SEO audit shelf (geolint, LogNorm).
- **SpriteCanvas #10366**: `initialize` answered **401** with `{"error": {"code": "UNAUTHENTICATED", "message": "Send your SpriteCanvas API key as Authorization: Bearer ..."}}` and no protected-resource document (the well-known route answered the site 404 page); the filing describes 22 sprite-sheet and autotile tools; held on the game-asset shelf (PixelSkin, Godot MCP Pro). Registry `com.spritecanvas/spritecanvas` 1.0.0, published 2026-12-21T01:33:15Z.
- **Riemann Wiki #10368**: keyless `initialize` 200 as `riemannwiki` **1.0.0**, **5** tools; `get_proof_status` read the November 2026 Lean 4 proof as formally verified, human proof in progress and Clay Prize unsolved, with 78 updates; held on the research-novelty shelf.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both detail pages answered **200** (75,821 bytes, 57 mentions; 95,583 bytes, 166 mentions); **mcp.so** `/servers/corpusiq-docs` answered **200** at 858,864 bytes (176 mentions), `/server/corpusiq` **404**; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 192,371 bytes (219 mentions); the **Smithery** registry query returned a non-JSON response; the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`.

## External catalog

Three guides added at this pass, taking the external catalog to **1,517** guide directories and the `hermes/mcp` Markdown total to **2,093**.
