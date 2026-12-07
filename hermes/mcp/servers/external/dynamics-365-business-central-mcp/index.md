---
title: "Dynamics 365 Business Central - Governed ERP Ledgers"
description: "Governed MCP for Dynamics 365 Business Central: read trial balances, purchase orders and ledgers in a sandbox, with PII redaction and gated writes."
category: "Finance"
stars: "0 (MIT, Code-Ninety/dynamics-365-mcp-server, Python)"
added: 2026-12-07
source: "the mcpservers.org canonical addition /servers/code-ninety/dynamics-365-mcp-server read 2026-12-07; pyPI package dynamics365-mcp-server 1.1.0 installed with pip into an isolated venv and driven over stdio: initialize, tools/list and four tools/call in D365_MODE=sandbox; the repository README and package metadata at github.com/Code-Ninety/dynamics-365-mcp-server (MIT, pushed 2026-12-06T16:23:10Z)"
relevance: "★★★"
tags: [mcp, discovery, sweep, finance, erp, dynamics-365, business-central, microsoft, ledgers, trial-balance, pii-redaction, governance, stdio, python, accounting]
last_updated: "2026-12-07"
---

# Dynamics 365 Business Central

**The ERP of record, opened to an agent as six typed tools: a trial balance, purchase orders, a customer ledger, a regional tax-invoice checker and a write path that cannot run without a human. It starts in a zero-credential sandbox, so the whole surface can be driven before a single Azure secret exists.**

The catalog carries ERP from [SAP Business One](/hermes/mcp/servers/external/sap-b1-mcp/), [Odoo](/hermes/mcp/servers/external/odoo-mcp/) and [QuickBooks](/hermes/mcp/servers/external/quickbooks-mcp/). This is the first **Microsoft Dynamics 365 Business Central** surface here, and the first that ships a governed middleware pattern around the ledger rather than a thin API passthrough: read-only by default, deterministic PII redaction before payloads enter model context, and a write path that a language model cannot approve for itself.

```
Server type:   Local, stdio (Python)
Install:       pip install dynamics365-mcp-server   (1.1.0)
Auth:          none in sandbox; Entra ID OAuth 2.0 in live mode
Tools:         6, five read/governance and one controlled write
Data:          Business Central API v2.0 OData, plus a custom AL page for customer ledger entries
License:       MIT
```

## The handshake, measured

Installed `dynamics365-mcp-server` **1.1.0** into an isolated virtual environment and started it over stdio with `D365_MODE=sandbox`, `D365_READ_ONLY=true`, `D365_REDACT_PII=true`. A JSON-RPC `initialize` answered **200** as server **dynamics365-mcp-server** version **1.1.0** on protocol **2025-06-18**, declaring `prompts`, `resources` and `tools` capabilities, with an instructions string that states the contract in one line: "Governed Microsoft Dynamics 365 Business Central MCP server. Read-only by default with deterministic PII redaction and out-of-band HMAC approvals."

`tools/list` returned **6** tools:

| Tool | Access | Job |
|---|---|---|
| `bc_get_gl_trial_balance` | read | General ledger trial balance rows, filtered by period or account prefix. |
| `bc_get_purchase_orders` | read | Purchase orders filtered by status or vendor number. |
| `bc_get_customer_ledger` | read | Customer ledger entries (custom AL page in live mode). |
| `bc_validate_tax_invoice` | read/validate | Check an invoice against PK_FBR_IRIS, SA_ZATCA_P2 or AE_UAE_VAT. |
| `bc_request_write_approval` | governance | Prepare a digest and the operator command; never mints the token itself. |
| `bc_create_draft_journal` | controlled write | Create an unposted journal draft with a single-use out-of-band token. |

## Driven in the sandbox

Four calls against the in-memory dataset, no credentials:

- `bc_get_gl_trial_balance` returned **5** accounts for period **2026-03**: Operating Bank **10100** balance **3,180,000** (debit **910,000**, credit **485,000**), Accounts Receivable - Domestic **13100** balance **2,410,000**, Accounts Payable - Trade **21100** balance **-980,000**, Output VAT / Sales Tax Payable **23100** balance **-512,500**, and Enterprise Consulting Revenue **40100** balance **-4,097,500**. `account_prefix: "2"` narrowed it to the two liability accounts.
- `bc_get_purchase_orders` returned **2** open/released orders: **PO-2026-104** from Indus Cloud Infrastructure Pvt Ltd in **PKR** at **650,000** excluding and **767,000** including tax, and **PO-2026-109** from Gulf ERP Hardware Trading LLC in **AED** at **28,000 / 29,400**.
- `bc_get_customer_ledger` returned **3** entries, the open invoice **INV-2026-0412** to Crescent Industrial Textiles Ltd at **1,850,000 PKR** with `open: true`.

