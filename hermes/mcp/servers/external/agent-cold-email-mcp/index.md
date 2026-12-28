---
title: "Coldrig MCP - CorpusIQ Docs"
description: "Agent-native cold email infrastructure with 28 MCP tools - buy domains, provision mailboxes, run warmup, launch campaigns and monitor deliverability"
category: Marketing
stars: n/a (new listing)
added: 2026-08-18
source: mcp.so GitHub issues
relevance: ★★★
tags: [cold-email, outreach, deliverability, warmup, sales-ops, remote-mcp, sequences]
last_updated: "2026-12-27"
---

# ColdRig MCP (agent-cold-email)

**Agent-native cold-email infrastructure exposed as 37 MCP tools - an AI agent operates the whole stack end to end: buy domains, provision mailboxes, run warmup, launch sequences and campaigns, handle replies, and monitor deliverability.** Built by EpiphanyMade; the hosted endpoint is Streamable HTTP with OAuth sign-in or one bearer API key, and a CLI bridges stdio clients to the same endpoint. Test mode is free; live sending is $49/month for 3 mailboxes, $6/month each after.

```
Server type: Remote (Streamable HTTP) + CLI stdio bridge
Auth: Sign in with ColdRig (OAuth) or one API key as Bearer
Endpoint: https://api.coldrig.dev/mcp
Tools: 37
Pricing: Test mode free, no card; $49/month for 3 mailboxes, $6/month per extra mailbox
Category: Marketing / Sales Operations
Built by: EpiphanyMade (coldrig.dev); npm: agent-cold-email, repo: YS-projectcalc/agent-cold-email (MIT)
```

## Why This Matters for Operators

Outbound email normally requires three roles - domain provisioning, deliverability engineering, and sequence management - before the first reply arrives. ColdRig collapses them into tool calls an agent can run, so a single agent owns the funnel from "no sending infrastructure" to "campaign live with monitored deliverability" without a sales-ops hire.

**The isolation model is the point.** Provisioned domains and mailboxes keep sending reputation separated from the main business domain; warmup runs before volume; and deliverability monitoring is a first-class tool rather than an afterthought. Pricing is per mailbox, not per send: $49 a month covers the first 3 mailboxes, $6 a month each extra one, with no send quota.

## Tools & Capabilities

37 tools across the lifecycle:

| Tool area | What it does |
|---|---|
| Setup | `setup_infrastructure` buys branded lookalike domains, creates mailboxes and starts warmup; `infrastructure_status` reports setup and warmup progress and per-mailbox send readiness |
| Campaigns | `plan_campaign`, `launch_campaign`, `campaign_results`, `list_campaigns`, `pause`, `pause_all`, `resume`, `experiment` |
| Replies and inbox | `inbox`, `thread`, `reply`, `mark`, `label_thread`, `list_messages`, `ack_message` |
| Leads | `add_leads`, `list_leads`, `update_lead`, `suppress_lead` |
| Metrics | `metrics` (account-wide totals), `activity` |
| Webhooks | `get_webhooks`, `configure_webhook` |
| Account and surfaces | `account`, `create_checkout_link`, `cancel_subscription`, `get_connected_apps`, `disconnect_app`, `get_dashboard`, `configure_dashboard`, `get_byo_domains`, `configure_byo_domain`, `contact_operator`, `submit_feedback` |

Test mode exercises the full surface without spending on live sending.

## Installation

Hosted remote MCP (recommended, no build):

```bash
claude mcp add --transport http coldrig https://api.coldrig.dev/mcp --scope user
```

Then run `/mcp` inside Claude Code and choose Authenticate. Codex: `codex mcp add coldrig --url https://api.coldrig.dev/mcp && codex mcp login coldrig`. Any other MCP client: point it at the URL with no header and approve the sign-in.

```json
{
  "mcpServers": {
    "coldrig": {
      "type": "http",
      "url": "https://api.coldrig.dev/mcp"
    }
  }
}
```

API key instead of sign-in: create an account with `POST https://api.coldrig.dev/signup` and send the token as `Authorization: Bearer YOUR_TOKEN`.

CLI, MCP over stdio (bridges to the same hosted endpoint):

```bash
npx agent-cold-email mcp
```

## Configuration

A new account starts in test mode: campaigns launch as a simulation and nothing reaches a real inbox. Going live is self-serve - `create_checkout_link` (or `POST /checkout`) returns a Stripe payment link and `setup_infrastructure` starts the real mailbox setup. Cold-email discipline still applies: warmup before volume, low daily send counts per mailbox, and reply handling to protect deliverability - the tools enforce the workflow, but the operator sets the cadence.

## Business Relevance

- **Founders without sales ops** get a complete outbound stack operated by the agent they already run
- **Agencies** stand up isolated sending infrastructure per client without touching client domains
- **Sales teams** get sequence launches and reply loops in chat rather than in a separate tool
- **Deliverability-conscious senders** get monitoring and warmup as built-in tools, not bolt-ons

## Integration with CorpusIQ

CorpusIQ's email connectors (Gmail via media@ and info@) are the inbound intelligence layer - lead identification, response tracking, and triage. ColdRig is the outbound execution layer - domains, warmup, sequences, sending.

The composed workflow: CorpusIQ mines and qualifies targets from inbound and market signals; ColdRig's agent runs the outbound sequence on isolated infrastructure; replies land back in the monitored inbox where CorpusIQ's triage picks them up. The two surfaces never share a domain, so outreach reputation stays separate from business-critical inbox reputation.

## Limitations

- Test mode is free; live sending is $49/month for 3 mailboxes, $6/month for each additional mailbox
- Package at v0.2.2 on npm; the hosted server reports v0.3.0
- Cold email compliance (CAN-SPAM, GDPR) remains the operator's responsibility
- No inbox-placement or deliverability guarantees
