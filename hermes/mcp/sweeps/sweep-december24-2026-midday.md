---
title: "MCP Server Discovery - December 24, 2026 (Midday)"
description: "Midday sweep: 36,228 keys held with two renames, three feed arrivals and one guide for an AWS account diagnostics server."
category: "Research"
added: 2026-12-24
source: "mcpservers.org /sitemap.xml index read 2026-12-24 at 10:00 MST (17:00Z) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the capture written 2026-12-24 at 03:00 MST (10:01Z); mcp.so /feed read at 2026-12-24T17:02Z at 145,358 bytes and compared card-for-card against the 10:01Z capture; chatmcp/mcpso issues #10605-#10623 read with bodies in one authenticated call; https://mcp.oneseventech.com/mcp driven on 2026-12-24 over keyless initialize, tools/list and seven tools/call requests; the official MCP registry read for io.github.17WebDev/aws-diagnostics-mcp"
tags: [mcp, discovery, sweep, midday, aws, cloud, cost, security, devops]
last_updated: "2026-12-24"
---

# MCP Server Discovery - December 24, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:00 MST night capture. The directory's 36,228-key union held with two renames, the feed rotated three cards and the queue grew by nineteen filings. One guide came out of the pass: a read-only AWS account diagnostics server whose five tools run in a fixed sequence.**

```
Window:        2026-12-24T10:01Z (03:00 MST night read) to 2026-12-24T17:00Z (10:00 MST midday read), about 7 hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           51,385 shard <loc> rows plus priority 239 and remote 15
Union:         36,228 keys against 36,228 = 2 additions, 2 removals (two renames)
Stamps:        48,141 lastmod rows, newest 2026-12-24T13:20:42Z, 241 rows at or after the 10:01Z cutoff over 145 keys (2 new, 143 restamps)
Feed:          200 at 145,358 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out
Queue:         #10605-#10623, nineteen filings
Shipped:       1 server with a guide
```

## The directory: 36,228 keys held, two renames

`/sitemap.xml` still names **23** maps: nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, plus `static.xml` and `skills.xml`. The **21** server-bearing maps all answered **200**. Shard `<loc>` rows rose from 51,375 to **51,385** (plus priority **239** and remote **15**); every per-map distinct count held: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **229**.

After locale-prefix and `%23` fragment normalisation the union is **36,228 keys on both captures** - **2 additions, 2 removals**, and both pairs are one product renamed:

- `servers/artemisfox112/heliotail-community` (stamp 2026-12-24T11:59:12Z) replaces `servers/artemisfox112/localcommander-community`; the repository `artemisfox112/HelioTail-Community` describes a Windows MCP server for files, Git, interactive terminals and desktop sharing with local approval.
- `servers/sigli` (stamp 2026-12-24T11:04:52Z) replaces `servers/sigli-mcp-rimsharoma-workers-dev`; the npm package `sigli-mcp` **0.1.1** wraps the Sigli document API (HTML/URL to PDF, screenshots, PDF to Markdown, OCR, AI extraction, PDF ops).

Both detail routes answered **404** on mcp.so and **403** to the reader proxy, and mcpservers.org detail pages returned the Cloudflare **403** interstitial, so the two arrivals are recorded as identified by repository and package rather than by detail page.

`lastmod`: **48,141** rows, **241** at or after the **10:01Z** cutoff over **145** keys - the 2 new slugs and 143 restamps; newest **2026-12-24T13:20:42Z**.

## The feed: three in, three out

mcp.so `/feed` answered **200** at **145,358 bytes** with **37** card links over **37** distinct slugs (**33** `/servers/` and **4** `/agents/`) and **30** stamps. Against the stored 10:01Z capture, 3 in and 3 out.

- **In**: `aws-diagnostics-mcp-138ff2` (`12/24/2026, 03:51 PM` UTC, shipped), `streetalpha` (01:06 PM, held), `seline-analytics` (10:19 AM, held).
- **Out**: `bluebnc-yachting-luxury-yacht-charter-61b22b`, `heyalgo`, `promptsaver`.

## The queue: nineteen filings, none shipped

The queue ran **#10605-#10623**, **nineteen** filings, read with bodies in one authenticated call. None was driven to a guide; all nineteen were held, and the pass's single guide came from the feed card below.

