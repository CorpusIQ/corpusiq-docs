---
title: "Suranyx Ledger Core MCP - Exact BigInt Money Math"
description: "Keyless stdio MCP with 12 tools that parse money as BigInt, verify double-entry journals, reconcile bank files, shield CSV and scan for float bugs."
category: "Finance / Developer Tools"
stars: "1 (MIT repository, npm @suranyx/ledger-core 0.3.2)"
added: 2027-01-01
source: "chatmcp/mcpso issue #11176 filing read 2027-01-02T04:01Z; npx -y @suranyx/ledger-core@0.3.2 mcp driven over stdio on 2027-01-02 between 04:04Z and 04:12Z: initialize, tools/list (12 tools) and 17 tools/call requests; npm registry 0.3.2 and the vendor README read the same hour; registry.modelcontextprotocol.io io.github.Suranyx-Intelligence/suranyx-ledger-core 0.3.2 and GitHub repo metadata"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, accounting, ledger, bigint, money, csv, reconciliation, tax, npm, stdio, keyless]
last_updated: "2027-01-01"
---

# Suranyx Ledger Core MCP

**Money in floating-point is a rounding error waiting to be found. Suranyx Ledger Core is a zero-dependency TypeScript kernel that keeps money in BigInt minor units and exposes it through 12 stdio MCP tools: parse messy currency strings exactly, verify a double-entry journal, reconcile bank statements against books, shield CSV from formula injection, scan source code for float-money bugs, and audit an AI answer for a one-cent drift.**

```
Server type:   Local, stdio (npx)
Command:       npx -y @suranyx/ledger-core@0.3.2 mcp
Auth:          none (stateless, no account, no telemetry)
Tools:         12, every one annotated readOnlyHint true
serverInfo:    @suranyx/ledger-core 0.3.2, protocol 2024-11-05
Registry:      io.github.Suranyx-Intelligence/suranyx-ledger-core 0.3.2 (isLatest, published 2026-12-28T13:51:45Z)
Repository:    github.com/Suranyx-Intelligence/suranyx-ledger-core (MIT, 1 star, TypeScript)
npm:           @suranyx/ledger-core 0.3.2 (zero runtime dependencies)
Vendor page:   suranyx-intelligence.github.io/suranyx-ledger-core
```

## The handshake, measured

Started from `npx -y @suranyx/ledger-core@0.3.2 mcp` with no credential and no environment variables. `initialize` answered as `@suranyx/ledger-core` **0.3.2** on protocol **2024-11-05** (the older revision, not 2025-06-18), with `tools` capability only and no instructions string. `tools/list` returned **12** tools; every one declared `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: false` on the wire, matching the README claim.

The package bin is `suranyx-ledger`; the bare `npx -y @suranyx/ledger-core@0.3.2` command exits without speaking JSON-RPC - the MCP server is the **`mcp`** subcommand.

## The twelve tools

| Tool | What it does |
|---|---|
| `parse_money_exact` | Parse formatted currency strings into integer minor units using BigInt, with an overflow mode |
| `verify_double_entry_journal` | Check per-currency debit/credit balance and compute a SHA-256 entry digest |
| `reconcile_three_way` | Ingest a bank CSV (Mercury, Wise, Chase, HDFC, ICICI, SBI, Kotak, Axis, camt.053, MT940, OFX) with optional books and GST files |
| `sanitize_csv_dde` | Neutralize Excel and Sheets formula injection in CSV text or cells |
| `calculate_tax_2026` | India Tax Year 2026-27 calculations: entity, individual, corporate and advance modes |
| `calculate_global_tax_and_vat` | US, UK, EU and India tax and VAT estimators |
| `verify_audit_manifest` | Build or verify a SHA-256 tamper-evident manifest over CSV financial exports |
| `verify_agent_financial_output` | Audit LLM-generated financial claims against ground-truth amounts |
| `audit_financial_file` | One-pass audit of Stripe, PayPal, Wise, Revolut, OFX, Mercury, Chase, HDFC or generic CSV |
| `scan_financial_code` | Static scan of TypeScript, JavaScript, Python or SQL for FIN-001 to FIN-010 money bugs |
| `autofix_financial_code` | Apply deterministic codemods for FIN-004, FIN-002, FIN-007 and others |
| `calculate_saas_metrics` | MRR, ARR, ARPU, NRR, GRR, quick ratio, cash runway and burn multiple as exact BigInt |

## Driven: 17 calls on 2027-01-02

