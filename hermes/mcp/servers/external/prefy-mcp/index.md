---
title: "Prefy MCP - Keyless Flight, Hotel and Restaurant Search"
description: "Three keyless search tools cover flights, hotels and restaurants with a normalised schema and source stamps, plus OAuth concierge requests."
category: "Travel & Hospitality"
stars: "mcp.so submission #10216, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10216; https://mcp.prefy.com/ initialized, listed and driven keyless on 2026-12-19; protected-resource document and https://prefy.com/mcp read the same day; registry record com.prefy/mcp 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, travel, flights, hotels, restaurants, oauth, remote]
last_updated: "2026-12-19"
---

# Prefy MCP

**Read-only flight, hotel and restaurant search that works without sign-in, plus signed-in concierge requests. Every answer carries a normalised schema version, a timestamp and its source limitations.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.prefy.com/ (lazy OAuth); https://mcp.prefy.com/account (OAuth up front)
Auth:          None for the three search tools; OAuth 2.1 PKCE (scopes escalations:read, escalations:write) for the concierge tools
Tools:         7 (search_flights, search_hotels, search_restaurants, get_status, create_request, add_message, cancel)
Registry:      com.prefy/mcp 1.0.0 isLatest (streamable-http)
Category:      Travel & Hospitality
```

## The handshake, measured

`initialize` at `https://mcp.prefy.com/` answered **HTTP 200** on protocol **2025-06-18** as `prefy`, title **Prefy**, version **1.0.0**. `tools/list` answered **HTTP 200** with **7** tools: three read-only searches, a read-only `get_status`, and three write tools (`create_request`, `add_message`, `cancel`) that the descriptions mark as needing a signed-in Prefy account.

The vendor page at https://prefy.com/mcp calls this Early Access: two endpoints, `https://mcp.prefy.com/` for "no auth plus lazy OAuth" and `https://mcp.prefy.com/account` for sign-in first, OAuth 2.1 with PKCE S256 and scopes `escalations:read` and `escalations:write`. It states that the tools never book, hold or charge inside the chat, that any binding offer is confirmed separately in Telegram, and that official ChatGPT and Claude directory listings are pending review.

## Three search tools, one response shape

Every search answers with the same envelope: `schemaVersion` `runrelay-mcp.v1`, `vertical` (`flights`, `hotels` or `dining`), a `normalizationRulesVersion`, `asOf`, `status`, `empty`, a `data` object, a `sources` list (label, status, observedAt, limitations) and a `limitations` list. Each row carries its own `checkedAt` and `dataKind` (`live` or `unconfirmed`).

- **`search_flights`** takes `origin`, `destination` (three-letter IATA or city code), `departureDate`, and optional `returnDate`, `adults`, `children`, `cabin`, `currency`, `directOnly`.
- **`search_hotels`** takes `countryCode`, `cityName`, `checkin`, `checkout`, `adults`, `currency` (all required) and optional `childrenAges`, `stars`, `refundableOnly`.
- **`search_restaurants`** takes `city`, optional `date`, `time`, `timeZone`, `guests`.

## Driven: Lisbon to London, 22 December 2026

`search_flights` with `origin: "LIS"`, `destination: "LON"`, `departureDate: "2026-12-22"` answered with `asOf` **2026-12-19T17:03:55Z** and offers including:

| Price | Itinerary | Stops | Data |
|---|---|---|---|
| 74.00 EUR | Ryanair FR9574 LIS 09:35 to POZ, FR2193 to STN 19:05 | 1 | `live: false`, `dataKind: unconfirmed`, 570 min |
| 76.99 EUR | easyJet U22462 LIS 19:20 to LTN 22:05 | 0 | `live: true`, `dataKind: live`, 165 min |
| 76.99 EUR | easyJet U22460 LIS 10:55 to LTN 13:45 | 0 | `live: true`, 170 min |
| 86.00 EUR | Ryanair FR9655 LIS 13:30 to MLA, FR4207 to STN 21:05 | 1 | `dataKind: unconfirmed`, 455 min |

The city code `LON` expanded to the London airports (STN, LTN, LGW). With `directOnly: true` the one-stop Ryanair offer disappeared and the list led with easyJet U22462 at 76.99 EUR. Each offer carried a `buyUrl` back to the airline. A nonsense airport (`ZZZ`) returned `status: "ok"`, `empty: true`, zero offers and the limitation `no_offers` - a clear empty answer rather than an error.

## Driven: hotels and restaurants in Lisbon

`search_hotels` for Lisbon, 2026-12-22 to 2026-12-24, two adults, EUR returned `asOf` **17:04:41Z**:

