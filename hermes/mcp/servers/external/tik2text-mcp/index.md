---
title: "Tik2Text MCP - TikTok and Douyin Video Transcripts"
description: "Four tools extract punctuated transcripts from public TikTok and Douyin links, with a free 3-minute trial key and prepaid time from $1.19."
category: "Media"
stars: "listing via chatmcp/mcpso issue #10170, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10170; https://tik2text.com/mcp answered keyless initialize 200 on 2026-12-18; tools/list 4; a trial key was issued by request_trial_key and one public TikTok video transcribed the same day; repo github.com/chembohuang/tik2text-skill (MIT)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, tiktok, douyin, transcript, video, media, chinese]
last_updated: "2026-12-18"
---

# Tik2Text MCP

**Paste a public TikTok or Douyin link and get the full punctuated spoken text back. Four tools: transcribe, poll a long job, check quota, and issue a free 3-minute trial key with no account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://tik2text.com/mcp
Auth:          Key in an api_key argument, Authorization: Bearer, or ?api_key=; free trial key from request_trial_key
Tools:         4
Repository:    github.com/chembohuang/tik2text-skill (MIT)
Category:      Media
```

## The handshake, measured

A keyless `initialize` at `https://tik2text.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `tik2text-mcp` version **1.0.0**. `tools/list` answered **HTTP 200** with **4** tools.

The instructions describe the flow: call `transcribe_video`; if it returns `status='processing'` with a `job_id`, poll `get_transcribe_result` with the same key; if no key is configured, call `request_trial_key` once for a 3-minute trial.

## The four tools

| Tool | What it answers |
|---|---|
| `transcribe_video` | The punctuated transcript of a public TikTok or Douyin video URL, or a full Chinese share-copy string containing the link |
| `get_transcribe_result` | Poll a background `job_id` returned by `transcribe_video` |
| `get_quota` | Remaining seconds and validity of a prepaid (`TIK-`) or trial (`TRIAL-`) key |
| `request_trial_key` | A free 3-minute key, 7 days, rate-limited per IP and network |

## What the data returned

**No key, no transcript.** `transcribe_video` without a credential returned `isError: true` with `Error [api_key_required]`, and `get_quota` without one returned the same error with the purchase links.

**The trial key.** `request_trial_key` returned a structured response: `is_trial: true`, `tier: skill_trial`, `total_seconds: 180.0`, `remaining_seconds: 180.0`, `remaining_minutes: 3.0`, and said the key is valid for 7 days. (The key string itself is not reproduced here.)

**A transcribed video.** `transcribe_video` on `https://www.tiktok.com/@scout2015/video/6718335390845095173` returned `success: true`, `source_type: tiktok`, `video_id: 6718335390845095173`, `author: scout2015`, title `Scramble up ur name & I'll try to guess it...`, `duration: 10.5` seconds, `word_count: 42`, `is_truncated: false`, and the text `La la la la la la la la, whoa whoa, la la.` The response showed `remaining_seconds: 169.5` (2.8 minutes) left on the trial.

**Pricing quoted by the server.** The error text names prepaid time cards: 3 hours from **¥4.90** (WeChat / Alipay) for China and **from $1.19 / 3h** internationally (Stripe card), at `https://tik2text.com/#pricing`.

## Where this earns its place

TikTok and Douyin captions are frequently missing or Chinese-only, and a spoken transcript is what an operator needs to mine hooks, claims and product mentions. The catalog has YouTube transcript servers; this is the first surface for the short-video pair, with a no-account trial that is enough to test one clip before paying.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18 on protocol 2025-06-18; **4** tools.
- Driven: `get_quota` (no key - refused), `request_trial_key` (key issued), `transcribe_video` (no key - refused), `transcribe_video` with the trial key on one public TikTok URL (transcript returned).
- Repository: `github.com/chembohuang/tik2text-skill` (MIT); homepage `https://tik2text.com/#skill-mcp`.
- Issued from chatmcp/mcpso issue **#10170**, filed 2026-12-18.

## Frequently asked

### Is Tik2Text free?

A free trial key gives 3 minutes of transcription for 7 days, one per IP, with a site-wide daily cap. After that, prepaid time is sold in cards from ¥4.90 (China) or $1.19 (international) per 3 hours. The `initialize` and `tools/list` calls are keyless.

### Which links does it accept?

Public TikTok and Douyin video URLs, including a full Chinese Douyin share-copy string that contains the link. The tool description and the server instructions both name the two platforms.

### What happens on a long video?

The response carries `status='processing'` and a `job_id`; `get_transcribe_result` with that `job_id` and the same key returns the finished transcript.

### Does it return translations?

No. The tool returns the original spoken text, punctuated, with the title and author from the link.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december18-2026-midday)
