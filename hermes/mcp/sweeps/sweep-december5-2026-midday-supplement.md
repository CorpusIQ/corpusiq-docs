---
title: "MCP Server Discovery - December 5, 2026 (Midday Supplement)"
description: "Midday sweep: seven stamped arrivals in a thirteen-hour window, all seven new to the union, three first-of-class guides, and a feed that turned over two cards."
category: "Research"
added: 2026-12-05
source: "mcpservers.org /sitemap.xml and its fourteen server-bearing maps read 2026-12-05 at 18:00Z, plus priority-servers and remote-mcp-servers; the mcp.so /feed and homepage read the same hour; probes of mcp.pulsixai.io/mcp, mcp.mastros.online/mcp and api.medcp.app/mcp; the official MCP registry searched for all three"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-05"
---

# MCP Server Discovery - December 5, 2026 (Midday Supplement)

**The 11:00 MST tick, thirteen hours after the night pass closed its capture at 05:13Z. The window added seven products rather than seven hundred, and every one of them carries a stamp after the cutoff: this is a real arrivals window, not a curl carry-over. Three of the seven are first-of-class for this catalog, and they answer three different operator questions - what a building is insured for, what a seller already exported from a signed-in browser, and what the literature says.**

```
Window:        2026-12-05T05:13:11Z to 2026-12-05T18:00Z, about thirteen hours
Canonical:     18 maps named, 14 server maps read plus priority and remote, all 200
Shards:        41,632 raw <loc> across the fourteen numbered maps
Priority:      233 raw over 34 keys;  remote: 15 raw over 1 key
Union:         27,165 to 27,170, 7 additions and 2 removals
Stamps:        16,809 paired lastmod rows, 246 at or after the cutoff over 118 keys
New keys:      exactly 7 of those 118 are absent from the baseline
Feed:          200 at 159,381 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Shipped:       3 servers with guides
```

## Seven additions, all stamped

The keyed union moved **27,165 to 27,170**: **7 additions and 2 removals**. The two removals are `/servers/agentbeacon-sh-docs-connect` and `/servers/openpath-sh-docs-connect`, both `-docs-connect` documentation shapes of the kind earlier passes have recorded leaving and re-entering under different locale spellings, so nothing live left the directory in this window.

The additions are one story rather than a crawl artifact. **246** rows sit at or after the **2026-12-05T05:13:11Z** cutoff and collapse to **118** distinct keys; exactly **seven** of those 118 are absent from the previous baseline, and they are the seven additions. In other words, every product that entered the union in this window carries its own fresh record, and the other **111** stamped keys are re-stamps of listings the catalog and the directory already held.

Of the seven:

- **Three earn guides**: Pulsix Intelligence, Mastros and MedCP, below.
- **kadmo-gmbh/kadmo-plugin** is the MCP relay of an AI coding-agent platform (Kadmo), a plugin inside a developer tool rather than a business-data surface. It holds on the developer-tooling shelf.
- **content-camel-mcp** is the `-mcp` form of a card the feed carried under a 12/03 stamp and the night pass already recorded as a rollover. It is a re-entry, not an arrival, and holds on the content-generation shelf.
- **propheus/digital-atlas** and **utec-industry-resource-center-mcp** returned no readable description on the day: no detail page beyond the directory listing, no registry record found under either name, and no repository surfaced in a search. They are recorded as unreadable listings, which is what a directory that accepts self-service filings produces, and the next pass can disposition them if a surface appears.

## The feed turned over two cards

The feed answered **200** at **159,381 bytes** with **37** anchors over **37** distinct server slugs and **30** stamped cards. Two slugs differ from the night capture in each direction: **alpinedataworks-master-source-catalog** and **ohana** arrived, **cpa-sprint** and **posteverywhere** left the window.

**AlpineDataWorks** is a hosted intelligence server, published counts of 322 tools over 315 indices plus a catalog of roughly 93,000 APIs, data portals, services and MCP servers. That is a data-catalog and index surface, and the shelf already carries [Collibra](/hermes/mcp/servers/external/collibra-mcp/) for cataloguing, [Signal Lab](/hermes/mcp/servers/external/signal-lab-mcp/) and [Agentic Geo Mate](/hermes/mcp/servers/external/agenticgeomate-mcp/) for dataset discovery. Held on that shelf rather than measured, with the 322-tool count recorded as the vendor's own figure.

**Ohana** is a public, read-only vacation-rental server with listing search, listing detail and host profiles. Travel inventory is a consumer vertical, and the shelf carries the travel entries already catalogued, so it holds.

The homepage answered **200** at **306,695 bytes** with no slug cards in the served HTML this hour, which is a shape change from the JSON-LD card extraction earlier passes used, and `/new` answered **404** as it has since early December. Neither is a finding about the directory's inventory.

## Three ships, three different questions

