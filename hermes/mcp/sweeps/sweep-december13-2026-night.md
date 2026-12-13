---
title: "MCP Server Discovery - December 13, 2026 (Night)"
description: "Three guides from a quiet directory: a medical-bill audit, Spain's MLS with sold-price benchmarks, and 123 official Mexican sources."
category: "Research"
added: 2026-12-13
source: "mcpservers.org /sitemap.xml index read 2026-12-13 at 10:00Z naming twenty maps, its sixteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and diffed against the 30,878-key capture written at 04:04Z; mcp.so /feed read at 10:02Z at 155,005 bytes; chatmcp/mcpso issues #9615-#9687 listed at 10:06Z with forty bodies read; POST initialize, tools/list and forty tools/call requests against usebillback.com, getsaaswatcher.com, thenls.com, omona.tech, api.origamipop.app, incrediblefi.com, miloprep.com, sipiteno.com and cloud.coinrule.com"
tags: [mcp, discovery, sweep, night, finance, business-operations, real-estate, mexico, keyless]
last_updated: "2026-12-13"
---

# MCP Server Discovery - December 13, 2026 (Night)

**The directory moved by nothing and three servers were worth cataloguing, all keyless and all about a number a business owner already knows is wrong: a medical bill, a property valuation, a supplier's public record.**

```text
Window:     2026-12-13T04:00Z to 2026-12-13T10:00Z, six hours
Documents:  18 server-bearing, all 200 (sixteen numbered shards, priority, remote)
Raw:        45,630 <loc> under /servers/ (45,382 shards + 248 priority)
Union:      30,876 locale- and fragment-normalised keys
            0 additions, 1 removal against the 04:00Z canonical
Stamps:     0 lastmod rows at or after the 04:00Z cutoff
Feed:       200 at 155,005 bytes, 36 anchors over 36 distinct slugs, 1 in
Queue:      #9615-#9687, 73 filings, forty bodies read
Shipped:    3 servers with guides
```

## The directory: flat inside the window, and the index grew outside it

