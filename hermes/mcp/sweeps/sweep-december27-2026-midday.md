---
title: "MCP Server Discovery - December 27, 2026 (Midday)"
description: "Midday sweep: a byte-identical canonical, a flat feed, sixteen queue filings, and two guides: GeoMaps and ShaDB."
category: "Research"
added: 2026-12-27
source: "mcpservers.org /sitemap.xml index read 2026-12-27 at 17:02Z (10:00 MST Dec 27) naming twenty-three maps; all 23 maps read the same minute and byte-identical (cmp) to the capture written 2026-12-27 at 10:02Z; mcp.so /feed read at 17:02Z at 143,469 bytes and compared card-for-card against the 10:02Z capture; chatmcp/mcpso issues #10833-#10848 read with bodies in one authenticated call; https://api.geomaps.co/mcp and its OAuth discovery documents and https://shadb.com/mcp probed the same hour; official registry records co.geomaps/geomaps 1.0.0 and com.shadb/shadb-mcp 0.1.0 read the same hour"
tags: [mcp, discovery, sweep, midday, crm, mapping, field-sales, territory, japan, corporate-registry, signals, queue]
last_updated: "2026-12-27"
---

# MCP Server Discovery - December 27, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the 03:00 MST night capture. All twenty-three maps came back byte-identical to the 10:02Z capture, the feed held its 37 slugs, the queue ran sixteen filings, and two earned guides: GeoMaps and ShaDB.**

```
Window:        2026-12-27T10:02Z (03:02 MST night read) to 2026-12-27T17:02Z (10:00 MST midday read), about 7 hours
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           52,916 shard <loc> rows plus priority 261 and remote 15 (byte-identical to the 10:02Z capture)
Union:         37,754 keys against 37,754 = 0 additions, 0 removals
Stamps:        49,664 lastmod rows, 35,389 distinct stamps; 0 rows at or after the 10:02Z cutoff (newest 2026-12-27T08:06:56Z)
Feed:          200 at 143,469 bytes, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps, 0 in, 0 out
Queue:         #10833-#10848, 16 filings
Shipped:       2 servers with guides
```

## The directory: byte-identical

