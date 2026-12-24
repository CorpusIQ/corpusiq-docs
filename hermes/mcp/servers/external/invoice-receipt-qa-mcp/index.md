---
title: "Invoice and Receipt QA MCP - Decimal Invoice Audit"
description: "Five keyless deterministic tools: exact decimal invoice math audit, duplicate charge detection, invoice fraud screening, field normalization, margin math."
category: "Finance / Accounting"
stars: "0 (hosted service; five keyless tools, all five driven; sibling pair by the same author held)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10584 (imloveleejoy-code, December 23, 2026 evening sweep); https://invoice-receipt-qa-mcp.onrender.com/mcp driven on 2026-12-24 over keyless initialize, tools/list and five tools/call; registry io.github.imloveleejoy-code/invoice-receipt-qa 1.0.0 read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, invoice, receipts, accounting, bookkeeping, fraud, decimal, keyless]
last_updated: "2026-12-23"
---

# Invoice and Receipt QA MCP

**A supplier invoice says the subtotal is 1,050.00 and the total is 1,155.00, and both are wrong: the lines add to 1,150.00 and the 10% tax on that is 115.00, taking the total to 1,265.00. This server does that arithmetic in exact decimals, tells you which line is out and how to fix it, and adds four neighbours: duplicate charge detection, an invoice fraud score, field normalization and a margin and breakeven calculator.**

