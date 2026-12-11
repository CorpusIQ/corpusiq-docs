---
title: "EU/FR B2B Compliance MCP: SIREN, VAT and Factur-X"
description: "Twelve keyless tools over live INSEE SIRENE company data, VIES VAT and Factur-X EN16931 validation, a French 2026 fiscal engine and SHA-256 audit receipts."
category: "Finance & Accounting"
stars: "n/a (hosted; keyless, deterministic zero-LLM)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9557; POST initialize, tools/list and eight tools/call requests on https://compliance.bltech.tech/mcp read 2026-12-11 at 18:02Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday-supplement, finance, compliance, kyb, vat, vies, siren, siret, facturx, e-invoicing, france, eu, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# EU/FR B2B Compliance MCP

**Most compliance failures are arithmetic, not judgement.** A supplier's company number is one digit off, a French VAT key is computed with the wrong modulus, a Factur-X invoice omits the one field that makes it a legal document. None of these need a person to rule on them, and every one of them stops a payment or an intra-EU sale because nobody checked the number before it was sent. This server does the checking in a single call and returns the exact rule that failed, so the fix is an edit rather than a phone call.

```text
Server type:   Remote, Streamable HTTP (stateless)
Endpoint:      https://compliance.bltech.tech/mcp
Auth:          none (keyless on initialize, tools/list and tools/call)
Tools:         12 (read-only)
Protocol:      2025-06-18
Server:        eu-b2b-compliance-api 1.5.0
Data:          live INSEE SIRENE (recherche-entreprises.api.gouv.fr, DINUM), VIES,
               Factur-X / EN16931, the French 2026 fiscal parameters
Audit:         every response carries a SHA-256 receipt over the full payload
```

## The handshake, measured

`initialize` answered **200** with no credential, as **eu-b2b-compliance-api 1.5.0** on protocol **2025-06-18**, declaring the `tools`, `resources` and `prompts` capabilities. Its instructions state what the server is before the first call: stateless, deterministic, zero LLM runtime, twelve read-only tools, and a SHA-256 receipt over each full payload. That last point is the one that matters to an auditor, because the answer can be reproduced and the input proven rather than trusted.

`tools/list` returned **12** tools.

| Tool | What it does |
|---|---|
| `enrich_fr_company_live` | Live lookup of a French company by SIREN or SIRET: legal name, NAF, legal nature, status, creation date and derived VAT |
| `validate_siren` | Validate a 9-digit SIREN (Luhn) and return its derived French VAT key |
| `validate_siret` | Validate a 14-digit SIRET, establishment and head-office checks |
| `validate_eu_vat` | Offline format and checksum check of an EU VAT number, with the Art. 138 boundary stated |
| `verify_eu_vies_live` | Live VIES consultation that returns an official consultation number |
| `validate_iban` | IBAN structural and checksum validation with SEPA membership |
| `validate_facturx_xml` | Validate a Factur-X / CII XML invoice against the EN16931 business rules |
| `validate_facturx_pdf` | Validate a Factur-X / ZUGFeRD PDF/A-3 invoice |
| `calculate_fr_2026_fiscal` | The French 2026 micro-enterprise versus SASU computation, by the year's parameters |
| `audit_eu_supplier_kyb` | One-call supplier gate: SIREN + VAT + IBAN, returning a status, a risk score and flags |
| `audit_facturx_2026` | A Factur-X invoice graded for the September 2026 French e-invoicing reform |
| `validate_batch` | Validate a batch of identifiers in one request |

## What it returned, driven

Eight of the twelve tools were called with real inputs.

**A French company, resolved live.** `enrich_fr_company_live` on SIREN **552032534** returned **DANONE**, `active: true`, NAF **70.10Z**, legal nature **5599**, created **1955-01-01**, head office SIRET **55203253400703**, and the derived VAT **FR27552032534**, sourced from `recherche-entreprises.api.gouv.fr` (DINUM / INSEE SIRENE), with `cache_status: MISS` on the first read and a full-payload receipt.

**The VAT key is arithmetic, and it says so.** `validate_eu_vat` on **FR40552032534** returned `valid: false` with `checksum_detail: "Clé FR attendue 27 (reçu 40)"` and `eu_member_state: true`, `format_valid: true`. The key on a French VAT number is `(12 + 3 * (SIREN mod 97)) mod 97`, which is exactly what the tool computed to say the correct key was **27**. It also names the boundary in the same response: the offline check is only the math, and an intra-EU Art. 138 exoneration needs the live VIES path.

**An IBAN that passes.** `validate_iban` on **FR1420041010050500013M02606** returned valid, formatted as `FR14 2004 1010 0505 0001 3M02 606`, `sepa_member: true`.

**The fiscal engine, by the year's own parameters.** `calculate_fr_2026_fiscal` on **EUR 100,000** of turnover returned its legal basis up front (CGI Art. 293 B / 293 E / 283-2, LFSS 2026 at a **31.4 %** PFU, PUMa against a PASS of **48,060** and the September 2026 e-invoicing reform). For the micro-BNC branch it returned eligible false (cap **83,600**), URSSAF **25.6 %** = **25,600**, CFP **200**, VFL **2,200**, net **72,000**; for the capitalised SASU branch it returned fixed overhead **3,480**, corporate tax **19,880** and **76,640** retained in the company. The same 100,000 turnover lands as a take-home figure under one structure and a treasury figure under the other, which is the whole decision.

**The supplier gate that rejects on a bad number.** `audit_eu_supplier_kyb` on the same company with the deliberately wrong VAT key returned `kyb_status: "REJECT"`, `risk_score: 45` and the flag `INVALID_VAT_CHECKSUM`, while its `checks.insee_sirene` block still confirmed DANONE active. That is the correct shape for a gate: the register resolves, and the arithmetic gate still stops the file.

**A Factur-X invoice, graded against the rules.** `validate_facturx_xml` on a minimal CII document returned `valid: false`, syntax **CII_FACTURX_EN16931**, one rule passed (BR-02) and nine that failed, each naming its clause: BR-03 issue date, BR-04 invoice type, BR-05 currency, BR-06 seller name, BR-07 buyer name, BR-16 at least one line, BR-CO-10 line total, BR-CO-15 monetary totals, BR-CO-16 amount due. `audit_facturx_2026` on the same document returned `reform_2026_verdict: "NON_COMPLIANT"` and a **readiness score of 20**. The errors are a checklist, not an opinion.

## Limits and what was not driven

Four tools were listed and not called, and the guide records them rather than implying coverage. `validate_siret` and `validate_facturx_pdf` need a full SIRET and a PDF payload. `validate_batch` needs a batch envelope. `verify_eu_vies_live` requires a requester VAT and a live VIES round trip, which is the path that returns an official consultation number for Art. 138; the offline `validate_eu_vat` says as much in its own response. The server publishes no price, no quota and no account, and the calls above ran without a key, so this is recorded as a keyless public surface rather than a paid tier.

## Where it sits in the catalog

France and the EU already have e-invoicing and company-register precedents here: FacturNorm and XRechnung Pro on the invoice side, VeraxGuard and Japan Corporate Number on the register side, GOFACT and Sanctions Screening on the KYB side. What is new in this server is the combination in one keyless surface: a **live INSEE SIRENE read**, the **French 2026 fiscal computation** and the **Factur-X EN16931 grader** behind the same endpoint, with a SHA-256 receipt on every answer. For an operator selling into France or the EU, that is a supplier check, a VAT check, an invoice check and a structure calculation in the same place, which is the difference between four tabs and one.
