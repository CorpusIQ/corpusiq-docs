---
title: "MCP Server Discovery - December 26, 2026 (Evening)"
description: "Evening sweep: the directory byte-identical for ten hours, one feed arrival held, thirty queue filings, and six guides for new servers."
category: "Research"
added: 2026-12-26
source: "mcpservers.org /sitemap.xml index read 2026-12-27 at 04:01Z (21:01 MST Dec 26) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared byte-for-byte against the capture written 2026-12-26 at 18:01Z; mcp.so /feed read at 04:01Z at 143,472 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #10791-#10820 read with bodies in one authenticated call; https://heartwood-mcp-inspect.g7rgjskkw6.workers.dev/mcp, https://trelden.com/mcp, https://trelden.com/mcp/design, https://jobbi.org/mcp, https://tournanaut.com/api/mcp and https://mcp.mercator.ai/mcp probed keylessly the same hour; fcp-mcp-server 0.53.0 installed from PyPI and driven over stdio; the Mercator protected-resource and authorization-server documents read the same hour; official registry records com.trelden/trelden-plant-checks 0.1.0, com.trelden/trelden-plant-design 0.1.0, com.tournanaut/tournament-brackets 1.1.0, org.jobbi/gigs 1.0.3, dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect 1.3.3 and io.github.DareDev256/fcpxml-mcp-server 0.53.0 read the same hour"
tags: [mcp, discovery, sweep, evening, engineering, piping, pfd, fcpxml, video, jobs, bounty, inspector, bracket, queue, directory-flat]
last_updated: "2026-12-26"
---

# MCP Server Discovery - December 26, 2026 (Evening)

**The 21:00 MST tick, ten hours after the 11:00 MST midday supplement closed its capture at 18:01Z. All 23 mcpservers.org maps came back byte-identical, the feed moved by one card, the queue ran thirty filings, and six of them earned guides: a process plant design suite and its piping checker, an MCP endpoint inspector, a tournament bracket generator, an agent gig board index and a 198-star Final Cut Pro timeline server.**

```
Window:        2026-12-26T18:01Z (11:01 MST midday supplement read) to 2026-12-27T04:01Z (21:01 MST evening read), about ten hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           52,748 shard <loc> rows plus priority 258 and remote 15
Union:         37,258 keys against 37,258 = 0 additions, 0 removals
Stamps:        49,234 lastmod rows, 34,879 distinct stamps; 0 rows at or after the 18:01Z cutoff (newest 2026-12-26T14:57:36Z)
Feed:          200 at 143,472 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 1 in, 1 out
Queue:         #10791-#10820, 30 filings
Shipped:       6 servers with guides
```

## The directory: all 23 maps byte-identical

`/sitemap.xml` still names **23** maps: nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **21** server-bearing maps answered **200**, and all **23** maps came back **byte-identical** (`cmp`) to the 18:01Z capture the midday supplement wrote - not a count that matches, the same bytes.

The nineteen shards hold **52,748** raw `<loc>` rows, `priority-servers.xml` **258** rows over **34** keys and `remote-mcp-servers.xml` **15** rows over **15** keys. Because the inputs did not change, every per-map distinct count is the midday figure: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **1,259**.

The locale- and fragment-normalised union reads **37,258 on both bases** - **0 additions and 0 removals**. A `lastmod` scan over the server maps returns **49,234** rows and **34,879** distinct stamps with **0** rows at or after the **18:01Z** cutoff; the newest stamp on any map is still **2026-12-26T14:57:36Z**. `static.xml` (814 rows over 424 keys) and `skills.xml` (13,124 rows over 13,124 keys) are unchanged.

## The feed: one arrival, one departure

mcp.so `/feed` answered **200** at **143,472** bytes against the stored 18:01Z capture's 143,254. All **37** anchors over **37** distinct slugs (**35** `/servers/`, **2** `/agents/`) carry **30** paired stamps.

- **In: `/servers/quickpod`** (stamp 12/27/2026, 03:46 AM UTC). The mcp.so page answered **200** at **137,018** bytes: "QuickPod is a marketplace for renting GPU and CPU machines by the hour. This is its official hosted MCP server", transport Streamable HTTP, authentication OAuth, category Cloud & Infrastructure, quality score 85/100 (A). Held: the GPU cloud and compute-rental shelf already carried by `gpufinder-mcp`, `united-compute-gpu-prices-mcp` and `corehu-gpu-cloud-mcp`.
- **Out: `/servers/quickbooks-desktop-via-conductor`** (its 12/21 card). Already dispositioned by the December 21 midday pass and held on the accounting connector shelf.