- [Pulsix Intelligence - US Property Answers for Insurance, Lenders and CRE](/hermes/mcp/servers/external/pulsix-intelligence-mcp/) - **the first insurance-underwriting surface in this catalog: ten core tools and 97 across seven toolsets that answer what a property is exposed to, with FEMA's own layer behind the flood number and every priced workflow returning a free preview first.** Keyless `initialize` **200** as `pulsix-intel` **0.1.0** on protocol **2025-06-18** with no session header, a keyless `tools/list` of **10** tools in a **95,329-byte** body, a server card **200** declaring anonymous, bearer and OAuth modes, and registry `io.pulsixai/intelligence` **0.1.0**. Driven: `coverage_check` on **TX** returned **253** counties and **13,349,440** properties with permits in **17** of them, and on **DC** one county with **221,667** properties; `resolve_place` matched *1201 Fannin St, Houston, TX* at confidence **0.98** and returned `no_answer` for a Menlo Park address; `property_snapshot` returned an office of **651,717 sq ft** built **2006** owned by **BIII GSTREET LLC**, flood zone **X**, radar hail of an inch or more on **2** days since October 2020 with the largest **1.15 in** on **2024-05-28**, parcel **0012610000009**; `property_dossier` previewed **1** sale, **6** assessments, **100** permits and **2** loans with **12** items listed as missing and a full price of **40** credits; `quote` priced the flood underwriting packet at **200 credits ($2.00)** charged only on an answer; `find_workflow` returned **8** matching insurance workflows with their prices; `source_provenance` traced the flood layer to **FEMA** under an open licence; and `account_status` returned plan `anonymous` at **10 calls a minute and 100 a day**. Defects recorded: the `place` argument is an object and a plain string returns a validation error, and `source_provenance` refuses a state-shaped argument with its own three inputs named.
- [Mastros - Your Own Exported Social and CRM Data, Queryable](/hermes/mcp/servers/external/mastros-mcp/) - **the first surface here that reads what an account can already see and turns it into rows: 13 tools over 45 export types, with Sales Navigator leads at 35 fields, LinkedIn people at 60, WhatsApp messages at 16 and Instagram DMs at 34, and a file path that works with no account.** Keyless `initialize` **200** as `mastros` **0.1.0** on protocol **2025-06-18**, a keyless `tools/list` of **13** tools in a **33,851-byte** body, registry `online.mastros/mastros` **0.1.0** and a server card answering **404**. Driven: `list_export_types` returned **45** types with field counts read across LinkedIn, Sales Navigator, WhatsApp, Telegram, Instagram and TikTok; `start_export` on LinkedIn returned the ten intents and the statement that the run happens in the user's own browser on a click; `get_profile` returned **401** with *Sign in to Mastros to use your library*; `inspect_file` on a three-row CSV detected `telegram.profile` at confidence **0.536** against `whatsapp.profile` **0.292** and `facebook.person` **0.281**, flagged an unknown column rather than dropping it, and reported zero validation issues; `query_file` with a company filter returned **total 1**, *Grace Hopper, Navy, Admiral*, and the same tool with the wrong key name refused with the exact path `where.0.field`. Limits recorded: nothing in the library was read because that needs an account, `delete_export` is destructive, and the plans are the publisher's statement.
- [MedCP - PubMed, Clinical Trials and Drug Labels Behind One MCP](/hermes/mcp/servers/external/medcp-mcp/) - **biomedical literature was absent from this catalog and is now covered: eight declared tools over 33.8 million MEDLINE citations, 8.1 million full texts, 600,000 trial records, FDA and EMA drug data and 19,000 guidelines, with a free key and a 10,000-request day.** Keyless `initialize` answered **401** with `{"error":{"code":"missing_api_key",...}}` and `www-authenticate: Bearer realm="medcp"`, and the refusal body carried the attribution sentence plus `data_as_of 2026-12-05T17:41:44Z` and `last_update_file pubmed26n1756.xml.gz`; `/health` answered **200** with `database: ok` and both `rerank` and `vector` ready; registry `app.medcp/medcp` **1.0.0**; the server-card path returned an HTML interstitial rather than JSON. The eight tools, the REST routes, the 10,000-a-day and 60-a-minute limits, the 100 reranks a day and the mostly-French guideline corpus are the publisher's declaration from `llms.txt`, labelled as declared, because `tools/list` sits behind the key and creating an account is outside a sweep.

## Held with the shelf named

From the 111 re-stamped keys, the ones close enough to name: **mcp-court-docket-monitor** (mambalabsdev) would be the most interesting, a US court docket watcher, and holds until its endpoint can be measured because the class of litigation monitoring has no carrier here yet; **trt-clinic-prices** (founden-bot) holds on the health-price vertical already disposed of twice this week; **gpu-price-tracker** (united-compute) holds on the infrastructure-price shelf; and the remainder are single-purpose consumer and hobby listings of the shape a directory this size produces every day.

**Already catalogued and not re-entered:** content-camel (night rollover). **Listings re-measured:** mcpservers.org detail pages stayed **403** under the edge policy that has refused them since November 4, while the sitemaps answered **200** throughout; on mcp.so the feed and homepage answered **200** and `/new` answered **404**.
