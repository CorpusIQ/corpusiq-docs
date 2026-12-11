---
title: "SEPA Validator MCP - Catch the File Before the Bank"
description: "Three keyless tools that validate SEPA pain.001 payments and camt.053 statements against the ISO 20022 schemas, with line-level error paths and JSON conversion."
category: "Finance & Accounting"
stars: "n/a (hosted; free without a key, 30 calls an hour per IP)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9530; POST initialize, tools/list and four tools/call requests on https://checksepa.com/mcp read 2026-12-11 at 17:03Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, finance, sepa, iso20022, pain001, camt, bank, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# SEPA Validator MCP

**A rejected payment file is a payment that does not happen, and the bank's rejection arrives after the money was due.** A SEPA credit transfer is one XML document with a control sum, a scheme and a set of IBANs, and a single mistyped digit in the wrong place stops the whole batch. This server validates the file before it is sent, names the rule that failed, and returns the line number so the fix is a two-minute edit instead of a call to the bank.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://checksepa.com/mcp
Auth:          none for the free quota (30 calls per IP per hour, 200 per UTC day)
Tools:         3
Protocol:      2025-06-18
Server:        sepa-validator 0.3.0
Free key:      500 calls a month, sent as X-API-Key or Authorization: Bearer
Supported:     pain.001.001.03 and .09, pain.008.001.02 and .08,
               camt.053.001.02 and .08, camt.054.001.02 and .08
```

## The handshake, measured

`initialize` answered **200** with no credential, as **sepa-validator 0.3.0** on protocol **2025-06-18**, declaring the tools capability. The instructions state the quotas before the first call, and they state what the server does with a document: it is not stored. They also name the formats by version, which matters because the schema for `pain.001.001.03` is not the schema for `.09`.

`tools/list` returned **3** tools.

| Tool | What it does |
|---|---|
| `validate_sepa` | Validate one SEPA XML document (pain.001.001.03, pain.001.001.09, pain.008.001.02 or pain.008.001.08) against the XML schema plus the SEPA checks: IBAN, control sum and the rest |
| `camt_validate` | Validate one ISO 20022 bank statement (camt.053.001.02 or .08, camt.054.001.02 or .08) against the official XML schema |
| `camt_convert` | Convert one camt.053 or camt.054 statement (.02 or .08) to normalised JSON or CSV, with account, balances, entries and counterparties |

## Four calls driven

**A clean file passes silently.** `validate_sepa` on a hand-written `pain.001.001.03` - one payment of **EUR 1,250.00** from **DE89370400440532013000** to **FR1420041010050500013M02606**, scheme `SvcLvl SEPA`, execution date 2026-12-15, remittance *Invoice 2026-118* - returned `valid: true` with `errors: []` and `warnings: []`. Nothing to fix, and nothing invented to complain about.

**A doctored copy fails with the rule and the line.** Changing one character of the beneficiary IBAN and the group control sum produced `valid: false` with two errors: **EPC-CTRLSUM**, *The control sum is 999.00, but the payment amounts add up to 1250.00*, at `/Document/CstmrCdtTrfInitn/GrpHdr/CtrlSum` on **line 5**; and **EPC-IBAN**, *This IBAN fails the checksum (FR1420041010050500013M02607)*, at the transaction's `CdtrAcct/Id/IBAN` on **line 18**. That is the whole value of the server in one response: a code, a sentence a non-technical colleague understands, an XPath for the engineer and a line number for the editor.

**A statement validates against its own schema.** `camt_validate` on a `camt.053.001.02` with an opening balance of **10,000.00**, a closing balance of **11,250.00** and one booked credit of **1,250.00** returned `valid: true`, `format: camt.053`, `version: camt.053.001.02`, no errors.

**The same statement becomes data.** `camt_convert` on that file returned JSON with the account IBAN, both balances typed `OPBD` and `CLBD` with their credit/debit indicator and date, and an entry carrying the amount, currency, booking and value dates, `counterpartyName: Supplier SAS`, `counterpartyIban`, `remittanceInfo: Invoice 2026-118` and `endToEndId: E2E-001` - the fields a reconciliation actually joins on.

## Why this matters for operators

- **The failure is named, not summarised.** `EPC-CTRLSUM` and `EPC-IBAN` are EPC rule identities, so the answer can travel to an accountant or a colleague without translation.
- **Line numbers turn a schema error into a fix.** Most validators return an XPath and stop; a line number is what the person holding the file needs.
- **Statements are already the reconciliation.** Conversion to JSON with counterparty, remittance information and end-to-end id is the join key against a ledger, and it costs one call.
- **The free tier is a quota, not a trial.** 30 calls an hour and 200 a day per IP, with a free key at 500 a month, means a small finance team can run this in a workflow rather than a demo.

## Limits recorded

- **Validation is not production.** The tools check a document against schema and SEPA rules; they do not produce a payment file, submit one, or know whether a bank will accept it.
- **The documents were mine, not a bank's.** The passing files were hand-written to the schema, so a real bank export with vendor-specific extensions may surface more errors than these calls did.
- **Storage is the vendor's claim.** The instructions say submitted documents are not stored; the SEPA responses carry no `persisted` field, so unlike some servers in this catalog this is a stated policy rather than a measured one.
- **Quota is per IP.** **30** an hour and **200** a day without a key, on an egress IP shared with other users this is a smaller allowance than it looks; the free key raises it to **500** a month.
- **Not driven:** the `pain.001.001.09` and `pain.008` variants, the `camt.054` paths, and the CSV output of `camt_convert`.
- **A local alternative already catalogued.** [camt053-mcp](/hermes/mcp/servers/external/camt053-mcp/) parses and reconciles camt.053 statements locally over stdio with 19 tools; this server is the hosted option whose first job is the outbound credit transfer.
