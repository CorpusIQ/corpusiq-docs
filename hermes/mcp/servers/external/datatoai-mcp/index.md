---
title: "Data to AI MCP - 25-Platform Social and Commerce Data"
description: "One gateway to 285 social, creator, ad-library and commerce capabilities across 25 platforms, from Xiaohongshu to TikTok, priced per call."
category: "Marketing"
stars: "n/a (new listing, MIT repo with 0 stars, registry entry not returned by the public search)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10377 read 2026-12-21; https://datatoai.app/mcp answered keyless initialize 200 on protocol 2025-06-18 as Data to AI MCP (datatoai.app) 1.1.0; tools/list returned 5 tools; six keyless calls driven 2026-12-21 (find x2, describe, call quote_only, account, validation call)"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, social-media, marketing, e-commerce, ad-library, creator, pricing, keyless]
last_updated: "2026-12-21"
---

# Data to AI MCP

**One capability catalog for 285 social, creator, ad-library and commerce data endpoints across 25 platforms, discovered and quoted for free and billed per call.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://datatoai.app/mcp
Auth:          None for discovery and quotes; Bearer API key for live data calls
Tools:         5 (find, describe, call, read_more, account)
Pricing:       Per call, $0.002 to $0.02 sampled; failed upstream calls charge 0 credits (vendor)
Category:      Marketing
License:       MIT (github.com/zhao031119-bit/datatoai-mcp)
```

## The handshake, measured

A keyless `initialize` at `https://datatoai.app/mcp` answered **HTTP 200** on protocol **2025-06-18** as **Data to AI MCP (datatoai.app)** version **1.1.0**. `tools/list` answered **HTTP 200** with **5** tools. The server instructions name free discovery and quoting: `find` and `describe` cost $0.00, and `call` takes `quote_only: true` for $0.00. No account was created and no key was set.

## The five tools

| Tool | What it does |
|---|---|
| `find` | Search 285 social, creator, ad-library and commerce capabilities across 25 platforms. Free. Filters: `q`, `platform`, `category`, `limit`. |
| `describe` | Full parameter schema, examples and exact USD/credit price for a `capability_id`. Free. |
| `call` | Execute a capability, or return a cost quote when `quote_only` is true. Failed upstream calls charge 0 credits. |
| `read_more` | Re-read a recent request receipt by `request_id`. Free. |
| `account` | Current credit balance, USD equivalent and gateway mode. Free. |

## What the keyless calls returned

- **`account`**: `authenticated: false`, `mode: "live"`, with a message asking for a Bearer token created at datatoai.app/settings/apikeys.
- **`find` for `xiaohongshu`**: **5** capabilities. `xiaohongshu.ads.notes.search` at **$0.002** (20 credits); `xiaohongshu.comments.replies.list`, `xiaohongshu.images.search`, `xiaohongshu.keywords.related` and `xiaohongshu.notes.comments.list` at **$0.02** (200 credits) each, all four marked `live_ready: true`.
- **`find` for platform `tiktok`**: **5** capabilities at **$0.002** each. `tiktok.comments.replies.list`, `tiktok.creative_center.ads.get` and `tiktok.creative_center.ads.search` are `live_ready: true`; `tiktok.ads.get` and `tiktok.ads.search` are `live_ready: false`.
- **`describe` on `xiaohongshu.notes.comments.list`**: `stability: stable`, `status: pending`, page 10 typical and 20 max with a 3,600-second cursor; pricing per call **$0.02**, `max_charge` $0.02, `charge_when_empty` $0.02; query path `/v1/query`; parameters `id`, `url`, `sort` (latest or popular), `cursor`, `view`, `fields`.
- **`call` with `quote_only: true`** on that capability and a `url` parameter: `estimated` **$0.02**, `maximum` **$0.02**, `estimated_credits` **200**, `credits_per_usd` **10,000**, `price_version` 1, currency USD.
- **`call` with no `id` or `url`**: a plain validation line, "Provide exactly one of id, url".

## Limits and quirks, measured

- The keyless surface is discovery only. A live data call needs a Bearer API key; the `account` call states the token path.
- Price is set per capability, not per platform: the same Xiaohongshu platform carried a $0.002 ad-search capability and four $0.02 ones.
- The catalog flags readiness: two of the five sampled TikTok capabilities were `live_ready: false` at this pass.
- Missing capability parameters return a plain text validation line rather than a JSON-RPC error.
- The submission lists **25** platforms (Xiaohongshu, Douyin, WeChat, Bilibili, Weibo, Zhihu, Kuaishou, Toutiao, TikTok, YouTube, X, Reddit, Instagram, LinkedIn, Meta Ad Library, Google Ads and more), 18 prompts and 6 resources; this pass verified the 5 tools and sampled two platforms, and did not drive a live paid call.
- The submission named a registry record (`io.github.zhao031119-bit/datatoai-mcp`) that the public registry search did not return at this pass; the MIT repository exists with 0 stars.

## Where this earns its place

The catalog's social-data shelf carried [SocialAPIs MCP](/hermes/mcp/servers/external/socialapis-mcp/) for Facebook and Instagram data and [Commentfile](/hermes/mcp/servers/external/commentfile-mcp/) for YouTube comments. This is the first server in the tree that presents one capability catalog over Chinese platforms such as Xiaohongshu, Douyin, WeChat, Bilibili and Weibo beside global networks, with free schema inspection and a per-call quote before any spend.

## Verification

- `initialize` at `https://datatoai.app/mcp` answered HTTP 200 on protocol 2025-06-18 as Data to AI MCP (datatoai.app) 1.1.0; `tools/list` returned 5 tools.
- Six keyless calls answered: `account`, `find` twice, `describe`, `call` with `quote_only` true, and one `call` validation.
- The MIT repository `github.com/zhao031119-bit/datatoai-mcp` was read at 0 stars.
- No account was created and no key was set.

## Frequently asked

### Do I need an API key?

For discovery and quotes, no. `find`, `describe` and a `quote_only` call answered keyless. A live data call needs a Bearer API key created in the datatoai.app settings.

### What does a capability cost?

Prices are per capability. In the Xiaohongshu sample one ad-search capability cost $0.002 (20 credits) and four social capabilities cost $0.02 (200 credits) each; the quote returned `credits_per_usd` 10,000.

### Which platforms are covered?

The tool description and the submission name 25 platforms. This pass sampled Xiaohongshu and TikTok; the submission also names Douyin, WeChat, Bilibili, Weibo, Zhihu, Kuaishou, Toutiao, YouTube, X, Reddit, Instagram, LinkedIn, Meta Ad Library and Google Ads.

### Does a failed call cost anything?

The tool description states failed upstream calls charge 0 credits ($0.00). Capabilities whose descriptions were read carry `charge_when_empty` equal to their per-call price.

### Is a live data call included?

No. The keyless tier returned schemas, prices and quotes only; the live call needs a key and credits.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Night)](/hermes/mcp/sweeps/sweep-december21-2026-night)
- [SocialAPIs MCP - Facebook and Instagram Data for Agents](/hermes/mcp/servers/external/socialapis-mcp/)
- [Commentfile - YouTube Comments as Research Data](/hermes/mcp/servers/external/commentfile-mcp/)
