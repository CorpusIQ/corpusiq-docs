---
title: "MCP Server Discovery - December 31, 2026 (Night)"
description: "Night sweep: 24 maps, two additions and three removals, one feed card and 24 queue filings; two guides shipped (GTLA Signals, IC50 Calculator)."
category: "Research"
added: 2026-12-31
source: "mcpservers.org /sitemap.xml index read 2026-12-31 at 10:01Z (03:00 MST) naming 24 maps; all 24 maps read the same minute and compared against the capture written 2026-12-31 at 04:00Z; mcp.so /feed read at the same hour at 130,428 bytes and compared card-for-card against the 04:00Z capture; chatmcp/mcpso issues #11088-#11111 read with bodies in one authenticated call; POST https://gtla.live/api/v1/commercial/mcp initialized and all 14 tools driven keylessly 2026-12-31 10:01Z to 10:04Z; POST https://ic50.jarbaslabs.dev/mcp initialized and driven keylessly the same hour; POST https://license-as-of.jarbaslabs.dev/mcp, https://www.vsnews.ai/mcp, https://contentmation.com/api/agents/mcp and https://www.aconfig.cn/mcp initialized and partly driven the same hour; https://api.trygrip.io/mcp read the same hour (401 with protected-resource pointer); mcp.so /servers/grip read the same hour; gtla.live/signals, gtla.live/quietsky, ic50.jarbaslabs.dev, the official registry and GitHub metadata for both shipped servers read the same hour; mcpservers.org /servers/corpusiq-io, mcp.so /servers/corpusiq-docs, glama.ai connector and anthropic_directory_watch re-measured the same hour"
tags: [mcp, discovery, sweep, night, airspace, aviation, wildfire, quietness, science, dose-response, ic50, directory]
last_updated: "2026-12-31"
---

# MCP Server Discovery - December 31, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:00 MST evening capture. The directory moved by 2 additions and 3 removals across 39,988 keys, the feed swapped one card, the queue ran 24 filings, and two guides shipped: GTLA Airspace Signals (California airspace activity and QuietSky acoustics, 14 tools) and IC50 Calculator (4PL dose-response fitting and ELISA back-calculation).**

```
Window:        2026-12-31T04:00Z (21:00 MST evening capture) to 2026-12-31T10:01Z (03:00 MST night read), about six hours
Documents:     24 maps named, 22 server-bearing all 200
Raw:           20 shards 56,184 raw <loc> rows against 56,319 (-135); priority 258 against 243; remote 15 on both
Union:         39,989 to 39,988 = 2 additions, 3 removals
Stamps:        52,600 lastmod rows, 37,633 distinct stamps; 402 rows at or after the 04:00Z cutoff over 213 keys (newest 2026-12-31T09:19:32.000Z)
Feed:          200 at 130,428 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 1 in, 1 out
Queue:         #11088-#11111, 24 filings
Shipped:       2 servers with guides
```

## The directory: 2 additions, 3 removals across 39,988 keys

