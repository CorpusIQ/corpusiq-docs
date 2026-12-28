---
title: "AI Consensus Connector - CorpusIQ Docs"
description: "Setup and usage guide for AI Consensus Connector. Part of the Hermes resource directory. URL: https://mcpservers.org/servers/thestevenjohnstone/ai-consensu."
last_updated: "2026-12-28"
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/ai-consensus-mcp/"
robots: "index,follow"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# AI Consensus Connector

**URL:** https://mcpservers.org/servers/thestevenjohnstone/ai-consensus-connector
**Repository:** https://github.com/TheStevenJohnstone/ai-consensus-connector (MIT, open-source client)
**Hosted service:** https://ai-consensus.ai
**Category:** AI / Aggregator
**Priority:** MEDIUM

## What It Does for Operators

Connector for aggregating responses across multiple AI models. AI Consensus runs a prompt through Claude, GPT and Gemini, which answer independently and then critique each other, returning one consolidated recommendation plus the strongest dissent. Useful for decision validation, fact-checking, and reducing single-model bias.

## Key Tools

| Tool | Description |
|------|-------------|
| `consult_ai_consensus` | Route a decision or task through the panel and wait for the result (a few minutes) |
| `start_ai_consensus` | Fire-and-forget start of a run |
| `get_ai_consensus_result` | Collect the result of a run started earlier |
| `check_ai_consensus_connection` | Zero-cost setup check: reachability, key accepted, provider keys present |
| `cancel_ai_consensus_run` | Stop a run |

## Installation

```bash
claude mcp add ai-consensus --scope user \
  --env AI_CONSENSUS_API_KEY=aic_live_your_key_here \
  -- npx -y ai-consensus-connector
```

The connector is a stdio server; an API key is created at ai-consensus.ai under Developer API. Cursor and other clients use the same `npx -y ai-consensus-connector` command with `AI_CONSENSUS_API_KEY` in the env block.

## Operator Use Cases

1. **Decision validation** - verify AI-generated recommendations across models
2. **Fact-checking** - cross-reference factual claims
3. **Content review** - multi-model review of generated content
4. **Bias reduction** - reduce single-model bias in analysis

## CorpusIQ Angle

For operators who use AI for critical business decisions, consensus-based validation reduces risk. Complements CorpusIQ's multi-model routing capabilities.

## Limitations

- Requires an AI Consensus API key (paid hosted service); the MIT license covers the connector code only
- A run takes a few minutes, and on the bring-your-own-keys plan the vendor estimates roughly $0.40 to $1 of your own provider tokens
- The deliberation engine runs on the vendor's servers and is not part of the repository
- New project (July 2026), no stars on the repository
- The free tier is 2 text-only runs, expiring after 14 days

---
**Discovered:** July 24, 2026 via mcpservers.org /all page
**Status:** GitHub repository identified (TheStevenJohnstone/ai-consensus-connector, MIT); tools and setup verified against the repo README on 2026-12-28
