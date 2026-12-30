---
title: "TeleQ TV MCP - Slides and Dashboards on Your TV"
description: "OAuth MCP server that puts slides, text, HTML and maps on an Android TV or browser screen, then reads a snapshot back to check the layout."
category: "Content"
stars: "1 (teleq-tv/teleq-ai at read 2026-12-30; MIT)"
added: 2026-12-30
source: "chatmcp/mcpso issue #11039 filed 2026-12-30T07:55:31Z; OAuth chain walked end to end on https://relay.teleq.online/mcp 2026-12-30 10:04Z to 10:09Z (POST initialize 401, protected-resource and authorization-server documents 200, POST /register 201, browser code pairing, POST /token 200), initialize, tools/list, prompts/list, resources/list and eighteen tools/call driven against the browser demo screen; npm teleq-mcp 1.3.0 published 2026-12-30T06:56Z; official registry io.github.max4et/teleq 1.3.0 isLatest; GitHub teleq-tv/teleq-ai read the same hour; teleq.online/ai/ read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, tv, display, presentation, slides, dashboards, smart-home, oauth, remote, media]
last_updated: "2026-12-30"
---

# TeleQ TV MCP

**A screen the assistant can write to and read back. TeleQ connects an AI assistant to an Android TV (or a browser demo screen at relay.teleq.online/screen/?demo=1) and gives it 19 tools to put slides, text, sandboxed HTML dashboards, maps, photos and video on the big screen, then take a snapshot to check the layout.**

```
Server type:   Remote, Streamable HTTP (stateless, no Mcp-Session-Id)
Endpoint:      https://relay.teleq.online/mcp
Auth:          OAuth 2.1 (authorization code + PKCE S256, dynamic registration)
               scopes: show, control, observe
serverInfo:    teleq-tv ("TeleQ TV"), version web-2, protocol 2025-06-18
Tools:         19 (16 screen, 2 TV admin, 1 move content)
Prompts:       4 (present_topic, daily_brief, show_recipe_steps, family_quiz)
Resources:     2 (teleq://tv/status, teleq://tv/current)
Registry:      io.github.max4et/teleq 1.3.0 (isLatest, published 2026-12-30)
npm:           teleq-mcp 1.3.0 (published 2026-12-30T06:56Z)
Repo:          github.com/teleq-tv/teleq-ai (MIT, 1 star at read, created 2026-11-13)
Vendor:        TeleQ (teleq.online)
```

## The handshake, measured

A bare `POST https://relay.teleq.online/mcp` with a JSON-RPC `initialize` answered **HTTP 401** with `www-authenticate: Bearer resource_metadata="https://relay.teleq.online/.well-known/oauth-protected-resource"`. Both the protected-resource document (bare path and `/mcp` suffix) and the authorization-server document answered **HTTP 200**.

- **Protected resource:** `resource: https://relay.teleq.online/mcp`, `authorization_servers: ["https://relay.teleq.online"]`, `bearer_methods_supported: ["header"]`, `scopes_supported: ["show", "control", "observe"]`, `resource_name: "TeleQ TV"`.
- **Authorization server:** `authorization_endpoint /authorize`, `token_endpoint /token`, `registration_endpoint /register`, `revocation_endpoint /revoke`, `response_types_supported: ["code"]`, `grant_types_supported: ["authorization_code", "refresh_token"]`, `code_challenge_methods_supported: ["S256"]`, `token_endpoint_auth_methods_supported: ["none", "client_secret_post", "client_secret_basic"]`.
- **Dynamic registration:** `POST /register` returned **201** with a 25-character `client_id`, the submitted redirect URI, `token_endpoint_auth_method: none` and both grant types.

**The sign-in is a code on the TV.** The authorize page (titled "Connect `<client name>` to your TV") carries one field, "Code shown on your TV". On a TV the code comes from TeleQ, Linked devices, Link an assistant; without a TV the browser demo screen at `relay.teleq.online/screen/?demo=1` prints a 9-digit code and refreshes it every five minutes. Entering the current code and clicking Connect redirected to the localhost callback with an authorization code.

`POST /token` answered **200** with `token_type: Bearer`, `expires_in: 3600`, a `refresh_token` and `scope: "show control observe"`.

With that token, `initialize` answered **HTTP 200** on protocol **2025-06-18** as **teleq-tv** titled **TeleQ TV**, version **web-2**, with no `Mcp-Session-Id` header. `tools/list` returned **19** tools; `prompts/list` **4**; `resources/list` **2**.

## The 19 tools

