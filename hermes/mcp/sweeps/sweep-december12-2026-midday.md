---
title: "MCP Server Discovery - December 12, 2026 (Midday)"
description: "The directory's largest key-set expansion in the log: 765 new pages, 471 vendor names never seen before, one removal, and three servers catalogued."
category: "Research"
added: 2026-12-12
source: "mcpservers.org /sitemap.xml and its fifteen server-bearing shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-12 from 17:34Z and diffed against the 28,776-key canonical written at 11:33Z; mcp.so /feed read at 17:36Z at 155,132 bytes and diffed against the 03:00 MST capture on disk; chatmcp/mcpso issues #9615-#9638 listed at 17:38Z with four bodies read in full; POST initialize, tools/list and fourteen tools/call requests against api.stockdatum.com, listingrail.com and four saveyourclicks.com endpoints; an EDGAR accession and a rightmove listing cross-checked live"
tags: [mcp, discovery, sweep, midday, directory-expansion, sec-edgar, property-data, google-ads, oauth]
last_updated: "2027-01-02"
---

# MCP Server Discovery - December 12, 2026 (Midday)

**Ten passes of zero additions ended with 765 of them.** The directory that had held flat at 28,776 keys since December 10 re-served its whole shard set this afternoon with **765** pages the canonical had never seen and **1** removal, which is the largest key-set expansion in this log, forty-nine above the 716 the December 8 evening pass recorded. Most of the arrivals are pages named after a vendor domain rather than a product line, and **471** of them carry a vendor token the canonical has never carried before. Three servers from that wave and the queue were measured and catalogued.

```text
Window:     2026-12-12T11:33Z to 2026-12-12T18:05Z, six and a half hours
Documents:  15 server-bearing shards, all 200 (plus priority and remote)
Raw:        43,878 shard <loc> + 250 priority + 15 remote
Union:      29,540 normalised keys against a 28,776 baseline
            765 additions, 1 removal
Stamps:     19,179 of 43,878 shard rows carry a lastmod (43.7%); 41 rows at or
            after the cutoff, collapsing to 33 keys, 2 of them new
Feed:       200 at 155,132 bytes, 37 anchors over 37 distinct slugs, 1 in / 1 out
Queue:      #9615-#9638, 24 filings, 8 with a published endpoint
Shipped:    3 servers with guides
```

## The directory: a re-import wave, not 765 products

Fifteen server-bearing documents answered **200**. The shards hold **43,878** raw rows against **42,960** at the night capture, priority **250** and remote **15**. The locale- and fragment-normalised key set came back at **29,540** against the **28,776** written at **11:33Z**: **765 additions and one removal**. The removal was `/servers/saltcrate-com`, which left the set without a tombstone or a redirect.

The additions decompose cleanly by URL shape:

| Shape | Count | What it is |
|---|---|---|
| Vendor-name page | **628** | a single segment, usually a product or a domain with the dots flattened |
| `www-` rooted | **54** | the same thing written as a host name, 3 of them npmjs package routes |
| Apify actor page | **41** | an actor marketplace listing exposed as an MCP endpoint |
| `docs-` route | **15** | a documentation page rather than a server page |
| GitHub tree path | **11** | `github-com-<owner>-<repo>-tree-main-...` flattened into a slug |
| Microsoft Store page | **5** | `apps-microsoft-com/detail/...` app listings |
| `api-` route | **4** | an API documentation page |
| `mcp-` host | **4** | a dedicated `mcp.` subdomain page |

That shape distribution matters more than the count. **130** of the 765 are routes or mirrors that were never sold as separate products, and the **628** vendor-name pages are not obviously new either. The pass ran a token test to separate the two: for every added slug, strip the generic words (`mcp`, `server`, `docs`, `api`, `app`, `ai`, `connect`, `agents` and fifty more), then ask whether any remaining distinctive token appears anywhere in the 28,776-key canonical.

- **294** of the 765 share a distinctive token with a canonical row. These are new URL forms of vendors already in the set. `apify-com-jintao-stripe-shopify-1099k-reconciler-mcp` is the clearest example: the actor was already reachable, the directory just gave it a second address.
- **471** carry no shared token at all. These are vendor names the canonical has never held, and they are where the genuinely new products live. `stockdatum-com` was one of them.

The keyword screen then cut the 471 down to what a business operator would touch: **76** of the 765 mention a business function in the slug - invoice, accounting, reconciliation, CRM, ads, SEO, KYB, procurement, ATS, payroll, compliance, pricing. Everything else is consumer, hobby, gaming or developer-infrastructure.

