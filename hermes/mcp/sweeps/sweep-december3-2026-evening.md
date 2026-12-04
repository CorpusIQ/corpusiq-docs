---
title: "MCP Server Discovery - December 3, 2026 (Evening)"
description: "Evening sweep: a 339-key wave stamped inside one eight-minute bulk crawl, fourteen feed cards above the midday set, and two servers catalogued."
category: "Research"
added: 2026-12-03
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-03 at 04:05Z on 2026-12-04, the mcp.so /feed read the same hour, the chatmcp/mcpso issue queue #8773 to #8812, the official MCP registry, the Crismo repository cloned and its tool-annotation table read, and the BestAffiliatePrograms.cc site read from its own pages"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-03"
---

# MCP Server Discovery - December 3, 2026 (Evening)

**The 21:00 MST tick, about ten hours after the midday supplement closed its capture at 18:00Z. The directory took on 339 keys in one window, and almost all of them arrived in a single eight-minute crawl of vendor landing pages with no product behind them. The two servers worth a guide came from the queue: an affiliate-program directory with 6,481 programs measured, and the first business-process-model server in this tree.**

```
Window:        18:00Z on 2026-12-03 to 04:05Z on 2026-12-04, about 10 hours
Canonical:     16 server-bearing maps, 41,073 raw <loc>, block sums to its total
Union:         26,884 keys against 26,546 at the night baseline on disk (+333 against midday's 26,551)
Stamps:        37,499 lastmod rows, 1,020 at or after 18:00Z, 665 distinct slugs, 253 of them additions
Feed:          200 at 157,583 bytes, 30 cards, 30 stamps, 14 above the midday set
Queue:         #8773 to #8812, 40 filings read (the tail before #8773 was not read)
Shipped:       2 servers with guides
```

## The canonical surface moved, in one crawl

All sixteen server-bearing documents returned their counts to the entry: `priority-servers` **234**, `remote-mcp-servers` **15**, and the fourteen numbered maps **4,004**, **2,497**, **2,947**, **3,146**, **3,307**, **2,901**, **5,866**, **2,728**, **2,606**, **2,546**, **2,486**, **2,403**, **2,360** and **1,027**, summing to **41,073** against **40,695** at the midday read. The distinct key set per map reads **1,987**, **1,990**, **1,994**, **1,999**, **1,996**, then **2,000** on eight consecutive maps, **884** on the last numbered map and **34** on the priority map, and the keyed union moved to **26,884**.

Almost the whole rise is one shard filling. `servers/14` moved from **655 raw and 551 distinct** at midday to **1,027 raw and 884 distinct** here, both numbers rising together, which is a shard filling rather than a re-shard. Every other map moved by less than forty raw entries, and those moves are locale-form churn in both directions.

The set diff against the night baseline on disk is **339 additions and 1 removal**. The removal, `openmortgage-thecompound-tech`, was already recorded as absent at midday; a text search across all sixteen maps this evening found no trace of it.

## The wave is one bulk crawl, not 339 products

**323 of the 339 additions carry a `lastmod` inside a single span of under seven minutes, from 00:14:19Z to 00:21:03Z.** That is a CMS crawl, not a publishing wave, and it decomposes before it triages:

| Class | Slugs | What it is |
|---|---|---|
| Vendor and product pages, single segment | 181 | Named products whose landing page was crawled in the same batch |
| GitHub repository slugs | 75 | `owner/repo` forms, mostly one-tool servers |
| Vendor documentation captures | 44 | `*-docs-mcp`, `-install-md`, `-connect`, `-setup`, `llms-txt` and `skill-md` slugs that front a marketing or docs page |
| Apify actors and the actor factory | 23 | `apify-com-*` actors and the `apifmcpfactory` review fleet, on the standing Apify actor-per-target transport hold |

The remaining sixteen carry their own timestamps and are the only part of the wave with individual publication times: seven stamped before the crawl (`fileport-mcp`, `ai-search-readiness-check-mcp`, `hitfactor-youtube-mcp`, `instinctor-mcp` and `rankedsoft-mcp` at **12:41Z**, `pipelinica-marketing-mcp` at **16:06Z** and `obm-com-br-mcp` at **00:14:17Z**) and nine after it, from `cuanto-labs/assured-books-mcp` at **00:22:19Z** to `4thwithme/showoffer-mcp` at **01:12:42Z**. Of those sixteen, one produced a first-of-class question worth measuring and is recorded below with its shelf.

So the directory contributed **zero** new products from its own surface in this window. The material is in the queue.

## The feed carried fourteen cards above the midday set

