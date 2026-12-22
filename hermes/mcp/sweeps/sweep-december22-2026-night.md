---
title: "MCP Server Discovery - December 22, 2026 (Night)"
description: "Night sweep: a flat canonical, an unchanged feed, a 17-filing queue and two guides - Process Scout and NuclearSimulator Physics."
category: "Research"
added: 2026-12-22
source: "mcpservers.org /sitemap.xml index read 2026-12-22 at 10:01Z (03:01 MST) naming twenty-two maps; its eighteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 35,257-key capture written 2026-12-22 at 04:01Z; mcp.so /feed read at 10:01Z at 143,491 bytes and diffed against the 04:01Z capture; chatmcp/mcpso issues #10455-#10471 read with bodies in one authenticated call; endpoints driven on 2026-12-22: mcp.gamilab.ai/mcp (five tools, twelve calls) and npm nuclearsim-physics-mcp 1.0.0 over stdio (nine calls), plus the vendor pages of gamilab.ai and nuclearsimulator.com/mcp"
tags: [mcp, discovery, sweep, night, business-processes, operations, physics, nuclear, reference]
last_updated: "2026-12-22"
---

# MCP Server Discovery - December 22, 2026 (Night)

**The 03:00 MST tick, about six hours after the 21:01 MST evening capture. The directory was set-identical to the key, the feed rotated nothing, and the queue ran 17 filings. Two guides came out of the window: a keyless read-only process-mapping server with a 102-process catalog, and an MIT-licensed local nuclear-effects physics reference.**

```
Window:        2026-12-22T04:01Z (21:01 MST evening capture) to 2026-12-22T10:01Z (03:01 MST night read), about 6 hours
Documents:     22 maps named, 20 server-bearing all 200 (18 shards, priority, remote)
Raw:           50,675 shard <loc> rows plus priority 239 and remote 15
Union:         35,257 locale- and fragment-normalised keys against 35,257 = 0 additions, 0 removals
Stamps:        47,130 lastmod rows, 32,865 distinct stamps; 0 rows at or after the 04:01Z cutoff (newest 2026-12-22T03:59:43.521Z)
Feed:          200 at 143,491 bytes, 37 anchors over 37 distinct slugs (32 servers, 5 agents), 30 stamps, 0 in, 0 out
Queue:         #10455-#10471, 17 filings (all issues)
Shipped:       2 servers with guides
```

## The directory: flat to the key, the raw count and the forms

`/sitemap.xml` names **22** maps, of which **20** are server-bearing: eighteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. The eighteen shards returned **50,675** raw `<loc>` rows, the same count as the 04:01Z capture; `priority-servers.xml` carried **239** raw entries over **34** distinct keys and `remote-mcp-servers.xml` **15** rows over **1** key.

