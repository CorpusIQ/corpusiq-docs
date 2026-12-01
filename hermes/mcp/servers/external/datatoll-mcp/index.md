---
title: "DataToll MCP - Five Public Sources, One Keyless Preview"
description: "Six extraction tools over Google Ads, job boards, Shopify storefronts, transcripts and app reviews, with 25 free records per call and no key."
category: "Marketing / Competitive Intelligence"
stars: "n/a (open source, github.com/ByKite/datatoll-mcp; free preview tier and a metered x402 path)"
added: 2026-12-01
source: "A queue filing on mcp.so (#8555) on 2026-12-01; keyless initialize, tools/list and four tools/call requests on https://datatoll.app/mcp/free, each returning live records with charged:false, plus the vendor page's own free-tier sentence and five registry records under app.datatoll"
relevance: "★★★"
tags: [competitive-intelligence, google-ads-transparency, shopify, job-boards, ats, app-reviews, youtube-transcripts, x402, remote-mcp, keyless]
last_updated: "2026-12-01"
---

# DataToll MCP

**Most competitive research dies at the first wall: the data is public, but it lives in five different places and none of them answers in the same shape.** DataToll puts five of them behind one endpoint - Google Ads Transparency creatives, job postings from four applicant tracking systems, Shopify storefront products with prices and stock, YouTube transcripts, and app-store reviews - and validates every record against a schema before it returns it. The free preview needs no wallet, no key and no account.

```
Server type:   remote Streamable HTTP (plus npx datatoll-mcp for stdio)
Endpoints:     https://datatoll.app/mcp/free   (no wallet)
               https://datatoll.app/mcp        (x402-paid)
Auth:          none for the preview - 100 live calls per rolling 24h per IP
Server:        datatoll 0.3.0, protocol 2025-06-18
Tools:         6 - five extractors plus preview_datatoll_sample
Registry:      app.datatoll/commercial-intel (0.3.0 through 0.4.0),
               plus four single-source records under app.datatoll
Source:        github.com/ByKite/datatoll-mcp, npm datatoll-mcp 0.3.3
Vendor:        DataToll, datatoll.app
```

## What answered without an account

A keyless `initialize` on **https://datatoll.app/mcp/free** returned **200** on protocol **2025-06-18**, naming the server `datatoll` version **0.3.0**. A keyless `tools/list` returned **200** with all six tools and their full input schemas. Four `tools/call` requests were then made with no token and no account, and every one that reached a source returned live records.

The server states its own commercial terms in the handshake, which is the clearest version of them anywhere:

> No wallet? Call preview_datatoll_sample for up to 25 free, live SchemaGuard-validated items (5 for YouTube). 100 free calls/24h per IP. For up to 100 items per call (10 for YouTube), pass a Base USDC x402 authorization to an extract_* tool. Use Apify Store for bulk exports.

The vendor's own FAQ agrees on the allowance: reading and exporting samples is free, and **each IP can run 100 live searches per rolling 24 hours**.

## The six tools

| Tool | Required arguments | What it returns |
|---|---|---|
| `preview_datatoll_sample` | `source` one of `google_ads_intel`, `ats_jobs_radar`, `shopify_intel`, `youtube_transcript_intel`, `app_reviews_intel` | Up to 25 validated live items (5 for YouTube) at no cost; the schema validator runs on them |
| `extract_shopify_intel` | `domain` | Storefront products with variants, SKUs, price and compare-at price, discount percent, stock state |
| `extract_ats_jobs_radar` | `provider` (`ashby`, `greenhouse`, `lever`, `smartrecruiters`) and `company` | Live postings with department, location, workplace type, publish date and salary band where the board publishes one |
| `extract_google_ads_intel` | `domain` or `advertiser_id` | Active creatives with format, first and last shown date, preview URL and the Ads Transparency permalink |
| `extract_youtube_transcript_intel` | `video` (id or URL, up to 10) | Full transcript, timestamped segments, chapters, language list |
| `extract_app_reviews_intel` | `app` | Apple App Store and Google Play reviews, one-star bug filter, developer replies, release notes |

The extractors take an `x402` authorization for the larger payloads: **up to 100 items per call**, at **$0.005 to $0.008 USDC on Base per batch** according to the package's own environment-variable documentation. Nothing about the free preview is metered against a wallet.

## What the preview actually returned

Four sources were driven with no credential, and every response carried `"preview": true, "charged": false`.

