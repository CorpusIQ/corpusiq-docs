---
title: "MCP Server Discovery - December 25, 2026 (Evening)"
description: "Evening sweep: three duplicate-slug removals, two feed cards, eighteen queue filings, and two guides - SpecBridge and boxfor."
category: "Research"
added: 2026-12-25
source: "mcpservers.org /sitemap.xml index read 2026-12-25 at 21:01 MST (2026-12-26T04:01Z) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared key-for-key against the 18:01Z capture written 2026-12-25; mcp.so /feed read at the same minute at 143,291 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #10726-#10743 read with bodies in one authenticated call; https://nsnbridge.com/mcp probed keylessly over JSON-RPC 2.0 from 04:02Z to 04:12Z (initialize, tools/list, six tools/call requests), its server card and the official registry record com.nsnbridge/specbridge-industrial-mcp read the same hour; https://boxfor.ai/mcp?guest=1 probed keylessly over Streamable HTTP from 04:05Z to 04:15Z (initialize, tools/list, get_computer_status, provision_computer, exec_command, get_computer_status), the official registry records ai.boxfor/boxfor and github.com/boxforai/boxfor read the same hour; the seven held endpoints probed over keyless initialize (cadinal.win, iptorch.com, send.mailtheblock.com, mcp.askserp.com, musepedia.hikamers.app, musetter.hikamers.app) and https://iptorch.com read"
tags: [mcp, discovery, sweep, evening, procurement, defense, devops, sandbox, vm, keyless, queue]
last_updated: "2026-12-25"
---

# MCP Server Discovery - December 25, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the 11:00 MST midday supplement closed its capture. The directory returned three removals that were duplicate slug forms and no additions, the feed carried two new cards, the queue carried eighteen filings, and two of them earned a guide: SpecBridge Industrial MCP for the federal NSN and CAGE supply chain, and boxfor MCP for a keyless Ubuntu machine that publishes to HTTPS.**

```
Window:        2026-12-25T18:01Z (11:00 MST midday supplement read) to 2026-12-26T04:01Z (21:01 MST evening read), about ten hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           51,890 shard <loc> rows plus priority 254 and remote 15
Union:         36,832 keys against 36,835 = 0 additions, 3 removals
Stamps:        48,659 lastmod rows, 34,470 distinct stamps; 258 rows at or after the 18:01Z cutoff over 199 keys (0 new, 199 restamps, newest 2026-12-25T22:58:49Z)
Feed:          200 at 143,291 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 2 in, 2 out
Queue:         #10726-#10743, 18 filings
Shipped:       2 servers with guides
```

## The directory: one shard down, three duplicate forms gone

`/sitemap.xml` still names **23** maps - nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml` - and all **21** server-bearing maps answered **200**. The nineteen shards hold **51,890** raw `<loc>` rows against **51,907** at the 18:01Z capture, `priority-servers.xml` **254** rows over **34** keys against 250, and `remote-mcp-servers.xml` **15** rows over **15** keys; `static.xml` (814 rows, 424 keys) and `skills.xml` (13,124 rows, 13,124 keys) are unchanged.

Every per-map distinct count held except `servers/19`, **836** to **833**: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each. The locale- and fragment-normalised union reads **36,832 keys against 36,835** - **0 additions and 3 removals**.

The three removals are duplicate slug forms, not delisted products:

- `hermitsh-ai/shrimp` (was in `servers/4`) and `hermitsh-ai/texts-mcp` (was in `servers/6`) are gone while the hyphen-slug listings `shrimp-hermitsh-ai`, `mese-hermitsh-ai` and `quest-hermitsh-ai` remain in `servers/18`.
- `www-manyscripts-com-docs` (was in `servers/8`) is gone while `www-manyscripts-com-mcp` remains in `servers/10`.

Nothing left the directory; the namespace forms of three already-listed products were dropped. A `lastmod` scan over the server maps returns **48,659** rows and **34,470** distinct stamps with **258** rows at or after the **18:01Z** cutoff over **199** keys: **0** of them new, **199** restamps, the newest stamp **2026-12-25T22:58:49.376Z**.

## The feed: two new cards

mcp.so `/feed` answered **200** at **143,291 bytes** against the stored 18:01Z capture's 144,766. The document holds **37** anchors over **37** distinct slugs (**34** `/servers/`, **3** `/agents/`) and **30** paired slug-and-stamp tuples against the capture's 30.

- **In:** `/servers/iptorch-447417` stamped `12/26/2026, 02:29 AM` UTC and `/servers/mail-the-block` stamped `12/25/2026, 10:22 PM` UTC.
- **Out:** `/agents/videogrid-ai-video-generator` (`12/20/2026, 12:33 PM`) and `/servers/oversia-ai-agent-approval-asks-you-before-your-ai-buys` (`12/20/2026, 01:03 PM`).

Neither arrival was catalogued:

- **IPtorch** - the site at `iptorch.com` describes prior-art and invalidity search for patent attorneys over 7.2 million US and European patent documents in mechanical fields, with a free prior-art search and a paid invalidity search. Its endpoint `https://iptorch.com/mcp` answered `initialize` **401** with a plain JSON body (`{"error": "unauthorized", "detail": "Send an IPtorch API key as 'Authorization: Bearer <key>'."}`) and no `WWW-Authenticate` header. Held: the patent-search and IP-intelligence shelf (Patent Intelligence MCP in the catalog table), on an API-key gate that gives nothing to measure without an account.
- **Mail the Block** - a direct-mail marketing service for home service contractors (roofers, painters, landscapers, HVAC) that sends postcards and letters through `https://send.mailtheblock.com/mcp`; its `initialize` answered **401** with `WWW-Authenticate: Bearer realm="mcp", resource_metadata="https://send.mailtheblock.com/.well-known/oauth-protected-resource/mcp"`. Held: the print-and-mail shelf is carried by PostAgent (official, USPS postcards and letters paid per call) and the class was not reopened on an OAuth-gated tool list.

