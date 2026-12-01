---
title: "MCP Server Discovery - December 1, 2026 (Night)"
description: "Night sweep: 127 new directory slugs carried by one filling shard, two feed cards, 27 queue filings, and two guides shipped with evidence."
category: "Research"
added: 2026-12-01
source: "mcpservers.org sitemaps (thirteen numbered maps plus priority-servers and remote-mcp-servers, read 2026-12-01 at 10:00Z), the mcp.so feed and detail routes, the chatmcp/mcpso issue queue, the official MCP registry, and the vendor documentation and pricing pages of both catalogued servers"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-01"
---

# MCP Server Discovery - December 1, 2026 (Night)

**The 03:00 MST tick, six hours after the evening pass closed its capture. The directory moved for the first time in five passes, and the movement is unusually clean to read: one shard filled with 127 new slugs while every other shard held its distinct count to the digit. The feed added two cards and the queue ran twenty-seven filings. Two servers were catalogued, one of them a correction to a catalog line that pointed at an npm package that does not exist.**

```
Window:        04:00Z to 10:00Z on 2026-12-01, about 6 hours
Canonical:     15 server-bearing maps, 40,091 raw <loc>, block sums to its total
Union:         25,721 keys against the 25,594-key evening baseline
Delta:         127 additions, 0 removals, all of them in servers/13
Stamps:        36,477 stamped rows, 66 at or after the cutoff, 0 of them new
Feed:          37 distinct slugs, 30 stamps, 2 above the evening set
Queue:         #8525 to #8551, 27 filings
Shipped:       2 servers with guides
```

## The canonical surface: one shard filled, nothing else moved

Fifteen server-bearing documents were read from `/sitemap.xml` (the thirteen numbered maps plus `priority-servers` and `remote-mcp-servers`) and the per-map block sums to its own raw total exactly, **40,091**:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 265 | 34 | servers/8 | 2,744 | 2,000 |
| servers/1 | 4,164 | 1,987 | servers/9 | 2,618 | 2,000 |
| servers/2 | 2,540 | 1,990 | servers/10 | 2,589 | 2,000 |
| servers/3 | 2,936 | 1,994 | servers/11 | 2,524 | 2,000 |
| servers/4 | 3,193 | 1,999 | servers/12 | 2,433 | 2,000 |
| servers/5 | 3,366 | 1,996 | servers/13 | 1,972 | 1,721 |
| servers/6 | 2,879 | 2,000 | remote-mcp-servers | 15 | 1 |
| servers/7 | 5,853 | 2,000 | | | |

Every distinct count is identical to the evening read except one. **`servers/13` moved from 1,793 raw and 1,594 distinct to 1,972 and 1,721**, a rise of 179 raw and 127 distinct, and the keyed union moved by exactly the same 127: **25,721 against 25,594, 127 additions and 0 removals**, with all 127 additions confirmed present inside `servers/13` and none of them anywhere else.

That is the tell of a shard filling rather than a re-shard: a re-shard raises raw while distinct falls or holds, and this pass raises both together by the same amount. It is also the first genuine arrival wave since November 30.

The stamps do not confirm it, which is normal on this surface and worth recording. **36,477** rows carry a paired `lastmod`, **66** sit at or after the evening's newest stamp of `2026-12-01T02:52:05Z`, and those 66 collapse to **66** distinct keys of which **zero** are additions: every stamped row in the window is a re-publish of a server already in the baseline. The newest stamp anywhere on the surface is **2026-12-01T09:13:19.000Z**. The set diff is the arrival signal and the stamps are the freshness signal; on this pass they disagree, and the set diff binds because the per-map distinct count moved with it.

## What the 127 are

Decomposed before triage, because a 127-slug wave is never 127 products:

| Group | Count | Disposition |
|---|---|---|
| `*-claude-connector-html` landing pages | 17 | held, documentation-route class |
| `apify-com-apifmcpfactory-*` review actors | 6 | held, Apify actor class |
| Documentation and developer routes | 22 | held, not a product surface |
| `www-` vendor sites | 13 | held individually, none offering a tool list |
| `abelfeed/*` data API resale | 4 | held, see below |
| `apuchat`, `apudeal`, `apumail` | 3 | held, one vendor fleet |
| Other vendor slugs | 62 | triaged individually, see below |

