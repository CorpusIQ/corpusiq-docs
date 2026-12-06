---
title: "MCP Server Discovery - December 6, 2026 (Midday)"
description: "Midday sweep: a directory that added nothing, 110 re-stamps of 65 held listings, four feed cards, and two guides from a queue filing and a feed card."
category: "Research"
added: 2026-12-06
source: "mcpservers.org /sitemap.xml and its fourteen server maps plus priority-servers and remote-mcp-servers read 2026-12-06 at 17:05Z; the mcp.so /feed read the same hour; the chatmcp/mcpso queue window #9012-#9033; POST initialize, tools/list and tools/call on https://fakten.io/api/mcp/v1/b2b and POST initialize plus both discovery documents on https://api.briefcase.so/mcp; the vendor pages at fakten.io and briefcase.so"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-12-06"
---

# MCP Server Discovery - December 6, 2026 (Midday)

**The 10:00 MST tick, about seven hours after the night pass closed its capture at 10:00Z. The directory added nothing again: the keyed union moved by one form of a slug already in it, 110 stamped entries collapsed to 65 keys and none of them was new, and both ships came from the queue and the feed rather than from the sitemaps.**

```
Window:        2026-12-06T10:00Z to 17:05Z, about seven hours
Canonical:     18 maps named, 16 server-bearing read, all 200
Raw:           42,085 <loc> across the sixteen, summing to their own block
Union:         27,442 to 27,443, 1 addition (a form) and 0 removals
Stamps:        110 rows at or after the cutoff over 65 keys, 0 new
Newest stamp:  2026-12-06T13:12:05Z
Feed:          200 at 159,185 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Queue:         #9012-#9033, 22 filings
Shipped:       2 servers with guides
```

## A flat directory, with the arithmetic to prove it

All sixteen server-bearing maps answered **200**. The fourteen numbered shards returned **41,824** raw `<loc>` entries - `4,120 / 2,486 / 2,982 / 3,160 / 3,306 / 2,875 / 5,847 / 2,773 / 2,712 / 2,582 / 2,508 / 2,426 / 2,402 / 1,645` - `priority-servers` **246** and `remote-mcp-servers` **15**, for **42,085** that sums exactly. The night read was **41,890** on the same sixteen maps, so the raw rise is **195** and it is composition: `servers/14` alone carries **1,645** entries over the keys it already had.

The like-for-like diff is against the capture written at **04:31 MST** on disk, which holds **27,442** keys: the fresh union reads **27,443**, so **one addition and zero removals**, and the addition is `/remote-mcp-servers/clockwise` - the non-locale form of a slug this log recorded arriving on December 2. The night page quoted **27,168** on its own basis; both captures are on disk and this diff uses one basis on both sides, which is the only figure that can be trusted for arrivals.

**110** entries carry a `lastmod` at or after the **10:00Z** cutoff. They collapse to **65** distinct keys and **none of the 65** is absent from the baseline: every stamp in the window is an update to a listing the union already carries. The newest stamp on the surface is **2026-12-06T13:12:05Z**. So the canonical surface has now contributed zero new products for three passes running, and this pass's ships both came from other surfaces.

## The feed turned over four cards

The mcp.so feed answered **200** at **159,185 bytes** with **37** anchors over **37** distinct slugs and **30** paired stamps. Four cards sit above the cutoff, all stamped in UTC on the `title` attribute:

| Card | Stamp | Disposition |
|---|---|---|
| `orla` | 15:38Z | already catalogued - [Orla MCP](/hermes/mcp/servers/external/orla-mcp/) has a guide since October 8; this is a re-stamp after the vendor claimed its listing |
| `dream-workforce` | 14:33Z | held - trained human callers placed on the phone by an agent, a service rather than a data surface, on the outsourcing shelf this catalog already carries |
| `web-page-viewer-for-ai-agents` | 12:42Z | held - page reader and screenshot class is saturated ([Calotype](/hermes/mcp/servers/external/calotype-mcp/), [Ultimate Web Scraper](/hermes/mcp/servers/external/ultimate-web-scraper-mcp/), Website Screenshot World) |
| `briefcase` | 12:22Z | **shipped** - the first UK accounting surface here |