**The stamps moved in the useful direction for once.** **19,179** of the **43,878** shard rows carry a `lastmod`, **43.7%**, close to the night's **42.8%** and far below the 62.9% the evening before that. **41** rows sit at or after the **11:33Z** cutoff, collapsing to **33** distinct keys, and only **2** of those keys are outside the baseline: `claimraven/va-rulebook-audit-mcp` and `www-npmjs-com-package-sankaku1128-x402-precheck-mcp`. So the stamps are not what detected this wave - the set diff is. A directory that adds 765 pages while stamping 43.7% of its rows is a directory whose `lastmod` cannot be used as an arrival signal at all.

## The feed: one in, one out

`/feed` answered **200** at **155,132 bytes** with **37** anchors over **37** distinct slugs and **30** timestamps. **1** card arrived and **1** left against the 03:00 MST capture: `incrediblefi-personal-loan-marketplace` arrived and `hq` left.

| Card | Fate |
|---|---|
| `incrediblefi-personal-loan-marketplace` | held, personal loan marketplace, consumer-finance shelf |

`hq` is worth noting only because the December 9 evening pass measured its Cognito OAuth chain and held it for a tool list it never published. It has now left the feed, so the follow-up is closed by attrition rather than by a decision.

## The queue: 24 filings, eight with an endpoint

Issues **#9615** through **#9638** were filed inside the window. Four bodies were read in full and every filing's endpoint line was extracted.

