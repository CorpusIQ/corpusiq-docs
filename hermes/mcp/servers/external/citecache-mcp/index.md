---
title: "Citecache MCP - Graded, Sourced Evidence Briefs"
description: "Five keyless tools that search a cache of sourced, graded and dated evidence briefs before an agent runs its own web search."
category: "Content & Research"
stars: "listing via chatmcp/mcpso issue #10012 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #10012 (Citecache, December 16, 2026 evening sweep); https://citecache.com/mcp initialized and driven keylessly on 2026-12-16 with tools/list and ten tools/call requests; https://citecache.com/pricing read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, research, evidence, citations, keyless]
last_updated: "2026-12-16"
---

# Citecache MCP

**Not every question needs ten fresh web searches. Citecache keeps a cache of research briefs for AI agents: each one graded, dated and cited, with a consensus standing and a confidence level, returned as structured claims an agent can quote instead of re-deriving them.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://citecache.com/mcp
Auth:          none for summary briefs (anonymous 20 calls a day per IP);
               a free key raises that to 50 a day, full briefs on the planned Pro tier
Tools:         5 (search_evidence, get_evidence, list_evidence, get_research_status, request_research)
Protocol:      2025-06-18 at initialize
Server:        citecache 0.1.0 (title Citecache)
Category:      Content & Research
```

## The handshake, measured

`initialize` answered **200** keylessly and stateless, with no session id, as **citecache 0.1.0** on protocol **2025-06-18**. `tools/list` returned **5** tools with JSON schemas. The server instructions state the contract the caller is held to: call `search_evidence` first, then `get_evidence` for the best id, never present a stale or missing brief as current, and never invent citations beyond the returned sources.

## Five tools

| Tool | What it needs | What it returns |
|---|---|---|
| `search_evidence` | `query` (optional `limit`, `max_age_days`) | Matching brief ids with one-line summaries, standing, confidence, sources count and top claims |
| `get_evidence` | `id` (optional `max_chars`, `format`) | One brief: summary, verdict, freshness, standing, confidence, key claims and sources |
| `list_evidence` | optional `family`, `standing`, `max_age_days`, `limit`, `cursor` | A browse list of brief ids with standing, confidence, age and source count |
| `get_research_status` | `query_norm` or `query` | The queue status of a requested topic, with its count and first and last timestamps |
| `request_research` | `query` (optional `context`) | Records a request for a new or refreshed brief |

## What it returned, driven

**Browse.** `list_evidence` with `limit` 10 returned 10 briefs, every one stamped `as_of` **2026-12-16**, `age_days` **1**, `stale: false`, with source counts between **3** and **11**. The topics sit in the AI and agent space: shared knowledge services for AI agents, agent memory architectures, AI investment and data center capex, AI pair programming and junior developer learning, AMD MI300X against NVIDIA H100, and backdoors and sleeper agents in LLMs. `list_evidence` with `standing: "refuted"` returned five refuted briefs and a `next_cursor`, led by benchmark contamination in LLM evaluation (**9** sources).

**Search.** `search_evidence` on `agent memory` returned **2** hits, led by a brief on Product Hunt knowledge services for AI agents, `standing: "unclear"`, `confidence: "low"`, **3** sources and three top claims. `search_evidence` on `intermittent fasting` returned `hits: []` with `miss: true` and a `queued` block: status `queued`, `query_norm` `intermittent fasting`, `times_requested` **1**, reason `miss`. The response note says to fall back to the caller's own search and tell the user the evidence is not cached.

**A full brief.** `get_evidence` on `ai-code-assistants-security-vulnerabilities` returned the title *Do AI coding assistants make code less secure?*, a three-part verdict (`solid`, `contested`, `unknown`), `standing: "contested"`, `confidence: "medium"`, `sources_count` **3**, `grade_version` **1.0** and `review_status: "machine_extracted"`. The `solid` line cites IEEE S&P 2022 (about **40%** of the **1,689** Copilot programs completed in **89** CWE-oriented scenarios were vulnerable); the `contested` line sets CCS 2023 against USENIX Security 2023; the `unknown` line notes every study here used 2021-2022 models. Two key claims carried a `peer_reviewed` evidence kind and the three sources resolved to DOI links (`10.1109/sp46214.2022.9833571`, `10.1145/3576915.3623157`). The free response carried an `upgrade` note: full briefs, all claims, counterpoints, non-consensus and POCs need an API key.

**A miss, followed up.** Because the query was queued automatically, `get_research_status` on `intermittent fasting` returned `found: true`, `status: "queued"`, `count` **2**, and the first and last timestamps of the two misses; a second identical miss incremented `times_requested` from 1 to 2.

## Limits, measured

- **A proof of concept, in the vendor's own words.** The pricing page states that paid plans are not open, the company is not registered and no payment is taken; briefs marked `seed` were written by hand on **2026-12-16** for the POC, and grades are machine-extracted, not a systematic review.
- **Free summaries are short.** The anonymous tier returns 20 calls a day per IP and summary briefs limited to 2 claims; full briefs need a key (planned Pro at 9 EUR a month for 10,000 calls a day, planned, not offered).
- **The cache is narrow and young.** The browse list read on 2026-12-16 was dominated by AI and agent topics, all one day old; a question outside that set misses and is queued rather than answered.
- **A miss writes.** `search_evidence` queues the missed query on its own, and `request_research` is the explicit version of that write.
- **Staleness is a field, not a refusal.** Freshness carries `as_of`, `age_days`, `ttl_days` (180 on the brief read) and `stale`; the caller is instructed not to present a stale brief as current.
- **The benchmark is the vendor's estimate.** The homepage quotes 1,697 tokens and about 4.3 s against about 19,420 tokens and about 12.2 s for a classic web search, labelled an estimate.

## Where this earns its place

The catalog already tracks who cites a brand in AI answers ([Cite42 MCP](/hermes/mcp/servers/external/cite42-mcp/), [CiteRank MCP](/hermes/mcp/servers/external/citerank-mcp/), [CitedBy MCP](/hermes/mcp/servers/external/citedby-mcp/)) and evidence-backed company facts ([Factanker MCP](/hermes/mcp/servers/external/factanker-mcp/)). Citecache is a different object: a pre-written, graded, sourced brief on a question, returned as structured claims with peer-review status and a consensus standing, before the agent searches. It is the first guide for an evidence-brief cache, and the miss path is as notable as the hit path: a missing topic is queued and can be tracked through `get_research_status`.

## Frequently asked

### Do I need an API key?

No for the handshake, `tools/list`, search, browse and summary briefs. The anonymous tier is 20 calls a day per IP; a free key raises the daily limit to 50; full briefs are on the planned paid tiers.

### What happens when a topic is missing?

`search_evidence` returns `miss: true` with a `queued` record and a note to fall back to your own search. `get_research_status` shows the queue entry, its count, and its first and last timestamps.

### Are the briefs peer reviewed?

Each claim carries its own evidence kind and peer-review status, and the brief reports `review_status: "machine_extracted"`. The pricing page states that grades are machine-extracted, not a systematic review, and that the seed briefs were written by hand for the POC.

### What standings does a brief carry?

The browse list was seen carrying `unclear`, `emerging`, `contested` and `refuted`; `get_evidence` returns a `solid`, `contested` and `unknown` verdict per brief.

### How do I connect it?

```json
{
  "mcpServers": {
    "citecache": {
      "url": "https://citecache.com/mcp"
    }
  }
}
```

No header or OAuth step is required for the free tier.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [CitedBy MCP - Whether AI Assistants Can Find and Cite a Page](/hermes/mcp/servers/external/citedby-mcp/)
- [Factanker MCP - Evidence-Backed Company and Bank Facts](/hermes/mcp/servers/external/factanker-mcp/)
- [MCP Server Discovery - December 16, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december16-2026-evening)
