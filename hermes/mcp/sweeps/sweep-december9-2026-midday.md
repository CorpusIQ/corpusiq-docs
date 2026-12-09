---
title: "MCP Server Discovery - December 9, 2026 (Midday)"
description: "A seven-hour window with an identical key set and 14 fewer raw entries, plus a keyless email pricing calculator and a public attention board for 209 countries."
category: "Research"
added: 2026-12-09
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-09 at 17:01Z and diffed against the 10:04Z night capture on disk; mcp.so /feed read at 17:02Z and diffed against the stored night feed; chatmcp/mcpso issues #9320-#9355 with bodies; POST initialize, tools/list and tools/call against https://espcost.com/api/mcp and https://fame.am/api/mcp; listings re-read at mcpservers.org, mcp.so, glama.ai, the Smithery registry API and registry.modelcontextprotocol.io; scripts/anthropic_directory_watch.py exit 0 over 1,293 pages"
tags: [mcp, discovery, sweep, midday, email-marketing, pricing, media, attention, rankings, keyless, listings]
last_updated: "2026-12-09"
---

# MCP Server Discovery - December 9, 2026 (Midday)

**The directory moved without adding anything: 14 raw entries fell away while the key set stayed exactly the same, so the material came from the filing queue, where a keyless email platform calculator and a public-figure attention board were sitting unread.**

```text
Window:     2026-12-09T10:04Z to 2026-12-09T17:05Z, seven hours
Canonical:  17 server-bearing maps, all 200
Raw:        43,224 <loc> against 43,238, down 14
Union:      28,440 keys on both sides, 0 additions and 0 removals
Stamps:     294 lastmod rows at or after the cut-off, 147 distinct keys, all already held
Feed:       200 at 156,809 bytes, 37 server anchors, 37 distinct slugs, 30 stamps, 8 in and 6 out
Queue:      #9320-#9355, 36 filings
Shipped:    2 servers with guides
```

## The directory: same keys, fewer entries

The night pass closed its capture at **10:04Z** on seventeen server-bearing documents. This pass fetched the same seventeen at **17:01Z** and every one answered **200**. The raw `<loc>` total fell from **43,238** to **43,224**, a difference of **14** entries, while the locale-stripped key set read **28,440** on both captures. A raw fall with an identical key set is a serving change, not a purge: the same pages are reachable by the same slugs and the duplicate or alternate forms that carried the raw count have thinned.

| Map | Raw | Distinct |
|---|---|---|
| servers/1 | 4,184 | 1,987 |
| servers/2 | 2,519 | 1,990 |
| servers/3 | 2,955 | 1,994 |
| servers/4 | 3,201 | 1,999 |
| servers/5 | 3,334 | 1,996 |
| servers/6 | 2,891 | 2,000 |
| servers/7 | 5,850 | 2,000 |
| servers/8 | 2,689 | 2,000 |
| servers/9 | 2,588 | 2,000 |
| servers/10 | 2,566 | 2,000 |
| servers/11 | 2,509 | 2,000 |
| servers/12 | 2,377 | 2,000 |
| servers/13 | 2,432 | 2,000 |
| servers/14 | 2,437 | 2,000 |
| servers/15 | 425 | 425 |
| priority-servers | 252 | 34 |
| remote-mcp-servers | 15 | 15 |
| **Total** | **43,224** | **28,440** |

The `lastmod` scan is the second proof that nothing arrived: **294** rows carry a stamp at or after **10:04Z**, they collapse to **147** distinct keys, and **every one** is already in the prior union. The newest stamp anywhere on the maps is **2026-12-09T15:49:08Z**, a re-stamp of an existing page rather than an arrival. Two of the held keys are the corpusiq entries themselves, `servers/corpusiq-io` and `servers/corpusiq/corpusiq-docs`, both inside `servers/5.xml`.

## The feed: eight arrivals, all on named shelves

mcp.so `/feed` answered **200** at **156,809 bytes** with **37** server anchors over **37** distinct slugs and **30** paired stamps. Eight slugs are new to the feed against the night capture and six left it. The arrivals, top down: `sonarqube-mcp-server-a1fb40`, `posterly-0e91e8`, `unblocked`, `deposio`, `bujasaju-mcp-ae2530`, `slideworks`, `speakup-speaker-booking` and `lazybooks`, stamped **16:42Z** to **12:01Z**. Each was read on its detail route and dispositioned rather than probed at random:

- **LazyBooks** is a QuickBooks alternative for small-business accounting at `lazybooks.com/mcp` with OAuth sign-in, on the accounting shelf the catalog already carries.
- **Slideworks** generates consulting-grade decks from a curated layout library, on the presentation-generation shelf.
- **Posterly** drafts and schedules posts across **18** social platforms, on the saturated social-posting shelf.
- **Deposio** takes rental security deposits by card in France with **6** tools, and `initialize` answered **401** `missing_api_key` with a French sign-in notice, so it is filed as a documented tier.
- **SpeakUp** exposes speaker search and booking, **Unblocked** is an application-context server at `getunblocked.com`, `bujasaju-mcp-ae2530` is the slug-dup form of a property listing already recorded on the November 18 sweep, and `sonarqube-mcp-server-a1fb40` is a suffixed duplicate of a SonarQube entry already in the feed rotation.

## The queue: 36 filings, two driven and shipped

