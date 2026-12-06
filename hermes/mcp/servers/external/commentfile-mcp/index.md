---
title: "Commentfile - YouTube Comments as Research Data"
description: "Hosted, keyless MCP that returns up to 2,000 top-level YouTube comments and the video's stats per call, with 2,000 comments a day free and no API key."
category: "Research"
stars: "n/a (hosted vendor endpoint, no account, no key)"
added: 2026-12-06
source: "the chatmcp/mcpso submission #9037 filed 2026-12-06T17:45:50Z; POST initialize, tools/list and tools/call on https://commentfile.com/mcp read 2026-12-06 at 18:00Z against the public video jNQXAC9IVRw; the limits and privacy text from https://commentfile.com/mcp-server/"
relevance: "★★★"
tags: [mcp, discovery, sweep, supplement, youtube, comments, voice-of-customer, research, social-listening, content-research, no-auth, remote-mcp]
last_updated: "2026-12-06"
---

# Commentfile

**What viewers wrote under a video, in one call, with no key and no install. Two read-only tools over the official YouTube Data API: the video's own numbers, and up to 2,000 top-level comments with their first replies, sorted by likes or by time.**

This catalog already carries channel-side YouTube tooling ([YouTube Kit](/hermes/mcp/servers/external/youtube-kit-mcp/)), which is a self-hosted server for a channel you own: analytics, uploads, playlists, moderation through OAuth. Commentfile reads the comments on anybody's public video or Short with no credential at all. The job is audience research rather than channel operation, which is why it is filed under Research and not beside the publishing tools.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://commentfile.com/mcp
Auth:          none for 2,000 comments a day, optional Pro key for 100,000
Tools:         2, both read-only
Input:         a video id, a URL, a Shorts link or an app link
Data source:   the official YouTube Data API, per the vendor
```

## The handshake, measured

`POST https://commentfile.com/mcp` with a JSON-RPC `initialize` and no credential answered **200** over `application/json` as `commentfile`, title **Commentfile: YouTube comments**, version **1.0.0**, with `capabilities.tools.listChanged: false` and an instructions string that states the billing rule up front: "Use get_youtube_comments to read what viewers wrote under a YouTube video. Free use is limited per day; a Commentfile Pro key raises the limit."

`tools/list` answered **200** with **2** tools and no session id: `get_youtube_comments` with `video`, an optional `max` and an optional `order`, and `get_youtube_video_info` with `video`.

## The video's own numbers

`get_youtube_video_info` on `jNQXAC9IVRw` returned a compact text block, not JSON:

```
Title: Me at the zoo
Channel: jawed
Published: 2005-04-24T03:31:52Z
Views: 450405001
Likes: 20168193
Comments: 10642800
URL: https://www.youtube.com/watch?v=jNQXAC9IVRw
```

The same call a minute later returned **20,168,194** likes, so the numbers are live rather than cached for the day, and a reader should expect the like count to move between calls on an active video.

## What the comments look like

`get_youtube_comments` with `max: 5` returned a header line naming the video, the count it satisfied and the order it used, then one line per top-level comment with the like count first, the author handle, the text, and the reply count where there are replies, and indented lines for the first replies:

```
YouTube comments for "Me at the zoo" by jawed (5 top-level comments of about 10642800 including replies, order: relevance). Format: [likes] author: text; replies are indented.

[4888070] @SanDiegoZoo: We're so honored that the first ever YouTube video was filmed here! (1000 replies)
    ↳ [206503] @TheGreekPianist: ...
    ↳ [71902] @twitchgraal9030: Very cool!
```

That format is the point of the product: a model can read it without a JSON parser, and the like count on each line lets it rank what the audience cares about. The reply depth is the vendor's default of roughly five replies per comment, with the site offering a full-thread option; the MCP tool exposes only `video`, `max` and `order`, so the deeper reply tree is a website feature.

The tool accepts a bare id, a full watch URL, a Shorts link or an app link: `get_youtube_video_info` with `video: "https://www.youtube.com/watch?v=jNQXAC9IVRw"` returned the identical record. A string that is neither answered HTTP **200** with `isError: true` and the message `That does not look like a YouTube link or video id.` - a refusal that names the accepted forms rather than a stack trace.

## What the free tier actually is

The vendor's MCP page states the limit in the same terms as its website: **2,000 top-level comments a day, counted per network address**, and a Pro key as a bearer token or appended to the URL as `?key=` raises that to **100,000 a day**. The server receives only the video link and the optional Pro key, and the vendor states it does not store comments or prompts. The page also names the source: the official YouTube Data API, the same feed the website uses.

Two practical notes from the measurement. The per-address rule means an agent sharing an egress IP with other agents shares the allowance, which is the failure mode to expect first on a busy host. And the response has no `structuredContent` field: the tool returns text only, so anything downstream parses the compact lines rather than a schema.

## The order argument, tested but not separated

A call with `order: "time"` returned the same lead comment as the default `relevance` call on this video, so the two orderings were not distinguishable from this one sample. On a video where the newest comment is not also the most liked the difference will show; on this one the tool reported `order: time` in its header, so the argument was accepted, and the returned lead comment is the one with 4.88 million likes.

### What can you actually ask it?

"What do viewers want next under this video", "which complaint repeats", "quote the top objection in the audience's own words", "how does sentiment differ between the top comments by likes and the newest ones". For an operator it is a voice-of-customer surface that needs no sign-up: point it at a competitor's launch video, a tutorial in your category, or your own last upload, and ask what the audience said. What it will not do: read private or members-only comments, reply, moderate, or count beyond the daily allowance without a key.

## Connect it

```json
{
  "mcpServers": {
    "commentfile": {
      "type": "http",
      "url": "https://commentfile.com/mcp"
    }
  }
}
```

Claude Code takes `claude mcp add --transport http commentfile https://commentfile.com/mcp`. Cursor uses `{"url": "https://commentfile.com/mcp"}` in `.cursor/mcp.json`, and ChatGPT developer mode adds the same URL as a custom connector with no authentication. Add `?key=YOUR_PRO_KEY` to the URL when the 2,000-a-day allowance becomes the constraint.
