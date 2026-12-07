---
title: "Firmable - Australian Sales Intelligence for Agents"
description: "OAuth-gated MCP over 21M companies across 13 markets, with tech-stack lookups, yes-or-no decision tools, AI-adoption levels and credit pricing per call."
category: "Marketing/Sales"
stars: "n/a (hosted vendor endpoint, account required)"
added: 2026-12-06
source: "mcp.so feed card firmable-f55e90 stamped 2026-12-07T02:26Z; POST initialize on https://agents.firmable.com/mcp and https://agents.firmable.com/developer/mcp read 2026-12-07 at 04:04Z; the protected-resource document at the /mcp suffix; the vendor documentation index at https://docs.firmable.com/llms.txt and its MCP, tools and credits pages; no call was authenticated"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, sales-intelligence, b2b-data, firmographics, australia, oauth, tech-stack, credits, remote-mcp]
last_updated: "2026-12-06"
---

# Firmable

**A sales-intelligence platform for Australia and New Zealand with 21 million companies and 141 million people across 13 markets, exposed as an OAuth MCP server with three unusual tools: the tech stack a company runs, yes-or-no questions answered against their data, and how far a company has adopted AI.**

The catalog carries regional company data (Czech, Slovak and Austrian registries, UK accounting surfaces) and global firmographic tools. Firmable is the first entry for the Australian and New Zealand market from a first-party provider, and the first here that prices a decision rather than a record.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://agents.firmable.com/developer/mcp
Auth:          OAuth 2 (Clerk), account and Client ID required
Scopes:        email, profile, user:org:read, public_metadata, offline_access
Data:          21M+ companies, 141M+ people, 13 markets
Pricing:       credits, 1,000 free at signup
```

## The handshake, measured

`POST https://agents.firmable.com/mcp` with a JSON-RPC `initialize` and no credential answered **401** in **73 bytes** with a complete challenge:

```
www-authenticate: Bearer error="invalid_token",
  error_description="No authorization provided",
  resource_metadata="https://agents.firmable.com/.well-known/oauth-protected-resource/mcp",
  scope="email profile user:org:read public_metadata offline_access"
x-clerk-auth-status: signed-out
```

The protected-resource document sits behind the **`/mcp` path suffix** and answers **200** there, while the bare well-known route answers **404** with a Next.js error page. Its contents:

```json
{"resource":"https://agents.firmable.com","resource_name":"Firmable",
 "resource_documentation":"https://firmable.com",
 "authorization_servers":["https://agents.firmable.com"],
 "scopes_supported":["email","profile","user:org:read","public_metadata","offline_access"],
 "bearer_methods_supported":["header"]}
```

So a client can discover the whole authorization path from an unauthenticated call, which is the standard every remote server here is measured against. The developer endpoint at `/developer/mcp` answered the same **401**, and the documentation page for it answers **401** as well, which confirms the gateway guards the path rather than one route.

## What the documentation publishes

The documentation index at `https://docs.firmable.com/llms.txt` lists four setup paths: a Claude custom connector, the Firmable app in the ChatGPT store, a Microsoft 365 Copilot custom connector in Copilot Studio, and IDE and developer tools. The MCP URL and Client ID are per-account values taken from **Manage account, Integrations, MCP** in the app. Nothing here connects without them, so this guide records the discovery and pricing tier rather than a driven tool list.

The tools the documentation names are `get_company`, `get_tech_intel`, `make_decision`, `list_decision_tools` and `get_ai_adoption`, alongside free search tools (`filter_search`, `ai_search` and people search).

## Three tools that are not a database lookup

**`get_tech_intel`** returns every technology one company uses, 100 per page, addressed by firmographic id, domain or LinkedIn identifier, with a `cursor` for paging. `withEvidence: true` adds the evidence behind each technology at 10 per page, which is the difference between "uses Salesforce" and "here is why we say so".

**`make_decision`** answers a yes or no question in plain English, either by letting Firmable pick a decision tool from the `ask` text or by naming one with its own `question` inputs. The reply is `yes`, `no` or `unknown`, and the documentation states plainly that `unknown` means Firmable does not hold the fact, not that the answer is no. `list_decision_tools` is free and returns the tools switched on, which is the correct way to discover them because they are added and changed without notice.

**`get_ai_adoption`** returns one company's overall AI adoption level, a one-line explanation, momentum, and five areas (architecture, footprint, hiring, initiatives, workforce), single or in batches of up to 100 records.

## Pricing, in credits

| Action | Credits |
|---|---|
| Search (filter, AI, people) | free |
| Company or person profile | 1 per new profile, once |
| Work and personal email, phone reveal | included once the profile is paid |
| `make_decision` | 1 per 25 yes-or-no answers, 2 per 25 with reasoning |
| `get_ai_adoption` | 1 per 5 companies found, 3 per company with evidence |
| `list_decision_tools` | free |

Signup grants **1,000 credits, stated as worth US$250**, plus **40 credits on the first of each month** in Sydney time, which do not roll over; purchased credits do not expire. Bulk calls run in batches of 100, and if a later batch fails the earlier ones are kept and charged.

## Limits, recorded

- **Nothing is keyless.** Both MCP routes answer 401 to an unauthenticated initialize, so no tool list or data sample could be measured in this pass. The tool names above come from the vendor documentation, and that is the evidence tier this guide ships on.
- **The MCP URL and Client ID are per-account values**, so the endpoint string alone does not connect; a reader needs their own pair from the app.
- **Coverage is stated as Australia and New Zealand first**, with 13 markets in the listing description; which 13 is not published on the pages read.
- **Decision and adoption charges are per answer and per company found**, not per profile, and `unknown` answers are free.
- **Microsoft 365 Copilot needs values emailed by the vendor**, so that path cannot be completed from the documentation alone.

### What can an operator ask it?

Which CRM does canva.com run; which of these 100 accounts use Salesforce; does linfox.com offer cold chain logistics; is this person a founder; how far has pgim.com adopted AI and in which of the five areas. What it cannot do: answer without an account, cover markets outside the published 13, or return a fact it does not hold, which it reports as `unknown` rather than no.

## Connect it

```json
{
  "mcpServers": {
    "firmable": {
      "type": "http",
      "url": "https://agents.firmable.com/developer/mcp"
    }
  }
}
```

Copy the MCP URL and Client ID from **Manage account, Integrations, MCP** first. When the client opens the sign-in page, accept the five scopes; then start with a free search, confirm one profile so the credit cost is understood, and use `list_decision_tools` before asking a decision question so the question is asked of a tool that exists.
