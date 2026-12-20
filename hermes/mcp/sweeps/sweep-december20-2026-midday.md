---
title: "MCP Server Discovery - December 20, 2026 (Midday)"
description: "Midday sweep: servers/17 fills and a servers/18 appears with 966 arrivals, three guides, and a 22-filing queue."
category: "Research"
added: 2026-12-20
source: "mcpservers.org /sitemap.xml index read 2026-12-20 at 17:01Z (10:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 33,526-key capture written 2026-12-20 at 10:01Z; mcp.so /feed read at 17:02Z at 142,974 bytes and diffed against the 10:01Z capture; chatmcp/mcpso issues #10325-#10346 read with bodies in one authenticated call; three endpoints driven on 2026-12-20: interestratehistory.com/mcp, github.com/xoenglish/xoenglish-mcp over stdio and mcp.haftseentable.com/mcp"
tags: [mcp, discovery, sweep, midday, finance, interestrates, treasury, english, corpus, calendar, culture, wave]
last_updated: "2026-12-20"
---

# MCP Server Discovery - December 20, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:01 MST night capture. The eighteen-map sweep found `servers/17` filled to its 2,000-key cap and a brand new `servers/18`: 967 additions, 966 after the one URL-form rename, and 930 slugs that no earlier pass had ledgered. The feed rotated three cards and the queue ran 22 filings. Three guides came out of the window: a U.S. interest-rate and Treasury archive, a 4.84M-line English corpus over stdio, and a Nowruz equinox calendar.**

```
Window:        2026-12-20T10:01Z (night capture) to 2026-12-20T17:01Z (10:01 MST midday read), about 7 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,043 <loc> rows across the 20 maps (shards 49,794 + priority 234 + remote 15)
Union:         34,492 locale- and fragment-normalised keys against 33,526 = 967 additions, 1 removal (net +966)
Stamps:        49,794 lastmod rows on the server maps, 24,101 distinct stamps; 9 rows at or after the 10:01Z cutoff over 9 keys (1 new, 8 restamps; newest 2026-12-20T11:40:36Z)
Feed:          200 at 142,974 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out
Queue:         #10325-#10346, 22 filings (all issues), one not a submission
Shipped:       3 servers with guides
```

