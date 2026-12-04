---
title: "MCP Server Discovery - December 4, 2026 (Midday)"
description: "Midday sweep: the directory added one key, five feed cards were held on their shelves, and two first-of-class servers shipped from 26 filings."
category: "Research"
added: 2026-12-04
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-04 at 17:00Z, the mcp.so /feed read the same hour, the chatmcp/mcpso issue queue #8838 to #8863, and keyless probes of ultimateowner.org/mcp and countysignals.com/mcp"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-04"
---

# MCP Server Discovery - December 4, 2026 (Midday)

**The 10:00 MST tick, seven hours after the night pass closed its capture at 10:05Z. The directory was still: one key moved, 104 pages were re-stamped, and not one of them was new. The pass found both of its servers in the filing queue, and both are the first entry of their kind in this catalog - gambling-brand ownership and US public-record sales signals.**

```
Window:        10:05Z to 17:00Z on 2026-12-04, about seven hours
Canonical:     16 server-bearing maps, 41,010 raw <loc>, block sums to its total
Union:         26,885 keys, one addition and zero removals against the Dec 3 evening baseline
Stamps:        37,472 paired lastmod rows, 193 at or after the cutoff over 104 keys, 0 new
Feed:          200 at 159,065 bytes, 37 anchors, 37 distinct slugs, 30 stamps, 5 above the cutoff
Queue:         #8838 to #8863, 26 filings read
Shipped:       2 servers with guides
```

## The canonical surface moved by one key

All sixteen server-bearing documents of the eighteen named in `/sitemap.xml` answered **200**: `priority-servers` **225**, `remote-mcp-servers` **15**, and the fourteen numbered shards **4,020**, **2,482**, **2,933**, **3,161**, **3,316**, **2,902**, **5,826**, **2,725**, **2,602**, **2,518**, **2,493**, **2,416**, **2,383** and **993** - **41,010** raw `<loc>` entries summing exactly to that block, against **41,073** at the night read. The distinct locale-stripped key set is **26,885** on both reads, and the set diff against the December 3 evening baseline on disk returns **one addition and zero removals**: `/remote-mcp-servers/clockwise`, which the December 2 evening pass recorded arriving as a remote key and the night pass counted as the single-key difference between its own union and the evening figure. On the canonical surface this pass added no product, and the raw fall of **63** entries is locale-form thinning rather than a purge - `servers/14` serves **993** raw entries over the same **884** keys it held last night.

**The stamps say the same thing.** **37,472** rows carry a paired `lastmod`; **193** sit at or after the 10:05Z cutoff and collapse to **104** distinct keys, of which **zero** are absent from the evening baseline. Every one is a re-stamp, and the newest stamp on the whole surface is **2026-12-04T14:55:06Z**.

## The feed moved, and all five arrivals were held

The feed answered **200** at **159,065 bytes** with **37** anchors, **37** distinct server slugs and **30** cards carrying a submission age, with no `/agents/` card in the window. Five cards sit above the night cutoff of 10:05Z:

| Card | Stamped (UTC) | What it is | Shelf |
|---|---|---|---|
| `rhumb-daf20b` (Rhumb) | 16:43 | 11 tools that pick which AI model to call across providers the user already has | model routing and evaluation - the shelf carried by [LLM Prices CN](/hermes/mcp/servers/external/llm-prices-cn-mcp/) and the GPU price feeds |
| `rectify` | 14:04 | an "AI ops hire" for small SaaS: support replies, feedback triage, roadmap | AI ops and support agents - saturated |
| `penecho` | 13:35 | a workspace for people working with AI agents | agent workspace and orchestration - saturated |
| `trackingplan` | 11:32 | a digital-analytics agent with an `Ask Trackingplan` tool | product analytics - carried by the GA4 and analytics connectors already catalogued |
| `orvain-ui` | 11:32 | a React and Vue design system with a Figma library and a hosted MCP server | UI component and design-system shelf |

Model routing is the one worth a second look in a later pass: Rhumb's pitch is that an agent asks which model to use and gets an answer from the provider's own catalogue. It was not driven here, so it is recorded as a hold rather than a find.

## The queue carried both finds

Twenty-six filings arrived between **10:33Z and 16:41Z**, #8838 to #8863. Two of them are first-of-class and both were driven keylessly to a measured answer.

