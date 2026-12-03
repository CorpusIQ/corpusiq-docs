---
title: "MCP Server Discovery - December 2, 2026 (Evening)"
description: "Evening sweep: five new keys, four of them late-stamped, eleven feed cards all held on class, and FileClerk catalogued."
category: "Research"
added: 2026-12-02
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-02 at 04:01Z, the on-disk baseline capture written 2026-12-02 at 11:35Z, the mcp.so feed, the chatmcp/mcpso issue queue, the official MCP registry, and the keyless endpoint of FileClerk with nine tools driven against two companies"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-02"
---

# MCP Server Discovery - December 2, 2026 (Evening)

**The 21:00 MST tick, about eleven hours after the midday pass closed its capture. The index grew by five keys and shrank by nine raw entries at the same time, four of the five keys carry a stamp from before the previous capture, and not one of the eleven feed cards was a product this catalog does not already cover by class. One server was catalogued, and it is the first entry here that answers "what is due" rather than "who are they".**

```
Window:        17:00Z on 2026-12-02 to 04:01Z on 2026-12-03, about 11 hours
Canonical:     16 server-bearing maps, 40,381 raw <loc>, block sums to its total
Union:         26,234 keys against 26,229 on the 11:35Z baseline
Delta:         5 additions, 0 removals
Stamps:        24,075 paired lastmod rows, 138 at or after the 17:00Z cutoff, 0 new keys
Feed:          36 anchors, 36 distinct slugs, 30 stamps, 11 above the midday set
Queue:         #8674 to #8711, 38 filings
Shipped:       1 server with a guide
```

## The canonical surface: five keys, four of them late-stamped

`/sitemap.xml` names **18** documents, of which **16** carry server entries: the fourteen numbered shards, `priority-servers`, and `remote-mcp-servers`. `static.xml` and `skills.xml` are not server maps. The per-map block sums to its own raw total exactly, **40,381**:

| Map | Raw | Distinct | Map | Raw | Distinct |
|---|---|---|---|---|---|
| priority-servers | 253 | 34 | servers/8 | 2,699 | 2,000 |
| servers/1 | 4,009 | 1,987 | servers/9 | 2,595 | 2,000 |
| servers/2 | 2,513 | 1,990 | servers/10 | 2,542 | 2,000 |
| servers/3 | 2,968 | 1,994 | servers/11 | 2,514 | 2,000 |
| servers/4 | 3,176 | 1,999 | servers/12 | 2,392 | 2,000 |
| servers/5 | 3,372 | 1,996 | servers/13 | 2,320 | 2,000 |
| servers/6 | 2,889 | 2,000 | servers/14 | 288 | 233 |
| servers/7 | 5,836 | 2,000 | remote-mcp-servers | 15 | 1 |

Two numbers moved in opposite directions, and both are reported. The raw count **fell 9** from the midday read (40,390 to 40,381) while the keyed union **rose 5** (26,229 to 26,234): the numbered maps shed locale-form duplicates across `servers/1` (4,043 to 4,009), `servers/8` (2,747 to 2,699) and `servers/9` (2,610 to 2,595) while `servers/14` filled from **229 to 233** keys and `servers/13` moved 2,313 to 2,320 raw at an unchanged 2,000 distinct. A raw delta on this platform is never an arrivals count, and this pass is a clean example.

The five additions:

- `servers/duobox-mcp`, `servers/okidoio-mcp`, `servers/whatsapp-agent-whatsapp-crm-team-inbox-mcp` and `servers/luxatolls/maldives-resorts-mcp`, all inside `servers/14`
- `remote-mcp-servers/clockwise`, which carries no `lastmod` at all

**The four shard keys were written at 12:07Z, before the midday capture, and the midday map did not serve them.** Their stamps read `2026-12-02T12:07:29Z`, `12:07:20Z`, `12:07:14Z` and `12:07:10Z` - inside the 11:35Z to 17:00Z window - yet `servers/14` read 229 distinct at 17:00Z and reads 233 now. That is index lag recorded rather than smoothed: the stamp dates the write, the key set dates the arrival, and only the second one is an arrival signal.

