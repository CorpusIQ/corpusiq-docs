---
title: "MCP Server Discovery - November 30, 2026 (Midday)"
description: "Midday sweep: four directory arrivals and one remote listing, 71 queue filings, and three servers catalogued with driven tools."
category: "Research"
added: 2026-11-30
source: "mcpservers.org sitemaps (fifteen server-bearing maps), the mcp.so feed, the chatmcp/mcpso issue queue and the official MCP registry, all read 2026-11-30 between 16:58Z and 17:15Z; every catalogued server driven against its own endpoint the same day"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-11-30"
---

# MCP Server Discovery - November 30, 2026 (Midday)

**The 10:00 MST tick, about five and a half hours after the night pass closed its capture at 04:34 MST. The directory moved in one small batch, the feed carried three cards the night read had not seen, and the queue carried 71 filings. Three servers were catalogued, each driven end to end before a line was written.**

```
Window:        04:34 MST (11:34Z) to 10:00 MST (17:00Z), about 5.5 hours
Canonical:     15 server-bearing maps, 39,761 raw <loc> on the 13 numbered maps
Union:         25,595 keys against the 25,590-key night baseline
Delta:         5 additions, 0 removals
Feed:          36 cards, 29 paired stamps, 3 above the night set
Queue:         #8389 to #8459, 71 filings
Shipped:       3 servers with guides
```

## The canonical surface: one batch of four, plus a remote listing

The thirteen numbered maps returned **39,761** raw `<loc>` entries against **39,700** at the night capture, and the per-map block sums to its own total. Twelve of the thirteen maps held their distinct counts to the digit: **1,987 / 1,990 / 1,994 / 1,999 / 1,996 / 2,000 on seven maps**. Only `servers/13` moved, from **1,791 raw and 1,590 distinct** to **1,793 raw and 1,594 distinct**.

The keyed union, built on one basis across the thirteen numbered maps plus `priority-servers` (265 raw, 34 distinct URLs) and `remote-mcp-servers` (15 raw, 1 distinct URL), came back at **25,595 against 25,590**: five additions and zero removals.

| Addition | What it is | Disposition |
|---|---|---|
| `servers/ace-mcp` | Unresolved. The detail route answers the standing 403 and no registry record matches the slug | Recorded, not catalogued |
| `servers/molyin-mcp` | Registry `com.molyin/mcp`, image, video and music generation | Held: media-generation class |
| `servers/evonx-ai-game-maker-mcp` | The held Nov 30 night card, now carrying a canonical slug | Held: creative class |
| `servers/waypost-data/business-leads-mcp` | The held Nov 30 night card, now carrying a canonical slug | Held: Apify actor-per-target class |
| `remote-mcp-servers/clockwise` | A remote listing under the remote map, not a server slug | Recorded, identity unresolved |

The four server slugs arrived stamped **14:27Z** inside one batch, which is why the `lastmod` window looks large and the key delta is not: **815 rows at or after the cutoff collapse to 483 distinct slugs**, of which exactly **4** are the arrivals and **479** are restamps, several of them stamped fifteen times inside one second by the locale forms (`GoogleCloudPlatform/cloud-run-mcp`, `Mastra/mcp-docs-server`, `SonarSource/sonarqube-mcp-server`, `browserstack/mcp-server`). The newest stamp on the surface is **2026-11-30T15:07:53Z** (`foliyo-io-integrations`), a restamp rather than an arrival. That is the recurring lesson this pass: the per-map distinct count is the arrival signal, and a restamp wave is not a window delta.

## The feed: three cards above the night read

`mcp.so/feed` answered **200** at **158,054 bytes** with **36 cards** and **29 paired stamps**. Three cards sit above the newest the night pass recorded (`achiral`, 04:19Z), and all three are new products rather than rotation.

| Card | Stamp (UTC) | Disposition |
|---|---|---|
| `gopromocionales` | 14:59Z | **Catalogued** (see below) |
| `ruyuejian-jobs-mcp` | 12:59Z | Held: job-search shelf |
| `altitude-mcp` | 12:22Z | Held: financial-account data behind OAuth |

`gopromocionales` also appears in the official registry as `cl.gopromocionales/catalogo`, and the counter-probe confirms it is live: the catalogue endpoint answered keylessly while the vendor's own site returns **403** to this network.

## The queue: 71 filings, three that mattered

The issue window ran **#8389 to #8459**, seventy-one filings between the previous supplement's cutoff and 16:59Z. Most were the standing classes: the `mambalabsdev` Apify actor wave (five more actors, the tenth such wave this month), Apify distribution in general, and single-purpose consumer tools.

Three filings carried business value and were driven:

