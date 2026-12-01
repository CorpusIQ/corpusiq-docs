---
title: "MCP Server Discovery - December 1, 2026 (Midday)"
description: "Midday sweep: the canonical flat by set identity once fragments are normalised, five feed arrivals held on class, 32 queue filings, and two keyless servers shipped."
category: "Research"
added: 2026-12-01
source: "mcpservers.org sitemaps (thirteen numbered maps plus priority-servers and remote-mcp-servers, read 2026-12-01 at 17:00Z), the mcp.so feed, the chatmcp/mcpso issue queue, the official MCP registry, and the vendor pages of both catalogued servers"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-01"
---

# MCP Server Discovery - December 1, 2026 (Midday)

**The 10:00 MST tick, six hours after the night pass closed its capture. The directory did not move a single product, and proving that took normalising both sides of the diff: the night baseline carried four fragment-form URLs that this capture no longer serves, so the naive set arithmetic reports three additions and five removals which are seven spellings of four pages. What the window did carry was five mcp.so cards and thirty-two queue filings, and two of those filings were servers that answer without a key - one of them with live competitor data behind a schema validator.**

```
Window:        10:01Z to 17:00Z on 2026-12-01, about 6 hours (plus the 10:01Z capture)
Canonical:     15 server-bearing maps, 40,122 raw <loc>, block sums to its total
Union:         25,720 keys against the 25,721-key night baseline
Delta:         0 additions, 1 removal (servers/getappniche/mcp)
Stamps:        36,547 stamped rows, 374 at or after the cutoff, 0 of them new
Feed:          37 distinct slugs, 30 stamps, 5 above the night set
Queue:         #8552 to #8583, 32 filings
Shipped:       2 servers with guides
```

## The canonical surface: flat, once both sides are normalised

Fifteen server-bearing documents were read from `/sitemap.xml` (the thirteen numbered maps plus `priority-servers` and `remote-mcp-servers`) and the per-map block sums to its own raw total exactly, **40,122**:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 256 | 34 | servers/8 | 2,745 | 2,000 |
| servers/1 | 4,146 | 1,987 | servers/9 | 2,626 | 2,000 |
| servers/2 | 2,537 | 1,990 | servers/10 | 2,585 | 2,000 |
| servers/3 | 2,940 | 1,994 | servers/11 | 2,532 | 2,000 |
| servers/4 | 3,205 | 1,999 | servers/12 | 2,446 | 2,000 |
| servers/5 | 3,363 | 1,996 | servers/13 | 1,980 | 1,720 |
| servers/6 | 2,869 | 1,999 | remote-mcp-servers | 15 | 1 |
| servers/7 | 5,877 | 2,000 | | | |

The raw total is **31 higher** than the night's 40,091 while the distinct union is **one lower**: **25,720 against 25,721**. That is duplicate re-serving plus one genuine absence, not an arrival wave, and `servers/13` reversing its fill by a single key (`1,721` to `1,720`) is the only shard that moved.

The diff had to be repaired before it could be believed. Run as raw text, it returns **3 additions and 5 removals**:

```
+ servers/ahmedkhaleel2004/gitdiagram
+ servers/ai-shopping-feeds/ai-shopping-feeds-mcp
+ servers/podop29/shotpipe-mcp
- servers/ahmedkhaleel2004/gitdiagram#use-gitdiagram-from-ai-agents
- servers/ai-shopping-feeds/ai-shopping-feeds-mcp#readme
- servers/podop29/shotpipe-mcp#shotpipe-mcp
- servers/getappniche/mcp
- servers/orcasecurity/orca-skills#mcp-configuration
```

Every one of those "additions" is the bare form of a page the baseline already held under a `#fragment`. Normalising both sides - strip the fragment, strip any locale prefix - collapses the whole list to **0 additions and 1 removal**, `servers/getappniche/mcp`, which is absent from all fifteen maps. The lesson is durable: a sub-page URL in this index is the same product, and a diff that does not normalise fragments will invent a wave out of a formatting change.

**36,547** server-map `lastmod` rows were parsed, **374** sit at or after the 10:01Z cut-off, and they collapse to **136** distinct stamps of which **zero** are additions - the same disagreement the night pass recorded, resolved the same way: the set diff is the arrival signal. The newest stamp anywhere on the surface is **2026-12-01T15:11:26Z**.

