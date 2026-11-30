---
title: "Achiral MCP - Team Memory That Explains Itself"
description: "Nine tools and six scopes over an ACT-R memory model, with the full tool list readable before sign-in."
category: "Productivity"
stars: "n/a (closed product, no public repository; the mcp.so card was stamped 2026-11-30T04:19Z and the endpoint reports itself as achiral-chiro 1.0.0)"
added: 2026-11-30
source: "mcp.so feed card achiral stamped 11/30/2026, 04:19 AM; keyless initialize and tools/list on https://mcp.achiral.ai/mcp 2026-11-30; the discovery manifest, the tool-schema document and the protected-resource metadata read the same day; the MCP docs page (documentation version 3.14.0) and the pricing page read 2026-11-30"
relevance: "★★★"
tags: [memory, knowledge-base, act-r, oauth, scopes, org-memory, remote-mcp]
last_updated: "2026-11-30"
---

# Achiral MCP

**Most memory servers in this catalog ask one question: how does an assistant remember this conversation. Achiral answers a different one: how does a company remember its own decisions, and how does an assistant prove where a memory came from. It is an organisation memory product with a per-seat price, an ACT-R model borrowed from cognitive psychology underneath, and an MCP server that exposes nine tools split across six scopes, including one scope that exists only to inspect provenance. The server also publishes its full tool list to an unauthenticated caller, which is why this entry can describe the surface without an account.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.achiral.ai/mcp
Server:        achiral-chiro 1.0.0, title "Achiral MCP Server", protocol 2025-06-18
Auth:          bearer token with the acm_ prefix
Scopes:        knowledge:read, insights:read, memory:read, memory:write,
               memory:control, actions:request
Discovery:     unauthenticated tools/list true; execution requires the token
Metadata:      https://mcp.achiral.ai/.well-known/oauth-protected-resource
Docs:          https://achiral.ai/docs/integrations/mcp
Pricing:       Founder free for up to 2 seats; Team $30/seat/month graduated
               from seat 11; agents $10/month each; apps $19/month each
```

## The tool list answers without a token

Three facts were measured on 2026-11-30 rather than read from a listing.

A **keyless `initialize`** to `https://mcp.achiral.ai/mcp` answered **200** on protocol **2025-06-18**, naming the server `achiral-chiro`, version `1.0.0`, with `_meta` carrying `ai.achiral/discoveryOnly: true` and the sentence *"Tool execution requires an Achiral MCP bearer token."* No session id was issued, so the transport is stateless.

A **keyless `tools/list`** on the same endpoint answered **200** with all nine tools, complete input schemas and per-tool annotations. The discovery manifest states the design outright: `discovery.unauthenticatedToolsList: true` with `executionRequiresAuthentication: true`. That is the right shape for a catalog: a client can render the capability, a person can read what would be granted, and nothing runs until the token exists.

The **protected-resource document** answered **200** naming the resource `https://mcp.achiral.ai/mcp`, the authorization server `https://achiral.ai`, header bearer transport and the same six scopes. The schema document itself sits at `/.well-known/achiral-mcp-tools.json`, a third of the way to a machine-readable contract, and the documentation page points at it beside an OpenAPI specification and an `auth.md`.

## Nine tools, and the scope each one needs

| Tool | Read-only | Needs scope | What it does |
|---|---|---|---|
| `search_knowledge_base` | yes | `knowledge:read` | Search the organisation's policies and documents, up to 20 results, optional category filter |
| `get_active_insights` | yes | `insights:read` | Stalled work, pending approvals, owner gaps, recurring bottlenecks, filterable by severity |
| `get_workflow_status` | yes | `insights:read` | Active workflows across tasks, approvals, deals, tickets and projects |
| `recall_memory` | yes | `memory:read` | Recall memories for the organisation or an allowed agent |
| `remember_memory` | no | `memory:write` | Write a memory under the organisation's write policy |
| `reinforce_memory` | no | `memory:control` | Mark an existing memory as useful |
| `explain_memory` | yes | `memory:control` | Provenance, source evidence, activation metadata and suppression state |
| `list_available_actions` | yes | `actions:request` | The action types the assistant may request |
| `request_action` | no, `destructiveHint: true` | `actions:request` | Ask the platform to perform an action through the configured approval flow |

Three details in that table matter more than the count.

**`explain_memory` is a read that needs a control scope.** Inspecting where a memory came from is treated as an administrative act, not a read. That is deliberate: provenance shows source evidence and suppression state, which is exactly the view an operator wants when a memory is wrong and exactly the view a careless client should not hold.

**`reinforce_memory` cannot be done with `memory:write`.** Writing a new memory and strengthening an old one are separate grants, so a connection that is allowed to add context is not automatically allowed to bias what the organisation already believes.

**`request_action` is the only destructive tool, and it does not act directly.** It files a request into an approval flow the platform runs. The scope is called `actions:request`, not `actions:execute`, and the tool description says the action is performed by the platform after approval.

## The model underneath is the product

Achiral's documentation describes memory in the vocabulary of **ACT-R**, the cognitive architecture: procedural, episodic, semantic and flashbulb memory, a core memory per workspace, habits with templates and performance counters, a reflection loop and preference calibration. Whether the implementation matches the theory is not something a keyless probe can settle, and this guide does not claim it does. What is checkable is that the API and the tool names follow it: memories carry activation metadata, they are reinforced rather than overwritten, and there is a suppression state a person can inspect.

The second architectural point is the one worth stealing. Achiral is both an MCP server and an MCP client: an admin registers a server under **Settings → Model → MCP servers**, then creates an **MCP source** under **Settings → Connectors → MCP** that snapshots that server's resources into memory on a schedule. The documentation names the useful cases directly, durable context such as repositories, runbooks, changelogs and datasets. In other words, memory sits in front of the MCP servers rather than beside them, and the thing an agent recalls is a snapshot with a refresh cadence rather than a live read.

## Pricing, and what is not verified

The pricing page is unusually specific. **Founder** is free for up to **2 seats**. **Team** is **$30 per seat per month** with graduated bands from seat 11: Spark 1-10, Seed 11-25, Rise 26-50, Boost 51-100, Scale 101-250, Grow 251-500, each later band billed at its own lower rate, and **Custom** for 501 and above. **Memory Agents** add **$10 per agent per month**, **Memory apps** **$19 per published app per month**, and the **Memory API** is included with Memory seats. The page states there is no token metering, which is the line that makes per-seat pricing legible to an operator.

Every member gets one personal assistant and the organisation gets one shared assistant, both of which act on shared memory and, per the page, always with approval.

The compliance posture is stated in progress rather than finished: **SOC 2 Type II and ISO 27001 both in their observation period**, GDPR controls in place, and **HIPAA BAAs not yet offered**. A regulated buyer should read that as "not yet", not "no".

Two things are not verified here, and neither is a defect. No account was created, so the nine tools are confirmed from the public schema and not driven, and the approval flow behind `request_action` is documented rather than observed. And the pricing page does not say in one sentence whether MCP access follows the seats or the API add-on, though it does say the Memory API is included with seats; a buyer should confirm that before quoting it internally.

## Why it earns an entry

The catalog already carries persistent memory for agents, personal recall and workspace notes. Achiral is the first entry aimed at the other end: memory that a team shares, with a write policy, provenance a person can read, and an approval flow between an assistant and the actions it wants to take. The unauthenticated tool list is a bonus, not the argument. The argument is that the three memory scopes make it possible to say yes to recall, no to reinforcement, and ask-me-first for actions, which is the conversation every operator eventually has with their agent.
