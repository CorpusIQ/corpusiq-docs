---
title: "CorpusIQ Architecture Overview"
description: "How CorpusIQ turns a business question into a cited answer: the five stages, the three boundaries, read-only retrieval, and customer-controlled definitions."
category: "Documentation"
tags: ["corpusiq architecture", "mcp endpoint", "connector layer", "data flow", "system design", "ai agent architecture", "oauth architecture"]
last_updated: "2026-12-02"
canonical: "https://www.corpusiq.io/architecture"
robots: "index,follow"
---
# Architecture

CorpusIQ connects the AI tools people already use to the business systems they ask about, through one MCP endpoint. A question arrives from ChatGPT, Claude, Perplexity, a configured Slack or Teams host, or another MCP-compatible client. CorpusIQ works out what the question needs, reads the authorized systems, and returns results with the source of every number attached.

This page describes the logical design. It is not a deployment or network map, and it is not a claim that every connector is enabled for every customer: availability depends on plan, channel and source authorization.

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    AI Clients                            │
│  ChatGPT · Claude · Perplexity · Cursor · Hermes         │
└────────────────────┬────────────────────────────────────┘
                     │ MCP over HTTPS
┌────────────────────▼────────────────────────────────────┐
│              CorpusIQ MCP Endpoint + API                 │
│           corpusiq.io/mcp/direct-connection              │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ OAuth 2.0    │  │ Tool Registry│  │ Intelligence  │  │
│  │ Device Flow  │  │ + Skills     │  │ Layer         │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                 Connector Layer                          │
│  Vendor-specific adapters, one per authorized system     │
│  Commerce · Finance · CRM · Ads · Email · Files          │
└────────────────────┬────────────────────────────────────┘
                     │ Read-only retrieval
