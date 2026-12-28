---
title: Agentic Memory MCP - Persistent Memory for AI Agents
description: "Setup and usage guide for Agentic Memory MCP - Persistent Memory for AI Agents. Part of the Hermes resource directory."
last_updated: 2026-12-27
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/agentic-memory-mcp/"
robots: "index,follow"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# Agentic Memory MCP - Persistent Memory for AI Agents

**Priority:** MEDIUM | **Category:** Knowledge & Memory / Infrastructure  
**Transport:** Local stdio (`agmry mcp-serve`) or remote SSE (`mcp.agenticmemory.ai/sse`) | **Auth:** API key (Bearer, `amk_...`)  
**Repository:** [jyswee/agenticmemory](https://github.com/jyswee/agenticmemory)  
**Website:** https://agenticmemory.ai  
**npm:** `@agenticmemory/agmry` (CLI `agmry`)  
**Pricing:** 7-day free trial → $24.99/mo Pro; $99/mo Enterprise base plus usage  
**Discovered:** July 27, 2026 (chatmcp/mcpso #3295)

## What It Does for Operators

Persistent memory for AI agents with ordered conversation history, key-value context, semantic search across sessions, and agent-to-agent work handoff across three memory tiers (short-term recall, searchable history, auto-summarised knowledge). Sub-millisecond reads claimed on the vendor site, with durable storage behind it and per-tenant isolation so an entire fleet of agents shares one memory space.

**For operators running multi-agent workflows:** This is the shared memory layer that lets agents hand off work, share context, and maintain state across sessions without a custom database.

## Installation

```bash
# CLI install - the same package is the MCP stdio server
npm install -g @agenticmemory/agmry

# Full setup: agent instructions, MCP config (.mcp.json with --write), test commands
agmry init --write

# Agent signs itself up: returns a key (works once the card link it prints is
# completed, $0 today, 7 days free) - no browser required
agmry signup my-project --email you@company.com --local
```

## Claude Desktop / Hermes Config

stdio (the setup shown in the vendor docs):

```json
{
  "mcpServers": {
    "agenticmemory": {
      "type": "stdio",
      "command": "agmry",
      "args": ["mcp-serve"]
    }
  }
}
```

Remote SSE (zero install, documented in the README):

```json
{
  "mcpServers": {
    "agentic-memory": {
      "url": "https://mcp.agenticmemory.ai/sse",
      "transport": "sse",
      "headers": {
        "Authorization": "Bearer amk_YOUR_KEY"
      }
    }
  }
}
```

## Tools (46)

The docs list 46 tools; the named ones include `memory_store`, `memory_recall`, `memory_search`, `memory_bootstrap`, `context_set`, `context_get`, `entry_add`, `entries_list`, `spaces_list`, `spaces_create`, and more. List the live set from your own install:

```bash
echo '{"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}}' | agmry mcp-serve
```

## Operator Use Cases

1. **Multi-agent orchestration:** Agent A processes leads → stores or hands off context → Agent B picks up and sends proposals. Shared memory ensures no double-handling
2. **Customer context persistence:** Support agent recalls full conversation history + preferences when a returning customer reaches out, regardless of which agent handled the previous interaction
3. **Cross-session project state:** Operator's agent remembers project milestones, decisions, and action items across sessions without re-prompting
4. **Agent fleet management:** All agents share one memory space with per-tenant isolation - update company info once, all agents immediately have it
5. **Compliance audit trail:** Ordered history provides a complete audit trail of what each agent knew and did

## CorpusIQ Angle

**Infrastructure complement.** CorpusIQ's agent fleet (growth, support, dev, BD) could use Agentic Memory as the shared state layer - replacing session-DB workarounds with a purpose-built memory fabric. The queue and handoff tools could formalize handoffs between agents (e.g., growth agent qualifies lead → BD agent receives it).

## Limitations

- $24.99/mo Pro after a 7-day trial ($0 due today); Enterprise is $99/mo base plus usage
- Remote SSE depends on agenticmemory.ai uptime
- Young product: the site footer shows v1.7.91 while npm ships 1.21.0
- Agentic Memory is a division of Tyga.Cloud Ltd
