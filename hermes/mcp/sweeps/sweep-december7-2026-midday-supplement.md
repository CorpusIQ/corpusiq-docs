---
title: "MCP Server Discovery - December 7, 2026 (Midday Supplement)"
description: "Midday supplement: 5 additions and 3 removals, none a new product, plus three ships - VAT validation, seat pricing and construction analytics."
category: "Research"
added: 2026-12-07
source: "mcpservers.org /sitemap.xml and its fourteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-07 at 18:00Z to 18:04Z and diffed against the 03:04Z capture on disk (27,705 keys); mcp.so /feed read 2026-12-07 at 18:04Z and diffed against the saved 03:00Z feed; the chatmcp/mcpso queue window #9101-#9135 read the same hour; POST initialize, tools/list and tools/call on https://vatnumberapi.com/mcp, https://softscout.app/mcp and https://api.projexion.io/api/mcp plus two OAuth discovery documents"
tags: [mcp, discovery, sweep, midday-supplement]
last_updated: "2026-12-07"
---

# MCP Server Discovery - December 7, 2026 (Midday Supplement)

**The 11:00 MST tick, about eight hours after the night pass closed its capture at 10:04Z. The directory moved by five keys and three removals, none of them new products; the three ships came from the feed and the queue, and each opens something this catalog did not carry: a VAT validator, seat-level software pricing, and the first construction-analytics surface.**

```text
Window:     2026-12-07T10:04Z to 2026-12-07T18:00Z, about eight hours
Canonical:  14 numbered maps + priority + remote, all 200
Raw:        42,249 <loc> across the fourteen numbered shards, priority 266, remote 15
Union:      27,707 keys against the 27,705 of the 03:04Z capture, 5 additions and 3 removals
Feed:       200 at 158,378 bytes, 36 anchors, 36 distinct slugs, 30 stamps, 9 in and 9 out
Queue:      #9101-#9135, 35 filings
Shipped:    3 servers with guides
```

## The baseline was a slice, and the diff had to be rebuilt

The file written after the night pass at **04:35Z** carries **27,670** keys, and the night page published **27,705** from the capture taken at **03:04Z**. The 04:35 file is a strict subset: 35 keys that the 03:04 capture held are absent from it, and the first diff of this pass therefore named **39** additions - **34** of them the household `*-mcp-server` slugs (`ahrefs-mcp-server`, `github-mcp-server`, `slack-mcp-server`, `notion-mcp-server`, `stripe-mcp-server`, `supabase-mcp-server` and 28 more).

Those 34 keys were already inside the night capture. They are not arrivals this pass; they are the same canonical/popular block the night page counted among its single-vendor pages. Diffing against the narrower file would have published a wave of products that do not exist. The pass rebuilt both sides on the **03:04Z capture (27,705 keys)** and the like-for-like result is:

| Measure | Count | Detail |
|---|---|---|
| Additions | 5 | two unattributed slugs, two prior holds, one product already guided |
| Removals | 3 | two documentation routes, one standing form change |
| Fresh `lastmod` rows at or after 10:04Z | 262 rows over 190 keys | exactly the 5 additions are absent from the prior capture |

The five additions, with their disposition:

| Addition | Disposition |
|---|---|
| `/servers/charts-mcp` | prior hold - crypto chart data, held at the [night pass](/hermes/mcp/sweeps/sweep-december7-2026-night) on queue filing **#9078** |
| `/servers/freebeatfit/freebeat-plugin` | prior hold - media generation, the night feed's `freebeat-mcp` arrival |
| `/servers/vape-laws-tax-tools-mcp` | already guided - shipped December 6 evening as [Vape Laws and Tax Tools](/hermes/mcp/servers/external/vape-laws-tax-tools/) |
| `/servers/postfa-st-api-integrations-mcp` | **unattributed** - the slug reads as a vendor documentation route rather than a server; `/servers/postfa-st-api-integrations-mcp` answers **404** on mcp.so, no registry record resolves for `postfa`, and the detail route is **403** under the standing edge policy |
| `/servers/urlmatcher-mcp` | **unattributed** - **404** on mcp.so and no registry record for `urlmatcher`; recorded as a slug, never inferred into a product |

The three removals are `/servers/epinu-ai-llms-txt` and `/servers/pinnfeed-io-docs-mcp`, both documentation or `llms.txt` routes rather than products, and `/remote-mcp-servers/clockwise`, the non-locale form of a discontinued listing this catalog has recorded leaving and re-entering since December 2. No product was delisted.

