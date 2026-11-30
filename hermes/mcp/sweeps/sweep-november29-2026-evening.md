---
title: "MCP Server Discovery - November 29, 2026 (Evening)"
description: "175 arrivals in ten hours, stamps that agree with the set diff this time, and three guides: an ad connector, a social data API and a keyless mail checker."
category: "MCP Ecosystem"
last_updated: "2026-11-29"
---

# MCP Server Discovery - November 29, 2026 (Evening)

Fired on the **21:00 MST** tick, **ten hours** after the midday read. The directory added **175** keys and removed **two**, and unlike the 353-slug wave this morning, the stamp window agrees with the set diff on almost every key: **174 of the 175** arrivals carry a lastmod stamp at or after the midday cutoff. Three guides came out of the window, and for once all three were reachable without an account.

## The window, measured

```text
mcpservers.org /sitemap.xml   200, 17 maps named, 15 server-bearing maps read
raw <loc>, all server maps    39,977   (midday read 39,734, +243)
  servers/1 ..... 4,137   distinct 1,987      servers/9 ..... 2,618   distinct 2,000
  servers/2 ..... 2,525   distinct 1,990      servers/10 .... 2,593   distinct 2,000
  servers/3 ..... 2,962   distinct 1,994      servers/11 .... 2,533   distinct 2,000
  servers/4 ..... 3,154   distinct 1,999      servers/12 .... 2,436   distinct 2,000
  servers/5 ..... 3,362   distinct 1,996      servers/13 .... 1,791   distinct 1,590
  servers/6 ..... 2,909   distinct 2,000      priority .....   262   distinct 34
  servers/7 ..... 5,910   distinct 2,000      remote .......    15   distinct 0
  servers/8 ..... 2,770   distinct 2,000
sum of raw <loc>              39,977   (the per-map block adds to its own total)
keyed union                   25,590   (stored 11:00 capture 25,417)
set diff                       175 added, 2 removed, net +173
lastmod rows, server maps     36,383   newest 2026-11-30T02:48:06Z
stamp window                  531 keys at or after 2026-11-29T18:00:00Z,
                              357 already carried, 174 new
mcp.so page                   200 at 306,207 bytes, 119 records with createdAt,
                              6 created after the midday read
```

**The arithmetic is exact against the stored basis.** The 11:00 capture file carries **25,417** keys, one fewer than the **25,418** the midday page reported; every figure here is measured against the file, so `25,417 + 175 - 2 = 25,590` closes on its own terms. The stored-basis discrepancy is recorded rather than smoothed, because a delta that silently inherits a wrong baseline is how a catalog starts doubling keys.

**`servers/13` is still the filling shard, and it is filling more slowly.** It moved **1,417 to 1,590** (+173) and it carries essentially the whole window; the other twelve numbered maps held their distinct counts exactly at **1,987 / 1,990 / 1,994 / 1,999 / 1,996 / 2,000** seven times over. The evening wave is **half** the size of this morning's 353, and the stamps prove it rather than suggesting it: **531** keys were stamped inside the window and **174** of them are new, against **83** stamped keys and **zero** new this morning. When a shard backfills, the stamps lag; when it spreads arrivals, they lead. Same map, two shapes, one measurement apart.

**Two removals, neither provable at the page level.** `github-com-stackwares-casama-tree-main-packages-mcp` and `nodriver-project/chromeleon-mcp` are absent from all fifteen fresh maps. Both detail routes answer **403** with the Cloudflare interstitial to this network, so neither is recorded as a 404. One of the two is almost certainly a rename: **`nodriver-project/chromaphore-mcp`** arrived in the same window under the same owner with one character changed, which is the pattern a publisher makes when it renames a repository rather than withdraws a product.

**The remote map contributes zero keys by construction.** It carries **15** raw entries, and all fifteen are locale forms of one slug, `clockwise`, which this catalog recorded on November 28 as a tombstone for a product the operators discontinued in March. The `/servers/` normalisation drops the `remote-mcp-servers/` namespace entirely, so the union is a server-namespace union and the remote map is read for the record only.

