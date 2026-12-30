---
title: "Apiosk MCP - AI-Native Payments for Tools & APIs"
description: "Discover, pay for, execute, and publish monetized APIs directly from AI agents. Per-call settlement in USDC over x402. 42 tools including wallet management"
date: 2026-08-12
source: mcp.so
source_url: https://mcp.so/servers/apiosk
category: Developer Tools / Commerce
rating: ★★
status: active
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/apiosk-mcp/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# Apiosk MCP Server

## What is Apiosk?

A data-buying layer for AI assistants. Apiosk finds data sources for a question, shows one total price before a purchase, and returns the source documents with the actual charge. You connect it through the hosted MCP server, the app, or the buyer API.

The server changed shape since this page was first written. The MCP surface now runs the Ask workflow - find matching sources, quote one total price ceiling, approve, then read the saved results - over a hosted Streamable HTTP endpoint, and the npm package `@apiosk/mcp` is at 2.0.0 (published September 28, 2026). The repository's main branch tracks 3.0.0, which the maintainers note is not the same as a published or deployed version.

**Category:** Developer Tools / Commerce  
**Author:** obcraft  
**Added:** August 12, 2026

## Why It Matters for Operators

Apiosk prices the purchase before anything is bought: the assistant proposes a plan with one total price ceiling, and the person approves that exact quote in the interactive card.

For operators, the significance is:
1. **One price before the spend** - preparation never approves a purchase; the quoted total is a spending ceiling across the sources in the request
2. **Pay for the data call, not another seat** - the account is billed for the sources it actually bought
3. **Source-backed results** - results keep source dates, citations, coverage and gaps
4. **Bounded connections** - a connection carries a per-request and daily limit, changeable or revocable under Integrations in the app

## Connection Details

```json
{
  "mcpServers": {
    "apiosk": {
      "type": "http",
      "url": "https://mcp.apiosk.com/mcp"
    }
  }
}
```

**Transport:** Streamable HTTP (hosted, account OAuth); a local stdio package also exists at `npx -y @apiosk/mcp`  
**Auth:** Account OAuth for the hosted endpoint; an organisation API key for server integrations with no person in the loop  
**Pricing:** Billed for the data purchased after approval; the connection's limits bound the spend

## Key Tools

The documentation lists four tools the assistant sees:

| Tool | Purpose | Can buy data? |
|------|---------|---------------|
| `apiosk_sources` | Browse and filter the source directory | No |
| `apiosk_discover` | Plan a question, price it, or ask for missing context | No |
| `apiosk_execute` | Continue a saved task using a returned action | Only after purchase approval |
| `apiosk_status` | Read saved status, results and charges | No |

The interactive card has a separate approval action that the person uses to approve the displayed total price ceiling. The repository's 3.0.0 README describes a wider Ask toolset (36 public tools plus six private component operations); the published npm package is 2.0.0.

## Verified Use Cases

1. **Source-backed company lookup** - Ask about a company; Apiosk matches a verified register (the docs use the KVK Dutch business register) and prices the call before it runs
2. **Priced research plans** - `apiosk_discover` returns a plan and a total; the person approves the exact quote, then `apiosk_status` reads the result
3. **Bounded spending** - Per-request and daily limits on the connection, plus revocation under Integrations
4. **Missing-context recovery** - `needs_input` and `needs_selection` return the missing fact or candidate list so the saved task continues instead of a new purchase

## CorpusIQ Integration Opportunity

**Priority: LOW (monitor only).** Apiosk is an agent data-buying layer rather than a system of record: it prices and buys one sourced answer per question, and it does not overlap with CorpusIQ's connectors.

- **Watch item**: whether business-data sources (credit, firmographic, accounting, analytics) enter the Apiosk catalogue where a CorpusIQ workflow could price one call against a connected ledger
- **Pattern**: a quote-then-approve purchase flow is the shape any paid data step needs
- **Not a connector competitor**: CorpusIQ reads the sources an operator already owns; Apiosk buys individual lookups

## Verdict

**★★★☆☆ Now an agent data-buying workflow, not a payments rail.** The Ask workflow - quote one total, approve, read sourced results - is a cleaner product than the wallet-and-publish shape this page first described. Currently populated with developer, public-register and DeFi sources; business-data sources are the missing piece.

## Resources

- **Homepage:** https://apiosk.com/
- **Documentation:** https://docs.apiosk.com/
- **MCP server docs:** https://docs.apiosk.com/mcp/overview
- **Repository:** https://github.com/obcraft/apiosk-mcp
- **npm:** https://www.npmjs.com/package/@apiosk/mcp
- **mcp.so:** https://mcp.so/servers/apiosk
