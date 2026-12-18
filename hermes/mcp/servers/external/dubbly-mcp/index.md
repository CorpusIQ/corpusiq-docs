---
title: "Dubbly MCP - English Podcasts Dubbed in Ten Languages"
description: "Five keyless tools search English podcasts, list dubbed languages and read bilingual transcripts with timestamps."
category: "Content"
stars: "listing via chatmcp/mcpso issue #10150, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10150 and the Official MCP Registry entry ai.dubbly/dubbly 0.1.0 isLatest; https://dubbly.ai/api/mcp answered initialize 200 keylessly on 2026-12-18; https://github.com/ocrrouter/dubbly read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, podcast, dubbing, translation, transcript, media, keyless]
last_updated: "2026-12-18"
---

# Dubbly MCP

**Search English podcasts and episodes, see which languages an episode is already dubbed in, and read the transcript with each line's translation. Five read-only tools, no key.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://dubbly.ai/api/mcp
Auth:          None (read-only, no key, no sign-up)
Tools:         5
Registry:      ai.dubbly/dubbly 0.1.0 (Official MCP Registry)
Category:      Content
```

## The handshake, measured

A keyless `initialize` at `https://dubbly.ai/api/mcp` answered **HTTP 200** on protocol **2025-06-18** as `dubbly` (title `Dubbly`) version **0.1.0**. `tools/list` answered **HTTP 200** with **5** tools.

## Five tools

| Tool | What it answers |
|---|---|
| `search_podcasts` | Search English podcasts and episodes by show name, guest or topic |
| `list_episodes` | A show's episodes, newest first, with the languages each is dubbed in |
| `get_episode` | One episode's details, its dubbed languages and listening links |
| `get_transcript` | The transcript with timestamps: the English line and the translation where a dub exists |
| `list_languages` | The languages Dubbly dubs English podcasts into |

## What the data returned

**Languages.** `list_languages` returned ten: `zh` (Simplified Chinese), `zh-Hant` (Traditional Chinese), `ja`, `ko`, `de`, `fr`, `es`, `it`, `ru` and `ar`.

**Search.** `search_podcasts` for `startups` returned six shows with podcast IDs: The Bootstrap (a1709915679), Founders Talk (a396900791), Y Combinator Startup Podcast (a1236907421), This Week in Startups (a315114957), Startups For the Rest of Us (a366931951) and Idea to Startup (a1458889590), plus a list of matching episodes.

**Episodes.** `list_episodes` for the Y Combinator Startup Podcast returned **354** episodes; the newest were "Inside The Startup Connecting Bluetooth To Space" (2026-12-08, 22:20) and "How To Build The Future: Supabase" (2026-12-04, 54:00), both marked `dubbed in: none yet`. The same call for Founders Talk returned **105** episodes and for The Joe Rogan Experience **2,801**.

**One episode.** `get_episode` for `a315114957_af53e3fe84` (This Week in Startups, EMERGENCY POD, E2374, 2026-12-11, 50:52) returned the show page, the note "Not dubbed yet", and the list of ten languages a dub can be made in from the page (every episode has a free preview). `get_transcript` for the same episode returned "No transcript yet for this episode."

## Pricing and limits

- **Read-only and keyless.** The endpoint answered `initialize`, `tools/list` and five tool calls without a credential.
- **Dubbing is a separate action.** The tools search, list and read; a dub is requested on the dubbly.ai page (a preview is free).
- **Episode IDs.** IDs come from `search_podcasts` or `list_episodes`; an ID from the site's own labels (`jre1169`) was refused with "Episode not found".
- **Registry and repo.** `ai.dubbly/dubbly` 0.1.0 `isLatest`, published 2026-12-18T09:21:16Z; repository `github.com/ocrrouter/dubbly` (MIT).

## Where this earns its place

Podcast content is long and English-only for most listeners. This surface puts a podcast and episode catalogue behind a search tool, states which languages exist per episode, and returns timestamped bilingual transcripts where a dub exists. The catalog's dubbing entries cover video; this is the podcast echo of that class, with a transcript tool a video dubbing listing does not carry.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18.
- Driven keyless: `list_languages`, `search_podcasts`, `list_episodes` (3 shows), `get_episode` (2 episodes), `get_transcript` (2 calls).
- Repository: `github.com/ocrrouter/dubbly` (MIT).

## Frequently asked

### Do I need an account to search Dubbly podcasts?

No. The endpoint is read-only and keyless; `initialize`, `tools/list` and five tool calls answered without a credential.

### Which languages are supported?

Ten: Chinese (Simplified and Traditional), Japanese, Korean, German, French, Spanish, Italian, Russian and Arabic.

### Can I read the transcript of an episode that is not dubbed yet?

No. `get_transcript` returned "No transcript yet for this episode" for an undubbed episode, and the note points to the page where a dub can be made.

### How many episodes does a show list?

`list_episodes` pages through the show's catalogue: 354 for the Y Combinator Startup Podcast, 105 for Founders Talk and 2,801 for The Joe Rogan Experience.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Night)](/hermes/mcp/sweeps/sweep-december18-2026-night)
- [ContentStudio MCP](/hermes/mcp/servers/external/contentstudio-mcp/)
- [YouTube Kit MCP](/hermes/mcp/servers/external/youtube-kit-mcp/)
