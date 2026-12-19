---
title: "Vibeframes MCP - Film Stills Search by Mood and Colour"
description: "Three keyless tools search millions of film stills by vibe, with per-shot tags, a colour palette and the licence label for each frame."
category: "Content & Research"
stars: "mcp.so submission #10237, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10237; https://vibeframes.app/mcp initialized, listed and driven keyless on 2026-12-19; licence page at https://vibeframes.app/licensing/ read the same day; registry record app.vibeframes/vibeframes 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, film, video, search, colour, creative, remote]
last_updated: "2026-12-19"
---

# Vibeframes MCP

**A visual reference library of film shots searchable by vibe. Three read-only tools return frames with shot tags, a colour palette, a source link and the licence label that decides whether the frame can be reused.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://vibeframes.app/mcp
Auth:          None (keyless)
Tools:         3 (search_shots, find_similar, get_shot)
Registry:      app.vibeframes/vibeframes 1.0.0 isLatest (streamable-http)
Category:      Content & Research
```

## The handshake, measured

`initialize` at `https://vibeframes.app/mcp` answered **HTTP 200** on protocol **2025-06-18** as `Vibeframes` **1.30.0**, advertising tools, prompts and resources capabilities. The `instructions` string describes "a reference library of over 4 million film shots (growing daily) (a still + short preview clip each), searchable by 'vibe'". It says every result carries a `vibeframes_url` and a thumbnail, that results are reference material, that when `reference_only` is true the footage is not licensed for commercial reuse, and that "Safe mode (no sensitive/18+ content) is always on."

`tools/list` answered **HTTP 200** with **3** tools, all annotated read-only.

## Three tools

| Tool | Input | What it returns |
|---|---|---|
| `search_shots` | `query`, `limit` 1 to 24, optional `filters` (shot_size, lighting, daytime, colour, mood, era and more from a fixed enum each) | Up to `limit` shots with title, year, timestamp, caption, tags, thumbnail URL, a vibeframes.app link, licence label and attribution |
| `find_similar` | `shot_id`, `limit` 1 to 24 (default 12) | Shots that look like the given one: same mood, light, colour and composition |
| `get_shot` | `shot_id` | Full tags, colour palette with hex and share, duration, aspect ratio, media type, source and licence detail |

## A search driven: neon rain on a night street

`search_shots` with `query: "neon rain night city"` and `limit: 3` answered **HTTP 200** with `count: 3`, `page: 0`:

| Shot | Title | Tags | Licence |
|---|---|---|---|
| `px_3249516_00000050` | Two Woman With Umbrella Standing On The Middle Of An Empty Street On A Rainy Night | wide, eye-level, neon, night, vibrant, exterior, modern, highway road | Open licence (Pexels licence), `reference_only: false` |
| `vm_1108123122_00066420` | Jianbo - For the Honour (Ft. Nix Northwest), 2025, timestamp 1:06 | wide, low-angle, neon, night, dreamy, vibrant, exterior, pan_right, modern, location city street | Reference only, `reference_only: true` |
| `vm_178926987_00171856` | Keith Ape - "Diamonds" x CONVERSE, 2016, timestamp 2:51 | medium, eye-level, neon, night, dreamy, cool, exterior, tilt_up, modern, city street | Reference only |

The two licence classes are visible inside one result page: the Pexels frame carries an attribution block with the source URL and the Pexels licence link, while the music-video frame carries "Reference only - rights remain with the owner; do not reuse the footage commercially."

`find_similar` on `px_3249516_00000050` with `limit: 3` returned the seed and three neighbours: `px_855432_00000050` (Video Of People Waiting For A Taxi On A Rainy Night, Pexels open licence) and `mk_4331_00006500` (Traffic on a rainy night, Open licence (Mixkit licence), 0:06).

