---
title: "FacturNorm MCP - EU E-Invoice Rules a Validator Can Cite"
description: "Seven keyless tools that check an EN 16931 invoice against the schema, the KoSIT, Peppol and Factur-X rule sets, and explain the rule that failed."
category: "Finance"
stars: "0 (eliovermeer/facturnorm-en16931-mcp, MIT)"
added: 2026-12-11
source: "chatmcp/mcpso issue #9517 filed 2026-12-11T07:01:52Z; POST initialize, tools/list and eight tools/call requests on https://facturnorm.com/api/mcp read 2026-12-11 between 10:27Z and 10:31Z; quota and endpoint notes from https://facturnorm.com/en/developers read the same hour"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, e-invoicing, eu, compliance, finance, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# FacturNorm MCP

**An e-invoice is rejected by a rule number, and the person who has to fix it does not know what `BR-DE-15` means.** This server puts the rule set, the identifier checks and a live XML validator behind seven tools that answer without an account: what the rule requires, whether an identifier is arithmetically valid, and which exact rule an invoice breaks.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://facturnorm.com/api/mcp
Auth:          none
Tools:         7
Protocol:      2025-03-26
Server:        facturnorm-en16931-mcp 1.0.0
Quota:         20 free checks a day per IP, 429 when exceeded
Repository:    eliovermeer/facturnorm-en16931-mcp (MIT, created 2026-12-09)
Scope:         technical EN 16931 validation only, EU servers, zero file retention
```

## The handshake, measured

`initialize` with no credential answered **200** in **398 ms** as **facturnorm-en16931-mcp** version **1.0.0** on protocol **2025-03-26**, declaring the tools capability alone. The server's own instructions set the boundary that matters in this domain: *"FacturNorm provides technical EN 16931 norm validation and conversion only. It is NOT a French PA/PDP, NOT a Peppol Access Point, NOT a GoBD/10-year archive, and NOT tax or legal advice."* `tools/list` returned **7** tools, each with a typed input schema.

| Tool | Input | What it does |
|---|---|---|
| `lookup_en16931_error` | `code`, `locale` | Any of 100 official EN 16931, KoSIT XRechnung, Factur-X, Peppol BIS 3.0 and veraPDF rules, with the business term, severity, causes and fix steps |
| `validate_einvoice_xml` | `xml`, `mode`, `locale` | Full deterministic XSD plus KoSIT, EN 16931, XP Z12-012 and Peppol Schematron validation on raw CII or UBL |
| `check_eu_vat_id` | `value` | EU VAT syntax and country check digits for DE, FR, BE, NL, AT, IT, ES and PL |
| `check_sepa_iban` | `value` | SEPA IBAN against country lengths and ISO 13616 Mod-97-10 |
| `check_siret_siren` | `value` | French SIREN and SIRET with INSEE Luhn verification |
| `check_leitweg_id` | `value` | German public-sector Leitweg-ID (BT-10, BR-DE-15) with ISO 7064 Mod-97 check digits |
| `generate_xrechnung_skonto` | `days`, `percent` | A compliant BR-DE-18 Skonto string and its XML snippet for BT-20 |

## Eight calls driven

**The identifier checks, all under 250 ms.** Each answered **200** with a verdict and a reason rather than a bare boolean. `check_eu_vat_id` on **DE811907980** returned `valid: true`, *"Valid EU VAT format"*. On **FR40394848038** it returned `valid: false` with *"French numeric VAT key failed Mod-97 check"*, which is the useful proof that the French path does real arithmetic. `check_sepa_iban` on **DE89370400440532013000** returned `valid: true`, *"Valid ISO 13616 Mod-97-10 IBAN"*. `check_siret_siren` on **73282932000074** returned `valid: true` and decomposed it to SIREN **732829320**. `check_leitweg_id` on **04011000-1234512345-06** returned `valid: true` with `remainder: 1`. `generate_xrechnung_skonto` with **14** days and **2%** returned `#SKONTO#TAGE=14#PROZENT=2.00#` plus the `<ram:SpecifiedTradePaymentTerms>` snippet to paste.

**The rule lookup.** `lookup_en16931_error` on **BR-DE-15** returned `found: true`, business term **BT-10**, severity **fatal**, and the operational detail that makes it worth calling: the rule blocks submission to German portals ZRE and OZG-RE, and the first recorded cause is that the Leitweg-ID *"appears visually on the PDF header or body text but was never mapped to XML tag BT-10"*.

**A deliberately broken invoice.** `validate_einvoice_xml` on a five-element UBL invoice missing its parties answered **200** in **12,783 ms** with `standard: "ZUGFeRD / Factur-X"`, `version: "2.5 / 1.09"`, `profile: "EN 16931"`, `syntax: "UBL"`, `errorCount: 1`, and one finding: `ruleId` **cvc-complex-type.2.4.b**, layer **xsd**, cause *"XML structure violates the official UN/CEFACT CII or OASIS UBL schema"*. The response also carries the input's **SHA-256**, `webValidatorUrl`, and `remainingToday: 19`.

## Why this matters for operators

- **The rule number becomes an instruction.** A rejected invoice is a support ticket in most businesses; here the code comes back with three named causes and the steps to fix each, which is the difference between a retry and a repair.
- **Identifier checks are the cheapest rejections avoided.** A Leitweg-ID checksum or a failed SIRET Luhn test fails an invoice before it is ever sent, and each costs one call.
- **The validator states which standard and version it applied.** ZUGFeRD / Factur-X **2.5 / 1.09** at profile EN 16931 with the syntax named is a result that can be filed next to the invoice.
- **A hash of the input with the verdict** is what makes an audit trail out of a validation.

## Limits recorded

- **A wrong argument name produces a false negative, not an error.** The identifier tools take a single `value` field. Called with `vat_id` or `iban` instead, the server ignored the unknown key and answered `valid: false` with *"Does not match supported EU VAT structure"* rather than a parameter error. A caller reading only `valid` would conclude a correct identifier was wrong.
- **Validation is slow relative to the checks.** **12,783 ms** for one small invoice against about **230 ms** for an identifier check; a batch of invoices is a queue, not a loop.
- **A quota that the listing does not mention.** The response carries `remainingToday`, and the developers page names the rule: **20** requests a day per IP with **429** when exceeded. Nothing in the MCP tool list states the limit.
- **Rule coverage is not absolute.** **100** rule codes are documented, and the tool says technical validation only: it is not a French PA/PDP, not a Peppol Access Point, not an archive, and not tax or legal advice. A compliant invoice still needs a permitted platform in the jurisdictions that mandate one.
- **An older protocol revision.** The server answers **2025-03-26** where current clients negotiate **2025-06-18**. That works, and it is worth knowing when a client feature depends on the newer revision.
- **`validate_einvoice_xml` accepted a schema-invalid document without complaint at the transport level.** The call succeeded with a clean **200**; the verdict was inside the body. Status-only clients will miss every rejection.
