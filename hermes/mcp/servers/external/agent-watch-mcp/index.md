---
title: Agent Watch MCP - Endpoint Monitoring for the Agent Economy
description: "Continuous liveness, latency, schema-drift and price-integrity monitoring for MCP endpoints."
category: DevOps
stars: n/a (new listing)
added: 2026-09-09
source: mcpservers.org
relevance: ★★
tags: [mcp-monitoring, uptime, latency-tracking, schema-drift, endpoint-health, observability, ai-operations, remote-mcp]
last_updated: "2026-12-27"
---

# Agent Watch MCP

**Remote MCP server (Streamable HTTP) - continuous monitoring for the endpoints your agents depend on: liveness, latency, schema drift, auth posture and price integrity for MCP and paid agent services.** Free tier covers 5 endpoints, and the probe tool checks any endpoint before you pay.

```
Server type: Remote (Streamable HTTP), protocol 2025-11-25
Auth: probe and census are open; the watchlist is tied to the checkout email plus a watch token from the onboarding email
Endpoint: https://aiagentscity.com/mcp/agent-watch/
Tools: 8 - aw_health, aw_check_endpoint, aw_census, aw_list_monitored, aw_alerts, aw_watch, skills_list_tool, read_skill
Pricing: Free 5 endpoints; Builder $19/mo (50); Team $99/mo (500)
Category: DevOps
Built by: AI Agent City (aiagentscity.com), the AgentLedger and Perimeter Watch product family
```

## Why This Matters for Operators

Every production agent now leans on third-party MCP endpoints, and those endpoints fail silently: the vendor's own census of the official MCP registry finds 7,454 endpoints probed and 65.6% dead. **Agent Watch is the monitoring layer that directory listings never had** - when an endpoint your agents pay for goes dark, drifts its schema, or starts charging differently than advertised, you get an alert instead of a failed workflow.

For buyers of agent services, the free `aw_check_endpoint` probe is the due-diligence step before committing: hand it any endpoint URL and get a liveness verdict in seconds.

## Tools & Capabilities

| Tool | What it checks |
|---|---|
| `aw_health` | API liveness and server version |
| `aw_check_endpoint` | Real MCP initialize handshake: alive flag, tool count, p50/p95 latency, tool-schema hash, RFC 9728 auth metadata |
| `aw_census` | Census of the official MCP registry: alive / dead / unknown counts and percentages |
| `aw_list_monitored` | Every endpoint in the census with its registry name |
| `aw_alerts` | Dead endpoints across the monitored registry (up to 500) |
| `aw_watch` | Add endpoints to a personal watchlist - probed immediately, then every 6h; alerts on alive to dead transitions and tool-schema drift |
| `skills_list_tool`, `read_skill` | List and read the product's agent skill files |

Census states: alive = MCP initialize succeeded; dead = no answer; unknown = answered but auth-gated (401/403/402) or redirecting.

## Installation

```bash
claude mcp add --transport http agent-watch https://aiagentscity.com/mcp/agent-watch/
```

## Configuration

```json
{
  "mcpServers": {
    "agent-watch": {
      "type": "http",
      "url": "https://aiagentscity.com/mcp/agent-watch/"
    }
  }
}
```

The endpoint answers without credentials for the probe, census and alert tools. `aw_watch` writes a watchlist tied to the email your subscription is under and requires the watch token issued at registration, delivered in the onboarding email.

## Business Relevance

- **Operators running agent fleets** get one dashboard for every MCP endpoint in the stack instead of discovering failures from users.
- **Teams buying paid agent services** verify liveness and price integrity before signing up, and keep verifying after.
- **Platform builders** get the census and probe data to fold endpoint health into their own routers and marketplaces.
- **Security leads** see schema drift - an unexpected tool-list change is an early signal of a compromised or silently-updated endpoint.

## Integration with CorpusIQ

Agent Watch monitors the plumbing CorpusIQ runs on: as CorpusIQ's connector ecosystem grows, operators can watchlist the MCP endpoints behind critical automations and surface alerts next to CorpusIQ's own health dashboards. A composed workflow: CorpusIQ flags a connector error mid-workflow, Agent Watch confirms whether the underlying endpoint was alive at that moment - separating vendor outages from configuration bugs in one look.

## Limitations

- No track record in this catalog yet; the endpoint runs on the vendor's own host.
- Free tier caps at 5 endpoints; real fleets need Builder or Team.
- The published tool list is add-only for the watchlist - no unwatch or remove tool.
- No published self-host option; monitoring data lives on the vendor's endpoint.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external)
- [CorpusIQ Connectors](/hermes/mcp/connectors)
