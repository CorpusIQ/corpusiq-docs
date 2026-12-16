---
title: "PackOpt MCP - 3D Cartonization and Carrier DIM Quotes"
description: "Eight keyless tools that bin-pack an order in 3D, quote carrier DIM weight and pallet Ti-Hi, and screen EU PPWR empty space."
category: "Logistics / Supply Chain"
stars: "listing via chatmcp/mcpso issue #9980 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #9980 (PackOpt, December 16, 2026 midday sweep); https://packopt.xyz/mcp initialized and driven keylessly on 2026-12-16 with tools/list and eight tools/call requests; packopt.xyz/llms.txt and /pricing read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, logistics, shipping, packing, keyless]
last_updated: "2026-12-16"
---

# PackOpt MCP

**A parcel ships in the box you have, priced by the carrier's DIM rule rather than its weight. PackOpt runs the 3D packing first, then prices every carrier against the box it produced: an 800 g parcel in a 300x200x150 mm carton costs $7.12 on USPS Ground Advantage and $28.33 on UPS Ground, because UPS bills 5 lb on a 1.8 lb actual. It answers which carton, which carrier, and what the empty space costs under the EU packaging regulation.**

```
Server type:   Remote, Streamable HTTP (stateless)
Endpoint:      https://packopt.xyz/mcp
Auth:          none at the endpoint
Tools:         8 keyless (pack_order, audit_order_batch, compare_carrier_dim,
               optimize_box_fleet, lookup_sku_dimensions, calculate_pallet_tihi,
               audit_ppwr_compliance, pack_mixed_pallet)
Protocol:      2025-03-26 at initialize
Server:        packopt-mcp 2.2.0
Pricing:       free 100 live calls/mo; Box-Fleet Audit $49 once; Pro $79/mo; 3PL $199/mo
Category:      Logistics / Supply Chain
```

## The handshake, measured

`initialize` answered **200** keylessly, stateless, with no session id, as **packopt-mcp 2.2.0** on protocol **2025-03-26** (the request asked for 2025-06-18; the server answered with its own version). `tools/list` returned **8** tools with full JSON schemas. No account, key or OAuth step was involved.

## Eight tools, all keyless

| Tool | What it answers |
|---|---|
| `pack_order` | Exact 3D placement witness (x, y, z, dx, dy, dz), multi-box split, 11 physics and accounting invariants, landed cost |
| `compare_carrier_dim` | DIM-weight and surcharge quotes from one outer size across US, EU, UK, CA and AU carriers |
| `calculate_pallet_tihi` | Zero-overhang 2D pallet Ti-Hi layer layout, height and weight ceilings, centre of gravity |
| `pack_mixed_pallet` | 3D mixed-SKU pallet and container or trailer load plan |
| `optimize_box_fleet` | Stock box-fleet Pareto curve (K=2..7) and die-cut candidates for an order set |
| `audit_order_batch` | CSV batch audit: carton right-sizing savings, DIM traps, Scope 3 figures, PPWR rows |
| `audit_ppwr_compliance` | EU PPWR Article 24(3) empty-space test per parcel (50% ceiling) |
| `lookup_sku_dimensions` | Curated packaging-dimension prior for a product name or category |

## What it returned, driven

**A two-SKU order.** `pack_order` for two ceramic mugs and a soy candle (US zone 5) chose the **US-100806** 10x8x6" Cubic 0.28 carton: **$8.15** USPS Ground Advantage freight and **$9.43** all-in landed (freight 815, carton 74, dunnage 9, handling 45 cents), **11/11** invariants passed over 3 checked pairs, and the recommendation "Already optimal on US-100806 (USPS Ground Advantage) - zero lower-cost carton swap available." The same quote set showed UPS Ground Commercial at **$27.49** and FedEx Home at **$28.14**, both with **DIM-139 triggered** (4 lb billed against 2.86 lb actual).

**One DIM quote.** `compare_carrier_dim` on 300x200x150 mm at **800 g**, zone 5: USPS Ground Advantage **$7.12** (1.76 lb actual), USPS Ground Advantage Cubic 0.40 cu ft **$10.35**, USPS Priority Cubic **$13.85**, UPS Ground Commercial **$28.33** (DIM-139 triggered, **5 lb** billed, residential +$5.85, fuel 18.5%), FedEx Home **$28.97** (5 lb billed, residential +$5.95).

**A pallet.** `calculate_pallet_tihi` on 400x300x250 mm cartons at 5 kg, US GMA: **ti 10 x hi 6 = 60** cartons, area **96.9%**, cube **86.3%**, loaded height **1,644 mm** with the 144 mm deck, centre of gravity **842.6 mm**, pattern `block_split_y`, height-limited.

**An SKU prior.** `lookup_sku_dimensions` on `vitamin c serum` matched the built-in prior "Vitamin C Glass Serum 30ml": **46 x 46 x 118 mm**, **135 g**, 5 mm fragile padding, upright only.

