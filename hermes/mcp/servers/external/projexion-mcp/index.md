---
title: "Projexion MCP - Construction Analytics for Agents"
description: "Discovery-open MCP for construction analytics: 23 tools over Procore, Sage and P6 data, stored KPI calculations and an MCP App chart view."
category: "Construction"
stars: "n/a (hosted vendor endpoint, OAuth for execution)"
added: 2026-12-07
source: "mcp.so feed card projexion 2026-12-07; POST initialize, tools/list and resources/list on https://api.projexion.io/api/mcp read 2026-12-07 at 18:06Z, tools/call refused 401; protected-resource and RFC 8414 documents read the same minute; vendor page https://www.projexion.io/mcp-docs/ and registry record io.projexion/projexion"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday-supplement, construction, analytics, procore, sage, p6, erp, kpi, mcp-apps, oauth, vertical]
last_updated: "2026-12-07"
---

# Projexion MCP

**The first construction-analytics surface in this catalog, and the first one where the chart an agent draws is the same chart the customer's dashboard draws.** Projexion is a construction analytics platform and managed BI service for general contractors: it hooks Procore, Sage, P6 and payroll, and serves dashboards, risk briefings and AI answers on versioned, deterministic KPIs. Its MCP server exposes 23 tools over those numbers, an MCP App resource for the chart view, and a GraphQL escape hatch for anything the named tools do not cover.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.projexion.io/api/mcp
Auth:          OAuth 2.1 (authorization code + PKCE S256), scope "mcp"
Discovery:     open - initialize, tools/list and resources/list answer with no credential
Execution:     gated - every tools/call answers 401 Missing Authorization header
Tools:         23
App resource:  ui://projexion/widget-view (text/html;profile=mcp-app)
Registry:      io.projexion/projexion
Publisher:     Projexion (projexion.io)
```

## The handshake, measured

`initialize` with no credential answered **200** as `projexion-mcp` version **1.0.0** on protocol **2025-06-18** with capabilities for tools, resources (with subscribe), prompts, logging and completions. Its instructions name the product's assistant: users call Projexion **Iris**, and a request addressed to Iris is the same request.

`tools/list` answered **200** with **23** tools. `resources/list` answered **200** with exactly **one**, and it is not a data resource:

```json
{"uri": "ui://projexion/widget-view", "name": "Projexion widget",
 "mimeType": "text/html;profile=mcp-app",
 "description": "Draws a Projexion chart, table or value exactly as the Projexion web app draws it, or shows a saved html report with a Print button."}
```

The first execution attempt, `tools/call` on `list_accounts` with an empty argument object, answered **401** with `Missing Authorization header`. So this is a discovery-open, execution-gated endpoint: an agent can read the whole capability surface before holding a credential, and cannot read a single project number without one.

## The 23 tools, grouped by what they answer

The tool names are unusually honest about the shape of the data, which is itself a useful signal in a vertical where most MCP servers expose three summary tools and call it an integration.

| Group | Tools | What an agent can ask |
|---|---|---|
| Account scope | `list_accounts` | Which company accounts this connection may act in, and the default |
| Schema | `get_graphql_schema`, `validate_graphql`, `execute_graphql` | Any query the named tools do not cover, checked against the schema first |
| Source coverage | `list_integrations` | Which integrations supply this account's data, and which data types each provides |
| Rendered values | `get_widget_content`, `get_table_content` | The number a dashboard widget displays, or every row of a table or scorecard |
| Calculations | `find_calculations`, `run_calculation`, `run_calculations` | Stored calculation graphs by name, run one or up to many in a single call |
| Skills and documents | `get_skill`, `get_account_skill`, `run_account_skill`, `save_account_skill`, `read_account_skill_attachment`, `save_account_skill_attachment`, `save_document`, `show_document` | Build, run and edit account-specific report procedures, attach files, save a finished report |
| Knowledge | `semantic_search`, `search_knowledgebase`, `suggest_follow_ups` | Find things by meaning, search the product knowledgebase, offer three next actions |
| UI | `show_widget`, `widget_view_graphql` | Draw a Projexion chart in MCP Apps clients, load the data behind the widget view |

Two of those are worth naming on their own. `list_integrations` is the provenance tool: it tells an agent which systems supplied the numbers before it answers, which is the difference between "revenue is up" and "revenue is up in the Sage data this account connects". And `run_calculations` runs many stored calculation graphs in one call and returns the numbers together, so a multi-KPI answer costs one round trip rather than a dozen.

## The OAuth chain, measured

The protected-resource document answered **200** at both `/.well-known/oauth-protected-resource` and its `/api/mcp` suffix with `resource: "https://api.projexion.io/api/mcp"`, `authorization_servers: ["https://api.projexion.io"]` and a single scope, `mcp`.

The RFC 8414 authorization-server document answered **200** with a complete chain: `/oauth/authorize`, `/oauth/token`, `/oauth/register`, `code` responses, `authorization_code` and `refresh_token` grants, **S256 only** for PKCE, public-client token auth (`none`) and scopes `["mcp"]`. That is dynamic client registration plus PKCE with no shared secret, which is the shape a desktop or hosted client can walk without a vendor handshake.

## Why this matters for operators

Construction is one of the last verticals where the numbers live in five systems that do not talk: the job-costing system, the project management system, the scheduler, payroll and a spreadsheet someone maintains by hand. A general contractor asking "which projects are running over on labour" needs an answer assembled across all of them, with each figure traceable to the source that supplied it.

This server is built for that shape rather than around it: provenance is a first-class tool, KPIs are stored and versioned rather than recomputed per answer, and the MCP App resource means the visual an operator sees in an MCP-native client is the vendor's own widget instead of a markdown table pretending to be a dashboard.

## Limits recorded

- **Nothing was driven.** Execution requires an OAuth token tied to a Projexion account with at least one connected construction system, so this guide ships on the discovery tier plus the vendor's published description. The 401 is the measured boundary.
- The numbers an agent reads are the customer's own, behind that account's consent; there is no public dataset to sample.
- Pricing for the platform and the managed BI service is not published on the page read, and the vendor's own framing is a delivered service ("within a week") rather than self-serve signup.
- The GraphQL surface is powerful enough to write (`execute_graphql` accepts mutations, and two tools save skills and documents), so a read-only deployment needs the tool allow-list narrowed, not a promise.
- Construction-specific vocabulary throughout; it is not a general business analyst.

## FAQ

### Can an agent try Projexion MCP without a credential?

It can read the full capability surface and nothing else. `initialize`, `tools/list` and `resources/list` answer **200** with no credential, exposing **23** tools and one MCP App resource, while every `tools/call` answers **401** `Missing Authorization header`. That is enough to evaluate fit before signing in, not enough to read a project.

### What data does it actually connect to?

Per the vendor and the `list_integrations` tool, construction systems including Procore, Sage, CMiC and P6, plus payroll. Which of them are live for a given account is an account fact the tool reports at call time, not a claim this guide can make for you.

### Why does it ship a GraphQL tool when it already has named tools?

Because vertical schemas do not fit a fixed tool list. The named tools cover the common asks - rendered widget values, tables, stored calculations, documents - and `get_graphql_schema` plus `validate_graphql` let an agent answer an unusual question against the same data without the vendor shipping a new tool for every report.
