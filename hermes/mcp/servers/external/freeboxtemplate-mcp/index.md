---
title: "FreeBoxTemplate MCP - Box Dielines and Flat Blank Sizes"
description: "Keyless MCP over 1,518 FEFCO and ECMA box templates: search by code or size, read board limits, and compute flat blank sizes."
category: "Manufacturing / Packaging"
stars: "0 (Freud-Lab/freeboxtemplate-plugin at read 2026-12-30; MIT)"
added: 2026-12-30
source: "mcpservers.org sitemap servers/20 arrival stamped 2026-12-30T15:59:43Z, detail page read 2026-12-30 17:00Z; POST https://freeboxtemplate.com/mcp initialized and driven keylessly the same hour (tools/list and tools/call requests across shipping-box, mailer-box, code, category and fits searches plus out-of-range arguments); freeboxtemplate.com/tools/mcp read the same hour; official registry search for freeboxtemplate read the same hour (com.freeboxtemplate/box-templates 1.0.0 active published 2026-12-29T11:31:49Z); GitHub Freud-Lab/freeboxtemplate-plugin read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, packaging, boxes, fefco, ecma, dieline, ecommerce, shipping, keyless, remote]
last_updated: "2026-12-30"
---

# FreeBoxTemplate MCP

**A box is a flat sheet folded on a fixed pattern, and the sheet size follows from the box size, the board thickness and the template's own convention. FreeBoxTemplate exposes 1,518 FEFCO and ECMA box templates through three keyless tools: search the catalogue, read a template's size and board limits, and compute the exact flat blank size, cut and crease totals and a printer paper fit for a given length, width, height and board thickness. It returns numbers and a pre-filled editor link, never a raw file.**

```
Server type:   Remote, Streamable HTTP (stateless, no Mcp-Session-Id)
Endpoint:      https://freeboxtemplate.com/mcp
Auth:          none
serverInfo:    freeboxtemplate 1.0.0, protocol 2025-06-18
Tools:         3 (search_box_templates, get_box_template, get_box_dieline)
Registry:      com.freeboxtemplate/box-templates 1.0.0 (active, published 2026-12-29T11:31:49Z)
Repo:          github.com/Freud-Lab/freeboxtemplate-plugin (MIT, 0 stars at read, created 2026-12-30T13:05Z)
Vendor:        FreeBoxTemplate (freeboxtemplate.com)
```

## The handshake, measured