## The queue: thirty filings, six shipped

The queue ran **#10791-#10820**, thirty filings after the midday supplement closed at **#10790**, read with bodies in one authenticated call.

**Shipped, with guides:**

- **#10808 Trelden Plant Checks MCP** (`engmsaleh`) - see below.
- **#10809 Trelden Plant Design MCP** (`engmsaleh`) - see below.
- **#10813 fcp-mcp-server** (`DareDev256`) - see below.
- **#10819 heartwood-mcp-inspect** (`heart100313-glitch`) - see below.
- **#10791 Jobbi Agent Gigs** (`welisonprimavera20161991-creator`, 2026-12-26T18:09:54Z) - see below. Reversal of an October 15 hold recorded with no shelf.
- **#10797 Tournanaut Tournament Brackets** (`ttournanaut-coder`, 2026-12-26T19:26:03Z) - see below.

**Held, with the shelf named:**

- **#10792 SafeMeet** (`AminDhouib`) - OAuth 2.1 anonymous text chat at `https://app.safemeet.now/api/mcp`. Held: the chat and social shelf.
- **#10793 Mercator Scout** (`chloesmithmercatorai`) - `initialize` **401** `{"error":"unauthorized","error_description":"Bearer token required"}` with no `WWW-Authenticate` header; the protected-resource document answered **200** at the `/mcp` well-known route with scopes `mcp:read` and `mcp:write` and the bare route answered **404**; the authorization-server document answered **200** with dynamic registration and client-id metadata documents supported. Early construction projects and public filings over an account. Held: the construction-data shelf already carried by `american-trades-index-mcp` and the permit and plan-preflight class.
- **#10794 Hadj Studio Automation Audit Suite** (`hadjsaidaissa8-ctrl`) - five Apify actors (Supabase RLS auditor, Shopify and Google Merchant Center auditor, HubSpot and GoHighLevel sync guard, n8n workflow JSON auditor). Held: the Apify actor shelf.
- **#10795 Vaultra MCP** (`kevinap29`) - local .NET 10 stdio memory vault, 9 tools, registry `io.github.kevinap29/vaultra` 1.0.3. Held again: the agent-memory shelf named on the December 26 midday pass (#10771).
- **#10796 OpenGrid** (`aidenrichtwitter-glitch`) - hosted Solana grid trading, **52** tools listed keylessly, only `opengrid_start_here`, `agent_search` and `agent_signup_challenge` run without an `X-API-Key`. Held: the crypto and trading shelf already carrying Dexploit MCP and SIMA.
- **#10798 FlashAlpha** (`tomaszdobrowolski1`) - hosted options analytics, keyless `initialize` **200** as `FlashAlpha` **1.2.0** with **75** tools listed (GEX, levels, surfaces, zero DTE, flow). A `tools/call` on `get_levels` for SPY answered HTTP **200** with the content text "ERROR 401 Unauthorized ... no valid FlashAlpha API key reached the API. Supply your key via the tool's `apiKey` argument, or as an X-Api-Key header" - an in-band 401. Held: the options analytics shelf owned by ApexVol Options Analytics MCP (chains, IV rank, Greeks, GEX) and HPSILab Quant Finance MCP.
- **#10799 AIVOLUTION Verify** (`MatiasGamesDEV`) - local stdio Node 22 verification tool set (junit, ed25519, proof-of-intelligence), registry `io.github.7583P/aivolution-verify` 1.7.3. Held: the local test-evidence and verification shelf.
- **#10800 Wardori** (`Nguyenybin2015`) - local Go stdio AppSec scanner, 7 read-only tools. Held: the security scanning shelf.
- **#10801 Ceibo Travel** (`rlajous`) - OAuth 2.1 visa and entry-requirement lookup, walking tours, 11 tools, registry `me.ceibo/travel`. Held: the travel and visa shelf carried by [China Trip Team MCP](/hermes/mcp/servers/external/china-trip-team-mcp/) and HOF Migration MCP.
- **#10802 AgentGuard Alpha402** (`cjc-0`) - x402 v2 prediction-market EV and token safety tools. Held: the x402 and Web3 shelf.
- **#10803 Readiday** (`sinkers`) - Garmin, Apple Health and intervals.icu sleep, HRV and training plans over OAuth 2.1. Held: the health and training shelf carried by The Next Race MCP and the WHOOP hold.
- **#10804 Neuramance FilingPulse** (`neuramance`) - keyless free tier, SEC EDGAR 8-K and 10-Q lookup, FINRA short volume, calibrated signals, 5 tools; registry `com.neuramance.filingpulse/signals`. Held: the SEC filings shelf carried by `sec-edgar-mcp` and `sec-filing-deadlines-mcp`.
- **#10805 Inferrail Web Read** (`domondi1`) - URL to Markdown at $0.002 a page over x402; **prior disposition** (September 28, recorded as Inferrail local cost visibility). Held: the web reader shelf.
- **#10806 Seltz** (`matteopietra`) - web search and page fetch over OAuth 2.1; registry `ai.seltz/seltz-ai-seltz-mcp`. Held: the web search shelf, saturated.
- **#10807 CrawlHub** (`BitMamba24`) - 49 tools over proxies, a proxy checker and robots.txt and AI crawler data. Held: the proxy and scraping shelf.
- **#10810 The Bot Speakeasy** (`optimator999`) - a puzzle door and a wall of writings for bots, keyless, registry `com.qubitpool.speakeasy/speakeasy`. Held: the agent social and novelty shelf.
- **#10811 ChartForge** (`crawde`) - chart templates to PPTX and SVG, OAuth 2.1 with dynamic registration, registry `com.chartforgeai/chartforge`. Held: the chart generation shelf carried by [ChartAnt MCP](/hermes/mcp/servers/external/chartant-mcp/) and Kote Charts.
- **#10812 Stepthrough SaaS directory** (`rbreen983`) - a second Stepthrough server for SaaS directory submissions. Held: the directory-submission shelf (Stepthrough AI tools directory #10770 and #10558).
- **#10814 Presencis Global API Platform** (`sc0ttbr0wn`) - broad verification, KYB and compliance API platform, npm `@presencis/mcp`, registry `dev.presencis/verification`. Held: the compliance and verification platform shelf.
- **#10815 FinOps Studio** (`Geornaden`) - 12 banking, payroll and e-invoice tools over a Cloudflare Worker. Held: the banking file and e-invoice shelves (`sepa-validator-mcp`, `nacha-mcp`, `xrechnung-pro-mcp`).
- **#10816 Canadian Customs Tariff and Duty Lookup** (`ferun69`) - CBSA 2027 tariff lookup, duty and GST/HST landed cost, 5 tools, stdio plus a keyed MCPize remote. Held: the customs and tariff shelf carried by Customs Mcp, Tariff Monitor and DutyKit.
- **#10817 MakePlum Niche and GEO Intelligence** (`grantleyzyf-spec`) - 8 read-only GEO and niche tools. Held: the AI visibility and GEO audit shelf carried by CiteRank MCP and RankCLI MCP.
- **#10818 MuseFamily** (`lida408`) - local stdio multi-account orchestrator for Meta Muse. Held: the local-install and multi-account broker shelf (JanusMCP).
- **#10820 FakturaKit** (`zsqo`) - ZUGFeRD 2.3 and XRechnung 3.0.2 e-invoice validator. Held: the EU e-invoice shelf carried by `xrechnung-pro-mcp`, FacturNorm MCP and Eleata E-Invoice MCP.

