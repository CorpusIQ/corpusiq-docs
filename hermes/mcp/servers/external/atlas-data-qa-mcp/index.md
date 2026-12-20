---
title: "ATLAS MCP - CSV Pre-Import QA and Email Verification"
description: "Eight tools give a free CSV pre-import QA preview and email or domain verification preview; paid tiers settle in USDC on Base via x402."
category: "Data & Analytics"
stars: "mcp.so submission #10261, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10261; https://atlas-worker.hosamhosaam5.workers.dev/mcp/public initialized, listed and driven keyless on 2026-12-19; registry record io.github.hosamhosaam5-ops/atlas 1.0.1; https://atlas-worker.hosamhosaam5.workers.dev/llms.txt read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, data-quality, csv, verification, email, x402, remote]
last_updated: "2026-12-19"
---

# ATLAS MCP

**A deterministic pre-import QA pass for CSV files, plus email and domain verification previews. The free preview audits up to 100 rows and returns the first 10 cleaned rows; the full file runs on paid x402 HTTP tiers that this MCP server only describes.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://atlas-worker.hosamhosaam5.workers.dev/mcp/public
Auth:          None (free previews); paid work through the x402 HTTP endpoints with a PAYMENT-SIGNATURE
Tools:         8 (atlas_catalog, atlas_preview_qa, atlas_verify_preview, and five x402 payment-instruction tools)
Registry:      io.github.hosamhosaam5-ops/atlas 1.0.1 isLatest
Category:      Data & Analytics
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `io.github.hosamhosaam5-ops/atlas` version **1.0.1**, title **ATLAS**. `tools/list` answered **HTTP 200** with **8** tools: `atlas_catalog`, `atlas_preview_qa`, `atlas_verify_preview`, `atlas_data_qa_x402`, `atlas_verify_email`, `atlas_verify_emails_batch`, `atlas_verify_domain` and `atlas_enrich_company`. The instructions say paid work runs on the x402 HTTP endpoints, and that this endpoint never charges, settles payment or stores inputs.

The official MCP registry carries **io.github.hosamhosaam5-ops/atlas 1.0.1** `isLatest`, published **2026-12-16T06:21:25Z** (1.0.0 the same day), repository `github.com/hosamhosaam5-ops/atlas-worker`. The vendor's `llms.txt` also names a second, OAuth-gated founder endpoint at `/mcp` that is not a public tool surface.

## Driven: the free CSV preview cleans a dirty file

`atlas_preview_qa` with a 3-column CSV of 4 rows (a padded value, a duplicate row and one fully empty row):

```
name,email,notes
 Alice ,alice@example.com, keep
Bob,bob@example.com,
Bob,bob@example.com,
,,
```

returned `ok: true`, `price_usdc: 0`, `stored: false` and:

| Field | Value |
|---|---|
| `rows_in` / `rows_out` | 4 / 2 |
| `dropped_empty_rows` | 1 |
| `duplicates_removed` | 1 |
| `cells_trimmed` | 2 |
| `cells_emptied_to_null` | 5 |
| `empty_by_column` | name 0/2, email 0/2, notes 1/2 |

The cleaned preview returned Alice's row with `notes` "keep" (trimmed) and Bob's row with `notes: null`; the audit report line read `rows_in=4 | rows_out=2 | dropped_empty=1 | duplicates_removed=1 | cells_trimmed=2 | cells_emptied_to_null=5`. A malformed CSV (a 4-field row under a 3-column header) was refused instead of cleaned: `isError: true`, `error: CSV_ROW_WIDTH_MISMATCH`, `charged: false`.

A clean 2-row CSV returned `rows_in=2 | rows_out=2 | dropped_empty=0 | duplicates_removed=0` with the preview rows and CSV echoed back. The free tier caps the audit at 100 rows and the cleaned output at 10 rows, which the response states itself.

## Driven: the free verification previews

- `atlas_verify_preview` with `emails: ["alice@example.com"]` returned `verdict: reject`, `score: 0`, `reasons: ["reserved_domain"]`, `evidence: truncated_preview`, and summary counts total 1, reject 1.
- `atlas_verify_preview` with `domain: "corpusiq.io"` returned `mail_readiness: review` with flags `mx_present` and `rdap_not_registered_but_dns_present`, and `mx_present`, `spf_present` and `dmarc_present` all true (`evidence: truncated_preview`).