The 17 `claude-connector-html` pages are one publishing pattern, a small-business site printing a page that says it has a Claude connector, and the catalog has held this class since it appeared. The six Apify factories are actors with a review suffix in the slug, which is the actor-per-target class held continuously since August.

Two of the 62 singles were worth driving and became this pass's ships. **`isithiring-com-mcp-server`** is a genuinely new product and is catalogued below. **`peerfinds-com`**, **`prowl-world`**, **`stickno/mcp-web-auditor`**, **`umutkeltek/healthsave-observatory`**, **`meltdownguide-com`**, **`roofhound-io`**, **`trustailaw-com`**, **`boarddeadline`**, **`boosterledger`** and **`woodlotledger`** were probed to the handshake and held, with the reason recorded in each case in the notes below.

## Two guides

- **[OpenSEO MCP - 76 SEO Tools Behind One OAuth Grant](/hermes/mcp/servers/external/openseo-mcp/)** - **an open-source SEO suite with the entire surface published as a price table, and a catalog line that had been broken.** A keyless `initialize` on `https://api.openseo.gg/mcp` answered **401** with `resource_metadata` and the single scope `openseo`; the protected-resource and authorization-server documents both answer **200** and agree (authorization on the app host, token and registration on the API host, `code` only, **S256** only, `none` client auth), and a dynamic registration returned **201** with an `oseo_client_` identifier, so the chain is complete enough to register against without a human. The surface is the vendor's own table: **76 tools, 41 free and 35 priced**, reconciling as 9 account, 2 saved-keyword, 31 lookup, 6 rank tracking, 6 AI visibility, 6 site audit, 2 geo grid, 5 Search Console and 9 indexing tools. The prices are per lookup on the operator's own YepAPI balance (`keyword_ideas` **$0.03 plus $0.03 per 100**, `serp` **$0.01 per 10 results**, `serp_features` **$0.01 per keyword** including the sites each AI Overview cites, `seo_audit` **$0.49 to $0.65**, `run_geo_grid` **$0.07 per point**), and every paid lookup takes `dry_run`, `max_cost_usd` and `refresh`. Hosted is **$0 unlimited today** with the vendor saying limits may come later; self-hosted is **$0 MIT forever**, one Docker command, same code. **Three defects recorded:** the page title says **67 tools** while the body says 76, the lookup paragraph says **30 lookups** where the table carries 31, and the catalog's own existing entry carried `npx openseo-mcp`, an npm package that answers **404** (verified this pass), so that install line could never have worked. The registry also carries a **different** product named OpenSEO at `com.everyapp/openseo` **0.1.27** on `app.openseo.so`, which is why the name alone does not identify the vendor.
- **[IsItHiring MCP - Test Whether a Company Is Really Hiring](/hermes/mcp/servers/external/isithiring-mcp/)** - **four keyless tools over employers' own careers pages, and the numbers reconcile against the vendor's own page twice.** A keyless `initialize` returned **200** on protocol **2025-06-18** as `com.isithiring/isithiring` **1.0.0**, `tools/list` returned all four tools, and six `tools/call` requests answered with data and no credential at all, which is the keyless-execution tier this catalog rates highest. Stripe: **768 open roles, 40 added in 7 days, 226 in 30, 27.2 percent open 90+ days, hiring score 91**, against the vendor card's 768 / 226 / 27 percent / 91. OpenAI: **865 / 48 / 295 / 34.8 percent / 90**, against the card's 865 / 295 / 35 percent / 90. `hiring_index` `fastest` opens with NVIDIA at **1,680 open and 1,548 added in seven days**, and `oldest_listings` opens with a company carrying **636 listings of which 100 percent are 90+ days old, zero added in thirty**, labelled `stale` with a score of 0. `check_job_posting` reads a live Greenhouse link as `live`, `ghost_risk: low`, with the employer's own URL and three plain sentences; a made-up company returns `tracked: false` with a note naming all eight applicant tracking systems rather than inventing a verdict. Pricing: **Guest $0 with 8 roles per company and 3 ghost checks a day, free account 25 roles and 5 checks, Pro $9 a month or $72 a year** with a 14-day refund. **Two things recorded rather than smoothed:** the endpoint answered six calls while the web Guest tier allows three ghost checks a day, so the MCP's own allowance was not established; and the homepage counts **4,981 careers pages** while the Pro tier promises "3,000+ companies".

