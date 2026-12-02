---
title: Architecture
description: "How CorpusIQ connects the AI tools you already use to your business systems, with read-only retrieval and a cited source for every number."
last_updated: "2026-12-02"
---

# Architecture

CorpusIQ is one connection between the AI tools people already use and the business systems they ask about. A question arrives from ChatGPT, Claude, Perplexity, a configured Slack or Teams host, or another MCP client. CorpusIQ works out what the question needs, reads the authorized systems, and returns results with the source of every number attached.

This page describes the logical design. It is not a deployment or network map, and it is not a claim that every connector is enabled for every customer.

## The path a question takes

Five stages, each with a boundary that limits what crosses it.

1. **Ask and receive.** The AI client owns the conversation and the model call. CorpusIQ returns answers, charts, dashboards and structured tool results, and the presentation follows what the client can display.
2. **Authorize and expose.** Capabilities are published as typed tools over MCP on HTTPS. The client sees what it is allowed to call. Entitlement checks and account scope are applied per request.
3. **Understand and coordinate.** The CorpusIQ intelligence layer works out what the question needs, which sources can answer it, and how to reconcile them.
4. **Retrieve and normalize.** Vendor-specific adapters translate each request for the target system, handle pagination and responses, normalize the shape of the data, and report vendor errors explicitly instead of guessing around them.
5. **Read connected systems.** The customer's own systems answer. Vendor APIs retain source-of-record ownership.

## Three boundaries

| Boundary | What stays on each side |
|---|---|
| Client and model | The client owns the conversation and the model call. The selected AI receives authorized context for the current request, and its own plan and retention rules apply from there. |
| CorpusIQ service | Coordinates business questions across authorized sources and exposes capabilities and results, not its internal methods. One connection covers every authorized capability. |
| Customer and vendor | Business systems stay the source of record. Retrieval tools do not modify vendor records. |

## What the intelligence layer does

It is the part that makes two answers from two systems agree: question understanding, business context, metric consistency, source selection, cross-source workflows, and validation with citations. What it does not expose is how it does any of that. Prompts, routing, scoring and workflow recipes are not part of the public surface.

## Customer-controlled context

Business definitions belong to the customer:

- **Metric specifications** give one definition of a number, so the same question produces the same answer in every tool.
- **Source-of-truth declarations** state which system wins when two systems disagree.
- **Canonical facts and decisions** record the context an answer depends on.

These controls manage configuration inside CorpusIQ. They never write to a vendor record.

## Where it runs

| Role | Services |
|---|---|
| Execution | Container apps for connector, skills and chat services; Google Cloud Run for the application API; Vercel for the website, dashboard and documentation |
| Protected state | Key Vault for secrets and service-side tokens; Azure Cosmos DB for scoped service state; Supabase for identity and application data |
| Operational visibility | Application Insights and Log Analytics for request, dependency and failure signals, usage and audit records |
| Delivery | Version-controlled application code, automated validation, staged releases, container build and deployment workflows |

A hosting label is not a network or residency guarantee. Individual resource names and deployment details are deliberately omitted.

## What it does not do

- Direct MCP fetches live and does not retain raw customer files or full connector response payloads. Operational logs can hold query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.
- External retrieval is read-only, and retrieval tools cannot modify a vendor record. CorpusIQ configuration controls can write scoped platform state inside CorpusIQ itself, which is how connection settings and business definitions are saved.
- There is no data warehouse and no copy of your systems. Optional indexed search has a separate storage lifecycle.
- CorpusIQ does not use customer data to train models.
- The selected AI provider receives the context for the request. What happens after receipt follows that provider's plan and settings, not ours.

## Related

- [Security](../security/) for authentication, encryption and compliance posture
- [How It Works](../how-it-works/) for query execution detail
- [Connectors](../connectors/) for the systems you can connect