The chatmcp/mcpso window runs **#9320** to **#9355**. Most filings name a vertical that a prior pass already ruled on: BeatAPI is the media-generation fleet, subSEO and TrendMark are the SEO shelves, UnitX is the crypto and DeFi shelf, MaskRail is data masking beside `datamask-mcp` shipped last night, and TorrentClaw is the torrent class. Five answered with a Cloudflare challenge on `initialize` (**IVFcost.co #9330**, **Frontier #9355**, **StartupPerks #9334**) or demanded a credential (**edrone #9342**, **Fordly #9333**, **BotSpace #9331**, **Kabi #9324**, **URL to Price #9349**, **PriceAPI #9350**, **TrendMark #9335**). Two were keyless and had real data behind them.

### ESP Cost Pricing Calculator

`espcost-mcp` **1.0.0** at `https://espcost.com/api/mcp`, **3** tools, no key and no session id. At **25,000** contacts and **100,000** monthly emails it returned seven quotes from **$82** (Brevo Starter) to **$489** (ActiveCampaign Starter) a month, with Klaviyo at **$400** and Mailchimp at **$310**, and a head-to-head naming Mailchimp **$90 a month and $1,080 a year** cheaper. Every row states whether unsubscribed contacts are charged, which is what separates two quotes at the same sticker. At **500,000** contacts only Brevo and Kit return a number and five return `custom_quote`, and a request at **600,000** is refused with *"contacts: maximum is 500000"* inside an HTTP 200. [Guide](/hermes/mcp/servers/external/espcost-mcp/)

### Fame

`fame` **2.1.1** at `https://fame.am/api/mcp`, **16** tools, keyless boards. It ranks public figures by how many people read about them in every language, and it says what normal looks like: the world board returned **Donald Trump at 62,921 readers a day** with a `change_vs_usual` of **0.72**, and `why_in_the_news` on Cristiano Ronaldo answered `state: usual` against a personal usual of **45,829**. `who_is_rising` returned **Roman Kopylov at 103.53x** his own baseline, flagged **unexplained**, and Shakira Caine at **94.8x** with a dated moment and its sources. The vocabularies are closed: **20** moment kinds, **209** countries, **41** fields, **270** tags. Two defects are recorded in the guide: the world board's printed order is not strictly the `readers_per_day` it prints, and the reader history and people comparison are plan-gated, answering `isError: true` with an upgrade notice on the free tier. [Guide](/hermes/mcp/servers/external/fame-am-mcp/)

**Also identified this pass (not catalogued).** Dhamma.Gift (`api.dhamma.gift/mcp`, keyless, **7** tools over the Pāli canon) is a religious reference library and is held on that shelf. UnitX Financial OS is keyless with **50** tools over non-custodial DeFi and quant workflows and is held on the crypto shelf. Deposio is a French rental-deposit service with **6** tools behind an API key. IVFcost.co, Frontier Research and StartupPerks each answered a Cloudflare **429** challenge on `initialize` and stay unprobed. Kabi's Spanish events data, BotSpace, edrone, Fordly, URL to Price, PriceAPI and TrendMark all refused without a credential.

## Listings re-measured

| Directory | URL | Status | Our entry |
|---|---|---|---|
| mcpservers.org | `mcpservers.org/servers/corpusiq-io` | canonical sitemap entry present in `servers/5.xml`; detail route **403** Cloudflare interstitial | listed |
| mcp.so | `mcp.so/servers/corpusiq-docs` | **200**, 857,161 bytes, **175** mentions | listed; #3537 open since 2026-08-12 for the other slugs |
| Glama | `glama.ai/mcp/connectors/io.corpusiq/multi-source-mcp` | **200**, 549,668 bytes, **596** mentions | listed |
| Glama (servers route) | `glama.ai/mcp/servers/CorpusIQ/corpusiq-docs` | **200**, 188,023 bytes | listed |
| Smithery | `registry.smithery.ai/servers/benoit-p/Cprusiq` | **200**, 214,127 bytes, displayName **CorpusIQ** | listed |
| Official registry | `registry.modelcontextprotocol.io/v0/servers?search=corpusiq` | **200**, 4 records, **1.0.3** `isLatest` | listed |
| Anthropic directory | `api.anthropic.com/api/directory/servers` via `anthropic_directory_watch.py` | exit **0**, 1,293 pages scanned, **0** hits | not listed |

Two API-level notes carry forward: mcp.so's `/servers/corpusiq` and `/servers/corpusiq-io` answer **404** while the docs slug answers **200**, so the filing #3537 remains the only open item; and the Smithery **search** endpoint answered **500** at a 40-byte body while the direct record answered **200**, which is a search-API defect rather than a delisting.

## New directory leg

A GitHub search for MCP and awesome lists surfaced one ledger gap and two clean targets. **jyjyxt/awesome-agent-extensions** already carries a CorpusIQ submission that is absent from every skip list, so it is added to the ledger rather than resubmitted. **Kuberwastaken/awesome-claude-mcp-servers** and **Appnova-EU-OU/awesome-remote-mcp-servers** are clean of any CorpusIQ issue and both take a JSON entry by pull request against a schema, so submission moves to the next pass with the format recorded. The remaining results are either already tracked (`sagargupta16`, `tensorblock`, `abordage`, `zhuyansen`, `puliczek`) or out of scope as security lists, skill hubs and domain-specific collections.

## What the window says

- **A falling raw count with a fixed key set is not a purge.** 294 re-stamps over 147 held keys, and zero rows that produced a new slug, is the same signal as a byte-identical capture read through a different lens.
- **The queue is where the material is now.** Both ships came from filings, not from the directory or the feed, which is the fifth consecutive pass where the canonical delta contributed nothing shippable.
- **Keyless is the gate that matters.** Every platform that refused without a credential stayed unmeasured; every product that answered became evidence within four calls.
- **Pricing tools are their own category.** A calculator that returns seven providers, the billing model and its own ceiling is more useful than a comparison article that returns one number and a discount code.