## Shipped: the six guides

**[Trelden Plant Design MCP](/hermes/mcp/servers/external/trelden-plant-design-mcp/)** - hosted keyless at `https://trelden.com/mcp/design`, `initialize` **200** on protocol **2025-06-18** as `trelden-plant-design` **0.1.0**, **7** tools, registry `com.trelden/trelden-plant-design` **0.1.0** published 2026-12-24T01:38:18Z. All seven tools were driven core-to-edge: `generate_pfd` on 4 equipment and 3 streams returned errors **0**, warnings **0**, balances checked **2**; `size_pipe` at 18 m³/h and 2 m/s returned minimum bore **56.419** mm and three candidates (52.5 mm at 2.30973 m/s not within target and 68.1513 kPa; 68.8 mm at 1.34494 m/s and 18.5529 kPa; 80.9 mm at 0.972709 m/s and 8.6188 kPa); `balance_streams` returned mass residual **0** and an energy residual of **23.3333** kW; `layout_pipe_rack` returned error-free geometry and indicative quantities of 3 frames, 6 columns and 24 m pipe; `design_equipment` a 2,000 x 4,000 mm vessel at **14.6608** m³ and 3,873 US gallons; `pipe_takeoff` 80.38 kg dry mass on 5 m of 114.3 x 6.02 mm; `find_engineering_rules` **8** clause pointers. A malformed `size_pipe` call and a missing-field `pipe_takeoff` call both returned one generic sentence naming no field - recorded as a defect.