- **SaveYourClicks** filed **four** connectors in four minutes (**#9629** to **#9632**) - Google Ads with 62 tools, GA4 with 46, Search Console with 45 and Search Console full access with 47. All four measured and shipped, see below.
- **koigrid** (`#9635`) publishes `https://koigrid.com/mcp` with OAuth 2.1 including dynamic client registration and S256, and a tool list that starts `list_resources`, `deploy_...`. Held on the deploy-infrastructure shelf: a hosting control plane is a write surface with production consequences and no keyless read to measure.
- **NotaMCP** (`#9633`) at `notamcp.com.br/mcp` declares mixed auth with four public read-only tools - a Brazilian notary-document surface. Held on the regional-document shelf, named rather than probed because the pass had three deeper servers in hand.
- **Sellkit** (`#9628`) at `api.sellkit.pl/v1/mcp`, OAuth 2.1 with a Sellkit account sign-in. Held on the e-commerce account shelf.
- **Diamond Exch** (`#9638`) and **Fancy Odds** (`#9637`) both publish `search_docs` and `list_endpoints` as their whole surface with no auth. That is a documentation server rather than a data server, and the pass names the class: an MCP endpoint that only answers questions about its own API is a discovery page with a protocol wrapper.
- **TraderForecasts** (`#9616`) publishes a WordPress route, `traderforecasts.com/wp-json/stox/v1/mcp`, which is the first WordPress REST path seen on this queue. Held on the trading-signal shelf.
- Out of scope by name: **free-api-list**, **GlycoTrace**, **Halo**, **HVO**, **FindMyBedding**, **EVLease**, **Finatic**, **Demofy**, **Sightline**, **NanoIP**, **Sheriff Check**, **BeamWeft**, **SaaS Price Watcher**, **The NLS** and the two gambling-odds peers.

## Ships

**[StockDatum MCP - SEC Filings, Free to Sample, Half a Cent to Ask](/hermes/mcp/servers/external/stockdatum-mcp/)** is the finance pass and the best-measured server of the window. **8** tools, **2** keyless. Measured: `initialize` **200** in **201 ms** as **com.stockdatum/sec-filings 1.0.2**; `probe` **200** in **49 ms**; `sample` across six datasets returned **629,816** rows in total - Form 4 **206,455**, fails-to-deliver **348,853**, Form 144 **43,723**, 8-K/6-K **24,564**, 13F **6,119** and insider clusters **102** - with the newest 8-K row a **6-K** from **Above Food Ingredients** filed **2026-12-11** at **17:47:12Z** and **23** event flags all zero, the newest Form 144 a director proposing **50,000** units at **USD 3,335,958.72**, a 13F line on **AAPL** moving **1,144,695,425** to **1,162,996,939** shares, and a cluster on **WINDWARD BIO GROUP AG** with **3** insiders and **USD 54,875,014**. `form4` on `AAPL` returned **HTTP 200** carrying `isError: true` and an **x402 v2** invoice for **0.02 USDC on eip155:8453**. The 6-K accession was cross-checked at sec.gov, **200**. **Corrected 2027-01-02:** StockDatum switched x402 off on 2026-12-31 and no longer accepts USDC; a re-read returned **com.stockdatum/sec-filings 1.0.4** with the six data tools free on an email-verified API key (30 req/min burst, commercial use allowed).

**[Listingrail Feeds MCP - A Property Diff, Already Computed](/hermes/mcp/servers/external/listingrail-feeds-mcp/)** is the data-feed pass. **7** tools, **4** keyless. Measured: `initialize` **200** in **889 ms** as **listingrail-feeds 1.0.0**; `list_feed_sources` returned **24** portals across **13** countries; `list_feed_samples` returned **12** samples of **25** rows over **23** columns; `get_change_feed_sample` returned a live **06:20 UTC** diff for two Manchester monitors - rightmove **500** seen, **43** new, **68** removed, **6** repriced, and zoopla **39** new, **10** removed, **1** repriced - with the same address cutting from **220,000** to **215,000** on both portals the same morning, and the first new rightmove listing answering **200** at **401,886 bytes** on the live site; `list_monitors` refused inside a **200** with `{"status": 401, "error": "Missing API key..."}` and `isError: true`. Three defects recorded, led by `removed_count` being computed against a **500** row cap with `search_complete: false`.

**[SaveYourClicks MCP - Google Ads, GA4 and Search Console, Free and Gated](/hermes/mcp/servers/external/saveyourclicks-google-mcp/)** is the marketing pass and the only arrival that touches the same three Google surfaces CorpusIQ connects. **4** endpoints, all OAuth. Measured: `initialize` **401** on every endpoint with `resource_metadata` naming its own well-known document, `tools/list` **401** on every endpoint, all four protected-resource documents **200**, and the authorization-server document **200** at the path-inserted form with `code_challenge_methods_supported: ["S256"]` and a `registration_endpoint` - dynamic client registration is real, not claimed. The host-root discovery paths answered **404**, which is correct for a four-connector issuer and wrong for a client that only probes the root. Tool counts are vendor-published: **62 + 46 + 45 + 47 = 200** across four filings, against the hub page's **155**, which is the same number once the two Search Console endpoints are deduped. The filing for the read-only GSC endpoint overlaps the full one by **43** tools. Three defects recorded, led by `scopes_supported` missing from every protected-resource document.

## Held, with the reason

- **`toxidreamsnederland/sqlpulse-mcp`**, one of the 765 new keys, answered **404** on its own directory page within the hour. A sitemap entry that returns 404 is a broken page rather than a hidden server, and it is the clearest single artefact of the re-import wave's quality.
- **Horizun Power BI** (`horizungroup/horizun-pbi-mcp`) claims to build, audit and repair Power BI Desktop models and PBIP projects on a Windows machine. It is a local stdio build with no hosted endpoint, so there was nothing to measure; held on the local-desktop shelf beside the HPE and iPhone lanes.
- **XSI Google Ads Transparency** (`xsi-hq/google-ads-transparency-mcp`) and the four **Apify** operator actors that touch Stripe, Shopify, Google Ads and KYB all resolve to Apify-hosted actors behind an Apify token. Held on the actor-fleet shelf with the rest of the 41.
- **Lead Scorer** (`lead-scorer-com-mcp-server`) publishes `https://mcp.lead-scorer.com/mcp` and claims **226** tools behind OAuth 2.1 with scope `leads:read` and an authorization server at `lead-scorer.com/api/auth`. `initialize` answered **401** with the protected-resource document **200**. Held on the account-bound CRM shelf: 226 tools with no keyless list is too much surface to describe from metadata.
- **GetLeads** (`app.getleads.io/api/mcp`, **401**, scopes `mcp:tools` and `offline_access`), **InStockFetch** (`instockfetch.com/api/mcp`, **401** with vendor error code **7003**), **Valuecase** (`mcp.valuecase.com`, **401** behind Cloudflare with scopes `templates:read/write` and `spaces:read/write`) and **Lead Scorer** form the day's OAuth-only quartet, each measured at the door and held there.
- The **five Microsoft Store app pages** and the **three npmjs package routes** among the new keys are storefront listings rather than hosted endpoints, and they are recorded as shape, not as products.

## What the pass measured about the two surfaces

The directory is not a monotone feed of new products. It alternates between long flat stretches where the key set does not move for ten passes and re-import waves where a thousand pages appear at once, and **the stamps cannot tell you which is happening**: this pass added 765 keys while stamping less than half its rows. The arrival signal that did work is the set diff, run against a canonical written at the top of the same window.

The other measurement is about the queue. Of **24** filings, **8** published an endpoint, **4** belong to one vendor filing the same product four ways, and **2** are documentation servers with no data behind them. The queue's useful yield this pass was two servers, both free at the door, both with a paid tier that names its price in the response rather than on a pricing page.