Every per-map distinct count held against the 04:01Z capture: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/17` **2,000** each and `servers/18` **1,257**. The locale- and fragment-normalised union read **35,257** against **35,257**: **0 additions and 0 removals**.

The only movement was URL form: **7** raw keys were added and **6** removed, all fragment variants (`%23readme`, `%23mcp`, `%23shotpipe-mcp` and similar) on slugs that stay in the union; one existing slug (`orca-skills`) gained a second fragment-form key. Under `%23` normalisation the set is identical.

A `lastmod` scan over the eighteen server maps returned **47,130** rows and **32,865** distinct stamp strings, the same signature as the evening read, with **0** rows at or after the **04:01Z** cutoff; the newest stamp on any map was **2026-12-22T03:59:43.521Z**.

## The feed: unchanged

mcp.so `/feed` answered **200** at **143,491 bytes** (was 143,493), with **37** card links over **37** distinct slugs (**32** `/servers/` and **5** `/agents/`) and **30** stamps. Against the stored 04:01Z capture, **0** slugs are new and **0** rotated off; the two-byte size difference is a render artefact.

## The queue: 17 filings, two shipped

The queue ran **#10455 to #10471**, **17** filings, all issues, no gap in the numbering, all read with bodies in one authenticated call. Two were driven to guides: **Process Scout #10455** and **NuclearSimulator Physics MCP #10470**. The other 15 are held, with the shelf named, at the end of this page.

## Shipped: Process Scout, 102 business processes mapped through chat

[Process Scout MCP](/hermes/mcp/servers/external/process-scout-mcp/) at `https://mcp.gamilab.ai/mcp` answered a keyless `initialize` **200** on protocol **2025-03-26** as `company-process-map` (title Process Scout) **1.0.0**, stateless, with **5** tools all annotated read-only. Driven keyless: `list_process_areas` with `include_processes: true` returned **8** areas and **102** processes (catalog v1.8.0); `diagnose_company_processes` with no answers returned its five questions and with five answers for an 18-person B2B marketing agency returned **0.4% documented** with **2** traces spotted (Closing sales and payment, Client invoicing) and **Finance and Accounting** as the main bottleneck area; `get_process_guide` returned the Client invoicing entry and a clean `isError` with the five closest ids for an unknown id; `draft_team_process_message` returned a copy-paste draft with a "Draft only: nothing was sent" footer; `get_privacy_and_data_policy` stated the telemetry list. Registry `ai.gamilab/process-scout` **1.0.0**, published **2026-12-06T18:31:00Z**.

## Shipped: NuclearSimulator Physics MCP, offline Glasstone and Dolan scaling

[NuclearSimulator Physics MCP](/hermes/mcp/servers/external/nuclearsim-physics-mcp/) is an MIT-licensed local stdio npm package (`nuclearsim-physics-mcp` **1.0.0**, Node.js 20+), installed and driven this pass: `initialize` answered on protocol **2025-06-18** as `nuclearsim-physics-mcp` **1.0.0** with **4** tools, **2** resources and **1** prompt. Driven: `calculate_blast_effects` at 15 kt airburst returned fireball **266 m**, 5 psi **1.65 km**, thermal **1.84 km**, cloud top **6.60 km**; at 1000 kt surface fireball **1.27 km**, 5 psi **4.65 km**, thermal **12.3 km**; a negative yield rejected with `isError: true`; `compare_yields` put Tsar Bomba at **13.08x** the 5 psi radius and **26.028x** the thermal radius of Little Boy at **3333.333x** the yield; `lookup_historical_device` listed all **12** devices and refused an unknown slug cleanly; `list_reference_locations` returned **36** locations (25 cities, 11 historical sites). Registry `io.github.kstling/nuclearsim-physics-mcp` **1.0.0**, published **2026-12-22T09:24:56Z**.

## Held from the queue, with the shelf named

