---
title: "AppSpy MCP - App Store Reviews for Agents"
description: "Read the newest App Store reviews for any iPhone, iPad or Mac app: lifetime rating, the recent star mix by version and the review text."
category: "Research"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9223 (December 8, 2026 midday sweep); POST initialize, tools/list and two tools/call requests on https://appspy.nubri.co/mcp read 2026-12-08 at 17:34Z; registry record co.nubri.appspy/app-store-reviews; vendor page https://appspy.nubri.co/mcp-server/"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, app-store, reviews, product-research, sentiment, ios, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# AppSpy

**The gap between a store rating and what users are saying this week, in one call.** A single keyless tool reads Apple's public review feed for any iPhone, iPad or Mac app and returns the lifetime rating, the star mix of the newest hundred reviews with its per-version breakdown, and the review text itself, optionally filtered to one star level.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://appspy.nubri.co/mcp
Auth:          none (no account, read-only)
Tools:         1 (app_store_reviews)
Protocol:      2025-06-18, capabilities: tools
Registry:      co.nubri.appspy/app-store-reviews
Source:        Apple's public App Store review feed
```

## The handshake, measured

`initialize` with no credential answered **200** as `appspy` version **1.0.0** on protocol **2025-06-18**, title **AppSpy**, with `tools` as the only capability. The `instructions` string tells a client exactly how to route the question: call `app_store_reviews` with an App Store link, a numeric id or a name plus an optional two-letter country, and optionally restrict to 1★, 2★ and so on.

| Tool | Arguments | What it returns |
|---|---|---|
| `app_store_reviews` | `app` (required: link, numeric id or name), `country` (default the link's country, else `us`), `stars` (1 to 5), `limit` (1 to 50, default 20) | app identity and version, lifetime rating with its count, newest-100 star mix, per-version averages, the reviews |

## Two calls, and why the second one is the interesting one

**A consumer app whose lifetime score hides its current one.** `app_store_reviews` on Duolingo (`id570060128`) returned version **7.151.0**, a lifetime rating of **4.72 from 5,674,227 ratings**, and then the number that matters: the **newest 100** reviews average **3.79**, split **52** five-star, **18** four-star, **5** three-star, **7** two-star and **18** one-star, all on version 7.150.1 at an average of **3.8**. Twenty reviews came back with titles, star levels, versions and dates (2026-12-07), including a one-star complaint about ads between lessons and a four-star asking for timezone-aware notifications.

**A business app where the two numbers disagree by more.** QuickBooks (`id584606479`, version **26.11.2**) carries a lifetime **4.74 from 282,828 ratings** while the newest hundred average **2.91**: **36** five-star and **39** one-star, with the per-version averages sliding from **2.9** (26.11.1) and **3.0** (26.11.0) to **2.7** (26.10.4) and **2.3** (26.11.2). The five one-star reviews returned by the star filter were specific and dated 2026-12-03 and 2026-12-04: a payment that took funds instead of depositing them, failed card payments, an app that would not open, invoices reported lost with no support record, and a price-increase complaint.

That is the whole product argument in two calls: a 4.74 lifetime rating and a 2.91 recent average describe the same app, and only one of them describes what a user got this week.

## Why this matters for operators

A store rating is a marketing number until someone reads the reviews behind it. This tool makes that reading a single call with the arithmetic already done.

- **Lifetime and recent are reported separately.** The newest-100 block is the current signal, and the per-version averages show whether a release made it worse.
- **Star filters go straight at the complaint.** `stars: 1` returns the one-star reviews with their version numbers, which is where a defect trend shows up first.
- **Names, ids and links all resolve.** A competitor can be checked by name; a specific app by id; a store link by URL.
- **Nothing to authenticate.** The same review text a shopper can read, returned in a shape an agent can reason over.

## Limits recorded

- **One tool, and no writes.** No reply, no report, no aggregate beyond the newest hundred reviews.
- **Newest hundred only, for the star mix.** The lifetime rating carries the full count, but the mix and the per-version averages are computed over the most recent hundred, so a small app and a huge app are not comparable on those rows.
- **Recent reviews skew hard in both directions.** Duolingo's newest hundred averaged 3.79 against a 4.72 lifetime score and QuickBooks' 2.91 against 4.74, which is a property of the feed rather than a verdict on either app.
- **Reviews are per country store.** The default is the link's country or `us`, so a market question needs the right two-letter code.
- **No sentiment scoring, no topic clustering, no summary** beyond the star mix and per-version averages. Classification is left to the client.

## FAQ

### Does AppSpy MCP need a key or an account?

No. `initialize`, `tools/list` and both calls in this guide answered without a credential on 2026-12-08.

### Can it read reviews for an Android app?

No. The source is Apple's public App Store review feed, so the tool covers iPhone, iPad and Mac apps.

### How do I see only the bad reviews?

Pass `stars: 1` for one-star, `stars: 2` for two-star, and so on. The QuickBooks call in this guide used `stars: 1` with `limit: 5` and returned five specific complaints with versions and dates.

### Why is the recent average so different from the rating?

Because they cover different populations: the lifetime rating is every rating on the store, while the mix and the per-version averages are the newest hundred reviews. On QuickBooks that was **4.74** lifetime against **2.91** recent, which is a signal about the current release rather than a contradiction.

## See Also

- [PeerSpot MCP - B2B Software Reviews for Agents](/hermes/mcp/servers/external/peerspot-mcp/) - the same review evidence for B2B software, with category boards and full review objects
- [firmy.ai MCP - Polish Company Registers for Agents](/hermes/mcp/servers/external/firmy-ai-mcp/) - counterparty checks rather than product checks
