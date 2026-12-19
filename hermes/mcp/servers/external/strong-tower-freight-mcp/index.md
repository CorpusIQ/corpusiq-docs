---
title: "Strong Tower Freight MCP - FMCSA, X12 EDI and LTL Density"
description: "Ten keyless freight tools: FMCSA carrier vetting, a 12-point fraud audit, X12 EDI, LTL density and diesel FSC."
category: "Logistics & Transportation"
stars: "listing via chatmcp/mcpso issue #10198, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10198, the Official MCP Registry entry io.github.stjmelliott/strong-tower-freight-ai-mcp 1.0.0 isLatest, https://strongtoweronline.com/mcp initialized, listed and driven on 2026-12-18, and github.com/stjmelliott/strong-tower-freight-ai-mcp MIT"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, freight, logistics, trucking, fmcsa, edi, x12, ltl, diesel, keyless, remote]
last_updated: "2026-12-18"
---

# Strong Tower Freight MCP

**Ten keyless freight engineering tools over live federal data: FMCSA carrier vetting, a 12-point fraud audit, truck VIN and recall decode, weekly EIA diesel and fuel surcharge, X12 EDI validation and generation, LTL density and NMFC class, and brokerage math.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://strongtoweronline.com/mcp
Auth:          None (zero-auth, read-only)
Tools:         10
Registry:      io.github.stjmelliott/strong-tower-freight-ai-mcp 1.0.0 (Official MCP Registry)
Category:      Logistics & Transportation
License:       MIT (repository), responses carry CC-BY-4.0
```

## The handshake, measured

`initialize` at `https://strongtoweronline.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `com.strongtoweronline/freight-mcp` (title `Strong Tower Consulting Freight Engineering MCP Server`, website `https://strongtoweronline.com/mcp-server`) version **1.0.0**, matching the registry's `isLatest`. `tools/list` answered **HTTP 200** with **10** tools. The server declares tools, resources and prompts capabilities.

The `instructions` string names the publisher, Strong Tower Consulting, LLC of Forest City, Iowa, founded July 29, 2008, Minnesota Business File 2948628-2, phone 763-244-1373, and lists the same ten tools. Every tool is annotated `readOnlyHint: true` and `idempotentHint: true`.

## Ten tools

| Tool | What it does |
|---|---|
| `lookup_usdot_carrier` | Looks up a carrier by USDOT, MC docket or legal name across four live FMCSA open-data sets: authority, insurance and bond, inspections, and 24-month crashes |
| `audit_carrier_fraud_risk` | A deterministic 12-point carrier fraud and double-brokering risk audit with a 0 to 100 score and tier |
| `decode_commercial_truck_vin` | Decodes a 17-character Class 7/8 truck or trailer VIN through NHTSA vPIC and pulls NHTSA recall campaigns |
| `get_eia_diesel_fsc` | Weekly EIA on-highway diesel prices for 11 U.S. and PADD regions plus a fuel surcharge calculation |
| `query_fmcsa_state_census` | 50-state and DC active carrier counts, interstate share and hazmat entities from the FMCSA census |
| `validate_freight_edi_x12` | Validates ANSI X12 freight payloads or built-in samples: 106-character ISA, control-number parity, SE01 segment counts, transaction rules |
| `generate_freight_edi_x12` | Generates X12 204, 990, 214 or 210 interchanges, or diffs two payloads segment by segment |
| `calculate_ltl_nmfc_density` | LTL cubic feet, density, linear feet, 18-tier class against the July 2025 NMFC Docket 2025-1 13-tier class, and a W&I 2-inch overhang re-class |
| `calculate_freight_ops_math` | Deadhead, cost per mile, operating ratio, detention billing, and broker margin and rep commission splits |
| `get_strong_tower_entity` | The publisher's own entity record and brand disambiguation sections |

## Driven calls, measured

- **`lookup_usdot_carrier`** on USDOT `264184` returned **SCHNEIDER NATIONAL CARRIERS INC**, status Active, Interstate, authorized for hire, safety rating Satisfactory (2003-02-20), dockets MC-133655 active and MC-118159 inactive, **9,866** power units, **11,335** drivers, **$1,000,000** BIPD on file, **15,141** inspections, vehicle out-of-service **10.27%** against the 22.26% national benchmark, driver out-of-service **0.64%** against 6.67%, **693** crashes in 24 months, vetting posture `CLEAR_NO_ALERTS` with one low signal (`UNDELIVERABLE_MAIL_FLAG`).
- **`audit_carrier_fraud_risk`** on the same USDOT returned audit version `12-point-v1`, **risk_score 3** of 100, **LOW_RISK_PROCEED**, 0 fail and 1 warn: `ADDRESS_STATE_MISMATCH` (3 of 6 points) because FMCSA flags undeliverable correspondence. Its twelve checks cover USDOT authority status, pending revocation, a zero-power-unit shell test, BIPD coverage, BMC-84 bond and dual authority, MCS-150 hygiene, address and state mismatch, authority tenure, safety and out-of-service rates, crash frequency ratio, tender email domain, and payment-diversion or factoring change.
- **`decode_commercial_truck_vin`** on `3AKJHHDR9LSLV0001` returned **FREIGHTLINER Cascadia**, model year **2020**, Truck-Tractor, Class 8, 6x4, Detroit Diesel DD15 14.8 L, plant Saltillo, Coahuila, Mexico; NHTSA vPIC reported the check digit does not calculate properly (`iso3779_check_digit_valid: false`), and **21** recall campaigns, the first `19V066000` (front air bag).
- **`get_eia_diesel_fsc`** for the Midwest (PADD2): week ending **2026-12-14**, diesel **$4.828/gal**, prior week $5.161, two weeks prior $5.388, change over a year **+$1.261**. At base $1.20, 6.5 mpg and 1,000 miles it returned **$0.5582/mile** and **$558.15** total, with the formula printed.
- **`query_fmcsa_state_census`** on Iowa returned rank **21** by interstate carriers: **26,857** active USDOT entities, **11,326** active interstate carriers, **1,751** hazmat entities, 42.17% interstate share, snapshot **2026-12-05**. National totals: **2,221,528** active entities, **686,694** active interstate carriers, **146,196** hazmat entities, 51 jurisdictions.
- **`calculate_ltl_nmfc_density`** on 48 x 40 x 60 in at 500 lb, quantity 1: **66.67** cubic feet, **7.5 PCF**, **3.33** linear feet, standard 18-tier **Class 125** and Docket 2025-1 **Class 125** (Sub 5, 6 to <8 PCF). A 2-inch W&I overhang drops the density to **6.64 PCF**, re-classing the 18-tier class to **150**.
- **`calculate_freight_ops_math`** deadhead on 500 loaded and 100 empty miles: **16.67%** deadhead, 600 total miles, 83.33% loaded ratio.
- **`validate_freight_edi_x12`** on the built-in 204 sample: `valid: true`, Motor Carrier Load Tender, **25** segments, **0** errors, **0** warnings, 106-character ISA.