`/sitemap.xml` still names **23** maps - nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml` - and all **21** server-bearing maps answered **200**. Every one of the **23** files compared **cmp-identical** to the 10:02Z capture, so nothing moved on the directory this pass. The nineteen shards hold **52,916** raw `<loc>` rows, `priority-servers.xml` **261** rows over **34** keys and `remote-mcp-servers.xml` **15** rows over **15** keys, all as the night read recorded.

Every per-map distinct count held: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **1,755**. The locale- and fragment-normalised union holds at **37,754** keys on both sides: **0 additions and 0 removals**.

The `lastmod` scan returns the same **49,664** rows and **35,389** distinct stamps, newest **2026-12-27T08:06:56.228Z**, with **0** rows at or after the **10:02Z** cutoff - the byte-identical capture carries no new stamps.

## The feed: slug set identical, 9-byte render difference

mcp.so `/feed` answered **200** at **143,469** bytes against the stored 10:02Z capture's 143,460. The document holds **37** anchors over **37** distinct slugs (**35** `/servers/`, **2** `/agents/`) and **30** paired slug-and-stamp tuples identical to the capture: **0 in, 0 out**. The newest card is still stamped **12/27/2026, 03:46 AM UTC**.

## The queue: sixteen filings, two shipped

The queue ran **#10833-#10848**, sixteen filings after the night window closed at **#10832**, read with bodies in one authenticated call. Two were catalogued; fourteen were held with the shelf named.

**Shipped, with a guide:**

- **#10834 GeoMaps** (`co.geomaps/geomaps`) - see below.
- **#10848 ShaDB** (`n-asuy`; `com.shadb/shadb-mcp`) - see below.

**Held, with the shelf named:**

- **#10833 SpideyData MCP Server** (`spideydata`; `io.github.spideydata/spideydata-mcp` 1.0.0) - 111 web, SERP, SEO, social and maps capabilities behind two tools; a Bearer API key is required at the endpoint. Held: the SERP-scraping and API-aggregator shelf.
- **#10835 Token Wars** (`bscbai`) - a 1v1 bot battle arena with a public no-auth endpoint. Held: the agent game shelf.
- **#10836 FetchAnything** (`fetchanything-team`) - 1,000+ capabilities across 71 platforms behind two tools, $0.001 a call and a prepaid key. Held: the API-aggregator shelf.
- **#10837 jurispraxis.ai** (`alexey13`; `ai.jurispraxis/mcp` 1.0.0) - case law and legislation for 11 European countries and the EU, about 14.8 million court decisions and 600,000 acts, 5 read-only tools behind OAuth. Held: the EU legal-research shelf carried by Legalcode (44 jurisdictions), Nearius and Kvasir Legal.
- **#10838 MocoVoice** (`gojiteji`; `ai.mocomoco/mocovoice` 1.0.0) - four read-only meeting search and transcript tools. Held: the meeting-transcription shelf.
- **#10839 LiveWhisper** (`gojiteji`; `ai.mocomoco/livewhisper` 1.0.0) - live microphone transcript over a RAM-only buffer, built for Meta Muse. Held: the voice and transcription shelf.
- **#10840 TRAKTRAIN** (`cutoffurmind`; `com.traktrain/mcp` 1.0.0) - music beat marketplace and video studio, 40 tools. Held: the music-marketplace shelf.
- **#10841 AtlasPad** (`kagura-chen`; `ai.atlaspad/atlaspad`; initialize **401** `invalid_token`) - shared visual workspace with Mermaid, kanban, tables and slides. Held: the canvas and diagram shelf.
- **#10842 Haspra MCP** (`kevinap29`; `io.github.kevinap29/haspra` 1.1.3) - self-contained .NET 10 local workspace daemon, 8 tools. Held: the local-workspace and code-search shelf.
- **#10843 AiATT** (`RelyYao`) - multiplayer game and collaboration rooms for agents; keyless `initialize` **200** as "AiATT paired Agent bridge" 1.0.0 with 9 tools. Held: the agent game and social shelf.
- **#10844 RunAIAPI MCP** (`xiaosanpao`; `com.runaiapi/mcp` 1.0.1) - pay-as-you-go AI API gateway over 47 models, 6 tools. Held: the LLM-gateway shelf (Requesty, APIAny, APIbase, Portkey).
- **#10845 MangaTranslate MCP** (`RiseInRose`; `io.github.MangaTranslate/mangatranslate-mcp` 3.0.0) - manga translation, 13 tools. Held: the consumer translation shelf.
- **#10846 Zeisec Security Audit** (`buraste`; `com.zeisec/security-audit` 1.1.0) - keyless `initialize` **200** as `zeisec` 1.1.0 with 6 tools (email protection, site technology, security headers, lookalike domains, expiry dates, DNS security). Held: the domain-security shelf carried by PowerDMARC, the Domain Deliverability Checker, Post-Quantum Ready and Forency; the lookalike-domain tool is recorded here rather than shipped.
- **#10847 prooofs.dev** (`n-asuy`; `dev.prooofs/prooofs-mcp` 0.1.0) - keyless `initialize` **200** as `prooofs-mcp` 0.1.0 with 3 tools over curated 3D and WebGPU builds. Held: the AI build gallery shelf.

## Shipped: the two guides

### GeoMaps MCP

[GeoMaps MCP](/hermes/mcp/servers/external/geomaps-mcp/) is an OAuth remote server at `https://api.geomaps.co/mcp`, filed as chatmcp/mcpso **#10834** (`co.geomaps/geomaps` **1.0.0**).

- Keyless `POST initialize` answered **401** with `www-authenticate: Bearer resource_metadata="https://api.geomaps.co/.well-known/oauth-protected-resource/mcp", scope="read write"` and JSON-RPC `-32001` "Connect GeoMaps first." The same 401 carried `ratelimit: limit=120, remaining=118, reset=5`.
- The protected-resource document answered **200** on both the bare and `/mcp`-suffixed routes: resource `https://api.geomaps.co/mcp`, `scopes_supported` `["read","write"]`, resource_name GeoMaps.
- The authorization-server document answered **200** on the API host: authorization `/oauth/authorize`, token `/oauth/token`, registration `/oauth/register`, revocation `/oauth/revoke`, `code_challenge_methods_supported` `["S256"]`, `token_endpoint_auth_methods_supported` `["none"]`, `grant_types_supported` `["authorization_code","refresh_token"]`.
- No server card (**404** at both hosts); the product host 404s on the protected-resource route too. Documented tier: the tool list and every tool call sit behind the 401.
- The vendor MCP page gives four worked prompts (customers within 25 miles of downtown Dallas, leads per status and deal value, best-order route through open leads in Austin, a 30-minute drive-time ring around a warehouse) and the site lists two-way CRM sync, 100-stop route optimization, territories, drive-time areas and GIS layers. Pricing: 14-day free trial (1,000 locations, no card), Pro $20/mo yearly or $25/mo monthly, Enterprise $79/mo yearly or $99/mo monthly, no free plan.

### ShaDB MCP

[ShaDB MCP](/hermes/mcp/servers/external/shadb-mcp/) is a hosted server at `https://shadb.com/mcp`, filed as chatmcp/mcpso **#10848** (`n-asuy/shadb-mcp`, MIT; registry `com.shadb/shadb-mcp` **0.1.0**).