`/sitemap.xml` names **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **22** server-bearing maps answered **200**. The index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` are unchanged from the 04:00Z capture naming the same 24 maps; the twenty shards reflowed (locale forms) and `priority-servers.xml` moved.

The twenty shards hold **56,184** raw `<loc>` rows against **56,319** (-135), `priority-servers.xml` **258** rows over **34** keys against **243**, `remote-mcp-servers.xml` **15** rows over **15** keys. Every per-map distinct count held except `servers/20`, which moved **1,996** to **1,995** (`servers/1` 1,986, `/2` 1,990, `/3` 1,994, `/4` 1,999, `/5` 1,996, `/6` 1,999, `/7` to `/19` 2,000 each). The locale- and fragment-normalised union reads **39,989 to 39,988**: **2 additions and 3 removals**.

- **Additions.** `ato-tax-invoice-checker-mcp` (stamped **05:29:07Z**) and `gtla-airspace-signals-and-quietsky-mcp` (stamped **05:29:11Z**), both in `servers/20`. The first is the `-mcp` slug form of the `ato-tax-invoice-checker` feed card the evening pass **held** on the e-invoicing shelf (PolicyWorks, `au.com.policyworks/ato-tax-invoice-checker` 1.1.0): a slug acquisition of a held product, not a new one, and it stays held. The second is the new product shipped below.
- **Removals.** `bifrost-mcp/rippling-mcp` (last in `servers/4`), `finpin-himion-com-ai` and `finpin-himion-com-dodari-mcp` (both last in `servers/20`). None of the three has ever been catalogued or named in any sweep ledger. `servers/4` held at 1,999 distinct because `ploi-cloud-mcp` entered that shard (it was already in the union from `servers/5`), offsetting the removal there.

A `lastmod` scan over the server maps returns **52,600** rows and **37,633** distinct stamps, **402** rows at or after the **04:00Z** cutoff over **213** distinct keys: the 2 additions plus **211** restamps of existing slugs. Newest stamp **2026-12-31T09:19:32.000Z**.

## The feed: one in, one out

mcp.so `/feed` answered **200** at **130,428 bytes** against **129,291** in the 04:00Z capture. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`) and **30** paired slug-and-stamp tuples.

- **In:** `/servers/grip` (12/31/2026, 09:20 AM UTC) - **Grip**, "agent-native relationship and outbound platform for B2B teams: shared team memory, buying signals, warm paths, and human-approved outreach over Streamable HTTP and OAuth 2.1", endpoint `https://api.trygrip.io/mcp`, 4 tools (`grip_reference`, `grip_read`, `grip_write`, `grip_feedback`). The endpoint answered `initialize` **401** with `WWW-Authenticate: Bearer error="invalid_token" ... resource_metadata="https://api.trygrip.io/.well-known/oauth-protected-resource"`. **Held on the outbound and sales shelf** carried by Apollo.io, Explorium Vibe Prospecting, SalesTouch and PumpGTM.
- **Out:** `/servers/rt-probe-server`.

## The queue: 24 filings, one shipped

The queue ran **#11088** to **#11111**, **24** filings. The evening pass owned up to #11087.

- **#11092 IC50 Calculator** (`ojarbas`, 2026-12-31T04:40Z) - shipped, see below.

**Held, with the shelf named.**