## Shipped 1: Briefcase, the first UK accounting connector

[Briefcase](/hermes/mcp/servers/external/briefcase-mcp/) is a UK accounting product with **67** tools split **39** read and **28** write by its listing: submit a bill or a receipt from the chat, code it with the reasoning attached, preview the post, publish it to the ledger or to Xero and QuickBooks, raise a sales invoice, group receipts into an expense claim, read the close tracker and the profit and loss.

Measured live: `POST https://api.briefcase.so/mcp` answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://api.briefcase.so/.well-known/oauth-protected-resource/mcp"`; the protected-resource document answered **200** with one scope `briefcase`; and the authorization-server document answered **200** with authorise, token, revoke and **register** endpoints, PKCE `S256` only, `authorization_code` and `refresh_token` grants and `offline_access`. Pricing is not published - the pricing page is a quote-on-a-call page - so no figure is quoted. Nothing was authenticated, and the entry says so.

## Shipped 2: Fakten.io, official European data with a licence firewall

[Fakten.io](/hermes/mcp/servers/external/fakten-io-mcp/) came out of queue filing **#9017**. `POST https://fakten.io/api/mcp/v1/b2b` answered **200** as `fakten-io-eu-b2b` **1.0.0** on protocol **2025-06-18**, and `tools/list` returned **7** tools with no credential.

Driven keylessly: `search_catalog` returned OECD, Eurostat and ILOSTAT series with their licences; `query_official_stats` on `oecd_unemployment_rate_pct` returned Germany at **3.82 percent for 2025** with the source institution, dataset id, `CC-BY-4.0` licence and transformation note attached; the ILOSTAT protocol dataset returned DEU at **1,307.972 (2023), 1,490.605 (2024) and 1,692.074 (2025)** with the full dimension set. A fuzzy indicator name was refused with `LICENSE_FIREWALL_BLOCKED` rather than served, and `verify_claim`, `audit_document` and `geo_location_profile` refused with `UNAUTHORIZED` and a pointer to the key path - the claim-audit half of the product is the half behind a key. One defect: `search_public_records` returned an empty payload with no error.

## Held, with the shelf named

**dream-workforce** (human callers, outsourcing shelf), **web-page-viewer-for-ai-agents** (page-reader shelf), **getrestaurantleads** (#9027, lead-generation shelf), **exactpdf** (#9014, PDF shelf: MainBook, iFillPDF, DocMake, RelayPDF), **twocut-calculators** (#9018, construction-quantity shelf carried by Craft Quantities), **bothpage** (#9020, local memory-vault shelf), **reviewgate** (#9019, macOS and iOS Simulator only), **mailfloss** (#9024, email-verification commodity shelf), **firmkit** (#9032, first-of-class company-operations surface held for the next pass), plus the queue remainder on named shelves: Vesper, HTF Creative Cut Comparison, HTF News Coverage Evidence, Amonit, CatalystWire, VibeProductions, Saybooked, Proofscene, Brando Dev Tools, BrandGene Context, Korely, tierlistmaps, YoAgent Mail, Web3Guard Pro, Tumaloop, solpulsedata, Fundedlytics and fakten's own sibling filings.

## Listings re-measured

- **mcpservers.org**: all sixteen sitemaps **200**; both CorpusIQ slugs (`servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`) are in the canonical union; detail routes stay **403** under the standing edge policy.
- **mcp.so**: `/servers/corpusiq-docs` **200** at **856,681 bytes**; `/servers/corpusiq` and `/servers/corpusiq-io` **404**, filing **#3537** open since 2026-08-12.
- **Glama**: `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **548,761 bytes**.
- **Official registry**: `io.corpusiq/multi-source-mcp` **1.0.0 to 1.0.3**.
- **Smithery**: registry API **500** with a 40-byte body, unverifiable this pass.
- **Anthropic directory**: watcher exit **0**, **1,288** pages scanned, **0** matches, not listed - unchanged.