The mcp.so **`/feed`** answered **200** at **157,583 bytes** with **30 cards**, **30 paired stamps** and no `/agents/` card this hour. Fourteen stamps sit above the midday supplement's newest (**2026-12-03T15:11Z** on `excoris`), and they read newest first as `website-screenshot-world` (**03:39Z**), `agent-shopper` (**02:55Z**), `opengen-opengen-dev` (**01:27Z**), `celebex` (**00:10Z**), `notpeople` (**00:04Z**), `slim-works` (**23:27Z**), `mastros` (**21:35Z**), `eventpics-qr-codes` (**21:31Z**), `pulsix-intelligence` (**21:31Z**), `querypanel` (**21:29Z**), `step48-dfm-cad-scoping` (**21:14Z**), `spiral-cf4451` (**19:38Z**), `posteverywhere` (**18:13Z**) and `cpa-sprint` (**18:08Z**).

None of the fourteen produced a first-of-class server. They are held with the shelf named: **cpa-sprint** on the accounting shelf that already carries Avanciq and the other bookkeeping surfaces, **posteverywhere** and **spiral-cf4451** on the saturated social and ad publishing class, **step48-dfm-cad-scoping** as a manufacturing-engineering vertical, **querypanel** and **pulsix-intelligence** on analytics, **eventpics-qr-codes** as an event-media vertical, **slim-works**, **mastros**, **celebex**, **notpeople**, **agent-shopper**, **website-screenshot-world** and **opengen-opengen-dev** as agent-tooling or media-generation surfaces already carried, and **cpa-sprint**'s sibling filings in the queue on the same shelf.

## The two that shipped

- [BestAffiliatePrograms - 6,481 Programs Compared by Terms](/hermes/mcp/servers/external/bestaffiliateprograms-mcp/) - **a directory over affiliate programs where the four numbers an affiliate decides on are searchable in one call: commission, cookie window, network and payout type, each record carrying the sources its terms were read from and the date they were checked.** Registry `cc.bestaffiliateprograms/directory` **1.0.0 and 1.1.0** (`isLatest`) point at `https://bestaffiliateprograms.cc/v1/mcp`, and the endpoint answered a **429 challenge** on three attempts across a minute with no `WWW-Authenticate` and no tool list, so this entry documents the data and the address and claims no tool schema. What the site measures: **6,481** programs compared and **3,215** checked against their own pages, a sitemap of **7,081** URLs of which **6,525** are program pages, **300** comparison pages, **154** best-of lists and **31** network pages. The published benchmark table reads: the typical program that pays a percentage pays **10 percent** and half sit between **4.8 and 25 percent**, **22 percent (716)** pay recurring of which **170 (24 percent)** pay for the customer's lifetime, the typical cookie is **30 days**, **SaaS & software pays a median 25 percent across 543 programs with 56 percent recurring and a 60-day cookie**, and **Marketing & SEO pays 30 percent across 258 programs with 69 percent recurring**. A program record was read in full: Toptal at **$2,000 per referred client**, a **30-day** cookie, **CPS** basis, terms verified **August 18, 2026** against two sources, with the page's own correction that the brand's affiliate page returned not found in October 2026. Four limits recorded: no tool list, placement is sold (**$1 per Join click** and **$10 per approved affiliate**), counts drift between the registry, the homepage and the data page, and two methodology pages sit behind a Vercel checkpoint at this egress.
- [Crismo - BPMN Process Models Your Agent Can Edit](/hermes/mcp/servers/external/crismo-mcp/) - **the first business-process-model surface in this catalog: fifty-five tools over a BPMN 2.0 graph with value chains, dictionaries, share links and milestones, and an annotation table that sorts every tool into read, write or destructive.** Registry `io.github.crismo-io/crismo-mcp` **0.8.2** publishes a stdio npm package (`@crismo-io/mcp`, `CRISMO_API_KEY` required, MIT) and the hosted endpoint at `https://mcp.crismo.io/mcp` answered **401** with a `resource_metadata` pointer whose protected-resource document answers **200** naming **Crismo**, one scope (`mcp`) and the vendor's documentation page; the bare host returns **404 Cannot POST /**. The tool inventory was counted from the repository rather than assumed: **55 tools, 23 read, 16 write, 16 destructive**, with four of the destructive set replacing rather than deleting (`crismo_patch_diagram` replaces the whole diagram XML, `crismo_milestone_restore` replaces the model with an older milestone) and two cascading (`crismo_delete_diagram` takes links, values, shares and milestones with it). Pricing read on the day: **14-day trial, no card**, Optimise at **EUR 99 per modeller a month, EUR 1,188 billed annually**, collaborators at **EUR 19 per 10 seats a month**, the vendor's own example at **EUR 590 a month for 5 modellers and 50 collaborators**. Three limits recorded: nothing was driven, the registry publishes **0.8.2** while `package.json` on the default branch reads **0.7.1**, and the endpoint is `/mcp` rather than the host root.

