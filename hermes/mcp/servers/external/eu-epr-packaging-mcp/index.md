---
title: "EU EPR Packaging MCP - PPWR Codes and LUCID Weights"
description: "Local zero-dependency MCP server for EU packaging rules: 97/129/EC material codes, EPR thresholds across the EU-27, and Germany's LUCID weight totals."
category: "Compliance"
stars: "0 (ww1049282751/eu-epr-packaging-mcp at read 2026-12-30; MIT)"
added: 2026-12-29
source: "chatmcp/mcpso issue #11030 filed 2026-12-30T03:42:33Z; npx github:ww1049282751/eu-epr-packaging-mcp driven over stdio 2026-12-30 04:2xZ (initialize, tools/list, lookup_eu_packaging_material_code by code and by query, check_eu_epr_thresholds for all 27 states at 5,000 kg foreign distance seller, calculate_lucid_packaging_weights on 12,000 mailer boxes and 800 jars, two invalid-argument refusals); repository README at raw.githubusercontent.com read the same hour (MIT, created 2026-12-30T03:34Z); companion page tareledger.crisplo.com/free-eu-packaging-check answered 200"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, compliance, eu, ppwr, epr, packaging, lucid, zsvr, ecommerce, local, stdio]
last_updated: "2026-12-29"
---

# EU EPR Packaging MCP

**Three local tools for the packaging rules an EU distance seller meets: EU Decision 97/129/EC material codes, the packaging EPR registration threshold of each EU member state, and Germany's ZSVR LUCID weight totals per SKU. Zero runtime dependencies, zero outbound network calls, no key.**

```
Server type:   Local (stdio, Node.js 20+, npx github:ww1049282751/eu-epr-packaging-mcp)
Auth:          none (0 runtime dependencies, 0 outbound network calls)
serverInfo:    crisplo-eu-epr-packaging-mcp 1.0.0, protocol 2025-06-18
Tools:         3 (all read-only)
Registry:      none found; repository created 2026-12-30T03:34Z (0 stars at read, MIT)
Web companion: tareledger.crisplo.com/free-eu-packaging-check
Vendor:        Crisplo
```

## The handshake, measured

`npx -y github:ww1049282751/eu-epr-packaging-mcp` answered `initialize` **200** on protocol **2025-06-18** as **crisplo-eu-epr-packaging-mcp** **1.0.0**, title "Crisplo EU PPWR & EPR Packaging Compliance MCP", and `tools/list` returned **3** tools.

| Tool | Input | What it returns |
|---|---|---|
| `lookup_eu_packaging_material_code` | `code`, `query` or `category` | EU Decision 97/129/EC material codes (01 PET to 72 GL plus C/PAP composites) with the Italy CONAI sorting hint, the German LUCID fraction and a PPWR note |
| `check_eu_epr_thresholds` | `countries` (ISO-2 list or `["ALL"]`), `annualPackagingKg`, `annualTurnoverEur`, `isForeignDistanceSeller` | Per country: registry name, threshold, whether registration is likely required, whether an Authorized Representative is likely required, risk level and the note behind it |
| `calculate_lucid_packaging_weights` | `items`: SKU, `unitsSold`, a built-in preset or components | Weight totals in grams, kg and tonnes over the 8 LUCID fractions; a Declaration of Completeness check against 80 t glass / 50 t PPK / 30 t LVP; a LUCID-ready summary CSV |

## Driven, measured

- `lookup_eu_packaging_material_code {"code": "20"}` returned **20 PAP**, "Corrugated Fibreboard (Cardboard)", LUCID category `paper_cardboard`, CONAI hint "PAP 20 - Raccolta carta", and a PPWR note to keep empty space at or under 50% under PPWR Art. 24.
- `lookup_eu_packaging_material_code {"query": "poly mailer"}` returned **04 LDPE** with examples Poly mailers, Garment polybags, Bubble wrap, Stretch film, and the PPWR note that a mono-material PE film is preferred over laminated mailers.
- `check_eu_epr_thresholds {"countries": ["ALL"], "annualPackagingKg": 5000, "isForeignDistanceSeller": true}` evaluated **27** countries: **21** at a zero threshold, **10** with a mandatory Authorized Representative (FR, AT, ES, PT, DK, SK, GR, HR, SI, LU), **25** flagged registration likely required, **0** unsupported. Two not flagged: Netherlands (Verpact, 50,000 kg threshold) and Ireland (Repak, 10,000 kg plus EUR 1m turnover).
  - Germany: ZSVR LUCID, 0 kg threshold, registration required, representative optional.
  - France: ADEME SYDEREP / CITEO / Leko, 0 kg, UIN mandatory from the first unit, Triman labelling required.
  - Austria: EDM / ARA / Interzero, 0 kg, mandatory representative (Bevollmächtigter). Italy: CONAI, 0 kg, 97/129/EC codes mandatory on all packaging. Spain: MITECO / Ecoembes, 0 kg under Royal Decree 1055/2022, mandated representative.