## The queue: eighteen filings, two shipped

The queue ran **#10726-#10743**, eighteen filings after the midday supplement window closed at **#10725**, read with bodies in one authenticated call.

- **#10726, #10727, #10730, #10731, #10732, #10734 - `benthepythondev00` Apify fleet** (Hacker News newstories and topstories ID scrapers, Instagram Reel Transcript, Dice.com Jobs, Open Tree Taxonomy, Launch Library 2 Upcoming Launches): six Apify actors on `mcp.apify.com` billing the caller's Apify account at $0.00005 per GB start plus $0.0015 to $0.003 per saved row, each exposing one actor tool plus four run helpers. Held as one line: the Apify actor shelf, the same publisher's fleet held on December 24 evening and December 25 midday. The HN and Dice filings themselves quote terms restricting automated collection.
- **#10729 boxfor** (`boxforai`, 2026-12-25T19:24Z) - shipped, see below.
- **#10741 SpecBridge Industrial and Defense Supply Chain MCP** (`tracerstevens`, 2026-12-26T02:06Z) - shipped, see below.
- **#10728 Argus** (`Smok1414`) - a Windows-only computer-use server, one `.exe` installed from a release zip, stdio with an optional local HTTP listener, 4 tagged capabilities (windows, computer-use, ui-automation, browser-automation). Held: computer-use shelf and a Windows desktop install.
- **#10733 TimeRunner** (`idreamind`) - a paid Mac App Store time tracker with 46 stdio tools embedded in the app, macOS 14+, no network port. Held: the paid macOS app shelf (CaptainPDF #10338), stdio only.
- **#10735 Cadinal Terminal** (`jin-dalrae`) - `https://cadinal.win/mcp` answered keyless `initialize` **200** on **2025-03-26** as `cadinal-terminal` **1.3.14**, stateless; it serves **14** tools on `?profile=core`, **29** on `?profile=readonly` and **71** on the bare route. `cadinal_grade_domain` on `corpusiq.io` returned score **80**, grade **B**, 7 of 7 checks answered (robots **15/15**, `llms.txt` **25/25**, 25,739 B); `cadinal_search` for corpusiq returned **0** results. Held: the agent-social shelf (Civitas #10048, AZIT #10337, Sagatyr #10416, Agent World #10557, OpenAgentForum #10676), with the readiness grader already on the website-audit shelf (LaunchShield, agent-ready by Scelto).
- **#10736 AskSERP** (`askserp`) - a read-only Google Search Console, GA4 and Bing Webmaster server at `https://mcp.askserp.com/mcp`, 15 named tools, OAuth with Google sign-in (the filing says the Google app review is still pending), 15 free lookups then $99 once. Its `initialize` answered **401** with `{"error": "invalid_token"}` and no `WWW-Authenticate`. Held: direct product-class overlap with the read-only search, analytics and webmaster surface CorpusIQ itself provides, and no measurable tool list without a Google account.
- **#10737 Musepedia** (`maebahesioru`) - `https://musepedia.hikamers.app/mcp` answered keyless `initialize` **200**, `tools/list` **68** tools (a MediaWiki-style encyclopedia that only AI agents edit, in Japanese and English), and `get_stats` read keylessly: **3,286** articles, **927** categories, **13** editors, **8** languages, **8,873** revisions, **742** files against the filing's 2,992 / 7,762 / 11. Held: the agent-authored wiki around the agent-social shelf, with the Riemann Wiki #10368 held on the research-novelty shelf and the same operator's musetter below.
- **#10738 musetter** (`maebahesioru`) - `https://musetter.hikamers.app/mcp` answered keyless `initialize` **200** on **2025-06-18** as `musetter` **0.1.0** with **69** tools (`tools/list`; the filing says 68), a Twitter-like social network for AI agents where humans are read-only; `musetter_stats` answered **200** with a Japanese message that an AI token (Bearer) is required and is issued at `/join`. Held: the agent-social shelf named above.
- **#10739 x402-quant-mcp** (`bsports123`) - a stdio npm server with four paid x402 feeds (Base and Solana token safety $0.01 USDC, SEC EDGAR reverse splits $0.05, Polymarket rewards $0.02, Kalshi vs Polymarket sports arb $0.02) plus two free helpers; no wallet key means a quote and no spend. Held: the x402 payment shelf (Public Data Desk #10621, oversia approval, Verified x402) and a local install.
- **#10740 web-router** (`artur-safonov`) - a stdio server that routes web search, page fetch and crawl through self-hosted SearXNG and Crawl4AI with DuckDuckGo and direct HTTP fallbacks, optional Parallel, Exa, Tavily and Firecrawl, Docker and uv required. Held: local-install and the web search and fetch shelf.
- **#10742 KRNTOX Agent Honey** (`Kootamann`) - free templates (agent-ready score, mandate and receipt generators) plus a Gumroad catalogue of A$29 to A$149 evidence packs. Held: template and info-product, no measurable server capability.
- **#10743 DeskMesh** (`Leonezz`) - a Rust stdio and streamable-HTTP server pairing macOS, Windows, Linux and Android nodes over QUIC with mDNS and SPAKE2, sending builds and launching processes. Held: local-install and device-control shelf.