- **#11088 License As-Of** (`ojarbas`) - keyless `initialize` 200 as `license-as-of` 0.3.1 on 2025-06-18, 1 tool `license_as_of`. Driven: hashicorp/terraform@v1.6.0 returns BUSL-1.1 (change date 2027-10-04, then MPL-2.0) with the LICENSE quote; a date with no release refuses with a hint to pass a tag. Developer-tooling and licence shelf (license-guard-mcp, license-verify-mcp, sunlicense-mcp).
- **#11089 IdeaAize** (`ideaaize`) - AI model, video, image and voice aggregator with 17 tools and a credit wallet, 50 free credits, bearer key on calls. AI aggregator shelf, saturated.
- **#11090 VsNews** (`VSNEWS`) - keyless `initialize` 200 with 4 tools (`list_news`, `get_news`, `search_news`, `list_posts`); driven: `list_news` category ai returned 5 items of 120 (24 pages), `search_news` OpenAI returned 5 hits. News shelf carried by APITube News, Financial News, Webz.io and Newsmind.
- **#11091 Arbeitnow EU Jobs Scraper** (`benthepythondev00`) - Apify actor over Arbeitnow jobs, 5 tools with run helpers. Apify actor hold class; jobs shelf.
- **#11093 Naukri Jobs Scraper** (`benthepythondev00`) - Apify actor over Naukri job postings. Apify actor hold class.
- **#11094 Content Snare** (`jamesrose86`) - official local stdio server (`npx github:contentsnare/mcp`), 35 tools, needs a Content Snare personal access token. Accounting shelf (client document collection for accounting firms).
- **#11095 MatchMeStudio** (`tony-amt`) - hosted video generation and dubbing, 27 tools, bearer token, credits. AI video generation shelf, saturated.
- **#11096 Newsletter Scraper: Substack** (`benthepythondev00`) - Apify actor. Apify actor hold class; newsletter shelf.
- **#11097 MaxHub API MCP** (`XieWxx`) - keyless `initialize` 200 as `maxhub-mcp` 1.0.0 with 5 tools (`echo`, `maxhub_list_endpoints`, `maxhub_call_api`, `maxhub_get_balance`, `maxhub_get_usage`), 650+ social data endpoints, pay per call. **Repeat filing**: MaxHub was held as #10548 on the Chinese social data shelf.
- **#11098 Focus Trail for SkyDive** (`yozeg`) - macOS menu bar focus tracker, local stdio over a bundled PostgreSQL, 20 tools. Desktop-utility shelf (Plugsight, SlateVM class).
- **#11099 ContentMation** (`pablodiazt`) - keyless `initialize` 200 as `contentmation` 2.0.0 with 7 tools; driven: `check_post` counted a post at 46 of 280 on X and 46 of 3,000 on LinkedIn, `dates_2027` returned 3 US dates for January, `score_website` scored corpusiq.io 87 of 100. Social content writing shelf carried by ContentStudio, LinkedIn Ghostwriter and SocialRobot.
- **#11100 Shubham Nigam AI Tech Notes** (`richexplorer`) - four-tool notes bridge over one blog, keyless. Notes shelf (Ferry precedent); personal-blog notes.
- **#11101 Causivo Brain** (`waynefu001`) - cross-agent persistent memory, 7 tools, hosted endpoint plus MIT CLI. Agent memory shelf, saturated.
- **#11102 WareRushAI** (`gastom1987-prog`) - EU couriers and AWB automation. **Repeat filing**: held as #11065 on the e-commerce operations and inventory shelf (401 `invalid_token`, registry `com.warerushai/warerushai` 0.3.0).
- **#11103 BrandMate Grow** (`jilla-mds`) - OAuth 2.1 (PKCE S256, dynamic registration) at `https://my.brandmate.ai/mcp`, shop analytics for Indian shop owners, 11 tools including one write. Geo-niche retail analytics shelf.
- **#11104 Trustpilot Intelligence** (`benthepythondev00`) - Apify actor over Trustpilot reviews. Apify actor hold class; reviews shelf.
- **#11105 Rich Explorer AI Marketing Notes** (`richexplorer`) - the same four-tool notes bridge over richexplorer.com, keyless. Notes shelf, same pattern as #11100.
- **#11106 CoinGecko Crypto Intelligence** (`benthepythondev00`) - Apify actor over CoinGecko, 6 modes, 103 of 103 public runs succeeded. Apify actor hold class; crypto market-data shelf.
- **#11107 Smart Email Finder & Verifier** (`benthepythondev00`) - Apify actor, SMTP RCPT validation falls back to MX at confidence 45 because Apify blocks port 25. Apify actor hold class; email-verification shelf.
- **#11108 Open Food Facts Product Intelligence** (`benthepythondev00`) - Apify actor over the public Open Food Facts API. Apify actor hold class; food-data shelf.
- **#11109 AskingFate** (`Armulee`) - OAuth 2.1 remote at `https://mcp.askingfate.com/mcp`, astrology and tarot, registry `com.askingfate/askingfate`. Astrology shelf.
- **#11110 Product Hunt Scraper** (`benthepythondev00`) - Apify actor over the Product Hunt Atom feed. Apify actor hold class.
- **#11111 API Change Radar** (`pythonzm`) - npm `@poorops/api-change-radar-mcp`, zero-dependency stdio, 60+ third-party APIs, oasdiff OpenAPI diffs. API change monitoring shelf (Versionly precedent); developer tooling.

## Shipped: GTLA Airspace Signals MCP, California airspace and QuietSky acoustics