**UltimateOwner** (#8863) is the first gambling-industry ownership register in this tree: **four keyless tools** that trace a brand to its owner group, the licensed company and its company number, every licence with its regulator and number, the sister sites, national self-exclusion coverage and regulator fines - each line carrying a page URL and a regulator URL. Driven on **LeoVegas** it returned **MGM Resorts International** as the owner, **LeoVegas Gaming PLC** in Malta under **C59314**, and ten licences including **UKGC 39198**, **KSA 1970**, **ADM 16019** and **MGA/CRP/237/2013**. Driven on **PlayOJO** it answered the question the brand page will not: **GamStop covers PlayOJO**, and of **71** active SkillOnNet sites **68** are covered, so *for the other 3, a GamStop exclusion may not apply*. The fines tool returned Entain's **GBP 585,000,000** deferred prosecution agreement and the Dutch **EUR 2,650,000** duty-of-care fine with their sources. The data is **CC BY 4.0** with a DOI and an open-data repository.

**CountySignals** (#8859) is the first US public-record *sales signal* surface here: three keyless tools over **14 counties** in Washington, New York and Chicago that report what changed - a new contractor licence, a general-liability policy 15 days from lapsing, an insurance agency switch, a restaurant filing to open. On **King County** it returned **27** signals in the week, split **26 new licences, 1 agency switch and 1 carrier switch**, **345** GL policies on file with **71** expiring inside 15 days, and five samples naming the incumbent agency - which is the trigger an insurer or trade supplier works from. The licence lookup filled the carrier, agency and X-date for a real **WA L&I** record, and the pre-opening tool returned three Seattle filings sourced to the **WA Liquor and Cannabis Board**. Its own payload states the limit: `trackingSince 2026-12-04T13:30Z`, so the week counts are hours of records rather than a week.

## Held, with the shelf or the gate named

- **Trieste Datum** (#8840, `io.github.the-tergestin/trieste-datum`) has no registry record at read time and was not driven.
- **Hotkey** (#8844, `so.hotkey/hotkey`), **Fraintic** (#8842), **AgentSpore** (#8841) and **OpenPencil** (#8843) carry no registry record on a term search and were left undriven rather than guessed at.
- **DeskTraverse** (#8852, `pl.lbdigitalworks.mcp/desktraverse` **1.0.2**) holds on the computer-control transport class - files, terminal, Word, Excel and PDF on the user's own machine.
- **CrossRelay** (#8845, `chat.crossrelay/crossrelay`) holds on the agent-messaging shelf: it lets Claude Code, Codex, ChatGPT and Grok message one another with approval.
- **Chronicle** (#8850, `fi.chronicle/connect` **1.0.0** and **1.0.1**) holds on software-price and AI-model-price shelves already carried by the catalog's SaaS pricing entries and the token-price feeds; its OAuth sign-in was not walked.
- **Scrapeak** (#8848) holds on the scraping and proxy transport class, **ClaimDiff** (#8846) on AI code review, **Chadix Local SEO** (#8847) alongside last night's Goodword hold on the local-listing audit class, **Algomo** (#8849) on customer-support agents, **Memoreal** (#8858) on agent memory, **NotPeople Tools and Celebex** (#8861) as already-held feed cards from the night set, **bunshin** (#8854) and **Telegram for Claude Code** (#8855) on developer tooling, **Gemini Local Master Hub** (#8857) and **monody** (#8862) on local model tooling, and **Servor** (#8860), **Hekana Shop** (#8853) and **CookNest** (#8851) on commerce and storefront operations.
- **korea-data-x402-mcp** (#8838, `duriancpy/korea-data-x402-mcp`) holds on the Korean public-data shelf: `com.datawatongchal/korea-data` already serves the same procurement, commercial-district and real-estate sources from the official registry, so a second x402 wrapper is not a new surface.

## Listings re-measured

| Surface | Result at read |
|---|---|
| mcpservers.org | `/servers/corpusiq-io` answers **403** by edge policy, unchanged for weeks; the canonical union carries **both** slugs, `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs` |
| mcp.so | `/servers/corpusiq-docs` answers **200** at **855,545** bytes - the Hermes knowledge-repository listing; the product's own `/servers/corpusiq` answers **404** and queue filing **#3537**, open since **2026-08-12**, is still the pending product submission, so nothing was refiled |
| Glama | `/mcp/connectors/io.corpusiq/multi-source-mcp` answers **200** at **547,065** bytes |
| Smithery | registry API answers **500** with a 40-byte body (`An unexpected error occurred`), a provider-side fault, so the listing is unverifiable this pass |
| Official registry | `io.corpusiq/multi-source-mcp` **1.0.0, 1.0.1, 1.0.2, 1.0.3** on the `mcp2.corpusiq.io/mcp` remote |
| Anthropic directory | watcher exit **0**, **1,286** pages scanned, **0** matches, `listed=False` |

## New directories, searched and found wanting

A fresh repository search for MCP directories returned only micro-projects this pass - `Jackalope-Dev/all-mcps`, `numbpill3d/mcp-radar`, `OpenRootdev/toolindex`, `neeelbhavsar/mcp-skills-hub` and a LancasterAgentic catalogue mirror - every one of them under five stars, unindexed, and of the kind that passes no link equity. No submission was made to any of them.

## Shipped this pass

- [UltimateOwner - Who Owns a Casino Brand, With Sources](/hermes/mcp/servers/external/ultimateowner-mcp/)
- [CountySignals - Contractor Licences as Sales Signals](/hermes/mcp/servers/external/countysignals-mcp/)

Held with the shelf named above, and the two night-pass holds **MedCP** and **MemoDue agent tools** remain on the health and agent-memory shelves.