## Also identified (not catalogued)

- **GLP1Rating** (`com.glp1rating/glp1-providers` **1.1.0**, queue #8796) is the strongest drove-this-pass server that is held anyway: keyless `initialize` **200** as `glp1rating` **1.1.0** on protocol **2025-06-18**, **6 tools**, and two calls driven. `search_glp1_providers` for semaglutide in Texas returned **5 of 37** programs with monthly prices from **$93** to **$149**, month-to-month prices where published, an editorial score, Trustpilot counts, LegitScript status, an FDA warning-letter date on one program and a check date per provider; `get_glp1_price_index` returned the December 2026 edition for compounded tirzepatide at **43 programs, lowest $65 a month, median $149**, month-to-month plans (29) from **$118** to a median of **$199**. It is held on the **health-price vertical** already dispositioned for PeptideCompare (#8219), and the hold is recorded rather than softened because the data and the tools were good: the class, not the quality, is the reason.
- **Assured Books** (`com.assuredbooks/assured-books` **1.0.0 to 1.0.2**, named in the feed's own `assuredbooks.com` listings and last stamped **00:22:19Z** in this window) is held on the **SMB bookkeeping shelf carried by Avanciq**, with its evidence recorded: **401** carrying `Bearer resource_metadata="https://app.assuredbooks.com/.well-known/oauth-protected-resource/api/mcp"` and scopes `*:read *:write`, a protected-resource document naming the vendor's own authorization server, a documentation page at `assuredbooks.com/docs/connect-ai-apps` that specifies per-company connections and an API-key path, and a description of P&L, cash, receivables, bank rows, invoices and bills with approval.
- **West Kite** (`com.westkite/mcp` **1.0.3**, queue #8806) is held on the **US parcel and property class** carried by PropRaven: **401** with a `resource_metadata` pointer and **16 scopes** from `wk:data:read` to `wk:actions:write`, and a machine-written agent quickstart at `westkite.com/agent-quickstart.md` describing a free account with **$15** of credit, no card, and owner research billed from a balance.
- **Pipelinica** (`com.pipelinica/pipelinica` **1.0.0**, queue candidate) is held on the **cross-platform ad-data class**: **401** `invalid_token` with no `WWW-Authenticate` on the resource host, a protected-resource document on the suffixed route naming one scope (`read`), and a description covering Facebook Ads, Google Ads, GA4, TikTok and LinkedIn in one surface.
- **PublicRows SEO Data and Web Tools** (`com.publicrows/seo-data` and `com.publicrows/web-tools`, queue #8810 and #8811) sit on the **standing Apify actor-per-target transport hold**, since both remotes are `mcp.apify.com/?tools=publicrows/...` pay-per-row actors.
- **Docreel** (`io.docreel/mcp` **0.1.0**, queue #8805) is held as **documentation not read**: `initialize` answers **401** `Bearer realm="docreel"` with an instruction to send a project API key, and no tool reference was opened this pass, so no capability is claimed for a product that re-records help videos on every release.
- Held with the shelf named, from the queue: **Crafthall** (#8792) is a developer setup checker, **PostSyncer** (#8795) on the saturated social scheduling class carried by Auto Poster AI and SocialDesk, **Almighty 3D** (#8794) on the 3D and media-generation shelf, **Ezro guides** (#8793) on the AI-receptionist shelf, **MirrorSMS** (#8798) and **Taoswap** (#8799) on the consumer-app and crypto-data shelves, **TaskPocket** (#8802), **HabitPocket** (#8801) and **health-os** (#8808) on the personal-productivity shelf, **Ahem** (#8800), **OmniFire** (#8804), **Fastero** (#8797) and **k8s-guardian** (#8807) on the agent and developer-infrastructure shelf, **Snapchat Stories** (#8803) on the social-scraping shelf, **TVR carpets** (#8809) on commerce connectors, **ForAgent** (#8812) on the agent-directory shelf, and the eight `HTF` filings (#8783 to #8789) as one Apify actor-factory fleet on the standing transport hold.

## CorpusIQ listing status

Not re-measured this pass. The midday pass measured all six surfaces seven hours earlier and no listing surface has a publishing cadence inside that window, so re-printing those numbers would claim a check that did not happen. One new observation from this pass's own reading: a search of the BestAffiliatePrograms.cc sitemap for our name returned **zero** matches across **7,081** URLs, so our affiliate program is not in that directory, and the directory publishes a free submission path for programs.