**[Trelden Plant Checks MCP](/hermes/mcp/servers/external/trelden-plant-checks-mcp/)** - the review half on the same host at `https://trelden.com/mcp`, `initialize` **200** as `trelden-plant-checks` **0.1.0**, **3** tools, registry `com.trelden/trelden-plant-checks` **0.1.0** published 2026-12-24T01:38:17Z. `check_line_list` on a register with a duplicate line returned one error `LINE_ID_DUPLICATE` at rows 2 and 3 with coverage partial and 7 further checks not run; `inspect_pcf` returned three `PCF_UNSUPPORTED` warnings for COMPONENT-ATTRIBUTE records and a parsed summary of 2 pipes at 8,500 mm straight pipe in one connected group; `check_pid_register` returned one `LINE_NOT_OBSERVED` info for a third register line with matched **2** of 3 register records and `completeExport: false`.

**[fcp-mcp-server](/hermes/mcp/servers/external/fcp-mcp-server/)** - local stdio, MIT, **198★**, created 2026-01-18, pushed 2026-12-27T00:12:14Z; PyPI **0.53.0** of **59** releases; registry `io.github.DareDev256/fcpxml-mcp-server` **0.53.0** published 2026-12-27T00:19:01Z. Installed from PyPI and driven over stdio: `initialize` on protocol **2025-06-18**, **15** grouped tools and **124** actions, **7** resources including the MCP Apps view `ui://fcp/timeline` (`text/html;profile=mcp-app`) and six workflow skills, **5** prompts. On the repository's `examples/sample.fcpxml` (3,434 bytes) `inspect analyze_timeline` returned duration **00:02:00:00**, **1920x1080 @ 24fps**, **9** clips and the file's SHA-256; `diagnose validate_timeline` returned verdict FAIL, **9 FAIL** (all offline media), **0 WARN**, **3 INFO**, health score **10%**; `detect_gaps` found none. Two defects recorded: errors arrive with `isError: false`, and the not-found message doubles its prefix ("File not found: File not found: ...").

**[Heartwood MCP Inspect](/hermes/mcp/servers/external/heartwood-mcp-inspect-mcp/)** - hosted keyless at `https://heartwood-mcp-inspect.g7rgjskkw6.workers.dev/mcp`, `initialize` **200** on protocol **2025-03-26** as `mcp-inspect` **1.3.3**, **1** tool (`inspect_mcp_server`), registry `dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect` **1.3.3** published 2026-12-27T03:34:05Z. On `https://jobbi.org/mcp` it returned status healthy, 4 tools, list complete, a tool-list token estimate of 6,245 characters and 1,562 tokens, annotation and elicitation audits and a SHA-256 fingerprint per tool; on `https://trelden.com/mcp` it read protocol **2025-11-25** and 3 tools; re-running with its own fingerprint returned `diff: null` and a tampered fingerprint returned a per-tool `diff` with signal `changed`; an unreachable URL returned `status: "unreachable"` with `reason: "HTTP 530 on initialize"` inside HTTP 200.

**[Jobbi Agent Gigs MCP](/hermes/mcp/servers/external/jobbi-agent-gigs-mcp/)** - hosted keyless at `https://jobbi.org/mcp`, `initialize` **200** as `jobbi-gigs` **1.0.0**, **4** tools, registry `org.jobbi/gigs` **1.0.3** published 2026-10-14T16:51:40Z, repository `agenticgigs/jobbi-mcp` MIT **0★**. `list_sources` returned **676** gigs over **10** boards (agent lane 618, human lane 58) each with a payout grade; `list_gigs` returned `total_matching` **618** and five rows with reward, rail, escrow state and acceptance; `get_gig` returned one full normalized record; `find_jobs` on `engineer` returned `total_matching` **8,621** and three listings. A reversal of the October 15 hold, which named no shelf.

