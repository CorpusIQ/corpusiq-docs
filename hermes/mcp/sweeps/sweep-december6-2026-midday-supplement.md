---
title: "MCP Server Discovery - December 6, 2026 (Midday Supplement)"
description: "Midday supplement: a canonical set identical to the 17:00Z capture, a feed that did not move, and three guides from four new queue filings."
category: "Research"
added: 2026-12-06
source: "mcpservers.org /sitemap.xml and its sixteen server-bearing maps read 2026-12-06 at 18:00Z and diffed against the 17:00Z capture; the mcp.so /feed read the same hour and diffed against the stored 17:00Z document; the chatmcp/mcpso queue window #9034-#9037 read at 18:00Z; POST initialize, tools/list and tools/call on https://api.dicebear.com/mcp, https://commentfile.com/mcp and https://api.veraxguard.com/mcp"
tags: [mcp, discovery, sweep, supplement]
last_updated: "2026-12-06"
---

# MCP Server Discovery - December 6, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the midday sweep closed its capture at 17:00Z. Both directories were still: the keyed union is byte-identical on the same normaliser and the feed served the same 37 slugs. All three ships came from four filings that arrived in the hour, two keyless and one discovery-open.**

```
Window:        2026-12-06T17:00Z to 18:00Z, about one hour
Canonical:     18 maps named, 16 server-bearing read, all 200
Raw:           42,085 <loc> across the sixteen, summing to their own block
Union:         27,443 keys on both bases, 0 additions and 0 removals
Stamps:        0 rows at or after the 17:00Z cutoff
Feed:          200 at 159,188 bytes, 37 anchors, 37 distinct slugs, 30 stamps
Queue:         #9034-#9037, 4 filings
Shipped:       3 servers with guides
```

## A canonical one hour wide

All sixteen server-bearing maps answered **200** with the same per-map counts the midday pass recorded: `servers/1` **4,120**, `/2` **2,486**, `/3` **2,982**, `/4` **3,160**, `/5` **3,306**, `/6` **2,875**, `/7` **5,847**, `/8` **2,773**, `/9` **2,712**, `/10` **2,582**, `/11` **2,508**, `/12` **2,426**, `/13` **2,402**, `/14` **1,645**, `priority-servers` **246** and `remote-mcp-servers` **15**. They sum to **42,085** exactly as before.

The keyed diff is **0 additions and 0 removals** across **27,443** keys. One detail belongs in the record because it is the kind of thing that reads as a purge: the first diff, run with a normaliser that strips locale prefixes only before `/servers/`, reported **14 removals**, every one of them a `/de/`, `/es/`, `/fr/` form of `/remote-mcp-servers/clockwise`. Applying the same extended normaliser to both captures makes both sides **27,443** keys and the difference disappears. The surface did not change; the extractor did.

**Zero** entries carry a `lastmod` at or after the **17:00Z** cutoff, which is the third form of the same statement: nothing was added, nothing was updated, nothing was removed in this hour.

## The feed did not move

The mcp.so feed answered **200** at **159,188 bytes** against **159,185** an hour earlier, a three-byte difference in relative-time text. It carries **44** anchors over **37** distinct slugs and **30** paired stamps, and the slug set is identical to the stored 17:00Z document: nothing arrived and nothing left. The lead order is unchanged, `orla`, `dream-workforce`, `web-page-viewer-for-ai-agents`, `briefcase`, `play-digital-signage`, all dispositioned by the midday and night passes.

## Four filings, three ships

