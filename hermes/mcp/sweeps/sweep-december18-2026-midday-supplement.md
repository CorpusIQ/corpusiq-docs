---
title: "MCP Server Discovery - December 18, 2026 (Midday Supplement)"
description: "Midday supplement: flat directory, same 37 feed slugs, one queue filing, and a podcast hosting guide for Listenbox."
category: "Research"
added: 2026-12-18
source: "mcpservers.org /sitemap.xml index read 2026-12-18 at 18:01Z naming twenty-one maps; its nineteen server-bearing maps read the same minute and diffed against the 33,278-key capture written 2026-12-18 at 17:01Z; mcp.so /feed read at 18:01Z at 150,650 bytes; chatmcp/mcpso issue #10174 read with its body in one authenticated call; https://mcp.listenbox.app/mcp initialized and listed keylessly and its OAuth documents read on 2026-12-18"
tags: [mcp, discovery, sweep, midday-supplement, podcast, hosting, rss, oauth]
last_updated: "2026-12-18"
---

# MCP Server Discovery - December 18, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. The directory came back flat to the key, the feed served the same thirty-seven slugs, and the single queue filing carried the catalog's first podcast hosting server, behind an OAuth 2.1 grant.**

```
Window:        2026-12-18T17:01Z (10:01 MST midday capture) to 2026-12-18T18:01Z (11:01 MST supplement), about one hour
Canonical:     21 maps named, 19 server-bearing all 200; 48,687 raw <loc> (shards 48,416 + priority 256 + remote 15; 48,672 under /servers/)
Key set:       33,278 locale- and fragment-normalised keys on both bases = 0 additions, 0 removals
Stamps:        22,894 distinct lastmod stamps over the 17 shards; 0 rows at or after the 17:01Z cutoff (newest 2026-12-18T15:16:39Z)
Feed:          200 at 150,650 bytes, 37 anchors over 37 distinct slugs (34 servers, 3 agents), 30 stamps, 0 in, 0 out
Queue:         #10174, 1 filing, body read in one authenticated call
Shipped:       1 server with a guide
```

## The directory: flat on every count

`/sitemap.xml` named **21** maps, of which **19** are server-bearing: seventeen numbered shards, `priority-servers.xml` and `remote-mcp-servers.xml`. All answered **200**. Every per-map count is identical to the 10:01 MST midday capture: **48,416** raw `<loc>` across the seventeen shards, **256** in the priority map and **15** in the remote map, **48,687** total with **48,672** under `/servers/` (the remote map's 15 rows are not server paths). The locale- and fragment-normalised key set read **33,278 on both bases**, **0 additions and 0 removals**. A `lastmod` scan over the seventeen shards returned **0** rows at or after the **17:01Z** cutoff; the newest stamp is **2026-12-18T15:16:39Z**.

## The feed: the same thirty-seven slugs

mcp.so `/feed` answered **200** at **150,650 bytes**, with **37** card links over **37** distinct slugs (**34** `/servers/` and **3** `/agents/`) and **30** stamps. Against the stored 10:01 MST capture, the slug set is identical: **0** new and **0** rotated off; the byte count moved 78 on the same set.

## The queue: one filing

The queue ran **#10174**, one filing, body read in one authenticated call.

- **Listenbox** (`#10174`, `meoyawn`, 2026-12-18T17:15:32Z) - shipped, see below.

## Shipped: Listenbox, podcast hosting behind OAuth 2.1

[Listenbox MCP](/hermes/mcp/servers/external/listenbox-mcp/) answered keyless `initialize` **200** on protocol **2025-06-18** as **listenbox 1.0.2**, matching the registry's `isLatest`; `tools/list` returned **29** tools. An unauthenticated `tools/call` on `auth_status` answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.listenbox.app/.well-known/oauth-protected-resource", scope="listenbox:read listenbox:write"`. The protected-resource document at the bare route answered **200** (`resource` `https://mcp.listenbox.app/mcp`, authorization server `https://web.listenbox.app`, the same two scopes); the `/mcp`-suffixed well-known route answered **404**. The authorization-server document on `https://web.listenbox.app` answered **200** with `authorization_endpoint` `/oauth/authorize`, `token_endpoint` `/oauth/token`, `registration_endpoint` `/oauth/register`, PKCE **S256** only, and `authorization_code` plus `refresh_token`. Twelve tools are read-only, seventeen write, and fifteen carry `destructiveHint: true`; deletions and RSS imports return a run ID whose status tool reports progress. The server's instructions string says YouTube imports run only in the Listenbox desktop app, never through these tools, and that `episodes_upload_link` opens the dashboard upload page because media never passes through MCP. Plans on the vendor page: audio **$19**, **$49** and **$99** a month, HD video **$39**, **$119** and **$249**, 4K **$79**, **$249** and **$499**, with a 30-day refund. Registry `app.listenbox/mcp` 1.0.2 `isLatest`, published 2026-12-18T14:05:23Z; repository `github.com/listenbox/client` (GPL-3.0).

## Listings

CorpusIQ's own presence was re-measured one hour ago by the midday sweep and is unchanged; it was not re-probed this pass.

## External catalog

One guide added at this pass, taking the external catalog to **1,489** guide directories and the `hermes/mcp` Markdown total to **2,058**.