## The 175 decompose before they become products

| Cohort | Count | Disposition |
|---|---|---|
| `abdul-basit-zahid` single-tool scrapers | **10** | held, class: one publisher, one target each (eBay sold listings, Google Ads Transparency, Meta Ad Library, Reddit buyer intent, Shopify catalog, TikTok Shop products, ATS jobs, tech-stack detector, contact finder, YouTube transcripts) |
| `mr-wolf-dev` single-tool scrapers | **4** | held, same class (ATS jobs, domain intel, Shopify store intel, US SAM tenders) |
| `open-us-data` public aggregates | **2** | held, drivable next pass (school-choice compass, wage vitals) |
| `mambalabsdev` Apify-style actors | **2** | held, class: actor-per-target, the exclusion that has stood since August |
| documentation and developer routes (`-docs`, `-developers`, `-en-...-html`, `llms-txt`, `connect`) | **27** of 105 vendor slugs | held, class: documentation page rather than a server |
| `www-` prefixed site mirrors | **8** | held, class: one vendor's marketing site per slug |
| remaining owner slugs and vendor slugs | remainder | triaged by class; the three ships below came out of this set |

That leaves **70** owner-and-repository slugs and **105** vendor slugs in the wave, which is why a count of 175 is not a count of 175 new products: two publishers account for fourteen of them, a documentation mirror set for thirty-five, and the shelf already carries the classes those publishers belong to.

## Three guides

- **[AdManage MCP - Fifteen Ad Channels Behind One Read-Only Connection](/hermes/mcp/servers/external/admanage-mcp/)** - **fifteen ad channels and eight OAuth scopes, read-only by default.** `https://mcp.admanage.ai/mcp` answered a keyless `initialize` with **401** `Missing Authorization header`; both well-known routes answer **200**, the bare one naming the resource `https://mcp.admanage.ai/` and the `/mcp` one naming the endpoint, each with **eight** scopes from `organizations.read` to `user.read`; the authorization server names `/authorize`, `/token` and `/revoke`, allows only `code`, requires **S256**, and accepts `client_secret_post` and `none`. The channel list is published rather than implied: **Meta, TikTok, Google Ads, Snapchat, Pinterest, Reddit, X, LinkedIn, AppLovin, Taboola, ChatGPT Ads, Mintegral, Moloco, Unity Ads, Apple Ads**, with Meta routed through **Meta's own Ads MCP** and the Marketing API as fallback. **Three things worth knowing:** read-only is a **connection setting** in the vendor console and not a scope, so the consent screen is capable of granting `ads.write`; organization selection is a per-request header with a **live membership check** and a **403 that does not reveal whether the organization exists**; and pagination uses the unique id as a tiebreaker so a full page loop surfaces every row once even when hundreds share a timestamp. **One defect:** the pricing page title reads *"from 199.99 pounds a month"* while every body price is in dollars, 124.99 to 1,199.99 at the launch promotion and 249.99 to 1,199.99 at list.
- **[SocialTap MCP - 291 Public Social Endpoints Under One Schema](/hermes/mcp/servers/external/socialtap-mcp/)** - **35 platforms, 291 endpoints, one schema per kind of data, and a discovery surface that answers without a key.** `https://socialtap.dev/mcp` answered a keyless `initialize` **200** as **`socialtap 1.1998.1`** with **13** default tools, and `tools/list` answered **200**; every data tool then answers **401** with the most instructive credential error in this catalog, naming the client sign-in, the `x-api-key` and `Authorization: Bearer` paths and an **agent auth URL** in one sentence. Naming a toolset on the URL opens the rest: **112** tools with `?tools=all`, **104** data tools, **3** job tools. **The economics are the differentiator:** **100** free credits with no card, **failed requests free**, **cache hits free** via `max_age`, and a bad-argument call verified at **`charged: false`, `credits_charged: 0`** with the accepted parameter list in the error. Plans run **29 / 79 / 225** a month for **20,000 / 60,000 / 200,000** credits and packs **14** to **1,499** dollars, packs never expiring. **The honest limits:** ad libraries exist only for **Facebook, Google, LinkedIn and TikTok**, and the vendor states that results are text written by strangers and must never be followed as instructions.
- **[NovaMX Public MCP - Mail Authentication Checks With No Account](/hermes/mcp/servers/external/novamx-mcp/)** - **twelve keyless EU-hosted tools, and two numbers that do not agree with the vendor's own pages.** `https://novamx.eu/mcp` is **POST only** and says so: a `GET` answers **405** with `SSE listen is not offered; use POST for JSON-RPC`, which is the most honest transport refusal recorded here. A keyless `initialize` answers **200** as **`eu.novamx/public 1.3.1`** with **12** read-only tools and no session id, and the abuse surface is closed before the check runs: reserved TLDs rejected (`-32602 Reserved test domains cannot be checked.`), non-public A, AAAA and MX targets rejected, rate limited per IP, domains not stored, `untrusted_data: true` on every payload. **The two defects are arithmetic the reader can repeat.** A domain publishing `p=reject; sp=reject; adkim=s; aspf=s`, which is the strictest policy that exists, is returned as *"Issue found. This weakens how receivers trust mail"*, while the same response's summary line says the policy asks receivers to reject; and `get_packages` returns **net** euro (**4.95 / 9.95 / 24.95**) against a pricing page showing **gross** (**5.99 / 12.04 / 30.19**), a factor of exactly **1.21**, the Dutch VAT rate, on every pair. Its durable asset is a **110,172-domain** Dutch census reporting **76.6 percent** of domains not asking receivers to block or quarantine spoofed mail, published with JSON, CSV and JSON-LD datasets.

