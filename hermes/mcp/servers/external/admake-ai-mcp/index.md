---
title: "AdMake AI MCP - CorpusIQ Docs"
description: AI-powered ad creative generation, competitor research, and publishing to Meta, TikTok, and Pinterest - all from MCP-compatible AI agents
category: Marketing
stars: 0 (brand new)
added: 2026-08-11
source: mcpservers.org
relevance: ★★★
tags: [ads, meta, tiktok, pinterest, creative, ugc, marketing, ecommerce]
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/admake-ai-mcp/"
robots: "index,follow"
last_updated: "2026-12-26"
---

# AdMake AI MCP

**Remote MCP server (Streamable HTTP, OAuth 2.1) for AdMake AI.** Generate Facebook, Instagram and TikTok ad creatives and UGC-style video ads, research competitor ads from the Meta Ad Library, and publish finished ads to Meta via the Marketing API - all from any MCP client.

```
Server type: Remote (Streamable HTTP)
Auth: OAuth 2.1, or an API key in an x-api-key header
Endpoint: https://admakeai.com/api/mcp
Tools: 60 (40 free, 20 need a paid plan) per the vendor's MCP page
Pricing: Plans from $39/mo - Starter $39, Professional $79, Business $139; 30 free credits, no card
Category: Marketing / Ad Creative
```

## Why This Matters for Operators

Brands testing 20+ new ads/month see 65% higher ROAS than those testing under 10 (Common Thread Collective Statlas, May 2026). But most small operators ship 10-15 ads/month - top DTC brands run 2,000-4,000 concurrent ads. AdMake AI MCP closes this gap by letting AI agents:

1. **Generate ad creatives** - images and UGC-style videos in batches
2. **Research competitors** - pull ads from Meta Ad Library through the MCP
3. **Publish directly** - push finished ads to Meta Ads Manager via Marketing API

This is the first MCP server that connects the full ad creative lifecycle (research → generate → publish) in a single agent-accessible flow. Previously, operators needed separate tools for each step.

## Tools & Capabilities

The MCP server exposes the AdMake AI platform capabilities:

| Capability | Description |
|---|---|
| **Ad Generation** | Generate Facebook, Instagram, TikTok ad creatives (images + UGC video) |
| **Competitor Research** | Search Meta Ad Library for competitor ads by brand, keyword, or category |
| **Creative Analysis** | Analyze what's working - hook types, formats, angles |
| **Publishing** | Upload ads to Meta, create Meta campaign drafts and push a draft to the ad account (paid tools); uploads stay paused until you press Publish in Ads Manager |
| **Ads Manager analytics** | Ad account overview, campaign structure, performance timelines and per-ad daily analytics (paid tools) |
| **Batch Operations** | Generate 10 ads per batch, ~30s per ad |

## Configuration

The vendor's MCP page gives the Claude Code one-liner:

```bash
claude mcp add --transport http admakeai https://admakeai.com/api/mcp --header "x-api-key: <YOUR_API_KEY>"
```

Or add it to your MCP client configuration:

```json
{
  "mcpServers": {
    "admake-ai": {
      "type": "streamableHttp",
      "url": "https://admakeai.com/api/mcp",
      "headers": {
        "x-api-key": "<YOUR_ADMAKEAI_API_KEY>"
      }
    }
  }
}
```

A request without credentials answers HTTP 401: "Send an API key as x-api-key: <key>, or connect over OAuth and send Authorization: Bearer ...". In Claude and ChatGPT the vendor's connector link handles the OAuth sign-in instead.

## Getting Started

1. **Sign up** at [admakeai.com/register](https://admakeai.com/register) - 30 free credits, no credit card
2. **Get API key** from your AdMake AI dashboard
3. **Add config** to your MCP client (Claude Desktop, Claude Code, Cursor, etc.)
4. **Start prompting**: "Research what ads Gymshark is running this week, generate 5 UGC-style variations for our product, and push the top 2 to our Meta ad account"

## Use Cases for Business Operators

- **E-commerce brands**: Ship 20+ new ad variants/week instead of 5
- **Agencies**: Generate client ad creatives without a design team
- **DTC operators**: Research competitor ad strategies before launching campaigns
- **Growth teams**: A/B test creative angles at scale through AI agents

## Pricing

- **Free**: 30 free credits on signup (no card required); 40 of the 60 MCP tools are free
- **Paid plans**: Starter $39/month (500 ad credits), Professional $79/month (1,500), Business $139/month (4,000); yearly billing saves up to 30%
- **Paid-only tools**: the Meta connection, upload, campaign draft and ad analytics tools (20 of the 60) need a paid plan

Note: Meta ad spend is separate and managed through your Meta Ads account.

## Limitations

- Brand new server (August 2026) - may have rough edges
- Ad quality depends on prompt quality and product assets
- Meta Ad Library access may have regional limitations
- 20 of the 60 tools (Meta connections, uploads, campaign drafts, ad analytics) need a paid plan
- Not open source (commercial product)

## See Also

- [Meta Ads MCP (Pipeboard)](/hermes/mcp/servers/external/meta-ads-mcp) - campaign management, ad set optimization, performance reporting
- [OpusGrowth MCP](/hermes/mcp/servers/external/opusgrowth-mcp) - cross-platform ad management (Google, Microsoft, TikTok, LinkedIn)
- [AdMake AI Homepage](https://admakeai.com)
- [AdMake AI MCP Docs](https://admakeai.com/api/mcp)
