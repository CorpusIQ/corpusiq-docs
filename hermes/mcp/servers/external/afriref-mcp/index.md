---
title: "Afriref MCP - Tax, VAT and Wage Data for 129 Countries"
description: "Official government reference data for 129 countries: tax bands, VAT rates, minimum wages, holidays and FX, each value cited to its source."
category: Finance
stars: n/a (new listing)
added: 2026-10-12
source: "chatmcp/mcpso issue #5198 (Oct 12, 2026 evening sweep)"
relevance: ★★
tags: [tax, vat, payroll, compliance, international, government-data, reference-data, remote-mcp]
last_updated: "2026-12-26"
---

# Afriref MCP

**Remote MCP server (Streamable HTTP, no key for reference lookups)** - official tax, VAT, CPI, policy-rate, wage, holiday and FX data for 34 African countries on afriref.dev, every value cited to the gazette, revenue notice or central-bank instrument it came from, with effective dates, last-confirmed dates and a stale flag. The vendor runs seven regional brands on the same pattern (afriref, latamref, asiaref, euroref, usaref, mearef, ausref), 146 countries between them today. Computed answers (a VAT breakdown, a payroll check, a settlement date) run on the same cited series and can return a signed Ed25519 answer receipt you can verify offline.

```
Server type: Remote (Streamable HTTP)
Auth: no key for the free reference lookups; paid series and answer tools settle per call, with optional Ed25519 answer receipts
Endpoint: https://afriref.dev/mcp
Tools: 35 (series, history, holidays, calendars and business days, filing deadlines, minimum wage, VAT, working days, settlement dates, income tax, statutory interest, payroll, hire and sale dossiers, invoice checks, domain checks, receipt verification, snapshots, changes, alerts, key balance)
Pricing: free reference lookups and calendar tools; series reads and computed answers paid per call, $0.002 to $1.00; certified extracts $0.10
Category: Finance / Reference Data
Built by: Afriref (afriref.dev, one of the vendor's seven regional brands)
Website: afriref.dev
Registry: dev.afriref/reference-data (version 1.0.0, active)
Listing: chatmcp/mcpso issue #5198 (Oct 12, 2026 evening sweep)
```

## Why This Matters for Operators

Cross-border payroll, VAT filing and contractor payments all fail on the same hidden dependency: the official rate you looked up last quarter is not the rate today, and the source is a notice you cannot read. Afriref turns that lookup into a tool call. Ask what the minimum wage in Kenya is this month, what VAT applies to a software invoice in Ghana, whether a payment settles before a holiday weekend in Nigeria, and get the number with the instrument it came from, its effective date and when it was last confirmed.

The data is honest about itself. Every series carries a stale flag and a last-confirmed date, so an assistant can say "this value has not been reconfirmed since March" instead of presenting an old number as current. Computed answers can carry an Ed25519 receipt over the cited series, which gives finance teams a verifiable trail for the figures they use.

## Tools & Capabilities

The server lists 35 tools. Free, unmetered tools: `list_series`, `get_public_holidays`, `is_business_day`, `add_business_days`, `business_days_between`, `get_calendar`, `get_changes`, `verify_answer_receipt`, `get_key_balance`, and `register_alert` (registration is free). The rest quote a price in their own description:

| Tool group | Tools | Purpose |
|---|---|---|
| Series | list_series, get_series, get_series_history, get_snapshot, get_country_brief, compare_series, get_changes, register_alert | Browse and read the cited series, history, a cross-country comparison for one series, the change feed and change alerts |
| Calendars and business days | get_public_holidays, get_public_holidays_worldwide, get_calendar, is_business_day, add_business_days, business_days_between, count_working_days | Holidays, business-day arithmetic and working-day counts per country |
| Filing deadlines | get_filing_deadlines, next_filings | Recurring statutory deadlines and upcoming VAT, PAYE and corporate-tax due dates |
| Pay and tax answers | check_minimum_wage, compute_vat, compute_income_tax, compute_statutory_interest, compute_payroll, settlement_date | Computed answers over the cited series, from a minimum-wage verdict to a payroll take-home or a settlement date |
| Hire and sale dossiers | cost_hire, hire_compare, charge_sale, charge_sale_certified, invoice_payable, invoice_check, evidence_pack | One-call dossiers: cost of a hire, a VAT place-of-supply check, an invoice audit, a country evidence pack |
| Integrity and identity | verify_answer_receipt, validate_tax_id, domain_check, domain_age | Verify an Ed25519 answer receipt, validate a tax ID offline, grade a domain's mail and DNS posture |
| Key | get_key_balance | Remaining allowance for an API key |

## Installation

```bash
claude mcp add --transport http afriref https://afriref.dev/mcp
```

## Configuration

```json
{
  "mcpServers": {
    "afriref": {
      "type": "http",
      "url": "https://afriref.dev/mcp"
    }
  }
}
```

## Business Relevance

- **Finance and payroll teams** working across borders can resolve the current rate instead of the remembered one, with the source instrument named on every answer.
- **VAT and e-invoicing flows** get the applicable band and the on-time settlement date for a payment window, holidays included.
- **Compensation planning** for contractors and staff in other countries draws on the same cited minimum-wage and contribution series.
- **Compliance reviews** can cite a citable artifact: the gazette or central-bank instrument, its effective date, and a receipt that separates the free lookups from the paid answers.

## Integration with CorpusIQ

CorpusIQ answers from the business systems around the transaction; Afriref supplies the official rate the transaction must obey. Connect a QuickBooks, Stripe or Shopify source, then ask the assistant to check a cross-border invoice: CorpusIQ reads the actual amounts and currency from the source of record, and Afriref returns the statutory VAT figure, the minimum wage behind a payroll line, or the settlement date for the payment run, each with its citation. The pair turns "are we paying this correctly in that country" into one conversation with both ends of the answer sourced.

## Limitations

- Coverage is 34 African countries on afriref.dev today (389 series); the other six regional brands cover Latin America (22), Asia (28), Europe (35), North America (10), the Middle East (9) and Oceania (8), 146 countries in total, and each brand has its own endpoint. The vendor states what is not covered rather than guessing, so some jurisdictions will simply answer "not covered".
- Free and paid are split per tool: reference lookups and the calendar tools are free, while series reads ($0.003) and computed answers ($0.002 to $1.00) are paid per call, as are certified extracts ($0.10, HTTP only, not an MCP tool). Payment is by x402 in USDC on Base, or from a prepaid credit pack bought by card ($10, $25 and $100 at $0.001 per credit). Ghana is the evaluation country and its series are free; answer tools share 3 free calls per IP per day.
- An answer receipt covers the computation over the cited series as of last_confirmed; the vendor states it is not a series certified extract and not legal advice.

## FAQ

### Do I need an API key or an account?

No. The MCP endpoint answers keyless initialize and the reference tools are free to call; paid answer tools quote and settle per call on the same endpoint.

### What do the "cited to source" and "last confirmed" fields actually give me?

Every value names the gazette, revenue notice or central-bank instrument it came from, plus its effective date and last-confirmed date. When something has not been reconfirmed recently, a stale flag travels with it.

### What is the Ed25519 answer receipt?

When a paid answer tool is called with receipt enabled, a successful answer embeds a signed receipt covering the computation over the cited series. You can verify it offline with verify_answer_receipt; it is included in the answer price.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external/)
- [CorpusIQ Connectors](/hermes/mcp/connectors/)