**Held, with the shelf named (19):** **#10605 monkeytester** (autonomous exploratory QA; agent QA and Playwright testing shelf beside @ihyeon/qa-mcp #10521), **#10606 volatiai-mcp** (prior disposition, November 13: signed sector signals), **#10607 SpellingJoy** (K-6 spelling pages; consumer education shelf), **#10608 Priviy** (cloud storage price advisor with affiliate disclosure; consumer price-comparison shelf), **#10609 OmniBridge MCP** (local Mac shell, files and Obsidian; local desktop automation shelf beside TandemClick), **#10610 code-search-mcp** (code-intelligence shelf), **#10611 Karma Jyotisha** (vedic astrology; astrology shelf), **#10612 iNaturalist Places Search Scraper** (Apify actor shelf, standing actor-per-target exclusion), **#10613 Mail for Agents** (email sending shelf; 401 with API key message), **#10614 Tendik MCP** (Russian tenders 44-FZ; tender shelf saturated - tenderkit, uk-tenders, tx-esbd-procurement; 28 tools listed, `tools/call` **401 unauthorized**), **#10615 Dohodkin** (Russian gig-economy net pay and NPD tax benchmarks; regional payroll sheet), **#10616 Appcanto** (resubmission of #10450; held December 21 on the app-store analytics shelf; 401 API key), **#10617 AI Pricing MCP** (AI pricing shelf; filing closed 15:03Z), **#10618 DB AI Mirror** (database tooling shelf), **#10619 EvoLogikAI Contractor Tools** (contractor and compliance shelf beside VoiceBid; 6 tools, catalog free, paid runs), **#10620 The Company Database** (company-registry shelf saturated - corpdex, company-atlas, uk-companies-house; keyless initialize 200, `tools/call` **401 unauthenticated** asking for a free Bearer key), **#10621 Public Data Desk x402** (x402 pay-per-call crypto data shelf), **#10622 mcp-doctor** (CLI tool, not an MCP server), **#10623 agentlint** (CLI tool, not an MCP server).

**Two feed arrivals held**: **streetalpha** (stock and crypto research; stock-research shelf; **401** `invalid_token`, sign-in required) and **seline-analytics** (web analytics; web-analytics shelf; **401** `invalid_token`).

## Shipped: one guide

### AWS Diagnostics MCP - Read-Only AWS Account Health Check

mcp.so feed card `/servers/aws-diagnostics-mcp-138ff2` (`12/24/2026, 03:51 PM` UTC); hosted endpoint `https://mcp.oneseventech.com/mcp`, keyless **initialize 200** on protocol **2025-06-18** as `oneseven-aws-diagnostics` **1.30.0**, **5** tools all annotated `readOnlyHint: true`, registry `io.github.17WebDev/aws-diagnostics-mcp` **0.1.0** (published **2026-12-24T01:35:14Z**), PyPI `aws-diagnostics-mcp` **0.1.0**, repository `17WebDev/aws-diagnostics-mcp`, MIT. The five tools run in a fixed sequence: `connect_and_inventory` (needs a read-only `role_arn` in hosted mode or an `AWS_PROFILE` locally), `cost_analyzer`, `security_scanner`, `config_drift_checker`, `report_generator`. Driven: with no arguments `connect_and_inventory` returned `connected: false` and the remote-mode message; `cost_analyzer`, `security_scanner`, `config_drift_checker` each returned "Run connect_and_inventory first."; `report_generator` returned "Run connect_and_inventory (and the other tools) first." and exposed the vendor CTA `{"text": "Review Your Findings", "url": "https://www.oneseventech.com/call"}`; a nonexistent `role_arn` returned "Could not assume the read-only role (NoCredentialsError)". Defects recorded: `serverInfo` **1.30.0** against registry and PyPI **0.1.0**; the PyPI description still says "private preview / scaffold ... not published to any MCP registry"; the vendor-domain `/mcp/aws-diagnostics` path answers **405** (it is the product page); error text arrives with `isError: false`. Guide: `/hermes/mcp/servers/external/aws-diagnostics-mcp/`.

## Listings

Re-measured at this pass: mcp.so `/servers/corpusiq-docs` **200** (858,860 bytes); glama `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** (872,405 bytes); the mcpservers.org sitemap union still carries both `servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`, its detail routes answered **403** to curl (Cloudflare edge block); the official registry holds `io.corpusiq/multi-source-mcp` 1.0.0 through **1.0.3** (`isLatest` true); the Anthropic connector directory watcher exit **0** over **1,316** pages, listed **False**; Smithery registry DNS did not resolve this pass (unmeasured).

## Verification

- `/sitemap.xml` names **23** maps, **21** server-bearing, all 200; 19 shards **51,385** raw `<loc>` rows, priority **239**, remote **15**; per-map distinct held (1 1987, 2 1990, 3 1994, 4 1999, 5 1996, 6 1999, 7 to 18 2000 each, 19 229).
- Union **36,228** keys against **36,228** = **2 additions, 2 removals** (two renames); `lastmod` 48,141 rows, newest 2026-12-24T13:20:42Z, **241** rows at or after the 10:01Z cutoff over **145** keys.
- mcp.so `/feed` 200 at 145,358 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 3 in, 3 out.
- chatmcp/mcpso issues #10605-#10623 read with bodies in one authenticated call; 19 filings; all 19 held with shelves named (one filing, #10617, closed at 15:03Z).
- AWS Diagnostics: 5 of 5 tools listed, 7 `tools/call` requests driven keyless; scan not driven (needs an AWS role). No account was created, no OAuth token held and no message sent.

## External catalog

One guide added at this pass, taking the external catalog to **1,547** guide directories and the `hermes/mcp` Markdown total to **2,135**.
