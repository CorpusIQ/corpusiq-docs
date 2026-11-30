---
title: "MCP Server Discovery - November 30, 2026 (Midday Supplement)"
description: "One-hour supplement: the canonical surface flat at 25,595 keys, four queue filings, one feed arrival and one guide."
category: "Research"
added: 2026-11-30
source: "mcpservers.org sitemaps (thirteen numbered server maps, priority-servers and remote-mcp-servers), the mcp.so feed and the chatmcp/mcpso issue queue, all read 2026-11-30 between 18:00Z and 18:06Z; every candidate classified against the catalog the same hour"
tags: [mcp, discovery, sweep, midday]
last_updated: "2026-11-30"
---

# MCP Server Discovery - November 30, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the midday pass closed. The canonical surface did not move a single key, the feed carried one card the midday read had not seen, and the queue carried four filings. One server was catalogued, with the boundary of what could be driven stated in the guide rather than papered over.**

```
Window:        10:00 MST (17:00Z) to 11:00 MST (18:00Z), one hour
Canonical:     13 numbered maps, 39,761 raw <loc>, unchanged
Union:         25,594 keys plus 1 remote key = 25,595, identical to midday
Delta:         0 additions, 0 removals
Lastmod:       0 rows at or after the 15:10Z cutoff
Feed:          29 cards, 1 above the midday set
Queue:         #8460 to #8463, 4 filings
Shipped:       1 server with a guide
```

## The canonical surface is flat, and that is the finding

The thirteen numbered maps returned **39,761** raw `<loc>` entries, the same total as the midday capture an hour earlier, and every per-map distinct count held to the digit: **1,987 / 1,990 / 1,994 / 1,999 / 1,996, then 2,000 on the seven largest maps**, with `servers/13` still at **1,793 raw and 1,594 distinct**. `priority-servers` returned **265 raw and 34 distinct**, `remote-mcp-servers` **15 raw and 1 distinct**.

The keyed union came back at **25,594 on the thirteen maps plus priority, 25,595 including the remote map**, which is exactly the midday figure. Zero additions, zero removals, and **zero `lastmod` rows at or after the 15:10Z cutoff**. The newest stamp on the whole surface is still **2026-11-30T15:07:53.293Z** on `foliyo-io-integrations`, the restamp the midday pass already recorded as a restamp. An hour with no arrival is a normal result and not a failed read: the feed and the queue moved, the sitemaps did not.

## The feed: one card above the midday set

`mcp.so/feed` answered **200** at **157,796 bytes**. The feed parser returned **29 cards**, the standard page, and the newest card is one the midday read did not have:

| Card | Stamp (UTC) | Disposition |
|---|---|---|
| `asoclimb` | 17:11Z | **Catalogued** (see below) |

Everything else on the page was already dispositioned at the midday tick, including `gopromocionales` (14:59Z, catalogued midday), `ruyuejian-jobs-mcp` (12:59Z, held on the job-search shelf) and `altitude-mcp` (12:22Z, held on account-level financial data behind OAuth).

## The queue: four filings, one already held, one already catalogued

Eight filings closed the midday window at 16:59Z; the four that followed are the whole delta.

| Filing | Stamp (UTC) | Disposition |
|---|---|---|
| #8460 ReelsFarm (`io.github.mateohysa/reelsfarm`) | 17:10Z | Already catalogued. `reelsfarm-mcp` carries a guide and a catalog entry from an earlier pass |
| #8461 IPWho (`io.github.lavrox/ipwho-mcp`) | 17:31Z | Held: keyed utility class. The hosted endpoint answered **401** with `IPWho API key required`, and the package ships stdio with the same key |
| #8462 Hypersender (`com.hypersender/hypersender`) | 17:52Z | Held at the midday pass, unchanged. OAuth plus a Hypersender account before a single call |
| #8463 nordo (`com.usenordo/nordo`) | 17:56Z | Held: single-shop platform. Driven keylessly, see below |

A filing that arrives a second time is not a new submission, and a keyed geolocation lookup is a data source rather than a business system. Both are recorded here so the next pass does not read them as fresh.

### nordo, driven but thin

The endpoint at **https://usenordo.com/mcp** answers keylessly as `nordo 1.0.1` and lists **8 tools**: `ask_for_offers`, `search_offers`, `list_shops`, `get_shop`, `get_offer`, `get_free_times`, `prepare_order` and `get_order_status`. That is a real agentic-commerce surface: search products, items for pickup and appointments, read live prices and stock, hold an appointment time for 15 minutes, and prepare an order that returns a payment link.

The catalogue behind it is one shop. `list_shops` returned exactly **one** entry, **Electromec**, a Romanian industrial-container supplier with **four offers**, categories for 20-24 mc Euro containers and reinforced Abroll containers, currency **RON**, shipping to the EU. Two searches, `coffee` and `container`, returned **0 results** each with a clear instruction to try fewer or more general words. The tool mechanics work and the inventory does not yet exist behind them, so the card stays held with the reason named rather than catalogued as if the platform were populated.

## Shipped: ASOClimb MCP - App Store Keyword Ranks in the Chat

A remote server at **https://asoclimb.com/mcp** that lists **52 tools** keylessly over both app stores, then closes the execution path: a `tools/call` without a token returns **HTTP 403**, twice, with and without a browser user agent. The guide therefore records the surface and the vendor's published behaviour, and says so in the first paragraph.

What could be verified without an account: `initialize` **200** on protocol **2025-03-26** naming the server `asoclimb`; `tools/list` **200** with all 52 tools and their schemas, several of them stating their own cost in the description; the protected-resource metadata at `/.well-known/oauth-protected-resource` naming **exactly two scopes**, `workspace:read` and `workspace:write`; the official registry record `com.asoclimb/aso` with versions **1.0.0, 1.0.1 and 1.0.2**; and the vendor's plan table, which is the number an operator actually needs: **500 API and MCP requests a month on Free, 50,000 on Pro at $10 a month or $100 a year**, with each tool call counted as one request and protocol traffic free.

The tool grouping reconciles by arithmetic: **32 read-only + 14 that change the workspace or spend allowance + 6 Wow Keywords = 52**. Three clients are named as unavailable today rather than merged into the setup list: ChatGPT, Cursor and Codex, with the vendor's reason for Cursor recorded (its OAuth callback is not supported yet).

## Held, with the gate named

- **nordo** - single-shop platform, four offers, keyless mechanics proven, inventory not yet there
- **IPWho** - keyed IP geolocation, hosted endpoint 401, utility class
- **Hypersender** - OAuth plus account, the standing WhatsApp and SMS hold from the midday pass
- **ReelsFarm re-filing** - already catalogued, no action

## The arithmetic, in one place

- Raw entries on the thirteen numbered maps: **39,761**, identical to midday
- Per-map distinct: unchanged on every map, `servers/13` at **1,793 raw, 1,594 distinct**
- Union: **25,595** against 25,595, **0 additions, 0 removals**
- Lastmod: **0** rows at or after **15:10Z**, newest overall **2026-11-30T15:07:53.293Z**
- Feed: **29** cards, **1** above the midday set
- Queue: **4** filings, **1** catalogued, **3** held with a named gate, **1** already catalogued