The index at `/sitemap.xml` names **twenty** maps. Eighteen are server-bearing - sixteen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml` - and all eighteen answered **200**. The shards carry **45,382** raw `<loc>` rows and priority holds **248**; the union of locale- and fragment-normalised keys came back at **30,876**.

Against the capture written at **04:04Z** the per-map distinct counts are identical, **0 additions** and **1 removal**: `clockwise`, a slug held on **December 11** because its published endpoint `mcp.getclockwise.com` had no resolvable address, is gone from every map. Nobody should read that as a delisting decision by the vendor; it is an absence in the index, and the earlier hold stands on its own evidence.

The number that looks like one belongs to two published passes, not to this one. The last *night* sweep read **thirteen** numbered shards and a **28,776**-key union on **December 12** at **10:00Z**; tonight's index carries **sixteen** shards and **30,876** keys. That **+2,100** is fully attributed: the December 12 **midday** pass recorded **765** directory additions and the December 12 **evening** pass recorded **1,338**, both published on main (PRs #813 and #816), and **765 + 1,338 = 2,103** reconciles inside normalisation noise. Recording that is the point of the paragraph: the clone this pass opened from was stale by those two merges, and the first read of the key delta looked like an unaccounted eighteen-hour wave until the catalogue was fetched. Nothing outside this window is unattributed, and the wave itself decomposes into **109** domain-style slugs, **84** `owner/repo` slugs, six `apify-com-*` actors and a long tail of single-purpose developer utilities.

`lastmod` is quieter than it has ever been: **42,161** rows carry a stamp and **not one** sits at or after the **04:00Z** cutoff. The set diff carried this pass.

## The feed: one arrival, five earlier cards driven

`/feed` answered **200** at **155,005 bytes** with **36** anchors over **36** distinct slugs and **30** timestamps. **One** card arrived inside the window: `miloprep-exam-reference` at **08:31Z**. Five more cards sit above the last published capture and below this window; each was driven rather than assumed.

| Card | Fate |
|---|---|
| `miloprep-exam-reference` | held, exam blueprint and FAQ reference for actuarial and professional exams, education shelf |
| `origamipop-rent-roll-t-12-api` | held with the handshake measured, see below |
| `incrediblefi-personal-loan-marketplace` | held, eight keyless tools on the consumer-lending shelf |
| `agent-prechecks-by-sipiteno-75dcff` | held, **359** tools, every one metered through x402 on Base |
| `reseeko` | held, **401** `unauthorized` at `initialize` |
| `aeropartsbridge-com`, `affectionplus-com` | held, parts catalogue and a dating surface, both outside the operator catalog |

**OrigamiPop** is the one worth naming. `initialize` answered **200** in **512 ms** as **origamipop-rent-roll-t12 1.0.0** with **4** keyless tools - `read_rent_roll`, `get_read`, `cross_check`, `get_account` - and the product is the right shape for this catalog: a commercial rent roll or T-12 operating statement (PDF, Excel, CSV) read into checked JSON, and a rent roll cross-checked against a T-12. It is held **for lack of a document to drive**, not for lack of interest: a tool that only answers once a file is uploaded cannot be measured from an empty call, and a guide written from the tool descriptions would be the kind of page this catalog refuses.

## The queue: seventy-three filings, forty bodies read

Issues **#9615** through **#9687** were filed inside the window. Forty bodies were read. The four shipped are below; the rest decompose into fleets and out-of-scope shelves.

- **SaveYourClicks** filed four Google connectors in one minute (**#9629** GSC, **#9630** GSC full archive, **#9631** GA4, **#9632** Google Ads), each behind its own protected-resource document. Held as one fleet on the search-data shelf, which already carries the direct GSC and GA4 surfaces this catalog uses.
- **Finatic** filed twice (**#9623** developer MCP at `api.finatic.dev/mcp/developer` with twelve public docs tools, **#9665** portfolio MCP at `api.finatic.dev/mcp`). The portfolio endpoint is the one the evening pass measured at **401** with a protected-resource pointer; the developer endpoint is docs-only. Held until an account exists to read a portfolio.
- **The NLS** (**#9615**, `com.thenls/mls-spain`) shipped. **BillBack** (**#9647**) shipped. **Omona Datos MX** (**#9669**) shipped. **SaaS Price Watcher** (**#9617**) was shipped by the December 12 evening pass (PR #816) before this pass reached it; it was re-driven here and stands as published, so it is not re-catalogued.
- Held on named shelves: **GoalPrior** (football match probabilities), **SignalGrid** (**8** keyless tools but the hiring-signals envelope is already catalogued by Hiring Signals, Nov 27), **Faxo** (fax delivery), **Slatemark** (writing surface), **InvisibleBraces** (consumer aligner prices), **Peeve**, **Wild Devs**, **Quantus Cloud** and **Sparkle by PlugBarn** (hosting and app-building lanes), **koigrid** (**401** with an OAuth discovery), **Clic'n Done PDF**, **Sophena** (**SMS**, `api.sophena.ai`), **La Rând** (Moldova booking), **Kshan**, **VibeAsk**, **Demofy**, **TraderForecasts**, **Sheriff Check** (crypto token scanning, crypto shelf saturated), **NotaMCP** (Brazil invoices, class-covered by FatturaPA and NotaFiscal surfaces), **ZATCA Kotlin** (local stdio, Saudi e-invoicing, catalogued class), **Stratos** (macOS-only local build), **ruleforge**, **battle-training-tools**, **GameKit**, **MakersMCP**, **Trenbase**, **StickyWall**, **/context** (`com.slashcontext`, prompt-context plumbing), **Burs-IA**, **agent-ready by Scelto**, **VidSnap**, **Suited Fours**, **Memory OS AI**, **Transita**, **Stadiq**, **VetoLoom**, **wpagent-mcp**, **specpack**, **webhook-toolkit**, **vibecheck-mcp**, **api-shadow**, **Diamond Exch** and **Fancy Odds** (betting exchange), **free-api-list**, **GlycoTrace**, **HVO**, **FindMyBedding**, **EVLease**, **NanoIP**, **BeamWeft**, **Apify commercial data fleet** (six actor slugs, hold class).

## Ships

**[BillBack MCP - A Medical Bill Checked Before It Is Paid](/hermes/mcp/servers/external/billback-mcp/)** is the healthcare pass. Four keyless tools. Measured: `initialize` **200** in **695 ms** as **billback 1.0.0**; a bill with `99284` printed twice returned `level: likely`, *"Charged 2 times: code 99284 on 10/02/2026"* and `money_found: 2840.0`; a matching-provider pair returned *"asks for $350.00 more than your insurer says you owe - Bill: $600.00. Insurance statement (EOB): $250.00"*; an EOB carrying **CO-50** returned the appeal path with **180**-day and **60**-day windows; and every call with a household size and income returned the poverty-line ratio - **176%** at **$58,000** for four people - with the **IRS 501(r)** **240**-day window. Three defects recorded, including `is_itemized: true` not being honoured on a single-line bill.

**[The NLS MCP - Spain's MLS With Sold-Price Benchmarks](/hermes/mcp/servers/external/the-nls-mcp/)** is the real-estate pass, the catalog's first Spanish listing service. Twenty-three keyless tools. Measured: `list_areas` returned **388** areas with Marbella at **847** properties; `search_properties` read *"3 bed villa with sea views"* back as *villa · 3+ beds · with Sea views* and returned **9** listings led by a **€1,395,000** villa with 4 beds and 195 m²; `get_market_intelligence` returned a sold benchmark of **€5,044/m²** on **3,954** observations at **+11.9%**, **358** eligible listings at a **€3,990,000** median asking price and **179** median days on market, beside land-registry volume of **8,241** sales in **2026Q3** at **-4.8%**; `get_buying_costs` priced a **€450,000** resale at **8%** ITP (**€41,850** total, **9.3%**) and the same price as new build in Andalucía at **IVA 10% + AJD 1.2%** (**€56,250**, **12.5%**); `estimate_mortgage` returned **€1,726** a month with a **29.6%** payment-to-income at **€70,000**. Two counts and two trends are reported rather than reconciled, each with its source.

**[Omona Datos MX MCP - 123 Official Mexican Sources](/hermes/mcp/servers/external/omona-datos-mx-mcp/)** is the company-data pass. Five keyless tools in Spanish. Measured: `listar_fuentes` returned `total: 123` at `corte: 2026-12-12` with the licence, cut-off, served tables and US equivalent per source - federal budget **22,702** rows, ASF audits **65,366** rows, concessions **8,583** rows under **CC-BY-4.0**; `empresa` on Grupo Bimbo consulted **60** sources and returned rows from **inegi-denue** (**13**), **profeco-quejas** (**2**) and **cna-resoluciones** (**11**) with the warning that *not being in a source proves nothing*; `buscar` on `tequila` returned `total_aprox: 953` and reached **sat-lista-69**; `describir_fuente` quoted the SAT's own open-data licence sentence with the **Ley General de Transparencia** article. One defect recorded: `rfc` came back empty for a named filer in version **0.1.0**.

## Listings

Both CorpusIQ slugs remain in the canonical and the registry record `io.corpusiq/multi-source-mcp` is unchanged. No submission was made this pass; the submission queue was read and nothing in it changes the operating position.

## External catalog

Three guide directories added: **1,432** guide directories across **1,586** Markdown entries, measured after this pass, against **1,429** directories and **1,583** entries on main at open.
