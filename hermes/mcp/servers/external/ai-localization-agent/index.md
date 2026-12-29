---
title: "AI Localization Agent MCP - Integration Guide"
description: "Connect AI agents to l10n.dev's localization platform. Stop wasting AI tokens on translation workflows."
category: mcp
tags: [mcp-server, localization, translation, i18n, l10n-dev]
last_updated: 2026-12-29
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/ai-localization-agent/"
robots: "index,follow"

---

# AI Localization Agent MCP - Integration Guide

**Provider:** l10n.dev
**GitHub:** 4 stars
**Category:** AI & Agents - Localization
**Listing:** mcp.so (July 13, 2026)

## Overview

The AI Localization Agent MCP server connects AI agents to l10n.dev's localization platform. Designed to solve the problem of AI token waste in localization workflows - instead of sending entire documents through LLM context windows for translation, this MCP routes localization tasks through dedicated translation infrastructure.

## Why This Matters for Operators

- **Token cost reduction:** Stop burning expensive LLM tokens on repetitive translation tasks
- **Consistency:** Dedicated localization engine maintains terminology and style guides across translations
- **Workflow integration:** AI agents can trigger localization as part of content pipelines without manual handoffs

## Installation

```bash
npx -y ai-l10n-mcp
```

Requires an API key from l10n.dev/ws/keys (new accounts get a 3-day trial with 10,000 characters), passed as `L10N_API_KEY` or stored once with the `l10n_set_api_key` tool.

Or add to your MCP client configuration:

```json
{
  "mcpServers": {
    "l10n": {
      "command": "npx",
      "args": ["-y", "ai-l10n-mcp"],
      "env": { "L10N_API_KEY": "your-api-key-here" }
    }
  }
}
```

## Available Tools

The server ships 16 tools, all prefixed `l10n_`, in three groups:

- **Translation:** `l10n_translate_file` (format-safe translation to one or more languages, incremental mode, optional glossary generation) and `l10n_detect_project_structure`
- **Linguistic instructions:** `l10n_list_instructions`, `l10n_create_instruction`, `l10n_update_instruction`, `l10n_delete_instruction`
- **Glossary and account:** `l10n_list_glossaries`, `l10n_get_glossary`, `l10n_create_glossary`, `l10n_update_glossary`, `l10n_delete_glossary`, `l10n_add_glossary_entry`, `l10n_delete_glossary_entry`, `l10n_get_balance`, `l10n_set_api_key`, `l10n_get_api_key_status`

It also ships two prompts, `l10n_project_setup` and `l10n_setup_automation`, and covers 165 languages with JSON, JSONC, Flutter ARB, YAML, PO and XLIFF formats validated server-side.

## Use Cases

1. **Content Operations:** Automatically translate blog posts, documentation, and marketing copy as part of CI/CD pipelines
2. **E-commerce:** Localize product descriptions, checkout flows, and customer communications across markets
3. **Customer Support:** Route support responses through localization for multi-language teams

## Complementary to CorpusIQ

CorpusIQ provides business data connectors (QuickBooks, Shopify, Stripe, etc.). AI Localization Agent adds the translation layer - operators can pull data through CorpusIQ, analyze it, and then localize insights/reports through this MCP.

## Status

⚠️ **New listing (July 13, 2026)** - the npm package is at v1.3.0 and the upstream repo was active through December 2026. Needs a paid l10n.dev plan after the 3-day trial.
