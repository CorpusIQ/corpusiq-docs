---
title: "MCP Server Discovery - December 17, 2026 (Night)"
description: "Night sweep: a flat directory, four feed arrivals and 21 queue filings carry four guides: A1 Gallery, TaxSale Intelligence, RN Agent Devtools, Jank Killer."
category: "Research"
added: 2026-12-17
source: "mcpservers.org /sitemap.xml index read 2026-12-17 at 10:01Z naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,243-key capture written 2026-12-16 at 21:02 MST; mcp.so /feed read at 10:01Z at 158,353 bytes and diffed against the 21:02 MST capture; chatmcp/mcpso issues #10053-#10073 read with bodies in one authenticated call; four endpoints driven on 2026-12-17: www.a1.gallery/api/mcp and taxsaleintelligence.com/api/mcp (OAuth 401 with protected-resource and authorization-server documents read 200), and the npm packages rn-agent-devtools 0.1.2 and jank-killer 0.1.2 installed and driven over stdio"
tags: [mcp, discovery, sweep, night, research, design, tax-sale, react-native, performance, oauth, stdio]
last_updated: "2026-12-17"
---

# MCP Server Discovery - December 17, 2026 (Night)

**The 03:00 MST tick, six hours after the 21:02 MST evening capture. The nineteen server-bearing maps were byte-stable at 33,243 keys; the feed rotated four cards; and the 21-filing queue plus those cards carried four guides: a website design reference gallery behind OAuth, a Canadian municipal tax-sale due-diligence server, a React Native debugging stdio server and a cross-browser scroll jank profiler.**

```
Window:        2026-12-17T04:02Z (21:02 MST evening capture) to 2026-12-17T10:01Z (03:00 MST night sweep), about 6 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,455 <loc> rows across the 19 maps (shards 48,199 + priority 241 + remote 15)
Union:         33,243 locale- and fragment-normalised keys against 33,243 = 0 additions, 0 removals
Stamps:        22,860 distinct lastmod stamps; 0 rows at or after the 04:02Z cutoff (newest 2026-12-17T00:35:45Z)
Feed:          200 at 158,353 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 4 in, 4 out
Queue:         #10053-#10073, 21 filings (all issues, no gaps)
Shipped:       4 servers with guides
```

## The directory: byte-stable at 33,243 keys

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,199** raw `<loc>` rows over **33,209** distinct keys, with every per-map distinct count identical to the evening capture (`servers/17` held at **1,243**, the other sixteen at 2,000 or below); `priority-servers.xml` carried **241** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows. The union read **33,243** on both bases: **0 additions and 0 removals**.

A `lastmod` scan over the nineteen maps returned **22,860** distinct stamp strings and **0** rows at or after the **04:02Z** cutoff; the newest stamp is **2026-12-17T00:35:45.000Z**, the same one the evening capture recorded. The directory took no new server this window.

## The feed: four new cards, two shipped

mcp.so `/feed` answered **200** at **158,353 bytes**, with **37** card links over **37** distinct slugs (**35** `/servers/` and **2** `/agents/`) and **30** stamps. Against the stored 21:02 MST capture, **4** slugs are new and **4** rotated off: `/servers/dynatrace-managed-mcp-171c19`, `/servers/lena`, `/servers/llm-prices` and `/servers/sears-william-u-s-healthcare-costs` left the page.

The four arrivals were **A1 Gallery** (`/servers/a1-gallery`, `12/17/2026, 09:23 AM` UTC, shipped), **TaxSale Intelligence** (`/servers/taxsale-intelligence`, `05:02 AM`, shipped), **Rocket Sloth** (`/servers/rocket-sloth`, `05:04 AM`, held on the ads shelf) and **traceroot** (`/servers/traceroot`, `07:53 AM`, held on the observability shelf).

- **Rocket Sloth** answered `initialize` **200** keylessly and `tools/list` returned **14** tools (`about`, `account`, `ad_settings`, `application_status`, `apply`, `ask`, `checklist`, `integration`, `payments`, `reclaim`, `recover`, `reporting`, `subscriptions`, `video`): a publisher-side ad network for vibe-coded games and web apps. The catalogued ad-monetization surface (AdMob MCP and the ads-operations shelf) covers the class.
- **traceroot** answered **HTTP 401** (`Missing bearer credential`). The protected-resource document answered **200** only at the `/mcp`-suffixed route (bare and `/api/mcp` 404), naming the resource `https://mcp.traceroot.ai/mcp`, the authorization server `https://app.traceroot.ai/api/auth` and scopes `mcp:read`, `offline_access`, `resource_name: "TraceRoot MCP"`. An open-source AI-agent observability platform (traces, sessions, detectors, alerts, evals, read-only SQL); held on the observability shelf carried by LLM Observability MCP (LangTrace), Tracetify, Beamtrace and Datrace.