| Tool | What it does | Read-only hint |
|---|---|---|
| `tv_status` | What the TV is showing (id, slide or queue position, playback state), screen size, safe area, capabilities, language, country, installed video services | yes |
| `show_text` | A large readable text card (Markdown subset, up to 20,000 characters) | |
| `show_slides` | A presentation: Markdown slides or self-contained HTML pages | |
| `slides_control` | Next, previous, first, last, goto, or edit slides | |
| `show_html` | A self-contained HTML page (dashboard, chart, scoreboard, timer, mini-app), up to 262,144 characters | |
| `update_text` | Replace, append or patch the text of a card shown with `show_text` | |
| `update_html` | Update a page shown with `show_html`; with data, the page receives a window message | |
| `show_image` | One picture, letterboxed on black | |
| `show_queue` | Up to 50 photos and videos in sequence, each with a duration | |
| `play_video` | Play a direct video file or stream in full screen | |
| `open_in_app` | Open an episode, film or channel in the TV's own app for that service | |
| `show_map` | A live map: a place or address, a point, or a route | |
| `notify` | A short notice for a few seconds over whatever is on screen | |
| `screen_snapshot` | A picture (at most 1280 px wide) of what TeleQ is showing now | yes |
| `playback` | Play, pause, seek, skip, speed, loop, stop and queue editing | |
| `clear_screen` | Stop whatever is shown and return to the idle screen | |
| `list_tvs` | The TVs this assistant is connected to (name, id, online, default) | yes |
| `link_tv` | Link another TV with the 9-digit code the user gives | |
| `move_content` | Copy or move what is showing on one TV to another | |

## What the screen reports

`tv_status` on the browser demo screen returned: `tv_name: "TeleQ screen (browser)"`, `screen_width: 780`, `screen_height: 437`, `density: 1`, `safe_area: {left: 39, right: 39, top: 21, bottom: 21}`, `can_show: ["text","image","video","html","slides","queue","map"]`, `features: ["snapshot"]`, `app_version: "web-2"`, `language: "en"`, `country: "US"`, `services_installed: ["youtube"]`, and a 16-name `capabilities` list. `list_tvs` returned one TV, `online: true`, `app_version: web-2`, marked `default: true`. `resources/read` on `teleq://tv/status` returns the same JSON.

## Driven calls, measured

- `show_slides` with two Markdown slides: "Slide 1 of 2 is on the TV screen. id: cwQzNCzRj". `slides_control` with `action: next`: "Slide 2 of 2 is on the TV screen. {"slide": 2, "slide_count": 2}". A `tv_status` then read `state: "showing"`, `showing: "slides"`, `slide: 2`, `shown_by: "CorpusIQ Probe · 127.0.0.1:8765"`.
- `show_text` with `{"text": "..."}` was refused: "'markdown' is required (up to 20000 characters)." The same call with `{"markdown": "..."}` answered "The text is on the TV screen. id: c9qi6TSAn".
- `update_text` without an id was refused: "'id' is required (from show_text)."
- `screen_snapshot` returned an **image/jpeg** part (29,548 base64 characters) beside the text "What TeleQ shows on the screen now (780x437)." With nothing shown it answers `isError: true` "Nothing from an assistant is on the TV screen right now."
- `show_html` with a self-contained page returned "The page is on the TV screen. id: c6dCYDMb6"; `tv_status` then read `showing: "html"`.
- `notify` answered "The notice is on the TV screen for 6 seconds."
- `clear_screen` answered "The screen is clear."; the next `tv_status` read `state: "idle"`, `showing: null`.

Eighteen tools/call calls were driven across three sessions (initialize, lists, and the calls above), including two refusals that named their missing argument.

## Docs versus the live tool list

- The vendor's agent page (`teleq.online/ai/`) lists 17 tools including `show_web` and `web_control`. The live `tools/list` carries neither: it has `show_map` and `playback` instead. `list_tvs`, `link_tv` and `move_content` are in `tools/list` and absent from that page's table.
- The initialize instructions mention `canvas` and `show_widget`; neither appears in the 19-tool list. Treat the live `tools/list` as the inventory.
- The docs say about 30 actions a minute per assistant. The vendor also notes the TV must have TeleQ open and cannot be woken from the assistant.

## Trust and safety design

- While an assistant's content is on screen the TV shows who put it there, and Back on the remote stops it; each assistant can be unlinked or denied snapshots on the TV.
- Assistants can load only public `https://` links; private and LAN addresses are refused. Assistant-written HTML runs in a sandbox with no network or storage.
- `screen_snapshot` captures only what TeleQ itself draws, never other TV apps.
- The cloud relay passes requests to the TV; the vendor says it stores nothing of what is shown.

## Install

