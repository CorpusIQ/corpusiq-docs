---
title: "Rolling Style MCP - Second-Hand Fashion Price Data"
description: "Keyless MCP over live second-hand clothing listings in Israel, with per-item detail and a typical asking price guide built from 714 real listings."
category: "Commerce & E-Commerce"
stars: "n/a (hosted vendor endpoint, no key needed)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9175 (December 8, 2026 night sweep); POST initialize, tools/list and six tools/call requests on https://rollingstyle.org/mcp read 2026-12-08 at 10:06Z; registry record org.rollingstyle/listings; vendor page https://rollingstyle.org"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, resale, second-hand, fashion, marketplace, pricing, israel, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# Rolling Style

**What a used item actually clears at, instead of what someone hopes it will.** Three keyless tools over a live Israeli resale app: search the listings, read one in full, and get the typical asking price for a category, each with the number of listings the figure was computed from.

```text
Server type:   Remote, Streamable HTTP (stateless, no session id issued)
Endpoint:      https://rollingstyle.org/mcp
Auth:          none
Tools:         3 (search_listings, get_listing, price_guide), read-only
Protocol:      2025-06-18, capabilities: tools
Registry:      org.rollingstyle/listings
Publisher:     Rolling Style (rollingstyle.org), a free Israeli resale app
Language:      Hebrew titles and categories; prices, sizes and conditions in Latin script
```

## The handshake, measured

`initialize` with no credential answered **200** as `rollingstyle` version **1.0.0** on protocol **2025-06-18**, no session id, `tools` as the only capability, and a 512 pixel icon served from the vendor domain. `tools/list` answered **200** with exactly **three** tools.

| Tool | Arguments | What it returns |
|---|---|---|
| `search_listings` | `query`, `category`, `size`, `max_price`, `city`, `max_results` (all optional) | live listings with price in shekels, brand, size, condition, city and a listing link |
| `get_listing` | `listing` (the numeric id from the link) | title, price, availability, brand, size, condition, city, seller description and the link |
| `price_guide` | `category` | median and common range for the category, with the listing count behind it |

## Six calls, and the number each one carries

**A category price guide with its sample size attached.** `price_guide` on `jeans` returned "typical ₪60, common ₪50 to ₪100 (31 listings)" and, in the same line, "Based on 714 real listings". The second number is the one that makes the first usable: a median over 31 current listings, drawn from a 714 listing corpus, is stated as both.

**Live jeans, four rows.** `search_listings` with `category: jeans` returned a bundle of Castro, Tamnun, Renoir and Golbari jeans at **₪100** (sizes 38 and 40, new with tags, Bat Yam), short jeans at **₪50** (like new, Beer Sheva), Urbanica shorts at **₪30** (size S to 36, good, Bat Yam) and a long and short pair at **₪60** (size 32/34, like new, Haifa).

**The unfiltered feed, four different items.** With no arguments the tool returned a Zara coat at **₪350** (size L, new with tags, Tel Aviv), a cardigan at **₪120** (size M, Petah Tikva), a coat at **₪350** (size M, Petah Tikva) and a lace dress at **₪90** (size M, Petah Tikva).

**One listing in full.** `get_listing` on **832** returned the title, "₪100 (available)", size 38/40, condition new with tags, city Bat Yam, the seller's own description and the listing URL, plus the instruction to open the page and use its WhatsApp button.

**An honest empty.** `search_listings` on `levis jeans` returned "No active listings matched" and offered the browse route for the category instead of improvising a match.

## Why this matters for operators

Resale pricing is where a marketplace claim usually goes unverified: a tool that answers with a range and a sample size lets a person see how thin the evidence is.

- **Every figure arrives with its count.** A median without a listing count is an anecdote, and this surface prints both.
- **Search, detail and aggregate use the same ids.** A price you quote can be traced to a listing that can still be opened and messaged.
- **It declares what it does not do.** The search response states that the app takes no commission and handles no payment, shipping or buyer protection, which is exactly the part an operator needs before treating a price as a transaction.

## Limits recorded

- **Israel only, Hebrew first.** Titles, categories and descriptions are Hebrew; prices are in shekels and sizes and conditions are Latin. A non Hebrew client gets useful numbers and unreadable titles unless it translates.
- **Private sellers, no protection.** The platform takes no commission and does not handle payment, shipping or buyer protection, so a listing price is an asking price between two people, not a completed sale.
- **Search is not a marketplace index.** A specific brand query returned zero live matches while the category browse returned thirty one items worth of history, so absence in a search is not absence in the market.
- **Read only**, no account, no key, nothing written. Three tools is the whole surface.
- The guide figures move as listings turn over; the numbers above are the readings at **2026-12-08 10:06Z**.

## FAQ

### Does Rolling Style MCP need an account or an API key?

No. `initialize`, `tools/list` and all three tools answered without a credential, and the six calls in this guide were driven keylessly on 2026-12-08.

### How reliable is the price guide?

It states both numbers that matter: the median and common range for a category and the listing count behind them. On `jeans` that was **₪60** typical, **₪50 to ₪100** common, over **31** current listings drawn from **714** real listings. Treat the range, not the median, as the answer.

### Can it be used outside Israel?

Not usefully. The inventory is an Israeli app with Hebrew listings, shekel prices and Israeli cities, so it answers a local resale question rather than a global one.

### Why did a brand search return nothing?

Because no listing currently matches that exact query. The tool says so and offers the category browse route instead, which is the honest behaviour: the market has depth in the category, not in every brand phrase.