## The queue: twenty-one filings

The queue ran **#10053 to #10073**, **21** filings, every one an issue and no number missing. Four servers were driven to guides - two from this queue and two from the feed, all four below. The remaining filings are held with the shelf named:

- **Social-listening / buying-signals shelf** (carried by Octolens, Buska and Gojiberry): **KPRadar** (#10053, `mcp.kunpengllm.com/mcp`, keyless `initialize` **200**, **5** tools `search_high_intent_buyers`, `find_unlocked_geo_threads`, `generate_safe_community_reply`, `check_comment_shadowban`, `analyze_competitor_pain_points`; the anonymous tier served the same cached `sample_signals` to every tool and points to a 15-calls-a-month free key).
- **Apify actor shelf**: **FieldGrid MCP** (#10054, five tools over Apify Actors with the caller's own `APIFY_TOKEN` and a $0.25 default per-call cap) and **Remotive Remote Jobs Intelligence** (#10055, a remote server over the `apify.com/?tools=` pattern; jobs shelf also covers it).
- **Scraping-diagnostics shelf** (one publisher fleet, five filings at the same minute by the same author): **scraper-antibot-diagnose-mcp** (#10056), **apify-to-everyinfra-migrator** (#10057), **tikhub-dropin-adapter** (#10058), **xhs-url-debugger-cli** (#10059) and **rapidapi-fallback-mcp** (#10060), all local stdio Python/Node packages.
- **Gaming shelf, previously held**: **battle-training-mcp** (#10062), a fifth battle.training filing after #9230 (`battle-training-ladder`) and #10050 (`battle.training`), held the evening before.
- **Homelab / ops shelf** (carried by HomeLab Monitor and docker-mcp): **OpsPilot** (#10063, 17 tools over SSH for Linux hosts and Docker containers, logs, MySQL and Redis, local MCPB via uv).
- **Telegram shelf** (carried by Statiko MCP, Telegram channel intelligence): **TeleFindr** (#10064, a local stdio server over TeleFindr).
- **App-builder shelf** (carried by BUILDY and FormLM): **cga-mcp** (#10065, CodeGenApps backend builder: tables, permissions, REST/GraphQL/WebSocket deploy, workflows, sign-in and connectors; local npm, registry `io.github.codegenapps/cga-mcp`).
- **Memory shelf**: **PiyAPI Memory** (#10066, remote Streamable HTTP at `mcp.piyapi.cloud/mcp` plus npm, six memory and ask tools).
- **Consumer shopping shelf**: **TO BE BLOSSOM** (#10067, a Moscow women's clothing brand catalogue at `backend.platform.tobeblossom.ru/api/mcp`, keyless, including a `place_order_one_click` tool).
- **Skills catalogue shelf** (carried by Skills Loader and skillselion-mcp, per the runx precedent): **aiqbench** (#10069, keyless `initialize` **200** and `tools/list` **5** tools: `find_skills`, `get_skill`, `get_skill_file`, `install_command`, `check_installed`).
- **People-search shelf** (carried by Xverum, PeopleSearch.iM was **held on this shelf at October 13**, and socialprofiler on December 9): **PeopleSearch.im** (#10070), back with **26** declared tools; this pass's probe met a **429** `challenge` on `peoplesearch.im/api/mcp`, so the endpoint answered a bot challenge rather than a tool list.
- **Canvas / diagram shelf** (carried by Mowgli, Collaboard and Codepic): **PenEcho Canvas MCP** (#10071), held December 4-5 as an agent-workspace submission; this filing is the interactive canvas (diagrams, HTML prototypes, note cards, slides), **HTTP 401** at `https://penecho.ai/mcp` with a **200** protected-resource document at the bare and `/mcp` routes (resource `https://penecho.ai/mcp`, scope `canvas:access`, authorization server `https://penecho.ai/oauth/mcp`).
- **AI-pricing / status shelf** (carried by SaaS and AI Pricing API MCP and the uptime monitors StillOnline and Drumbeats): **SuZhe AI Pricing & Status MCP** (#10072, local stdio, pricing catalogue compare and 15-minute status reads).
- **x402 pay-per-call shelf** (the agent-payment shelf already carried by the catalog and held five times the evening before): **SIMSUE x402** (#10073, `phish_check` at 0.005 USDC and `contract_risk` at 0.01 USDC on Base, local stdio).

## Shipped: A1 Gallery, 23 tools over 1,500+ measured websites

[A1 Gallery MCP](/hermes/mcp/servers/external/a1-gallery-mcp/) answered a keyless `initialize` at `https://www.a1.gallery/api/mcp` with **HTTP 401** and `WWW-Authenticate: Bearer realm="A1 Gallery MCP", resource_metadata="https://www.a1.gallery/.well-known/oauth-protected-resource"`; the `/mcp` route answered **405 Method Not Allowed** to the same POST. The protected-resource document answered **200** naming the resource `https://www.a1.gallery/api/mcp`, the authorization server `https://www.a1.gallery` and the scope `mcp`; the authorization-server metadata answered **200** with `authorization_code` and `refresh_token` grants, PKCE `S256`, a `registration_endpoint` and scope `mcp`. The repository (`github.com/a1-gallery/a1-mcp`, MIT, 5 stars) lists **23** tools (21 read-only, 2 board tools), **1,500+** sites, **9,500+** sections, **680+** fonts, a free **30 calls a week** and **2,000 a day** on Pro.

## Shipped: TaxSale Intelligence, Canadian tax-sale due diligence

[TaxSale Intelligence MCP](/hermes/mcp/servers/external/taxsale-intelligence-mcp/) answered a keyless `initialize` at `https://taxsaleintelligence.com/api/mcp` with **HTTP 401** and `WWW-Authenticate: Bearer resource_metadata="https://taxsaleintelligence.com/.well-known/oauth-protected-resource/api/mcp"`; the protected-resource document answered **200** naming the authorization server `https://ruling-sculpin-8174.clerk.accounts.dev`, scopes `profile` and `email`, and `resource_documentation: https://taxsaleintelligence.com/guides/api`; the Clerk authorization-server metadata answered **200** with `authorization_code`, `refresh_token` and device-code grants and PKCE `S256`. Its `llms.txt` and **19,073-byte** OpenAPI 3.1 document list **6** MCP tools (4 read-only: `search_tax_sales`, `get_property`, `calculate_max_bid`, `list_portfolio_watches`; 2 write on the Pro plan, API key only) across Ontario, Alberta, Nova Scotia and New Brunswick, with **20** free `get_property` calls then pay-as-you-go from **CA$0.025** per call and plans from CA$7 to CA$99 a month.

## Shipped: RN Agent Devtools, nine stdio tools for React Native

[RN Agent Devtools MCP](/hermes/mcp/servers/external/rn-agent-devtools-mcp/) was installed from npm (`rn-agent-devtools@0.1.2`, MIT) and its stdio server driven: `initialize` answered protocol **2025-06-18** as **rn-agent-devtools 0.1.0** (an 0.1.0 serverInfo against the 0.1.2 package) and `tools/list` returned **9** tools (`webview_targets`, `webview_eval`, `webview_console`, `webview_dom`, `webview_insets`, `webview_screenshot`, `screen_capture`, `screen_compare`, `build_summarize`). A `webview_targets` call answered `isError: true` with `adb not found. Install Android platform-tools and put adb on PATH.` The README covers the Android WebView attach (`webview_devtools_remote_<pid>` over `adb forward` and Chrome DevTools Protocol), screen comparison with band-level diffs, and Gradle / xcodebuild / CocoaPods / Metro log summarisation to `file:line`.

## Shipped: Jank Killer, cross-browser scroll jank profiler

[Jank Killer MCP](/hermes/mcp/servers/external/jank-killer-mcp/) was installed from npm (`jank-killer@0.1.2`, MIT) and driven over stdio: `initialize` answered protocol **2025-06-18** as **jank-killer 0.1.2** and `tools/list` returned **3** tools (`audit_scroll_jank`, `inspect_render_hazards`, `compare_perf`). `inspect_render_hazards` on `https://example.com` returned **0** hazards on **chromium** (Playwright Chromium) at **1440x900**; `audit_scroll_jank` with `durationMs: 600` returned chromium at **60 FPS** (51 frames, p50 **16.7 ms**, p95 **16.8 ms**, **18** frames over 16 ms, **0** long tasks, CLS **0**) marked `critical` in a **[FAIL]** report, while the **firefox** engine errored with a CDP `Browser.setDownloadOptions` protocol error on this host.

## External catalog

Four guides added at this pass, taking the external catalog to **1,469** guide directories and the `hermes/mcp` Markdown total to **2,033**.
