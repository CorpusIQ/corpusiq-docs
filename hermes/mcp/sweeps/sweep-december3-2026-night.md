---
title: "MCP Server Discovery - December 3, 2026 (Night)"
description: "Night sweep: a 312-key wave stamped inside a 21-minute span at 00:16Z, two new feed cards, twenty-six queue filings, and three servers catalogued from the wave."
category: "Research"
added: 2026-12-03
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-03 at 10:01Z, the mcp.so feed read the same minute, the chatmcp/mcpso issue queue #8712 to #8737, the official MCP registry, and keyless endpoints of Craft Quantities, Royalty Clerk and French Company Enrichment with eleven tools driven across them"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-03"
---

# MCP Server Discovery - December 3, 2026 (Night)

**The 03:00 MST tick, about six hours after the evening pass closed its capture. The index took on a 297-key batch stamped inside a 21-minute span around 00:16Z, two feed cards arrived above the evening set, and three of the wave's servers were worth a guide: a construction estimating engine, a Texas mineral-rights reader, and the first French company-registry server in the tree.**

```
Window:        04:01Z on 2026-12-03 to 10:01Z on 2026-12-03, about 6 hours
Canonical:     16 server-bearing maps, 40,700 raw <loc>, block sums to its total
Union:         26,546 keys against 26,234 at the evening read
Delta:         +312 keys, 1 removal
Stamps:        37,106 lastmod rows, 69 at or after the 04:01Z cutoff, 11 new keys
Feed:          36 anchors, 36 distinct slugs, 30 stamps, 2 above the evening set
Queue:         #8712 to #8737, 26 filings
Shipped:       3 servers with guides
```

## The canonical surface: one wave, one hour, four hours late

`/sitemap.xml` names **18** documents, of which **16** carry server entries: the fourteen numbered shards, `priority-servers` and `remote-mcp-servers`. The per-map block sums to its own raw total exactly, **40,700**:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 243 | 34 | servers/8 | 2,699 | 2,000 |
| servers/1 | 4,009 | 1,987 | servers/9 | 2,595 | 2,000 |
| servers/2 | 2,513 | 1,990 | servers/10 | 2,542 | 2,000 |
| servers/3 | 2,968 | 1,994 | servers/11 | 2,514 | 2,000 |
| servers/4 | 3,176 | 1,999 | servers/12 | 2,392 | 2,000 |
| servers/5 | 3,372 | 1,996 | servers/13 | 2,320 | 2,000 |
| servers/6 | 2,889 | 2,000 | servers/14 | 617 | 546 |
| servers/7 | 5,836 | 2,000 | remote-mcp-servers | 15 | 1 |

Three numbers move together and they describe one event. The raw count rose **319** (40,381 to 40,700), the keyed union rose **312** (26,234 to 26,546), and `servers/14` filled from **233 to 546 distinct** while its raw count went **288 to 617**. A shard filling with both numbers rising together is an arrival, not a re-shard: 312 of the raw rise is 312 new keys.

The stamp layer dates the batch. Of the **318** keys the diff shows against the stored 11:35Z baseline, **297** carry a `lastmod` inside a **21-minute span from 00:15:58Z to 00:36:42Z** on December 3, and only **69** rows on the whole surface sit at or after this pass's 04:01Z cutoff, which collapse to **15** distinct keys of which **11** are new. The evening pass read this surface at 04:01Z and `servers/14` at 233: the batch was written at 00:16Z and served four hours later. The stamp dates the write, the key set dates the arrival.

`priority-servers` shed **ten raw entries** (253 to 243) at an unchanged **34 distinct**, and the single removal on the whole surface is `scry-io-docs-connect`, a documentation route.

The **318** additions decompose before triage, and only three of them were products worth a guide:

| Cohort | Count | Disposition |
|---|---|---|
| `usefulapi-io-*` | 50 | One unified-API aggregator fronting fifty SaaS APIs (Kommo, Sevdesk, Clio, WooCommerce, Plausible and the rest). Aggregator class, held as a fleet. |
| `apify-com-*` | 14 | Apify actor-per-target distribution, excluded on the standing actor ruling. |
| `www-*` domain slugs | 30 | Marketing and `/llms.txt` pages, not server products. |
| Documentation and `/agents/` routes | 48 | `docs-`, `-llms-txt`, `-documentation`, `-developers`, `-install` shapes; some answer as an MCP server, most do not. |
| `mambalabsdev/*` | 5 | The five Apify-actor filings already dispositioned by the evening pass. |
| The evening's own five | 5 | `duobox-mcp`, `okidoio-mcp`, `whatsapp-agent-whatsapp-crm-team-inbox-mcp`, `luxatolls/maldives-resorts-mcp` and `remote-mcp-servers/clockwise` sit in this diff only because the stored baseline is the 11:35Z capture. |
| Everything else | 166 | Owner/repo servers and vendor-domain tools, triaged individually below. |

Four of the window's new keys are canonical slugs for servers this catalog already carries or has held: `metabase-mcp-server` (the catalog holds `metabase-mcp`), `supabase-mcp-server`, `sentry-mcp-server` and `chrome-devtools-mcp-server`. A canonical slug for an existing product is a slug acquisition, and none of the four was re-catalogued.