- **#8440 GCC Domestic** - six keyless tools over 1,600+ Gulf recruitment agencies with licence numbers that link to MOHRE and Musaned. Catalogued.
- **#8449 Cruisello** - fourteen keyless tools over 8,964 sailings with per-cabin fare history. Catalogued.
- **#8453 Touchstone Assay** - a dated benchmark price for AI work with an x402 paid path. Held pending a driven control; the free `get_index` answered but `tools/list` returned **400** on a second call, so the surface is not yet legible.

Held with the gate recorded: **Hypersender** (WhatsApp and SMS, OAuth), **CallHuman** (human-in-the-loop calls, OAuth plus account), **KinderConnect** (childcare operations, OAuth, 401 plain), **AgenticPost** (social scheduling, 401 with protected-resource metadata), **Ployz** (deployment, 401 with metadata), **Citetorch** (claim checking, keyless tool list but a keyed execution path), **Build & Operate** (20 recipes, keyless, five tools, class-covered by the automation shelf), **SODAX** (40 DeFi tools, keyless, crypto class saturated), **open深楼市** (Shenzhen property data, keyless, regional real-estate slice), **Stringers** (App Store revenue data, trial endpoint refuses the MCP route), **CrimeMetric** (401 with `resource_metadata` on `/connect`, the OAuth-401 tier), **Vythos**, **TraBot** (crypto, x402), **ADHD Wise** (consumer health), **ringbearer** (local gateway).

## Shipped: three servers, all driven

### GCC Domestic MCP - Gulf Maid Agencies and Salary Bands

Six keyless tools over a bilingual directory of **1,600+ agencies** across six countries, **1,300+** of them government-verified. `search_agencies` returned Dubai offices with facility numbers (**941023**, **934554**) and MOHRE links; `verify_agency_licence` resolved "Tadbeer" to **955125** and **974181** and returned `found: false` with a careful absence statement for a fictitious **999999**; `get_salary_benchmarks` returned **AED 1,600-2,200** for Filipino workers in the UAE and **SAR 1,200-1,700** for Indian workers in KSA with a Zenodo DOI attached to the method. Three defects recorded: `count` repeats the page length rather than a total, every licence record still carried `last_checked` of **2026-10-09**, and Saudi phone numbers arrive masked.

### Cruisello MCP - Cruise Fares With a Price History

Fourteen keyless tools, **8,964 sailings**, and fare series per cabin class tracked since **2026-07-26**. One Alaska sailing, `PCL-KP-20270821-7`, priced at **658 EUR per person inside** (**94 EUR a night**) with a USD alternate of 669; its inside fare fell **11.9%** since first seen while the oceanview rose **17.1%**, which is the argument for the series. A Caribbean deal was priced at **284** against a previous low of **378**, a **24.9%** drop that reproduces exactly. Line ratings carry their factor scores (**Royal Caribbean 7.9, rank 5 of 14**). Defects: `context` is declared required and not enforced, and the Canada entry-rules record carried a `checkedAt` of **2026-02-18**.

### GoPromocionales MCP - Corporate Gifts Quoted in the Chat

Five Spanish-language tools over a Chilean promotional catalogue, with a published quantity ladder (**1,339 / 1,263 / 1,176 / 1,115 / 1,073 / 1,035 CLP** from 20 to 1,000 units on one bottle), marking techniques priced by identifier, and a kit builder that **refuses** a budget below **7,094 CLP per person** and then names the exact components it found. A 30-person kit at 8,000 returned **7,094 per person and 212,820 total** with **906** headroom, every figure reproduced by hand. Defects: the documented field `tecnica_id` is rejected in favour of `tecnica`, search returns `codigo` where the quote requires `producto`, and the vendor site answers 403 to this network so no vendor page could be link-verified.

## CorpusIQ listings, re-measured

| Surface | Result |
|---|---|
| mcpservers.org | `403` on `/servers/corpusiq-io` - the standing edge policy, no delisting inferred; the canonical maps still carry both slugs |
| mcp.so | `200` at 856,303 bytes, title *Corpusiq Docs MCP Server: Tools, Setup & Config* |
| Glama | `200` on the search route, CorpusIQ entries present (`corpusiq-docs`, `corpusiq/multi-source-mcp`) |
| Smithery | registry API `500` - standing provider fault, no inference drawn |
| Official registry | `io.corpusiq/multi-source-mcp` **1.0.3 active**, `isLatest: true`, remote `mcp2.corpusiq.io/mcp` |
| Anthropic watcher | recorded separately in the run log; no listing status change this pass |

No submission was made because nothing was unlisted.

## The arithmetic, in one place

- Raw entries on the thirteen numbered maps: **39,761** against 39,700
- Per-map distinct: unchanged on twelve maps, `servers/13` **1,590 to 1,594**
- Union: **25,595** against 25,590 → **5 additions, 0 removals**
- Lastmod: **815** rows inside the window → **483** distinct slugs → **4** arrivals, **479** restamps
- Feed: **36** cards, **29** stamps, **3** above the night set
- Queue: **71** filings, **3** catalogued, **15** held with a named gate or class
