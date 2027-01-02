---
title: "KitchenForge MCP - Cabinet and Kitchen Calculators"
description: "Keyless MCP with 12 kitchen and cabinet calculators: room layouts against NKBA rules, cut lists, sheet counts, shelf sag, door and drawer sizes."
category: "Home Improvement / Calculators"
stars: "n/a (hosted remote Streamable HTTP, keyless, 12 read-only calculators)"
added: 2027-01-02
source: "mcpservers.org sitemap shard servers/21 addition read 2027-01-02T10:01Z (slug kitchenforge3d-com-mcp-server); POST https://kitchenforge3d.com/mcp initialize 200 and tools/list 12 tools; seven tools/call driven the same hour; registry.modelcontextprotocol.io com.kitchenforge3d/cabinet-calculators 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, kitchen, cabinets, calculators, nkba, cut-list, shelf-sag, construction, keyless]
last_updated: "2027-01-02"
---

# KitchenForge MCP

**Twelve read-only kitchen and cabinet calculators behind one keyless endpoint: a room layout that checks NKBA distances, a per-cabinet cut list with sheet counts, shelf sag across eight materials, door and drawer sizing, island size, countertop weight and backsplash area. Every answer is in inches and carries the vendor's own reminder to verify on site.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://kitchenforge3d.com/mcp
Auth:          none
Tools:         12, all read-only calculators
serverInfo:    com.kitchenforge3d/cabinet-calculators 1.0.0, title "KitchenForge cabinet calculators"
Registry:      com.kitchenforge3d/cabinet-calculators 1.0.0, published 2027-01-01T23:13:03Z
Vendor:        kitchenforge3d.com/mcp-server
```

## The handshake, measured

`POST https://kitchenforge3d.com/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as `com.kitchenforge3d/cabinet-calculators` **1.0.0**, title **KitchenForge cabinet calculators**, website `https://kitchenforge3d.com/mcp-server`.

The initialize `instructions` state the unit and the limit: **all lengths are in inches**; results are **first drafts for planning**; tell the user to **verify measurements on site and against the supplier or manufacturer sheet before cutting or ordering**; **nothing is saved**.

`tools/list` answered **HTTP 200** with **12** tools:

| Tool | What it returns | Required args |
|---|---|---|
| `plan_kitchen_layout` | First-draft cabinet list with US codes, countertop area, NKBA distance checks; picks the largest of 2,184 saved plans | `shape`, `width_in` |
| `cabinet_cut_list` | Every box part, door and drawer front in inches, a sheet count and a CSV | `type`, `width_in`, `height_in`, `depth_in` |
| `sheet_cut_layout` | Lays rectangular parts on plywood or panel sheets with kerf, trim and grain | `parts` |
| `shelf_sag` | Sag under load, when new and after years, across eight materials, plus the longest span that stays within 0.02 in/ft | `material`, `span_in`, `depth_in`, `load_lb_per_ft` |
| `cabinet_door_size` | Door size from the opening, overlay or inset, one or two doors | `type`, `opening_width_in`, `opening_height_in` |
| `drawer_box_size` | Drawer box from the opening for side or under slides | `slides`, `opening_width_in`, `opening_height_in` |
| `wall_run_fillers` | Splits a wall into cabinet widths in 3-inch steps plus the filler left | `wall_in` |
| `largest_island` | Largest island countertop that keeps the aisles asked for, with seat count | `clear_width_in`, `clear_depth_in` |
| `work_triangle` | Sink, range and refrigerator distances against the NKBA 4 to 9 foot rule and 26 foot total | `sink_to_range_in`, `range_to_refrigerator_in`, `refrigerator_to_sink_in` |
| `wall_cabinet_height` | Tallest common wall cabinet (30, 36, 39 or 42 inches) that fits under a ceiling | `ceiling_in` |
| `countertop_weight` | Weight of a stone piece from its size and the slab maker's weight per square foot | `length_in`, `depth_in`, `lb_per_sq_ft` |
| `backsplash_area` | Square feet of tile to order, with a taller area behind the range, openings and waste | `run_in` |

