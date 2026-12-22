---
title: "MCP Server Discovery - December 21, 2026 (Evening)"
description: "Evening sweep: a 415-key servers/18 wave, two feed cards, a 33-filing queue and three guides - DPX Inventory Sandbox, American Trades Index and DeedArc."
category: "Research"
added: 2026-12-21
source: "mcpservers.org /sitemap.xml index read 2026-12-22 at 04:01Z (21:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 34,843-line capture written 2026-12-21 at 18:01Z; mcp.so /feed read at 04:01Z at 143,493 bytes and diffed against the 18:01Z capture; chatmcp/mcpso issues #10422-#10454 read with bodies in one authenticated call; endpoints driven on 2026-12-21 and 2026-12-22: dpx-mcp.vercel.app/api/sandbox/mcp (eleven tools), deedarc.com/mcp/guest (two tools, review flow), plus the OAuth documents and vendor pages of american-tradesindex.com"
tags: [mcp, discovery, sweep, evening, inventory, ecommerce, supply-chain, construction, public-records, finance, uk, bridging-loans, wave]
last_updated: "2026-12-21"
---

# MCP Server Discovery - December 21, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:01 MST midday supplement capture. The directory moved: a 415-key wave filled `servers/18` from 843 to 1,257, two feed cards rotated in, and the queue ran 33 filings. Three guides came out of the window: a keyless inventory planning sandbox with eleven driven tools, a US construction project pipeline behind OAuth, and a UK bridging finance broker with a keyless guest quote flow and an OAuth deal workspace.**

```
Window:        2026-12-21T18:01Z (11:01 MST midday supplement capture) to 2026-12-22T04:01Z (21:01 MST evening read), about 10 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,675 shard <loc> rows plus priority 239 and remote 15
Union:         35,257 locale- and fragment-normalised keys against 34,842 = 416 additions, 1 removal
Stamps:        47,130 lastmod rows over 18 shards, 32,865 distinct stamps; 1,360 rows at or after the 18:01Z cutoff over 1,042 keys (415 new, 627 restamps); newest 2026-12-22T03:59:43Z
Feed:          200 at 143,493 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 2 in, 2 out
Queue:         #10422-#10454, 33 filings (all issues)
Shipped:       3 servers with guides
```

## The directory: a 415-key wave into servers/18

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,675** raw `<loc>` rows against **50,246** at the 18:01Z capture (+429); `priority-servers.xml` carried **239** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held except two: `servers/6` read **1,999** against 2,000, and `servers/18` rose from **843** to **1,257**. `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/7` to `servers/17` **2,000** each.

The baseline capture written at 18:01Z holds **34,843** lines (**34,842** unique keys after fragment normalisation); the fresh union with priority and remote keys included reads **35,257**: **416 additions and 1 removal**. The one removal is `tourcockpit-com`.

A `lastmod` scan over the eighteen server maps returned **47,130** rows and **32,865** distinct stamp strings. **1,360** rows at or after the **18:01Z** cutoff collapse to **1,042** distinct keys. Of those, **415** are new keys, every one in `servers/18` and every one stamped on **2026-12-22** (**412** inside the 00Z hour); the other **627** are baseline keys restamped. The newest stamp on any map is **2026-12-22T03:59:43Z**.

## Wave decomposition before triage

Of the **415** server slug additions, **160** are namespaced (`owner/repo`) and **255** are domain-form; **86** carry a documentation, connect, developers, agents or llms path token rather than a product slug. The largest groups:

- **`devart-ai-connectivity`, 20 slugs**: the namespaced form of the DevArt fleet whose 31 `www-devart-com-mcp-*` and `www-nuget-org-packages-devart-mcp-*` slugs were removed at the midday sweep; held as the one DevArt catalogue carried since November 23.
- **`bitefoundry`, 13 slugs**: Outlook, docx, Notion, SharePoint/OneDrive, OneNote, Google Docs, Linear, xlsx, pptx, preview, plus atlassian, obsidian and teams; the same fleet the queue filed as #10422-#10431. Held as one vendor fleet on the local office-connector shelf.
- **`apify-com-*`, 19 slugs**: the standing Apify-actor transport hold.
- **`www-*`, 28 slugs**: vendor site paths.
- **`mayleaf` 5** (`aiactkit`, `llmsready`, `mcpcheck`, `tokencut`, `suite-mayleaf-dev`), **`jasonatafricanow` 4**, **`akaasten` 3**, **`nolocome-glitch` 3**, plus singles. Two additions were driven to guides (American Trades Index and DeedArc below); the remainder were left on their class shelf.

## The feed: two in, two out

mcp.so `/feed` answered **200** at **143,493 bytes** (was 143,266), with **37** card links over **37** distinct slugs (**32** `/servers/` and **5** `/agents/`) and **30** stamps. Against the stored 18:01Z capture, **2** slugs are new and **2** rotated off (`/servers/vberai` and `/servers/graphon`).

- **`/servers/hi-doctor-mcp-b11874`** (`12/22/2026, 02:58 AM` UTC): Hi Doctor, a remote server at `https://mcp.hi-doctor.ai`; a keyless `initialize` there answered **HTTP 401** with `Bearer resource_metadata="https://mcp.hi-doctor.ai/.well-known/oauth-protected-resource/mcp"` and seven scopes (`hidoctor:profile`, `consultations`, `messages`, `questionnaires`, `checkout`, `progress`, `records:write`). Held on the consumer health shelf.
- **`/agents/fixture-ai-native-crm-agentic-gtm`** (`12/22/2026, 12:49 AM` UTC): Fixture, an agentic GTM suite and AI-native CRM for founder-led startups on the `/agents/` card route. Held on the saturated CRM and sales-engagement shelf.

## The queue: 33 filings, one shipped

The queue ran **#10422** to **#10454**, **33** filings, all issues, bodies read in one authenticated call of the GitHub API.

## Shipped: DPX Inventory Sandbox, eleven keyless inventory-planning tools

[DPX Inventory Sandbox MCP](/hermes/mcp/servers/external/dpx-inventory-sandbox-mcp/) answered a keyless `initialize` at `https://dpx-mcp.vercel.app/api/sandbox/mcp` with **HTTP 200** (text/event-stream) on protocol **2025-06-18** as `dpx-inventory-sandbox` **1.0.0**, no session header required. `tools/list` returned **11** tools and all eleven were driven (`tools/call`): `get_started`, `get_stock_levels`, `get_velocity_metrics`, `get_purchase_orders`, `get_supplier_performance_scorecard`, `get_exception_digest`, `run_abc_xyz_classification`, `calculate_safety_stock_drift`, `identify_dead_stock`, `predict_stockout_horizons` and `run_time_series_forecast`. Every payload carries `dataSource: "synthetic"` over a sample store with three warehouses.

Driven results: `get_exception_digest` ranked `DPX-SKU-015` at **$142,710.93 at risk, stockout in 13 days**, Northgate Fulfillment Partners at `HIGH_RISK_DRIFT` about 5.8 days late ($43,198.50) and `DPX-SKU-041` at **$14,593.50 trapped, 222 days of supply**; `calculate_safety_stock_drift` for `DPX-SKU-002` at 0.95 returned z 1.645, optimal safety stock **284**, reorder point **3,074** against an inventory position of **1,597**, drift **729**, status `REORDER_NOW`; `predict_stockout_horizons` put `DPX-SKU-002` at **24 days**, `HIGH` and `DPX-SKU-010` at **18 days**, `HIGH`; `get_supplier_performance_scorecard` ranked Great Lakes Manufacturing 45 promised against 51 actual (+10 safety-stock days) and Pacific Rim Components 30 against 38.2 (+11); `run_abc_xyz_classification` gave `DPX-SKU-002` revenue **308,773.08**, CV 0.166, class A/X; `run_time_series_forecast` returned a 30-day ARIMA curve with 80% and 95% intervals. The vendor path off the sandbox is a free audit at supliichain.io/audit, then a 30-day Diagnostic at $1,997 then $197/month. Filing #10437.

