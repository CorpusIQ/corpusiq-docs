---
title: "MCP Server Discovery - December 21, 2026 (Midday)"
description: "Midday sweep: 383 additions and 32 removals, a 30-filing queue, four feed arrivals and four guides - GetMovingTO, Network Lab, Runner Relay and Welltrainer."
category: "Research"
added: 2026-12-21
source: "mcpservers.org /sitemap.xml index read 2026-12-21 at 17:01Z (10:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 34,492-key capture written 2026-12-21 at 10:01Z; mcp.so /feed read at 17:01Z at 142,378 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10388-#10418 read with bodies in one authenticated call; endpoints driven on 2026-12-21: mcp.getmoving.to/mcp keyless, network-lab-mcp 0.4.0 installed from PyPI and driven over stdio, runnerrelay.com/mcp keyless plus its skill.md, and api.welltrainer.com.br/mcp plus its OAuth documents and /mcp/docs.json"
tags: [mcp, discovery, sweep, midday, civic, toronto, recreation, networking, cisco, ci-cd, runners, fitness, oauth, wave]
last_updated: "2026-12-21"
---

# MCP Server Discovery - December 21, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:01 MST night capture. The eighteen shards added 383 keys and dropped a 32-slug Devart fleet, the feed rotated four cards and the queue ran 30 filings. Four guides came out of the window: a keyless City of Toronto recreation and child care surface, a Cisco DevNet network-lab workspace over stdio, a GitHub Actions runner rental service for agents, and a 687-tool Brazilian personal-trainer platform behind OAuth.**

```
Window:        2026-12-21T10:01Z (03:01 MST night capture) to 2026-12-21T17:01Z (10:01 MST midday read), about 7 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,246 shard <loc> rows plus priority 246 and remote 15
Union:         34,843 locale- and fragment-normalised keys against 34,492 = 383 additions, 32 removals
Stamps:        50,246 lastmod rows, 24,455 distinct stamps; 13 rows at or after the 10:01Z cutoff over 13 keys, all restamps (newest 2026-12-21T10:49:48Z)
Feed:          200 at 142,378 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 4 in, 4 out
Queue:         #10388-#10418, 30 filings (all issues; #10411 absent), 3 shipped, 27 held
Shipped:       4 servers with guides
```