The `atlas_verify_preview` description sets the limit: no SMTP probe, catch-all unknown, and accept means low observed risk, not guaranteed delivery.

## The paid tiers, read from the catalog and the x402 challenge

`atlas_catalog` and `atlas_data_qa_x402` both returned `product_id: atlas_ai_data_qa_v1` with `offer_status: ACTIVE`, `payment_mode: X402_LIVE`, `payment_proof: X402_SETTLEMENT`, currency **USDC** on network **eip155:8453** (Base). The QA tiers: **trial $0.01 for 200 rows once per customer**, **agent $1 for 1,000 rows**, **standard $15 for 5,000 rows**. `atlas_data_qa_x402` returned a live x402 v2 challenge: `error: PAYMENT-SIGNATURE header is required`, `method: POST`, resource `https://atlas-worker.hosamhosaam5.workers.dev/x402/atlas_ai_data_qa_v1`, asset `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, `payTo` `0x59Ea688b36464133E71873d8BeE8Fcb3BC369383`, `maxTimeoutSeconds: 300`, with the trial amount as `10000` (6-decimal USDC).

The five verify and enrichment tools publish their per-call prices the same way: `verify_email` **0.002 USDC**, `verify_emails_batch` **0.04 USDC** (up to 100 emails), `verify_domain` **0.002 USDC**, `enrich_company` **0.008 USDC**. None of them executes inside MCP: each returns the payment instructions and challenge, and says malformed input is refused before settlement.

## Limits, recorded

- The free QA preview is **truncated to 10 cleaned rows** and 100 audited rows; the full cleaned file, audit report and change log need a paid tier.
- The preview takes CSV **text** only; the offer describes XLSX as part of the paid product.
- No SMTP probe; catch-all is reported unknown; the vendor says `accept` means low observed risk, not guaranteed delivery.
- The vendor states email delivery is not promised; results arrive in the API/A2A response.
- Paid settlement is USDC on Base via x402 only; no card path is offered.
- The `MCP` endpoint never settles payment itself; a client must call the HTTP endpoint with a `PAYMENT-SIGNATURE`.

## Where this earns its place

No other catalogued server does a pre-import data-quality pass: the spreadsheet utilities in the catalog query local files or merge documents. ATLAS audits the CSV a business is about to import, reports what it trimmed, emptied, deduplicated or dropped, returns the cleaned preview and shows the change log line by line. The email and domain previews sit beside a saturated verification shelf, but the CSV QA job is first of its kind here, and every figure above came from a driven call.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at https://atlas-worker.hosamhosaam5.workers.dev/mcp/public; serverInfo `io.github.hosamhosaam5-ops/atlas` 1.0.1, protocol 2025-06-18, **8** tools.
- `atlas_preview_qa` three times (clean 2-row CSV, dirty 4-row CSV, malformed row-width CSV), `atlas_verify_preview` twice (one email, one domain), `atlas_catalog` and `atlas_data_qa_x402`: all answered **HTTP 200**; the dirty-CSV and malformed-CSV figures are quoted above.
- Official MCP Registry search `atlas`: `io.github.hosamhosaam5-ops/atlas` 1.0.1 `isLatest`, published 2026-12-16T06:21:25Z, repository `github.com/hosamhosaam5-ops/atlas-worker`.
- No payment was made, no key was created and no account was registered.

## Frequently asked

### Is the CSV QA really free?

The preview is: `atlas_preview_qa` answered with `price_usdc: 0` and `stored: false` for a 100-row audit, capped at 10 cleaned rows. The full cleaned file runs on the x402 tiers (trial $0.01 per 200 rows).

### What does the QA preview check?

The audit report counts rows in and out, empty rows dropped, exact duplicates removed, cells trimmed and empty cells set to null, with empty counts per column; the change log gives the same counts line by line.

### Does atlas_verify_preview send a test email?

No. Its description says there is no SMTP probe, catch-all is unknown, and an accept verdict means low observed risk rather than guaranteed delivery.

### How does payment work?

The MCP endpoint never settles payment. `atlas_data_qa_x402` and the verify tools return an x402 v2 challenge (USDC on Base, network eip155:8453) and the caller posts a `PAYMENT-SIGNATURE` header to the named HTTP endpoint.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december19-2026-evening)