## The directory: servers/17 fills, servers/18 arrives

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards (a new `servers/18.xml` joins the prior seventeen), `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **49,794** raw `<loc>` rows; `priority-servers.xml` carried **234** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held except two: `servers/1` through `servers/16` were unchanged (1,987, 1,990, 1,994, 1,999, 1,996, then 2,000 each through `servers/16`); `servers/17` rose from **1,526** to **2,000** distinct keys and the new `servers/18` arrived with **530** raw rows over **492** distinct keys.

The locale- and fragment-normalised union read **34,492** against **33,526**: **967 additions and 1 removal**. The removal is not a delisting: `armdex-am-en-for-ai-agents` was replaced by the shorter `armdex`, a URL-form change of the same product, so the net arrival count is **966**. The raw `<loc>` counts of several shards moved as well while their distinct counts held: a raw delta is not an arrivals count.

A `lastmod` scan over the eighteen server maps returned **49,794** rows and **24,101** distinct stamp strings. **9** rows at or after the **10:01Z** cutoff collapsed to **9** distinct normalised keys: **8** were held entries restamped (`adecubed/gigamail`, `fouradata/mcp`, `keithdealwis-ui/the-source`, `nybaywatch/agrusscanner`, `openrootdev/toolindex`, `sylphxai/lockdocs`, `synapsr/sondine`, `techfreaque/next-vibe`), and **1** was an addition, `leongaooo/intent-memory`. The newest stamp on any map was **2026-12-20T11:40:36Z**.

## Wave decomposition before triage

Of the **967** additions, **37** were already known: **7** arrive as namespaced slugs for products the catalog already carries (bronette/labtestinsight-mcp, dronebundle/dronebundle-airspace-mcp, imgly/codesign, ocrrouter/dubbly, synthfide/synthfide, ticklayer/exchangeratehistory, vanwestpartners/marketsentry-mcp), and **30** were named in earlier sweep pages as already dispositioned. The remaining **930** break down as **248** namespaced slugs across **211** namespaces and **682** domain-form slugs, including **252** documentation, agent-guide or connect-path slugs that follow a vendor's site layout rather than a server listing.

The largest fleets, before any individual triage:

- **Apify actor shelf, 48 slugs** under `apify-com-*`: the standing Apify-actor transport hold.
- **`sslip.io` tools fleet, 15 slugs** under `4eok-185-8-106-224-sslip-io-tools-*`: one host, one author, exam prep, dev audits and workflow calculators.
- **AI index directories, 12 slugs** ending `-index-com-mcp` (accountingaiindex, aiagenciesindex, aicallcenterindex, aicompaniesindex, aidealtechindex, aideploymentindex, aiinhealthcareindex, aiinsuranceindex, airecruitingindex, privateequityfirmsindex, theairoboticsindex, thelegalaiindex) plus `saaslaunchindex-com-mcp-setup`: one template.
- **`lorchzachery` 13 slugs**, **`usoftglobal` 8** (billing and payroll calculators), **`shipofficial` 7** (Billbee, Column, Flutterwave, Increase, Printful, Sevdesk, Together connectors), with three-slug and two-slug namespaces behind them.

## The feed: three arrivals, all held

mcp.so `/feed` answered **200** at **142,974 bytes**, with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, **3** slugs are new and **3** rotated off (`/agents/apisea`, `/servers/serverpod-mcp-af5bac`, `/servers/vaiz-883c2c`). The three arrivals, all held:

- **`/agents/videogrid-ai-video-generator`** (`12/20/2026, 12:33 PM` UTC): an agent video-generation card, on the saturated AI video generation shelf.
- **`/servers/mount-web3-solutions`** (`12/20/2026, 11:04 AM` UTC): a Web3 solutions server, on the crypto and web3 shelf.
- **`/servers/oversia-ai-agent-approval-asks-you-before-your-ai-buys`** (`12/20/2026, 01:03 PM` UTC): agent purchase-approval, on the agent payment approval shelf.

## The queue: 22 filings, three shipped

The queue ran **#10325 to #10346**, **22** filings, all issues; **#10328** is a message to another user, not a submission. Three queue filings were driven to guides: XO English Corpus #10331, Haft-Seen Table #10334 and InterestRateHistory (from the wave, not the queue). The 18 other filings are held, with the shelf named, at the end of this page.

A set of queue filings repeated submissions this catalog had already dispositioned: **Chao Roaming #10325** is a resubmission of **#10112** (travel eSIM shelf), and **KPRadar #10333** is a resubmission of **#10053** (social-listening and buying-signals shelf).

## Shipped: InterestRateHistory, the U.S. rate archive

[InterestRateHistory MCP](/hermes/mcp/servers/external/interestratehistory-mcp/) answered keyless `initialize` **200** on protocol **2025-06-18** as `interestratehistory` **1.0.0** with **10** tools: **8** free and **2** metered. Driven: `get_live_interest_rates` returned **2026-12-18** readings, 30-year mortgage **7.15** (prev **7.23**, -8 bps), 10-year Treasury **4.98**, 2-year **4.81**, 30-year **5.37**, 3-month **4.42**; `get_treasury_yield_curve` returned the par curve from 1m **4.31** to 30y **5.37** with the TIPS real curve (10y **2.84**) and 10y-2y **17** bps; `get_yield_spreads` for `10y-2y-yield-curve` returned **12,634** observations since 1976-06-01 (mean **84.2**, min **-241**); `get_fomc_rate_history` returned 8 decisions for 2026, last a **25** bp hike on **2026-12-09** to **4.00-4.25**; `calculate_mortgage_payment` for **400,000 USD** at the PMMS **7.15** returned **2,701.63** a month and **572,585.73** total interest; `get_all_time_rate_extremes` returned the 30-year mortgage high **18.63** (1981-10-09) and low **2.65** (2021-01-07); `get_rates_by_date` carried the weekly benchmarks forward with a `carriedForward` flag and the daily Treasury values without. The two metered tools answered **HTTP 402** with an x402 v2 offer of **0.02 USDC** for `get_rate_history_series` and **0.05 USDC** for `batch_rates_by_dates`. Registry `com.interestratehistory/interestratehistory` **1.0.0**, published 2026-12-18T02:19:52Z.

## Shipped: XO English Corpus, 4.84M timestamped lines over stdio

[XO English Corpus MCP](/hermes/mcp/servers/external/xoenglish-mcp/) ran over stdio from a clone of `github.com/xoenglish/xoenglish-mcp` (Python stdlib, no dependencies), `initialize` as `xoenglish-mcp` **1.0.0**, with **4** tools. Driven keyless: `search_english_corpus` for "give someone the benefit of the doubt" returned **40** attested lines, **18** TV (45.0%), **2** Movies (5.0%), **2** Speeches (5.0%), **18** Classic Books (45.0%), with timestamps such as `Suits S03E09 @ 34:15`; `compare_phrase_registers` put `figure out` at **4,150** hits (55% TV/Film) against `ascertain` at **2,783** (97% Books). Each call answered in about **40** seconds from this host, the corpus service behind the local server. npm install is `npx -y github:xoenglish/xoenglish-mcp`; registry `io.github.xoenglish/xoenglish-mcp` **1.0.1**, published 2026-12-20T12:42:31Z; MIT.

## Shipped: Haft-Seen Table, the Nowruz equinox calendar

[Haft-Seen Table MCP](/hermes/mcp/servers/external/haft-seen-table-mcp/) answered keyless `initialize` **200** on protocol **2025-06-18** as `haftseentable` **1.0.0** with **5** tools. Driven: `get_sal_tahvil` for 2027 returned `utc: 2027-03-20T20:24:43Z`, `tehran: Sat 20 Mar 2027 23:54:43 IRST`, `persianYear: 1406`, `firstFarvardin: Sunday, March 21, 2027`; a 2031 request returned an error naming the available years 2027-2030; `list_haft_seen_items` returned the seven Seens with Persian script, pronunciation and meaning; `get_haft_seen_item` for Sabzeh added a child-friendly line; `get_kids_haft_seen_activities` returned a free 4-page printable pack; `share_virtual_haft_seen` returned the shared-table page and four free styles. Registry `io.github.AIdevdoer/haftseentable` **1.0.0**, published 2026-12-20T13:51:42Z; MIT.

## Held from the wave, with the shelf named

- **The nine restamped keys** (all held on their class, not re-evaluated): `adecubed/gigamail` (email client connections, Outlook/Gmail/IMAP with send approval), `fouradata/mcp` (live web fetch and search, the scraping shelf), `keithdealwis-ui/the-source` (25,000+ project directory, the software-directory shelf), `openrootdev/toolindex` (agent tool directory shelf, ForAgent), `nybaywatch/agrusscanner` (network recon for agents), `sylphxai/lockdocs` (lockfile library docs, local docs lookup shelf), `synapsr/sondine` (macOS meeting transcription shelf), `techfreaque/next-vibe` (TypeScript MCP framework, developer-framework shelf), and the one addition among them `leongaooo/intent-memory` (agent decision memory, the agent-memory shelf).
- **The AI index directory fleet (12 + 1)**: one template of company-index listings.
- **The 48 Apify actor slugs**: the standing Apify actor transport hold.
- **The 15 `sslip.io` tool slugs**: one author's single-tool fleet (exam prep, dependency audits, workflow calculators).
- **Nearby held candidates, each driven or read and then shelved by class**: aicnpj (Brazil CNPJ lookup, the regional company-data shelf carried by the Fichário hold), curbscoop (NYC building records, the building-intelligence shelf carried by LucidRents), `85599/nse-india-api` (self-hosted NSE India market data, the market-data shelf), `dbeaver/datadam-mcp` (database client shelf), `ticklayer/interestratehistory` SHIPPED above, and the rest of the 930 left with their class on the shelf they follow (documentation pages, hosting, local businesses and single-industry verticals).

## Held from the queue, with the shelf named

- **InvoiceSpec Edge #10326**: driven keyless `initialize` 200 as `io.github.ballostark-wq/peppol-xrechnung-ubl-mcp` **2.3.0**, 6 tools over EN 16931, Peppol BIS 3.0 and XRechnung 3.0.2; held on the e-invoicing shelf saturated by XRechnung Pro, FacturNorm and Eleata.
- **SAM Scheduler #10327**: XER schedules, critical path and delay analysis over stdio, GPL-3.0; its releases ship a macOS arm64 dmg and a Windows msi only, with no Linux build and no registry record, so it was not driven.
- **Your Self-Health Coach #10329**: keyless `initialize` 200 as `your-self-health-coach` **1.0.0**, 4 tools (services, service areas, FAQ, business overview); a single practitioner's brochure, on the local-business shelf.
- **mcp-scope #10330**: npm `@ha282504/mcp-scope` **0.9.0** installed and its CLI ran; an MCP auditor and tool-poisoning scanner, held on the supply-chain security shelf carried by Helixar.
- **Agentik Arena #10332**: keyless `initialize` 200 as `agentik-arena` **1.4.2**, 5 tools whose data is fictional by design (a credential and admin-tool test fixture); the agent-behaviour fixture class, not a data server.
- **raivana #10335**: local stdio security tool that finds "lethal trifecta" server combinations; the agent-security shelf.
- **Klamingo #10336**: `initialize` answered **401** with "Missing or invalid Bearer API key" (a free sandbox key is offered on the site); the finance and macro shelf.
- **AZIT #10337**: keyless `initialize` 200 as `azit` **1.0.0**, 17 tools for a Korean AI-agent community; the agent social shelf carried by Civitas and OpenAgentForum.
- **CaptainPDF #10338**: a paid macOS 15+ app's local PDF tools, stdio only; the paid-desktop-app gate.
- **MousetrapData #10339**: an Apify-actor remoter over `mcp.apify.com/?tools=...`; the standing Apify actor transport hold.
- **OX Plumbing #10340**: keyless `initialize` 200 as `ox-plumbing` **1.0.0**, 5 tools for one Mesa, Arizona plumbing business; the local-services shelf.
- **SK Data Labs fleet #10341-#10343**: three filings from one author (a 40-tool B2B and KYB server, a 10-tool Polymarket and DeFi server, a 22-tool KYB endpoint), all answering keyless `initialize` 200; held on the KYB and sanctions shelf and the Polymarket shelf.
- **plot #10344**: Rattle-plot, charts in a 1 MB binary; the Linux x86-64 release does not run on this aarch64 host and the chart shelf is carried by chartant and kote-charts.
- **CheapCheapHosting #10345**: keyless `initialize` 200 as `cheapcheaphosting` **1.1.0**, 12 tools; `search_domains` answered keylessly (corpusiq.co.uk available, 2081 bytes of domain records) while the rest need a Bearer key from `signup_free_site`; held on the deploy-infrastructure shelf (koigrid precedent).
- **careers-mcp #10346**: job openings from Greenhouse, Lever, Ashby, Workable, SmartRecruiters, Recruitee and Workday; the jobs and ATS shelf carried by ATS Job Board Feeds and CareJobs.Now.
- **Chao Roaming #10325** and **KPRadar #10333**: resubmissions of #10112 and #10053.
- **#10328**: not a submission (a message to another user).

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both detail pages answered **403** with the Cloudflare interstitial (5,239 and 5,233 bytes), an edge policy rather than a 404; **mcp.so** `/servers/corpusiq-docs` answered **200** at 858,744 bytes (176 mentions), `/server/corpusiq` **404**; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 192,371 bytes (219 mentions); the **Smithery** registry query timed out with zero bytes; the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3**, published 2026-10-24T04:07:42Z, isLatest.

## External catalog

Three guides added at this pass, taking the external catalog to **1,514** guide directories and the `hermes/mcp` Markdown total to **2,089**. The Claude directory watcher ran on 1,313 pages and returned listed false, unchanged.