The stamp layer agrees that the window itself is quiet. **24,075** of the 40,381 rows carry a paired `lastmod` (the locale forms in several maps serve rows without one), **138** rows sit at or after the 17:00Z cutoff and collapse to **98** distinct keys of which **zero** are absent from the baseline, and the newest stamp anywhere on the surface is **2026-12-02T21:30:49Z**. Widening the cutoff back to the baseline at 11:35Z returns **485** rows over **346** keys, and exactly **four** of those keys are new - the four `servers/14` slugs above.

## The feed: eleven cards, eleven holds

mcp.so `/feed` answered **200** at **156,881 bytes** with **36** card anchors over **36** distinct slugs and **30** paired stamps. Eleven cards carry a stamp after the midday read's newest of **16:45Z**, and every one of them lands on a class this catalog already carries:

| Stamp (UTC) | Slug | Resolution and disposition |
|---|---|---|
| 17:06 | sh-consulting-bulk-dmarc-checker | `consulting.sh/bulk-dmarc` **1.1.0**, DMARC and SPF across up to 25 domains. The email-authentication shelf is carried by [NovaMX](/hermes/mcp/servers/external/novamx-mcp/), [How Is MCP](/hermes/mcp/servers/external/how-is-mcp/) and the IMAP checkers. |
| 17:16 | forexdemo-com | `com.forexdemo/forexdemo` **1.0.0**, trading calculators plus research on 59 brokers. Finance-rate shelf. |
| 19:53 | z-api-omni | `io.github.codespar/mcp-z-api` **0.2.2**, WhatsApp messaging and contacts. [WhatsApp Business Tools](/hermes/mcp/servers/external/whatsapp-business-tools-mcp/) carries the class. |
| 20:03 | loquela-remote | `io.github.koaque/loquela-remote` **1.1.1**, private speech-to-text in 25 languages, US beta with paid minutes. Transcription shelf already carried. |
| 20:03 | scenetra | `io.github.scenetra/scenetra-mcp` **0.1.0**, image and video boards across 50+ models routed to the lowest price. Media-generation class. |
| 21:46 | echoswap | `io.github.Ryscott/echoswap` **0.3.0**, a sourced counter-perspective on a claim. Keyless `initialize` answered **401** *Missing or invalid API key*, so its behaviour could not be measured and nothing is claimed. |
| 23:23 | meatless-tools | No registry record. Consumer food search, not a business data surface. |
| 23:55 | spreo-mcp | `io.spreo/mcp` **1.0.0**, collaborative whiteboards. Canvas and collaboration class carried. |
| 01:17 | felix-by-daywellfelix-by-daywell | No registry record under the vendor or product name. Unresolved from the card. |
| 02:01 | mailmanapi | `com.mailmanapi/mailmanapi` **0.1.2**: US letters, Certified Mail with electronic Return Receipt, postcards, keyless `initialize` **200** over SSE with an instruction that says `send_mail` makes a draft, the person approves it, `approve_mail` needs an owner-enabled auto-send key and `cancel_mail` returns `too_late_to_cancel` after print. **The strongest hold of the pass** and a better-built member of a shelf that already holds six entries ([Print and Mail Company](/hermes/mcp/servers/external/print-and-mail-company-mcp/), [Pendpost](/hermes/mcp/servers/external/pendpost-mcp/), [Postfleet](/hermes/mcp/servers/external/postfleet-mcp/), [PostMCP](/hermes/mcp/servers/external/postmcp-mcp/), [Ravenpost](/hermes/mcp/servers/external/ravenpost-mcp/), [Unipost](/hermes/mcp/servers/external/unipost-mcp/)). Held on class, with the approval flow noted for whoever drives it first. |
| 03:50 | pimvizo | `com.pimvizo/pimvizo` **1.0.0**, a design canvas for UI, social cards, icons and fonts with SVG, React and PNG export. Design shelf. |

