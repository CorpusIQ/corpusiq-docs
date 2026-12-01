---
title: "Altitude MCP - Balances, Cards and Statements in Chat"
description: "Seventeen tools over a business operating account: balances, transactions, receipts and card controls, with card actions behind a separate write consent."
category: "Finance"
stars: "n/a (closed product; official MCP registry record xyz.altitude.mcp/mcp 1.0.0; directory card stamped 2026-11-30T12:22Z)"
added: 2026-11-30
source: "mcp.so feed card /servers/altitude-mcp, a keyless initialize on https://mcp.altitude.xyz/mcp the same day, the protected-resource document on both routes, the AuthKit authorization-server document, and the vendor overview, tool-reference and permissions pages on docs.altitude.xyz (the Markdown routes behind the Mintlify site), all read 2026-11-30 between 22:10Z and 23:45Z"
relevance: "★★★★"
tags: [business-banking, finance, corporate-cards, transactions, receipts, oauth, remote-mcp, permissions]
last_updated: "2026-11-30"
---

# Altitude MCP

**Every finance question an owner asks in a chat starts with a number that lives behind a login: what is the balance, what did that vendor charge, where is the receipt, what is about to hit the card. Altitude is a business operating account with USD and EUR accounts, payments and corporate cards, and its MCP server puts seventeen tools over that data at three levels of access - read, card actions behind a separate write consent, and a hard stop: no tool can create, approve or submit a payment or move funds. The connection is account-level, the grants are the account's own permissions plus one access choice made at sign-in, and the assistant inherits both.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.altitude.xyz/mcp
Auth:          OAuth, browser sign-in (AuthKit), public client with dynamic registration
Grant:         account-level; the protected-resource document publishes no scopes
Access level:  View data, or View and make changes (card actions)
Tools:         17 in eight groups: 13 read, 4 action
Funds:         no tool can move funds, create, approve or submit a payment
Limits:        50 MCP card-creation requests per issuing admin per UTC day
Registry:      xyz.altitude.mcp/mcp, version 1.0.0
Vendor:        Altitude (altitude.xyz), app at app.altitude.xyz
```

## What answered without an account

A keyless `initialize` on **https://mcp.altitude.xyz/mcp** returned **HTTP 401** with an empty body and `WWW-Authenticate: Bearer resource_metadata="https://mcp.altitude.xyz/.well-known/oauth-protected-resource/mcp"`.

The protected-resource document answers **200** on the bare route and on the resource-relative route, and it is deliberately short:

```json
{"resource":"https://mcp.altitude.xyz/mcp",
 "authorization_servers":["https://brave-positivity-54.authkit.app"],
 "bearer_methods_supported":["header"]}
