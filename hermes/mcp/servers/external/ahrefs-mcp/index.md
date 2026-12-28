---
title: Ahrefs MCP Server ★★★ Official
description: "Setup and usage guide for Ahrefs MCP Server ★★★ Official. Part of the Hermes resource directory. Source: mcpservers.org Last updated: July 26, 2026 (evenin."
last_updated: "2026-12-28"
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/ahrefs-mcp/"
robots: "index,follow"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# Ahrefs MCP Server ★★★ Official

**Source:** mcpservers.org · **Re-verified:** December 28, 2026 against docs.ahrefs.com  
**Website:** [ahrefs.com](https://ahrefs.com)  
**Endpoint:** `https://api.ahrefs.com/mcp/mcp` (Streamable HTTP)  
**Auth:** Ahrefs account on Lite or higher, OAuth consent on connect  
**Category:** SEO / Marketing Analytics

---

## Overview

The **official Ahrefs MCP server** connects AI agents to Ahrefs' industry-leading SEO data - backlinks, domain ratings, keyword research, competitor analysis, and site health. Agents can enrich their responses with real Ahrefs data, pulling from Ahrefs' web-scale index of backlinks, keywords, and traffic estimates.

This is the first major SEO platform to ship an official MCP server, bringing AI-assisted SEO workflows to operators who use Ahrefs for growth and competitive intelligence.

## Key Capabilities

The server advertises tools grouped by Ahrefs product area. A `tools` query parameter limits which groups are offered, which helps clients that cap how many tools a server may list - separate several with commas, e.g. `https://api.ahrefs.com/mcp/mcp?tools=site-explorer-overview,brand-radar-entities`. Omit it and all tools are advertised. Documented groups:

- **`site-explorer-overview`** - Domain Rating, backlink and outlink stats, organic and paid overview, metrics history
- **`site-explorer-reports`** - backlinks, referring domains, anchors, organic keywords and competitors, top pages, linked domains
- **`competitive-analysis`** - keyword gaps, and which domains and pages link to a target and its competitors
- **`keywords-explorer`** - keyword research: overview, volume by country and history, matching and related terms, search suggestions
- **`serp-overview`** - SERP overview for a keyword
- **`rank-tracker`** - Rank Tracker overview and competitor reports
- **`site-audit`** - projects, issues, page explorer, page content
- **`brand-radar-entities`** - Brand Radar reports at entity level
- **`web-analytics-*`** - overview, traffic sources, geography, user agents, top pages
- **`bot-analytics`** - crawlers, crawler categories, crawled pages and status codes
- **`gsc`** - Google Search Console keywords, pages, positions, performance history
- **`social-media`** - channels, posts, authors and their metrics
- **`content-helper`** - the core topics pages ranking for a keyword cover
- **`batch-analysis`**, **`management`**, **`public`** - batch targets, account management, free endpoints

## Integration

### 1. Ahrefs MCP Connection Flow

1. Use an Ahrefs account on the Lite plan or higher
2. Point your MCP client at `https://api.ahrefs.com/mcp/mcp`
3. Approve the authorization consent screen; the connection then appears in your account with a dedicated API key tagged with MCP scope
4. Setup guides exist for Claude (web, desktop, mobile, Claude Code), ChatGPT, Copilot Studio, Gemini Enterprise, Codex, n8n, Manus and other clients at docs.ahrefs.com/mcp/docs/introduction

### 2. Claude Desktop

```json
{
  "mcpServers": {
    "ahrefs": {
      "type": "http",
      "url": "https://api.ahrefs.com/mcp/mcp"
    }
  }
}
```

### 3. Hermes Agent (config.yaml)

```yaml
mcp_servers:
  ahrefs:
    type: http
    url: https://api.ahrefs.com/mcp/mcp
```

### 4. Cursor / VS Code

Add the same URL to your MCP configuration and approve the OAuth consent screen. Once connected, your setup syncs across all devices linked to your Ahrefs account.

## Business Operator Use Cases

1. **Competitive Content Gap Analysis** - "What keywords does competitor X rank for that we don't?" - agent finds the gaps and suggests content opportunities
2. **Backlink Profile Audit** - "Show me all referring domains to our site, sorted by DR" - agent surfaces link-building opportunities and toxic links
3. **Site Health Monitoring** - Weekly automated scan: "Check our site for new SEO issues and prioritize by impact"
4. **Content Performance Review** - "Which of our blog posts drive the most organic traffic and from which keywords?"
5. **Market Entry Research** - "What's the keyword difficulty and search volume for [new market segment]?" - agent evaluates market opportunity

## Pricing

- **Ahrefs MCP server:** included on all paid Ahrefs plans (Lite, Standard, Advanced, Enterprise)
- **Ahrefs plans:** Lite $129/month, Standard $249/month, Advanced $449/month
- **Rows per request:** Lite 100, Standard 250, Advanced 500, Enterprise unlimited
- **API units per month:** Lite 200,000, Standard 800,000, Advanced 2M, Enterprise 4M
- **New OAuth keys for MCP default to 200,000 API units per key per month**; workspace admins can change that in the API keys report
- **MCP access requires Lite or higher**

## Security Considerations

- Ahrefs-hosted MCP endpoint at api.ahrefs.com - no self-hosting required
- OAuth consent, then a dedicated API key tagged with MCP scope; Enterprise customers may also connect with their own API keys
- Calls consume your monthly API units the same way direct API usage does; usage is tracked at Account settings → Limits and usage
- ⚠️ Agent can consume your API quota - set expectations for query frequency

## Verdict

★★★★★ - The first major SEO platform to ship MCP. Essential for growth operators, content marketers, and SEO professionals. Having an agent that can answer "what are our competitors ranking for?" with live Ahrefs data instead of stale training data transforms competitive intelligence workflows. The Lite-plan requirement ($129/month) is the only barrier for smaller operators.
