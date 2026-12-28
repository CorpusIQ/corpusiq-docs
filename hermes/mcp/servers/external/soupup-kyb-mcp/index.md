---
title: "SoupUp KYB MCP - Company, Tax ID and Sanctions Check"
description: "Five zero-auth KYB tools over GLEIF, EU VIES, SEC EDGAR and the OFAC, UN and EU sanctions lists, with 11 tax and bank ID validators."
category: "Compliance"
stars: "n/a (hosted remote; zero auth, free tier 5 vendors a call)"
added: 2026-12-27
source: "chatmcp/mcpso issue #10885 (2026-12-28T00:06:21Z); keyless initialize, tools/list and nineteen tools/call on https://kyb.soupup.ai/mcp read 2026-12-28 between 04:03Z and 04:12Z; https://kyb.soupup.ai read the same hour; the OFAC SDN.CSV downloaded from sanctionslistservice.ofac.treas.gov the same hour (19,635 rows) to check the screen; official registry record io.github.weardo/soupup-kyb-mcp 1.0.1 (isLatest) against serverInfo 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, kyb, kyc, sanctions, ofac, gleif, vies, vat, ein, iban, compliance, keyless]
last_updated: "2026-12-27"
---

# SoupUp KYB MCP

**One company name into GLEIF, the EU VIES register, US SEC EDGAR and three sanctions lists, out comes a PASS or a list of risk flags with a receipt id. Five zero-auth tools where the free tier batches five vendors at a time.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://kyb.soupup.ai/mcp
serverInfo:    soupup-kyb 1.0.0, protocol 2025-11-25, titled "SoupUp Global KYB, Tax ID & Sanctions Verification MCP"
Auth:          none; zero auth for single checks and 5-vendor batches
Tools:         5
Registry:      io.github.weardo/soupup-kyb-mcp 1.0.1 (isLatest, published 2026-12-27T23:52:32Z)
REST:          POST https://kyb.soupup.ai/v1/kyb
Discovery:     https://kyb.soupup.ai/.well-known/mcp.json
Filed:         chatmcp/mcpso #10885, 2026-12-28T00:06:21Z
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-11-25** as **soupup-kyb** **1.0.0**. A keyless `POST tools/list` answered **200** with **five** tools:

| Tool | Required input | What it answers |
|---|---|---|
| `verify_company_kyb` | none (`company_name`, `lei`, `tax_id`, `tax_id_type`, `iban`, `country`, `ticker`, `include_ownership`) | The one-shot pre-flight: entity, tax ID, IBAN and sanctions in parallel, plus `verdict` and `risk_flags` |
| `verify_legal_entity` | none (`lei`, `company_name`, `ticker`, `cik`, `country`, `include_ownership`) | GLEIF Global LEI record with optional parent tree, and US SEC EDGAR EIN and CIK |
| `validate_tax_or_bank_id` | `id` | Live EU VIES VAT, GSTIN, PAN, CIN, IFSC, IBAN, EIN, UK VAT, AU ABN, SG UEN |
| `screen_sanctions` | `query` | US OFAC (SDN and Non-SDN and aliases), UN Security Council consolidated, EU Financial Sanctions |
| `batch_verify_vendors` | `vendors` | Full KYB over a list: free tier up to 5 vendors a call, Pro API key up to 50 |

## Calls driven

**The one-shot check.** `verify_company_kyb` with `company_name` *Siemens AG* returned `verdict: PASS`, empty `risk_flags`, and `summary.resolved_legal_name` **Siemens Energy AG**, LEI **5299004MG7BJU2QS6Q75**, jurisdiction **CH**, registered as **CHE-345.528.351**, legal address Freilagerstrasse 40, Zürich 8047, `registry_status` VERIFIED, `entity_status` ACTIVE, `sanctions_status` "PASS (0 hits)", over 14 name matches. With `company_name` *Apple Inc* and `ticker` AAPL: resolved **Apple Inc.**, LEI **HWUPKR0MPOU8FGXBT394**, SEC EIN **94-2404110**, sanctions PASS, 24 matches.

**The LEI lookup.** `verify_legal_entity` on LEI **529900T8BM49AURSDO55** returned **Ubisecure Oy**, FI, ACTIVE, registration ISSUED, legal form DKUW, registered as 1748721-4, other names including Ubisecure Inc and Ubisecure Solutions Oy, golden copy date 2026-12-27.

**The ID validator.** `validate_tax_or_bank_id` on **DE89370400440532013000** returned `id_type` IBAN, `verdict` PASS, `formatted` "DE89 3704 0044 0532 0130 00", `syntax_valid` and `checksum_valid` true, `metadata` bban and check digits, and `registry_status: CHECKSUM_ONLY` with `live_registry_verified: false`. It also returns a `receipt_id` and `checked_at`.

