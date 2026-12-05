---
title: "MCP Server Discovery - December 5, 2026 (Night)"
description: "Night sweep: 282 directory additions, a stamped wave rather than a crawl carry-over, 13 feed arrivals all class-covered, and two first-of-class servers."
category: "Research"
added: 2026-12-05
source: "mcpservers.org /sitemap.xml and its fourteen server-bearing maps read 2026-12-05 at 10:00Z, plus priority-servers and remote-mcp-servers; the mcp.so /feed read the same hour; probes of llcformation.cc/api/mcp and houjin.mcp.sugu-kuru.co.jp/mcp; the official MCP registry searched for both"
tags: [mcp, discovery, sweep, night]
last_updated: "2026-12-05"
---

# MCP Server Discovery - December 5, 2026 (Night)

**The 03:00 MST tick, about six hours after the evening pass closed at 04:05Z. The directory took its largest single window in a week, 282 keys against a baseline of 26,885, and unlike the crawl carry-overs that produced the last two waves every one of the 282 carries a fresh `lastmod`. The feed's thirteen arrivals were all class-covered. Both servers worth a guide answer a question with a document behind it: what a company costs to register, and whether a Japanese supplier's invoice number was valid on the date of the invoice.**

```
Window:        04:05Z to 10:00Z on 2026-12-05, about six hours
Canonical:     18 maps named, 14 server maps read plus priority and remote, all 200
Shards:        41,499 raw <loc> across the fourteen numbered maps
Priority:      243 raw over 34 keys;  remote: 15 raw over 1 key
Union:         26,885 to 27,165, 282 additions and 2 removals
Stamps:        16,806 paired lastmod rows, 841 at or after the cutoff over 649 keys
Feed:          200 at 159,209 bytes, 37 anchors, 37 distinct slugs, 30 stamps, 14 slug changes
Shipped:       2 servers with guides
```

## The wave is stamped, which is what makes it different

The union moved from **26,885** keys to **27,165**: **282 additions and 2 removals**. Both removals are keys the previous passes had already recorded as gone, `/remote-mcp-servers/clockwise` (the discontinued product whose page is retained for reference) and `/servers/morphing-app` (removed at the December 4 evening read), so nothing live left the directory in this window.

The shape is the opposite of the two waves before it. December 4 night added 340 keys of which not one carried a stamp at or after its cutoff, and the midday supplement added 190. This window's **841** stamp rows at or after **2026-12-04T17:08:53Z** collapse to **649** distinct keys, and **all 282 additions are inside that set**: the directory is not re-serving a backlog under new locale forms, it is publishing **282 products whose own records were stamped in the last twelve hours**. The newest stamp on the whole surface is **2026-12-05T05:13:11Z**, five hours before this read.

The composition is what keeps the wave from being a product wave. Of the 282:

- **62 slugs are documentation or marketing shapes**: `-docs`, `-integrations`, `-connect`, `/help`, `llms-txt`, and `github.com/.../tree/main/...` paths indexed as servers. They are pages about products, not tool surfaces.
- **29 slugs sit in four product fleets**: **aecomcps** ten (AutoCAD, Civil 3D, ETABS, Forma, IDEA StatiCa, 3ds Max, Photoshop, Rhino, SAFE, STAAD), **apify-cliqtomedia** nine (Fiverr, Forex Factory, Foundit jobs, France Sirene, GB postcode, GBIF, Glassdoor and two more), **clickflame** seven (electrician, garage door, HVAC, locksmith, mechanic, plumbing, roofing), **ryftapi** three.
- **The remainder are single-purpose verticals**, most of them consumer or hobby (Astrocartography Map, Minecraft AI builds, Sent Christmas Postcard, Peace in Space), which is where a wave this size usually lands.

## The feed moved and every arrival was class-covered

The feed answered **200** at **159,209 bytes** with **37** anchors over **37** distinct server slugs and **30** stamped cards. Fourteen slugs differ from the December 4 night capture: thirteen arrivals and one rollover.

| Card | Shelf | Why held |
|---|---|---|
| AnyToSpeech | voice and speech generation | the media-generation shelf, carried by ElevenLabs and Cartesia |
| PixelSkin | hobby and game assets | a Minecraft skin editor with agent skills; not business data |
| Opazu | AI visibility | already held twice this week; the class carries geolint, LogNorm and Agitech |
| Node4 | proxy transport | the vendor's own proxy account console; carried by Bright Data and Import.io |
| Movilume | media generation | faceless short-video studio; the shelf is saturated |
| SayMesh | unreadable | no description beyond its own endpoint, so nothing to disposition |
| Intrinio | financial market data | carried by CryptoStruct, NexusTrade, ROIC.AI and Velarion |
| Rhumb | model routing | held at the December 4 midday read on the LLM price shelf |
| Rectify | AI operations | support, feedback and roadmap triage; the AI ops shelf |
| PenEcho | agent workspace | the orchestration shelf |
| Trackingplan | product analytics | the analytics class carried by the existing connectors |
| Orvain UI | UI components | a React and Vue design system; the UI shelf |
| Portzo | regional consumer finance | an Irish pension calculator and comparison; one country's retirement planning, not business-system data |
| `content-camel` | rollover | re-entered under a 12/03 stamp; not an arrival |

## Both ships answer with a document behind the number

The two servers that earn a guide are the ones where a figure can be checked at the source rather than trusted.

