---
title: "MCP Server Discovery - December 17, 2026 (Evening)"
description: "Evening sweep: a flat directory and a four-card feed rotation carried five guides from a 34-filing queue."
category: "Research"
added: 2026-12-17
source: "mcpservers.org /sitemap.xml index read 2026-12-18 at 04:01Z (21:01 MST Dec 17) naming twenty-one maps; its seventeen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,268-key capture written 2026-12-17 at 17:01Z; mcp.so /feed read at 04:01Z at 157,508 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10106-#10139 read with bodies in one authenticated call; five endpoints driven on 2026-12-17: marketsentry.vanwestpartners.com/api/v1/mcp, www.exchangeratehistory.com/mcp, tax.acquill.com/mcp, mcp.parosmediahub.com/mcp and www.getvoicebid.com/api/mcp"
tags: [mcp, discovery, sweep, evening, research, self-storage, exchange-rates, tax, payroll, contractors]
last_updated: "2026-12-17"
---

# MCP Server Discovery - December 17, 2026 (Evening)

**The 21:01 MST tick, about eleven hours after the 17:01Z midday capture. The directory's key set was flat; the feed rotated four cards; and the queue ran 34 filings, which carried all five guides: self-storage market data, dated official exchange rates, Canadian tax research, Korean payroll calculators and contractor job estimates.**

```
Window:        2026-12-17T17:01Z (midday capture) to 2026-12-18T04:07Z (21:07 MST evening read), about 11 hours
Documents:     21 maps named, 19 server-bearing all 200 (17 shards, priority, remote)
Raw:           48,960 <loc> rows across the 19 maps (shards 48,701 + priority 244 + remote 15; 48,945 under /servers/)
Union:         33,268 locale- and fragment-normalised keys against 33,268 = 0 additions, 0 removals
Stamps:        22,887 distinct lastmod stamps; 471 rows at or after the 17:01Z cutoff over 320 held slugs (newest 2026-12-18T01:42:59Z)
Feed:          200 at 157,508 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 4 in, 4 out
Queue:         #10106-#10139, 34 filings (34 issues, 0 PRs)
Shipped:       5 servers with guides
```

## The directory: flat, every per-map distinct count held

`/sitemap.xml` names **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The seventeen shards returned **48,701** raw `<loc>` rows over the same **33,234** distinct keys as the midday capture, and every per-map distinct count held: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/16` **2,000** each, and `servers/17` **1,268**. The raw per-shard row counts all moved (locale forms reshuffling, plus **+74** rows on the total) without changing membership. `priority-servers.xml` carried **244** raw entries over **34** distinct keys (raw down 5, keys unchanged) and `remote-mcp-servers.xml` **15** rows.

The locale- and fragment-normalised union read **33,268** against **33,268**: **0 additions and 0 removals**.

A `lastmod` scan over the seventeen shards returned **22,887** distinct stamp strings and **471** rows at or after the **17:01Z** cutoff over **320** distinct slugs, every one already held (restamps), with **0** of those slugs absent from the baseline; newest **2026-12-18T01:42:59Z**.

## The feed: four arrivals, all held

mcp.so `/feed` answered **200** at **157,508 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps (seven cards unstamped). Against the stored 17:01Z capture, **4** slugs are new and **4** rotated off: `/servers/goextrovert-linkedin-mcp-9c83cc`, `/servers/google-search-console-ga4-google-ads-mcp-by-ryze-ai-27cc12`, `/servers/screenrig` and `/servers/tandem-polymarket-copy-trading` left the page.

All four arrivals sit above the **17:01Z** cutoff and all four are held:

- **/servers/usa-carpet-couch-cleaning** (`12/18/2026, 01:32 AM` UTC): USA Carpet & Couch Cleaning, a Bay Area carpet and upholstery cleaning service with published pricing and preliminary estimates; `https://usa-carpet-cleaning-mcp.pages.dev/mcp` answered keyless `initialize` **200** as `usa-carpet-cleaning-assistant` with **4** tools (`list_cleaning_services`, `check_cleaning_service_area`, `estimate_cleaning`, `answer_cleaning_question`) - local home-services lead-gen shelf (Kirah Local Services precedent).
- **/servers/minware** (`12/17/2026, 08:12 PM`): minware, engineering analytics for coding tools. The card's setup instruction adds the endpoint `https://github.com/minwareco/agent-plugins` (a repository, not a hosted MCP URL) - developer productivity shelf, held on that listing shape.
- **/servers/phoneburner** (`12/17/2026, 07:54 PM`): PhoneBurner outbound sales dialing; `https://app.phoneburner.com/mcp` answered **401** with `{"error":"unauthorized","error_description":"Sign in to connect."}` and no `WWW-Authenticate` header - sales telephony shelf.
- **/servers/xuanseal-bazi-mcp** (`12/17/2026, 06:19 PM`): XuanSeal BaZi, a local stdio MIT server with **3** tools for Chinese solar-term calendar, lunar conversion and Four Pillars - culture and calendar shelf.