[GTLA Airspace Signals MCP](/hermes/mcp/servers/external/gtla-airspace-signals-mcp/) answered `initialize` **200** with **no Authorization header at all** on `https://gtla.live/api/v1/commercial/mcp`, with no session id and no `WWW-Authenticate`, as **gtla-airspace-intel** version **2026-12-12** on protocol **2025-03-26**; the response carried `x-gtla-auth-mode: unauthenticated_sandbox` and `x-gtla-feed-mode: evaluation_sandbox`. `tools/list` returned **14** tools, every one `readOnlyHint: true`: `get_socal_active_events`, `check_location_airspace_risk`, `get_active_pursuit_corridors`, `get_area_baseline`, `get_fixed_wing_activity`, `get_utility_powerline_patrols`, `get_wildfire_response_latency`, `prepare_pilot_request`, `assess_wildfire_portfolio_exposure`, `get_statewide_fire_resource_saturation`, `get_property_airspace_quietness_score`, `compare_block_quietness`, `get_shoot_acoustic_window` and `score_portfolio_batch`.

**Measured.** All **14** tools answered 200 with `isError: false`. `get_socal_active_events` returned **8** events (first: an I-405 South freeway pursuit with LAPD N225LA, CHP N984HP and Sky5 N925TV, severity 4, `evidenceTier: corroborated`). `check_location_airspace_risk` at Beverly Hills (34.0736, -118.4004, 10 km) returned `verdictLevel: "unusual"` and named a 120 nm Southern California ADS-B circle. `get_statewide_fire_resource_saturation`: 3 water helitankers, 1 air-attack command aircraft, 4 airborne assets, 1 active incident, `drawdownLevel: "elevated"`. `assess_wildfire_portfolio_exposure` on two coordinates: closest base 18.6 km, furthest 35.46 km, 21 California bases evaluated. `get_active_pursuit_corridors`: one I-405 South corridor at 75 mph, heading 177, `providerMode: "gtla_vector"` with `googleRoutesBytesUsed: 0`. `get_fixed_wing_activity`: CHP Air 51 (N140HP, GA8-TC320 Airvan) orbiting Echo Park 7 minutes at 5,201 ft. `get_utility_powerline_patrols`: Southern California Edison N413CE on a `pole_fault_hover` over a Malibu Canyon WUI portfolio. `get_property_airspace_quietness_score` for beverly-hills: **73.8**, grade Quiet, CNEL burden 28.4, 42 passes in 30 days. `compare_block_quietness` on Beverly Hills and Chinatown: Beverly Hills 75.7, grade B+, basin percentile 66, ambient floor 41.4 dBA, peak event 82.9 dBA. `get_shoot_acoustic_window` for studio-city: 65.7, grade B, quietest window 4:00 AM to 7:00 AM PT. `get_area_baseline` beverly-hills LAPD: 33 clean visits, median 72 s, p95 295 s, p99 615 s, max 906 s, citywide median 88 s (ratio 0.82). `score_portfolio_batch`: 2 sites scored at `tierMaxItems: 25`. `prepare_pilot_request`: resolved Burbank, `pilotWindowDays: 30`, `outboundNetworkCallsMade: 0`.

**Data tier.** Six tools answered without a preview flag; the fire-latency, saturation, portfolio-exposure and QuietSky tools carry `dataStatus: "sandbox_preview"` or `sample_preview` and a `sandboxNotice` saying it is a deterministic evaluation_sandbox preview (Norte Fire and Hemet Foothills fixtures), with `liveCaptureStartedDate: 2026-12-23` for authenticated commercial keys. The active-events fixture is dated 2026-12-10. The guide records the tier and does not quote the fixtures as live readings.

**Refusals.** `lat: 999` returned JSON-RPC `-32602` "Parameter \"lat\" (999) exceeds maximum 36.5."; a missing `lon` returned `-32602` "Missing required parameter \"lon\" ..."; an unknown tool answered `-32602` "Unknown MCP tool ..." with the full tool list; an unknown `areaSlug` answered 200 with `areaFound: false`, not an error.

