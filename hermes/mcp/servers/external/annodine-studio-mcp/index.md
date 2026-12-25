---
title: "Annodine Studio MCP - Paris Studio Quotes, Gear and Optics"
description: "Keyless production studio server: integer-cent Paris studio quotes, a 66-item gear catalogue, optical footprint, power load and bilingual call sheets."
category: "Creative Production"
stars: "n/a (hosted remote Streamable HTTP; keyless, read-only, no account)"
added: 2026-12-24
source: "chatmcp/mcpso issue #10650 (2026-12-25T00:31:13Z); POST initialize, tools/list and four tools/call requests on https://www.annodinestudio.fr/mcp read 2026-12-25 between 04:04Z and 04:06Z; manifest https://www.annodinestudio.fr/.well-known/mcp/server.json 200 at 3,770 bytes; website https://www.annodinestudio.fr/en/ and docs /en/tools/ 200 the same hour; official registry searched for annodine, zero records"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, photography, studio, production, quote, optics, lighting, keyless]
last_updated: "2026-12-24"
---

# Annodine Studio MCP

**A photo and film studio runs on numbers a producer recalculates by hand: the daily rate, overtime, gear rental, whether an 85mm fits the depth of the room, whether the strobes fit a 16A circuit. Annodine Studio in Paris exposes those as eight deterministic tools, keyless, from its live rate card and a 66-item equipment inventory.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.annodinestudio.fr/mcp
serverInfo:    annodine-studio-mcp 1.0.0, protocol 2025-06-18 (measured)
Auth:          None (read-only, no API key, no account)
Tools:         8
Manifest:      https://www.annodinestudio.fr/.well-known/mcp/server.json (protocol_version declared 2025-03-26)
Docs:          https://www.annodinestudio.fr/en/tools/
Operator:      SAS ANNODINE STUDIO, SIREN 952 404 028, 6 Rue Eugene Berthoud, 93400 Saint-Ouen-sur-Seine, France
Listed via:    chatmcp/mcpso issue #10650 (2026-12-25T00:31:13Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **annodine-studio-mcp** **1.0.0**, `title: "Annodine Studio Paris - Production, Pricing, Optics & Gear MCP"`, `websiteUrl: https://www.annodinestudio.fr`. A keyless `POST tools/list` answered **200** with **8** tools.

The `instructions` string is the brief: a read-only server for a Paris / Saint-Ouen studio of 430 m2 that estimates studio and equipment quotes in integer cents, searches 66 live gear items (29 free with the studio, 37 paid), calculates optical shooting distances and 16A/32A power load, and generates bilingual FR/EN production documents.

## The eight tools

| Tool | What it returns |
|---|---|
| `estimate_paris_studio_quote` | An integer-cent quote in EUR for a space, duration, weekend, overtime, equipment, lighting assistant, catering and retouching, with VAT and formatted strings |
| `search_annodine_equipment` | Search the 66-item live equipment inventory by text or category, with the daily rental price and whether the item is free with the studio |
| `calculate_studio_footprint` | Camera-to-subject distance, field of view and the studio depth, width and ceiling a shot needs, from sensor, focal length and subject framing |
| `compare_studio_lighting_and_power` | Compares flagship strobes and LEDs on specs and daily rate and checks the load against a 16A/32A circuit |
| `get_studio_technical_rider` | The studio's bilingual technical rider: spaces, rates, transit, hours, accessibility |
| `calculate_lighting_photometrics_and_sun` | Continuous or flash photometry, aperture and contrast, and the Paris solar path through a window |
| `generate_production_document` | Call sheet, dual or shot list in JSON, Markdown and print HTML, bilingual FR/EN (requires `type`) |
| `render_studio_lighting_diagram` | A scaled overhead SVG floorplan from camera, subject, backdrop and light coordinates in metres |

`get_studio_technical_rider` and the quote are driven below; the two photometry tools and the SVG diagram were not called on this pass.

## What a call returns

Four tools were driven keyless on 2026-12-25, each **HTTP 200**:

- **Quote.** `estimate_paris_studio_quote` with no arguments priced **Studio 1** (90 m2, 3.6 m ceiling, 15 pax) for a one-day weekday `full_day` at **EUR 800.00 HT**, **EUR 160.00** VAT at 20% and **EUR 960.00 TTC** on a 10-hour base day, with an overtime unit of **EUR 100.00** an hour. The payload carries `quote_version: "1.1.0"`, a full `breakdown_cents_ht`, formatted EUR strings, retouching tiers at **EUR 17.50** per photo for 1-100 and **EUR 15.00** for 101-200, and the studio's legal entity, SIREN and VAT number.
- **Gear search.** `search_annodine_equipment` with `query: "profoto"`, `limit: 3` reported **66** items in the catalogue and **9** matches (6 paid, 3 free), led by the **Profoto Pro-D3** at **EUR 50** a day and the Profoto Beauty Dish White and Beauty Softbox RFI 4x6 at **EUR 0**, included with the studio.
- **Technical rider.** `get_studio_technical_rider` with `lang: "en"` returned the bilingual rider: 430 m2 total complex, district "Porte de Clignancourt - 10 min from Paris 18th", transit M4, M13 and M14, opening hours **Mon-Fri 09:00-19:00** with weekends on request at **+25%**, ground-floor plain-pied, PMR accessible, natural daylight.
- **Optical footprint.** `calculate_studio_footprint` with defaults (full-frame sensor, 85 mm, portrait, full-body subject, 2.5 m to backdrop) returned field of view **16.07 x 23.91 degrees** (28.56 diagonal), camera-to-subject **6.52 m**, camera-to-backdrop **9.02 m**, required studio depth **11.02 m**, width **4.84 m** and ceiling **2.95 m**.
- **Enum validation.** `generate_production_document` with `type: "bogus"` came back as a JSON-RPC `-32602` error naming the five allowed values (`call_sheet`, `dual_stage_call_sheet`, `model_release`, `location_checklist`, `technical_rider`); a valid `call_sheet` returned a French call sheet dated 2026-12-25, call 09:00, wrap 19:00, Studio 1. The other schemas declare no `required` fields, so omitted inputs take the documented defaults (the quote defaulted to French and a weekday full day).

## Why this earns its place

The catalog has no production-studio guide, and this is a working example of a **small business exposing its own rate card as deterministic tools** rather than wrapping an LLM:

- **Priceable, not estimated by prose.** The quote comes back in integer cents with a breakdown, VAT and a currency conversion block, so a producer can put the number straight into a client email.
- **The studio's own numbers, live.** The 66-item gear inventory and the rider are read from the studio's catalogue; a rate change appears in the tool without a release.
- **Engineering tools beside the commercial ones.** The optical footprint and the 16A/32A power check are the questions a producer asks before the shoot, not after.
- **Bilingual by design.** Quotes and production documents emit FR and EN.

For an operator the first questions are concrete: "what would a one-day weekday shoot cost at Annodine", "do you have a Profoto Pro-D3 and what does it rent for", "will an 85mm full-body shot fit the 90 m2 studio", "give me the technical rider in English".

## Recorded defects and caveats

- **Protocol version differs between manifest and handshake.** The `server.json` manifest declares `protocol_version: 2025-03-26`; the measured `initialize` answered **2025-06-18**. A client that reads the manifest and negotiates strictly may pass a different version than the one the server serves.
- **The claimed registry id is not in the official registry.** The filing names `io.github.DONJELESEIN/annodine-studio-tools`; a search of registry.modelcontextprotocol.io for `annodine` and for the exact id returned **zero** records. The id is recorded as the vendor's claim, not a registry fact.
- **Pricing is the studio's list only.** One space (Studio 1) priced here at EUR 800 HT a day; the other spaces, packs and discounts in the schema were not exercised, and the vendor's site is the authority.
- **Defaults are silent on empty arguments.** `estimate_paris_studio_quote` with no arguments returns a French-language, weekday, full-day quote for Studio 1 with no "example" marking; a client must read `parameters` to know what was assumed.
- **Two tools not driven.** `calculate_lighting_photometrics_and_sun` and `render_studio_lighting_diagram` were listed but not called, so their behaviour is the description only.
- **The CC0 dataset and Zenodo DOI are the filing's claim.** Not resolved on this pass.

## FAQ

### Do I need an API key?

No. `initialize`, `tools/list` and the four driven `tools/call` requests all answered keyless, and the vendor states the server is read-only with no sign-in.

### What does a studio day cost at Annodine?

The quote tool returned, on defaults, EUR 800 HT for Studio 1 on a weekday full day (10 hours), plus 20% VAT, EUR 960 TTC, with overtime at EUR 100 an hour. Equipment is extra unless marked free with the studio.

### Is equipment priced per day?

Yes: items carry a daily rental price in EUR HT, for example the Profoto Pro-D3 at EUR 50 a day, with 29 of the 66 items free with the studio.

### Can it create a production document?

Yes. `generate_production_document` takes a `type` (call sheet, dual or shot list) and returns JSON, Markdown and print HTML in French or English.

### Where are the studio's details?

`get_studio_technical_rider` returns them: SAS ANNODINE STUDIO, SIREN 952 404 028, 6 Rue Eugene Berthoud, 93400 Saint-Ouen-sur-Seine, 430 m2 over the complex, M4 / M13 / M14, Mon-Fri 09:00-19:00.

## Related guides

- [Eos Programmer MCP - Stage Lighting Console Control](/hermes/mcp/servers/external/eos-programmer-mcp/)
- [PhotoProof MCP - Photo Verification and Provenance](/hermes/mcp/servers/external/photoproof-mcp/)
- [Content Studio MCP](/hermes/mcp/servers/external/contentstudio-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
