---
title: "SpecBridge Industrial MCP - NSN, CAGE and BOM Lookup"
description: "Keyless MCP for the U.S. defense supply chain: OEM part to NSN cross-reference, CAGE dossiers, open SAM.gov solicitations and BOM risk."
category: "Procurement"
stars: "0★ no public repository named; closed hosted service (registry com.nsnbridge/specbridge-industrial-mcp)"
added: 2026-12-25
source: "chatmcp/mcpso issue #10741 (2026-12-26T02:06Z); https://nsnbridge.com/mcp probed keylessly over JSON-RPC 2.0 on 2026-12-26 from 04:02Z to 04:12Z (initialize, tools/list, six tools/call requests); the server card https://nsnbridge.com/.well-known/mcp/server-card.json read the same hour; the official registry search nsnbridge returned com.nsnbridge/specbridge-industrial-mcp 1.2.4, status active, published 2026-12-26T00:03:04Z; the filing's /developers and /openapi links"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, procurement, defense, nsn, cage, bom, sam.gov, keyless, registry]
last_updated: "2026-12-25"
---

# SpecBridge Industrial MCP

**A commercial part number and a 13-digit National Stock Number are two names for the same fastener, and only one of them appears on a federal solicitation. SpecBridge Industrial MCP translates between them, returns the CAGE manufacturer behind a part and prices a bill of materials against DLA catalogue estimates and open SAM.gov solicitations.**

```text
Server type:   Remote Streamable HTTP (JSON-RPC 2.0)
Endpoint:      https://nsnbridge.com/mcp
serverInfo:    specbridge-industrial-mcp 1.2.9
Protocol:      2024-11-05 (answered to a 2025-06-18 initialize)
Auth:          optional X-API-Key header; six of seven tools answered keylessly
Tools:         7
Registry:      com.nsnbridge/specbridge-industrial-mcp (record 1.2.4, status active)
Server card:   https://nsnbridge.com/.well-known/mcp/server-card.json
Docs:          https://nsnbridge.com/developers
Listed via:    chatmcp/mcpso issue #10741 (2026-12-26T02:06Z)
```

## The probe, measured

`initialize` answered **200** with no key on protocol **2024-11-05**, as **specbridge-industrial-mcp** **1.2.9**, and `tools/list` returned **7** tools: `lookup_nsn_or_oem_part`, `lookup_cage_manufacturer`, `match_sku_catalog_to_rfqs`, `analyze_bom_procurement_risk`, `list_open_federal_solicitations`, `verify_carrier_dot` and `submit_surplus_rfq`. **Six** of them were called. The same server card names version **1.2.9** and calls the product "SpecBridge Federal NSN-to-OEM and Defense RFQ Server"; the official registry carries the earlier record **1.2.4**, published 2026-12-26T00:03:04Z, whose remote entry describes the `X-API-Key` header as optional with a sandbox allowed without one. Row timestamps read **2026-12-25 17:30:38 UTC** on the item and CAGE records.

## What the tools return

| Tool | Input | Measured answer |
|---|---|---|
| `lookup_nsn_or_oem_part` | `MS21044N4` | NSN **5310-01-503-7973**, `NUT, SELF-LOCKING, HEXAGON NYLON INSERT ALLOY STEEL`, FSC **5310**, CAGE **96906** (Military Standards Promulgation, Columbus OH), unit of issue **HD** at **24.50** with per-piece **0.245**, **3** unique CAGEs, not sole source, DEMIL **A** ("Unrestricted commercial item"), cross-references including `KAYNAR-NTM-4` (CAGE 72962) |
| `lookup_cage_manufacturer` | `99207` | **GE AEROSPACE**, Evendale OH **45215**, status **A**, with its indexed parts: `6038T09P04` to NSN **2840-01-200-9760** `DISK,COMPRESSOR,AIR` at **4,850** EA and **1** active RFQ, `3048T90G01` `ROTOR,TURBINE,AIRCR`, `4045T09P02` `SPACER,SLEEVE` |
| `match_sku_catalog_to_rfqs` | `MS21044N4`, `NAS1149F0332P` | **2 of 2** matched, **0** unmatched, **0** active RFQs; `NAS1149F0332P` to NSN **5310-01-274-4838** `WASHER, FLAT, LIGHT THICKNESS ALLOY STEEL CADMIUM`, CAGE **80205** (National Aerospace Standards), **6.40** per HD, **2** alternate CAGEs |
| `analyze_bom_procurement_risk` | 10 x `MS21044N4` + 25 x `NAS1149F0332P` | **2** lines matched, estimated BOM cost **405.00 USD** (245.00 + 160.00), **0** sole-source lines, **0** controlled-DEMIL lines |
| `list_open_federal_solicitations` | none | open DLA notices with NSN, part, agency, deadline and estimated value, led by **SPRTA1-27-R-0157**, DLA Aviation Oklahoma City, `DISK,COMPRESSOR,AIR`, NSN **2840-01-200-9760**, posted 2026-12-23, response due **2027-01-29T15:00-06:00**, estimated **4,850 USD**, part `6038T09P04` (GE Aerospace), match confidence **0.85**, with a generated `ai_spec_digest` |
| `verify_carrier_dot` | `264184` | a placeholder, see the defects below |
| `submit_surplus_rfq` | not called | files a quote request into the vendor's sourcing desk (a human sale) |