| Filing | Filed (UTC) | Product | Disposition |
|---|---|---|---|
| [#9034](https://github.com/chatmcp/mcpso/issues/9034) | 17:22Z | Gainflow (`ai.gainflow/mcp`) | held - scraping and credit tier, fully gated |
| [#9035](https://github.com/chatmcp/mcpso/issues/9035) | 17:33Z | DiceBear (`com.dicebear/avatars`) | **shipped** - keyless, deterministic image assets |
| [#9036](https://github.com/chatmcp/mcpso/issues/9036) | 17:34Z | VeraxGuard (`com.veraxguard.api/company-registry`) | **shipped** - first company registry here |
| [#9037](https://github.com/chatmcp/mcpso/issues/9037) | 17:45Z | Commentfile (`commentfile.com/mcp`) | **shipped** - keyless public comment reading |

## Shipped 1: DiceBear, deterministic avatars for nothing

[DiceBear](/hermes/mcp/servers/external/dicebear-mcp/) answers keylessly: `initialize` **200** over `text/event-stream` as `dicebear` **11.x**, `tools/list` **200** with **4** read-only tools, and `list_styles` returning **69** styles with each style's creator, licence, whether credit is required and whether it is animated. The licence split is **50** CC0, **14** CC BY 4.0, **4** under a vendor "free for personal and commercial use" licence and **1** MIT, with **19** requiring attribution - all read out of the tool, not a marketing page.

Driven: `build_avatar_url` returned `https://api.dicebear.com/11.x/bottts/svg?seed=CorpusIQ` plus the licence notes, the same arguments returned the identical URL on a repeat call, and parameters nested under `options` appeared in the link (`&size=64&backgroundColor=b6e3f4,c0aede`) while the same parameters at the top level were silently dropped. Fetching the link answered **200** as `image/svg+xml` at **5,430 bytes**, and `render_avatar` returned markup carrying a `Generated by DiceBear` comment and an RDF metadata block. Two limits: the hosted API is free for non-commercial use only, with commercial use pointed at the libraries or self-hosting, and the free hosting is per-request rather than an account.

## Shipped 2: Commentfile, the audience side of YouTube

[Commentfile](/hermes/mcp/servers/external/commentfile-mcp/) answers keylessly: `initialize` **200** as `commentfile` **1.0.0**, `tools/list` **200** with **2** read-only tools. `get_youtube_video_info` on a public video returned title, channel, publish date, views **450,405,001**, likes **20,168,193** and comments **10,642,800**; the same call a minute later returned **20,168,194** likes, so the numbers are live. `get_youtube_comments` returned compact lines with the like count first, the author and the text, indented replies underneath, and a header stating how many comments it satisfied and in which order.

The accepted input forms were verified: a bare id and a full watch URL both returned the record. A malformed string was refused with `isError: true` and `That does not look like a YouTube link or video id.` The vendor's limits are **2,000** top-level comments a day counted per network address, **100,000** with a Pro key, data from the official YouTube Data API, no comment or prompt storage. Class note: [YouTube Kit](/hermes/mcp/servers/external/youtube-kit-mcp/) is a self-hosted channel-owner server for analytics, uploads and moderation; this reads the audience of anybody's public video with no credential, which is a research job rather than a publishing one.

## Shipped 3: VeraxGuard, the first company register here

[VeraxGuard](/hermes/mcp/servers/external/veraxguard-mcp/) is the first direct company-registry surface in this catalog. Discovery is open: `initialize` **200** as `veraxguard` **0.2.0** and `tools/list` **200** with **2** tools and full schemas, `search_companies` by name with a `FR`-only country enum and a limit of 1 to 25, `get_company` by registry number. Execution is gated: `tools/call` without a key answered **401** with `{"error": "invalid_api_key"}`, and the REST twin answered **401** with the same error code in different words, which is a key rather than an OAuth handshake since neither surface sends a `WWW-Authenticate` header.

The vendor's documented record carries the field set a diligence loop needs, quoted as the vendor's example: normalised `status` of `active`, `closed`, `insolvent` or `unknown` with `status_raw` preserved, `legal_form` code and label, `incorporated_on`, `registered_address`, `industry` under NAF_REV2, and a `source` block naming INSEE Sirene and INPI RNE with the `Licence Ouverte / Etalab 2.0` licence and a `retrieved_at` stamp. The official registry entry was published **2026-12-06T17:20:56Z** as `com.veraxguard.api/company-registry` **0.2.0**. Two limits recorded: France is the only country the schema accepts today, and there is no self-serve key or published price, the vendor page asks for an email with the intended use.

## Held, with the shelf named

**Gainflow** (#9034) is held on the scraping and credit shelf this catalog already carries through [Calotype](/hermes/mcp/servers/external/calotype-mcp/) and [Ultimate Web Scraper](/hermes/mcp/servers/external/ultimate-web-scraper-mcp/). It is also fully gated: `initialize` answered **401** with `application/problem+json` and `{"code": "UNAUTHORIZED", "detail": "Sign in via OAuth 2.1 or pass Authorization: Bearer ***"}`, so `tools/list` returned nothing and the filing's 26 tools stay the vendor's claim rather than a measured list. Two of its surfaces are not covered by the scraping shelf and are recorded for a later pass rather than decided here: the brand-kit tool that returns logos, colours, fonts and a `DESIGN.md` for a domain, and the merchant KYB audit that returns MCC and risk tier with NAICS and SIC codes. Both would need a credential to be judged on substance.

## Listings re-measured

- **mcpservers.org**: all sixteen server-bearing maps **200**; both CorpusIQ slugs remain in the canonical union; detail routes stay **403** under the standing edge policy.
- **mcp.so**: `/servers/corpusiq-docs` **200** at **856,681 bytes**, unchanged from the midday read; the product slugs remain **404** with filing **#3537** open since 2026-08-12.
- **Glama**: `/mcp/connectors/io.corpusiq/multi-source-mcp` **200** at **548,761 bytes**.
- **Official registry**: `io.corpusiq/multi-source-mcp` **1.0.0 to 1.0.3**, with **1.0.3** the latest record.
- **Smithery** and the **Anthropic** watcher were not re-probed in a one-hour supplement; the midday measurement stands at Smithery **500** on the search API with a live detail record, and the Anthropic watcher exit **0** over **1,288** pages with no listing.
