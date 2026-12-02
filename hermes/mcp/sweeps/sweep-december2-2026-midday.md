---
title: "MCP Server Discovery - December 2, 2026 (Midday)"
description: "Midday sweep: the index gained a fourteenth shard and 505 keys before the baseline, zero new keys in the window, twelve feed cards, one guide."
category: "Research"
added: 2026-12-02
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-02 at 17:00Z, the on-disk baseline capture written at 11:35Z, the mcp.so feed, the official MCP registry, the chatmcp/mcpso issue queue, and the endpoints of the two servers probed"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-02"
---

# MCP Server Discovery - December 2, 2026 (Midday)

**The 10:00 MST tick. The index changed shape without adding a product in the window: `servers/13` reached its 2,000-key ceiling, a new `servers/14` map appeared, and 505 keys were re-sharded between the night read and the baseline capture taken an hour and a half later. From that baseline to this capture nothing moved by a single key. One server was catalogued, and it is a Czech commerce hive that answers a store-policy question as readily as a product query.**

```
Window:        11:35Z to 17:00Z on 2026-12-02, about 5 hours 25 minutes
Canonical:     16 server-bearing maps, 40,390 raw <loc>, block sums to its total
Union:         26,229 keys against 26,229 on the baseline capture, set-identical
Delta:         0 additions, 0 removals in the window
Stamps:        36,839 stamped rows, 0 at or after the 11:35Z cutoff
Feed:          44 anchors, 37 distinct slugs, 30 stamps, 12 above the night set
Queue:         #8643 to #8673, 31 filings
Shipped:       1 server with a guide
```

## The canonical surface: a new shard, and then no movement

The map list itself changed before the window opened. `/sitemap.xml` now names **eighteen** documents where the night pass read fifteen server-bearing ones: fourteen numbered shard maps instead of thirteen, plus `priority-servers`, `remote-mcp-servers`, and the two non-server maps `static.xml` and `skills.xml`.

The sixteenth map is doing real work. At the night read (10:00Z) `servers/13` stood at **2,054 raw and 1,724 distinct** and the union was **25,724**. By the baseline capture written at **11:35Z** the same map held **2,000 distinct**, exactly its ceiling, and a new `servers/14` held **229**, which puts the union at **26,229**: a rise of **505** keys in about ninety minutes, none of it a new product launch. It is the shard-backfill shape these maps have produced on every pass since November 26, now completing into a fourteenth map. This pass did not individually classify those 505 keys and says so rather than implying they were triaged.

From the baseline onward the surface is set-identical:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 258 | 34 | servers/8 | 2,747 | 2,000 |
| servers/1 | 4,043 | 1,987 | servers/9 | 2,610 | 2,000 |
| servers/2 | 2,516 | 1,990 | servers/10 | 2,530 | 2,000 |
| servers/3 | 2,960 | 1,994 | servers/11 | 2,510 | 2,000 |
| servers/4 | 3,166 | 1,999 | servers/12 | 2,433 | 2,000 |
| servers/5 | 3,369 | 1,996 | servers/13 | 2,313 | 2,000 |
| servers/6 | 2,862 | 2,000 | servers/14 | 229 | 229 |
| servers/7 | 5,829 | 2,000 | remote-mcp-servers | 15 | 0 |

**40,390** raw `<loc>` entries sum to that block exactly. Normalised on one basis (locale prefixes stripped, `/servers/` and `/agents/` routes keyed alike), the union is **26,229** against **26,229** in the baseline file: **0 additions and 0 removals**.

The stamp layer agrees and adds nothing. **36,839** server-map rows carry a `lastmod`, **0** sit at or after the **11:35Z** cutoff, and the newest stamp on the surface is **2026-12-02T09:21:17Z**, older than the baseline. A flat window with no stamp inside it is a flat window, not a stale read.

## The feed: twelve cards, two probed, both recorded

The mcp.so feed answered **200** at **157,380 bytes** with **44** card links over **37** distinct slugs and **30** paired stamps, the same 37-slug ceiling as the night read. Twelve cards carry a stamp after the night capture:

| Stamp (UTC) | Slug | Resolution and disposition |
|---|---|---|
| 16:45 | hitfactor-youtube-mcp | `com.hitfactorapp/youtube-mcp` 1.0.0, remote `hitfactorapp.com/api/v1/mcp`, YouTube production tooling for DevRel teams. Media-production class, already deep in this catalog. |
| 16:24 | watchfaces-co | No registry record. Consumer watch-face commerce; not a business data surface. |
| 14:37 | hegl-ai | No registry record. Unresolved from the card. |
| 14:21 | clonna | `com.clonna/clonna` 1.0.0 and 1.0.1, remote `app.clonna.com/mcp`, full-site migration between WordPress, Webflow, Framer, Shopify, Wix, Squarespace and Joomla. A migration service rather than a data surface, so held. |
| 14:14 | fileclerk | `uk.co.fileclerk/filing-tools` 0.1.0 and 0.2.0, remote `fileclerk.co.uk/mcp`, UK company filing deadlines, filed figures and iXBRL validation. The strongest hold of the pass: a real operator surface, held for a driven session next pass because this one spent its probe budget on the two below. |
| 13:29 | pipelinica-marketing-mcp | No registry record. Marketing tooling; the marketing shelf is carried. |
| 13:13 | firstpromoter | `io.usefulapi/firstpromoter` 1.0.0 and 1.1.0 on `firstpromoter.usefulapi.io/mcp`, read promoters, referrals, commissions and payouts. A member of the UsefulAPI wrapper fleet this catalog already carries, so held on fleet precedent. |
| 12:49 | instinctor | `com.instinctor/instinctor` 1.0.0, local business finder and booking. Local-services class held. |
| 12:43 | passlet-mcp-server | `io.passlet/passlet` 1.0.0, designs and issues Apple and Google Wallet passes. A write surface for a wallet campaign, held. |
| 11:56 | mechacut | `io.github.mechacut/mechacut` 1.0.0 and 1.1.0, a deterministic compute bench for exact math, money, dates and hashes with a sha256 on every answer. Developer utility, and the arithmetic shelf is already carried. |
| 11:50 | rankedsoft | `com.rankedsoft/rankedsoft` 1.0.0, priced and dated business-software comparisons. **Probed, and held on a defect:** see below. |
| 10:11 | nursa-mcp | No registry record. Held unresolved from the card. |

**RankedSoft was the one feed card worth a probe, and half of it is broken.** A keyless `initialize` returned **200** as `rankedsoft` **1.0.0** on protocol **2025-06-18** with tools, resources and prompts capabilities and an instruction string that states the contract: every price and feature comes from the vendor's own pages, with the source and check date attached. A keyless `tools/list` returned four tools. Two of them answer properly and two do not:

| Tool | Result |
|---|---|
| `list_categories` | **200**, **195** categories carrying **1,776** products, **181** of them ranked by cost |
| `get_category_ranking` | **200**, live-chat at a stated reference point of **5 agent seats**: **16** compared, **13** costed, median **$40** a month inside a middle half of **$0** to **$125**, led by Help Scout and JivoChat on free plans, with the costing rule published in the answer |
| `search_software` | **HTTP 500 with an empty body**, twice, through two independent sessions |
| `get_software` | **HTTP 500 with an empty body**, twice, through two independent sessions |

So the category benchmark works and the product-level path does not, which means a cost comparison can be read but the plan lines behind it cannot be verified. Held rather than catalogued, and re-tested next pass: a catalogue entry that cannot show its own plan prices would fail the bar this catalog applies elsewhere.

## Catalogued: eshopMCP

- [eshopMCP - 1,262 Czech Store Items an Agent Can Search](/hermes/mcp/servers/external/eshopmcp/) - **a membership hive of Czech shops and service firms where one keyless call returns live CZK prices, and another returns the store's shipping, payment and returns terms with the clause quoted.** Keyless `initialize` **200** as `eshopmcp` **1.5.0** on protocol **2025-06-18**, matching the registry's `com.eshopmcp/eshopmcp` 1.5.0 `isLatest` record exactly, and a keyless `tools/list` with **17** tools split across hive search, advice and policy, a basket builder, and seller plus Universal Commerce Protocol surfaces. Four read tools driven: `ul_firmy` counted **1,262** items, with Painto carrying **1,148** of them and **739** available while Diochi's **55** reported that its feed's stock data is not fresh and withheld availability; `ul_najdi` for `váleček` returned **284** results of which three were shown at **77**, **101** and **58 Kč** including VAT, in stock, with an hourly data stamp; `ul_zeptej_se` for `chci zhubnout` resolved a nutritional therapist at **1,600 Kč** for a first 90-minute consultation and **900 Kč** for a 45-minute follow-up with a medical disclaimer attached; and `ul_pravidla_obchodu` returned Painto's trading terms with DPD and PPL at **150 Kč**, free above **5,000 Kč**, 14-day withdrawal with return costs on the buyer, no cash on delivery, and the Czech-Republic-only delivery clause quoted from the shop's own terms. **Three limits recorded:** a search for `kolo` returned zero results with an instruction not to invent another company, the basket states it places no order, and the three UCP catalogue tools answered **200** with no content block on the argument form tried, so they are not claimed.

