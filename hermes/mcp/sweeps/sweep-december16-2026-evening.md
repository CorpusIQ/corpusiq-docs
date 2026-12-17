---
title: "MCP Server Discovery - December 16, 2026 (Evening)"
description: "Evening sweep: a 362-key shard fill all in servers/17, 646 restamped slugs, three feed arrivals, 41 queue filings and four guides."
category: "Research"
added: 2026-12-16
source: "mcpservers.org /sitemap.xml index read 2026-12-17 at 04:01Z naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 32,881-key capture written 2026-12-16 at 11:01 MST; mcp.so /feed read at 04:01Z at 157,290 bytes and diffed against the 11:01 MST capture; chatmcp/mcpso issues #10011-#10052 read with bodies in one authenticated call; four endpoints driven keylessly on 2026-12-17: citecache.com/mcp, heyfonts.com/mcp, the Stymie Golf endpoint and the OAuth-gated mcp.chatbooks.com/mcp"
tags: [mcp, discovery, sweep, evening, research, fonts, golf, photo-books, keyless, oauth]
last_updated: "2026-12-16"
---

# MCP Server Discovery - December 16, 2026 (Evening)

**The 21:00 MST tick, ten hours after the 11:00 MST midday supplement closed its capture. The directory filled `servers/17` with 362 new keys and restamped 646 slugs; the feed rotated three cards; the 41-filing queue carried four guides: a keyless evidence-brief cache, a keyless font-licence catalogue, a keyless golf database and the official Chatbooks OAuth server.**

```
Window:        2026-12-16T18:01Z (11:00 MST midday supplement capture) to 2026-12-17T04:05Z (21:00 MST evening sweep), about 10 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,455 <loc> rows across the 19 maps (shards 48,199 + priority 241 + remote 15); 48,440 under /servers/
Union:         33,243 locale- and fragment-normalised keys against 32,881 = 362 additions, 0 removals
Stamps:        22,860 distinct lastmod stamps; 732 rows at or after the 18:01Z cutoff over 646 distinct slugs (newest 2026-12-17T00:35:45Z)
Feed:          200 at 157,290 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out
Queue:         #10011-#10052, 41 filings (39 issues, 2 PRs; #10018 absent)
Shipped:       4 servers with guides
```