## Shipped: American Trades Index, US construction projects from public records

[American Trades Index MCP](/hermes/mcp/servers/external/american-trades-index-mcp/) answered a keyless `initialize` at `https://mcp.americantradesindex.com/mcp` with **HTTP 401** and `WWW-Authenticate: Bearer realm="American Trades Index", resource_metadata="https://mcp.americantradesindex.com/.well-known/oauth-protected-resource"`. The protected-resource document answered **200** on both routes (scopes `ati:read`, `ati:research`; authorization server on `api.americantradesindex.com`), and the authorization-server document answered **200** with authorize, token, register and revoke endpoints, S256, authorization code plus refresh token and `token_endpoint_auth_methods_supported: ["none"]`. The same metadata path on the resource host answered **404**.

The vendor pages document the surface: US construction projects from building permits, public bids, contract awards, DOT lettings, federal contracts and planning filings; who is building, stage with its date, value with its kind labelled (announced investment, permit valuation, contract value, never summed), the firms by role with contact where the record lists one, followed searches with a "what changed" feed, and licensed electrician, plumber and HVAC workforce data by county. Plans from **$49/mo** (Solo, 75 premium records a week) to **$399/mo** (Scale, 800 a week, up to 10 people). Registry `com.americantradesindex/american-trades-index` 1.1.1 published **2026-12-21T17:22:05Z**; repository `porter-stanley/american-trades-index-mcp` created 2026-12-21T17:21:13Z, 0 stars. Sitemap addition and registry record; no account created.

## Shipped: DeedArc, UK bridging loan quotes and Deal Chat

[DeedArc MCP](/hermes/mcp/servers/external/deedarc-mcp/) answered a keyless `initialize` at `https://mcp.deedarc.com/mcp/guest` with **HTTP 200** (text/event-stream) on protocol **2025-06-18** as `deedarc` **1.0.0**. The guest connection lists **2** tools and both were driven: `get_deedarc_contact` returned the verified phone **+44 7575 539853**, the contact URL `https://deedarc.com/contact/#property-enquiry`, `verified_on` 2026-12-19, `expires_on` 2027-03-19 and the registered office; `get_indicative_quote` ran the review flow from `needs_input` through a validation error (`companyFormation` must sit at the top level, not inside `deal`) to `status: "ready_for_review"` with a full answer review and a `review_id` expiring in 15 minutes. The price step with that `review_id` returned `status: "no_price"` and "Indicative pricing is paused. Try again later." on two attempts eight seconds apart.

The standard URL `https://mcp.deedarc.com/mcp` also answered initialize keylessly with the two public tools only; a keyless `list_deals` there returned `isError: true` with `404 not_found`. The vendor page documents **nine** tools (2 public, 7 account: `list_deals`, `list_deal_files`, `ask_deal`, `get_deal_chat`, `open_deal_source`, `prepare_support_message`, `get_support_receipt`), borrower-selected case permissions, lender desk scoping and a contract dated 2026-12-20. Well-known OAuth paths on the resource host answered **404**. Registry `io.github.akii-technologies/deedarc-mcp-server` 1.0.0 published **2026-12-21T10:58:53Z**. Sitemap addition; no account created and no message sent.

## Held from the queue, with the shelf named