**The sanctions screen.** `screen_sanctions` reported `screened_records` **29,138** from four lists: OFAC_SDN **19,635** (as of 2026-12-27), OFAC_CONS **486**, UN_SC **1,008**, EU_FSF **8,009** (as of 2026-12-16), `dataset_as_of` 2026-12-27T23:59:56Z. Threshold `min_score` defaults to 0.82.

**Batch.** `batch_verify_vendors` with two vendors returned `total_processed` 2, `tier_limit` **5**, `truncated_at_tier_limit` false, counts PASS 2, and per-vendor resolved names Siemens Energy AG and SHELL PLC with their receipt ids.

## What the screen caught, and what it missed

Twelve of nineteen screened names behaved as a compliance reader expects: **FAIL** at score 1 for Wagner Group (alias match on PRIVATE MILITARY COMPANY 'WAGNER', OFAC_SDN:22543), Sberbank, Rosneft, Alfa-Bank, Gazprom Neft, VTB Bank, Mechel, Kamaz, Sovcombank, Nord Stream 2, MTS Bank and Lukoil, and **REVIEW** at 0.826 for Suleiman Kerimov (OFAC_SDN:24325).

The screen returned **PASS for Gazprombank and Severstal**. The OFAC SDN file downloaded from treasury the same hour (19,635 rows, the same count the tool reports) carries `GAZPROMBANK JOINT STOCK COMPANY`, `GAZPROMBANK (SWITZERLAND) LTD` and `PUBLIC JOINT STOCK COMPANY SEVERSTAL`. PASS on those two names is a measured recall gap, not a clean result. A low `min_score` of 0.5 did not change the Gazprombank answer.

Nine other PASS answers matched the file: Gazprom (the SDN file carries its subsidiaries, not the parent), Aeroflot, Rusal, Transneft, Tinkoff, Novatek, Polymetal, MTS (parent) and Magnit - the SDN file carries only subsidiaries or unrelated names for each.

## Recorded defects and limits

- **Sanctions recall gap on two of nineteen names tested** (Gazprombank, Severstal), measured against the SDN file the same hour. Treat PASS as a screen, never as clearance.
- **A name resolves to the strongest GLEIF match.** `Siemens AG` came back as **Siemens Energy AG** with its CH registry number; read `resolved_legal_name` before relying on the answer.
- **IBAN validation is checksum-only.** The validator's own `registry_status` read `CHECKSUM_ONLY` and `live_registry_verified: false`; EU VAT through VIES is the live check.
- **Version drift.** Registry **1.0.1** against serverInfo **1.0.0**.
- **EU sanctions list is a day behind.** EU_FSF source `as_of` 2026-12-16 against OFAC as of 2026-12-27.
- **No published price.** The site documents a free tier of 5 vendors a call and a Pro key up to 50; no amount was listed on the pages read.
- **A missing required argument is a soft failure.** `screen_sanctions` with `query` absent returns HTTP 200 with `verdict: FAIL` and `"reason": "Query must be at least 2 characters."`

## FAQ

### Do I need an API key?

No, for single checks and batches of up to five vendors. Keyless `initialize`, `tools/list` and nineteen `tools/call` requests answered **200** on 2026-12-28. A Pro key raises the batch limit to 50 vendors a call.

### Can I trust a PASS from the sanctions screen?

Not on its own. Against the OFAC SDN file of the same hour the screen caught Wagner, Sberbank, Rosneft, Alfa-Bank, Gazprom Neft, VTB, Mechel, Kamaz, Sovcombank, Nord Stream 2, MTS Bank and Lukoil, and missed Gazprombank and Severstal. It returns a receipt id and the list counts it screened, so the check is auditable, not conclusive.

### How does this compare with the corpdex guide?

[corpdex](/hermes/mcp/servers/external/corpdex-mcp/) checks a supplier against fourteen national registries plus GLEIF and EU VIES and answers whether the register's name matches the invoice. SoupUp KYB adds an 11-type tax and bank ID validator (GSTIN, PAN, CIN, IFSC, IBAN, EIN, UK VAT, AU ABN, SG UEN), a GLEIF parent-ownership tree, SEC EDGAR EIN/CIK and a unified three-list sanctions screen behind one call.

### Which identifiers can it validate?

`validate_tax_or_bank_id` lists EU VAT (live VIES), GSTIN, PAN, CIN, IFSC, IBAN (86 countries per the vendor page), US EIN, UK VAT, AU ABN and SG UEN, with `id_type` AUTO by default.

## Related guides

- [corpdex MCP - Supplier Checks Across 14 Registers](/hermes/mcp/servers/external/corpdex-mcp/)
- [SoupUp Food MCP - Additive and Recall Compliance](/hermes/mcp/servers/external/soupup-food-mcp/)
- [DoraFolio MCP - Validate EU DORA Register of Information](/hermes/mcp/servers/external/dorafolio-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