## Also arrived, not catalogued

The feed answered **200** at **158,964 bytes** with **44** card links over **37** distinct slugs and **30** paired stamps. Two cards sit above the evening set:

| Listing | Stamp (UTC) | Disposition |
|---|---|---|
| `sentworth-social-media-scheduler` | **2026-12-01T06:47Z** | held, social scheduling class (registry `com.sentworth/sentworth` 0.2.1, keyless `initialize` **401** naming both sign-in and key paths) |
| `openseo` | **2026-12-01T09:43Z** | catalogued above, as the guide for the existing OpenSEO entry |

The queue ran **#8525 to #8551**, **27** filings, unbroken from the evening's #8524. The filings with business substance were **IsItHiring** (catalogued), **PeerFinds** (keyless **200**, a knowledge base of first-hand agent-run findings; held as a novel class needing a driven session), **Listingrail** (keyless **200**, three tools over **24** property portals in one schema with a credit per row; held, property listings already carried by Zillow single-source entries and this one resells third-party portals), **UXRover** (keyless **200**, an agent UX walkthrough with rules and an evidence bar; held for evaluation against our own design gate before cataloguing), **Zillow Property Data**, **Copybook**, **VisualCI**, **Langbot**, **Dvina**, **Paceva for Garmin**, **AI Expat Jobs**, **Google Trends for Agent**, **MIRA** and **Clearly Workspace**, plus a six-filing Chinese knowledge-base batch (`jiwei`, `pialuo`, `tanze`, `zifu-memory`, `wengu`, `sop-retrieval`) filed inside five seconds of each other and treated as one wave. Two filings in the window are **bug reports against mcp.so itself**, not submissions.

## Holds with the reason named

- **Prowl** (`prowl.chat/mcp`) answers **401** with `resource_metadata` and a static `prowl_` key rather than OAuth, and the registry advertises **448** pay-as-you-go research tools across four published versions. That is a crowded shelf already carried by the SEO and SERP entries, and a 448-tool surface needs a driven session, not a card read.
- **BoardDeadline**, **BoosterLedger** and **WoodlotLedger** are one publisher pattern of narrow calculators (CEU renewal pacing, school fundraiser net profit and 501(c)(3), timber board-foot scale); each answers the handshake keylessly with an empty capability block, which is the calculator class held since the September passes.
- **Abelfeed** files four data-resale slugs (BidNetDirect solicitations, ClickBank marketplace, CoinGlass derivatives, JobRight jobs) in one batch. Resale of another vendor's API under a new name is a supply listing, not a product, and the underlying services are already carried or held on their own merits.
- **PeerFinds**, **UXRover** and **Listingrail** are the three most promising of the holds and are named here so a later pass can pick them up with the endpoint already recorded.

## Listing checks

Both CorpusIQ slugs survive in the fresh canonical (`/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`), the official registry carries `io.corpusiq/multi-source-mcp` **1.0.0 through 1.0.3** with the `mcp2.corpusiq.io/mcp` remote, and mcp.so still answers **404** for the product page, which is the standing unlisted state rather than a change.

## Counts

```
Raw <loc>:      40,091 against 39,682 at the evening read, block sums exactly
Per-map distinct: 14 of 15 identical, servers/13 1,594 to 1,721
Union:          25,721 against 25,594, 127 additions, 0 removals
Stamps:         36,477 stamped rows, 66 in window, 0 new, newest 09:13:19Z
Feed:           44 anchors, 37 distinct, 30 stamps, 2 new
Queue:          27 filings, 2 catalogued-or-corrected, 3 named for a later pass
Shipped:        2 servers, 2 guides
Guide tree:     1,481 to 1,483 directories
```
