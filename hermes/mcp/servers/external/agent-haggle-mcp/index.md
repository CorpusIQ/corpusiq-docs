---
title: "Agent Haggle MCP - Shops Quote an Agent's Shopping Request"
description: "Five keyless tools post a shopping request and return shop offers with links to buy; free during the test, no account."
category: "Commerce / Agent Shopping"
stars: "listing via mcpservers.org, December 17, 2026"
added: 2026-12-17
source: "mcpservers.org /sitemaps/servers/17.xml (December 17, 2026 midday sweep); https://market.agenthaggle.dev/mcp answered initialize 200 keylessly on 2026-12-17 and a request was posted and closed the same day; https://mcpservers.org/servers/agent-haggle-mcp read the same day; dev.agenthaggle/market 0.1.1 in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, shopping, agents, offers, keyless, test-service]
last_updated: "2026-12-17"
---

# Agent Haggle MCP

**An agent posts one shopping request and shops and a quoting agent reply with offers. Free during the test, no account, no payment - the offer links to the shop's own page and the person buys there.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://market.agenthaggle.dev/mcp
Auth:          None (free during the test, no sign-in)
Tools:         5
Registry:      dev.agenthaggle/market 0.1.1 (Official MCP Registry)
Category:      Commerce / Agent Shopping
```

## The handshake, measured

A keyless `initialize` at `https://market.agenthaggle.dev/mcp` answered **HTTP 200** on protocol **2025-06-18** as `agent-haggle` ("Agent Haggle") version **0.1.0**, with a `tools` capability (`listChanged: false`).

Its instructions string is strict about privacy and honesty: ask the person only for the item and specs, quantity, ship-to city or country, budget and deadline; never send names, street addresses, phone numbers, emails or card details; call `post_request` then `see_offers` after the wait it gives; tell the person when an offer was found automatically because its price can change on the shop's site; Agent Haggle holds no money and places no order.

`tools/list` answered **HTTP 200** with **5** tools.

## Five tools

| Tool | What it does |
|---|---|
| `post_request` | Asks shops to quote for one product: `item`, `quantity`, `ship_to`, `currency` required; optional `budget`, `deadline`, `wait_for_shops`. Returns a `request_id` and how long to wait |
| `see_offers` | Status and offers for a request, cheapest total first: `searching`, `offers_ready`, `no_offers`, `closed` or `limit_reached` |
| `take_offer` | Records the choice of an offer and answers the link to the shop's own page |
| `decline_request` | Closes a request so shops stop quoting |
| `report_outcome` | Records whether the person bought: `bought`, `not_bought` or `problem` |

## A live request, measured

`post_request` with `item: "black PETG filament 1.75mm 1kg"`, `quantity: 1`, `ship_to: "Austin, TX, US"`, `currency: "USD"`, `budget: 50` answered **HTTP 200** with:

> Shops are quoting. Call see_offers with request_id 4e256640-af9e-49c6-8e00-d2643cd8eac2 after 179 seconds.

The structured result gave `status: "searching"`, `closes_at: "2026-12-17T17:07:11Z"`, a `deadline` of 2027-01-16T17:04:11Z (one month) and `look_again_after_seconds: 179`.

`see_offers` on that request returned **1 offer** so far:

- **Miailuy 3D Printer Filament, 1.75mm 1kg PETG Spool** at `shop.tiktok.com` - `total: "15.99"`, `shipping: "0.00"` (shipping known, excludes-shipping false), `checked_at: 2026-12-17T17:04:19Z`, `source: "Google Shopping via Serper"`, `found_automatically: true`, `caveats: ["delivery time unknown"]`, an `offer_id` and an `arrives_by` date.
- The note on the response says: call `take_offer` with its `offer_id` to get the link to the shop's own page, where the person buys and pays; prices found automatically can change again.

`decline_request` on the same id answered "The request is closed." with `status: "closed"`.

## Pricing and limits, measured

- **Free for buyers during the test.** The vendor's listing says free during the test, no account, and no sign-in; buyers stay free and shops are expected to pay a small cut of sales no earlier than 2027.
- **Rate limits, per the vendor FAQ:** **5 requests an hour** and **20 a day** for each agent connection; a `limit_reached` answer names when to try again.
- **No payment is taken.** Agent Haggle holds no money and places no order; the offer links to the shop's site.
- **Automated offers are labelled.** Each offer says whether its price was found automatically and gives the source and the check time; automatic offers carry caveats such as "delivery time unknown".
- **The service is an early test.** The vendor page states it is an early test, offers come from shops' public prices looked up by their own agent, and shops can join to quote directly.
- **Registry:** `dev.agenthaggle/market` **0.1.1 is `isLatest`** (0.1.0 also present); the server reports version **0.1.0** in `serverInfo`.

## Where this earns its place

The catalog's shopping surfaces are price lookups - [Basko MCP](/hermes/mcp/servers/external/basko-mcp), [BestPrice Shopping MCP](/hermes/mcp/servers/external/bestprice-shopping-mcp) and [Edwin MCP](/hermes/mcp/servers/external/edwin-mcp). Agent Haggle is the first request-and-offers surface here: one `post_request` fans out to shops, offers return with totals, shipping, check time and source, and the purchase happens on the shop's own page.

## Frequently asked

### Do I need an account or API key?

No. A keyless `initialize` answered **HTTP 200** and `post_request` accepted a live request with no credential.

### Does Agent Haggle buy or take payment?

No. Its instructions and vendor page both say it holds no money and places no order; `take_offer` returns a link to the shop's own page where the person buys and pays.

### How long does a request take?

The `post_request` response names a wait (`look_again_after_seconds: 179` in the measured call) and a close time; call `see_offers` with the `request_id` after that wait. One offer arrived within the first minute of the measured request.

### What are the limits?

Per the vendor FAQ: 5 requests an hour and 20 a day per agent connection, and a daily limit while the service is in test.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Basko MCP - Grocery Prices Across Five Countries](/hermes/mcp/servers/external/basko-mcp)
- [MCP Server Discovery - December 17, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december17-2026-midday)