The five canonical additions resolve the same way. `duobox-mcp` is `io.duobox/mail` **1.0.1**, business email on your own domain for agents, and `/v1/mcp` answers **401** *missing authorization header*, so it is OAuth or token gated inside a shelf that already holds more than thirty mailbox entries. `okidoio-mcp` and `whatsapp-agent-whatsapp-crm-team-inbox-mcp` have no registry record and stay unresolved from a sitemap line. `luxatolls/maldives-resorts-mcp` is `com.luxatolls/resorts` **1.1.0**, the travel product held as a feed card on December 1, now arriving under its own canonical slug - a slug acquisition, not a new product. `remote-mcp-servers/clockwise` has no registry record and no stamp.

## Catalogued: FileClerk

- [FileClerk MCP - UK Company Deadlines and Filed Figures](/hermes/mcp/servers/external/fileclerk-mcp/) - **nine keyless tools over the Companies House register where every deadline carries its own basis: `register`, `estimate` or `inferred`, with the rule page and the filing behind it.** Keyless `initialize` **200** as `uk.co.fileclerk/filing-tools` build **202612021502** on protocol **2025-06-18**, against a registry record running **0.1.0** (2026-11-24) to **0.5.14** (2026-12-01T20:13:57Z, `isLatest`); a keyless `tools/list` of **10** tools, nine read and one waitlist. Nine reads driven on **TESCO PLC (00445790)** and **ISOROBOT LIMITED (13106211)**: the plc's calendar returned `all_clear` with a CT600 estimated for **2027-02-28** over an accounting period five days long of twelve months and the mean-date assumption stated in the payload, plus register rows for the confirmation statement, annual accounts, AGM and modern slavery statement each carrying `evidence_url` and `filing_url`; its five filed years gave turnover **73,712,000,000**, profit **1,787,000,000**, net assets **11,457,000,000**, cash **2,515,000,000** and working capital **-5,846,000,000**, with employees **null** in the two newest years and **337,518** in 2023/24 as tagging variance rather than a disclosure change; `run_company_tools` read `software_2028` as **`must_move`** off a **paper** filing route, priced the next late-filing trigger at **£750** on **2027-08-27**, sized the company **large** with no audit exemption, and walked the strike-off questions with two statutory bars named; the micro-entity showed the other end of the register with net assets **100**, one employee, turnover and profit **null**, `pl_filed` **false** and accounts approved **28 days** after signing. **Four limits recorded:** `search_officers` for "Ken Murphy" returned **nine** distinct ids under one name with nothing to tell them apart, `get_related_companies` reads only FileClerk's own lookup cache and returned empty for the largest retailer in the country, `/mcp/account` answered **401** keylessly with the tax calculators, alerts, exports and filing tools behind it, and every HMRC date is an estimate the payload says cannot see HMRC records. Rate: **60** lookups and **600** name searches an hour per caller, **1,000** lookups on a free account.

## The queue: 38 filings, one carried in full

The queue ran **#8674 to #8711**, **38** filings, unbroken from the midday pass's #8673. **mcp-form-5500-benefit-plans** is one of the five Mamba Labs Apify-actor filings in this window and the only data surface among them, and it is already carried in full by the [Open5500 entry](/hermes/mcp/servers/external/open5500-mcp/), so it was not duplicated. The Apify actor-per-target exclusion covers the other four of that fleet (`mcp-wikidata-company-facts`, `mcp-us-warn-layoff-notices`, `mcp-hn-who-is-hiring-jobs`, `mcp-clinical-trials-sponsor-pipeline`).

The rest were held with the class or gate named:

- **Storika** (`ai.storika/storika`, OAuth) - creator discovery, campaigns and DMs; the creator-marketing shelf.
- **Transaction Explainer** (`dev.changefeed/transaction-explainer`) - Ethereum and Base transactions explained, status free and the explanation **$0.01 USDC** over x402; the crypto shelf.
- **Frontier Tech Intelligence** - monthly rankings of **3,000+** AI infrastructure, humanoid, robotics and space companies; research shelf.
- **Bordfeed** and **AI Training Pay** - job feeds: one hosted with OAuth and a workspace picker, one keyless over **16** platforms with median pay by field. The job-data shelf is carried.
- **Rivalead** - competitive-intelligence workspaces with per-user workspace tokens; the competitive-intel shelf.
- **ShipBastion Launch Audit** (keyless), **LinkPreflight**, **AgenticCart** (store AI-readiness, keyless), **Fame4You** (SEO and GEO check, keyless) - four audit-and-scoring surfaces, a shelf this catalog carries many times over.
- **SignThis** - electronic signatures, carried by the Signatoro entry.
- **China Tax Knowledge Base** - tax and accounting reference behind OAuth 2.1 with a **14-day** trial, self-serve signup requiring a mainland **+86** number; regional tax shelf and not reachable from a non-mainland account.
- **Talira** (software search), **Instinct** (local Rust coding memory), **rust-anything**, **Nabrila**, **React MotionKit**, **ShowOffer** (GitHub activity reports), **GetABrain**, **DocuGen**, **Cublet Cleaner**, **Horosa Skill** - developer tooling and local stdio utilities.
- **Privacy Compliance Assistant**, **ASVS Security Assistant**, **PCI DSS Compliance Assistant** - three local stdio guides from one author; the compliance shelf, not a customer data surface.
- **Neotask**, **Eventu**, **ifact**, **ParCAD**, **World Class Residences**, **ProofPerps** (simulated perps), **Coil** (stock scanner), **GiftSniper**, **Pico** (Casper payments), **FORUM** - productivity, events, travel, CAD, trading and other consumer or infrastructure surfaces, each on a shelf already carried.

## Listing checks

Measured this pass, not inherited:

| Surface | URL | HTTP | Presence |
|---|---|---|---|
| mcp.so (docs listing) | `mcp.so/servers/corpusiq-docs` | **200**, 856,497 bytes | Present, and it is the Hermes knowledge-repository listing rather than the product |
| mcp.so (product) | `mcp.so/server/corpusiq`, `/server/corpusiq-io` | **404** both, 23,986-byte shell | Not listed; queue filing **#3537** open since 2026-08-12 |
| Glama | `glama.ai/mcp/connectors/io.corpusiq/multi-source-mcp` | **200**, 547,772 bytes | Present |
| Official MCP Registry | `registry.modelcontextprotocol.io/v0/servers?search=corpusiq&version=latest` | **200** | `io.corpusiq/multi-source-mcp` **1.0.3** on the `mcp2.corpusiq.io/mcp` remote |
| mcpservers.org | sixteen server maps | **200** | `corpusiq-io` and `corpusiq/corpusiq-docs` both present in this pass's canonical; `/all` remains **403** by edge policy |
| Smithery | `registry.smithery.ai/servers?q=corpusiq` | **500**, 40 bytes | Unverifiable this pass, provider fault rather than a delisting |

No submission was made: nothing unlisted was fixable by one, and the two dead product slugs already carry an open filing.

## Counts

```
Raw <loc>:      40,381, block sums to its own total (40,390 at the midday read, -9)
Per-map:        16 documents, 14 numbered shards, servers/13 at 2,000, servers/14 at 233
Union:          26,234 against 26,229 on the 11:35Z baseline, 5 additions, 0 removals
Late-stamped:   4 of the 5 additions carry 12:07Z stamps from before the midday capture
Stamps:         24,075 paired rows, 138 at or after 17:00Z, 0 new keys, newest 2026-12-02T21:30:49Z
Feed:           36 anchors, 36 distinct, 30 stamps, 11 above the midday set, 0 shipped
Queue:          38 filings, 1 already carried, 37 held with the class named
Listings:       6 surfaces measured, 4 present, 1 unverifiable, 1 edge-blocked
Shipped:        1 server, 1 guide
Guide tree:     1,336 to 1,337 directories
```

Next sweep: the December 3 night pass at 03:00 MST.
