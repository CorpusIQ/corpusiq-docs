---
title: "MCP Server Discovery - December 9, 2026 (Midday Supplement)"
description: "Seventeen maps byte-identical and three feed cards in the hour, with one keyless US business finder shipped and the booking rail behind each result named."
category: "Research"
added: 2026-12-09
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-09 at 18:01Z and compared byte-for-byte with the 17:01Z midday capture on disk; mcp.so /feed read at 18:02Z and diffed against the stored midday feed; chatmcp/mcpso issues #9356-#9357 with bodies; POST initialize, tools/list, resources/list and fourteen tools/call calls against https://quilco.app/mcp plus initialize probes on four other endpoints between 17:55Z and 18:15Z"
tags: [mcp, discovery, sweep, midday-supplement, local-services, booking, marketplace, keyless]
last_updated: "2026-12-09"
---

# MCP Server Discovery - December 9, 2026 (Midday Supplement)

**The hour moved nothing in the directory and everything in the feed: all seventeen maps came back byte-identical while three cards and two filings arrived, and one of the cards turned out to be a keyless US business finder that names the booking system behind every result.**

```text
Window:     2026-12-09T17:01:45Z to 2026-12-09T18:01:37Z, one hour
Canonical:  17 server-bearing maps, all 200, all MD5-identical
Raw:        43,224 <loc> on both captures
Union:      28,440 keys on both sides, 0 additions and 0 removals
Stamps:     0 lastmod rows at or after the cut-off, newest 2026-12-09T15:49:08Z
Feed:       200 at 157,636 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 3 in and 3 out
Queue:      #9356-#9357, 2 filings
Shipped:    1 server with a guide
```

## The directory: identical to the byte

This pass fired on the **11:00 MST** tick, one hour after the midday sweep closed its capture at **17:01:45Z**. The seventeen server-bearing documents named by `/sitemap.xml` were fetched again at **18:01Z**, every one answered **200**, and every one came back **MD5-identical** to the file the midday pass stored. That is a stronger statement than equal counts: the bytes did not change at all.

| Proof | Midday 17:01Z | This pass 18:01Z |
|---|---|---|
| Maps fetched | 17, all 200 | 17, all 200 |
| MD5 matches | - | **17 of 17** |
| Raw `<loc>` entries | 43,224 | 43,224 |
| Locale-stripped key set | 28,440 | 28,440 |
| Additions and removals | - | **0 and 0** |
| `lastmod` rows at or after the cut-off | 294 (147 keys, all held) | **0** |
| Newest stamp | 2026-12-09T15:49:08Z | 2026-12-09T15:49:08Z |

Per-map raw and distinct counts are unchanged from the midday page: servers/1 **4,184/1,987**, servers/2 **2,519/1,990**, servers/3 **2,955/1,994**, servers/4 **3,201/1,999**, servers/5 **3,334/1,996**, servers/6 to 14 at **2,000** distinct each, servers/15 **425/425**, priority-servers **252/34** and remote-mcp-servers **15/15**.

## The feed: three in, three out

`https://mcp.so/feed` answered **200** at **157,636 bytes** with **37** server anchors over **37** distinct slugs, **30** paired stamps and no `/agents/` card in this read. Three slugs entered and three left against the midday capture.

| In | Stamp (UTC) | Disposition |
|---|---|---|
| `turbopress-hosting` | 17:53Z | held, hosting shelf, OAuth only |
| `shiphero-mcp` | 17:26Z | held, UsefulAPI aggregator class |
| `quilco-marketplacequilco-marketplace` | 17:04Z | **shipped with a guide** |

The three departures were `endavu-mcp`, `goop` and `peerspot`, all already dispositioned on earlier passes; `peerspot` shipped at the December 8 night tick. The Quilco card's anchor carries the doubled `quilco-marketplacequilco-marketplace` form while the registry record is `app.quilco/marketplace`, which is the slug-form divergence this catalog has recorded before rather than two products.

## The queue: two filings in the hour