- `parse_money_exact` on `₹(45,000.00)` returned `amountMinor: "-4500000"`, `currency: "INR"`, `exponent: 2`, `display: "-₹45,000.00"`, `exactBigInt: true`. On `$1,234.5678` it refused with `isError: true` and `Sub-minor precision overflow for USD (exponent 2)` - it will not silently round a third decimal.
- `verify_double_entry_journal` takes lines shaped `{accountCode, currency, side: "DEBIT"|"CREDIT", amountMinor}`. A balanced USD entry (10,000 minor each side) returned `balanced: true`, `driftMinor: "0"`, a 64-hex `entryHash` and a trial balance with one entry and two accounts. The same entry with a 9,000 credit returned `balanced: false`, `debitsMinor: "10000"`, `creditsMinor: "9000"`, `driftMinor: "1000"` and an `error` naming the drift.
- `sanitize_csv_dde` on four cells returned `totalCells: 4`, `neutralizedCount: 3`: `=HYPERLINK("http://evil")` and `+1+1` were prefixed with an apostrophe, the full-width `＝1+1` was neutralized too, and plain `normal` was left alone.
- `scan_financial_code` on three lines of TypeScript returned `totalFindings: 3`, `errorCount: 3`, `byRule: {FIN-001: 2, FIN-002: 1}`, `passedStrict: false`, with file, line, column, snippet, message and `docsAnchor` per finding: float multiplication on a price, `0.1 + 0.2`, and `parseFloat`.
- `calculate_saas_metrics` on cash 500,000, gross burn 60,000 and revenue 45,000 returned `status: "HEALTHY"`, `monthlyNetBurnMinor: "1500000"`, `runwayMonthsScaled10: "333"` (33.3 months), `runwayDays: "1000"` and the formatted `$500,000.00` line.
- `verify_agent_financial_output` on a claim of $1,234.56 against expected $1,234.55 returned `verdict: "DRIFT_DETECTED"`, `verified: false`, `driftCount: 1`, `driftMinor: "1"` and the reason `claimed $1,234.56 vs expected $1,234.55 (drift=1n minor units)`.
- `calculate_global_tax_and_vat` for UK on 60,000 profit returned sole trader total tax **13,888.60** (income tax 11,432.00, Class 4 NIC 2,456.60, effective rate 23.15%, net retained 46,111.40) and a limited company corporation tax **12,150.00** with **2,850.00** marginal relief, effective 20.25%, net retained 47,850.00; `vatRegistrationRequired: false` against a **£90,000** threshold (9,000,000 pence).

## Caveats and defects

- **The line schema is not the obvious one.** `verify_double_entry_journal` refuses a line built from `debit`/`credit` fields with `Line 1 requires non-empty accountCode, ISO currency, side ('DEBIT'|'CREDIT'), and positive integer string amountMinor.` Read the schema before calling.
- **`amountMinor` is a string, not a number.** JSON numbers lose precision past 2^53; the server takes decimal strings in minor units throughout.
- **`reconcile_three_way`, `audit_financial_file`, `verify_audit_manifest`, `calculate_tax_2026` and `autofix_financial_code` were listed but not driven in this pass.** The vendor README states 10,000 rows reconcile in 309.24 ms with 0n drift - a vendor claim, not measured here.
- **Tax outputs are estimator math.** The README itself says the global tax modules are simplified statutory rules without state or local overlays and that outputs should be verified with a licensed accountant; the India 2026-27 module is for one jurisdiction only.
- Version 0.3.2 was published to the official registry 2026-12-28T13:51:45Z, after 0.3.0 on 2026-12-27 and 0.3.1 on 2026-12-28; the repository was created 2026-12-22 and had 1 star at read time.

## FAQ

### Do I need an account or a key to run Suranyx Ledger Core?

No. It is an npm package driven over stdio: `npx -y @suranyx/ledger-core@0.3.2 mcp`, with zero runtime dependencies and no telemetry. The server speaks JSON-RPC on stdout only.

### What is it actually good for in a business workflow?

Four things measured here: parsing a currency string into exact minor units, checking that a proposed journal entry balances in every currency, neutralising formula injection before a CSV opens in Excel or Sheets, and catching an AI answer that is off by one cent against ground truth. The static scanner adds a lint step for float-money bugs in TS, JS, Python or SQL.

### Is it a full accounting system?

No. It is a stateless kernel: no database, no auth layer, no bank feed, no multi-tenant storage, and every tool is `readOnlyHint: true`. It computes and checks; it does not post entries anywhere.

## See also

- [After All Taxes MCP](/hermes/mcp/servers/external/afteralltaxes-mcp/) - 2026 US take-home pay computed line by line from IRS Publication 15-T
- [Buchhaltungsbutler MCP - German Accounting for AI Agents](/hermes/mcp/servers/external/buchhaltungsbutler-mcp/)
