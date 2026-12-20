---
title: "Eikino MCP - Photo Geolocation and AI-Media Detection"
description: "Three tools estimate where a photo or video frame was filmed and flag AI-generated media, metered by account checks."
category: "Media"
stars: "mcp.so submission #10271, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10271; https://eikino.com/mcp initialized, listed and called keyless on 2026-12-19; registry record com.eikino/eikino 1.0.1; https://eikino.com/docs/mcp and https://github.com/EikinoMCP/eikino-mcp read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, media, geolocation, ai-detection, verification, remote]
last_updated: "2026-12-19"
---

# Eikino MCP

**Two media checks and a balance call: estimate where a photo or video frame was filmed, and flag signs that it was AI-generated. Discovery is open; every check needs an Eikino API key and spends an account credit.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://eikino.com/mcp
Auth:          Bearer API key from https://eikino.com/account/api
Tools:         3 (locate_media, detect_ai_media, get_credits)
Registry:      com.eikino/eikino 1.0.1 isLatest (server reports 1.0.0)
Category:      Media
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `eikino` version **1.0.0**, title **Eikino**. `tools/list` answered **HTTP 200** with **3** tools:

- `locate_media`: estimates where a photo or one to four video frames were filmed, returning place name, country, coordinates, confidence, an uncertainty radius in km, visual clues and alternatives; uses 1 check when a location is found and 0 when unknown or failed. Inputs include `image_url`, `image_urls`, `image_base64`, `kind`, `hint` and `taken`.
- `detect_ai_media`: analyses one to six still frames for signs of AI generation (Sora, Veo, Kling, Runway, Seedance and others) against real camera footage, returning likelihood (low, medium, high), a 0 to 100 score, a summary, AI artifacts and real-footage signs; uses 1 check.
- `get_credits`: returns available AI checks remaining on the account; free.

The instructions read: *"Eikino (https://eikino.com) geolocates photos and video frames (locate_media) and checks media for AI generation signs (detect_ai_media). Each check uses 1 account check (0 if locate_media finds no place). Always confirm with the user before spending a check, and check balance with get_credits when needed."*

The official MCP registry carries **com.eikino/eikino 1.0.1** `isLatest`, published **2026-11-27T10:57:16Z** (1.0.0 on 2026-11-15), repository `github.com/EikinoMCP/eikino-mcp`. The registry is ahead of the endpoint, which reports **1.0.0**.

## The key gate, measured

`tools/call` for `get_credits` and `locate_media` without a key each answered **HTTP 401** with the JSON body:

> {"error": "unauthorized", "message": "Send an API key: Authorization: Bearer <key>"}

There was no `WWW-Authenticate` header on the response. No account was created and no check was spent in this pass.

## What the vendor documentation states

- Get a key at https://eikino.com/account/api after signing in with an email link; the plaintext key is shown once.
- Packs start at **$4.90 for 25 checks**, valid **365 days**; each location or AI-detection call uses 1 check, and a location call returning `found: false` or failing upstream uses 0.
- Rate limit: **120 requests per minute per API key**; the balance is verified before downloading any remote `image_url`.
- The docs state that submitted images and answers are not stored by Eikino.
- The same server is listed for the HTTP API at https://eikino.com/docs/api, and the vendor contact is hello@eikino.com.

## Limits, recorded

- **No call was driven to a payload** in this pass: the key is required and none was created. The tools' capabilities are taken from the schema list, the server instructions and the vendor docs.
- Each check is metered: `get_credits` exists because the vendor wants the agent to check the balance before spending.
- The instructions tell the agent to confirm with the user before spending a check.
- The endpoint reports **1.0.0** against registry **1.0.1**.
- Two check types only (location and AI-generation); detection covers still frames (up to six), not audio or full-motion video.

## Where this earns its place

The catalog had no standalone media-geolocation tool and no AI-generation detector. Eikino's two checks answer the questions that come up in due diligence, claims and journalism work: where was this image taken, and is it real footage. The per-check pricing (25 checks for $4.90) and the vendor's own "confirm before spending" instruction keep the cost visible in the conversation, and discovery is open, so the tool list is verifiable without an account.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at https://eikino.com/mcp; serverInfo `eikino` 1.0.0, protocol 2025-06-18, **3** tools.
- `get_credits` and `locate_media` without a key: **HTTP 401**, body `{"error": "unauthorized", "message": "Send an API key: Authorization: Bearer <key>"}`, no `WWW-Authenticate` header.
- Official MCP Registry search `com.eikino/eikino`: 1.0.1 `isLatest`, published 2026-11-27T10:57:16Z, repository `github.com/EikinoMCP/eikino-mcp`.
- https://eikino.com/docs/mcp read on 2026-12-19; no key was created and no check spent.

## Frequently asked

### Do I need an account to use Eikino?

Yes for the checks: `initialize` and `tools/list` answer without one, but `get_credits` and `locate_media` returned HTTP 401 asking for an API key.

### How much does a check cost?

The docs list packs starting at $4.90 for 25 checks, valid 365 days. A location call that finds no place, or fails upstream, uses 0 checks; a found location or an AI detection call uses 1.

### What does `detect_ai_media` cover?

It inspects one to six still frames from a video (or a single image) for signs of AI generation (naming Sora, Veo, Kling, Runway and Seedance) against real camera footage, returning likelihood, a 0 to 100 score, a summary, AI artifacts and real-footage signs.

### Is the media I send stored?

The vendor documentation states submitted images and answers are not stored; the balance is checked before any remote image is downloaded.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december19-2026-evening)
