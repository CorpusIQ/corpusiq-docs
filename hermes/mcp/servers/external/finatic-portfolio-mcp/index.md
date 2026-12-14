---
title: "Finatic Portfolio MCP: Read-Only Brokerage Data Over OAuth"
description: "Read-only brokerage data over per-account OAuth: balances, positions, orders, transactions and a 108-broker catalog."
category: "Business Operations"
stars: "n/a (hosted; public catalog keyless, account data via OAuth consent)"
added: 2026-12-14
source: "mcpservers.org /servers/finatic-portfolio-mcp read 2026-12-14 at 03:01 MST; POST initialize, tools/list and four tools/call requests on https://api.finatic.dev/mcp read 2026-12-14 between 10:00Z and 10:10Z; every figure quoted from a returned payload"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, finance, brokerage, portfolio, oauth, broker-catalog, read-only]
last_updated: "2026-12-14"
---

# Finatic Portfolio MCP

**The gap between "my AI can talk about investing" and "my AI can read my actual positions" is one OAuth consent per broker.** Finatic Portfolio MCP closes it with a hosted server that reads a user's connected brokerage accounts - balances, positions, orders and transactions - scoped to the connections the user has authorized. The public catalog and docs answer keyless; the account data answers only behind a per-connection token, and any change the assistant proposes is approved by the user in the Finatic dashboard, never executed from the chat.

## The handshake, measured

`initialize` answered **200** as **FinaticMCP 1.0.0** on protocol version **2025-11-25**, and issued an `Mcp-Session-Id`. `tools/list` answered **200** with **11** tools:

- Reads: `list_connections`, `get_connection_status`, `list_accounts`, `get_balances`, `get_positions`, `get_orders`, `get_transactions`, `get_company`, `get_manage_connections_link`
- Public: `list_brokers`, `list_docs`

The data tools are read (`get_balances`, `get_positions`, `get_orders`, `get_transactions`); the developer endpoint at `api.finatic.dev/mcp/developer` adds a propose-change path that a user approves in the dashboard.

## What it returned, driven

**The broker catalog, keyless.** `list_brokers` returned `total 108` venues as the first page of **50** (`next_cursor 50`): **27** exchanges and **23** brokers in that page, by auth kind **35** `api_key`, **10** `oauth`, **3** `username_password` and **2** `push_agent`, by maturity **27** `alpha`, **13** `ga` and **10** `beta`. Trading-enabled venues in the page include **Aries, Capital.com, Charles Schwab, cTrader, OANDA, Alpaca, eToro, MetaTrader 4/5, NinjaTrader, Robinhood, tastytrade, TradeStation, Trading 212, Webull, Rithmic, TradeLocker, Public and Binance.US**; read-only venues include **Interactive Brokers, PayPal, Brex, Currencycloud, Increase and Arkham**.

**The docs, keyless.** `list_docs` returned two LLM-facing URLs: *Finatic Documentation* (`finatic.dev/docs`) and *Finatic Institutions Catalog* (`finatic.dev/api/docs/institutions-catalog`).

**The account surface, gated.** `get_company` and `list_accounts` both answered **401 `invalid_token`** without a linked-user token, which is the contract: the catalog and docs are public, the account data is per-consent. A connected caller reaches `get_balances` / `get_positions` / `get_orders` / `get_transactions` through the same session.

## Limits, measured

- **Account data needs a linked user and per-account consent.** `get_company` and `list_accounts` returned **401 `invalid_token`** keylessly. Data exists only for broker connections the user has authorized; there is no aggregate across an unconnected account.
- **The catalog is paged.** `list_brokers` returned `total 108` but **50** rows with `next_cursor 50`; a full enumeration is a few calls.
- **It proposes, it does not execute.** Changes (API keys, webhooks, theme, portal config) are proposed by the assistant and approved by the user in the dashboard; the tools do not place trades even where `supports_trading` is true, that flag describes the venue, not a tool capability.
- **Maturity varies.** In the first page **27** venues are `alpha` and **10** `beta`; a workflow should not assume production stability across the catalog.

## Where this earns its place

This sits at **★★★☆☆** on the finance shelf, and it earns it precisely because it is read-only and consent-scoped: an operator can ask an assistant to read real balances and positions from a connected broker without handing over a credential that can trade. The public broker catalog of **108** venues is useful on its own for "which brokers can I even connect," and the per-connection status and manage-link tools let an agent walk a user through reconnection without leaving the chat. It is the read layer; the trade execution, where a venue supports it, stays outside the MCP surface.

## Frequently asked

### Do I need an API key?

Not for the catalog and docs: `initialize`, `tools/list`, `list_brokers` and `list_docs` answered **200** keyless. Reading real accounts needs a per-connection OAuth consent to a linked user.

### How many brokers can I connect?

**108** venues in the catalog returned by `list_brokers`, spanning **27** exchanges and brokers across `api_key`, `oauth`, `username_password` and `push_agent` auth kinds.

### Can the assistant place trades?

No. The tools read balances, positions, orders and transactions; the change path *proposes* and a user approves in the dashboard. A `supports_trading` broker flag describes the venue, not a tool that trades.

### What if I have not connected a broker yet?

`get_manage_connections_link` returns a short-lived link where the user connects, reconnects or removes broker connections.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