`get_shot` on a shot id returned the full record: tags including `subjects` (rain, group of people, building, road) and `motion: static`; a five-step palette (`#1f1023` 0.5, `#562942` 0.23, `#b14547` 0.14, `#d296cb` 0.09, `#d59749` 0.04); `duration_seconds: 5.9`, `aspect_ratio: 1.778`, `media_type: "stock"`; the source block (Pexels, video 3249516) and a pointer to https://vibeframes.app/licensing/.

## Filters and two refusals

With `filters: {"shot_size": "extreme-wide", "lighting": "natural"}` on `query: "ocean sunrise"`, `search_shots` returned `px_1234169_00000050` (Sunset on the Ocean: extreme-wide, aerial, natural, golden-hour, calm) - so the filter enums are honoured. `limit: 50` came back `isError: true` with a pydantic validation message: "Input should be less than or equal to 24." `get_shot` with an unknown id answered `isError: true`: "Shot not found. Check the shot_id (copy it from a search result)."

## Licences, as the vendor states them

The licensing page at https://vibeframes.app/licensing/ (last updated 9 December 2026, from HM Software LLC) defines three labels:

- **Public domain (US)** - when the film was published in 1930 or earlier, is a US federal work, is a Prelinger Archives film from 1977 or earlier, is recorded as public domain on Wikidata or Wikimedia Commons, or is on a short list of known features. The page notes US public domain does not mean public domain everywhere.
- **Open licence (CC ...)** and the open stock licences seen in results (Pexels, Mixkit) - keep the credit and licence text with any reuse.
- **Reference only** - rights remain with the owner; do not reuse the footage commercially.

## A count that differs between surfaces

The site headline reads "Search 6,211,666 film stills by vibe" and the submission claims "6M+ film stills from 200,000+ films", while the server's own `instructions` string says "over 4 million film shots". Both were read on 2026-12-19; quote the site figure for the site and the 4-million wording for the server, and do not mix them.

## Where this earns its place

No prior guide covered film-shot reference search. [StoryStudio MCP](/hermes/mcp/servers/external/storystudio-mcp/) is a film-generation studio and [DiceBear MCP](/hermes/mcp/servers/external/dicebear-mcp/) makes deterministic avatars; neither returns tagged film frames with a palette and a licence label. Vibeframes is useful to a content team looking for a reference frame or a colour key: one search returns the frame, the shot size, the lighting, the five-colour palette and the licence that says whether it can ship.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://vibeframes.app/mcp`; `serverInfo` Vibeframes 1.30.0, protocol 2025-06-18, **3** tools.
- `search_shots` (two queries, one with filters), `find_similar` and `get_shot` each answered **HTTP 200** with the figures above.
- `search_shots` with `limit: 50` and `get_shot` with an unknown id both returned `isError: true` with the messages quoted.
- Official MCP Registry search for `vibeframes` returned `app.vibeframes/vibeframes` 1.0.0 `isLatest`, streamable-http.
- No account was created; every call ran keyless.

## Frequently asked

### Do I need an account or API key?

No. All three tools answered without a key or account. The site offers a free sign-up for browsing and boards.

### Can I reuse every still I find?

No. Each shot carries a licence label. Pexels and Mixkit frames came back under open licences with the attribution text to keep; music-video frames came back `reference_only: true`, which means rights remain with the owner and the footage is not for commercial reuse.

### What filters does search_shots take?

A fixed enum per filter: shot size (extreme-close-up to extreme-wide), lighting (high-key, low-key, silhouette, natural, neon, firelight, hard, soft) and others read from the input schema, such as daytime, colour and mood. The two-filter test returned a shot matching both.

### How many results can one call return?

Between 1 and 24. A `limit` of 50 is refused with a validation error naming the 24 ceiling.

### What does the year field mean when it is null?

Openly licensed stock clips carried `year: null` while film and music-video shots carried a year. The attribution block names the source either way.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december19-2026-midday)
- [StoryStudio MCP](/hermes/mcp/servers/external/storystudio-mcp/)
- [DiceBear MCP](/hermes/mcp/servers/external/dicebear-mcp/)
