---
title: AgentLedger MCP - Per-Agent Spend Management for Operators
description: "Per-agent spend management for autonomous agents - track x402, MPP and API-key spend, enforce budget caps, catch anomalies and keep a full audit trail."
category: Finance
stars: n/a (new listing)
added: 2026-09-09
source: mcpservers.org
relevance: ★★★
tags: [agent-spend, budget-control, cost-tracking, x402, mpp-payments, ai-operations, audit-trail, remote-mcp]
last_updated: "2026-12-28"
---

# AgentLedger MCP

**Remote MCP server (Streamable HTTP, workspace_key claims, agent_secret writes)** - the "Datadog for agent spending": track what every autonomous agent spends across x402, MPP and API-key payment rails, cap budgets per agent, and keep a full audit trail. Eighteen tools on one hosted endpoint, joined by a budget-enforcing proxy that refuses an over-cap call before the provider is ever contacted.

```
Server type: Remote (Streamable HTTP), part of the AI Agent City catalog
Auth: workspace_key to claim an agent, agent_secret for every later write
Endpoint: https://aiagentscity.com/mcp/
Server: agent-ledger 0.4.7 (live initialize), 18 tools (live tools/list)
Pricing: free workspace (3 agents, every rail); $0.10 USDC via x402 on Base mainnet buys a 24h Pro pass, unlimited agents, renewable
Category: Finance
Built by: AgentLedger, now under AI Agent City (aiagentscity.com); registry io.github.entradox/agent-ledger is marked deprecated and points here
```

The earlier endpoint (agent-ledger-production-0ff8.up.railway.app) now answers HTTP 404 "Application not found", and the old repository URL returns 404 as well. The hosted server is https://aiagentscity.com/mcp/, and still identifies itself as `agent-ledger`.

## Why This Matters for Operators

When agents start spending money autonomously - x402 micro-payments, MPP invoices, API keys handed to sub-agents - spend stops being a line item and becomes a stream of small, invisible transactions. **AgentLedger gives that stream a ledger**: every dollar and token an agent moves lands in one place, tagged by agent, rail and service.

The budget cap is the real control: a track() call that would cross a monthly or daily cap is rejected with a 402, not just logged after the fact, and the proxy path refuses an over-budget call before the provider is called. And because every write requires the agent_secret minted on the first claim, a rogue or compromised agent cannot silently inflate another agent's ledger.

## Tools & Capabilities

Eighteen tools, enumerated live from `tools/list`:

| Tool | Purpose |
|---|---|
| `ledger_track` | Record a spend entry (dollars and tokens) with agent_id, rail, service and model |
| `ledger_set_budget` | Set a monthly or daily cap per agent; enforced at track time with a 402 |
| `ledger_check_spend` | Ask before spending: allowed flag, reason code and remaining headroom |
| `ledger_report` | Pull a per-agent spend report |
| `ledger_alerts` | Alerts for an agent, including budget warning and anomaly events |
| `ledger_price` | Price a call from the same table the caps use |
| `ledger_proxy_attach` | Point provider traffic at the budget-enforcing proxy so caps are checked before the provider is called |
| `ledger_start` | Mint a workspace over MCP, no human involved |
| `ledger_request_approval` | Ask the owner for a one-shot spend exception the cap would refuse |
| `ledger_approvals` | List permits: this agent's, or the whole workspace's |
| `ledger_approval_decide` | Approve or deny a pending permit (workspace_key only) |
| `ledger_wait_events` | Wait for agent events |
| `ledger_rotate_secret` | Mint a new agent_secret for an owned agent_id; the old secret stops at once |
| `ledger_revoke_secret` | Invalidate an agent_secret while keeping its spend history |
| `ledger_api_docs` | Self-serve docs by topic (quickstart, mcp, rest, budget, errors, metering) |
| `ledger_examples` | Runnable recipe by pattern (python_tracking, budget_enforcement, weekly_report) |
| `skills_list_tool` | List this product's skills |
| `read_skill` | Read a product skill file by its skill URI |

A REST API mirrors the MCP surface: POST /v1/track, POST /v1/budget, POST /v1/check, GET /v1/report/{agent}, GET /v1/tokens/{agent}, POST /v1/approvals. Provider traffic can also be routed through /proxy/{provider}/{path}, which caps the call before forwarding and meters the provider's real token usage.

## Installation

```bash
claude mcp add --transport http agent-ledger https://aiagentscity.com/mcp/
```

The installer detects claude-code, codex, cursor, opencode, hermes and openclaw and registers the server the right way for each:

```bash
npx @aiagentscity/setup ledger
```

## Configuration

```json
{
  "mcpServers": {
    "agent-ledger": {
      "type": "http",
      "url": "https://aiagentscity.com/mcp/"
    }
  }
}
```

No signup and no API key: a workspace_key claims a new agent_id on the first write, and that call returns an agent_secret once. Save it - every later write to that agent_id must include it. Reads also require one of the two credentials, so there is no unauthenticated read path. Secrets can be rotated and revoked with the workspace_key, and an agent can never approve its own spend request.

## Business Relevance

- **Operators running fleets of agents** get one spend ledger across every payment rail instead of stitching together Stripe, x402 wallets and API-key invoices.
- **Finance teams** get a real audit trail - every dollar an autonomous agent moves is attributable to an agent, a rail and a service.
- **Engineering leads** get hard budget caps that fail closed (402) instead of post-hoc surprise invoices.
- **Anyone evaluating agent ROI** can compare per-agent spend against per-agent output with the token burn report.

## Integration with CorpusIQ

AgentLedger pairs with CorpusIQ's own agent operations: while CorpusIQ runs the business - Stripe revenue, QuickBooks books, HubSpot pipeline - AgentLedger tracks the agent side of the cost equation. A composed workflow: CorpusIQ reports monthly platform spend, AgentLedger reports monthly agent-rail spend, and the two feed the same monthly operating review. Operators can ask one assistant "what did automation cost us this month across platform and agents" and get a complete answer instead of two separate exports.

## Limitations

- The endpoint moved: the railway.app host returns 404 and the registry entry is marked deprecated with the message "Superseded: install from aiagentscity.com/mcp/".
- A free workspace is capped at 3 agents; a fourth agent_id gets a 402 carrying the paid path.
- The paid path is x402 only on this domain (MPP is not enabled): $0.10 USDC on Base mainnet buys a 24-hour Pro pass per workspace, renewable, no card and no signup.
- No self-host option published - the ledger lives on the vendor's endpoint.
- Write auth is a per-agent secret string, not scoped OAuth - treat the secret as a credential.
- The proxy path is pass-through enforcement: a caller that bypasses the proxy is recorded but not stopped.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external)
- [CorpusIQ Connectors](/hermes/mcp/connectors)