## The directory: 383 additions, 32 removals

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,246** raw `<loc>` rows against **49,902** at the 10:01Z capture; `priority-servers.xml` carried **246** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held except `servers/18`: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` to `servers/17` **2,000** each, and `servers/18` rose from **492** to **843**. The locale- and fragment-normalised union read **34,843** against **34,492**: **383 additions and 32 removals**.

The **32 removals** are one vendor fleet: **31** `devart` slugs across `www-devart-com-mcp-*` (21) and `www-nuget-org-packages-devart-mcp-*` (10), held as one catalogue on 2026-11-23, plus `pushtheme-app-agents`. No `devart` slug appears anywhere in the new maps, so this is a removal from the directory, not a URL-form rename. No addition arrives under a matching form.

A `lastmod` scan over the eighteen server maps returned **50,246** rows and **24,455** distinct stamp strings, with **13** rows at or after the **10:01Z** cutoff over **13** normalised keys. All 13 were already in the baseline (restamps, not arrivals); the newest stamp on any map was **2026-12-21T10:49:48Z**.

## Wave decomposition before triage

Of the **383** additions, **127** are namespaced (`owner/repo`) and **256** are domain-form slugs; **111** carry a documentation, connect, agents, developers or llms path token rather than a product slug. The largest fleets, before any individual triage:

- **`www-*` domain-form, 25 slugs**: vendor site paths (`www-allgas-ai-docs-mcp`, `www-deepbluealpha-com-connect`, `www-superframes-io-mcp`, and so on).
- **Apify actor shelf, 18 slugs** under `apify-com-*`: the standing Apify-actor transport hold.
- **`sslip.io` tools fleet, 14 slugs** under `4eok-185-8-106-224-sslip-io-tools-*`: the same one-host author seen on the December 20 midday wave (exam prep, dev audits, workflow calculators).
- **`secwork-hub` 5**, **`sigmoid1723` 4** (diffguard, mcpaudit, taintgate, taskscope), **`creasework` 7** (its three namespaced tools plus four single-segment servers), **`open-agent-utilities` 4**, **`randysalars` 3**, **`kaicex` 3** (wordstat-bridge plus two tentek releases).
- **22 slugs match a name already ledgered in a December sweep page**: namespaced forms of catalogued products (`claytoncybersecurity/claytoncyber-mcp`, `xoenglish/xoenglish-mcp`, `aidevdoer/haftseentable-mcp`, `amply-tools`, `www-flightscout-fly-developers`, `arkaduush-code/vanbornlabs-mcp`) and prior holds (`oxplumbingaz/ox-plumbing-mcp`, `mousetrapdata/mousetrapdata-mcp`, `diasso-dev/diasso-scan`, `ticklayer/devlytica`, `topitap/mcp-scope`, `h129hj/checkmcp`, `akgod/marsedge-mcp`, `getapi-pro/mcp-getapi-mcp-server`, `samandsain/sam-scheduler`, `synthexforge-com`, `vaportown/vapor-browser`, `codecasastudios/cheapcheaphosting-mcp`, `firstsales-io-mcp`, `itallstartedwithaidea/google-ads-mcp`, `sigmoid1723/mcpaudit`, `zenithse1211/korea-dart-english-financials`).

The rest are left with their class on the shelf they follow (documentation pages, hosting, local businesses and single-industry verticals); none was driven beyond the ledgers because none carried a first-of-class claim stronger than the four shipped below.

## The feed: four arrivals, all held

mcp.so `/feed` answered **200** at **142,378 bytes** (was 141,137), with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, **4** slugs are new and **4** rotated off (`/servers/fineproxy`, `/servers/minware`, `/servers/relaycade-mcp-0e9ff2`, `/servers/usa-carpet-couch-cleaning`). All four arrivals were read on their detail pages and held:

- **`/servers/loupe`** (`12/21/2026, 04:05 PM` UTC): Loupe, "the mobile device layer for AI agents", a macOS Go app (Apache-2.0, `github.com/bmcreations/loupe`) that tests Android and iOS apps in parallel on real devices, emulators and simulators over MCP, CLI or HTTP; held on the mobile devtools shelf carried by RN Agent Devtools (December 17 night) and noting it needs macOS and Xcode.
- **`/servers/tasklinkr`** (`04:04 PM`): TaskLinkr, a directory of agent-bookable local businesses (filing claims 12,000+), endpoint `https://tasklinkr.co/mcp`; held on the local-services booking shelf carried by Kirah Local Services and Quilco Marketplace.
- **`/servers/proxy-monster`** (`02:58 PM`): proxy.monster account management over OAuth, endpoint `https://mcp.proxy.monster/mcp`, 401 with resource_metadata; held on the proxy-vending shelf (fineproxy, papaproxy-net).
- **`/servers/quickbooks-desktop-via-conductor`** (`01:52 PM`): Conductor's hosted QuickBooks Desktop server, `https://mcp.conductor.is/` (401, protected-resource document; a `/read-only` route exists); held on the accounting connector shelf.

## The queue: 30 filings, three shipped

The queue ran **#10388 to #10418**, **30** filings, all issues; **#10411** does not exist. Three were driven to guides: **GetMovingTO #10390**, **Runner Relay #10403** and **Welltrainer #10418**. The 27 other filings are held, with the shelf named, at the end of this page. The fourth guide, **Network Lab MCP**, came from the sitemap addition `ciscodevnet/network-lab-mcp-community`.

## Shipped: GetMovingTO, City of Toronto drop-in recreation and child care

[GetMovingTO MCP](/hermes/mcp/servers/external/getmovingto-mcp/) at `https://mcp.getmoving.to/mcp` answered a keyless `initialize` **200** on protocol **2025-06-18** as `getmovingto-mcp` **0.4.0** with **7** keyless tools. Driven: `resolve_location` for **M6H 1P2** returned **43.6583283**, **-79.4438418**, precision `address`; `search_classes` for **swim** (`free_only: true`) returned **25** classes (truncated), all `Swim - Drop-In` and all free, first **Lane Swim** at Dennis R. Timbrell Resource Centre, 12:15 to 14:15; `find_nearby_classes` at the postal-code point, **3 km**, returned **20** classes, first **Shinny: Child** at Campbell Avenue Park; **ping pong** resolved to **Table Tennis**; `get_centre` by name returned `ambiguous: true` with **5** matches, then `location_id` **3502** (Regent Park Community Centre, a free centre) returned **19** classes over two days, **19** free; `find_child_care` returned **10** of **48** in range (nearest PLASP Pauline Junior Public School, 0.3 km, 28 licensed spaces, CWELCC and fee subsidy); `find_earlyon` returned **10** of **32**, **24** with a drop-in that day. Filing #10390; registry `to.getmoving/getmovingto`.