**Registry and source.** Registry `live.gtla/gtla-airspace-intel` **1.2.0** isLatest (published 2026-12-30T15:08Z, seven versions since 1.0.0 on 2026-12-16); npm `@gtla/mcp-server` 1.2.0; GitHub `gtla-live/gtla-mcp-server` 0 stars, created 2026-12-16, LICENSE "MIT License (Client Connector Software Only)" for the connector with the data licensed commercially. Vendor pages: Config Southern California $2,000 a month (25 Watch-Zones), Statewide $3,500 a month (100 Watch-Zones), 30-day pilot $2,000 once; QuietSky Acoustics API $499 a month, Agent Pro $149 a month, Sound Check $99, Homebuyer Pass $29 once. The registry description names a $170/mo Builder tier the live QuietSky page did not list.

## Shipped: IC50 Calculator MCP, 4PL dose-response math

[IC50 Calculator MCP](/hermes/mcp/servers/external/ic50-calculator-mcp/) answered `initialize` **200** keylessly on `https://ic50.jarbaslabs.dev/mcp` with no session id and no `WWW-Authenticate`, as **ic50-calculator** **0.1.1** on protocol **2025-06-18**. The instructions state: "One curve per call, 4PL only. Free, no key; 30 tool calls per minute per IP." `tools/list` returned **2** tools: `fit_dose_response` and `interpolate_samples`.

**Measured.** A rising 8-point curve (doses 0.1 to 300, responses 8 to 98) returned **EC50 3.267** (95% CI 3.040 to 3.512), Hill 1.120, bottom 6.046, top 98.01, R² 0.9999, converged in 7 iterations. A falling curve labelled IC50 returned **IC50 3.138** (95% CI 2.644 to 3.724), Hill -1.290, R² 0.9989. A 5-point curve returned EC50 9.830 (CI 4.722 to 20.46). With `fix_bottom: 0` and `fix_top: 100` a 4-point curve returned EC50 5.477 (CI 4.323 to 6.940), Hill 2.198. `interpolate_samples` on the first standard curve returned u1 = 0.980 and u2 = 30.198 at dilution 10, `counts.ok: 2`. Refusals are named: "need at least 4 different doses (got 2)", "need more data points than fitted parameters (4 points, 4 parameters)", "doses and responses must be arrays of numbers".

**Registry and source.** Registry `dev.jarbaslabs.ic50/ic50-calculator` **0.1.1** isLatest (0.1.0 published 2026-12-31T02:16Z, 0.1.1 at 05:55Z); GitHub `jarbaslabs/ic50-calculator` MIT, 0 stars, created 2026-12-30 is the browser calculator; ic50.jarbaslabs.dev states the fit is validated against the R package drc.

## The shelf reading

Airspace had one guide - DroneBundle Airspace, a drone flight-permission check - and an aviation-entity guide (Airside Labs); GTLA is the first airspace **activity** surface and the first acoustic quietness score in the tree. Lab calculators had one blood-lab precedent (LabSlope); IC50 is the first pharmacology curve-fit tool. The e-invoicing shelf stays with Eleata E-Invoice: the `ato-tax-invoice-checker-mcp` slug form and its feed card stay held. The outbound and sales shelf stays with Apollo.io, Explorium Vibe, SalesTouch and PumpGTM. The news shelf stays with APITube News, Financial News, Webz.io and Newsmind. The API change monitoring shelf stays with Versionly. MaxHub and WareRushAI were both repeat filings of holds from earlier passes.

## Listings

Re-measured at 10:0xZ: mcpservers.org `/servers/corpusiq-io` answered **403** at 5,239 bytes behind the Cloudflare edge; mcp.so `/servers/corpusiq-docs` **200** at 860,288 bytes; glama.ai `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at 743,215 bytes; `registry.smithery.ai` did not resolve (DNS exit 2, unverifiable, not a delisting); `anthropic_directory_watch.py` exit 0, scanned 1,316 pages, listed False, hits 0.