┌────────────────────▼────────────────────────────────────┐
│              Customer Business Systems                   │
│     Source of record. Retrieval tools never modify.      │
└─────────────────────────────────────────────────────────┘
```

## The path a question takes

Five stages, each with a boundary that limits what crosses it.

1. **Ask and receive.** The AI client owns the conversation and the model call. CorpusIQ returns answers, charts, dashboards and structured tool results, and the presentation follows what the client can display.
2. **Authorize and expose.** Capabilities are published as typed tools over MCP on HTTPS. The client sees what it is allowed to call, and entitlement checks and account scope are applied per request.
3. **Understand and coordinate.** The intelligence layer works out what the question needs, which sources can answer it, and how to reconcile them.
4. **Retrieve and normalize.** Vendor-specific adapters translate each request for the target system, handle pagination and responses, normalize the shape of the data, and report vendor errors explicitly instead of guessing around them.
5. **Read connected systems.** The customer's own systems answer. Vendor APIs retain source-of-record ownership.

## Three boundaries

| Boundary | What stays on each side |
|---|---|
| Client and model | The client owns the conversation and the model call. The selected AI receives authorized context for the current request, and its own plan and retention rules apply from there. |
| CorpusIQ service | Coordinates business questions across authorized sources and exposes capabilities and results, not its internal methods. One connection covers every authorized capability. |
| Customer and vendor | Business systems stay the source of record. Retrieval tools do not modify vendor records. |

## Key Components

### MCP Endpoint
The single entry point for all AI interactions. Implements the Model Context Protocol specification and supports `tools/list`, `tools/call`, `resources/list`, `resources/read`, `prompts/list`, and `prompts/get`.

### Authentication Layer
OAuth 2.0 Device Authorization Grant for AI agents and MCP clients, with refresh token rotation. Email-based authentication for chat users. Each data source connection requires its own one-time OAuth authorization, and every connection can be revoked from the dashboard.

### Connector Layer
Individual adapters, one per supported business system. Each connector handles authentication, retrieval, pagination, normalization and error reporting for its specific API. The connector list is published at [Connectors](../connectors/), and what is enabled depends on plan and source authorization.

### What the intelligence layer does
It is the part that makes two answers from two systems agree: question understanding, business context, metric consistency, source selection, cross-source workflows, and validation with citations. What it does not expose is how it does any of that. Prompts, routing, scoring and workflow recipes are not part of the public surface.

### Customer-controlled context
Business definitions belong to the customer:

- **Metric specifications** give one definition of a number, so the same question produces the same answer in every AI tool.
- **Source-of-truth declarations** state which system wins when two systems disagree.
- **Canonical facts and decisions** record the context an answer depends on.

These controls manage configuration inside CorpusIQ. They never write to a vendor record.

### Data Flow

1. AI agent sends a query via MCP
2. MCP endpoint authenticates the request and checks entitlement
3. Tool registry and the intelligence layer select the connector or connectors
4. Connectors retrieve live data from the source APIs
5. Data is normalized, reconciled and returned with source references
6. The agent presents the answer to the user

## Security Model

- Read-only external-source retrieval with separately annotated management/control-plane writes
- OAuth 2.0 with refresh token rotation
- Device flow prevents credential exposure
- HTTPS/TLS for all connections
- Scoped access per data source, revocable at any time
- Audit logging of queries and tool calls

## Where it runs

| Role | Services |
|---|---|
| Execution | Container apps for connector, skills and chat services; Google Cloud Run for the application API; Vercel for the website, dashboard and documentation |
| Protected state | Key Vault for secrets and service-side tokens; Azure Cosmos DB for scoped service state; Supabase for identity and application data |
| Operational visibility | Application Insights and Log Analytics for request, dependency and failure signals, usage and audit records |
| Delivery | Version-controlled application code, automated validation, staged releases, container build and deployment workflows |

A hosting label is not a network or residency guarantee. Individual resource names and deployment details are deliberately omitted. CorpusIQ is a fully managed hosted service: the MCP endpoint runs on production infrastructure with no servers to manage and no software to install.

## What it does not do

- Direct MCP fetches live and does not retain raw customer files or full connector response payloads. Operational logs can hold query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.
- External retrieval is read-only, and retrieval tools cannot modify a vendor record. CorpusIQ configuration controls can write scoped platform state inside CorpusIQ itself, which is how connection settings and business definitions are saved.
- There is no data warehouse and no copy of your systems. Optional indexed search has a separate storage lifecycle.
- CorpusIQ does not use customer data to train models.
- The selected AI provider receives the context for the request. What happens after receipt follows that provider's plan and settings, not ours.

## Frequently Asked Questions

**Q: What is the CorpusIQ system architecture?**
A: CorpusIQ uses a three-layer design: AI clients (ChatGPT, Claude, Perplexity, Cursor) connect over MCP to the CorpusIQ endpoint, which routes each question through the connector layer to the authorized business systems. External retrieval is read-only. Each connection is authorized with its own provider consent, and CorpusIQ control-plane writes are separately named and do not modify vendor records.

**Q: How does data flow through CorpusIQ?**
A: The AI agent sends a question over MCP, the endpoint authenticates the request and checks entitlement, the intelligence layer selects the connectors, the connectors retrieve live data from the source APIs, and the normalized results come back with source references so the answer can be checked. Query and tool-call metadata is logged for audit.

**Q: Is CorpusIQ self-hosted or a managed service?**
A: CorpusIQ is a fully managed hosted service. The MCP endpoint runs on production infrastructure with automatic scaling, so there are no servers to manage and no software to install.

**Q: Does CorpusIQ store my business data?**
A: Direct MCP retrieval fetches live and does not retain raw customer files or full connector response payloads. Operational logs can hold query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days. Optional indexed search, where enabled, has its own separate storage lifecycle. Your systems remain the source of record.

**Q: Can CorpusIQ change the data in my business systems?**
A: No. Retrieval tools do not modify vendor records. CorpusIQ configuration controls can write scoped platform state inside CorpusIQ itself, which is how connection settings, metric specifications and source-of-truth declarations are saved.

## Internal Links

- **[CorpusIQ Security Overview](/security)** - Authentication, encryption and compliance posture
- **[How It Works](/how-it-works/)** - Query execution detail
- **[Connectors](/connectors/)** - The systems you can connect
- **[CorpusIQ Search Capabilities](/search)** - Natural language and cross-source queries
- **[CorpusIQ Reporting](/reporting)** - Instant reports and trend analysis
- **[CorpusIQ Onboarding Guide](/onboarding)** - AI chat and agent setup in 10 minutes
- **[MSR Governance Framework](/governance)** - Source of truth and audit controls

*Powered by CorpusIQ - the leading MCP platform for business data and AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