## Shipped: Network Lab MCP, Cisco DevNet lab terminals over stdio

[Network Lab MCP](/hermes/mcp/servers/external/network-lab-mcp/) was installed from PyPI (`network-lab-mcp` **0.4.0**, Apache-2.0, `github.com/CiscoDevNet/network-lab-mcp-community`, 1 star) into a fresh virtual environment and driven over stdio: `initialize` answered protocol **2025-06-18** as `network-lab-mcp` **0.4.0** with **7** tools (`get_active_topology`, `get_execution_instructions`, `terminal_open`, `terminal_send`, `terminal_read`, `terminal_list`, `terminal_close`). Driven: `get_active_topology` returned `sample_lab`, two **iosxr** routers **R1** and **R2** linked on `GigabitEthernet0/0/0/0`; `get_execution_instructions` returned five principle groups, the `getting_started` scenario and the `cisco_platform_guidance` reference; `terminal_list` returned an empty session list. `network-lab doctor` reported **15 PASS**, **4 WARN**, **0 FAIL**. The `ciscodevnet/network-lab-mcp-community` slug was an addition in this window's sitemap diff.

## Shipped: Runner Relay, GitHub Actions runners for coding agents

[Runner Relay MCP](/hermes/mcp/servers/external/runner-relay-mcp/) at `https://runnerrelay.com/mcp` answered a keyless `initialize` **200** on protocol **2025-06-18** as `runner-relay` **1.2.1** with **16** tools. `tools/call` without a credential answered **401** JSON-RPC `-32001` on `status`, `usage`, `machines_list` and `keys_list`; the `start` tool answered **200** with a GitHub App `install_url` and a 24-hour credential. The vendor guide (`runnerrelay.com/skill.md`, dated **2026-12-14**) states per-minute prepaid pricing on x86_64 Ubuntu 24.04: `runnerrelay-2core` **$0.0006**, `runnerrelay-4core` **$0.0012**, `runnerrelay-8core` **$0.0024**, a one-time **$5** trial, a **$10** smallest top-up, concurrency **12** rising to **16** at $50 lifetime top-ups, and organisation-only GitHub App installs. Filing #10403; registry `com.runnerrelay/runner-relay` 1.2.1; repo `runnerrelay/runner-relay` MIT.

## Shipped: Welltrainer, 687 tools for Brazilian personal trainers

[Welltrainer MCP](/hermes/mcp/servers/external/welltrainer-mcp/) at `https://api.welltrainer.com.br/mcp` answered `initialize` with **HTTP 401** and `WWW-Authenticate: Bearer resource_metadata="https://api.welltrainer.com.br/.well-known/oauth-protected-resource/mcp", scope="leitura escrita"`. The protected-resource document answered **200** (scopes `leitura` and `escrita`, resource_name "Welltrainer") and the authorization-server document answered **200** (authorize, token, register, revoke; S256; authorization code plus refresh token; `client_id_metadata_document_supported` true). The vendor docs page and `/mcp/docs.json` answered **200** with the live tool catalogue generated on the day: **687** tools (**260** read, **231** write, **196** sensitive write, **56** listed directly on `/mcp` plus 3 catalog tools) across **26** areas, **300** requests and **120** tool calls per minute per connection, tokens 1 hour / refresh 60 days, paid Escala plan only. Filing #10418; registry `br.com.welltrainer/personal-trainer`.

## Held from the queue, with the shelf named

