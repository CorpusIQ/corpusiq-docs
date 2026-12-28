---
title: "Agency Handy MCP - Agency Operations from Chat"
description: "Run an agency workspace from the conversation: client cash, proposals, delivery risk, assignments and custom fields through hosted or local MCP."
category: Business Operations
stars: n/a (new listing)
added: 2026-10-06
source: "chatmcp/mcpso issue #4807 (Oct 6, 2026 midday sweep)"
relevance: ★★★
tags: [agency, project-management, crm, invoicing, cash-flow, remote-mcp]
last_updated: "2026-12-27"
---

# Agency Handy MCP

**Hosted remote MCP server (Streamable HTTP) - AgencyHandy is an agency management workspace, and its MCP connection lets an assistant brief you, assign work, investigate cash and delivery risk, and fill custom fields in plain language.** Sign in with Agency Handy over OAuth 2.1, or send a workspace API key; the server is hosted by Agency Handy, so there is nothing to install.

```
Server type: Remote (Streamable HTTP), hosted by Agency Handy
Auth: Sign in with Agency Handy (OAuth 2.1, PKCE) or workspace API key as Bearer
Endpoint: https://mcp.agencyhandy.com/
Tools: about 100, all prefixed ah_
Pricing: part of the Agency Handy workspace; no separate MCP price published
Built by: AgencyHandy (agencyhandy.com)
Registry: com.agencyhandy/mcp
```

## Why This Matters for Operators

Agencies run on the same four questions every morning: what is on fire, what is about to be paid, what is slipping, and who should fix it. AgencyHandy's MCP surface is built specifically for those - a dashboard digest, cash risk on overdue and at-risk invoices, and a client churn-risk list that flags the accounts going quiet.

The design stays honest about authority: a connection runs with the permissions of the person who signed in, inside the one workspace they chose, and each connection can be removed from Agency Handy at any time. The Claude Code plugin asks for confirmation before tools that email clients or delete data.

## Tools & Capabilities

About 100 tools, all prefixed `ah_`:

| Area | What the agent can do |
|---|---|
| Read | Clients, leads, client companies, projects and their tasks, tickets, comments, time entries, invoices, proposals, orders, subscriptions, services, forms, custom fields, webhooks, chat |
| Owner insights | `ah_dashboard_digest`, `ah_cash_risk` (overdue and at-risk invoices), `ah_client_churn_risk` |
| Write | Create and update leads, clients, tasks, tickets, comments, invoices, proposals, orders and services; assign work and change status |
| Send | `ah_invoice_send`, `ah_proposal_send` and `ah_client_invite` email your clients |

Start a session with `ah_health` and read the `ah://full-context` resource for the data model.

## Installation

Hosted (any MCP client - nothing to install):

```bash
claude mcp add --transport http agencyhandy https://mcp.agencyhandy.com/
```

Then run `/mcp` in Claude Code and choose Authenticate. With an API key instead:

```bash
claude mcp add --transport http agencyhandy https://mcp.agencyhandy.com/ --header "Authorization: Bearer YOUR_WORKSPACE_API_KEY"
```

Claude (claude.ai and Desktop): Settings -> Connectors -> Add custom connector, URL `https://mcp.agencyhandy.com/`, then Connect and sign in. ChatGPT, in developer mode: Settings -> Apps & Connectors -> Create, URL as above, authentication OAuth.

Claude Code plugin (adds a usage skill and asks for confirmation before anything is sent to a client or deleted):

```
/plugin marketplace add AgencyHandy/claude-plugins
/plugin install agencyhandy@agencyhandy
```

stdio-only clients (Cline and others) bridge to the same hosted endpoint with `mcp-remote`:

```json
{
  "mcpServers": {
    "agencyhandy": {
      "command": "npx",
      "args": ["-y", "mcp-remote", "https://mcp.agencyhandy.com/"]
    }
  }
}
```

## Configuration

```json
{
  "mcpServers": {
    "agencyhandy": {
      "url": "https://mcp.agencyhandy.com/"
    }
  }
}
```

The client opens the Agency Handy sign-in when it connects. Clients that cannot do OAuth send a workspace API key (Settings -> Workspace Config -> API Key) instead:

```json
{
  "mcpServers": {
    "agencyhandy": {
      "url": "https://mcp.agencyhandy.com/",
      "headers": {
        "Authorization": "Bearer YOUR_WORKSPACE_API_KEY"
      }
    }
  }
}
```

## Business Relevance

- **Agency owners** get a Monday pulse of cash, proposals and slipping work in one question.
- **Delivery leads** see what is blocking an order on both sides, then reassign by capacity.
- **Finance-minded operators** turn invoice questions into a short action - nudge, escalate, or wait.
- **Small teams** get confirm-gated actions instead of an agent with unchecked write access.

## Integration with CorpusIQ

CorpusIQ reads the operator's business systems read-only - accounting, payments, ads, analytics. AgencyHandy adds the operational layer where that money moves: which client owes it, which order is slipping, who should fix it. One conversation can pull the financial picture from the connected stack and the action list from the agency workspace, without either side needing write access to the other.

## Limitations

- Requires an AgencyHandy workspace; the connection is scoped to the one workspace you choose.
- Hosted only - there is no local server to run; stdio-only clients connect through the `mcp-remote` bridge.
- Tools that email clients or delete data change real customer data; the Claude Code plugin asks before those actions.
- New listing: no track record in this catalog yet.

## FAQ

### Which connection should I use?

Add the hosted endpoint `https://mcp.agencyhandy.com/` to any MCP client and sign in with Agency Handy (OAuth 2.1). Clients that cannot do OAuth use a workspace API key as a Bearer header; stdio-only clients bridge to the endpoint with `mcp-remote`.

### What can it write?

Leads, clients, tasks, tickets, comments, invoices, proposals, orders and services, plus assignments and status changes - under the connecting person's role permissions in that workspace.

### Does it see my invoices?

Yes, read-style: amounts, aging, linked orders and related open invoices for a client, so it can tell you which invoice to chase and why.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external/)
- [CorpusIQ Connectors](/hermes/mcp/connectors/)
- [Sitegoalie MCP - WordPress Operations for Agencies](/hermes/mcp/servers/external/sitegoalie-mcp/)
- [GumroadDNA MCP - Gumroad Store Operations](/hermes/mcp/servers/external/gumroad-dna-mcp/)