## PII is redacted before the model sees it

In both the purchase-order and customer-ledger rows, the contact fields came back **already scrubbed**: `vendorEmail: "[REDACTED_EMAIL]"`, `contactEmail: "[REDACTED_EMAIL]"`, `contactPhone: "[REDACTED_PHONE]"`, `bankIban: "[REDACTED_IBAN]"` and `taxIdentityNote: "Controller CNIC [REDACTED_CNIC]"`. The README states the redactor covers IBANs, Pakistani CNICs, US SSNs, e-mail addresses and phone numbers while preserving invoice numbers and GL account codes, and the sandbox output is the evidence rather than the claim.

## The tax validator recomputes, and it refused my sample

`bc_validate_tax_invoice` is a schema-and-arithmetic check, not a passthrough. A first call with camelCase keys returned **8** typed `field_errors` (invoice_number, invoice_date, seller_ntn, buyer_type, subtotal, sales_tax_amount, total_amount and sales_tax_rate), each naming the rule. Re-sent with the snake_case shape it expected, it returned **3** errors: `strn` must be a 13-digit numeric STRN, a registered buyer needs a 7-digit `buyer_ntn`, and `TAX_CALCULATION_MISMATCH: sales_tax_amount 299700.00 != expected 29970000.00`. That last line is the interesting one: the validator recomputed the tax from the rate and subtotal and refused my figure on a units mismatch rather than trusting the header total.

## The write path cannot be self-approved

With `D365_READ_ONLY=true`, `bc_request_write_approval` refused with `[D365_GOVERNANCE_ERROR] Server is running with D365_READ_ONLY=true; write approvals are disabled.` In live mode the design is out-of-band: `bc_request_write_approval` returns only the canonical `payload_sha256` and the `d365-mcp-approve` command a human operator runs with a 32-byte-or-longer `D365_APPROVAL_SECRET`; each token carries a single-use `jti` nonce so replaying a consumed token raises `APPROVAL_TOKEN_REPLAYED`. Every call also emits a structured audit line to stderr carrying the SHA-256 of the parameters, `read_only` and `mode`; four calls in this pass produced four such lines.

## Governed middleware vs Microsoft's own server

Microsoft ships a hosted Business Central MCP server at `mcp.businesscentral.dynamics.com` for SaaS tenants. This is a different layer, and the README says so plainly: choose the native server when your workflow stays inside Business Central SaaS with interactive delegated Entra permissions and standard API surfaces; choose this governed Python server when you need fail-closed write governance, pre-LLM PII redaction with an audit trail, a zero-credential sandbox for CI and agent evaluation, a read-only AL page for customer ledger entries, and regional fiscal validation (Pakistan FBR IRIS, Saudi ZATCA Phase 2 binary TLV, UAE VAT).

## What can you actually ask it?

- "What is the trial balance for March, and which revenue account carries it?" - the five-row trial balance above, revenue on **40100**.
- "Which purchase orders are still open, and in which currency?" - the two rows, PKR and AED, with their tax-inclusive totals.
- "Show the open receivables and their due dates" - the customer-ledger entries with amounts and open flags.
- "Does this Pakistan sales-tax invoice pass FBR IRIS?" - the field-by-field validator with a recomputed tax check.

## Limits, recorded

The sandbox dataset is synthetic (multi-currency PKR/AED demo rows), so a sandbox answer proves the shape, not a real ledger. Live mode needs a Business Central tenant and an Entra ID app registration (tenant, client id, client secret, environment and company id), and `bc_get_customer_ledger` against a live tenant needs the included read-only AL page deployed because Business Central API v2.0 does not expose `customerLedgerEntries` natively. The repository is new and thin: **0 stars**, MIT, pushed **2026-12-06**, single maintainer organisation (Code Ninety, a Dynamics 365 partner). Nothing here was driven against a live tenant; the sandbox drive, the redaction and the governance refusals are the measured facts, and the live OData path is documented from the vendor's own README.
