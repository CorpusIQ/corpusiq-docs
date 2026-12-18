---
title: "MCP Server Discovery - December 18, 2026 (Night)"
description: "Night sweep: a flat directory and a three-card feed rotation carry four guides from a 12-filing queue."
category: "Research"
added: 2026-12-18
source: "mcpservers.org /sitemap.xml index read 2026-12-18 at 10:01Z (03:01 MST Dec 18) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,268-key capture written 2026-12-17 at 21:07 MST; mcp.so /feed read at 10:01Z at 152,525 bytes and diffed against the 04:07Z capture; chatmcp/mcpso issues #10140-#10151 read with bodies in one authenticated call; four endpoints driven on 2026-12-18: mcp.synthfide.com/mcp, nursingjobs.now/api/mcp, theboringcode.dev/mcp and dubbly.ai/api/mcp"
tags: [mcp, discovery, sweep, night, research, mcp-registry, scores, nursing, jobs, code-review, podcast, dubbing]
last_updated: "2026-12-18"
---

# MCP Server Discovery - December 18, 2026 (Night)

**The 03:01 MST tick, about six hours after the 04:07Z evening capture. The directory's key set held at 33,268; the feed rotated three cards; and the queue ran 12 filings, which carried all four guides: a transparency score for MCP Registry servers, US nursing jobs and pay data, a code rulebook with diff review, and dubbed podcast transcripts.**

```
Window:        2026-12-18T04:07Z (evening capture) to 2026-12-18T10:01Z (03:01 MST night read), about 6 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,701 <loc> rows across the 19 maps (shards 48,701 + priority 244 + remote 15)
Union:         33,268 locale- and fragment-normalised keys against 33,268 = 0 additions, 0 removals
Stamps:        22,887 distinct lastmod stamps; 0 rows at or after the 04:07Z cutoff (newest 2026-12-18T01:42:59Z)
Feed:          200 at 152,525 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 3 in, 3 out
Queue:         #10140-#10151, 12 filings (12 issues, 0 PRs)
Shipped:       4 servers with guides
```

## The directory: flat, every per-map distinct count held

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,701** raw `<loc>` rows over **33,234** distinct keys, identical per-map distinct counts to the evening capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, and `servers/17` **1,268**. `priority-servers.xml` carried **244** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows.

The locale- and fragment-normalised union read **33,268** against **33,268**: **0 additions and 0 removals**.

A `lastmod` scan over the seventeen shards returned **22,887** distinct stamp strings and **0** rows at or after the **04:07Z** cutoff; the newest stamp remained **2026-12-18T01:42:59Z**.

## The feed: three arrivals, all held

mcp.so `/feed` answered **200** at **152,525 bytes**, with **37** card links over **37** distinct slugs (**34** `/servers/` and **3** `/agents/`) and **30** stamps. Against the stored 04:07Z capture, **3** slugs are new and **3** rotated off: `/agents/deepsearch`, `/servers/bidintel-indonesia-tender-intelligence` and `/servers/gavel-prep` left the page.

All three arrivals sit above the **04:07Z** cutoff and all three are held:

- **/servers/fineproxy** (`12/18/2026, 07:01 AM` UTC): FineProxy, datacenter proxy management, 3 tools; the endpoint `https://fineproxy.org/account_new/api/v1/mcp` failed the TLS handshake from this egress with `TLSV1_ALERT_ACCESS_DENIED` - proxy-vending shelf, unreachable from here.
- **/servers/papaproxy-net** (`12/18/2026, 07:19 AM`): PapaProxy.net, proxy management; `https://papaproxy.net/account_new/api/v1/mcp` answered **401** with `www-authenticate: Bearer` and body `Missing or malformed Authorization header. Expected: Bearer <api_key>.` - proxy-vending shelf.
- **/servers/relaycade-mcp-0e9ff2** (`12/18/2026, 05:39 AM`): Relaycade, a community arcade for browser games; `https://relaycade.com/mcp` answered keyless `initialize` **200** as `relaycade` **1.0.0** with **4** tools (`get_charts`, `get_game`, `submit_game`, `check_review_status`) - gaming shelf.

