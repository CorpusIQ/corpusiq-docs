---
title: "GoPromocionales MCP - Corporate Gifts Quoted in the Chat"
description: "Five keyless tools that search a Chilean promo catalogue, price logo marking and build kits inside a per-person budget."
category: "Commerce & E-Commerce"
stars: "n/a (closed product, no public repository; the registry record is cl.gopromocionales/catalogo 0.1.0 and the endpoint reports gopromocionales 0.1.0)"
added: 2026-11-30
source: "mcp.so feed card gopromocionales stamped 11/30/2026, 02:59 PM UTC and the official registry record cl.gopromocionales/catalogo; keyless initialize, tools/list and all five tools driven on https://mcp.gopromocionales.cl/mcp 2026-11-30; quotes reproduced by hand"
relevance: "★★★"
tags: [procurement, promotional-products, merchandising, quoting, chile, clp, kit-builder, remote-mcp]
last_updated: "2026-11-30"
---

# GoPromocionales MCP

**Corporate gifting is a quoting problem before it is a shopping problem: the unit price only exists once you fix a quantity, a marking technique and a deadline. GoPromocionales publishes that ladder as a tool. Five Spanish-language tools search a Chilean promotional catalogue, price the logo marking, refuse a budget that does not fit, and assemble kits inside a per-person ceiling. The arithmetic checks out by hand, which is why this entry can print the numbers.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://mcp.gopromocionales.cl/mcp
Server:        gopromocionales 0.1.0, protocol 2025-06-18
Auth:          none (read-only, no sign-in)
Tools:         5 - buscar_productos, ver_producto, cotizar,
               armar_kit, condiciones