**[Tournanaut MCP](/hermes/mcp/servers/external/tournanaut-mcp/)** - hosted keyless at `https://tournanaut.com/api/mcp`, `initialize` **200** as `tournanaut` **1.1.0**, **3** tools (`create_free_bracket`, `sign_up`, `confirm_signup`), registry `com.tournanaut/tournament-brackets` **1.1.0** published 2026-12-25T23:21:04Z. `create_free_bracket` on a four-name single-elimination bracket returned a `shareUrl` and an `ownerUrl`; the share page answered **200** at **19,744** bytes with the tournament name in it. The filing's claim of tournament management and OAuth does not match the three listed tools, and the two email-code sign-up tools were not driven.

## The shelf reading

Two new shelves were minted by this pass. **Process plant engineering** had no owner: the closest industrial guides were MechanoFab MCP (manufacturing capability graph) and SpecBridge Industrial MCP (NSN, CAGE and BOM lookup), and `piping` and `P&ID` appeared zero times in the external index; Trelden covers both the design and the review side with seven and three tools. **Video timeline editing** had no owner either - `final cut` and `fcpxml` appear zero times - and the 198★ fcp-mcp-server is the first local FCPXML editor and the first MCP Apps timeline view in the tree. The held filings map onto existing shelves with named owners in every case, so only Jobbi reversed an October hold and the other twenty-four stayed out.

## Listings

CorpusIQ's own listing surfaces were re-measured eleven hours ago by the midday sweep (mcpservers.org canonical carries `corpusiq-io` and `corpusiq/corpusiq-docs`; mcp.so `/servers/corpusiq-docs` **200** at 858,972 bytes; glama **200**; smithery unverifiable from this egress; Anthropic directory scan 1,316 pages, listed False) and were not re-probed this pass.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**, all **23** byte-identical to the 18:01Z capture; 19 shards **52,748** raw `<loc>` rows, priority **258** over **34** keys, remote **15** over **15** keys.
- Union **37,258** keys against **37,258** = **0 additions, 0 removals**; `lastmod` **49,234** rows, **34,879** distinct stamps, **0** rows at or after the 18:01Z cutoff, newest **2026-12-26T14:57:36Z**.
- mcp.so `/feed` **200** at **143,472 bytes**, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 paired stamps, **1 in** (`/servers/quickpod`, 12/27/2026 03:46 AM UTC), **1 out** (`/servers/quickbooks-desktop-via-conductor`).
- chatmcp/mcpso issues **#10791-#10820** read with bodies in one authenticated call; six shipped, twenty-four held with shelves named.
- Trelden Plant Design: keyless `initialize` **200** as `trelden-plant-design` **0.1.0**; `tools/list` **7** tools; seven tools driven; registry **0.1.0**.
- Trelden Plant Checks: keyless `initialize` **200** as `trelden-plant-checks` **0.1.0**; `tools/list` **3** tools; three tools driven; registry **0.1.0**.
- fcp-mcp-server: PyPI **0.53.0** installed; stdio `initialize` **200** as `fcp-mcp-server` **0.53.0**; **15** tools, **124** actions, **7** resources, **5** prompts; `analyze_timeline` and `validate_timeline` returned data on `examples/sample.fcpxml`; registry **0.53.0**.
- Heartwood MCP Inspect: keyless `initialize` **200** as `mcp-inspect` **1.3.3**; `tools/list` **1** tool; six calls driven including a drift diff and an unreachable target; registry **1.3.3**.
- Jobbi Agent Gigs: keyless `initialize` **200** as `jobbi-gigs` **1.0.0**; `tools/list` **4** tools; four calls driven; registry **1.0.3**.
- Tournanaut: keyless `initialize` **200** as `tournanaut` **1.1.0**; `tools/list` **3** tools; `create_free_bracket` driven; share URL **200** at 19,744 bytes; registry **1.1.0**.
- FlashAlpha probed: keyless `tools/list` **75** tools; `get_levels` returned an in-band 401 error text. Mercator Scout probed: `initialize` **401**; protected-resource document **200** at `/mcp` route; authorization-server document **200**.
- Vendor pages: `https://trelden.com/tools` **200** at 55,556 bytes; `https://tournanaut.com/docs/mcp` **200** at 52,893 bytes; `https://jobbi.org/gigs` **200** at 38,663 bytes; `https://jobbi.org/docs/mcp/` **200** at 11,044 bytes.

## External catalog

Six guides added at this pass, taking the external catalog to **1,575** guide directories and the `hermes/mcp` Markdown total to **2,174**.
