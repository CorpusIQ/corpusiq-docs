---
title: "AgentGrown MCP - Search Console and GA4 for Agents"
description: "AgentGrown gives a coding agent its site's Google Search Console and GA4 data over MCP."
category: Analytics & BI
stars: n/a (new listing)
added: 2026-09-29
source: "mcp.so server page (agentgrown.com)"
relevance: ★★★
tags: [seo, google-search-console, ga4, analytics, marketing, coding-agents, remote-mcp]
last_updated: "2026-12-27"
---

# AgentGrown MCP

**Your site's own search and analytics data, in the agent that writes the code.** AgentGrown connects a site's Google Search Console and GA4 accounts to a coding agent over MCP, syncs both sources daily, and lets the agent query clicks, impressions, CTR, position, sessions and conversions - plus keyword demand, AI visibility and Domain Rating - by query and landing page.

```
Server type: Remote (Streamable HTTP)
Auth: Google sign-in; API key as bearer token for CI (agentgrown.com/keys)
Endpoint: https://agentgrown.com/mcp
Tools: 14 - seo_checkin, gsc_query, ga4_query, gsc_live, ga4_live, keyword_ideas, keyword_volume, keywords_for_site, ai_visibility, ai_visibility_prompts, ai_visibility_check, domain_rating, site_notes, list_sites
Pricing: Launch $49/mo, Scale $149/mo, Agency $399/mo - each with a 7-day free trial
Category: Analytics & BI
Built by: AgentGrown (agentgrown.com)
```

## Why This Matters for Operators

SEO and growth work breaks when the data lives in one tab and the person who can act on it lives in another. AgentGrown puts Search Console and GA4 data directly in the coding agent that ships the content, metadata and site changes, so the loop from ranking data to shipped fix no longer passes through a manual export.

For operators running content programs, that means the agent can see which pages lost clicks, propose the fix and apply it without a human copy-pasting a report into a prompt.

## Tools & Capabilities

| Tool | Purpose |
|---|---|
| `seo_checkin` | First call of a session: 28-day property totals vs the prior 28 days, top queries and pages with deltas, biggest movers, GA4 organic sessions |
| `gsc_query` / `ga4_query` | Flexible aggregates over stored rows (date, week, month, query, page; filters; period comparison) |
| `gsc_live` / `ga4_live` | Passthrough to the Search Console API and GA4 runReport for dimensions not stored (country, device, search appearance, regex filters) |
| `keyword_ideas` / `keyword_volume` / `keywords_for_site` | Keyword demand: search volume, CPC and competition for up to 20 seed topics, up to 1,000 exact keywords, or the keywords Google Ads associates with a domain |
| `ai_visibility`, `ai_visibility_prompts`, `ai_visibility_check` | AI visibility report: how often ChatGPT, Perplexity, Gemini and Claude mention the brand, where it ranks, whether the site is cited; tracked prompts monthly, or asked now |
| `domain_rating` | The site's Domain Rating (Ahrefs) and its weekly history |
| `site_notes` / `list_sites` | Durable site facts returned in every check-in; sites on the account with data-through dates |

MCP prompts also ship as workflows: `autopilot` (a scheduled run that picks the biggest opportunity, opens a pull request and records it), `checkin` and `striking-distance`, each also served as plain text at agentgrown.com/workflows/<name>.md.

## Installation

```bash
claude mcp add --transport http agentgrown https://agentgrown.com/mcp
```

Sign in with Google at agentgrown.com, pick your sites, and the daily sync starts. Docs live at agentgrown.com/docs. For CI, create an API key at agentgrown.com/keys and send it as a bearer token.

## Configuration

```json
{
  "mcpServers": {
    "agentgrown": {
      "type": "http",
      "url": "https://agentgrown.com/mcp"
    }
  }
}
```

## Business Relevance

- **Content operators** let the agent see ranking deltas before proposing rewrites
- **SEO freelancers** give client-scoped agents direct access to each client's GSC and GA4
- **Founders** hand growth data to the same agent that edits the site, cutting report round-trips
- **E-commerce teams** connect conversion queries to landing pages without a BI ticket

## Integration with CorpusIQ

AgentGrown covers search and site analytics; CorpusIQ covers the revenue side of the same pages. Pair GSC and GA4 reads from AgentGrown with Stripe and Shopify revenue from CorpusIQ connectors to see which ranking pages actually convert, then have the agent act on that full picture.

For paid and organic comparison, combine AgentGrown organic data with the ad platform reporting in CorpusIQ connectors to split growth contribution by channel in one assistant session.

## Limitations

- Monthly plans only (Launch $49, Scale $149, Agency $399), each with a 7-day free trial
- Search and analytics data is Google-only: Search Console and GA4, no Bing or other search engines
- Data reads only; the agent cannot push changes back through GSC or GA4
- AI visibility is tracked monthly, US/English

## FAQ

### What data does the agent actually get?

Daily-synced Google Search Console clicks, impressions, CTR and position plus GA4 organic sessions and engagement, keyword volume/CPC/competition, an AI visibility report and Ahrefs Domain Rating - queryable by query and landing page.

### Does it work with any coding agent?

The listing targets coding agents generally; any MCP client that can reach agentgrown.com/mcp and complete the Google sign-in flow can use it.

### What does it cost?

Launch $49, Scale $149 or Agency $399 a month, each with a 7-day free trial.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external/)
- [CorpusIQ Connectors](/hermes/mcp/connectors/)