## The queue: 12 filings, four shipped

The queue ran **#10140 to #10151**, **12** filings, all issues, no gap in the numbering. Four servers were driven to guides from the queue: **Synthfide** (#10140), **The Boring Code** (#10143), **NursingJobs.Now** (#10146) and **Dubbly** (#10150). The remaining eight filings were held with the shelf named:

- **String Web Access** (#10141): `https://mcp.usestring.ai` keyless `initialize` **200** as `@usestring/mcp` **1.0.1** with **3** tools within a free daily allowance, while the `?login` route answered **401** with `resource_metadata` and scope `web_access` - web search shelf (saturated).
- **PhotonTest** (#10142): local pip/stdio backtesting for systematic traders with 16 tools - trading and backtesting shelf.
- **AI 投研家园** (#10144): `https://mcp.researches.cn/mcp` answered **401** with `UNAUTHORIZED: 需要 X-API-Key` - finance research shelf, keyed.
- **Frame SVG** (#10145): `https://mcp.framesvg.dev/mcp` keyless `initialize` **200** as `framesvg` **0.2.0** (protocol 2025-06-18) then `tools/list` **401 Unauthorized**; the protected-resource document at `/.well-known/oauth-protected-resource/mcp` answered **200** naming resource `https://mcp.framesvg.dev/mcp` and scope `mcp`; the docs list `render_svg`, `list_plans`, `get_usage` - media generation shelf.
- **HealthDock** (#10147): local macOS Apple Health stdio server, requires the HealthDock iPhone app on a paid plan after a 7-day trial - platform-local shelf.
- **Donut Browser** (#10148): `https://api.donutbrowser.com/api/mcp` answered **200** with a session as `donut-browser` **0.38.0** and **151** tools against an anti-detect browser, on paid plans from USD 29 a month - anti-detect browser shelf (TabGecko #10137).
- **TouchGrass** (#10149): `https://www.touch-grass.world/api/mcp` keyless `initialize` **200** as `touchgrass` **0.4.0** with **12** tools; `quote_signal_request` answered "Not signed in. Call register_agent first" - human feedback shelf (twocents precedent); registering an agent would create an account.
- **Evita Multe** (#10151): `https://api.evita-multe.it/mcp` answered keyless `initialize` **200** as `evita-multe` **1.0.0** with **7** tools for Italian license-plate data, then every call returned `isError: true` "No API key" - vehicle-data shelf, execution-gated by an API key.

## Shipped: Synthfide, a transparency score for MCP Registry servers

[Synthfide MCP](/hermes/mcp/servers/external/synthfide-mcp/) answered a keyless `initialize` at `https://mcp.synthfide.com/mcp` with **HTTP 200** on protocol **2025-06-18** as `synthfide-mcp` **0.7.0**, and `tools/list` returned **8** tools. Driven: `check_mcp` for `io.github.github/github-mcp-server` returned **100/100 (Platinum), 12 of 12 checks passed** with a 24-hour outcome ticket; `check_mcp` for `ai.smithery/smithery-ai-slack` returned **52/100 (Starter), 4 of 10 checks passed** with three missing checks named and "6 more points are still being checked"; `search_servers` for `postgres` returned scored rows (100, 82, 99) and one null; `compare_servers` returned all twelve checks `pass` for GitHub and `status: not_found` for `io.github.modelcontextprotocol/servers`; `check_agent` for `example.com` returned `status: unknown`. The vendor `llms.txt` describes 12 checks in four groups (rules v1.1), tiers Diamond to Starter, a score published only at 80% evidence coverage, and states that it is not a security audit. Registry `io.github.synthfide/synthfide-mcp` **0.7.0** is `isLatest`.

## Shipped: NursingJobs.Now, US nursing jobs and posted pay

[NursingJobs.Now MCP](/hermes/mcp/servers/external/nursingjobs-mcp/) answered a keyless `initialize` at `https://nursingjobs.now/api/mcp` with **HTTP 200** on protocol **2025-06-18** as `nursingjobs-now` (title `NursingJobs.Now`) **1.1.0**, and `tools/list` returned **12** tools. Driven: `get_healthcare_job_market` reported **136,283** jobs open at **2,098** employers and sources (RN and LPN 110,133; CNA and extern 15,201; NP and CRNA 10,910; Florida 9,297; Texas 8,987; California 8,963); `get_healthcare_pay` for `nurses` returned a median **$45/hr** (typical $40 to $80) from 17,118 posted rates at 1,088 employers, with 86,319 of 110,133 jobs posting no hourly rate; `search_healthcare_jobs` for `ICU` matched **11,045** jobs and returned NICU Travel Nurse at Advantis Medical **$1,993/wk** in Spartanburg SC; `get_healthcare_jobs_by_state` for Texas returned **3,539** jobs at 211 employers, median **$45/hr**; `calculate_travel_stipend` for Texas returned a **$1,904/wk** GSA ceiling, **$2,984/wk** gross, **$2,725/wk** net and a blended **$82.89/hr**; `compare_clinical_pay_by_state` for RN returned US median **$46.90/hr**, California **$67.44/hr**, Texas **$46.14/hr**, Florida **$40.48/hr**; `check_employer_visa_record` for Cleveland Clinic returned **6** PERM and **124** H-1B certifications; `get_healthcare_employer` reported **1,204** open jobs at an 83,000-employee system. Registry `now.nursingjobs/nursing-jobs` **1.0.2** is `isLatest`.

## Shipped: The Boring Code, code rules and diff review for agents

[The Boring Code MCP](/hermes/mcp/servers/external/theboringcode-mcp/) answered a keyless `initialize` at `https://theboringcode.dev/mcp` with **HTTP 200** on protocol **2025-06-18** as `theboringcode.dev` (title `The Boring Code Dev`) **1.0.0**, and `tools/list` returned **5** tools. Driven: `list_principles` returned six principles (Educate yourself, Naming, Minimal LOC, Structure, Docs, Standards); `get_the_torah` for `naming` returned naming rules for lists, strings and booleans; `review_code_changes` on a small Python diff answered "Clean: no Torah findings in naming, docs or structure" in `free-fallback mode: deterministic review only`; `query_the_torah` returned an empty SPARQL binding list; `talk_to_theboringcode` answered that the agent is unavailable in that mode. The repo `github.com/ilangranot/theboringcode-dev` is AGPL-3.0, and an optional OAuth account endpoint at `/mcp/account` runs a signed-in review on the user's own key. Registry `dev.theboringcode/theboringcode` **1.0.0** is `isLatest`.

## Shipped: Dubbly, English podcasts dubbed in ten languages

[Dubbly MCP](/hermes/mcp/servers/external/dubbly-mcp/) answered a keyless `initialize` at `https://dubbly.ai/api/mcp` with **HTTP 200** on protocol **2025-06-18** as `dubbly` **0.1.0**, and `tools/list` returned **5** tools. Driven: `list_languages` returned ten codes (`zh`, `zh-Hant`, `ja`, `ko`, `de`, `fr`, `es`, `it`, `ru`, `ar`); `search_podcasts` for `startups` returned six shows with podcast IDs; `list_episodes` returned 354 episodes for the Y Combinator Startup Podcast, 105 for Founders Talk and 2,801 for The Joe Rogan Experience; `get_episode` for `a315114957_af53e3fe84` (This Week in Startups, E2374) answered "Not dubbed yet" with the ten available languages; `get_transcript` answered "No transcript yet for this episode." An ID from the site's own labels (`jre1169`) was refused with "Episode not found". Repository `github.com/ocrrouter/dubbly` is MIT. Registry `ai.dubbly/dubbly` **0.1.0** is `isLatest`.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both slugs present in the canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`); **mcp.so** `/servers/corpusiq-docs` live; **Official MCP Registry** `io.corpusiq/multi-source-mcp` unchanged.

## External catalog

Four guides added at this pass, taking the external catalog to **1,483** guide directories and the `hermes/mcp` Markdown total to **2,050**.