- **Mirtung B2B Intel / Growth Sales / SEO Media #10456-#10458**: three local stdio npm packages from one author (miltung), each **5** tools, backed by 256MB HTTP-only Apify Actors and pointing at an Apify profile (`apify.com/mirtung`); all three npm packages answered **200**; held on the Apify-actor transport shelf as one vendor fleet.
- **Sinkto.Link #10459**: `initialize` **401** with `WWW-Authenticate` resource metadata at `https://www.sinkto.link/api/mcp` and an 11-tool URL-shortener, QR-code and click-analytics listing; held on the short-link shelf carried by [Flyn URL Shortener MCP](/hermes/mcp/servers/external/flyn-mcp/) and [Linkly MCP](/hermes/mcp/servers/external/linkly-mcp/).
- **MeeAww #10460**: `initialize` **401** with resource metadata at `https://mcp.meeaww.ai/mcp`; AI video and image studio; held on the AI video and image generation shelf.
- **Davinci3D #10461**: local stdio Blender 5.2 LTS add-on with typed millimetre commands on macOS Apple Silicon only; GitHub responded **200**; held on the platform-bound shelf (Blender 5.2 LTS and Apple Silicon only, not drivable from this host).
- **Xianshe Auto-Earn #10462**: local Node stdio server that rents out idle GPUs and Macs for CNY payouts; GitHub responded **200**; held on the GPU compute marketplace shelf carried by [GPU Cloud Prices MCP](/hermes/mcp/servers/external/united-compute-gpu-prices-mcp/), [GPUFinder MCP](/hermes/mcp/servers/external/gpufinder-mcp/) and [CoreHu GPU Cloud MCP](/hermes/mcp/servers/external/corehu-gpu-cloud-mcp/).
- **Faktuma #10463**: keyless `initialize` **200** at `https://faktuma.com/mcp` on protocol **2025-06-18** as `faktuma` **1.0.0** with **1** tool, `create_invoice` (invoice, quote, estimate or receipt as PDF, with a Swiss QR-bill or EPC QR code when an IBAN is supplied); held on the invoice shelf carried by [Pocket Invoice MCP](/hermes/mcp/servers/external/pocket-invoice-mcp/).
- **ChannelSync Master #10464**: `initialize` **401** with resource metadata at `https://channelsyncmaster.com/mcp`; multi-channel inventory and order sync for Amazon, Shopify and eBay sellers; held on the e-commerce operations shelf carried by [ShopSynch MCP](/hermes/mcp/servers/external/shopsynch-mcp/).
- **Yarrow Eastern Metaphysics #10465**: keyless `initialize` **200** at `https://www.yarrow.life/api/mcp` on protocol **2025-03-26** as `yarrow-metaphysics` **2.2.0**, **13** tools (**11** free deterministic engines, 2 OAuth); held on the astrology shelf carried by BaZi Brief (#10446), Ascendant Chart (#10268) and the xuanseal-bazi-mcp hold.
- **PostNext #10466**: `initialize` **401** with resource metadata at `https://mcp.postnext.io/api`; social media scheduling over X, Instagram, LinkedIn, Threads and TikTok; held on the social scheduling shelf carried by [SocialBu MCP](/hermes/mcp/servers/external/socialbu-mcp/) and [OmniSocials MCP](/hermes/mcp/servers/external/omnisocials-mcp/).
- **Sajel #10467**: `initialize` **401** with `resource_metadata` and scope `mcp:read mcp:write` at `https://api.sajel.om/mcp`; no-code works platform (boards, records, views, forms, apps, automations) in English and Arabic with 28 tools; held on the no-code workspace shelf carried by Quintadb and the Airtable surface.
- **Lift Agent #10468**: `initialize` **401** with resource metadata at `https://anyworkout.flavrapps.com/mcp`; workout planner and gym log; held on the consumer fitness shelf (Seto Coach, Rutin, MyGymDesk, MoveKit).
- **igel-mcp #10469**: local read-only server for IGEL UMS and IGEL OS 12 thin-client fleets, Windows installer or uv tool, needs access to the UMS database; GitHub responded **200**; held as platform-bound (requires an IGEL UMS estate) and the first thin-client fleet entry in the tree would need that estate to drive.
- **DesignPod #10471**: local stdio design canvas server (BYOK, Node.js 20+); GitHub responded **200**; held on the design shelf.

## Listings

CorpusIQ's own presence, re-probed this pass: **mcpservers.org** both detail pages answered **403** with the Cloudflare interstitial (edge policy; our mirror is freshly stamped in the canonical); **mcp.so** `/servers/corpusiq-docs` answered **200** at 859,360 bytes (176 mentions), `/server/corpusiq` **404**; **glama.ai** `/mcp/servers/CorpusIQ/corpusiq-docs` **200** at 192,553 bytes (219 mentions); the **Smithery** registry host did not resolve at this pass; the **Official Registry** carries `io.corpusiq/multi-source-mcp` **1.0.3** `isLatest`.

## External catalog

Two guides added at this pass, taking the external catalog to **1,530** guide directories and the `hermes/mcp` Markdown total to **2,111**.