A missing record is a clean miss: `lookup_cage_manufacturer` on `0XWR1` answered HTTP **200** with `{"error": "CAGE 0XWR1 not found"}`, not a crash or an empty row.

## Why this earns its place

The catalog's federal-contracting coverage is SAM.gov solicitation and award surfaces - [AwardCast](/hermes/mcp/servers/external/awardcast-mcp/), [GovGazette](/hermes/mcp/servers/external/govgazette-mcp/), [GovContract Radar](/hermes/mcp/servers/external/gov-contract-radar-mcp/) - and the fleet carrier lookup is [Strong Tower Freight](/hermes/mcp/servers/external/strong-tower-freight-mcp/). None of them resolves a commercial OEM part number to an NSN, a CAGE code to a manufacturer and its parts, or a bill of materials to a costed risk line. This is the first entry on that triad:

- **OEM part to NSN and back.** `MS21044N4` returns one NSN, its item name, FSC, DEMIL code and every cross-referenced manufacturer with RNCC/RNVC codes.
- **CAGE dossiers.** A CAGE code returns company, city, state, status and the indexed parts with their NSNs, prices and active RFQ counts.
- **Catalogue prices read the unit of issue.** The **24.50** on `MS21044N4` is a **100-piece pack** (`ui_pack_qty` 100), and the response also returns `per_piece_price_est` **0.245**; multiply by the pack, not the piece, or the estimate is off by a factor of 100.
- **A BOM costs and flags.** Two lines of input returned an extended cost per line, a total and sole-source and controlled-DEMIL counts.
- **A solicitation list with an estimated value and a confidence score** per match, plus the agency path and the OEM part behind the NSN.

## Recorded defects and caveats

- **`verify_carrier_dot` is exposed but not live keylessly.** It answered `{"mode": "unconfigured_webkey_preview", ...}` and a note to set `FMCSA_WEB_KEY`; the HTTP status was **200**. A tool that appears in `tools/list` and returns a setup instruction instead of carrier data is a preview, not a feature. The carrier shelf is already carried by [Strong Tower Freight](/hermes/mcp/servers/external/strong-tower-freight-mcp/), which returned real FMCSA data for USDOT 264184.
- **`submit_surplus_rfq` was not driven.** It files a quote request into the vendor's sourcing intake; that is a human sale, not a measurement.
- **Version drift.** The registry record is **1.2.4**; `serverInfo` and the server card say **1.2.9**. The registry entry was published 2026-12-26T00:03:04Z, minutes before this pass.
- **Counts are the vendor's.** The filing claims **103,172** commercial OEM and MIL-SPEC part numbers, **33,475** NSNs and **230** CAGE dossiers. Not independently counted here.
- **Protocol floor.** The server answers **2024-11-05**; a client that offers 2025-06-18 negotiates down to that version.
- **Pricing is declared, not measured.** The filing advertises a 14-day free trial API key with no credit card; the registry remote entry says the sandbox is allowed without a key, which is what this pass measured.

## FAQ

### Do I need an API key to query SpecBridge?

No for the six tools driven here. Keyless `initialize`, `tools/list` and `tools/call` all answered **200** on `https://nsnbridge.com/mcp`, and the registry entry calls the `X-API-Key` header optional with a sandbox allowed without one. The filing points at a 14-day free trial key for a fuller allowance.

### What does an NSN lookup return?

A search hit list and the top NSN's dossier: item name, FSC, NIIN, INC, the supply office, unit of issue and pack quantity, the DLA unit price estimate and a per-piece estimate, DEMIL code and label, unique CAGE count, sole-source flag, and the cross-referenced manufacturers with RNCC and RNVC labels. Measured on `MS21044N4`: NSN 5310-01-503-7973 at 24.50 per 100-piece HD pack.

### How does the BOM risk tool price a bill of materials?

Per line it returns the matched OEM part and NSN, the manufacturer, the unit-of-issue price estimate and an extended cost, then totals the estimate and counts sole-source and controlled-DEMIL lines and open RFQs. Ten `MS21044N4` plus twenty-five `NAS1149F0332P` priced at **405.00 USD** with zero sole-source and zero controlled-DEMIL lines.

### Is the USDOT carrier verification live?

Not on the keyless endpoint measured. `verify_carrier_dot` with `264184` returned `mode: unconfigured_webkey_preview` and a note naming the `FMCSA_WEB_KEY` variable, so the carrier lookup needs a deployment key. Use [Strong Tower Freight](/hermes/mcp/servers/external/strong-tower-freight-mcp/) where carrier authority is the question.

## See also

- [AwardCast MCP - US Federal Contracting Data](/hermes/mcp/servers/external/awardcast-mcp/)
- [GovGazette MCP - Federal Contract and Award Intelligence](/hermes/mcp/servers/external/govgazette-mcp/)
- [Strong Tower Freight MCP - FMCSA, X12 EDI and LTL Density](/hermes/mcp/servers/external/strong-tower-freight-mcp/)