Remote connector (Claude, ChatGPT, Cursor, VS Code, Gemini CLI):

```json
{
  "mcpServers": {
    "teleq": {
      "url": "https://relay.teleq.online/mcp"
    }
  }
}
```

On first use the client opens a TeleQ page asking for the 9-digit code from the TV (or from the browser demo screen). OAuth handles the rest.

Local Wi-Fi alternative for Claude Desktop and Claude Code: `npx -y teleq-mcp`, linked once with `npx teleq-mcp pair` on the same network as the TV. Claude Code also has a plugin (`/plugin marketplace add teleq-tv/teleq-ai`) and Gemini CLI an extension.

## Why This Matters for Operators

Most MCP servers return text to the chat window. TeleQ is the opposite direction: the assistant is given an output screen in the room and a way to look at it. The loop is write, snapshot, fix - which is the same loop an operator runs when a dashboard or a slide deck has to actually fit a 780x437 safe area.

The sandbox rules are the interesting part for business use. Heading content is drawn only from data the tool passes, not from any page the assistant opened; links must be public; the snapshot sees only TeleQ's own layer. That is a narrow, reviewable surface compared with handing a model a browser and a TV remote.

## Business Relevance

- **Meeting-room and lobby screens:** a team can ask for a live scoreboard, a status board, a countdown or a KPI page and update it in place without opening a dashboard tool.
- **Retail, hospitality and showroom floors:** a shop or venue with an Android TV can push a promotion, a queue board or a map route to the screen from the same assistant it already uses.
- **Training and step-by-step work:** `show_text` and `slides_control` cover recipes, checklists and procedure walkthroughs on a shared screen.
- **Remote support:** `screen_snapshot` lets the assistant verify that what it wrote actually rendered, rather than assuming it fit.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. TeleQ adds a display surface for that same answer: the operator's question answered in chat can be put on the room screen without a second tool. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles. TeleQ's own cloud relay states that it stores nothing of what is shown.

## Limitations

- **Young project.** The repository was created 2026-11-13 and carried 1 star at read on 2026-12-30. The registry record lives under the maintainer's personal namespace (`io.github.max4et/teleq`), not an organisation.
- **Version is web-2, not semver.** `serverInfo.version` and the TV's `app_version` read `web-2`.
- **Docs and tools disagree.** `show_web` and `web_control` are documented but absent from `tools/list`, and `canvas`/`show_widget` are mentioned in the instructions but not exposed.
- **Android TV first.** The browser demo screen is handy for testing, but real use needs the TeleQ app open on an Android/Google TV; the assistant cannot wake the TV.
- **Rate limit.** About 30 actions a minute per assistant, per the vendor.
- **Local Wi-Fi mode needs a pairing step** (`npx teleq-mcp pair`) on the same network as the TV.
- **TV status shows only TeleQ's layer**, so a snapshot cannot confirm what another TV app is displaying.

## FAQ

### Is TeleQ TV MCP free?

The connector is free to link: the browser demo screen paired without an account, and the vendor page describes no assistant subscription. Pricing for the TV app was not re-read at this pass.

### Do I need an Android TV to try it?

No. Open `relay.teleq.online/screen/?demo=1`, click Link an assistant to get a 9-digit code, and connect any OAuth-capable MCP client to `https://relay.teleq.online/mcp`. This is how the guide's 16 calls were run.

### How does OAuth sign-in work?

The server publishes a protected-resource document and supports dynamic client registration. The browser authorize page asks for the 9-digit code shown on the TV or demo screen; the token carries `show control observe` and lasts one hour with a refresh token.

### Can the assistant see other apps on my TV?

No. `screen_snapshot` captures only what TeleQ itself draws, and the vendor says snapshots can be turned off per assistant in Linked devices.

### What content can it put on the screen?

Text cards, slides, sandboxed HTML pages, images, photo and video queues, direct video playback, maps, notices, and links to a video service's own TV app. Live `tools/list` returned 19 tools.

### Is there a local install without the cloud relay?

Yes. `npx -y teleq-mcp` runs a stdio server over the home network after a one-time `npx teleq-mcp pair` on the same Wi-Fi as the TV.

## Related guides

- [Play Digital Signage MCP - Screens, Playlists and Publishing](/hermes/mcp/servers/external/play-digital-signage-mcp/)
- [Backrow - Live Presentations With Polls, Quizzes and Results](/hermes/mcp/servers/external/backrow-mcp/)
- [MagicSlides MCP - Presentation Decks from a Topic](/hermes/mcp/servers/external/magicslides-mcp/)
- [Screenpipe MCP - Local Screen and Audio Memory](/hermes/mcp/servers/external/screenpipe-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