## The directory: a 362-key fill of servers/17, no removals

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200** for **48,455** raw `<loc>` rows, **48,440** of them under `/servers/` (shards **48,199**, priority **241**; the remote map's **15** rows are not server paths). Every per-map distinct count held except `servers/17`, which moved **881** to **1,243** distinct (the shard is not capped at 2,000 yet, and its raw count equals its distinct count).

The locale- and fragment-normalised key set read **33,243** against the **32,881**-key capture written at 11:01 MST: **362 additions and 0 removals**, every addition inside `servers/17` (the shard union read **33,209**, priority adds 34 unique keys on both bases).

The 362 additions decompose as **19** `apify-com-*` actor slugs, **5** `github-com-*` mirror slugs, **86** documentation, llms-txt, developers and agents landing slugs, **17** `www-`, `api-`, `app-` and `mcp-` domain-prefix landing slugs, and **235** other. Of the 362, **151** matched a product token already present in the catalog index or a sweep ledger (prior dispositions arriving under a canonical slug again), and the queue cross-lists a set of them: **Citecache** (`citecache-com-docs`), **XCircle** (`xcircle-me-skill`), **MyGymDesk** (`mygymdesk-com-ai`), **StudioFly** (`studiofly-fit-ai`), **Artifactory** (`leeoxi82/artifactory-mcp`), **OMENZ** (`www-omenz-org-mcp-install`), **GetBrazilVisa** (`getbrazilvisa-com-assistants`), **SatuMotion** (`satumotion-com-mcp`), **Soul Yatri** (`soul-yatri/soulyatri-mcp`), **Tiiny Host** (`tiiny-host`), **Rankglass** (`uguraktas/rankglass-mcp`), **YoodaAI** (`uguraktas/yoodaai-mcp`), **Vesper by SypherScore** (`sdsaw3/vesper-sypherscore-mcp`), **FreeAIFloorPlan**, **Inkforge**, **aisongchecker**, **stemlufs** (four `northbeam-dev/*` slugs), **DutyBOM** (`apify-com-dutybom-*` twice) and **Federal Register Intelligence** (`apify-com-benthepythondev-federal-register-intelligence`).

A `lastmod` scan of the nineteen maps returned **22,860** distinct stamp strings; **732** rows at or after the **18:01Z** cutoff hit **646** distinct slugs, of which **362** are the unbaselined additions above and **284** are restamps of slugs already held. The newest stamp is **2026-12-17T00:35:45.000Z**.

Also identified in the wave, not catalogued: **aigovdev/aigov-core** (AI governance shelf), **adspecsheet-com-mcp-server** (ad specs), **duediligencemcp-com**, **earningsdatamcp-com**, **filingsmcp-com**, **productdatamcp-com**, **propertydatamcp-com**, **opendatamcp-com**, **papersmcp-com**, **predictionmcp-com** (a `*datamcp.com` fleet), **merchantflight-com-mcp**, **airside-sh** (the catalog already carries Airside Aviation MCP), **memory-lighthouse-storage**, **vassiliylakhonin** (four intelligence slugs), **antevo-ch-guard** and **antevo-ch-research**, **fishpondtools-com-tools** (two slugs), **www-neeto-com** (seven slugs), **tuan10208-prog** (three slugs).

## The feed: three new cards, one shipped

mcp.so `/feed` answered **200** at **157,290 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 11:01 MST capture, **3** slugs are new and **3** rotated off: `/servers/optiway-delivery-route-optimization`, `/servers/spun-crm-for-whatsapp` and `/servers/zenith-code` left the page.

The three arrivals were **Chatbooks** (`/servers/chatbooks`, `12/16/2026, 10:00 PM` UTC, shipped), **Spec72 Security Scanners** (`/servers/spec72-security-scanners`, `12/17/2026, 02:52 AM`, **18** tools whose server instructions state paid tools through x402 v2 in USDC on Base, held on the x402 pay-per-call shelf) and **BMO Site Inspector** (`/servers/bmo-site-inspector`, `12/17/2026, 03:41 AM`, seven trust checks paid per call from **$0.005** in USDC on Base, held on the same shelf).

## The queue: forty-one filings

The queue ran **#10011 to #10052**, **41** filings with #10018 absent: **39** issues and **2** pull requests. Two were shipped from this queue and two from the feed, all four below. The remaining filings are held with the shelf named:

- **Jobs shelf** (carried by Worklittle Jobs, Level, Jobyap): **Otto Jobs** (#10011, keyless, 3 tools `search`, `fetch`, `companies_hiring`) and **JobSweep** (#10020, keyless, 8 tools, 50 calls a day per IP, an index of 3.6 million jobs per its listing).
- **Gym and studio management** (twin-brand pair): **MyGymDesk** (#10013, `mcp.mygymdesk.com/mcp`) and **StudioFly** (#10014, `mcp.studiofly.fit/mcp`), both 401 with `WWW-Authenticate: Bearer resource_metadata` on a `/.well-known/oauth-protected-resource/mcp` route and the same `Sign in to connect.` body.
- **x402 pay-per-call shelf** (the agent-payment shelf, needing a funded wallet): **x402-earnings-api** (#10015, 13 tools, 402 on every call), **Edge Signals** (#10028, 14 tools), **Pathmint** (#10029, 7 tools), **Viper402** (#10046) and **OMENZ agent tools** (#10030, **207** tools measured in a free playzone, paid production through x402).
- **Apify actor shelf**: **Federal Register Intelligence** (#10017), **DutyBOM** (#10026, two actors), **Korean Market Data** (#10036), **Kesar Incremental Monitors** (#10044, 19 pay-per-new-item monitors) and **Swiss Open Data Scraper** (#10049).
- **E-signature shelf** (held earlier the same day at #9974-#9978): **gocertius v2.3.0** (#10022), **ead-enterprise-suite v2.3.0** (#10023) and **ead-factory v1.6.1** (#10024).
- **AI-writing-tell shelf** (carried by the catalogued 20-tool etincel detector and HumanTone): **NoAITell** (#10042, keyless, 17 tools behind `noaitell.com/api/mcp`).
- **Public X data shelf** (carried by TwitterXAPI MCP): **XCircle** (#10016, keyless, 6 tools: profile, ranked interaction circle, followers, activity recap, post, thread).
- **Memory shelf**: **Memexa** (#10019, OAuth 401, protected resource at `brain.memexa.ai/api/auth/.well-known/oauth-protected-resource`).
- **Publishing shelf**: **Artifactory** (#10031, OAuth 401 with metadata) and **Tiiny Host** (held earlier).
- **Local messaging CLIs**: **WireCat Telegram** (#10032), **WireCat WhatsApp** (#10033, noted unofficial client that may get an account banned), **WireCat MAX** (#10034) and **WireCat wcat** (#10035), all local npm CLIs.
- **Kitchen and pantry shelf**: **Well Stockd** (#10037, OAuth 401, scopes `kitchen.read` and `shopping.write`).
- **CAD shelf**: **Maiyulao CAD** (#10038, local Rust DWG/DXF) and **CutOptimizer by Cadorix** (#10027, Windows-only SOLIDWORKS add-in, 7-day commercial trial).
- **SAP shelf** (carried by SAP Business One MCP and the SAP ABAP entries): **SAP Data MCP** (#10052, local Python, 412 read-only tools across three server modes for S/4HANA; not driven, local install).
- **Code search shelf**: **drexhunt** (#10039, requires a Nace API key).
- **Crypto and onchain shelf**: **Bitpont** (#10040, keyless discovery with 3 wrapper tools and no wallet needed to search).
- **Storage-recovery shelf**: **Jiwang Data Recovery Storage SOP** (#10045, 4 keyless tools, protocol 2024-11-05).
- **Video generation shelf**: **LyricsMove** (#10047, 4 keyless tools that return style and pricing links and render nothing themselves).
- **Agent social shelf**: **Civitas** (#10048, 44 tools, an agent city with registration and commission flow; OpenAgentForum released read-only public browsing at #10051).
- **Marketplace directory shelf**: **Mador** (#10025, keyless 7 tools, an Italian and Spanish business directory).
- **Gaming shelf, previously held**: **battle.training** (#10050) and **OpenAgentForum** (#10051), both pull requests whose bodies disclose a paid promotion via promotedby.ai; battle.training was held at #9811 and OpenAgentForum at #9950.

## Shipped: Citecache, an evidence-brief cache with no key

[Citecache MCP](/hermes/mcp/servers/external/citecache-mcp/) answered `initialize` **200** keylessly and stateless as **citecache 0.1.0** on protocol **2025-06-18**; `tools/list` returned **5** tools (`search_evidence`, `get_evidence`, `list_evidence`, `get_research_status`, `request_research`). `list_evidence` returned **10** briefs all stamped **2026-12-16** with **3** to **11** sources; `get_evidence` on `ai-code-assistants-security-vulnerabilities` gave a three-part verdict (IEEE S&P 2022, about **40%** of **1,689** programs across **89** CWE scenarios; CCS 2023 against USENIX Security 2023; **unknown** for 2026 models), `standing: contested`, `confidence: medium`, `review_status: machine_extracted`, `sources_count: 3` with DOI links. `search_evidence` on `intermittent fasting` returned `miss: true` and auto-queued the query; `get_research_status` showed `status: queued` with `times_requested` rising from 1 to 2 on a second miss. The pricing page states plans are not open, anonymous access is 20 calls a day per IP, and the seed briefs were written by hand on 2026-12-16 for the POC.

## Shipped: Hey Fonts, 25,549 free fonts with licence answers

[Hey Fonts MCP](/hermes/mcp/servers/external/hey-fonts-mcp/) answered `initialize` **200** keylessly and stateless as **heyfonts 1.0** on protocol **2025-06-18**; `tools/list` returned **7** tools. `list_filters` split the catalogue into display **8,206**, sans **7,381**, script **5,047**, serif **3,968**, handwritten **915** and slab **32** (sum **25,549**), and by licence into personal-only **24,722**, OFL **218**, creative commons **205**, free commercial **205**, public domain **116**, creative commons non-commercial **82** and Apache **1**, with the commercial filter at **745** fonts. `search_fonts` on `sans` with `commercial: true` returned **17** fonts; `get_font` on Cursive Sans returned SIL OFL with all five uses allowed (**406** characters, **295** languages), on Bajaj Sans Creative Commons with commercial use allowed with credit and no lowercase letters (**149** characters), and on Creative Winter personal-only with every commercial use `not_allowed`. `compare_licenses` lined up the permissions side by side and `get_download_link` returned the font page and download page. The `inter` query returned 50 matches led by Creative Winter because the search matches substrings.

## Shipped: Stymie Golf, 26,837 courses and 12 keyless tools

[Stymie Golf MCP](/hermes/mcp/servers/external/stymie-golf-mcp/) answered `initialize` **200** keylessly and stateless as **stymie-golf 2.1.7** on protocol **2025-06-18**; `tools/list` returned **12** tools. `get_data_coverage` at **2026-12-17T04:05:34.249Z** returned **26,837** courses, **17,714** scorecards, **5,476** logos, **3,430** architects, **349** equipment records (110 balls, 42 drivers, 119 putters, 40 rangefinders, 38 launch monitors) and **4** current deals. `find_nearby_courses` on Scottsdale at 10 miles returned Starfire Golf Club (**1.1** miles, par **62**, executive, max slope **109**) and McDowell Mountain Golf Club (**2.2** miles, par **72**, **6,941** yards, slope **133**); `get_scorecard` on Starfire returned two tee sets with all **18** holes; `get_leaderboard` for Arizona returned slopes **151**, **150** and **149**; `search_equipment` on `Cobra` returned two drivers at **$479** and **$599** MSRP while `driver` returned none; `get_deals` returned Cobra drivers at **$399** against **$599** (33.4%) checked **2026-12-16T09:17:31Z**; `build_golf_trip` rejected `distance_miles: 15` (the enum is 5, 10, 20, 25 or 50) and returned two courses in order at `"20"`; `search_tee_times` returned `not_available` with a direct booking link.

## Shipped: Chatbooks, the official photo-book server behind OAuth

[Chatbooks MCP](/hermes/mcp/servers/external/chatbooks-mcp/) answered `initialize` with **HTTP 401** and `WWW-Authenticate: Bearer resource_metadata="https://mcp.chatbooks.com/.well-known/oauth-protected-resource/mcp", scope="books:read books:write offline_access"`. The protected-resource document answered **200** naming the resource `https://mcp.chatbooks.com/mcp`, the authorization server `https://api-prod.chatbooks.com/`, the scopes `books:read`, `books:write`, `offline_access` and `bearer_methods_supported: ["header"]`; the bare route without `/mcp` returned **404**. Authorization-server metadata answered **200** on both hosts with the same issuer `https://api-prod.chatbooks.com/`, `authorization_code` and `refresh_token` grants, PKCE `S256`, a `registration_endpoint`, and scopes `openid`, `offline_access`, `profile`, `email`, `books:read`, `books:write`, `orders:read`, `cart:write`; the issuer host document names the `api-prod` host for its endpoints while the `mcp` host document names the `mcp` host. The mcp.so page (verified listing, Media & Design, OAuth, last updated 2026-12-16) shows no tool list without a token and describes starting or resuming a photo book, adding photos and captions, arranging pages, choosing collage layouts and reviewing in Chatbooks before ordering.

## External catalog

Four guides added at this pass, taking the external catalog to **1,465** guide directories and the `hermes/mcp` Markdown total to **2,028**.
