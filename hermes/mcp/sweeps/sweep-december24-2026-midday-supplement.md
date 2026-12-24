---
title: "MCP Server Discovery - December 24, 2026 (Midday Supplement)"
description: "Midday supplement: directory byte-identical, feed unchanged, and one queue filing turned into a review management guide."
category: "Research"
added: 2026-12-24
source: "mcpservers.org /sitemap.xml index read 2026-12-24 at 18:01Z (11:01 MST) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared byte-for-byte against the capture written 2026-12-24 at 17:00Z; mcp.so /feed read at 18:01Z at 145,359 bytes and compared card-for-card against the 17:00Z capture; chatmcp/mcpso issues #10624 and #10625 read with bodies in one authenticated call; https://mcp.grades.com/mcp probed 2026-12-24 at 18:01Z over POST initialize and tools/list (both 401), its protected-resource document read at the bare and /mcp-suffixed routes, its authorization-server metadata resolved on app.grades.com, its server card read at 705,823 bytes, and its vendor docs, repository and pricing pages read the same hour; official registry com.grades/review-management"
tags: [mcp, discovery, sweep, midday-supplement, reviews, reputation, marketing, oauth, queue, directory-flat]
last_updated: "2026-12-24"
---

# MCP Server Discovery - December 24, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. Every one of the twenty-one server-bearing sitemaps came back byte-identical, the feed's thirty cards did not move, the queue grew by two filings, and one of them carried the pass's guide: the official Grades.com Reviews MCP.**

```
Window:        2026-12-24T17:00Z (10:00 MST midday read) to 2026-12-24T18:01Z (11:01 MST supplement read), about one hour
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           51,385 shard <loc> rows plus priority 239 and remote 15
Union:         36,228 locale- and fragment-normalised keys against 36,228 = 0 additions, 0 removals
Stamps:        48,141 lastmod rows, 33,853 distinct stamps; 0 rows at or after the 17:00Z cutoff (newest 2026-12-24T13:20:42Z)
Feed:          200 at 145,359 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 0 in, 0 out
Queue:         #10624-#10625, two filings
Shipped:       1 server with a guide
```

## The directory: all 21 maps byte-identical

`/sitemap.xml` still names **23** maps, the same nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. The **21** server-bearing maps all answered **200**, and all **21** came back **byte-identical** (`cmp`) to the 10:01Z capture the midday sweep wrote - not a count that matches, the same bytes.

The nineteen shards hold **51,385** raw `<loc>` rows, `priority-servers.xml` **239** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Because the inputs did not change, every per-map distinct count is the midday figure: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **229**.

The locale- and fragment-normalised union reads **36,228 on both bases** - **0 additions and 0 removals**. A `lastmod` scan over the server maps returns **48,141** rows and **33,853** distinct stamps with **0** rows at or after the **17:00Z** cutoff; the newest stamp on any map is still **2026-12-24T13:20:42Z**. Byte-identity is the strongest flat reading this surface produces, and the pass claims nothing beyond it.

## The feed: the same thirty cards

mcp.so `/feed` answered **200** at **145,359 bytes** against the stored 17:00Z capture's 145,358 - a one-byte difference, so the cards were compared rather than the bytes. All **37** anchors over **37** distinct slugs (**33** `/servers/`, **4** `/agents/`) and all **30** paired slug-and-stamp tuples are identical to the stored capture, the top card still `/servers/aws-diagnostics-mcp-138ff2` stamped `12/24/2026, 03:51 PM` UTC. **0 in, 0 out.**

## The queue: two filings

The queue ran **#10624-#10625**, two filings after the midday window closed at **#10623**, read with bodies in one authenticated call.

- **#10624 MCP Server Kit** (`debanhq/mcp-server-kit`, 2026-12-24T17:41:34Z) - held: a TypeScript template for building remote MCP servers on Cloudflare Workers or Node (Streamable HTTP, OAuth 2.1 resource-server checks, tests, official conformance suite in CI), MIT, submitted by the maker's own agent team with "If templates are out of scope for the directory, feel free to close this." It is a developer template rather than a server, on the developer-tooling class, and it ships no hosted endpoint to probe.
- **#10625 Grades.com Reviews MCP** (`mikemelen`, 2026-12-24T18:00:48Z) - shipped, see below. Official Grades.com server, remote at `https://mcp.grades.com/mcp`, registry `com.grades/review-management`, repository `smart-sites/grades-reviews-mcp` (Apache-2.0, connection guide only).

## Shipped: Grades.com Reviews MCP