## The queue: 34 filings, five shipped

The queue ran **#10106 to #10139**, **34** filings, all issues, no gap in the numbering. Five servers were driven to guides from the queue: **VoiceBid** (#10107), **MarketSentry by VanWest** (#10117), **ExchangeRateHistory** (#10133), **Acquill Canadian Tax** (#10136) and **PAROS Work Calculator** (#10129). The remaining 29 filings were held with the shelf named:

- **Apify actor shelf** (two filings from the same publisher, `benthepythondev00`): **Paleobiology Database Scraper** (#10106) and **ClearCaption Google Hotels Scraper** (#10109), both at `mcp.apify.com/?tools=...` with a Bearer Apify token.
- **Consumer VPN comparison shelf**: **VPN Scouting** (#10108, `https://vpnscouting.com/mcp`, keyless `initialize` **200**, **6** tools).
- **AI announcements shelf** (AI News Today and AI release-radar precedents, held at the December 17 midday): **Forck** (#10110, `https://forck.live/mcp`, keyless **200**, **18** tools).
- **Ecommerce PPC analytics shelf** (OAuth): **AiHello** (#10111, `https://www.aihello.com/mcp` answered **401** with `resource_metadata="https://www.aihello.com/.well-known/oauth-protected-resource/mcp"`).
- **Travel eSIM shelf**: **Chao Roaming** (#10112, `https://chaoroaming.com/mcp`, keyless **200**, **8** tools).
- **Hosting, API and payment shelf** (one five-server fleet): **VibeTool** (#10113, `org.vibetool.*`, five remote servers with OAuth 2.1 + PKCE).
- **Competitor price monitoring shelf**: **PriceSentry** (#10114, `https://pricesentry.listingrail.com/mcp/rpc` answered **401** `{"error":{"code":"unauthorized","message":"Authentication required"}}` with no `WWW-Authenticate`).
- **Agent alignment and benchmarking shelf**: **Clarity** (#10115, `https://align.heyclarity.dev/mcp` answered **401** with `resource_metadata`, scope `align:read align:write`).
- **Consumer novelty shelf**: **sudo.date** (#10116, answered **401** naming OAuth or `start_onboarding` for an API key).
- **Food and nutrition data shelf**: **MyFoodData Nutrition** (#10118, `https://api.myfooddata.com/mcp` answered keyless `initialize` and `tools/list` **200** with **3** tools, but every `tools/call` answered "An API key is required to call this tool" - a free key is 100 calls a month).
- **Services marketplace shelf**: **Zinn Hub** (#10119, `https://zinnhub.com/mcp`, keyless **200**, **32** tools).
- **Hosting management shelf** (same publisher, three filings): **Zinn Digital** (#10120, **401** `resource_metadata`), **PBN.LTD** (#10121, **401** `realm="PBN.LTD"`) and the hosting tools inside Zinn Hub.
- **Social media management shelf**: **ViceVox** (#10122, `https://mcp.vicevox.com/mcp`, keyless **200**, **115** tools).
- **Developer bridge shelf (Windows stdio)**: **claude-codex-mcp** (#10123, local Node stdio, Apache-2.0).
- **Memory shelf** (saturated): **Hindsight Go port** (#10124, self-hosted Go port needing Postgres with pgvector).
- **Website accessibility audit shelf**: **Easykerb** (#10125, `https://easykerb.com/api/mcp`, keyless **200**, **2** tools: `check_website`, `get_report`).
- **Crypto sanctions shelf** (held at the December 15 evening): **XRPLHub** (#10126, `https://www.xrplhub.io/api/mcp`, keyless **200**, **28** tools).
- **Source-code licensing commerce shelf**: **Vlaander engine catalogue** (#10127, `https://api.vlaander.com/mcp/catalog?src=mcpso`, keyless **200**, **6** tools).
- **Gaming shelf**: **ExileMCP** (#10128, Path of Exile 2, local npm, 63 tools).
- **Korean text utility shelf** (sibling of the shipped PAROS Work Calculator): **PAROS TextFit** (#10130, `https://mcp.parosmediahub.com/textfit/mcp`, keyless **200**, **5** tools).
- **Media and video generation shelf**: **VideoPromptMaker** (#10131, `https://videopromptmaker.com/api/mcp`, keyless **200**, **21** tools).
- **x402 paid-agent shelf**: **Synthex Forge** (#10132, `https://x402.synthexforge.com/mcp`, keyless **200**, **17** tools).
- **Windows OS automation shelf**: **Gemini PC MCP** (#10134, local Go binary, 30 tools).
- **Consumer meme video shelf**: **PugSoda** (#10135, `https://pugsoda.com/mcp`, keyless **200**, **3** tools).
- **Anti-detect browser shelf**: **TabGecko** (#10137, local Windows/macOS browser, 391 tools).
- **CRM and WhatsApp shelf**: **niiko** (#10138, `https://niiko.org/api/mcp` answered **401** with a `www-authenticate` pointer).
- **Design illustrations shelf**: **PencilTale** (#10139, local Node stdio, 4 tools).

## Shipped: MarketSentry, self-storage pricing and comp benchmarks

[MarketSentry MCP](/hermes/mcp/servers/external/marketsentry-mcp/) answered a keyless `initialize` at `https://marketsentry.vanwestpartners.com/api/v1/mcp` with **HTTP 200** on protocol **2025-03-26** as `MarketSentry by VanWest` **1.0.0**, and `tools/list` returned **24** tools (the registry description says 29). Driven: `get_market_overview` reported **782,050,845** historical unit observations, **96,503,151** price change events, **40,749** physical facilities, **128,052** listings, **11,872** operator brands and **935** CBSAs, history **2016-01-16** to **2026-12-17**; `list_states` returned **51** rows (Texas **4,472** facilities, average online **$122.14**, spread **-20.87%**, year-over-year **-11.52%**; California **3,043**, **$197.92**); `list_cbsas` for Denver returned code **19740**, **340** facilities, average online **$140.24**, spread **-24.5%**, implied occupancy **93.5%**; `calculate_all_in_rate` at a $99 web rate, $129 street rate, $25 admin fee and $12 protection plan returned effective monthly **$119.33** over 3 months, **$115.17** over 6 and **$113.08** over 12; `audit_fake_anchors` for Colorado found **153** flagged facilities at a **9.48%** national prevalence; `get_scarcity_occupancy_index` put Montrose at **71.2** with **94.6%** implied occupancy; `get_recent_price_changes` showed a Public Storage 10x20 in Thornton at **$74 to $138** (**+86.49%**); `get_supply_pipeline` returned **394** Colorado projects against **14,125** national. Anonymous calls clamp at 25 rows; optional `X-API-Key` allows 100. Registry `com.vanwestpartners/marketsentry` 1.0.0.

## Shipped: ExchangeRateHistory, dated official reference rates since 1971

[ExchangeRateHistory MCP](/hermes/mcp/servers/external/exchangeratehistory-mcp/) answered a keyless `initialize` at `https://www.exchangeratehistory.com/mcp` with **HTTP 200** on protocol **2025-03-26** as `exchangeratehistory` **1.0.0**, and `tools/list` returned **9** tools, **7** free and **2** metered. Driven: `get_latest_exchange_rates` for USD returned EUR **0.93362**, GBP **0.78282**, JPY **161.19** and CAD **1.4438** as of **2026-12-17** with `frankfurter_ecb` provenance; `get_exchange_rate_by_date` USD to EUR on 2026-12-15 returned **0.93171** with `carriedBack: false`; `convert_historical_currency` for 1,000 USD on 2024-01-15 returned **913.66** EUR; `get_ecb_reference_table` for 2026-12-15 returned EUR-based rates; `get_pair_all_time_extremes` for USD to EUR gave a high of **1.2118** (2000-10-26) and a low of **0.62539** (2008-07-15); `get_us_dollar_index` returned the broad index at **125.1602** on 2026-12-11; `get_legacy_euro_rate` for 100 DEM on 1998-12-31 returned **59.887** USD on a monthly average date of 1998-12-01. `get_pair_history_series` and `batch_fx_rates_by_dates` returned **HTTP 402** x402 v1 challenges at **0.02** and **0.05 USDC** on Base. Registry `com.exchangeratehistory/exchangeratehistory` 1.0.0.

## Shipped: Acquill Canadian Tax, CRA guidance, law and dated rates

[Acquill Canadian Tax MCP](/hermes/mcp/servers/external/acquill-canadian-tax-mcp/) answered a keyless `initialize` at `https://tax.acquill.com/mcp` with **HTTP 200** on protocol **2025-06-18** as `Acquill Canadian Tax` **0.4.0**, and `tools/list` returned **7** tools. Driven: `check_coverage` reported **441** CRA documents (retrieved 2026-12-18T03:44Z to 03:53Z), Income Tax Act **763** sections, Excise Tax Act **691**, Income Tax Regulations **507**, and case datasets including the Federal Court's **36,297** documents; `search_tax` for "home office expenses" on CRA returned Employment Expenses 2025 (T4044) passage **519**; `get_cra_passages` returned passages **518-521**; `get_legislation_section` for Income Tax Act section **18** returned the wording from the Justice Canada XML (`in_force_from` 2026-03-26); `tax_rates` for corporate Ontario 2025-01-01 to 2026-12-31 returned federal **9%** small-business and **15%** general, Ontario small business prorated **2.948%** (**3.2%** to 2026-06-30, **2.2%** from 2026-07-01) and general **11.5%**; the 2026 payroll call returned CPP YMPE **74,600**, a **5.95%** rate and a **$4,230.45** maximum, EI at **68,900** and **1.63%** employee. Registry `com.acquill.tax/canadian-tax` is `isLatest` at 0.3.0 against `serverInfo` 0.4.0.

## Shipped: PAROS Work Calculator, Korean payroll and severance

[PAROS Work Calculator MCP](/hermes/mcp/servers/external/paros-workcalc-mcp/) answered a keyless `initialize` at `https://mcp.parosmediahub.com/mcp` with **HTTP 200** on protocol **2025-06-18** as `paros-workcalc` **1.0.0**, and `tools/list` returned **5** tools. Driven: `calc_vat_withholding` on a 1,000,000 KRW supply returned VAT **100,000**, total **1,100,000**, withholding **33,000** and payout **1,067,000**; `calc_net_salary` on a 50,000,000 KRW salary returned monthly gross **4,166,666**, total deductions **641,680** and net **3,524,986**; `calc_severance` for 2023-01-01 to 2026-12-31 on 9,000,000 KRW over 3 months returned **1,461** days and **11,747,170** KRW pre-tax; `calc_unemployment` at age 35 with 3 insured years returned **66,048** KRW a day for **180** days (**11,888,640** total); `calc_freelance_rate` at a 4,000,000 KRW monthly target over 120 hours returned **39,312** KRW an hour. Registry `dev.pages.paros-workcalc-mcp/paros-workcalc` 1.0.1 `isLatest`.

## Shipped: VoiceBid, contractor job estimates from your own rates

[VoiceBid MCP](/hermes/mcp/servers/external/voicebid-mcp/) answered a keyless `initialize` at `https://www.getvoicebid.com/api/mcp` with **HTTP 200** on protocol **2025-06-18** as `VoiceBid` **1.0.0**, and `tools/list` returned **3** tools. Driven: `estimate_lawn_mowing` for 6,000 sq ft of open, overgrown grass returned a first cut at **$105**, weekly at **$60** and every-two-weeks at **$70** at a $75/hour labor rate; `estimate_interior_painting` for a 12x14 room with 8-foot walls returned **365** sq ft, **3** gallons, **$472.50** labor, **$35** supplies and **$651.50** total; `estimate_pressure_washing` for 800 sq ft of concrete and a 2,000 sq ft two-story vinyl house returned **$176** and **$460**, total **$636** and an effective hourly rate of **$307**. Each response echoes the rates used and says "Confirm rates before quoting." Registry `io.github.gkwaiting/voicebid` 1.0.0.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both slugs present in the 04:01Z canonical capture (`/servers/corpusiq-io`, `/servers/corpusiq/corpusiq-docs`); **mcp.so** `/servers/corpusiq-docs` **200** at **860,453 bytes** titled with **121 tools**, `/servers/corpusiq` **404** (issue #3537 open); **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at **192,073 bytes**; **smithery.ai** registry query failed to resolve (DNS error at this pass, recorded as unreachable); Official MCP Registry `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`; **Anthropic** unchanged (not listed).

## External catalog

Five guides added at this pass, taking the external catalog to **1,479** guide directories and the `hermes/mcp` Markdown total to **2,045**.
