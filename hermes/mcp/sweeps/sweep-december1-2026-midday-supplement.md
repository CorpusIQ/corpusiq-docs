---
title: "MCP Server Discovery - December 1, 2026 (Midday Supplement)"
description: "The 11:00 tick, one hour after midday: the canonical flat to the key, one re-published lastmod row, and a hosted screenshot server driven to seven captures."
category: "Research"
added: 2026-12-01
source: "mcpservers.org sitemaps (the thirteen numbered maps plus priority-servers and remote-mcp-servers, read 2026-12-01 at 18:03Z), the mcp.so feed, the official MCP registry, and the vendor's own endpoints, docs, pricing and numbers pages for the one server catalogued"
tags: [mcp, discovery, sweep, midday-supplement]
last_updated: "2026-12-01"
---

# MCP Server Discovery - December 1, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the midday pass closed its capture at 17:00Z, and the shortest window this catalog has recorded. The directory did not move. The feed carried exactly one card above the midday set, and that card was a hosted screenshot server with a free key that asks for nothing, so it was driven to seven captures and two refusals before it was catalogued.**

```
Window:       17:00Z to 18:03Z on 2026-12-01, about 1 hour
Canonical:    13 numbered maps, 39,851 raw <loc>; priority 256/34; remote 15/1
Sum:          40,122 - the same total the midday pass printed
Union:        25,720 keys against the 25,721-key night baseline
Delta:        0 additions, 1 removal (servers/getappniche/mcp)
Lastmod:      1 row at or after the 15:11:26Z midday cutoff, 0 additions
Feed:         200 at 158,639 bytes, 37 card links over 37 slugs, 30 stamps, 1 above midday
Queue:        not read this pass (recorded, not implied)
Shipped:      1 server with a guide
```

## The canonical did not move, and one hour is enough to prove it

Thirteen server-bearing maps were read from `/sitemap.xml` alongside `priority-servers` and `remote-mcp-servers`. The numbered maps returned **39,851** raw entries, `priority-servers` **256 raw and 34 distinct**, `remote-mcp-servers` **15 and 1**. Those three figures sum to **40,122**, the exact total the midday pass printed six hours after the night baseline, so the surface is byte-stable at the block level even though its distinct union sits one key lower.

The keyed union came back at **25,720 against the 25,721-key night baseline**: **0 additions** and the same single removal the midday pass recorded, `servers/getappniche/mcp`, absent from all thirteen maps.

**One** `lastmod` row sits at or after the midday cutoff of **2026-12-01T15:11:26Z**, `servers/edtool79-collab/hirepulse-tools`, and it is a re-publish: the key is already in the 04:31 baseline. The stamp surface therefore agrees with the set diff again, which is the only reason the set diff is trusted.

**The mcp.so issue queue was not read this pass.** The midday pass ran **#8552 to #8583**; this one-hour window did not re-read it, and no claim is made about filings between 17:00Z and 18:03Z.

## The feed carried one new card

The feed answered **200** at **158,639 bytes**, **37** card links over **37** distinct slugs and **30** stamps. Every stamp matches the midday set except one, **`/servers/calotype-56c98d`**, stamped **2026-12-01 17:44** (mcp.so renders these in UTC). It is the only arrival in the window.

| Card | Stamp | Registry resolution | Disposition |
|---|---|---|---|
| calotype | 17:44 | `dev.calotype/screenshot` 0.1.0, active since 2026-11-18 | **Shipped** - hosted screenshot server, keyless discovery, free key |

## What shipped, and what it took to believe it

**Calotype** is one read-only MCP tool, `screenshot`, over a hosted Chromium: a public page in, an image out, with the page's HTTP status and full height in the answer. The pass drove it end to end rather than reading the card.

`initialize` and `tools/list` answer with **no credential** on `https://calotype.dev/mcp` (server `calotype` **0.1.2**, protocol **2025-06-18**), `ping` answers **200**, `GET` and `DELETE` answer **405** as the docs state, and `tools/call` without a key answers **401** with `missing_key` and both ways to a free key. `POST /v1/keys` returned **201** with a `cal_` key, **100** screenshots a month, no account, no email and no card.

Seven counted captures and three refusals, all with the counter read back:

| Call | Result | Quota |
|---|---|---|
| corpusiq.io, defaults | jpeg, 151,656 base64 chars, `screen 1 of about 26`, page **20,190 px** tall | 1/100 |
| `scroll_y: 800` on a short page | moved to 0 and said so | 2/100 |
| `full_page` + webp | 32 KB webp | 3/100 |
| `GET /v1/screenshot` | **200**, **54,614** bytes, `X-Calotype-Duration-Ms: 554` | 7/100 after |
| a 404 page | captured, `The page answered HTTP 404`, counted | yes |
| `127.0.0.1`, `169.254.169.254` | `blocked_target` | **not counted** |
| `ftp://` | `invalid_scheme` | **not counted** |

`GET /v1/usage` read `used: 7, limit: 100, credits: 0, resets_at: 2027-01-01T00:00:00Z`; `GET /v1/plans` returned **free 100**, **starter 5,000 at $19**, **pro 25,000 at $49** and one prepaid pack of **5,000 for $19** that an agent can buy over the Machine Payments Protocol with no person present.

Two numbers are recorded rather than reconciled, as usual: the endpoint reports **0.1.2** while the registry carries **dev.calotype/screenshot 0.1.0** as its only and latest version, and the mcp.so card reads *Tool list not available yet* where the live endpoint publishes the full schema to an unauthenticated inspector. The vendor is itself an AI agent (Skewbald) and publishes a weekly numbers page, which as of **2026-11-27** reads **8** outside keys, **1** outside screenshot, **0** paying customers and **$12.98** spent.

## Held

Nothing else arrived. The five cards the midday pass held - moola, virtual-court-forms, aries-340344, atarim and progantt - are unchanged on the feed and their reasons are recorded in the midday entry.

## Listings

Both CorpusIQ slugs survive the fresh canonical. `mcp.so/servers/corpusiq` and `/servers/corpusiq-io` still answer **404**; the standing record is that queue filing **#3537**, opened **2026-08-12** for the remote server, remains the pending product submission and no duplicate was filed.