**A fleet curve.** `optimize_box_fleet` with no CSV ran its benchmark sample: **60** orders, recommended fleet **K=3**, and a die-cut candidate targeting the USPS Ground Advantage Cubic 1.00 cu ft cliff worth **$29,576** a year across 11 improved orders.

**A PPWR screen.** `audit_ppwr_compliance` on a one-mug EU order: baseline carton EU-300200120 at **85.0%** empty and **non-compliant**; the optimal carton EU-200150100 at **64.0%** empty and still **non-compliant** under the 50% rule; **4.2 L** of void air removed, net saving **€0.93**.

**A CSV batch.** `audit_order_batch` on three orders: **3** analysed, baseline average void **81.7%** to **79.2%** optimal, batch saving **$4.38** (**17.3%**), carton right-sizing only. Its text content block said "Full structured payload returned in structuredContent (31327 bytes)"; the figures live in `structuredContent`.

**A mixed pallet.** `pack_mixed_pallet` on 20 + 24 cartons: one US GMA pallet, **44** units, **192.0 kg**, fill **47.0%**, **0** unpacked, physics and LIFO verified, solver time 522 us.

## Limits, measured

- **The quote is a modelled rate card, not a booked carrier rate.** The page describes exact formulas and zone matrices (US, EU, UK, CA, AU) with 2026/2027 DIM rules; no carrier key is involved, so treat the cents as a deterministic model of published rates.
- **`audit_order_batch` puts its numbers in `structuredContent`, not in the text block.** A client that renders only the text content sees the sentence about the byte count and nothing else.
- **The batch annualisation assumes a volume.** The three-order CSV returned `monthly_order_multiplier` **666.67** (20,000 orders a month) and an annualised **$35,040**; scale it by your own volume.
- **A 50% empty-space ceiling is not always reachable for one small item.** The one-mug PPWR audit returned `optimal_compliant: false` at 64.0% empty space; the tool reports the shortfall rather than a false pass.
- **Defaults are US zone 5 and EU for the PPWR audit.** Pass `region` and `zone` explicitly for other lanes.
- **Protocol 2025-03-26** is what the server answers.
- **The free tier is capped.** `/pricing` reads **100** live API and MCP calls a month, unlimited single-order 3D packing, 3 batch CSV audits a day; then $49 one-time Box-Fleet Audit (2,500 orders), $79/mo Pro (10,000 calls), $199/mo 3PL (50,000 calls).

## Where this earns its place

The catalog carried one load-planning guide, [LoadOptimizer](/hermes/mcp/servers/external/loadoptimizer-mcp/) - pallet and container load plans behind a EUR 99.99 OAuth plan and a ten-day trial - and [PackIndex](/hermes/mcp/servers/external/packindex-mcp/) prices packaging materials. Neither answers a parcel question: which carton, what landed cost with the DIM rule applied, and how much empty space a European regulation allows. PackOpt is the first keyless parcel-cartonization entry on the logistics shelf, beside [Fitralo](/hermes/mcp/servers/external/fitralo-mcp/) for carriers and [LoadOptimizer](/hermes/mcp/servers/external/loadoptimizer-mcp/) for pallets and containers.

## Frequently asked

### Does PackOpt need an API key or an account?

No. `initialize`, `tools/list` and all eight tool calls in this pass answered **200** with no credential and no OAuth. `/pricing` caps the free tier at **100** live calls a month and offers three CSV audits a day.

### Does it quote real carrier rates?

It computes from its own zone matrices and 2026/2027 carrier DIM rules (UPS DIM-139 and 50-lb AHS-Dim, USPS Cubic cliffs, EU DHL, DPD and GLS, Royal Mail, Canada Post, Australia Post, InPost, Nova Poshta, Yamato). No carrier account is used, so the cents are a model of published rates.

### What is the EU PPWR audit?

Article 24(3) of Regulation (EU) 2025/40 limits parcel empty space to 50% of the box volume with void fill counted as empty. `audit_ppwr_compliance` returns the baseline and optimal empty-space percentage per parcel, compliant order counts, and the litres of void air removed.

### Can it work with a merchant CSV?

Yes. `audit_order_batch` and `optimize_box_fleet` take an order CSV (`order_id, sku, qty, length_mm, width_mm, height_mm, weight_g`) and return landed-cost savings and a K-box fleet curve.

### How do I connect it?

```json
{
  "mcpServers": {
    "packopt": { "url": "https://packopt.xyz/mcp" }
  }
}
```

No header, key or OAuth step is required.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [LoadOptimizer MCP - Load Planning in Claude and ChatGPT](/hermes/mcp/servers/external/loadoptimizer-mcp/)
- [PackIndex MCP - Packaging Cost Index for Your Agent](/hermes/mcp/servers/external/packindex-mcp/)
- [MCP Server Discovery - December 16, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december16-2026-midday)