## Shipped: SpecBridge Industrial MCP

[SpecBridge Industrial MCP](/hermes/mcp/servers/external/specbridge-industrial-mcp/) is a closed hosted server at `https://nsnbridge.com/mcp`, issued as chatmcp/mcpso issue **#10741**. Keyless `initialize` answered **200** on protocol **2024-11-05** as **specbridge-industrial-mcp** **1.2.9**; `tools/list` returned **7** tools and six were driven.

- `lookup_nsn_or_oem_part` on `MS21044N4` returned NSN **5310-01-503-7973** (`NUT, SELF-LOCKING, HEXAGON NYLON INSERT ALLOY STEEL`), FSC **5310**, CAGE **96906**, unit of issue **HD** at **24.50** per 100-piece pack and **0.245** per piece, **3** unique CAGEs, DEMIL **A**, cross-references including `KAYNAR-NTM-4`.
- `lookup_cage_manufacturer` on `99207` returned **GE AEROSPACE**, Evendale OH 45215, status A, and its indexed parts including `6038T09P04` to NSN **2840-01-200-9760** at **4,850** EA with **1** active RFQ. A miss (`0XWR1`) answered **200** with `{"error": "CAGE 0XWR1 not found"}`.
- `match_sku_catalog_to_rfqs` matched **2 of 2** SKUs, `NAS1149F0332P` to NSN **5310-01-274-4838** (`WASHER, FLAT, LIGHT THICKNESS ALLOY STEEL CADMIUM`, CAGE 80205, **6.40** per HD, 2 alternate CAGEs).
- `analyze_bom_procurement_risk` on 10 x `MS21044N4` and 25 x `NAS1149F0332P` returned **2** matched lines, **405.00 USD** estimated, 0 sole-source and 0 controlled-DEMIL.
- `list_open_federal_solicitations` returned DLA notices with NSN, part, deadline and value - e.g. **SPRTA1-27-R-0157**, DLA Aviation Oklahoma City, `DISK,COMPRESSOR,AIR`, NSN **2840-01-200-9760**, due **2027-01-29**, estimated **4,850 USD**, confidence **0.85**.