**Shopify storefront, www.beardbrand.com.** 25 products, with `remaining_previews_24h` decrementing from 99. The first record is a bundle at **$119.85 against a compare-at $141.00, a 15.0 percent discount, `in_stock: false`**, one variant, no SKU, with the product URL and an `updated_at` of `2026-12-01T11:02:39-06:00`. That is the shape an operator needs to watch a competitor's pricing and sell-outs page by page.

**ATS job board, Ashby, company `linear`.** 25 postings with `department`, `is_remote`, `location`, `published_at`, `job_url` and `salary_summary`. The first row is a Senior/Staff Fullstack Engineer, Europe, remote, published `2021-04-27`, with `salary_summary: null` - which is the honest answer: Ashby publishes a band only when the employer fills it in.

**Google Ads Transparency, shopify.com.** 25 creatives. The advertiser resolves to **Shopify Inc., `AR01625195283841286145`**, and each row carries `creative_id`, format (TEXT or VIDEO), `days_active`, `first_shown_at` `2026-04-10T09:13:16+00:00`, `last_shown_at` `2026-12-01T16:41:55+00:00`, a `preview_url` on googlesyndication and the `transparency_url` permalink. `days_active: 236` on one creative and `47` on another is the cheapest competitive signal in the whole set: what is still running after eight months.

**YouTube transcript, `aircAruvnKk`.** One transcript item with `word_count: 3357`, `view_count: 25540789`, a chapter list and a language array of 30 codes - and `count: 1`, because the free tier caps YouTube at five items and one video is one item.

**One source failed and it is recorded rather than smoothed.** The app-reviews preview returned `isError: true` with `{"error": "upstream_upstream_error", "charged": false, "detail": "ConnectTimeout"}` on the first attempt. The call was free, as `charged: false` states, but the source timed out.

## The version drift worth knowing

The endpoint reports itself as **0.3.0**. The registry record named in the filing is **app.datatoll/commercial-intel 0.3.4**, and the registry now carries **0.4.0** as the latest in the same namespace, alongside four single-source records - `app-store-reviews`, `ats-job-boards`, `google-ads-transparency`, `shopify-storefront`, `youtube-transcripts` - each at **0.1.0**. The npm package is **datatoll-mcp 0.3.3**. Four surfaces, four numbers: treat the endpoint's own `serverInfo.version` as the version you are actually talking to, not the registry's.

## Where the data comes from, and what that bounds

Every source is a public surface that already exists: Google's Ads Transparency Center, the four ATS job boards, the public Shopify product JSON of a storefront, YouTube captions, and the two app-store review feeds. DataToll reads them and validates the result.

That bounds the answers in three ways. A storefront only shows what it publishes, so private or headless-commerce stores return nothing. Salary is a field the employer may leave empty, not a value the server estimates. And the app-review source depends on an upstream that timed out once this pass, so a client should surface `isError` rather than silently treating an empty list as "no reviews".

## Setup

Claude Code and other remote clients:

```bash
claude mcp add --transport http datatoll https://datatoll.app/mcp/free
```

Stdio clients:

```bash
npx -y datatoll-mcp
```

Any client that speaks Streamable HTTP takes the URL directly. `https://datatoll.app/mcp` is the wallet-path endpoint; `https://datatoll.app/mcp/free` is the one that answers without one.

## Frequently asked questions

### Does DataToll need an API key?

No for the preview. `initialize`, `tools/list` and the five `preview_datatoll_sample` sources all answered with no credential, and each response reported `charged: false`. The allowance is **100 live calls per rolling 24 hours per IP**, and 25 items per call (5 for YouTube). The extractor tools take an x402 USDC payment on Base for payloads up to 100 items.

### Is it a scraper I have to run?

Not necessarily. The hosted endpoint does the extraction, and the same code ships as `datatoll-mcp` on npm if you would rather run it locally for stdio clients.

### Can it tell me what a competitor is advertising right now?

Yes, from Google Ads Transparency: format, first and last shown dates, the creative preview and the permalink. It does not cover Meta, LinkedIn or TikTok ad libraries.

### What does the paid path cost?

The package's own environment-variable documentation states **$0.005 to $0.008 USDC on Base per batch of up to 100 items**. The paid `extract_*` call was not driven this pass - it did not return within the probe window without a wallet - so the price is quoted from the vendor's documentation rather than measured.

## See also

- [Ad Library Intelligence MCP](/hermes/mcp/servers/external/ad-library-intelligence-mcp/) - the ad-only sibling: Meta, Google and LinkedIn libraries plus ads.txt, keyed and priced per month. DataToll's difference is the other four sources and a keyless preview.
- [IsItHiring MCP](/hermes/mcp/servers/external/isithiring-mcp/) - careers-page hiring signals. DataToll reads the ATS boards themselves, with departments and salary bands.