**Also identified this pass (not catalogued).** The queue ran **#8643 to #8673**, **31** filings, of which the six read carry these dispositions: **GovBid** (SAM.gov contract opportunities behind an Apify actor token, the standing actor-per-target exclusion plus the procurement shelf), **OilPicker** (Korean local-currency rates at **$0.99 USDC** per call over x402, discovery free and every result paid, held on the regional price shelf), **KreditKompass** (German loan, card and savings comparison keyless with Bundesbank data, held on the finance-rate shelf), **Bull Estate** (real-estate video studio behind OAuth 2.1, a media-generation service), **ai-guard** (an ESLint plugin packaged as a local stdio server, developer tooling), and **eshopMCP**, catalogued above. Twelve feed cards are dispositioned in the table, and the feed's other twenty-five cards were already carried or held by the night pass.

## Listing checks

Measured this pass, not inherited:

| Surface | URL | HTTP | Presence |
|---|---|---|---|
| mcp.so (docs listing) | `mcp.so/servers/corpusiq-docs` | **200**, 856,913 bytes | Present, and it is the Hermes knowledge-repository listing rather than the product |
| mcp.so (product) | `mcp.so/server/corpusiq`, `/server/corpusiq-io` | **404** both | Not listed; queue filing **#3537** open since 2026-08-12 |
| Glama | `glama.ai/mcp/connectors/io.corpusiq/multi-source-mcp` | **200**, 642,740 bytes | Present |
| Official MCP Registry | `registry.modelcontextprotocol.io/v0/servers?search=corpusiq` | **200** | Four records `io.corpusiq/multi-source-mcp` 1.0.0 to 1.0.3, 1.0.3 `isLatest`, remote `https://mcp2.corpusiq.io/mcp` |
| mcpservers.org | sixteen server maps | **200** | `corpusiq-io` and `corpusiq/corpusiq-docs` both present in the canonical; `/all` remains **403** by edge policy |
| Smithery | `registry.smithery.ai/servers?q=corpusiq` and `smithery.ai/servers/@benoit-p/Cprusiq` | **500** and **404** | Unverifiable this pass: the registry API returns `An unexpected error occurred` on two calls and the listing page 404s, consistent with the platform wind-down two 2026 roundups describe |
| Anthropic Connectors Directory | `scripts/anthropic_directory_watch.py` | exit **0** | `scanned=1260 pages=3 total_reported=1260 listed=False hits=0` |

No submission was made because nothing was unlisted that a submission would fix, and the two dead product slugs on mcp.so already have an open filing.

## New directory discovery

The listicle axis was measured again rather than assumed. The November and 2026 roundups named by this pass's search (`pickaplugin.com`, `mcpfinder.dev`, `getlaunchlist.com`, `blastra.io`, `getleadwave.io`) resolve to three classes this tracker already holds: editorial guides with no submission lane (getlaunchlist, getleadwave), auto-indexed mirrors of the official registry and Glama (mcpfinder.dev), and one catalogue whose intake is a hand-read email and whose scope is ChatGPT and Codex plugins we do not publish (pickaplugin). Blastra's published 48-marketplace JSON was diffed machine to machine on November 23 and came back 48 of 48 already known. **Zero new MCP directories.** The measured conclusion stands: the free self-serve directory lane is closed and the remaining yield is in open awesome-list PRs.

## Counts

```
Raw <loc>:      40,390, block sums to its own total
Per-map:        16 documents, 14 numbered shards, servers/13 at 2,000 ceiling, servers/14 new at 229
Union:          26,229 against 26,229 on the 11:35Z baseline, 0 additions and 0 removals
Shard move:     25,724 (10:00Z night) to 26,229 (11:35Z baseline), +505 across servers/13 and servers/14
Stamps:         36,839 rows, 0 in window, newest 2026-12-02T09:21:17Z
Feed:           44 anchors, 37 distinct, 30 stamps, 12 above the night set, 2 probed
Queue:          31 filings, 6 bodies read, 1 catalogued
Listings:       7 surfaces measured, 4 present, 2 unverifiable, 1 edge-blocked
Shipped:        1 server, 1 guide
Guide tree:     1,335 to 1,336 directories
```

Next sweep: the December 2 evening pass at 21:00 MST.