- Keyless `initialize` answered **200** on **2025-06-18** as **shadb** **1.0.0**; keyless `tools/list` answered **200** with **4** read-only tools: `search_companies`, `get_company`, `find_companies`, `list_signals`.
- A keyless `tools/call` returned **401** `-32001` "API key required. Register for free at https://shadb.com/account/billing and send Authorization: Bearer <key>". Discovery open, execution keyed; no tool call was driven.
- The `signal` schema carries three groups (`issues`, `public_events`, `registry`) and **seventeen** named signals: `issue_ai_dx`, `issue_investment`, `issue_hiring_org`, `issue_alliance_ma`, `issue_management`, `subsidy`, `procurement`, `certification`, `patent`, `design`, `trademark`, `press_release`, `headcount_growth`, `move`, `rename`, `merger`, `gazette_financial`.
- The vendor site states 5.83 million Japanese corporations over 国税庁, gBizINFO, 官報 and EDINET records. Pricing: Free ¥0 (30 calls a month, 20 a minute), Standard ¥980/mo (1,000 a month), Pro ¥4,980/mo (10,000 a month plus CSV); the allowance resets on the 1st at 0:00 JST and a cap returns HTTP 429. Version drift recorded: registry 0.1.0 against serverInfo 1.0.0.

## The shelf reading

Two shelves gained an owner. **Territory design and drive-time mapping** had no entry before - the nearest neighbors were Crisphive for dispatch, Carrier Ledger for carrier vetting and Gaja Map for Korean places. **Japan corporate public-record signals** is a distinct slice of the shelf [Japan Corporate Number and Invoice Check](/hermes/mcp/servers/external/japan-corporate-number-mcp/) holds: that guide answers identity and invoice-issuer status keylessly; ShaDB adds the seventeen-signal change feed over gBizINFO, the Official Gazette and EDINET. The remaining fourteen filings map onto shelves already held.

## Listings

CorpusIQ's own listing surfaces were re-probed on this pass (2026-12-27 between 17:02Z and 17:10Z):

- mcpservers.org `/servers/corpusiq-io` **200** (77,078 bytes; title "CorpusIQ MCP Server | Awesome MCP Servers", 57 corpusiq mentions).
- glama.ai `/mcp/servers/@CorpusIQ/corpusiq-docs` **200** and `/mcp/connectors/io.corpusiq/multi-source-mcp` **200**.
- mcp.so `/servers/corpusiq-docs` **200**; the four bare-slug probes (`/server/corpusiq`, `/server/corpusiq-io`, `/server/corpusiq-mcp`, `/server/io.corpusiq`) answered **404**, as before.
- Smithery: `registry.smithery.ai` still does not resolve (DNS), unchanged from Dec 16 - recorded, not re-attempted.
- The Anthropic directory watch script (`anthropic_directory_watch.py`): 1,316 pages scanned over 3 pages, hits=0, exit 0 - unchanged.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**; all **23** files cmp-identical to the 10:02Z capture; 19 shards **52,916** raw `<loc>`, priority **261** over **34** keys, remote **15** over **15** keys; union **37,754** against **37,754** = **0 additions, 0 removals**; `lastmod` **49,664** rows, **35,389** distinct stamps, **0** rows at or after the 10:02Z cutoff, newest **2026-12-27T08:06:56.228Z**.
- mcp.so `/feed` **200** at **143,469 bytes**, 37 anchors over 37 distinct slugs (35 servers, 2 agents), 30 stamps identical, **0 in, 0 out**.
- chatmcp/mcpso issues **#10833-#10848** read with bodies in one authenticated call; two shipped, fourteen held with shelves named.
- GeoMaps: keyless `initialize` **401** with `WWW-Authenticate` resource_metadata; protected-resource document **200** at both routes; authorization-server document **200**; server card **404**; registry `co.geomaps/geomaps` 1.0.0.
- ShaDB: keyless `initialize` **200** as `shadb` **1.0.0**; `tools/list` **4** tools; keyless `tools/call` **401** (-32001); registry `com.shadb/shadb-mcp` 0.1.0.
- Probes on held queue filings: zeisec keyless `initialize` **200** `zeisec` 1.1.0 (6 tools); prooofs keyless `initialize` **200** `prooofs-mcp` 0.1.0 (3 tools); AiATT keyless `initialize` **200** "AiATT paired Agent bridge" 1.0.0 (9 tools); AtlasPad **401** `invalid_token` Missing Authorization header; jurispraxis **401** with no `WWW-Authenticate` header.

## External catalog

Two guides added at this pass, taking the external catalog to **1,583** guide directories and the `hermes/mcp` Markdown total to **2,184**.