`POST https://freeboxtemplate.com/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly, with no session id and no `WWW-Authenticate` header, as **freeboxtemplate** version **1.0.0** on protocol **2025-06-18**. `tools/list` returned **3** tools with full JSON schemas.

The initialize instructions state the boundary in the vendor's own words: "MCP returns numbers and editorUrl only (no SVG/PDF/DXF). Never alter requested dimensions without user confirmation."

## Three tools

| Tool | What it answers | Required arguments |
|---|---|---|
| `search_box_templates` | Template search by word prefixes, FEFCO/ECMA code, category, or box size that fits; returns up to 10 items with slug, code, categories, board options, default size and editor link | none |
| `get_box_template` | One template's board thicknesses, per-thickness min and max dimensions, defaults, export formats and editor link | `slug` |
| `get_box_dieline` | Validates L x W x H against the template's convention, checks board thickness, and returns sheet sizes, outside dimensions, cut and crease lengths, bounding area and optional paper fit | `slug`, `l`, `w`, `h`, `unit` |

## Driven calls, measured

**Search.** An empty call returned **1,518** templates in total, top result `shipping-box`. `code: "0201"` returned exactly one template, `shipping-box` (FEFCO 0201, categories `cardboard-box` and `fefco-box`, thickness options 1.5 and 3 mm, range 0.5 to 15 mm, default 305 x 254 x 203 mm, formats pdf, svg and dxf). `category: "fefco-box"` returned **234**; `query: "mail"` returned **105** with `mailer-box` first; `query: "mailer"` returned **98**; `query: "tuck"` returned **323**; `query: "pdf"` returned **0**, so the query matches template text and not formats. An unknown category returned `total: 0` beside the vendor's own category list, which is how the allowed values are discoverable.

**Template.** `get_box_template` on `shipping-box` returned two boards: 1.5 mm and 3 mm, each with min 20 x 20 x 15 mm and max 2,500 x 2,500 x 2,500 mm; `download` requires sign-in, a limit of 10 a day, free. On `mailer-box` (FEFCO 0427) it returned boards 1, 1.5 and 3 mm, min 25 x 40 x 21 mm, max 1,500 x 1,500 x 1,100 mm, thickness range 0.5 to 5 mm. An unknown slug answered `isError: true` with three suggested slugs and a pointer to `search_box_templates`.

**Dieline.** The vendor page's own worked example reproduced to the decimal: `mailer-box` at 200 x 150 x 75 mm and 1.5 mm board gave a flat sheet of **530 x 528.75 mm**, outside **215 x 154.5 x 78 mm**, manufacturing **212 x 150 x 75 mm**, cut length **2,938.9 mm**, crease length **2,403.5 mm**, bounding area **0.2802 m²**, and a `paperFit` of false for A3 in both orientations, exactly as the page states. `shipping-box` at 300 x 200 x 150 mm and 3 mm gave **1,020 x 356 mm**, outside 306 x 206 x 162 mm, cut 3,997.2 mm, crease 2,546 mm, area 0.3631 m². Every response also carries an `editorUrl` with `utm_source=mcp` parameters.

**Fits search.** `search_box_templates` with `fits: {l: 300, w: 200, h: 150, unit: "mm"}` returned `truncated: true, screened: 500` with the note "Catalog axis screening only; confirm relational constraints with get_box_dieline." The `fits` object requires its own `unit` key; omitting it is refused with the enum named.

**Refusals that name the missing field.** `get_box_dieline` without `unit` answered `isError: true` with "unit: Invalid option: expected one of mm|in". `paper` must be a lowercase array from `a4`, `letter`, `a3`, `tabloid`; the string `"A4"` was refused twice, once for type and once for case.

## What the tools state, and what they do not enforce

The board limits reported by `get_box_template` are descriptor fields, not gates on `get_box_dieline`. On `shipping-box`, whose template reports a maximum thickness of 15 mm and a maximum length of 2,500 mm, `get_box_dieline` returned `valid: true` for a **20 mm** board, for a **0.1 mm** board and for a **3,000 mm** length, each time with a computed sheet size. That is the single defect this pass measured: a caller that trusts `valid: true` as confirmation that the board and size are in range will not be told otherwise.

The `valid` flag does catch the arguments the schema itself rejects: a missing unit, a non-numeric dimension, an unknown slug, and a lowercase-only paper code.

## Free limits, per the vendor page

The vendor's MCP page states **20 calls a minute** and **100 sizing calls a day per IP**, and a `paper` check for A4, A3, Letter and Tabloid with 90-degree rotation excluded from PDF margins. Sign-in is not needed to search or size; downloading a 1:1 PDF, SVG or DXF needs a free account, limited to **10 downloads a day and 50 a month**. The vendor page also claims MCP protocol versions 2026-07-28 and 2025-11-25; the live handshake answered **2025-06-18** when asked for it.

## Why This Matters for Operators

Most shipping tools answer which carrier price is cheapest for a box you already own. This one answers the question one step earlier: what box, and how much board does it take from. A store choosing packaging for a new product can size the mailer, read the flat blank size and check whether it prints on the paper already on hand, before a printing or converting order is placed.

- **E-commerce packaging selection:** search by FEFCO or ECMA code or by a box size, and see the board thickness options a template supports.
- **Material and print planning:** flat sheet dimensions, cut and crease length and bounding area per size, plus an A4/A3/Letter/Tabloid fit check.
- **Quoting and feasibility:** check a dimension against a template's published range before committing to a supplier, and read the same limits the converter will apply.
- **Agent-assisted design handoff:** the response carries a pre-filled editor link, so the assistant can compute the numbers and a person can open the 3D preview and download.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. FreeBoxTemplate answers a packaging question that sits beside an order question: an operator asking which box to buy for a product line gets the order volumes from CorpusIQ and the box geometry from this server. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles. FreeBoxTemplate is a stateless endpoint that computes from its own catalogue.

## Limitations

- **Numbers and links only.** No SVG, PDF or DXF is returned over MCP; the file is a download from the editor after sign-in (10 a day, 50 a month, free).
- **Board limits are advisory in the dieline call.** Out-of-range thickness and length values came back `valid: true` in this pass.
- **Paper codes are case-sensitive** and must be an array; `"A4"` is refused, `"a4"` is accepted.
- **Per-IP rate limits.** 20 calls a minute and 100 sizing calls a day, per the vendor page; shared egress IPs will share that allowance.
- **Young project.** The companion plugin repository was created 2026-12-30 and carried 0 stars at read; the registry record is under the vendor's own namespace (`com.freeboxtemplate/box-templates`).
- **Sizing is template convention, not an engineering standard.** The response is the vendor's measurement convention for that template; the `manufacturingMm` and `outsideMm` fields are reported separately for a reason.

## FAQ

### Does FreeBoxTemplate MCP need an API key?

No. `initialize`, `tools/list` and every driven `tools/call` answered keylessly over Streamable HTTP. Only file downloads from the editor require a free sign-in.

### How many box templates are in the catalogue?

An empty `search_box_templates` call returned **1,518** templates. `category: "fefco-box"` returned 234 and `query: "mailer"` returned 98.

### Can it tell me if a box fits a size I give it?

Yes, through `fits` on the search (an axis screen over any 500 candidates) and through `get_box_dieline`, which validates length, width and height against the template's measurement convention and reports the flat blank sizes. The search itself warns that its screening is only an axis check.

### What does the flat blank measurement include?

Sheet width and height in mm, outside dimensions, manufacturing dimensions where the template reports them, cut and crease lengths, bounding area in square metres, and optional paper fit for a4, letter, a3 and tabloid with 90-degree rotation.

### Is there a local or self-hosted FreeBoxTemplate server?

No local package was found. The registry record publishes one remote, `https://freeboxtemplate.com/mcp`; the GitHub repository is plugin manifests for this hosted server.

### What are the free limits?

Per the vendor page, 20 calls a minute and 100 sizing calls a day per IP, and 10 free downloads a day and 50 a month with a free account.

## Related guides

- [PackOpt MCP - 3D Cartonization and Carrier DIM Quotes](/hermes/mcp/servers/external/packopt-mcp/)
- [EU EPR Packaging MCP - PPWR Codes and LUCID Weights](/hermes/mcp/servers/external/eu-epr-packaging-mcp/)
- [Packy Tracking MCP - Parcel Tracking and Courier Webhooks](/hermes/mcp/servers/external/packy-tracking-mcp/)
- [Ship24 Tracking MCP - Package Tracking](/hermes/mcp/servers/external/ship24-tracking/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
