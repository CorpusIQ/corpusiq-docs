---
title: "Aries MCP - 147 Stock Market Tools and a Brokerage"
description: "One OAuth grant for 147 published tools, paper-trading accounts included, and no API key to paste anywhere."
category: "Finance"
stars: "n/a (closed product, no public repository; the full tool list is published at finance.dev/mcp-server/tools.md and runs to 147 tools)"
added: 2026-11-30
source: "mcp.so feed card aries stamped 11/30/2026, 06:49 AM; keyless initialize on https://mcp.aries.com/mcp answered 401 with an in-body six-step OAuth walkthrough on 2026-11-30; protected-resource and authorization-server metadata read the same day; the tool list, the connection guide and llms.txt read the same day"
relevance: "★★★"
tags: [finance, stocks, options, trading, brokerage, market-data, oauth, prediction-markets, remote-mcp]
last_updated: "2026-11-30"
---

# Aries MCP

**This catalog carries plenty of market data behind a key. Aries is the first brokerage where the MCP surface is the product rather than a side entrance: one OAuth connection holds the user's accounts, balances, positions and orders beside real-time quotes, options chains, fundamentals, SEC filings, transcripts and prediction markets. The published tool list runs to 147 tools in 19 sections, the connection needs no API key at all, and the server ships paper-trading accounts so the first order a person places through an assistant can be a simulation. The trade is the same one every account-level grant makes: the consent screen approves the brokerage, not a capability.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.aries.com/mcp
Transport:     Streamable HTTP, session per connection
Auth:          OAuth 2.1 authorization code with PKCE, dynamic client registration
               no API key, no client id (Microsoft Copilot Studio excepted)
Tools:         147 published, across 19 sections; 10 flagged "Changes your account"
Scopes:        scopes_supported is empty on the protected-resource and the
               authorization-server documents
Docs:          https://finance.dev/mcp-server and https://finance.dev/mcp-server/tools
API:           https://api.aries.com, the same vendor's OAuth2 REST API
```

## The 401 that teaches the client how to connect

A keyless `initialize` answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://mcp.aries.com/.well-known/oauth-protected-resource/mcp"`, and then the body did something no other server in this catalog has done: it returned the connection procedure as JSON-RPC data.

```json
{"oauth_discovery": {
  "message": "This MCP server requires OAuth 2.1 authentication. Follow the steps below to obtain a bearer token.",
  "steps": [
    {"step": 1, "url": "https://mcp.aries.com/.well-known/oauth-protected-resource"},
    {"step": 2, "url": "https://mcp.aries.com/.well-known/oauth-authorization-server"},
    {"step": 3, "method": "POST", "url": "https://mcp.aries.com/register",
     "body": {"redirect_uris": ["http://localhost/callback"],
              "grant_types": ["authorization_code", "refresh_token"],
              "token_endpoint_auth_method": "none"}},
    {"step": 4, "method": "GET (browser redirect)", "url": "https://mcp.aries.com/authorize"},
    {"step": 5, "method": "POST", "url": "https://mcp.aries.com/token"},
    {"step": 6, "header": "Authorization: Bearer <token>"}
  ]}}
```

The documents behind those steps answer as advertised. The **protected-resource document** returned **200** naming the resource, the authorization server `https://mcp.aries.com/` and header bearer transport. The **authorization-server document** returned **200** with `authorize`, `token` and `register` endpoints, the `code` response type, `authorization_code` and `refresh_token` grants, **S256** as the only challenge method, `none` and `private_key_jwt` token authentication, and `client_id_metadata_document_supported: true`, which lets a client present a metadata document instead of registering.

That is a complete RFC 9728 plus RFC 8414 chain with anonymous dynamic registration, which is the correct shape for a client that has no vendor relationship. The token still needs a person to sign in and click allow.

## 147 tools, 19 sections

The vendor publishes the full list, so the surface is countable rather than described.

| Section | Tools | Section | Tools |
|---|---|---|---|
| Prediction markets | 20 | Financial statements | 8 |
| Options | 16 | Calendars and corporate events | 8 |
| Stock prices and market data | 15 | Indices | 7 |
| Alternative data | 12 | SEC filings and ownership | 7 |
| Analyst ratings and estimates | 10 | Watchlists | 5 |
| Accounts and orders | 9 | Market movers and sectors | 5 |
| Company research | 4 | Economy | 4 |
| Earnings calls and presentations | 4 | Technical analysis | 4 |
| ETFs | 4 | News and sentiment | 3 |
| Stock screener | 2 | | |