The map list also now serves `static.xml` (814 raw, 54 distinct) and `skills.xml` (13,124 raw, 9,554 distinct) alongside the server maps. Neither is a server map, and folding either into the union would add ten thousand keys that are not products - the fifteen-map basis above is the one that binds.

## What the feed carried

The mcp.so feed answered **200** at **158,716 bytes**, **44** card links over **37** distinct slugs and **30** stamps. **Five** cards sit above the night set:

| Card | Stamp (UTC) | Registry resolution | Disposition |
|---|---|---|---|
| moola | 16:19 | `com.moola-money/moola` 1.0.0 | Held - consumer financial-planning shelf |
| virtual-court-forms | 15:56 | `com.virtualcourtforms/virtual-court-forms` 1.0.0 | Held - one jurisdiction's forms, a document renderer |
| aries-340344 | 12:20 | `com.aries/mcp` 1.3.0 | Held - brokerage trading shelf |
| atarim | 11:30 | `io.github.Atarim-Team/atarim` 1.0.0 | Held - agency client-feedback and WordPress work |
| progantt | 10:16 | no record | Held - project-management shelf |

## What the queue carried, and the two that shipped

The queue ran **#8552 to #8583**, **32** filings. Thirty of them decompose into fleets and classes before any triage: four **mambalabsdev** Apify actors (the standing actor-per-target exclusion), four **Helix GTM Consulting** filings that are one vendor's prompt set, one **CRAFT** listing update, and six Chinese knowledge-base filings lodged inside a single minute and treated as one wave.

Two filings became guides, both because they answered without a credential:

**DataToll** (`#8555`) - a keyless `initialize` on `https://datatoll.app/mcp/free`, six tools, and four `tools/call` requests returning live records with `"charged": false`. The free tier is stated in the handshake itself: 25 items per call, five for YouTube, 100 calls per rolling 24 hours per IP. The paid path is x402 USDC on Base. Four surfaces name four different versions of the same product, which the guide records rather than reconciles.

**VPS Scouter** (`#8571`) - a keyless `initialize` on `https://vpsscouter.com/mcp` at the same version the official registry carries, seven read-only tools, and counts that reconcile: 41 providers whose plan counts sum to the 529 plans the vendor claims. Market medians, a head-to-head verdict that names where the cheaper provider loses, and a price-change log whose largest recent move is one cent.

## Held, and why

Three filings were driven to the handshake and held on class rather than on access. **Dockflow**'s public endpoint works without an account - it refuses the vendor's own placeholder container number with a plain sentence and answers a real-format number with an asynchronous `status: "checking"` - but container tracking is already carried. **Forma** answers **401** with `A valid Bearer API key is required` and no discovery document. **vibewright** is keyless but sits on a data-centre and building-records class the catalog already fills.

**yieldterminal** holds on the SEC-filings shelf, **Spreadcast** on social scheduling, **GoCertius** on e-signature.

## Listings

Both CorpusIQ slugs appear in the fresh canonical. The official registry carries `io.corpusiq/multi-source-mcp` **1.0.0 through 1.0.3** with **1.0.3** as the latest, all on the `mcp2.corpusiq.io/mcp` remote. The Anthropic connector watcher scanned 1,253 pages and matched **0**, exit 0: not listed. The Smithery registry API returns an "unexpected error", the provider fault recorded since November 28.

**mcp.so needed a correction and this is it.** The standing record oscillates between "404 unlisted" and "200 live" because two different things share the name. `mcp.so/servers/corpusiq-docs` answers **200** at **857,199 bytes** with the title *Corpusiq Docs MCP Server: Tools, Setup & Config* - and the page's own description is *Hermes Agent Production Knowledge Repository: 406+ repos, AI Agent Marketplace, MCP servers ... 121 tools*, authored by CorpusIQ at avatar id 239464848. That is the **Hermes knowledge repository** listing, not the product. The product's own slugs, `/servers/corpusiq` and `/servers/corpusiq-io`, both answer **404**. Twenty-three CorpusIQ filings exist in the mcp.so queue and **#3537**, opened **2026-08-12** for the remote server, is still **open** - so the product is awaiting a maintainer, not awaiting a submission, and no duplicate was filed.

`mcpservers.org/servers/corpusiq-io` answers **403** by edge policy to this network, the standing state; the canonical capture is the authoritative proof that both slugs are in the index. Glama's search surface answers **200**.
