---
title: "Cairnscale MCP - UK VAT, CIS and pEPR Checks"
description: "Keyless MCP with 8 deterministic UK compliance preflights: VAT s.55A and CIS, MTD ITSA thresholds, pEPR RPD, late payment interest and PA2023."
category: "Compliance / UK Tax"
stars: "n/a (hosted remote Streamable HTTP, keyless; the vendor sells a paid run service alongside it)"
added: 2027-01-02
source: "mcpservers.org sitemap shard servers/21 addition read 2027-01-02T10:01Z (slug cairnscale-uk-compliance-mcp); POST https://cairnscale.uk/mcp initialize 200 as io.github.cairnscale/uk-compliance-mcp 1.1.5 and tools/list 8 tools; six tools/call driven the same hour; registry.modelcontextprotocol.io io.github.cairnscale/uk-compliance-mcp 1.1.1 to 1.1.5"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, uk, compliance, vat, cis, mtd, pepr, late-payment, keyless]
last_updated: "2027-01-02"
---

# Cairnscale MCP

**Eight deterministic UK compliance preflight checks behind one keyless endpoint: VAT section 55A and CIS crossfoot, the MTD ITSA gross-turnover wave (SI 2026/336), pEPR producer tier and the 15-column RPD header, ecommerce payout reconciliation, the Procurement Act 2023 threshold checks, late-payment statutory interest and a DRCF/EU AI Act readiness checklist. Every answer returns a `proofSha256` and a disclaimer that it does not file.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://cairnscale.uk/mcp
Auth:          none for tools/call; vendor pricing runs at GBP 1.95 per call context
Tools:         8, deterministic checks
serverInfo:    io.github.cairnscale/uk-compliance-mcp 1.1.5
Registry:      io.github.cairnscale/uk-compliance-mcp 1.1.1 to 1.1.5, published 2027-01-01T19:54Z to 2027-01-02T09:48Z
Vendor:        cairnscale.uk (trust page cairnscale.uk/trust)
```

## The handshake, measured

`POST https://cairnscale.uk/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as **io.github.cairnscale/uk-compliance-mcp 1.1.5** on protocol 2025-06-18, with an empty instructions string.

`tools/list` answered **HTTP 200** with **8** tools:

| Tool | What it checks | Required args |
|---|---|---|
| `uk_vat_cis_check` | UK VAT s.55A reverse charge, CIS labour/materials split and an integer-pence crossfoot | `net_gbp`, `vat_gbp`, `gross_gbp` |
| `uk_mtd_itsa_threshold` | MTD ITSA (SI 2026/336) gross turnover wave and the four quarter dates | none (all optional) |
| `uk_pepr_rpd_check` | UK pEPR producer tier and the 15-column RPD header for 1 April 2027 | `annualTurnoverGbp`, `packagingTonnes` |
| `uk_pepr_rpd_autofix` | Rewrites a pEPR RPD CSV into the canonical 15-column header, with row diffs | `csvText` |
| `uk_shop_payout_reconcile` | Exact integer-pence ecommerce payout against a ledger posting | `gross_gbp`, `posted_gbp` |
| `uk_pa2023_threshold_check` | Procurement Act 2023 threshold, s.68 30-day payment and s.52 KPI check | `valueInclVatGbp` |
| `uk_late_payment_statutory_interest` | Late Payment of Commercial Debts (Interest) Act 1998 interest, fixed compensation and s.5A check | `principalGbp`, `daysOverdue` |
| `uk_drcf_ai_readiness` | UK DRCF agentic AI and EU AI Act Art. 50 operational readiness, 6 checks scored | none |

## Driven: six calls on 2027-01-02