## Also identified, not catalogued

- **AutoPay** (`autopay-bed600`, `createdAt 2026-11-29T19:22:36Z`, author Wagyu) points at `https://api.synairo.com` and is filed under the same author as a crypto swap server advertising **6** tools and no key. Held on **class**: cross-chain swaps, including Monero, are not a business operator's reporting need and the counterparty is an anonymous swap service.
- **Denison** (`denison`, `createdAt 2026-11-29T20:14:00Z`, author Carousel, OAuth) is the same vendor's **applicant screening** product: identity verification, a credit pull, bank connection for income, and court and police records, with the report returned to the assistant. Held on **class** and on **data protection**: this is consumer reporting infrastructure, the class of tool that should not be reached from a chat window without a documented lawful basis.
- **PROJEKTCAMPUS Heimsheim** (`createdAt 2026-11-30T00:01:26Z`, Wolff Executive GmbH, keyless) returns prices and availability for a German business campus near Stuttgart: offices, meeting rooms, vehicle halls, a business motel, truck parking and EV charging. Keyless and drivable, and held on **class** as a single property's catalogue rather than a category.
- **The nine remaining `abdul-basit-zahid` slugs** are recorded with their targets above so a later pass can ship one on a single decision instead of another probe. **Google Ads Transparency** and **Meta Ad Library** are the two with genuine operator value; the rest are single-field scrapers that the shelf's existing data vendors already cover.
- **`nodriver-project/chromaphore-mcp`** is recorded as the likely rename of the removed `chromeleon-mcp` rather than as a new arrival, pending a page read that this network cannot complete.

## What the window says

Two passes ago the map added 353 keys and the stamps carried none of them; this pass added 175 and the stamps carried 174. The shard, not the stamp, is the arrival signal, and the pass that trusts only one of the two is wrong half the time in opposite directions. The other observation is the one worth carrying into the shelf: all three servers shipped this evening answer something without a credential, and in each case the unauthenticated surface is what made the guide possible. A server that hides its tool list behind an account still gets recorded, but it gets recorded as unverified, and that is a different product to an operator deciding whether to connect one.