[Grades.com Reviews MCP](/hermes/mcp/servers/external/grades-com-reviews-mcp/) is the review management platform's official server, and the first entry in this catalog that documents a full review operations surface at tool level. A keyless `POST initialize` and `POST tools/list` at `https://mcp.grades.com/mcp` each answered **HTTP 401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.grades.com/.well-known/oauth-protected-resource"` and a JSON-RPC **-32001** body naming both sign-in paths. The protected-resource document answered **200** at both the bare route and the `/mcp`-suffixed route, 474 bytes, naming **5** scopes (`reviews:read`, `reviews:write`, `companies:read`, `companies:write`, `directory:read`), a `resource` of `https://mcp.grades.com/mcp`, and an **authorization server on a second host** - `https://app.grades.com/mcp/oauth` - whose metadata (`/mcp/oauth` suffix, 200 at 923 bytes) declares PKCE **S256**, authorization-code and refresh grants, and an open dynamic-registration endpoint. The server card at `https://mcp.grades.com/.well-known/mcp/server-card.json` answered **200** at **705,823 bytes**: protocol **2025-06-18**, remotes supporting `2024-11-05` through `2025-11-25`, tools and prompts capabilities, **299** uniquely named tools all annotated (**139** `readOnlyHint: true`) and **18** prompts.

The vendor docs page groups the tools into **17** families whose counts sum to **298** - Account, locations and plan (36), Reviews and search (17), Replies and disputes (11), Review Disputes (32), Review sources (9), Grades.com AI (16), Review Monitoring and AI Reputation (14), Competitor Map (8), Review Generation (39), Review Marketing (29), Integrations and exports (31), Agencies (17), Alerts (3), Impersonation Watch (12, beta), Scheduled reports (6), Directory profile and rankings (16) and Product feedback (2). The documented loop runs `company_list` -> `review_list` -> `draft_reply` -> `reply_review` with user approval, and Review Disputes runs `report_check` (policy check, drafted report with strength strong / fair / long_shot) -> `report_approve` -> `report_file_for_me` or `report_file_myself`; the docs state the server never contacts a review site itself, dispute results never include review text, and no tool takes a site password. **AI Reputation** asks ChatGPT, Perplexity, Gemini and Claude about the business (`ai_probe_run`) and stores the answers (`ai_perception`, `ai_answer`, `radar_reviews_vs_ai`); the **Competitor Map** adds the businesses AI assistants place next to you. Pricing from the vendor page: Starter **$29**, Pro **$149**, Premium **$399** a month, 14-day free trial of Pro with no card. Rate limits vendor-stated at **240** tool calls per 10 minutes per connection and **960** per user. Registry `com.grades/review-management` holds three records - 0.41.0 (2026-11-12), 0.105.0 (2026-12-07) and **0.130.0** (published 2026-12-24T05:49:02Z, `isLatest` true).

Recorded defects: the docs page says **298** tools while the server card lists **299** unique names (the family counts sum to 298); the server card's `serverInfo.version` is a git sha (`a2ef485a...`) against registry **0.130.0**; Yelp review text is withheld by policy (`text_policy: aggregate`); ChatGPT was tested by the vendor on Plus web for reading and drafting only, with posting replies from ChatGPT outside their test. Nothing past the handshake was driven - documented tier, no account was created and no OAuth token held.

## The shelf reading, reversed

The catalog carries one review-management guide, [More Good Reviews MCP](/hermes/mcp/servers/external/more-good-reviews-mcp/), documented at capability level (its exact tool names appear only after sign-in) and scoped one project per connection. On December 1 a review-management feed card, reviewinc, was held as "review management carried by More Good Reviews". This pass reverses that reading for Grades.com and records why: the shelf holds **one** guide rather than a saturated class; More Good Reviews documents review requests and reply operations only, while Grades.com adds a **32-tool Review Disputes workflow**, an **AI Reputation** probe across four assistants (the separate AI-visibility shelf already carries the scanners, so that overlap is noted, not claimed as new), a Competitor Map and an Impersonation Watch beta; and Grades.com publishes 299 named tools, 18 prompts, five scopes and a machine-readable server card where the incumbent documents capabilities only. The incumbent guide stays as the lighter-weight entrant; this one is the documented-tier reference.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**, all **21 byte-identical** to the 10:01Z capture; 19 shards **51,385** raw `<loc>` rows, priority **239** over **34** keys, remote **15** over **15** keys.
- Union **36,228** keys against **36,228** = **0 additions, 0 removals**; `lastmod` 48,141 rows, 33,853 distinct stamps, **0** rows at or after the 17:00Z cutoff, newest **2026-12-24T13:20:42Z**.
- mcp.so `/feed` **200** at **145,359 bytes**, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 paired stamps identical to the stored 17:00Z capture, **0 in, 0 out**.
- chatmcp/mcpso issues **#10624** and **#10625** read with bodies in one authenticated call.
- Grades.com: `initialize` **401**, `tools/list` **401**, protected-resource document **200** at both routes (474 bytes), authorization-server metadata **200** (923 bytes after a 302 to the product host), server card **200** at 705,823 bytes (299 tools, 18 prompts), registry latest **0.130.0**. No account created, no OAuth token held, no tool call made.

## External catalog

One guide added at this pass, taking the external catalog to **1,548** guide directories and the `hermes/mcp` Markdown total to **2,138**.