- **`uk_vat_cis_check` `{"net_gbp": 100, "vat_gbp": 20, "gross_gbp": 120}`** returned `ok: true`, `tax_code: "STD20"`, totals net **£100.00**, supplier VAT **£20.00**, gross **£120.00**, notional DRC box 1 and 4 **£0.00**, and a `proofSha256`.
- **`uk_mtd_itsa_threshold` with £50,000 self-employment gross** returned `statutoryBasis: "SI 2026/336"`, qualifying income **£50,000.00**, `wave: "APRIL_2027"`, `quarterMode: "standard"`, and the four quarters: Q1 2026-04-06 to 2026-07-05 (deadline 2026-08-07), Q2 2026-07-06 to 2026-10-05 (deadline 2026-11-07), Q3 2026-10-06 to 2027-01-05 (deadline 2027-02-07), Q4 2027-01-06 to 2027-04-05 (deadline 2027-05-07).
- **`uk_pepr_rpd_check` with £2,000,000 turnover and 50 tonnes** returned `obligationTier: "large"`, `deadlineDate: "2027-04-01"`, and the echoed inputs; `headerColumnCount` and `headerValid15Columns` read null because no CSV was passed.
- **`uk_late_payment_statutory_interest` £1,000 principal, 30 days overdue** returned BoE base rate **3.75%**, statutory rate **1175 bps (11.75%)**, daily interest **£0.32**, total interest **£9.66**, fixed compensation **£70.00**, total statutory claim **£1,079.66**, and `reasonableRecoveryCostsEligible: true`.
- **`uk_pepr_rpd_autofix` on a two-column CSV** returned `headerRepaired: true`, one row processed, one fix, and the canonical 15-column header: `organisation_id, subsidiary_id, organisation_size, submission_period, packaging_activity, packaging_type, packaging_class, packaging_material, packaging_material_subtype, from_country, to_country, packaging_material_weight, packaging_material_units, transitional_packaging_units, ram_rag_rating`.
- **`uk_drcf_ai_readiness` with one of six boxes ticked** (`humanApprovalGate: true`, `zeroPublicPiiUpload: false`) returned `ok: false`, score **17**, 1 of 6 passed, and the five gaps: zeroPublicPiiUpload, auditLogEnabled, aiLabellingEnabled, retentionPolicyDocumented, fallbackTested.

## Limits, caveats and defects

- **Not advice and not a filing.** Every answer carries: "Deterministic preflight check only. Not regulated UK tax, accounting or legal advice and does not file to HMRC or DEFRA. Verify with a qualified adviser before filing."
- **The answers advertise a paid service.** Each response carries a `next` block with the vendor's prices: **£1.95 per run**, a "quick fix" capped at **£495** (£0 upfront), and arrears builds **£1,500+** billed in arrears, plus a link to cairnscale.uk/trust. The MCP calls themselves answered 200 keylessly.
- **Five registry versions in 14 hours.** `io.github.cairnscale/uk-compliance-mcp` published 1.1.1 at 19:54Z on 2027-01-01, then 1.1.2 (21:27Z), 1.1.3 (22:06Z), 1.1.4 (00:07Z) and 1.1.5 (09:48Z on 2027-01-02) - the endpoint we measured already answered 1.1.5.
- **Header check is optional on the tier tool.** Passing no `headerColumns` leaves the 15-column fields null; `uk_pepr_rpd_autofix` is the tool that actually rewrites the header.
- `uk_drcf_ai_readiness` is a self-assessment checklist, not a certification.

## FAQ

### Is Cairnscale MCP free?

The endpoint answers `initialize`, `tools/list` and `tools/call` with **HTTP 200 and no credential**. Each response advertises the vendor's paid run service (from £1.95 per run, quick fix capped at £495, arrears builds £1,500+).

### What UK rules does it check?

VAT section 55A reverse charge and CIS, MTD ITSA gross-turnover thresholds under SI 2026/336, pEPR producer tier and the RPD CSV, the Procurement Act 2023 threshold and payment terms, late-payment statutory interest under the 1998 Act, and a DRCF/EU AI Act readiness list.

### Can it file for me?

No. It is a preflight: it returns pass/fail, the issues, a proof hash and an explicit disclaimer that it does not file to HMRC or DEFRA.

## See also

- [EU EPR Packaging MCP - PPWR Codes and LUCID Weights](/hermes/mcp/servers/external/eu-epr-packaging-mcp/) - the EU packaging-rules counterpart