Currency:      CLP, net of IVA (the vendor emits factura and boleta)
Minimums:      1 unit for most of the catalogue; 10 for apparel
Lead time:     5 to 10 business days from design approval; 72 h express
```

## What the server answered without a key

A keyless `initialize` returned **200** naming `gopromocionales`, version **0.1.0**, protocol **2025-06-18**, in Spanish. A keyless `tools/list` returned **five** tools with full schemas: `gopromo_buscar_productos`, `gopromo_ver_producto`, `gopromo_cotizar`, `gopromo_armar_kit` and `gopromo_condiciones`.

The commercial rules came from `gopromo_condiciones` rather than from a marketing page, with a source URL on every section: prices vary by product, quantity, customisation and print technique; the regular lead time is **5 to 10 business days from design approval** with a **72-hour express** service on selected products for Santiago; dispatch runs to all of Chile with own delivery in Santiago and freight collect to the regions; **quoting starts at 1 unit** for almost the whole catalogue, the exception being the apparel line (poleras, polerones, parkas, chemises, chaquetas, polares, jockeys) which starts at **10 pieces** because of the textile marking process; a design proof is sent before production; and electronic invoices are issued with SII-valid documentation.

## The price ladder, in CLP

`gopromo_ver_producto` for **GO-254695**, *Botella Baladina Frost*, a 780 ml PET bottle with a frosted screw cap, returned the full quantity ladder with no marking:

| From units | Unit net CLP |
|---|---|
| 20 | 1,339 |
| 50 | 1,263 |
| 100 | 1,176 |
| 250 | 1,115 |
| 500 | 1,073 |
| 1,000 | 1,035 |

Above **1,000 units** the price becomes referential: the 1,000-unit rate is used and an executive reviews the quote. The product record also carries the marking techniques with their own identifiers, **Impresión Digital (`t456f29`)** and **Impresión Digital 360° (`t3dc7c0`)**, a `stock_total` of **217,165** units, and a card note that bottles and caps are assembled in the warehouse with **24 extra hours** on orders up to 500 units.

`gopromo_cotizar` prices a line: 100 units of GO-254695 with no marking returned `unitario_neto: 1176` and `subtotal_neto: 117,600`. The multiplication is exact, and the response carries its own `plazo` verdict for an unmarked order: `sin_plazo_publicado`, with the reason *"GO no publica el plazo de productos sin marcaje"* and an express note flagged *"elegibilidad a confirmar con un ejecutivo"*. A quoting tool that tells the model a deadline is not published is worth more than one that guesses.

## Kits, and the refusal that proves the budget check

`gopromo_armar_kit` takes a headcount and a per-person budget. Asked for **30 people at 5,000 CLP each**, it refused with `presupuesto_insuficiente` and, usefully, named the floor: *"Con marcaje, el kit más barato que encontré cuesta 7094 CLP netos por persona."* The refusal also returned the four components it had found, bottle, notebook, pencil and bag, so the answer is a starting point rather than a dead end.

Raised to **8,000 CLP per person**, it returned three kits. The cheapest:

| Component | Product | Units | Unit net CLP | Subtotal CLP |
|---|---|---|---|---|
| Bottle | Botella Vita (`GO-243466`) | 30 | 1,864 | 55,920 |
| Notebook | Libreta Pequeña White (`GO-246710`) | 30 | 2,121 | 63,630 |
| Pencil | Lápiz Grafito Negro con Goma (`GO-242976`) | 30 | 745 | 22,350 |
| Bag | Bolsa Z5 (`GO-243058`) | 30 | 2,364 | 70,920 |
| **Total** | | | **7,094 / person** | **212,820** |

Every figure reproduces by hand: 1,864 + 2,121 + 745 + 2,364 = **7,094**; 55,920 + 63,630 + 22,350 + 70,920 = **212,820**; 7,094 × 30 = 212,820; and the stated `holgura_por_persona` of **906** is exactly 8,000 - 7,094. Each component carries the technique it chose with a rule name (`menor_orden` for the cheapest route, `por_defecto` for the DTF transfer on the bag), the marking identifier, and a `stock_alcanza` flag.

## Search, and a loose match worth knowing

`gopromo_buscar_productos` with `texto: "botella"`, `cantidad: 100` and `presupuesto_unitario_max: 5000` returned several Baladina bottle variants at **1,176 CLP** for 100 units, each with dimensions, techniques and a stock total.

The matching is loose in the way keyword search usually is. A search for **"libreta"** with `orden: "precio_asc"` returned **Boligrafo Butler**, a ballpoint pen at **153 CLP** for 50 units, ahead of the actual notebooks. The filter appears to match on catalogue text rather than on a category field, so an agent should read the `categoria` on each row instead of trusting the query to have filtered.

## Where the evidence is thinner than it looks

**The field names disagree with the documentation in two places.** The tool description for `gopromo_cotizar` refers to rows carrying their `tecnica_id`, but a call passing `tecnica_id` returns `parametro_desconocido` and lists the accepted keys: `producto, cantidad, tecnica, colores_logo, caras, color_producto`. Similarly, `gopromo_buscar_productos` returns each item under `codigo`, but `gopromo_cotizar` rejects `codigo` and requires `producto`. A model that pipes a search result straight into a quote will fail twice before it reads the error text.

**The vendor site blocks our egress.** `gopromocionales.cl` answers **403** to every request from this network, browser user agent included, while the MCP endpoint on `mcp.gopromocionales.cl` answers normally. The product pages exist (their URLs come from the server), but this guide does not hyperlink any of them because none could be verified to a 200 from here. What is verified is the tool output.

**The errors are good, and that is a defect-tolerant design.** Both refusals above returned `isError: true` with `como_corregir` naming the exact field to change and the accepted values. That structure is what lets an agent recover inside one turn, and it is the reason two schema mismatches cost a paragraph rather than a failed session.

**Nothing writes.** All five tools are reads and calculators. There is no cart, no order and no payment. The response is explicit: *"GO no vende con pago en línea por un agente: la compra se cierra con un ejecutivo"*, and shipping is unpriced because the vendor publishes no transport tariff.

## Where this fits for an operator

The catalog carries commerce surfaces for seller analytics, marketplace operations and storefront pricing, and holds several generic gift and print shops on class. None of them prices a *marked* unit against a quantity ladder and returns a kit inside a fixed per-head budget, which is the daily arithmetic of an HR or marketing operator buying welcome kits, event giveaways or end-of-year gifts. The five tools cover the loop end to end in Spanish: search by budget, read the ladder, quote with the marking technique, build a kit, then read the conditions before promising a date.

### Can an agent get a real price, or only a range?

A real unit price at a fixed quantity, net of IVA, with the marking technique priced separately. The 100-unit quote returned exactly 117,600 CLP for 100 bottles at 1,176, and the kit total returned exactly 212,820 for 30 sets at 7,094.

### Does the tool know the delivery date?

It knows what is published. `gopromo_cotizar` returns a `plazo` block with the vendor's 5-to-10-business-day rule, a Chile holiday calendar, and a verdict field that reads `sin_plazo_publicado` when no date applies. It does not invent one, and it flags express eligibility as something a person must confirm.

### What is the smallest order?

One unit, for almost everything. The apparel line starts at 10 pieces, and the conditions tool says why: the textile marking process.