```

**There is no `scopes_supported`.** That absence is the first thing to understand about this server: the OAuth grant carries no per-tool scope, so the boundary is the operator's own Altitude permissions plus the access level chosen at connect time. That is the same account-level model as [Aries](/hermes/mcp/servers/external/aries-mcp/), and it means a read-only connection is a choice, not a scope.

The authorization server is **AuthKit**, and its RFC 8414 document answers **200** with the full modern set: `authorization_code`, `refresh_token`, a **device authorization** endpoint, **token exchange**, an introspection endpoint, dynamic registration, `client_id_metadata_document_supported: true`, PKCE **S256**, and `none` among the token endpoint auth methods. Its own `scopes_supported` is only `openid`, `profile`, `email` and `offline_access`, which confirms the reading: nothing this server does is scoped finer than the account.

## Seventeen tools in eight groups

The vendor's tool reference is a table per group, and the arithmetic closes: **13 read and 4 action, 17 in total.**

- **Account and workspaces.** `whoami` returns the connected account's email where available; `list_workspaces` returns active memberships, including card-only access. Everything else starts from the `treasury_id` these two produce.
- **Workspace members.** `list_members` filters by up to **100** name fragments, up to **100** full email addresses and up to **8** permission values, paged at 1 to 50 with a `next_cursor`. The permission vocabulary is the useful part, because it is the same approval vocabulary Altitude itself uses: `workspace:read`, `workspace:manage`, `proposal:initiate` (Propose), `proposal:vote` (Approve), `proposal:execute` (Submit), `cards:manage` (Cards Admin), `accounting:manage` (Accounting), `cards:read:own`.
- **Accounts and balances.** `list_accounts` returns accounts and balances in one workspace, filterable by account, type or currency. Cards account balances separate spendable funds, amounts on hold, processing deposits and a total; other totals can carry pending funds or asset valuations.
- **Cards.** `list_cards` (read), then the three actions: `create_card`, `update_card_limit` and `set_card_freeze`. Limits are expressed in dollars with a minimum of **$10** and at most two decimals, on one of `per7DayPeriod`, `per30DayPeriod`, `perYearPeriod`, `allTime` or `perAuthorization`.
- **Inbox tasks.** `list_tasks` returns what needs the operator's attention, its approval progress and a link, with `selection: my` (the default, what you can act on now) or `all` (also waiting on others, still processing, failed).
- **Transactions.** `search_transactions` filters by account, card, card activity, transaction or receipt status, date, type or direction. Receipt statuses are `missingReceipt`, `needsReview`, `ok` and `noReceiptNeeded`, and a purchase with no recorded receipt state counts as missing. `download_receipt` returns the original attachment, in PDF, PNG or JPEG or as stored email-body text, **up to 10 MiB**, with access checked again on every download.
- **Bill and receipt settings.** `get_bill_settings` and `get_receipt_settings` return the forwarding address and whether forwarding is set up. This is the pair that answers a mundane question an operator asks repeatedly: where do I send this bill.
- **Documents.** `list_export_options` reports which statements exist, in which format and for which dates; `generate_exports` prepares one document as **PDF or CSV**; `get_export_status` reports waiting, processing, ready or failed; `download_export` fetches the finished file.

The numbers an owner should read before quoting any of this into a decision, in the vendor's own words: **an unavailable balance is unknown, not zero**, results arrive newest first in batches, and card-only results are not workspace-wide totals.

## The wall is real

The permissions page states it without hedging: the assistant can read information, issue virtual cards, update card spending limits, freeze or unfreeze cards, download attached receipts and request document exports, within existing permissions and the connection's access level. **It cannot create, approve or submit payments or move funds.**

The access level is chosen when the connection is made:

| Access level | What it allows |
| - | - |
| **View data** | Read permitted information and request document exports. |
| **View and make changes** | Everything above, plus issuing cards, updating limits and freezing or unfreezing cards, subject to Altitude permissions. |

Two details are load-bearing. Choosing **View and make changes** does not add tools or grant new Altitude permissions; card issuance and limit updates still need **Cards Admin** in the workspace, and freezing or unfreezing still needs write consent. And **connections made before the choice existed do not have write consent**, so an older connection cannot freeze a card until it is disconnected and reconnected. Changing the level is done the same way: **Settings -> My account -> MCP connections**, Disconnect, then reconnect from the client and pick again. A disconnect revokes that client across all your workspaces.

One quota sits on card actions rather than on reads: **50 new MCP card creation requests per issuing admin per UTC day, shared across workspaces**.

## Card-only access is a different connection

Altitude distinguishes workspace read access from access to your own cards, and the tools honour the difference. A card-only member can list their own cards and creation requests, read their own purchases and refunds, and download receipts for the cards they used. They cannot use `list_members`, `list_accounts` or `list_tasks`, and the vendor says so per tool rather than burying it. For a finance team adding an assistant for one person's expenses, that is the correct connection to choose, and it exists without a scope.

## Connecting

The vendor documents the client-by-client path, and the shape is the same everywhere: **leave the API key and header fields empty**, use OAuth, complete the browser sign-in, then confirm with *"Which Altitude account am I connected to? List the workspaces I can access."* For ChatGPT the same page walks through **Plugins -> Add custom MCP server** with OAuth and a plugin created from the connection. Tokens are never pasted, which is the point of the design.

The documentation itself is built for agents as well as people: `docs.altitude.xyz/llms.txt` is an index, and every page has a `.md` sibling, which is how this entry was read.

## What this server does not do

- **No payments.** Reading balances and transactions is one thing; instigating or approving a transfer is not exposed at any access level.
- **No scopes.** If an operator wants a read-only connection, the access level is the control, and `scopes_supported` will not tell a client what it holds.
- **No cardholder setup.** `list_members` covers existing members including card-only ones, but pending invitations and cardholder setup status are not included, which is the vendor's own limit.
- **No receipt search by amount.** The published filters on `search_transactions` are account, card, card activity, transaction or receipt status, date, type and direction; amount is not named among them.

## Frequently asked questions

### Is the grant read-only by default?

The connection defaults are the operator's choice at sign-in, and the vendor's own framing separates **View data** from **View and make changes**. A connection made at **View data** is documented as read plus document exports, without write consent for card actions; the clean way to confirm what a given connection holds is to ask the assistant which tools are available in it, which is the vendor's own suggested check.

### Can the assistant move money?

No. No tool can create, approve or submit a payment, and no tool can move funds. The actions are card issuance, limit changes, freezing, and document exports.

### What happens to an old connection after this access choice existed?

It keeps read access and document exports and **loses write** until it is disconnected and reconnected with the new choice. This is the one behaviour that silently changes an expected workflow.

### How much history can one call return?

Pages carry 1 to 50 items with a default of 30 and a `next_cursor`; the vendor instructs the client to follow `next_cursor` until it is `null`, and warns that a summary built from one page is not a total.

## See also

- [Finance and accounting tooling in the external catalog](/hermes/mcp/servers/external/) for the wider financial shelf, including [Aries](/hermes/mcp/servers/external/aries-mcp/) for market data
- [CorpusIQ connectors](/connectors) for the read-only connectors CorpusIQ ships for QuickBooks, Stripe and the rest of a business account
- [Altitude MCP documentation](https://docs.altitude.xyz/mcp/overview.md) for the vendor pages this entry summarises
- [Altitude permissions](https://docs.altitude.xyz/mcp/permissions.md) for the access-level table
