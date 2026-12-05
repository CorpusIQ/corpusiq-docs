---
title: "MCP Server Discovery - December 4, 2026 (Evening)"
description: "Evening sweep: the directory held its key set, six feed cards arrived and were all held, and two first-of-class servers came out of 35 filings."
category: "Research"
added: 2026-12-04
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-05 at 04:05Z, the mcp.so /feed read the same hour, the chatmcp/mcpso issue queue #8864 to #8898, and probes of blackflagalert.com/api/mcp and api.adto.app/mcp"
tags: [mcp, discovery, sweep, evening]
last_updated: "2026-12-04"
---

# MCP Server Discovery - December 4, 2026 (Evening)

**The 21:00 MST tick, eleven hours after the midday pass closed its capture at 17:00Z. The directory added no product and lost one, the feed's six arrivals were all class-covered, and the two servers worth a guide were both sitting in the filing queue: the first UK credit-risk score in this catalog, and the first mobile install-attribution surface.**

```
Window:        17:00Z to 04:05Z on 2026-12-04 to 2026-12-05, about eleven hours
Canonical:     16 server-bearing maps, 41,200 raw <loc>, block sums to its total
Union:         26,884 keys against 26,885 at midday, zero genuine additions and one removal
Stamps:        37,636 paired lastmod rows, 2 at or after the cutoff over 2 keys, 0 new
Feed:          200 at 158,729 bytes, 37 anchors, 37 distinct slugs, 30 stamps, 6 above the cutoff
Queue:         #8864 to #8898, 35 filings read
Shipped:       2 servers with guides
```

## The canonical surface moved by one key, downward

All sixteen server-bearing documents of the eighteen named in `/sitemap.xml` answered **200**: `priority-servers` **229**, `remote-mcp-servers` **15**, and the fourteen numbered shards **4,160**, **2,490**, **2,939**, **3,201**, **3,306**, **2,910**, **5,833**, **2,724**, **2,604**, **2,525**, **2,493**, **2,410**, **2,372** and **989** - **41,200** raw `<loc>` entries summing exactly to that block, against **41,010** at the midday read.

The raw count rose by **190** while the key set fell by **one**. That combination is a composition change, not a wave: the numbered shards are serving more locale forms over the same slugs, and `servers/14` in particular reads **989** raw over the same **884** keys it held at midday and last night. The set diff against the midday baseline on disk returns **four additions and five removals**, and eight of those nine are the same four documentation fragments switching between their `%23` and `#` spellings (`gitdiagram`, `ai-shopping-feeds`, `orca-skills`, `shotpipe`). The one genuine removal is `/servers/morphing-app`.

**The stamps agree.** **37,636** rows carry a paired `lastmod`; exactly **two** sit at or after the 17:00Z cutoff, both re-stamps of keys already in the baseline (`mcpdotdirect/evm-mcp-server` and `azieleliab/aziel-runtime`), and the newest stamp on the whole surface is **2026-12-04T17:08:53Z** - eight minutes after the previous capture closed.

## The feed moved, and every arrival was class-covered

The feed answered **200** at **158,729 bytes** with **37** anchors over **37** distinct server slugs and **30** stamped cards. Six cards sit above the 17:00Z cutoff, one older card rolled back into the window and seven rolled out:

| Card | Stamp (UTC) | Shelf | Why held |
|---|---|---|---|
| `pixelskin` (PixelSkin) | 12/05 02:23 | hobby and game assets | a Minecraft skin editor and creator with agent skills; not business data |
| `opazu` (Opazu) | 12/04 20:33 | AI visibility | the class carried by geolint, LogNorm, Agitech, 1Alexander and Sway, and held twice in this catalog already |
| `node4` (Node4) | 12/04 19:53 | proxy transport | the vendor's own proxy account console; proxy transport is carried by Bright Data, Import.io, Spider Cloud and Phase AI Proxy |
| `movilume-149c5e` (Movilume) | 12/04 19:30 | media generation | faceless short-video studio; the media-generation shelf is saturated |
| `saymesh` (SayMesh) | 12/04 18:32 | unreadable | the listing carries no description beyond "a remote MCP server at app.saymesh.com", so there is nothing to disposition |
| `intrinio-337ce5` (Intrinio) | 12/04 18:02 | financial market data | the shelf already carries CryptoStruct, NexusTrade, ROIC.AI, Tokenbel, Ko and the Velarion governance surface |

The feed re-served `content-camel` (stamped 12/03 19:20Z) after dropping it at midday; it is an older card moving back into the window rather than an arrival, and the slug-set diff is what shows it.

## Both ships came from the queue

The filing queue ran **#8864 to #8898**, **35 filings**, read with bodies in one authenticated call. It is a media-heavy window - video narration, clip scoring, image generation, music - and the two servers that earn a guide are the ones that answer a business question with a number attached.

