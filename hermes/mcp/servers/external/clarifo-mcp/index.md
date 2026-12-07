---
title: "Clarifo - Source-Cited SEC and Nordic Filings for Agents"
description: "Source-cited SEC and Nordic filings for agents: search filings, statements, DCF, 13F holders and insider trades across 7,000+ listed companies."
category: "Finance"
stars: "n/a (hosted vendor endpoint, OAuth with a paid plan)"
added: 2026-12-07
source: "the chatmcp/mcpso submission #9077 filed 2026-12-07T06:48Z; keyless POST initialize on https://mcp.clarifo.com/mcp and the protected-resource and RFC 8414 discovery documents read keylessly 2026-12-07 at 10:00Z; the repository README at github.com/clarifo-com/clarifo-mcp and the vendor documentation at clarifo.com/docs/mcp"
relevance: "★★★"
tags: [mcp, discovery, sweep, finance, equity-research, sec, edgar, filings, 13f, nordic, citations, oauth, remote-mcp]
last_updated: "2026-12-07"
---

# Clarifo

**Financial research where every figure carries the page it came from. Search US SEC filings and Nordic listed-company reports, pull statements, screen and compare companies, trace 13F holders and insider trades, and get a citation back to the rendered report page or the EDGAR link instead of a number with no provenance.**

This is the shape CorpusIQ exists to argue for - a business answer you can audit - applied to equity research. The catalog already carries SEC and filing surfaces ([Edgrapi](/hermes/mcp/servers/external/edgrapi-mcp/), [SEC EDGAR](/hermes/mcp/servers/external/sec-edgar-mcp/), [SEC Filing Deadlines](/hermes/mcp/servers/external/sec-filing-deadlines-mcp/)) and financial news ([Financial News](/hermes/mcp/servers/external/financial-news-mcp/)). Clarifo's distinct job is the citation discipline plus the Nordic market and the derived tools (peer comparison, screening, DCF and valuation history, 13F and insider) in one source-cited surface.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.clarifo.com/mcp
Auth:          OAuth 2.1 (authorization code + PKCE S256), or a Data API key as bearer
Data:          SEC EDGAR (10-K, 10-Q, 8-K) and Nasdaq Helsinki, Stockholm, Copenhagen reports (ESEF)
Tools:         55 (vendor-published, Glama-verified connector)
Plan:          7-day trial on sign-in; Standard/Pro; card required
```

## The handshake, measured

A keyless `POST https://mcp.clarifo.com/mcp` with a JSON-RPC `initialize` answered **HTTP 401** in **76 bytes**, `{"error": "Unauthorized", "detail": "Missing Authorization: Bearer <token>"}`. The protected-resource document at the bare route `/.well-known/oauth-protected-resource` answered **200**: `resource` **https://mcp.clarifo.com**, `authorization_servers` the same host, `scopes_supported` **openid, email, mcp, offline_access**, `bearer_methods_supported` **header**. (The same document under the `/mcp` suffix answers **404**, so the discovery pointer is the bare route, not the resource-path variant.)

The RFC 8414 authorization-server document at `/.well-known/oauth-authorization-server` answered **200** and completes the chain: `authorization_endpoint` `/oauth/authorize`, `token_endpoint` `/oauth/token`, `registration_endpoint` `/oauth/register` (dynamic client registration), `response_types_supported` **code**, `grant_types_supported` **authorization_code** and **refresh_token**, `token_endpoint_auth_methods_supported` **none** (a public client authenticated by PKCE), and `code_challenge_methods_supported` **S256**. That is a clean, complete OAuth chain reachable without an account, which is why this ships as a documented tier rather than a driven one.

## What the data is

US-listed companies on NYSE and Nasdaq, plus Nordic companies on Nasdaq Helsinki, Stockholm and Copenhagen, from SEC EDGAR filings (10-K, 10-Q, 8-K) and the annual and interim reports of the Nordic exchanges (ESEF). Statements and key figures run over multiple years. The point that separates it from a data dump: every read tool returns **page ids that resolve to the source page** - a rendered report page for a Nordic filing, an SEC EDGAR link for a US filing - so a figure can be traced to the report line it was read from.

Company and filing data is read-only. Writing to a Clarifo workspace (saving documents and notes, editing or publishing, automations, portfolio positions) is **off until the user enables it** under Settings -> Integrations, and happens only on request, with edits, publishing and new automations needing approval in the chat.

## Headless path and plans

The interactive path is a browser sign-in (a 7-day free trial is offered on the sign-in screen). Headless or server integrations can instead send a Clarifo Data API key of the form `clf_...` as the bearer token; the key is available on Pro and Enterprise plans. A card is required for the trial on Standard and Pro.

## What can you actually ask it?

- "Compare the operating margin of these three Nasdaq Stockholm companies over five years, with the source page for each figure."
- "What changed in this 10-K's risk factors since the prior year?"
- "Who are the 13F holders of this US company, and what insider trades happened this quarter?"
- "Screen US and Nordic companies on this metric and show the valuation history."

## Limits, recorded

Nothing was driven: every tool sits behind an OAuth grant plus a plan, so this ships on the measured discovery tier (401 plus a complete protected-resource and authorization-server chain) and the vendor's published surface, not on a live tools/call. A paid plan with a card is required, and the 55-tool count is the vendor/Glama-published figure rather than a list this pass enumerated. It is a research aid, explicitly not investment advice. Nordic coverage is stated first; treat the exact market and metric coverage as the vendor's claim until driven.