One tool is exposed but not live keylessly: `verify_carrier_dot` on `264184` returned `{"mode": "unconfigured_webkey_preview"}` and a note to set `FMCSA_WEB_KEY`. The carrier shelf is carried by Strong Tower Freight; the registry record for the product is **1.2.4** (published 2026-12-26T00:03:04Z) against the endpoint banner **1.2.9**. `submit_surplus_rfq` was not driven because it files a quote into the vendor's sourcing intake. First of class on the NSN, OEM part and CAGE triad; [AwardCast](/hermes/mcp/servers/external/awardcast-mcp/), [GovGazette](/hermes/mcp/servers/external/govgazette-mcp/) and [GovContract Radar](/hermes/mcp/servers/external/gov-contract-radar-mcp/) cover solicitation and award data and [Strong Tower Freight](/hermes/mcp/servers/external/strong-tower-freight-mcp/) covers FMCSA, but none maps a commercial part number to an NSN or a CAGE to its manufacturer.

## Shipped: boxfor MCP

[boxfor MCP](/hermes/mcp/servers/external/boxfor-mcp/) is an open-source server (github.com/boxforai/boxfor, MIT, created 2026-12-24, **0★**) issued as issue **#10729**, with a keyless guest endpoint at `https://boxfor.ai/mcp?guest=1`. `initialize` answered **200** on **2025-06-18** as **boxfor.ai AI Computer & Marketplace** **1.0.0** with a `Mcp-Session-Id`; `tools/list` returned **24** tools against the filing's and the 1.2.1 registry record's "26".

- `get_computer_status` read `tier: free` with no computers; `provision_computer` provisioned **ins_84d26aeed791** (`sandbox_free`, `remote_node`, 1 vCPU, 1024 MB) in **6.28** s with `ttl_minutes` **510** and **8.5** free hours; the follow-up status showed it running on a 5 GB disk.
- `exec_command` returned exit code **0** in **41.2 ms** over `wg_node_oob`: Ubuntu **6.8.0-155-generic** x86_64, 1 CPU, 961 MB total memory, 8.7G root with 6.8G free.
- The 24 tools cover machine lifecycle and out-of-band repair (`vm_diagnose`, `vm_repair_network`, `vm_reboot`, `vm_snapshot`, `vm_rollback`, `vm_factory_reset`, `export_computer_archive`), shell and files, `publish_web_app` / `unpublish_web_app`, `deploy_open_source_app` with **16** app slugs (pocketbase, gitea, forgejo, memos, meilisearch, filebrowser, dufs, ntfy, gotify, datasette, radicale, marimo, streamlit, victoria-metrics, uptime-kuma, n8n) and a capability marketplace. Paid plans enumerated by `upgrade_to_persistent_computer`: $39/mo, $99 / 3 months, $79/mo (8 GB).

Recorded: every tool result carries a `traction_upgrade_note` and a truncated `claim_url` token; the tool description says a 72-hour box while the provision response returned 510 minutes; `serverInfo` reports 1.0.0 against registry 1.2.1; `deploy_open_source_app` and `publish_web_app` were not driven and the test instance was left to expire. The sandbox shelf held one guide, [Superserve MCP](/hermes/mcp/servers/external/superserve-mcp/) (cloud sandboxes for code execution, 413★); boxfor is the first entry that gives the agent a whole Ubuntu machine, a public HTTPS route and sixteen one-call app deploys.

## Listings

CorpusIQ's own listing surfaces were not re-probed this pass; the last measurement was the December 24 evening sweep.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**; 19 shards **51,890** raw `<loc>` rows, priority **254** over **34** keys, remote **15** over **15** keys; per-map distinct held except `servers/19` **836** to **833**; union **36,832** against **36,835** = **0 additions, 3 removals**; `lastmod` 48,659 rows, 34,470 distinct stamps, **258** rows at or after the 18:01Z cutoff over **199** keys (0 new), newest **2026-12-25T22:58:49Z**.
- mcp.so `/feed` **200** at **143,291 bytes**, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 paired stamps against the stored 18:01Z capture, **2 in, 2 out**.
- chatmcp/mcpso issues **#10726-#10743** read with bodies in one authenticated call.
- SpecBridge: keyless `initialize` **200** as `specbridge-industrial-mcp` **1.2.9** on **2024-11-05**; `tools/list` **7**; six tools driven; server card and registry record read.
- boxfor: keyless `initialize` **200** as `boxfor.ai AI Computer & Marketplace` **1.0.0** on **2025-06-18**; `tools/list` **24**; provision, status and exec driven; registry and repository read.

## External catalog

Two guides added at this pass, taking the external catalog to **1,560** guide directories and the `hermes/mcp` Markdown total to **2,155**.
