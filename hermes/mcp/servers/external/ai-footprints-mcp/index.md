---
title: "ai-footprints-mcp - Agent-First Bookmark & Knowledge"
description: "Let AI agents manage your digital footprints - bookmarks, reading history, and knowledge trails. Chinese (AI 足迹) + English."
source: github.com/Piccolo123/url-manager-mcp
stars: 0
language: Python
transport: stdio
category: Knowledge & Memory
last_updated: 2026-12-29
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/ai-footprints-mcp/"
robots: "index,follow"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# ai-footprints-mcp - Agent-First Bookmark Manager

**AI 足迹 (AI Footprints) MCP Server**, published as **URL Manager MCP** (`Piccolo123/url-manager-mcp`, PyPI `url-manager-mcp` v1.0.2) - 21 tools for saving, organizing, searching and sharing web links as footprints, with categories, tags, full-text search, batch edits and shared team categories. Bilingual (Chinese + English).

## Installation

```bash
uvx url-manager-mcp   # or: pip install url-manager-mcp
```

## Config

```json
{
  "mcpServers": {
    "url-manager": {
      "command": "uvx",
      "args": ["url-manager-mcp"],
      "env": { "FOOTPRINTS_ENDPOINT": "https://ai.ocean94.com" }
    }
  }
}
```

## Key Tools

| Tool | Description |
|------|-------------|
| `add_footprint` | Save a link with title, notes, category ids and tags |
| `search_footprints` | Full-text search across titles, descriptions and URLs |
| `list_footprints` | List saved footprints by category |
| `create_shared_category` | Shared category (cocreate or read-only subscribe) with invite links |
| `agent_register` | Create the account on first use; the token is auto-applied |
| `agent_magic_link` | Generate a 30-day card-view link for the collection |

No API key: the agent registers itself on first use (`agent_register`, once only) and stores the token.

## Operator Use Cases

- Research-heavy operators: let your AI agent save and organize discoveries
- Knowledge workers: build a searchable trail of everything you've read/learned
- Teams: share digital footprints across the team's AI agents