## Catalogued: three servers

- [Craft Quantities MCP - Takeoffs From Cited Calculators](/hermes/mcp/servers/external/craft-quantities-mcp/) - **67 keyless tools that answer how much concrete, drywall, tile, paint or roofing a job takes, each figure computed by a versioned calculator with its sources in the payload.** Keyless `initialize` **200** as `com.craftquantities/engine` **1.9.2** on protocol **2025-06-18**, and a keyless `tools/list` of **67** tools at 892,258 bytes. Driven: `calculate` on a 12 ft by 10 ft by 4 in slab returned **1.25 m³ (1.63 yd³)**, **44 ft³** and **74 x 80 lb bags**, every figure reproduced by hand (40 ft³ no waste is 1.48 yd³, ten percent waste is 1.63 yd³, 44 divided by 0.6 is 73.3 which ceils to 74); `run_takeoff` on the same slab with the sub-base zeroed returned 1.25 m³ of ready-mix, 2.23 L of curing compound (0.2 L per m² over 11.15 m²), 6 x 12 m rebar sticks, 16 chairs, 7 x 2.4 m form boards and labour of 2.51 to 10.4 person-hours. Two limits recorded: the ten percent waste and 10 cm sub-base are non-zero opening values, and `check_quote` read one row of a two-row quote, reporting a stated concrete line as missing.
- [Royalty Clerk MCP - Texas Wells and Late-Interest Rules](/hermes/mcp/servers/external/royalty-clerk-mcp/) - **six keyless tools over Railroad Commission, Comptroller and CAD records, including the first deterministic statutory calculator in the tree.** Keyless `initialize` **200** as `royaltyclerk-wells-near` **2.0.0**; registry `com.royaltyclerk/texas-mineral-data`. Driven: `county_stats` on Midland returned 3,570 active leases, 241,283,410 bbl and 1,035,909,208 mcf last twelve months through 2026-08, 442,391 CAD mineral accounts at a median 630 USD and 24,703,059,012 USD in total appraised value; `operator_profile` by P-5 665748 returned Pioneer Natural Res. USA at 4,168 active of 5,751 leases plus 22,452 inspections to 2026-11-01 with 328 violations and 20 open; `wells_near` on Karnes City returned 5 / 362 / 3,348 wells at 1 / 3 / 10 miles and 100 permits in twelve months; `late_interest_calc` on oil for 2025-01 paid 2026-12-03 returned due 2025-04-01, **611 days late**, a 6.50 percent statutory rate and **1,088.08 USD**, reproduced to the cent by hand. Two tools recorded undriven: `lease_production` and `mineral_buyer_check` answered `No matching ... was found` on every identifier shape tried, including a lease name lifted from `wells_near`'s own payload.
- [French Company Enrichment MCP - SIREN to VAT in One Call](/hermes/mcp/servers/external/french-company-enrichment-mcp/) - **the first French company-registry server in this catalog: legal identity, address, NAF activity, financials, officers, LEI and VAT from a domain, SIREN or SIRET.** Keyless `initialize` **200** as `fr-company-enrichment` **1.0.0** with a session id, **3 tools**, and a free `validate_identifier` that accepted SIREN 383474814, normalised `https://www.airbus.com/contact` to `airbus.com`, and refused `192.168.1.1` with a stated reason. Execution is metered: `get_api_info` returned an x402 v2 manifest at **50,000 atomic units (0.05 USDC) on Base**, asset USDC, payTo `0x5C153d...7166`, payment flow upfront, and `enrich_company` answered a readable **402** with the challenge and a `bazaar` response example. Nothing was paid, so no enrichment field is claimed beyond the registry description.

## The feed: two cards, two holds

mcp.so `/feed` answered **200** at **156,609 bytes** with **36** anchors over **36** distinct slugs and **30** paired stamps. The evening pass's newest card was `pimvizo` at **03:50Z**, and exactly two cards sit above it:

| Stamp (UTC) | Slug | Resolution and disposition |
|---|---|---|
| 05:23 | zeusi | `ai.zeusi/mcp` **0.1.0**, shared memory for assistants with cited rules, locks, decisions and notes, GitHub sign-in. The agent-memory shelf is carried many times over. |
| 07:44 | flashtimer | `com.flashtimer/mcp` **1.0.0**, create, edit and place live email countdown timers from an MCP client. The email-marketing shelf is carried. |

## The queue: 26 filings, none shipped

The queue ran **#8712 to #8737**, **26** filings, unbroken from the evening pass's #8711. None was a product this pass could not already cover by class:

- **GovData API** (France and EU open data, filed twice as **#8729** and **#8730**) - the open-data CKAN shelf, with the German `govdata.de` port also arriving this pass as `io.github.pipeworx-io/govdata-de`.
- **AppData Lab** (**#8712** App Store and Google Play, **#8713** ATS jobs) and **#8736 AppRankTrends** - the app-store and job-data shelves.
- **Alibaba, eBay and Vinted scrapers** (**#8718**, **#8719**, **#8720**, **#8721**, **#8722**) and the eight-server Apify suite (**#8735**) - actor-per-target distribution, excluded on the standing ruling.
- **#8715 Web Data and Competitive Intelligence** - competitive-intel shelf (Rivalead, Storika).
- **#8728 meraGEO AI Visibility** (`com.merageo/ai-visibility` **0.1.1**) - the AI-visibility shelf, saturated.
- **#8731 Joblumi** German ATS CV and DIN 5008 letters, **#8725 Brainy 48** (business workflow, unresolved from the filing), **#8726 WeLoveDomains** (domains, DNS, email), **#8727 Pagefork** (local Chrome website editing), **#8724 snazzy** (Instagram scheduler), **#8723 Frame Security Scanner**, **#8714 Kilowatt Cloud**, **#8716 Neuron Expert**, **#8717 LINE and STONE icon picker**, **#8732 Snapstock** (dividend scores), **#8733 Atelier Board**, **#8734 Surfski**, **#8737 LessonBell** - each held with its shelf named.

## Also identified this pass (not catalogued)

Named, with the class or the measured reason:

- **Synup** (`com.synup/mcp`, `https://ai.synup.com/mcp`) - local listings, reviews, posts and rankings per client and location. The local-listing shelf is carried by the Google Business Profile entries; held on class, and it is the strongest hold of the pass.
- **Klarum** (`com.klarum/klarum`, European public-procurement award data, aggregates only) - the tender shelf is carried six times over (qlows, TED Tender Monitor, BidSkim, ToBid, TX ESBD, AwardCast); held on class.
- **Better Vetters** - `com.bettervetters/contractor-check` at version **1.3.0**: keyless `initialize`, two tools, and only `get_coverage` answers without a key while `check_contractor` needs a bearer token; a one-tool paid surface, held as thin.
- **Metricvero** - `io.github.barney-wp/metricvero` at version **1.0.1**: GSC, GA4 conversion and AI-search telemetry. The SEO/GEO telemetry shelf is saturated.
- **BuyerTwin** - buyer intelligence and writing guidance, a positioning assistant rather than a data surface.
- **The Market Maps Radar** - a free startup radar for VCs; the research shelf is carried.
- **FoxAPIs** (28 sources behind one key), **Google Maps Scraper**, **HandleHaul** (Instagram and TikTok public data) - the aggregator and social-scraping shelves.
- **Snapstock**, **Tensorgrid** (GPU prices over x402), **Saasment** (security), **SealGate** (passkey infrastructure), **Keyfleet** (agent workspaces), **Libra Logs**, **ClaimDiff**, **Contessera** (agent-to-agent messaging), **Brian Post** (LinkedIn studio), **Brainy** (UAE cost of living), **Welove Domains**, **Pantryfy**, **Joblumi**, **LessonBell**, **Pagefork**, **AnnounceKit** (no registry record) - developer tooling, consumer or narrow surfaces, each on a shelf already carried.

## Listing checks

Measured this pass, not inherited:

| Surface | URL | HTTP | Presence |
|---|---|---|---|
| mcp.so (docs listing) | `mcp.so/servers/corpusiq-docs` | **200**, 856,007 bytes | Present; the Hermes knowledge-repository listing rather than the product |
| mcp.so (product) | `mcp.so/server/corpusiq` | **404**, 23,986-byte shell | Not listed; queue filing **#3537** open since 2026-08-12 |
| Glama | `glama.ai/mcp/connectors/io.corpusiq/multi-source-mcp` | **200**, 547,770 bytes | Present |
| Official MCP Registry | `registry.modelcontextprotocol.io/v0/servers?search=corpusiq&version=latest` | **200** | `io.corpusiq/multi-source-mcp` **1.0.3** on the `mcp2.corpusiq.io/mcp` remote |
| mcpservers.org | sixteen server maps | **200** | `corpusiq-io` and `corpusiq/corpusiq-docs` both present in this pass's canonical; `/all` answers **403** at 5,509 bytes by edge policy |
| Smithery | `registry.smithery.ai/servers?q=corpusiq` | **500**, 40 bytes | Unverifiable this pass, provider fault rather than a delisting |

No submission was made: nothing unlisted was fixable by one, and the two dead product slugs already carry an open filing.

## Counts

```
Raw <loc>:      40,700, block sums to its own total (40,381 at the evening read, +319)
Per-map:        16 documents, 14 numbered shards, servers/13 at 2,000, servers/14 at 546
Union:          26,546 against 26,234 at the evening read, +312 keys, 1 removal
Stamp layer:    37,106 rows with lastmod, 69 at or after 04:01Z, 15 distinct keys, 11 new
Wave:           297 of the 318 baseline additions stamped 00:15:58Z to 00:36:42Z, index lag of 4 hours
Feed:           36 anchors, 36 distinct, 30 stamps, 2 above the evening set, 0 shipped
Queue:          26 filings, 0 already carried, 26 held with the class named
Listings:       6 surfaces measured, 4 present, 1 unverifiable, 1 edge-blocked
Shipped:        3 servers, 3 guides
Guide tree:     1,337 to 1,340 directories
```

Next sweep: the December 3 midday pass at 10:00 MST.