The sections that decide whether this fits a business are the ordinary ones. **Accounts and orders** carries `get_user_accounts`, `get_account_balances`, `get_account_positions`, `get_account_orders`, `preview_order` and the three order-write tools. **Financial statements** separates `get_income_statements`, `get_cash_flow_statements`, `get_financial_ratios` and `get_revenue_breakdown`. **SEC filings and ownership** includes `get_sec_filings`, `get_insider_transactions` and `get_institutional_ownership`.

The sections that make it unusual are the long tail. **Alternative data** reaches `get_company_congressional_trading`, `get_company_lobbying`, `get_company_usa_spending`, `get_company_h1b_visa_application`, `get_stock_uspto_patent`, ESG history and `get_supply_chain`. **Prediction markets** is a full trading surface, not a reader: search events, read live prices and election maps, then `place_prediction_order`, `replace_prediction_order`, `cancel_prediction_order` and `mass_cancel_prediction_orders`.

## Order safety is an instruction, not a lock

Ten tools are marked **Changes your account**: `place_order`, `update_order`, `cancel_order`, `create_watchlist`, `update_watchlist`, `delete_watchlist`, `place_prediction_order`, `replace_prediction_order`, `cancel_prediction_order` and `mass_cancel_prediction_orders`.

The vendor's own description of the safety model is worth quoting precisely, because it is a convention rather than a control: *"The order tools tell the AI to show the user each order and wait for their OK before placing it."* Nothing at the socket refuses an unconfirmed order. A client that ignores instructions, or a prompt that convinces a model to skip the confirmation, reaches a real brokerage order with the same token that reads balances. That is the normal shape for a trading server and it is the reason the next paragraph matters.

**Paper trading is included**, through Aries simulation accounts. `get_user_accounts` returns them beside live accounts. Connecting a simulation account first is the only way to watch how a specific client handles `preview_order`, the confirmation step and the write tools without risking money, and it should be the first thing anyone does after the consent screen.

## Two endpoints, two different servers

The mcp.so card points at `finance.dev`, and `finance.dev/mcp` is a **different server**: a keyless `initialize` there answered **200** over SSE as `Finance.dev by Aries`, with instructions about answering questions from *public site content* and resources carrying skill guidance. It is a documentation search surface for the vendor's own site.

The market and brokerage server is `https://mcp.aries.com/mcp`, which answers **401** until the OAuth flow completes. Both names are the same product per the vendor's own `llms.txt`, which also states the canonical endpoint. So a person who adds `finance.dev/mcp` as a connector gets site search and no quotes, and the guide records that as a listing defect rather than a product defect: the correct URL is one line away in the same documentation.

## What is not verified, and what a buyer should ask

No account was created, so the **147 tools are the published list** and not a live `tools/list`, which is unreachable without a token. Behaviour on the write path is therefore documented, not observed.

The scope question is the one to settle before connecting a real account. **`scopes_supported` is empty** on both the protected-resource document and the authorization-server document. Nothing in discovery says whether a grant covers reading quotes, reading positions, or placing orders. Compare this catalog's OAuth servers that publish two, four or eight named scopes: there, an operator can grant the smallest set the job needs. Here there is one grant and it is the account, so the honest reading of an approval is "this assistant can now see my positions and place orders as me".

Practically that means four things: connect a **simulation** account first; check whether the client you use honours the confirmation instruction before pointing it at a funded account; revoke the connection in the Aries console when the session is over rather than relying on the token expiring; and treat a Copilot Studio deployment as a separate project, because it is the one client the vendor says needs its own client id and manual OAuth setup.

## Why it earns an entry

The catalog's finance shelf is deep in readers: quotes, fundamentals, filings, analyst estimates. Aries is the first entry where the same connector that reads a balance sheet can also place a covered call, with paper trading to rehearse on and a published, countable tool list to plan against. For an operator who already keeps the portfolio beside the business in one chat, that is the difference between asking an assistant what a position is worth and asking it to rebalance.