- **BiteFoundry fleet #10422-#10431**: ten filings (Outlook, docx, Notion, SharePoint/OneDrive, OneNote, Google Docs, Linear, xlsx, pptx, preview), local Rust binaries, stdio and Streamable HTTP; held as one vendor fleet on the local office-connector shelf, matching the 13 BiteFoundry sitemap slugs.
- **Wavelet #10432**: self-hosted WhatsApp and Telegram (beta) archive connector; held on the messaging shelf.
- **VoixCall #10433**: hosted AI phone calls over OAuth 2.1; held on the voice-calling shelf.
- **Celmis #10434**: self-hosted cross-repo code intelligence; held on the developer-tools code-intelligence shelf.
- **Real Estate RapidAPI #10435**: Zillow, PadMapper, HotPads and Craigslist via RapidAPI; held on the real-estate data shelf.
- **Relocash #10436**: travel and relocation cashback offers; held on the travel shelf.
- **FundedOps MetaTrader #10438**: MT4/MT5 hosted server; held on the crypto and trading shelf (the etrink and fxapis precedent).
- **Fupi #10439**: short links and QR codes; held on the short-link and QR class carried by Flyn, Shareglow, Linkonda and Rus.sh.
- **mcp-safeguard #10440**: MCP security scanner; held on the MCP security shelf (CheckMCP, SkillSentry).
- **TODO-ish #10441**: tasks and reminders; held on the task-management shelf.
- **WordPress Speed Audit #10442**: PageSpeed, CrUX and plugin audit; held on the SEO and performance audit shelf.
- **TranscribeAVideo #10443**: Reels and TikTok breakdown with transcripts; held on the video-transcript shelf.
- **Ad Video Shot List #10444**: Meta Ad Library shot list; held on the marketing video shelf.
- **Kennismigrant Sponsor Jobs #10445**: Netherlands visa sponsor jobs; held on the jobs shelf (SponsorJobs UK precedent).
- **BaZi Brief #10446**: Chinese Four Pillars astrology; held on the astrology and metaphysics shelf.
- **Impractical Motion #10447**: AI video design canvas; held on the AI video generation shelf.
- **Update listing: Iris #10448**: an update request for the existing `mcp-server-iris-eval` listing, not a new server.
- **Skillhawk #10449**: local checks for coding agents and SKILL.md grading; held on the agent-security shelf.
- **Appcanto #10450**: App Store, Google Play, AdMob and GA4 revenue analytics; held on the app-store analytics shelf.
- **SynthCue #10451**: TTS, voiceover and captions; held on the TTS and media shelf.
- **Seventh Feed #10452**: a directory of AI marketing and SEO tools with prices, traffic and revenue; held on the tool-directory precedent (Fourth Feed #7243, Agent Demand Registry).
- **real200 #10453**: web page and sitemap verification beyond HTTP 200; held on the site-audit shelf.
- **Pryzm Memory #10454**: shared assistant memory behind OAuth; held on the saturated memory shelf.

## Verification

- `/sitemap.xml` names 22 maps, 20 server-bearing, all 200; 18 shards 50,675 raw `<loc>` rows, priority 239, remote 15; per-map distinct held except servers/6 2,000 to 1,999 and servers/18 843 to 1,257; union 35,257 against 34,842 normalised keys = 416 additions, 1 removal (`tourcockpit-com`).
- `lastmod`: 47,130 rows, 32,865 distinct stamps, 1,360 rows at or after the 18:01Z cutoff over 1,042 keys (415 new in servers/18, 627 baseline restamps); newest 2026-12-22T03:59:43Z.
- mcp.so `/feed` 200 at 143,493 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 2 in (hi-doctor-mcp-b11874, agents/fixture-ai-native-crm-agentic-gtm), 2 out (vberai, graphon).
- chatmcp/mcpso issues #10422-#10454 read with bodies in one authenticated call; 33 filings.
- Three endpoints driven on 2026-12-21 and 2026-12-22: `dpx-mcp.vercel.app/api/sandbox/mcp` (keyless 200, 11 tools listed and all 11 called), `mcp.deedarc.com/mcp/guest` (keyless 200, 2 tools, review flow to `ready_for_review`, price step `no_price`: indicative pricing paused), and `mcp.americantradesindex.com/mcp` (401 with resource_metadata, PRM 200 on both routes, AS document 200, metadata path 404 on the resource host).
- The 13 BiteFoundry sitemap slugs and 10 BiteFoundry queue filings are one fleet; the DevArt namespaced 20 match the 31 DevArt slugs removed at the midday sweep.
- No account was created, no OAuth token was held and no message was sent.

## External catalog

Three guides added at this pass, taking the external catalog to **1,528** guide directories and the `hermes/mcp` Markdown total to **2,108**.