| Issue | Filed (UTC) | Product | Disposition |
|---|---|---|---|
| #9357 | 17:59:17Z | desk2app (`com.desk2app/mcp`) | held, approval-gate shelf, login required |
| #9356 | 17:53:05Z | Datamachine Company Data (`io.github.Datamachine-create/company-data`) | held, Apify actor fleet and company-data shelf |

## Shipped: Quilco Marketplace MCP

[Quilco Marketplace MCP - US Local Business Finder](/hermes/mcp/servers/external/quilco-marketplace-mcp/) answered keylessly as `quilco-marketplace` **1.9.1** on protocol **2025-06-18** with **6** tools, one MCP App UI resource (`ui://quilco/results.html`) and no session id. **Fourteen calls** were driven: a search without a place returned an empty list plus a note to ask for the city; a Phoenix plumber search returned **8** businesses from **4.9 km** to **25.3 km** with Simba Plumbing on **Housecall Pro**, Benjamin Franklin on **ServiceTitan** and Nexlvl on **BookingKoala**; a Seattle sushi search parsed `party_size: 4` out of plain language and returned Japonessa on **OpenTable** at **0.8 km**; a California divorce-lawyer search at state scope returned four firms on **Calendly** and **Square Appointments** with `distance_km: null`; a Miami auto-repair search volunteered that *"only 1 nearby takes online bookings"* and marked five rows `call to book`; `get_business` returned photos, social links and the booking system; `get_availability` deferred to the business's own page with a routing note; and a bad id was refused with `isError: true` and *"Business not found or not bookable."* **Sixteen booking systems** were named across eight searches that returned businesses. Booking tools were not driven because the first would create or route a real booking at a real business.

## Held, with the shelf named

- **turbopress-hosting** (`de.turbopress/hosting` **1.0.0**, `https://mcp.turbopress.de/mcp`): `initialize` answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.turbopress.de/.well-known/oauth-protected-resource"`; that document names `authorization_servers: ["https://panel.turbopress.de"]`, whose RFC 8414 metadata answered **200** with authorize, token and register endpoints and **PKCE S256 only**. A German hosting panel behind a complete OAuth chain with no keyless tool list is the hosting shelf, and nothing could be measured beyond the handshake.
- **shiphero-mcp** (`io.usefulapi/shiphero` **1.1.1**, `https://shiphero.usefulapi.io/mcp`): keyless **200** with **11** read tools over orders, SKUs, stock per warehouse, shipments, returns, bin locations and vendors, and a stated **50 calls a month** free plan. Held on the **UsefulAPI aggregator precedent** already recorded in this ledger: one vendor publishing a page per third-party target is a distribution surface, not a product each.
- **desk2app** (`com.desk2app/mcp` **1.1.0**, `https://desk2app.com/mcp`): `initialize` answered **401** as a JSON-RPC error, *"Log in to desk2app to use this server."*, with no `WWW-Authenticate` header, while the bare protected-resource route served a **200** document naming one scope, `desk2app`. A mobile app wrapper with QR pairing, push notifications and Face ID approvals is the human-approval shelf already carried by Raposa Aval MCP and BusyMail MCP, and no tool could be listed.
- **Datamachine Company Data** (queue #9356): five company-register tools over EU VIES, France SIRENE, Norway Brønnøysund, Finland PRH and Czechia ARES, run on Apify with a caller-supplied token at **$0.002 to $0.003** per company. Apify actor distribution is the recorded hold class, and the company-registry shelf is already carried here by Corpdex, firmy.ai and the Hong Kong company surface.

## What the window says

- **A byte-identical capture is the cleanest proof this sweep can produce.** Seventeen of seventeen maps matched their predecessor exactly, which closes the directory leg in one comparison rather than three separate counts.
- **At a one-hour gap the feed is the whole surface.** Three cards and two filings held all the material, and the queue contributed nothing shippable for the sixth consecutive pass.
- **A directory search is a routing problem before it is a data problem.** The shipped server's value is that it states which of sixteen booking systems a business runs and hands back a link into it, which is a decision an assistant can act on in the same turn.
- **Holds stay holds until something can be driven.** Three of the four remaining candidates refused or deferred at the handshake, so none of them earned four calls of measurement.