## Coverage, sources and pricing

The server is free with no key and no account. Responses cite their sources: the FMCSA Company Census (`az4n-8mr2`), licensing and insurance (`6eyk-hxee`), SMS inspections (`rbkj-cgst`), the 24-month crash file (`aayw-vxb3`), EIA weekly retail diesel, and NHTSA vPIC. Responses carry a `CC-BY-4.0` publisher block naming Strong Tower Consulting, LLC. The census block states its snapshot was compiled **2026-12-05T05:20:20Z** and that it contains aggregate counts only, no individual carrier records.

`generate_freight_edi_x12` and `validate_freight_edi_x12` were listed but the generator was not driven; the validator was driven on its own built-in 204 sample, which is synthetic data.

## Where this earns its place

The catalog's freight shelf already carries [Carrier Ledger](/hermes/mcp/servers/external/carrier-ledger-mcp/) for three-tool FMCSA checks, [PackOpt](/hermes/mcp/servers/external/packopt-mcp/) for cartonization and carrier DIM quotes, [Air Waybill Tracker](/hermes/mcp/servers/external/airwaybill-tracker-mcp/) for air waybills, [PlainFreight](/hermes/mcp/servers/external/plainfreight-mcp/), and [FluentEDI](/hermes/mcp/servers/external/fluentedi-mcp/) for e-commerce X12 850/856/810 documents. Strong Tower adds the freight-document X12 set (204, 990, 214, 210, 997, 322) with a validator and generator, the first LTL density calculator tied to NMFC Docket 2025-1, the first live EIA diesel and fuel-surcharge tool, truck VIN and recall decode, and a wider four-dataset carrier lookup with a scored fraud audit. One server covers the pre-booking carrier check, the EDI payload and the LTL class question in the same conversation.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18 at `https://strongtoweronline.com/mcp`; `serverInfo` `com.strongtoweronline/freight-mcp` 1.0.0, protocol 2025-06-18, **10** tools, all read-only.
- Eight tools driven with `tools/call` **HTTP 200**: lookup, fraud audit, VIN decode, diesel FSC, state census, LTL density, freight math, EDI sample validation.
- Official MCP Registry `io.github.stjmelliott/strong-tower-freight-ai-mcp` 1.0.0 `isLatest`, published 2026-12-19T03:18:10Z.
- Repository `github.com/stjmelliott/strong-tower-freight-ai-mcp`, MIT, 0 stars, created 2026-12-19T03:17:22Z.
- No account was created and no key was used; every call was keyless.

## Frequently asked

### Does it need an API key?

No. All ten tools answered keyless over Streamable HTTP at `https://strongtoweronline.com/mcp`.

### What data does the carrier lookup actually read?

Four FMCSA open-data sets in parallel: the Company Census, licensing and insurance authority and insurance records, SMS inspections, and the 24-month crash file. Each response prints the source URLs and the retrieval time.

### What is the fraud audit score?

A 0 to 100 risk score from twelve deterministic checks, with a tier (`LOW_RISK_PROCEED` at 3 of 100 for the carrier tested) and a recommendation; the response lists each check with points and detail.

### Which EDI transaction sets are covered?

Validation covers 204, 990, 214, 210, 997 and 322; generation covers 204, 990, 214 and 210, with a segment-by-segment diff mode for two payloads.

### Is the LTL class the old 18-tier table or the new NMFC docket?

Both are returned: the standard 18-tier class and the 13-tier class under NMFC Docket 2025-1, plus the subprovision and the re-class if a 2-inch laser dimensioner overhang applies.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december18-2026-evening)
- [Carrier Ledger MCP](/hermes/mcp/servers/external/carrier-ledger-mcp/)
- [PackOpt MCP](/hermes/mcp/servers/external/packopt-mcp/)
- [Air Waybill Tracker MCP](/hermes/mcp/servers/external/airwaybill-tracker-mcp/)
- [FluentEDI MCP](/hermes/mcp/servers/external/fluentedi-mcp/)
- [PlainFreight MCP](/hermes/mcp/servers/external/plainfreight-mcp/)