```
Server type:   Remote (Streamable HTTP, hosted on Render)
Endpoint:      https://invoice-receipt-qa-mcp.onrender.com/mcp
serverInfo:    invoice-receipt-qa 1.0.0, protocol 2025-06-18
Auth:          none (no key, no account)
Tools:         5
Registry:      io.github.imloveleejoy-code/invoice-receipt-qa 1.0.0
Docs:          https://imloveleejoy-code.github.io/joyleestudio-tools/ (tool=invoice-receipt-qa)
Author:        https://github.com/imloveleejoy-code (MCPlix)
Filing:        chatmcp/mcpso #10584 (2026-12-24T00:09:07Z)
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-06-18** as `invoice-receipt-qa` **1.0.0**, declaring `tools` only. Its instructions string sums up the engine: deterministic bookkeeping checks for AI agents, no LLM, no network. `tools/list` returned **5** tools. Every `tools/call` response is a JSON envelope with `tool`, `service`, `service_version`, `engine_version`, `request_id`, then `status`, `verdict`, `score`, `input`, `result` and (where applicable) `issues`, each with a rule id and a one-line fix.

## The five tools

| Tool | What it does |
|---|---|
| `audit_invoice_math` | Exact-decimal audit of line totals, subtotal, discount, tax, shipping, tip and total against the stated figures, with one-line fixes |
| `detect_duplicate_charges` | Pairs of receipt or transaction rows: exact duplicates, same-reference, near-date within a window (`date_window_days`, default 3) and refundable estimate |
| `screen_invoice_fraud` | Rule-based risk score 0-100 and verdict (low_risk, caution, high_risk) over invoice or payment-request text: urgency, bank changes, gift cards, lookalike domains |
| `normalize_financial_fields` | Dates to ISO 8601 (ambiguous forms are never guessed), locale money and percent strings, E.164 phones, postal codes |
| `calc_margin_breakeven` | Waste-adjusted product cost, fees, net profit and margin, breakeven price, target-margin price and the discount floor |

`audit_invoice_math` takes `line_items` (each with `qty`, `unit_price`, optional `description` and `line_total`) and/or `subtotal`, plus whichever stated values appear on the document: `discount` (`{type: percent|amount, value, stated_amount?}`), `tax_rate` or `tax_amount`, `shipping`, `tip`, `total`, `currency` (32 codes; minor units follow). `calc_margin_breakeven` names its fees `payment_fee_pct`, `payment_fee_fixed`, `platform_fee_pct`, `platform_fee_fixed`, `delivery_fee_pct`, `delivery_fee_fixed`.

## Driven: all five tools

- **`audit_invoice_math`** on an invoice with two lines (2 x $500.00 stated as 900.00; 1 x $150.00), subtotal 1,050.00, tax_rate 10, tax_amount 105.00, total 1,155.00 returned **verdict `needs_fix`, score 20**, "4 of 5 checks failed (4 correction(s) needed)". It computed subtotal **1,150.00**, expected tax **115.00**, total **1,265.00** with the formula `1150.00 - 0.00 + 115.00 + 0.00 + 0.00 = 1265.00`, and issued `IR-MATH-01` (line 1 total 900.00 but 2 x 500 = 1000.00: "Set line_items[0].line_total to 1000.00 (2 x 500), or set unit_price to 450.") and `IR-MATH-02` (subtotal) among the four issues. A call carrying no `line_items` or `subtotal` returned a structured `missing_field` error naming `required_any: [line_items, subtotal]` instead of a crash.
- **`detect_duplicate_charges`** on three `Adobe Creative Cloud` charges of 59.99 (dates 2026-12-01, 2026-12-01, 2026-12-03; same reference) returned **verdict `duplicates_found`, score 100** with `date_window_days: 3`, three transactions totaling 179.97 and pairs returned.
- **`screen_invoice_fraud`** on a payment-change email ("URGENT: Please update our bank details... Wire payment today... Do not call... Reply to billing@vendor-payments.example") returned **verdict `caution`, risk_score 30**, two signals: `secrecy_bypass` (IR-FRAUD-12, weight 18, evidence "Do not call") and `urgency_language` (IR-FRAUD-01, weight 12, evidence "URGENT"), with per-category scores (pressure 30 of cap 30; payment_details, payment_method, identity, technical 0).
- **`normalize_financial_fields`** on `03/04/2026` returned status `ambiguous`, value `null`, with both day-first and month-first candidates instead of guessing; the European money string `1.234,56` was normalized in the same call.
- **`calc_margin_breakeven`** at sale 25.00, unit cost 8.00, waste 5%, packaging 1.00, payment fee 2.9% + $0.30 returned **net profit 14.55, net margin 58.20%** (`waste_adjusted_cost: 8.42`, fees 1.03, effective fee rate 4.12%), breakeven price **10.01**, target-margin price 14.49, max discount 14.99 (59.96%) to the floor, with rules IR-MB-01 to IR-MB-09.

## Recorded defects and caveats

- **An unrecognised argument is silently ignored.** Sending `card_fee_pct: "2.9"` and `card_fee_fixed: "0.30"` (words taken from the tool's own prose) produced a clean `healthy` answer with **fees at 0** and no validation error; the real property names are `payment_fee_pct` and `payment_fee_fixed`. A client that guesses the parameter name gets a happy answer on wrong numbers.
- **The tool prose and the schema use different words for the same fees.** The description says "card/platform/delivery fees", the schema says payment/platform/delivery.
- **Rule-based, not a fraud verdict.** `screen_invoice_fraud` returned `caution` at 30 on an email that also asked to change bank details; the weight on bank changes sits in the payment_details category, so read the signals list rather than the score alone.
- **The author filed three servers from one engine in one batch.** `invoice-receipt-qa` matters because it is the bookkeeping one; `cs-review-qa` and `web-seo-a11y` were held in the sweep report (a deterministic CS reply / review spam auditor and a static HTML SEO and WCAG contrast auditor, keyless on Render as well).
- **A paid Apify store exists beside the free endpoint** (filing lists apify.com/joyleestudio/invoice-receipt-qa) and `tools/call` never asked for a key.
- **`score` and `verdict` are not the same axis**: an `error` envelope still carries `score: 0` and `verdict: "error"`.

## Where this earns its place

The catalog already carries invoice extraction servers ([InvoiceParser Pro](/hermes/mcp/servers/external/invoice-parser-pro-mcp/), [Pocket Invoice](/hermes/mcp/servers/external/pocket-invoice-mcp/), [byondr Receipts](/hermes/mcp/servers/external/byondr-receipts-mcp/)) and one checker of the same class, [Invoices to Spreadsheets MCP - The Checks Sheet](/hermes/mcp/servers/external/invoices-to-spreadsheets-mcp/) (three tools, arithmetic, missing fields and duplicates). This is the second checker in the tree and the wider one: exact decimal arithmetic with a line-level fix, duplicate charges, an invoice fraud screen, field normalization and margin and breakeven maths, five tools over a keyless endpoint.

## Limits

- **No OCR.** You pass the numbers (line items and stated totals) as JSON; it does not read a PDF or an image.
- **No LLM judgment.** The fraud check is a keyword and rule engine; the 30-point caution on a bank-change email is a score, not an investigation.
- **No persistence.** One call in, one JSON envelope out; no account, no saved history.
- **Tolerance is one minor unit by default** ($0.01 USD, KRW 1) and can be changed per call.

## FAQ

### Do I need an API key or account?

No. All five tools answered 200 over the keyless streamable HTTP endpoint, and the engine says it makes no network calls.

### What does `audit_invoice_math` check?

Per-line arithmetic (qty x unit_price against a stated line_total), the subtotal against the line totals, discount (percent or amount), tax from a rate and/or a stated amount, shipping and tip, and the final total, each within a tolerance defaulting to one minor unit. Mismatches come back as `issues` with a rule id and a one-line fix.

### What does the fraud score of 30 mean?

`screen_invoice_fraud` returns a 0-100 rule-based risk score and a verdict (low_risk, caution, high_risk). The 30 in the probe came from urgency language plus a "do not call" secrecy request; the signals list names each rule, its weight and the matched text.

### How does it handle an ambiguous date like 03/04/2026?

It refuses to guess: status `ambiguous`, value null, and both the day-first and month-first readings returned. Pass `date_order` if you know which convention applies.

### Does it do margin math too?

Yes. `calc_margin_breakeven` takes sale price, unit cost, waste percentage, packaging, other fixed costs and percentage plus fixed fees, and returns net profit, net margin, breakeven price, target-margin price and the discount floor (IR-MB-01 to IR-MB-09).

## Related guides

- [InvoiceParser Pro MCP - Invoice to Excel from Chat](/hermes/mcp/servers/external/invoice-parser-pro-mcp/)
- [Invoices to Spreadsheets MCP - The Checks Sheet](/hermes/mcp/servers/external/invoices-to-spreadsheets-mcp/)
- [Pocket Invoice MCP - Invoices and Estimates from Chat](/hermes/mcp/servers/external/pocket-invoice-mcp/)
- [byondr Receipts MCP - Receipts to Checked CSV](/hermes/mcp/servers/external/byondr-receipts-mcp/)