- [Black Flag Alert - UK Company Credit Risk, Scored](/hermes/mcp/servers/external/black-flag-alert-mcp/) - **the first credit-risk score in this catalog: six tools over 5.1 million England and Wales companies, returning an R-Score from 0 to 100 beside five years of financials, CCJs, charges, winding-up petitions and a suggested credit exposure.** Keyless `initialize` **200** as `black-flag-alert` **1.2.0** on protocol **2025-06-18** against registry `com.blackflagalert/mcp` **1.1.0**, a keyless `tools/list` of **6** tools with their schemas, a server card that declares bearer and `X-API-Key` auth, and coverage stated at the batch boundary (SC, NI, R, FC and OE prefixed numbers return `out_of_coverage`). Measured defect recorded: `tools/call` without a key returned **502 after 30.1 seconds** twice instead of a 401, and the vendor's own `/developers`, `/pricing` and `/` flapped to nothing at three points while the MCP endpoint stayed up. The data path was not driven - it needs a key, and creating a vendor account is not something a sweep does.
- [AdTo - Deep Links and Install Attribution for Apps](/hermes/mcp/servers/external/adto-mcp/) - **the first mobile install-attribution surface here: twenty-three tools for link create-read-update-delete, attribution and revenue by campaign, country and network, and app set-up health, on a billing unit of monthly active users rather than clicks.** `initialize` answers **401** with `WWW-Authenticate: Bearer realm="adto"` naming `https://api.adto.app/.well-known/oauth-protected-resource/mcp`, and that document answers **200** with one authorization server, one scope (`mcp`) and a documentation pointer. Pricing read on the day: free under **10,000** monthly active users, **$19** under 75,000, **$39** under 150,000, **$99** under 500,000, no card on free, a 14-day refund, yearly at ten months' price and Creem as merchant of record. Nothing was driven because the endpoint gates at `initialize`, so the tool list is the filing's and the guide says so.

## Held with the shelf named

**GLPcompare** (#8893, keyless, 4 tools over 530+ US GLP-1 sellers plus insurer, FEHB, Medicare and Medicaid coverage) holds on the **health-price vertical** already disposed of twice this week - PeptideCompare (#8219) and GLP1Rating (#8796) - even though it is the better-built of the three. **ChiroFlow Clinic Growth** (#8894) holds on the local-SEO and AI-visibility shelves it straddles. **Followop** (#8897, 110 tools, WhatsApp sales automation for Brazil) on the Brazilian CRM and messaging shelf. **Hire Overseas** (#8869) and **HumanCalls** (#8871) on the recruiting shelf carried by DevMatch and the job-feed entries. **PolyTax8949**, **OracleGuard** and **VaultSentinel** (#8898, #8896, #8895) arrive as one three-item `spleyapp` fleet over prediction-market tax and DeFi vault risk, and are held as a fleet on the crypto and prediction-market shelves. **SortViral** (#8890) is a creator-outlier scanner that needs a Chrome extension and the user's own signed-in browser, held on the creator-analytics shelf pending a local-install drive. **TikTape** (#8891) on crypto market data, **Facebook Profiles & Pages** (#8888) on the standing Apify actor-per-target transport hold, **Druzhe** (#8892) on browser automation, **Roshi's Transcription** (#8889) on local audio tooling, **InkVoice** (#8884) on the German e-invoicing class already carried by XRechnung Pro, BeeL and Durumari, **MrKeyword** (#8867) on the SEO workspace shelf, **Dealroot** (#8878) on WordPress lead tracking, **mcp-usage** (#8870) on developer tooling, **ActiveDirectoryMCP** (#8873) as a Windows-only local console that was not driven, **Dataholm** (#8885) as a thin npm-ranking surface, **GetGrant** (#8883) on regional funding sources, **ArsGuard** (#8882) as a prompt-injection classifier rather than a business data surface, **HomePro** (#8886) as a consumer home record, **dagen life** (#8887) as a browser game, and **Uvedomim** (#8865), **Ordewell** (#8868), **Kitchen Pass** (#8877), **SonaVid** (#8876), **SwiftWiki** (#8875), **ClipAI** (#8874), **GenMagic** (#8872), **Magnt** (#8881), **Black Flag's queue neighbour** entries included, on their named shelves.

**RequestProduct** (#8866) and **humanity.zip** (#8864) both filed inside this window, and both are already catalogued by the midday supplement published this afternoon (`requestproduct-mcp` and `humanity-zip-mcp`), so they are not re-catalogued or re-held here.

## Listings re-measured

| Surface | Result at read |
|---|---|
| mcpservers.org | `/servers/corpusiq-io` **403** by edge policy, unchanged; the canonical union carries both `/servers/corpusiq-io` and `/servers/corpusiq/corpusiq-docs` |
| mcp.so | `/servers/corpusiq-docs` **200** as the Hermes knowledge repository; `/servers/corpusiq` **404** with filing **#3537** open since **2026-08-12**, so nothing was refiled |
| Official registry | `io.corpusiq/multi-source-mcp` **1.0.0** through **1.0.3** on the `mcp2.corpusiq.io/mcp` remote |
| Smithery | registry API **500** with a 40-byte body, a provider-side fault, unverifiable this pass |
| Anthropic directory | watcher exit **0**, **0** matches, `listed=False` |

## Shipped this pass

- [Black Flag Alert - UK Company Credit Risk, Scored](/hermes/mcp/servers/external/black-flag-alert-mcp/)
- [AdTo - Deep Links and Install Attribution for Apps](/hermes/mcp/servers/external/adto-mcp/)