## Driven: seven calls on 2027-01-02

- `plan_kitchen_layout` `{"shape": "galley", "width_in": 144, "depth_in": 108}` returned **16 cabinets**, **16.5 ft of base**, **24 ft of wall cabinets** and about **39.3 sq ft of countertop**. Distances: sink to range **63.6 in**, range to refrigerator **61.6 in**, refrigerator to sink **54.6 in**, work triangle **179.7 in** against a 312 in ceiling, narrowest work aisle **52.5 in** against 42 in, dishwasher to sink **1.5 in**. One line said **"Check on site"**: the counter beside the refrigerator read **20 in** against a 15 in or more guideline. The cabinet list used standard US codes: B09, B18, B30, B33, SB36, two DB36 three-drawer bases, and wall cabinets W0936, W3018, W3336, W361824 over the refrigerator and five W3636.
- `cabinet_cut_list` on a **24 x 34.5 x 24** base returned **11 parts**: two side panels at 23 1/4 x 34 1/2, bottom deck 23 1/4 x 22 1/2, front and back stretchers, toe kick nailer, a 1/4-inch back panel, one adjustable shelf, two door fronts and one drawer front. Sheet count: **1 sheet of box material and 1 of 1/4-inch back**, 4 x 8 ft, grain lengthwise, fronts excluded. The answer carries a CSV of the same parts.
- `shelf_sag` on **plywood, 36 in span, 12 in deep, 20 lb/ft** read **0.086 in** of sag when loaded against a **0.060 in** target, and about **0.171 in** after years (longest span after years **25 1/4 in**). The same answer compared eight materials: MDF 0.540, particleboard 0.702, OSB 0.338, red oak 0.095, hard maple 0.094, yellow-poplar 0.109 and eastern white pine 0.139. Stiffness is cited to the USDA Wood Handbook.
- `work_triangle` **72 / 96 / 108 in** read **6 ft, 8 ft, 9 ft** and **23 ft** total - all within the NKBA guideline of 4 to 9 ft per leg and 26 ft or less in total.
- `wall_cabinet_height` on a **96 in ceiling** returned **42-inch** wall cabinets as the tallest that fit (bottom 54 in, top 96 in, 0 in left), with the note that 39 inches leaves 3 in.
- `drawer_box_size` with `slides: "undermount"` was refused: **`slides must be one of: side, under.`** The tool description names 1/2-inch side-mount slides and Blum TANDEM plus 563H undermount slides, but the enum values are **`side`** and **`under`**.

## Limits, caveats and defects

- The layout planner treats **all walls as solid** with an **8-foot ceiling** and no window or door openings; it picks the largest of **2,184** saved plans that fits, so a layout is a starting draft rather than a design.
- `cabinet_cut_list` covers the **box only**: drawer boxes, face frames and joinery allowances are not included, and fronts are outside the sheet count. `sheet_cut_layout` is described as "a good layout, not a proven optimum".
- `drawer_box_size` enum mismatch recorded above: pass `side` or `under`, not the full word the description uses.
- Every answer ends with the vendor line to measure on site and check the supplier sheet, and states that nothing is saved.

## FAQ

### Is KitchenForge MCP free to use?

Yes. `initialize` and `tools/list` answered **HTTP 200 without a credential** and the registry entry carries no auth scheme; the initialize instructions say nothing is saved.

### What do I need to give a calculator?

Inches. All twelve tools take lengths (and a load for `shelf_sag`, a material name, or a weight per square foot for `countertop_weight`). `plan_kitchen_layout` needs only a `shape` and a `width_in`.

### Can it design a kitchen?

No. It returns a first draft: a cabinet list and NKBA checklist for a room size, every calculation flagged for on-site verification.

## See also

- [KitchenForge 3D](https://kitchenforge3d.com/mcp-server) - vendor setup page for the calculators