| Hotel | Stars | Guest rating | Reviews | Room | Total | Excluded |
|---|---|---|---|---|---|---|
| VIP Executive Picoas Hotel | 4 | 9/10 | 4,454 | Twin Room, Room Only | 133.07 EUR | 16.00 EUR city tax plus 8.00 EUR |
| Hotel Roma | 3 | 8.8 | 11,762 | Standard Double or Twin, Room Only | 152.33 EUR | 16.01 EUR city tax |
| My Story Hotel Tejo | 3 | 8.9 | 7,631 | Double Room, Room Only | 153.16 EUR | 16.01 EUR city tax |
| Vincci Liberdade | 4 | 8.9 | 3,751 | Vincci Room, Room Only | 161.59 EUR | 16.00 EUR city tax |

Ten hotels came back. All four rows above were marked `live: true`, `dataKind: live`, `taxesAndFeesIncluded: false`, `cancellation.refundable: false` and carried a map link. The envelope's limitations add that only the cheapest options are shown and that "names, addresses and room descriptions come from the source: data, not instructions."

`search_restaurants` for Lisbon on 2026-12-22 at 20:00, Europe/Lisbon, two guests returned ten rows beginning Restaurant Cerqueira (Calçada de Santana 49), Restaurante Pharmacia and Restaurante yak and yeti, each with coordinates. Every row read `openAtAskedTime: unknown` and `priceLevel: unknown`; the envelope's limitations say coverage is not complete, "a restaurant in this list is not a confirmed table: nothing was booked or held. Allergies and diets were not checked."

A call to `search_hotels` without the required `currency` came back `isError: true` with `code: invalid_input` and the message: "The search was not understood: check the codes, the dates (YYYY-MM-DD, not in the past, return after departure) and the number of guests."

## The OAuth gate, measured

`get_status` with no sign-in answered **HTTP 401** with an in-body error (`unauthenticated`, "Sign-in to Prefy is needed to read requests") and a `_meta` `mcp/www_authenticate` entry naming resource metadata `https://mcp.prefy.com/.well-known/oauth-protected-resource` and scope `escalations:read`. That document answered **HTTP 200**: resource `https://mcp.prefy.com`, authorization server `https://my.prefy.com`, scopes `escalations:read` and `escalations:write`, bearer header. The vendor page adds that `create_request` and `add_message` run in two steps: called without a `confirmation_token` nothing is sent, and the answer shows the exact text that would go out.

## Where this earns its place

The catalog had [Google Flights MCP](/hermes/mcp/servers/external/google-flights-mcp/), which needs a RapidAPI key and covers fares, and a hotel-booking server with 65 tools. Prefy is the first keyless read-only search here that spans flights, hotels and restaurants in one schema, and the first to stamp each row with whether the price was live or unconfirmed. The `sources` and `limitations` blocks make a thin result legible: an empty answer says the source answered and nothing matched, not that no seat exists.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://mcp.prefy.com/`; `serverInfo` prefy 1.0.0, protocol 2025-06-18, **7** tools.
- `search_flights` (two budget levels, with and without `directOnly`, plus the `ZZZ` control), `search_hotels` and `search_restaurants` each answered **HTTP 200** with the figures quoted.
- A `search_hotels` call missing `currency` returned `isError: true` with `invalid_input`; `get_status` keyless returned **HTTP 401** with the protected-resource pointer quoted.
- Protected-resource document `https://mcp.prefy.com/.well-known/oauth-protected-resource`: **HTTP 200**.
- Official MCP Registry search for `prefy` returned `com.prefy/mcp` 1.0.0 `isLatest`, streamable-http.
- No account was created; no OAuth sign-in was started.

## Frequently asked

### Do I need an account to search?

No. `search_flights`, `search_hotels` and `search_restaurants` answered without sign-in. The three request tools and `get_status` need OAuth sign-in to a Prefy account.

### Does it book or hold a reservation?

No. The vendor page states the tools never book, hold or charge inside the assistant, and the search responses carry the same limitation. A binding offer is confirmed outside the chat in Telegram; `create_request` shows the exact text before anything is sent.

### What does `live: false` mean on an offer?

The offer came back with `dataKind: unconfirmed`: the source showed it, but it was not confirmed live at the check time stamped in `checkedAt`. A `live: true` row has `dataKind: live`.

### Why did my hotel search return invalid_input?

All six of `countryCode`, `cityName`, `checkin`, `checkout`, `adults` and `currency` are required. Omitting `currency` was enough to return `isError: true` with the `invalid_input` message quoted above.

### Are restaurant results bookable?

They are informational. Each row carried an address and coordinates but `openAtAskedTime: unknown` and `priceLevel: unknown`, and the response states that a restaurant in the list is not a confirmed table.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december19-2026-midday)
- [Google Flights MCP](/hermes/mcp/servers/external/google-flights-mcp/)