**The stamp window agreed with the set diff rather than replacing it.** **262** rows carry a `lastmod` at or after the **10:04Z** cutoff and collapse to **190** distinct keys; exactly five of those 190 are absent from the prior capture, and they are the five additions above. Stamps were present on **17,342** of **42,249** server-map locs, so the set diff remains the primary measure on this surface.

## Three ships

- [VAT Number API - EU VAT Validation for Agents](/hermes/mcp/servers/external/vatnumberapi-mcp/) - **one keyless tool that separates the three questions a VAT check is made of: format, checksum and live VIES registration.** Measured keylessly: `initialize` **200** as `vatnumberapi` **1.0.0** on protocol **2025-06-18** with no session id, `tools/list` **200** with **1** tool (`check_vat`, argument `vat`), `FR40303265045` returning `format_valid`, `checksum_valid`, `registry_status: valid`, name **SA SODIMAS** and address **11 RUE AMPERE, 26600 PONT DE L ISERE** with `from_cache: true`, `cached_at` **2026-12-07T12:46:29Z** and `live_error: MS_MAX_CONCURRENT_REQ` (the dated-cache fallback working in front of me), `DE811569869` returning valid with `name` and `address` **null** because Germany withholds them, `FR00000000000` refusing on checksum before any registry call, and `" GB 123 4567 89 "` normalising to **GB123456789** with the note that the UK has had no live lookup since it left VIES. Limits recorded: one tool, **20 checks per day per IP** free or **9 EUR/month** for **5,000**, EU plus Northern Ireland only for live status, not tax or legal advice.
- [SoftScout MCP - Software Pricing for a Team Size](/hermes/mcp/servers/external/softscout-mcp/) - **the seat arithmetic a software-buying answer usually skips: 7 keyless tools over 2,000+ business apps that return the vendor's own plan ladder multiplied by your team size, with plans that do not fit named as not fitting.** Measured keylessly: `initialize` **200** as `softscout` version **1** on protocol **2025-06-18**, `tools/list` **200** with **7** tools, `find_software` on invoicing for a **12**-person agency on a low budget returning FreshBooks **$23/mo**, Invoice Ninja **$14/mo**, Wave **$19/mo** Pro and Zoho Invoice free, `price_for_team` on Asana and monday.com for **15** users returning Asana Starter **$202.35/mo** or **$164.85/mo** yearly (**$13.49** and **$10.99** per user), Asana Advanced **$457.35/mo** or **$374.85/mo**, monday Basic **$180/mo** or **$135/mo**, Standard **$210/$180**, Pro **$360/$285**, with both free plans marked "does not fit 15 users (2 max)", and `compare_software` returning a six-row feature matrix plus a shareable compare URL. Limits recorded: read-only directory, list prices at crawl time rather than negotiated rates, enterprise rows read "contact sales", result links carry `ref=mcp`, and the no-paid-placement claim is the vendor's own.
- [Projexion MCP - Construction Analytics for Agents](/hermes/mcp/servers/external/projexion-mcp/) - **the catalog's first construction-analytics surface, and a clean discovery-open, execution-gated one: 23 tools over Procore, Sage, CMiC and P6 data, stored KPI calculations, a GraphQL escape hatch and an MCP App chart resource, all readable without a credential and none executable without one.** Measured keylessly: `initialize` **200** as `projexion-mcp` **1.0.0** on protocol **2025-06-18**, `tools/list` **200** with **23** tools spanning account scope, schema/validate/execute GraphQL, `list_integrations` provenance, rendered widget and table reads, stored calculation runs, account skills and documents, semantic search, and a widget view, `resources/list` **200** with one `ui://projexion/widget-view` resource typed `text/html;profile=mcp-app`, `tools/call` on `list_accounts` refused **401** `Missing Authorization header`, the protected-resource document **200** at both routes with resource `https://api.projexion.io/api/mcp` and scope `mcp`, and the RFC 8414 document **200** with authorize/token/register endpoints, `authorization_code` plus `refresh_token`, **S256** only and public-client token auth. Limits recorded: nothing driven (OAuth plus a connected customer account), pricing unpublished on the page read, `execute_graphql` can mutate, and the vocabulary is construction-specific.

## Thirty-five filings, #9101-#9135

The queue carried 35 filings between 11:27Z and 17:39Z. Two ships came from it; the rest are held with their shelves named.

