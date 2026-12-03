---
title: "MCP Server Discovery - December 3, 2026 (Midday)"
description: "Midday sweep: a raw count that fell five while the key set rose five, a 12:41Z restamp cohort, six fresh feed cards and thirty queue filings, with two servers catalogued."
category: "Research"
added: 2026-12-03
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-03 at 17:05Z, the mcp.so /feed read the same hour, the chatmcp/mcpso issue queue #8738 to #8767, the official MCP registry, and keyless endpoints of RendReal Print Shop and After All Taxes with ten tools driven across them plus one refused call each"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-03"
---

# MCP Server Discovery - December 3, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the night pass closed its capture. The directory lost five raw entries and gained five keys in the same window, the bulk of the arrivals were canonical slugs for cards the previous pass had already dispositioned, and the material worth a guide came from the feed and the queue: a print shop that quotes real jobs in the chat, and a keyless 2026 paycheck calculator whose arithmetic reproduces to the cent.**

```
Window:        10:01Z on 2026-12-03 to 17:05Z on 2026-12-03, about 7 hours
Canonical:     16 server-bearing maps, 40,695 raw <loc>, block sums to its total
Union:         26,551 keys against 26,546 at the night read
Delta:         +7 keys, 2 removals
Stamps:        226 rows at or after the 10:01Z cutoff, 102 distinct keys, 6 new
Feed:          37 cards (36 servers and 1 agent), 30 stamps, 6 slugs above the night set
Queue:         #8738 to #8767, 30 filings
Shipped:       2 servers with guides
```

## The canonical surface: the raw count fell while the key set rose

`/sitemap.xml` again names **18** documents, of which **16** carry server entries: the fourteen numbered shards, `priority-servers` and `remote-mcp-servers`. The per-map block sums to its own raw total exactly, **40,695**, against **40,700** at the night read, while the keyed union moved **26,546 to 26,551**.

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 233 | 34 | servers/8 | 2,704 | 2,000 |
| servers/1 | 4,012 | 1,987 | servers/9 | 2,567 | 2,000 |
| servers/2 | 2,503 | 1,990 | servers/10 | 2,547 | 2,000 |
| servers/3 | 2,933 | 1,994 | servers/11 | 2,503 | 2,000 |
| servers/4 | 3,159 | 1,999 | servers/12 | 2,416 | 2,000 |
| servers/5 | 3,341 | 1,996 | servers/13 | 2,355 | 2,000 |
| servers/6 | 2,892 | 2,000 | servers/14 | 655 | 551 |
| servers/7 | 5,860 | 2,000 | remote-mcp-servers | 15 | 0 |

Two numbers moved in opposite directions and both are real. The raw total fell **5** because locale-form duplicates thinned inside the numbered shards, while `servers/14` filled from **617 raw and 546 distinct to 655 and 551**: raw and distinct rising together is a shard filling, not a re-shard. `priority-servers` also gave up **10** raw entries between reads without losing a distinct key.

## The seven additions, and how many are actually products

| Key | Stamp | Disposition |
|---|---|---|
| `servers/ai-search-readiness-check-mcp` | 12:41:25Z | hold: `io.rankli.www/ai-search-readiness`, AI-search readiness scoring, a shelf this catalog already carries |
| `servers/fileport-mcp` | 12:41:21Z | hold: local npm install behind `FILEPORT_API_KEY` |
| `servers/hitfactor-youtube-mcp` | 12:41:29Z | prior disposition: held on the media shelf by the December 2 midday pass |
| `servers/instinctor-mcp` | 12:41:47Z | prior disposition: held on the local-business finder shelf by the December 2 midday pass |
| `servers/pipelinica-marketing-mcp` | 12:41:40Z | prior disposition: held with the December 2 midday set |
| `servers/rankedsoft-mcp` | 12:41:52Z | prior disposition: held on a measured defect by the December 2 midday pass |
| `servers/scry-io-docs-connect` | 2026-12-02T00:25Z | documentation route, not a server product |

**Six of the seven carry a `12:41Z` stamp inside a half-minute span**, which is a restamp cohort rather than seven arrivals: four of those six are canonical slugs acquiring the `-mcp` suffix for cards the previous pass had already read and dispositioned. The net set change is therefore **zero new products** from the canonical surface, for the second pass running.

The two removals are `servers/openmortgage-thecompound-tech`, which is absent from all sixteen maps on a fresh text search, and `servers/routebase-dev-mcp-server`, whose slug text still appears twice inside a locale-form URL on `servers/6`. Neither was catalogued.

## Stamps: 226 rows, 102 keys, six genuinely new

**226** rows carry a `lastmod` at or after the **10:01Z** cutoff, collapsing to **102** distinct keys of which **six** are additions: the four prior-held cards, `ai-search-readiness-check-mcp` and `fileport-mcp`. The newest stamp on the surface is **2026-12-03T13:31:23Z** on `servers/apier-no/apier-mcp`, which is a restamp of a page already held. As on the previous four passes, the stamps date the write and the key set dates the arrival.

## The feed: six cards above the night set

The mcp.so **`/feed`** answered **200** at **156,920 bytes** with **37** card anchors (36 `/servers/` and one `/agents/` card, `blockimaigne`), **36** distinct server slugs and **30** paired stamps. Six slugs sit above the night set of **10:01Z**, and six rolled off the bottom of the card window:

| Card | Stamp | Disposition |
|---|---|---|
| `rendreal-print-shop` | 15:06Z | **catalogued below** |
| `excoris` | 15:11Z | hold: `io.github.confidentialn/excoris`, shared agent boards, encrypted vaults and an agent inbox; keyless `initialize` **401** `invalid_token` |
| `dataprius-7157df` | 14:44Z | hold: `com.dataprius/mcp` **1.1.0**, business cloud file management; keyless `initialize` **401** `invalid_token` |
| `gadget-flow` | 13:32Z | held: no registry record, unresolved from the card |
| `mam-zaklepane` | 13:18Z | held: no registry record, unresolved from the card |
| `flinger-ai` | 10:16Z | hold: `ai.flinger/mcp` **0.2.4**, website deployment; local npm install behind `FLINGER_KEY` |

The six that left the window (`bizabee-landing-page-builder`, `luxatolls-maldives-resorts`, `nursa-mcp`, `rankedsoft`, `reelfinery`, `submagic`) were each dispositioned by an earlier pass and simply aged out of the card list.

## The queue: thirty filings, one strong hold on a measured defect

The chatmcp/mcpso queue ran **#8738 to #8767**, **30** filings, pulled with bodies in one authenticated call. The pass drove one of them and it failed on substance:

**TradeCheck MCP** (`io.github.HGN-ind/tradecheck-mcp` **0.2.1**) is the strongest hold of the pass. A keyless `initialize` returned **200** on protocol 2025-06-18 and a keyless `tools/list` returned **20** deterministic tools across tariff, CBAM, sanctions, AML, export control, validation and planning packs, each priced per call from **$0.03 to $1.00** in the tool description. Driven with the filing's own free sandbox key: `cbam_scope_check` on CN **25231000** answered properly, returning **in scope** for both UK and EU, sector **CEMENT**, description **Cement clinkers**, **1.433 tCO2e per tonne** with a **10 percent** default markup, a **£50,000** UK registration threshold, effective **2026-10-16**, and a SHA-256 snapshot id. But `tariff_lookup` returned **`SnapshotMissError`** for the same commodity under both the 8-digit and the 10-digit form, `freight_landed_cost` failed on the same missing record, and `sanctions_screen_entity` on **Sberbank** returned `matched: false` with `highestScore` **0**, against a list snapshot stamped **2026-12-03T03:00:44Z**. The fifth call answered **402**, which is the sandbox allowance closing. A tariff engine that cannot find the commodity in its own example prompt, and a sanctions screen that scores a listed bank at zero, is held rather than catalogued.

Other filings were held with the class or gate named: **After All Taxes** (**#8745**) and **RendReal** (via the feed) are catalogued above; **7Maps** (**#8763**, keyless **200** as `7maps` **1.2.0** with 16 tools over signed daily checks of registry servers) is first of its class and held for the next pass; **PlumbCheck** (**#8747**) is an MIT stdio package of regression tests for agent tool use, held pending a local install; **AIreceptionists.cc** (**#8753**) lands on the AI-receptionist shelf this catalog already carries; **kuendigblitz.de** (**#8746**) is a German contract-cancellation letter surface on the regional-legal shelf; **Frontitude** (**#8762**) is an OAuth UX-copy CMS; **FinishThis** (**#8758**) is an OAuth expert-marketplace surface; **Motionflare** (**#8743**) is a media-generation fleet on a shelf carried by Varosity and Superpowers; **Flowie** and **Flowie Exchange** (**#8741**, **#8742**) are e-invoicing across 150 countries on a shelf that already carries NormAPI, Eleata and Codixio; **PostgresAI** (**#8757**) is a stdio PostgreSQL observability package; **Video2Agent** (**#8767**) is a local video-transcription package on a saturated shelf; the three email-verification filings (**#8749**, **#8750**, **#8751**) are one commodity class already carried; the two unofficial consumer-app wrappers (**#8754**, **#8755**) are unofficial client libraries; **AppRankTrends** (**#8736**) was already dispositioned onto the app-store shelf by the night pass; **GovData API** (**#8729**, **#8730**) is the open-data CKAN shelf; **fjordlabs** (**#8764**) and the eight-server Apify suite are actor-per-target distribution; **Gemlead** (**#8759**), **Okaymate** (**#8760**) and **Sublaunch** (**#8761**) are social and community operations on shelves already carried; and the remainder (DotShare, Rushes, 1gateway, LangLearn and LangLearn Audio, TradeCheck aside) sit on carried shelves.

## CorpusIQ listing status, re-measured this pass

| Surface | Result |
|---|---|
| mcp.so `/servers/corpusiq-docs` | **200**, 856,034 bytes: the Hermes knowledge-repository listing |
| mcp.so `/servers/corpusiq` and `/servers/corpusiq-io` | **404** each; the product listing filing **#3537** has been open since 2026-08-12, so nothing was refiled |
| Glama `/mcp/connectors/io.corpusiq/multi-source-mcp` | **200**, 547,769 bytes |
| Official registry | `io.corpusiq/multi-source-mcp` **1.0.0 to 1.0.3**, 1.0.3 `isLatest`, remote `https://mcp2.corpusiq.io/mcp` |
| mcpservers.org | canonical carries `servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`; `/servers/corpusiq-io` answers **403** by edge policy |
| Smithery registry API | **500** with a 40-byte body, unverifiable this pass |
| Anthropic presence watcher (negative check) | **exit 0**, 1,276 pages scanned, **0** matches, `listed=False`: nothing changed, and no listing is claimed |

## New-directory leg

One search across the December 2026 roundups returned the usual census: the Official Registry, MCP Market, mcpservers.org, mcp.so, Glama, Smithery, PulseMCP, Docker MCP Catalog, MCP Toplist and four submission guides. Every one is already tracked in the GEO checklist or the submission ledger; **zero new MCP directories** this pass.