- `calculate_lucid_packaging_weights` with 12,000 small mailer boxes and 800 glass jars returned **1,431.2 kg** total (1,431,200 g): Declaration of Completeness groups glass **132 kg**, PPK **1,288 kg**, LVP **11.2 kg**, check `triggered: false` against thresholds glass **80,000** kg, PPK **50,000**, LVP **30,000**.
- **Unknown arguments are refused.** `check_eu_epr_thresholds {"country": "DE"}` and `calculate_lucid_packaging_weights {"fractions": ...}` both returned `isError: true` with `errorCode: INVALID_INPUT` naming the rejected argument - fail closed rather than defaulting.

## Defects measured

- **France contradicts itself.** In one evaluation, `authorizedRepresentativeLikelyRequired` is **true** while `authorizedRepresentativeNote` reads "Not mandatory for packaging (direct registration with CITEO/Léko possible)". Poland reads `authorizedRepresentativeLikelyRequired: false` with a note saying foreign distance sellers typically need a representative. Read the note, not the boolean.
- **A snapshot inside the package.** Thresholds and notes ship with version 1.0.0 and the response prints no as-of date; re-check national schemes before relying on a value.
- **No registry record found**, and the repository was created 2026-12-30T03:34Z, the same day as this filing.

## Install

```json
{
  "mcpServers": {
    "eu-epr-packaging-mcp": {
      "command": "npx",
      "args": ["-y", "github:ww1049282751/eu-epr-packaging-mcp"]
    }
  }
}
```

Node.js 20 or newer; the package declares zero runtime dependencies. Every tool response carries `executionMode: local_zero_cost_deterministic` and `externalNetworkCalls: 0` in its metadata.

## Why This Matters for Operators

A seller shipping into the EU meets the same three questions country by country: which material code has to be printed on this box, do I need to register in this state, and how many tonnes did I place on the market last year. The server answers each with a local deterministic calculation, and its own disclaimer is explicit that it files nothing: it is a planning aid, not a representative and not a legal opinion.

The useful design choice is the German LUCID calculator: feed SKUs and unit volumes with packaging presets, and it returns the 8-fraction weight table a producer has to report, checking the Declaration of Completeness thresholds at the same time.

## Business Relevance

- **E-commerce sellers shipping from outside the EU** get a per-country registration and representative read before a marketplace asks for a UIN or a LUCID number.
- **Packaging and operations managers** get the 97/129/EC code and the CONAI sorting hint for a material in one call.
- **Sustainability and compliance leads** can total annual packaging weights by the LUCID fractions instead of a spreadsheet.
- **Agencies running several client stores** can check threshold exposure per country without an account.

## Integration with CorpusIQ

CorpusIQ answers questions from a business's own systems - orders, revenue, ads. The packaging rules here are the external constraint beside that data: how much packaging a store shipped, from its order records, against each country's threshold. Both sides state their scope plainly: CorpusIQ retrieves from external sources without storing data, and this server runs locally with zero outbound network calls.

## Limitations

- **Three tools only**, all read-only.
- **Informational, not filing**: the server declares it does not act as an Authorized Representative, does not submit declarations to ZSVR LUCID, CITEO, CONAI or any registry, and is not legal advice.
- **Values are embedded in version 1.0.0** with no snapshot date in the response; member-state rules and PPWR delegated acts change.
- **No public registry record found**, 0 stars at read, created the same day.
- **Boolean and note disagree on France and Poland**; read the note.
- **Germany-centric weight tool**: the LUCID calculator covers the German scheme only.

## FAQ

### Does this server file my EPR registration?
No. The metadata disclaimer in every response states that it does not act as an Authorized Representative and does not submit declarations to ZSVR LUCID, CITEO/ADEME, CONAI or any registry. It returns thresholds and weights for planning.

### Which countries are covered?
All 27 EU member states in `check_eu_epr_thresholds` with `["ALL"]`: the response reported 27 evaluated and 0 unsupported, 21 at a zero threshold, 2 above a threshold (Netherlands, Ireland) and 25 flagged registration likely required at 5,000 kg.

### What does the Germany LUCID calculator return?
Total packaging weight in grams, kilograms and tonnes over the 8 LUCID fractions, a Declaration of Completeness check against 80 t glass / 50 t PPK / 30 t LVP, and a LUCID-ready summary CSV. The driven example returned 1,431.2 kg from 12,000 mailer boxes and 800 jars.

### Is any of my SKU data sent over the network?
No. The package declares zero runtime dependencies and zero outbound network calls, and every tool response carries `externalNetworkCalls: 0` in its metadata.

### What does a 97/129/EC material code lookup do?
It maps a code, abbreviation or keyword to the official material code description and material family, and adds an Italy CONAI sorting hint, the LUCID fraction and a PPWR note.

## Related guides

- [PackOpt MCP - 3D Cartonization and Carrier DIM Quotes](/hermes/mcp/servers/external/packopt-mcp)
- [DutyKit MCP - The Compliance Gate Before an Agent Acts](/hermes/mcp/servers/external/dutykit-mcp)
- [Tariff Monitor MCP - Stacked US Import Duty by HTS Code](/hermes/mcp/servers/external/tariff-monitor-mcp)
- [Label Clerk MCP - FDA Food Ingredient Inventories](/hermes/mcp/servers/external/label-clerk-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