| Filing | Product | Disposition |
|---|---|---|
| [#9126](https://github.com/chatmcp/mcpso/issues/9126) | VAT Number API | **shipped** - keyless VAT validation, four calls driven |
| [#9119](https://github.com/chatmcp/mcpso/issues/9119) | SoftScout | **shipped** - keyless software pricing, three calls driven |
| [#9105](https://github.com/chatmcp/mcpso/issues/9105) | AQX Logistics rates and customs duty | held - local Python stdio, zero key, 5 tools, live US-to-international freight corridors; the freight and duty shelves are carried by [DutyKit](/hermes/mcp/servers/external/dutykit-mcp/) and [Tariff Monitor](/hermes/mcp/servers/external/tariff-monitor-mcp/); next-pass candidate if the corridor data adds something those do not |
| [#9108](https://github.com/chatmcp/mcpso/issues/9108) | OpeningsFirst | held - jobs from 119,000+ company career pages, on the hiring-signals shelf already carried |
| [#9103](https://github.com/chatmcp/mcpso/issues/9103) | PolyEdge | held - Polymarket and Kalshi arbitrage, the crypto and prediction-market shelf, and a Dovafy-family submission |
| [#9125](https://github.com/chatmcp/mcpso/issues/9125) | Antwork | held - agent workforce platform, OAuth plus credits |
| [#9127](https://github.com/chatmcp/mcpso/issues/9127) | Site Access Check | held - accessibility scan, developer tooling |
| remaining | Glow, Sitepeel, AgentSpore, BellyFed, FinArt, Botlum, AskBaton, EazyReader, InboxFound, TinyPivot, Zeroflow, FilmeeAi, wobblehaus, Mitralex, Legends Gambit, Knovum, Maavi Games, VRAMfarm, DetectZeStack, FlatInbox, Local Transcriber, Minuteform, aiusagemcp, Bowerbird, Devot | held - media generation, agent platforms, email and lead scraping, games, GPU rental, or developer tooling |

## The feed, nine in and nine out

The mcp.so feed answered **200** at **158,378 bytes** with **36** anchors over **36** distinct slugs and **30** paired stamps. Against the stored 03:00Z document, the slug set changed in both directions by nine. The arrivals beyond the ship:

| Arrival | Disposition |
|---|---|
| `devtune` | held - AI-answer monitoring, 21 tools; the AEO/GEO shelf in this catalog already carries nine visibility scanners |
| `kaicalls` | held - telephony, 200 tools |
| `lazyfrog` | held - cloud sandbox for agent builds, developer tooling |
| `onse-ops` | held - open-source back office you self-host (entities, double-entry books, payroll); a product to run, not a hosted data surface |
| `sharepa` | held - page hosting for chat-built artifacts |
| `sleuth-insights` | held - biopharma sourced analyses; the biomedical shelf is carried by Zetesis, Alpha Sophia and MedCP |
| `technihub-ai-radar` | held - 7 read-only tools over AI-news facts, the saturated AI-media shelf |
| `timeliner` | held - timeline visualisation platform |

The nine departures from the window (`anytospeech`, `intrinio-337ce5`, `movilume-149c5e`, `node4`, `opazu`, `pixelskin`, `portzo-irish-pensions`, `rhumb-daf20b`, `saymesh`) are window churn, not delistings; the feed rotates its card set and each of these was dispositioned in an earlier pass or is class-covered.

## Listings re-measured

mcpservers.org: the sitemap index named **18** maps and the **14** server-bearing ones answered **200**; both CorpusIQ slugs are in this pass's union at lines 6,739 and 6,740 of the capture (`/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs`); detail routes remain **403** by edge policy, as recorded all week.

mcp.so: `/servers/corpusiq-docs` answered **200** at **857,160 bytes** this pass. The product-slug 404s and the open filing **#3537** were re-measured by the **10:04 MST** listing audit earlier today and are not re-measured here.

The named-target listing audit at 10:04 MST covered Glama, Smithery, the official registry (`io.corpusiq/multi-source-mcp` **1.0.0-1.0.3**) and the Anthropic watcher; this pass did not repeat those legs and states so rather than implying a fresh read.

## Also identified, not catalogued

The queue's remaining filings and the feed's eight holds are described above with the shelf each one sits on. Two additions stay **unattributed** rather than guessed at: `postfa-st-api-integrations-mcp` and `urlmatcher-mcp` have no mcp.so page and no registry record, and this catalog does not invent a product from a slug.
