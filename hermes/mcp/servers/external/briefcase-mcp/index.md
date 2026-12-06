---
title: "Briefcase - UK Accounting for Agents, 67 Tools"
description: "UK accounting MCP with 67 tools to submit bills, code costs, raise invoices and pull reports, publishing only after a preview and approval."
category: "Finance"
stars: "n/a (legacy and Connect ledgers; quote on a call)"
added: 2026-12-06
source: "the mcp.so /feed card stamped 2026-12-06T14:22Z and its detail page read at 10:2x MST; POST initialize on https://api.briefcase.so/mcp answering 401 with a resource_metadata pointer, then the protected-resource document and the authorization-server document at the same host, both 200; https://briefcase.so/mcp and https://briefcase.so/pricing read the same hour"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, accounting, uk, bookkeeping, vat, invoices, expense-claims, month-end, xero, quickbooks, oauth, remote-mcp]
last_updated: "2026-12-06"
---

# Briefcase

**A UK accounting product that exposes its ledger to an assistant and keeps a human in front of every write. The 67 tools cover the work an accountant or an owner does in a week - pull in a receipt or a bill, code it, preview the post, publish it to the ledger or to Xero and QuickBooks, raise a sales invoice, group receipts into an expense claim, read the month-end close tracker and the profit and loss.**

The catalog already carries jurisdiction-specific accounting surfaces - [Fakto.app](/hermes/mcp/servers/external/fakto-wfirma-mcp/) for Poland, [Buchhaltungsbutler](/hermes/mcp/servers/external/buchhaltungsbutler-mcp/) for Germany, [Wafeq](/hermes/mcp/servers/external/wafeq-mcp/) for the Gulf. Briefcase is the first UK entry: sterling ledgers, UK VAT with an HMRC check named on the transaction, and a Connect mode that automates capture and coding while the books stay in Xero or QuickBooks.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.briefcase.so/mcp
Auth:          OAuth 2.1 with PKCE S256, dynamic client registration
Scope:         briefcase (plus offline_access)
Tools:         67, split 39 read and 28 write by the listing
Hosting:       London-based team; books in Briefcase or in Xero/QuickBooks
```

## The handshake, measured

`POST https://api.briefcase.so/mcp` with a JSON-RPC `initialize` and no credential answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://api.briefcase.so/.well-known/oauth-protected-resource/mcp", error="invalid_token", error_description="Missing bearer token"` and a JSON body with the same error pair. The refusal names the discovery document in the header, so a client can start the OAuth flow without being told the address out of band.

The protected-resource document answered **200** with `resource: https://api.briefcase.so/mcp`, `authorization_servers: ["https://api.briefcase.so"]`, `scopes_supported: ["briefcase"]`, `bearer_methods_supported: ["header"]` and `resource_name: Briefcase`.

The authorization-server document on the same host answered **200** with issuer `https://api.briefcase.so`, an authorize endpoint at `/mcp/oauth/authorize`, a token endpoint at `/mcp/oauth/token`, a revocation endpoint at `/mcp/oauth/revoke` and a **registration endpoint** at `/mcp/oauth/register` - dynamic client registration is offered, not just claimed. It supports `authorization_code` and `refresh_token`, PKCE `S256` only, `token_endpoint_auth_methods_supported: [none, client_secret_basic, client_secret_post]`, and the scopes `briefcase` and `offline_access`.

Two hosts appear in the vendor material: the marketing site also prints `https://briefcase.so/mcp` as a connection address. The measured transport is the `api.` host, which is the one whose challenge names a discovery document; a client pointed at the bare site address gets a page, not a handshake.

## What the 67 tools do

The listing publishes the split - **39 read, 28 write** - and the vendor's own examples show the tool names and the working style. The write path is the part worth reading twice.

| Group | Observed tools | Behaviour |
|---|---|---|
| Find work | `briefcase_list_clients`, `briefcase_list_transactions`, `briefcase_get_transaction` | list the bills waiting for review, their amounts and what is blocking each one |
| Submit a document | `briefcase_submit_document` | hand over a PDF or an image with an instruction; the tool files it against the right client and code |
| Publish | `briefcase_publish_transaction` | posts nothing until a preview is shown and confirmed; the vendor's example previews £601.04 across three bills before publishing them to Xero |
| Invoicing | invoice creation shown in the vendor example | an eight-day consulting invoice previewed at £6,240.00 including VAT, raised only after the owner agrees |
| Expense claims | `briefcase_create_expense_claim` | group receipts into a claim for a named person and month and check the total |
| Reports | `briefcase_get_profit_and_loss` | profit and loss over a period with the prior period beside it |
| Month end | `briefcase_get_close_tracker` | prepayments, accruals and fixed assets with what has been posted and what is still due |

Each transaction carries the product's own reasoning for its code, which the assistant can read back - "repairs and maintenance, tools and fixings for a client job, matches 14 earlier Screwfix bills, VAT number checked with HMRC". That reasoning field is the difference between an assistant that can explain a coding decision and one that can only report it.

## Price and limits

Pricing is not public: the pricing page is titled "Book a Call for Your Quote" and carries no rate card, so no figure is quoted here. The product comes in two shapes - the Briefcase ledger for businesses that keep their books in it, and Connect for businesses whose books stay in Xero or QuickBooks, where the connector handles capture, coding and month-end alongside the existing ledger.

### What can you ask it?

Ask which supplier bills are waiting for review this month and what is blocking each one. Ask what an expense claim for one person's September receipts comes to. Ask for the half-year profit and loss against last year. Ask what is still to post before the month can close. Every one of those is a question the vendor demonstrates with tool calls, and each answer comes back with the reasoning behind the coding.

## Connect it

```json
{
  "mcpServers": {
    "briefcase": {
      "type": "http",
      "url": "https://api.briefcase.so/mcp"
    }
  }
}
```

The client discovers the authorization server from the 401 challenge, registers itself at `/mcp/oauth/register`, and asks for the single `briefcase` scope. Limits recorded: no tool schema is published outside an account, so the 67 tools are the listing's count and the vendor's examples rather than a measured list; nothing was authenticated or driven, so every behaviour above is the publisher's, except the handshake and the two discovery documents, which were read live; and no price is published for the connector or the ledger.
