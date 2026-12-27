---
title: "Tournanaut MCP - Free Tournament Bracket Generator"
description: "Keyless MCP that builds a live shareable single elimination, double elimination or round robin bracket from a list of up to 32 names."
category: "Sports & Recreation"
stars: "n/a (hosted service, closed source; registry com.tournanaut/tournament-brackets 1.1.0)"
added: 2026-12-26
source: "mcp.so submission queue issue #10797 (Tournanaut, com.tournanaut/tournament-brackets); keyless POST initialize, tools/list and one tools/call on https://tournanaut.com/api/mcp read 2026-12-27 between 04:04Z and 04:12Z; the returned share URL https://tournanaut.com/public/79ca8fe86134/bracket fetched the same minute at 200 and 19,744 bytes; vendor docs page https://tournanaut.com/docs/mcp answered 200 at 52,893 bytes; official registry com.tournanaut/tournament-brackets 1.1.0 published 2026-12-25T23:21:04Z"
relevance: "★★☆☆☆"
tags: [mcp, discovery, sweep, evening, sports, tournament, bracket, generator, keyless]
last_updated: "2026-12-26"
---

# Tournanaut MCP

**Office leagues and pickup games end with the same question: who plays whom. Tournanaut MCP takes a list of names and a format and returns a live, shareable bracket page, keylessly, in one call.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://tournanaut.com/api/mcp
serverInfo:    tournanaut 1.1.0, protocol 2025-06-18
Auth:          None for create_free_bracket; sign-up by email code for an account
Tools:         3
Registry:      com.tournanaut/tournament-brackets 1.1.0 (published 2026-12-25T23:21:04Z)
Docs:          https://tournanaut.com/docs/mcp (200 at 52,893 bytes)
Listed via:    mcp.so submission queue issue #10797
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as `tournanaut` version **1.1.0**, with no instructions string. A keyless `POST tools/list` answered **200** with **3** tools: `create_free_bracket`, `sign_up` and `confirm_signup`. The official registry record `com.tournanaut/tournament-brackets` **1.1.0** is active, published **2026-12-25T23:21:04Z**. The vendor's MCP docs page answered **200** at **52,893** bytes and the homepage **200** at **36,765** bytes.

## The three tools

| Tool | Required | What it answers |
|---|---|---|
| `create_free_bracket` | name, game, format, participants | A live, shareable bracket page from up to 32 names, with an organizer link and a spectator link |
| `sign_up` | email | Starts a Tournanaut account, or issues a fresh API key for an existing one, and emails an 8-digit code |
| `confirm_signup` | email, code | Finishes sign-up with the emailed code and creates the account or issues the API key |

`format` is an enum of `SINGLE_ELIMINATION`, `DOUBLE_ELIMINATION` and `ROUND_ROBIN`; `participants` is a list of 2 to 32 names of up to 100 characters each, best first; `thirdPlaceMatch` is an optional flag. `name` caps at 100 characters and `game` at 60.

## What a call returns

`create_free_bracket` with name "CorpusIQ Office Cup", game "Table Tennis", format `SINGLE_ELIMINATION` and four names returned:

- `shareUrl`: `https://tournanaut.com/public/79ca8fe86134/bracket`
- `ownerUrl`: the same path with a fragment carrying the organizer token (`#owner=...`)
- a `message`: "Give the organizer ownerUrl: opening it lets them keep the bracket in a free account. Give shareUrl to players and spectators. Anyone with either link can enter results until it is saved to an account."

The share URL was fetched the same minute: HTTP **200** at **19,744** bytes, carrying the tournament name **12** times in the HTML. The two sign-up tools were not driven because `sign_up` sends an email code to an address the caller supplies.

## Where the answers come from

Tournanaut is a hosted bracket site whose MCP endpoint is a thin front door: one tool creates the bracket anonymously and returns two URLs, and two tools move the caller into an account. The filing was, in its own words, prepared by an AI agent working for Tournanaut, and it states that signed-in users can also run tournaments and enter scores and that authentication is OAuth 2.0 or an API key for managing tournaments.

## Why this earns its place

No tournament or bracket guide existed in the external catalog: `bracket` and `tournament` both appear zero times in the index. It is a small, single-purpose server, and it earns a guide on three facts:

- **It answers keylessly with a working artifact**: one call produced a live public page that returned 200 with the tournament name in it.
- **It is the first bracket generator in the tree**, beside sports-data and league entries rather than duplicating them.
- **The output splits cleanly into an organizer link and a spectator link**, which is the one design choice that makes the result usable without an account.

## Recorded defects and caveats

- **The filing describes more than the endpoint serves.** The filing says signed-in users can run tournaments and enter scores and names OAuth 2.0 or an API key for management; `tools/list` answers with three tools, none of which runs a tournament or enters a score, and no OAuth flow was found at this endpoint.
- **The organizer token lives in a URL fragment.** Anyone holding `ownerUrl` can claim the bracket; treating it as a secret link rather than a printable URL is the caller's job.
- **A bracket is public until claimed.** The tool says anyone with either link can enter results until the bracket is saved to an account.
- **Only one of three tools was driven.** `sign_up` and `confirm_signup` need an email inbox and were not exercised; the email-code path is unverified.
- **Version alignment**: `serverInfo` **1.1.0** matches the registry record **1.1.0**; the filing said the registry name was `com.tournanaut/tournament-brackets`, which the registry search confirmed.
- **This pass created one live public test bracket** ("CorpusIQ Office Cup", four placeholder names) on the vendor's site; that page is a probe artifact, not a catalogue claim.

## FAQ

### Do I need a key or an account to make a bracket?

No. `create_free_bracket` answered keylessly on 2026-12-27. An account is offered through `sign_up` and `confirm_signup` to keep a bracket.

### What formats are supported?

`SINGLE_ELIMINATION`, `DOUBLE_ELIMINATION` and `ROUND_ROBIN`, from 2 to 32 participants, with an optional third-place match.

### What do I get back from a bracket call?

Two URLs, `ownerUrl` and `shareUrl`, pointing at a public page on `tournanaut.com`. The page returned 200 at 19,744 bytes with the tournament name in the HTML.

### Can an agent run the tournament after it is created?

Not through this endpoint's measured tools. It lists only bracket creation and sign-up; the filing's claim of tournament management is not backed by the tool list.

### Is there an official registry record?

Yes: `com.tournanaut/tournament-brackets` **1.1.0**, published 2026-12-25T23:21:04Z.

## Related guides

- [China Trip Team MCP - Visa-Free Entry and Itinerary](/hermes/mcp/servers/external/china-trip-team-mcp/)
- [OpenGenogram Symbols MCP - 177 Genogram Symbols](/hermes/mcp/servers/external/opengenogram-symbols-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