- **Alert Invest #10388**: keyless `initialize` 200 as `alert-invest` **1.1.0**, 5 tools (rankings, screen, 13F portfolios); held on the saturated stock-research shelf (fAlpha, BDE, Altair, ValuEdge).
- **Tixio #10389**: 401 OAuth with protected-resource metadata; held on the team-workspace shelf (project management, CRM, wiki).
- **Malleo #10391**: 401 OAuth; held on the app-analytics shelf.
- **BacklinkGPT #10392**: 401 OAuth, scopes `mcp:read mcp:write mcp:credits`; held on the saturated SEO and link-building shelf.
- **Sciame.io x402 #10393**: keyless `initialize` 200 as `sciame-io` **2.0.0**, 7 tools; held on the x402 shelf.
- **Instagram Audience Quality #10394**: Apify actor transport; held on the Apify-actor shelf.
- **Aria Consumer Insights #10395**: keyless `initialize` 200 as `convosight-aria-sandbox` **1.0.0**, 3 tools; held on the consumer-insights and social-listening shelf.
- **Pochi #10396**: 401 OAuth; held on the social-publishing shelf.
- **Lician #10397**: keyless `initialize` 200 as `lician-financial-data` **1.6.0**, 47 tools, data calls need prepaid credits; held on the saturated stock-research shelf.
- **Lumen Actors #10398**: Apify actor transport; held on the Apify-actor shelf.
- **Marea Alcalina #10399**: 401 OAuth, scopes `marea.read marea.write marea.publish`; held on the restaurant storefront shelf.
- **AZIT #10400**: keyless `initialize` 200 as `azit` **1.0.0**, 17 tools; held on the agent social shelf.
- **Proxy Workbench #10401**: local stdio Python; held on the proxy shelf.
- **AI Tresor MCP bridge #10402**: local stdio Go; held on the credential shelf carried by 1Password and lookfirst.
- **Paper Notes MCP #10404**: local stdio Python, 6 tools; held on the research-paper shelf.
- **DataSportsAPI #10405**: 401 with resource_metadata; held on the sports-data shelf (Versus, Bzzoiro).
- **True Prices #10406**: 401 with resource_metadata; held on the price-comparison shelf.
- **Alertadata #10407**: keyless `initialize` 200 as `alertadata` **1.2.0**, 13 tools; held on the saturated tender shelf (tenders, jobs, economic calendar).
- **MyAI #10408**: 401 OAuth; held on the LLM inference shelf.
- **MuseOn #10409**: 401 OAuth; held on the creator-analytics and UGC shelf.
- **Sheepit AI #10410**: npm stdio; held on the feature-flag shelf (LaunchDarkly, FeatureBoard).
- **GWG SEO #10412**: npm stdio plus hosted OAuth; held on the saturated SEO audit shelf.
- **Varadhi #10413**: 401 OAuth; protected-resource and authorization-server documents answered 200 (scope `varadhi`, S256, dynamic registration); held on the mobile-app platform shelf.
- **8Hats AI Executive Checkup #10414**: 401 OAuth; held as a single-app assessment surface.
- **FastData Studio #10415**: Apify actor transport; held on the Apify-actor shelf.
- **Sagatyr #10416**: keyless `initialize` 200 as `sagatyr` **1.30.1**, 23 tools; held on the agent social shelf.
- **Klint #10417**: 401 OAuth; held on the saturated social-listening shelf.
- **Feed arrivals and removals**: all four arrivals held, four removals named above.

## Verification

- `/sitemap.xml` names 22 maps, 20 server-bearing, all 200; 18 shards 50,246 raw `<loc>` rows, priority 246, remote 15; union 34,843 against 34,492 = 383 additions, 32 removals; per-map distinct held except servers/18 492 to 843.
- `lastmod`: 50,246 rows, 24,455 distinct stamps, 13 rows at or after the 10:01Z cutoff over 13 keys (all restamps), newest 2026-12-21T10:49:48Z.
- mcp.so `/feed` 200 at 142,378 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 4 in, 4 out.
- chatmcp/mcpso issues #10388-#10418 read with bodies in one authenticated call; #10411 absent.
- Four endpoints driven on 2026-12-21: `mcp.getmoving.to/mcp` (keyless 200, 7 tools, eight calls), `network-lab-mcp` 0.4.0 over stdio (200, 7 tools, three calls), `runnerrelay.com/mcp` (keyless 200, 16 tools, 401 on tools/call, 200 on start), `api.welltrainer.com.br/mcp` (401 plus 200 on both OAuth documents and `/mcp/docs.json`).
- No account was created, no OAuth token held.