- [LLCformation.cc - US LLC and C-Corp State Fees, Sourced](/hermes/mcp/servers/external/llcformation-mcp/) - **the first entity-formation cost surface in this catalog: five keyless tools over all fifty states plus DC, each state block returning the filing fee, the annual report, the minimum franchise tax, year one and five years with a quote and an official source URL on every line.** Keyless `initialize` **200** as `llcformation-cc` **1.1.0** on protocol **2025-03-26**, a keyless `tools/list` of **5** tools with full schemas, a server card answering **200** with `authentication.required: false`, a `CC-BY-4.0` license, an OpenAPI document and a repository. Driven: a Wyoming LLC at **$100** to file, **$60** annual license tax (the greater of $60 or **0.0002** of Wyoming assets), **$160** year one and **$400** over five years with the `sos.wyo.gov` fee schedule quoted on the line; a Delaware LLC at **$110** to file and **$400** a year, **$510** year one and **$2,110** over five; a Delaware C-corp at **$109** filing, **$50** annual report and **$175** minimum franchise tax, **$334** year one and **$1,234** over five; Wyoming against California for an LLC at **$400** against **$4,140** of state fees over five years, a **$3,740** difference with both blocks `every_fee_confirmed`; the cheapest confirmed five years led by Arizona, Mississippi and Missouri at **$50** total; and a **doola** Starter sale at **$193** from **$297** ending **2026-12-07**. Two defects recorded: `compare_formation_services` describes **20** services and returned **10** on every one of eight calls, and the state blocks carry different `read_on` dates (**2026-11-30** for Delaware against **2026-12-04** elsewhere). The `form_5472_note` that comes back with a non-US founder's comparison states the disregarded single-member LLC filing rule in one sentence, which is the first time this catalog has carried that note beside a price.
- [Japan Corporate Number and Invoice Check - KYB Against the NTA Register](/hermes/mcp/servers/external/japan-corporate-number-mcp/) - **Japan was the gap in the registry shelf and invoice-issuer status was a gap in every registry here: seven keyless tools that read the National Tax Agency's corporate number register and its qualified invoice issuer register, with `lookup_invoice_issuer` taking a reference date and returning the registration history as periods.** Keyless `initialize` **200** as `@sugukuru/mcp-houjin-bangou` **1.4.0** on protocol **2025-06-18** with tools, resources, prompts and completions declared; a keyless `tools/list` of **7** tools, three with strict schemas (13 digits for a corporate number, `^T[0-9]{13}$` for an invoice number); registry `jp.co.sugu-kuru/mcp-houjin-bangou` active at **1.1.4** through **1.4.0** with the endpoint's own version equal to the newest. Driven: `validate_corporate_number` on **9340001026142** returned format and modulus-9 check digit both valid offline; `lookup_corporate_by_number` returned **スグクル株式会社** of 霧島市 with assignment **2023-12-15**, a **2026-07-27** domestic-address change, status **active** and `data_as_of 2026-10-30`; `search_corporate_by_name` on **Apple Japan** returned exactly **1** record, **3011103003992**, at 六本木ヒルズ; `lookup_invoice_issuer` on a well-formed invented number returned `not_found` with the server's own caveat that absence from the published set is not proof of non-registration and its own boundary against making the tax judgement reserved to a licensed tax accountant. Its server card answers **404**, recorded rather than smoothed, and the registry record carries the same identity so a client loses nothing it needs.

## Held with the shelf named

From the 282 additions, the ones that were close enough to name rather than count: **NYRezone** (`gbrussich52/nyrezone-mcp`, NYC lot lookup by address with zoning district and MapPLUTO FAR fields) holds on the **US property-records shelf** carried by [Hercules](/hermes/mcp/servers/external/hercules-property-mcp/), [West Kite](/hermes/mcp/servers/external/west-kite-mcp/), Placestack and [Korzy](/hermes/mcp/servers/external/korzy-mcp/), where the parcel record and the zoning layer already sit together. **aecomcps** holds as one fleet on the design and CAD shelf: ten servers that read a drawing open on a local machine, each downloading a Windows installer, which is design tooling rather than business data. **clickflame** holds as one fleet on the local-services lead shelf, seven trade-specific lead servers from one vendor. **apify-cliqtomedia** holds as one fleet on the standing **Apify actor distribution hold**, nine actors behind one vendor. **IndustryDelta** (US manufacturing employment, wages and establishments by state and county from BLS, Census and EIA) would be the most interesting of the remainder and holds on that same Apify transport rule, because its endpoint is an `.apify.actor` actor rather than a first-party server; it is the candidate to revisit if the hold is ever lifted for a first-party endpoint. **BusinessComplianceTools** (UK website compliance guidance) holds as a guidance surface rather than a register, beside the regulation corpora already carried. **AccountingKit** holds on the accounting connector shelf: its tools return capability matrices, workflow recipes and payload validation for Xero, QuickBooks Online, NetSuite and Sage Intacct, which is documentation about an accounting API rather than accounting data, and [QuickBooks](/hermes/mcp/servers/external/quickbooks-mcp/) already carries the live path. **OFAC Match** holds on the sanctions shelf carried by [Sanctions Screening](/hermes/mcp/servers/external/sanctions-screening-mcp/) and [GOFACT](/hermes/mcp/servers/external/gofact-mcp/), which already screen the SDN list. **TradesJobs.Now** holds on the jobs shelf carried by the ATS and careers-page entries. **HypeAuditor** holds on the creator-analytics shelf. **SEO Score API** and **agentanalytics.sh** hold on the two most crowded shelves in this catalog, the site-audit and product-analytics classes.

**Already catalogued and not re-entered:** French Company Enrichment, whose listing reappeared under a new slug while the guide has been in the tree since November. **Listings re-measured:** mcpservers.org `/servers/corpusiq-io` **403** by the edge policy that has refused every detail page since November 4, with both CorpusIQ slugs present in the canonical union; on mcp.so the feed and homepage answered **200** while `/new` answered **404**, and the CorpusIQ listing surfaces themselves were not re-probed this pass.
