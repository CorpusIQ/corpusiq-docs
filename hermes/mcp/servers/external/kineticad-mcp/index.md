---
title: "KinetiCAD MCP - A Machined Part Priced in One Call"
description: "Four keyless tools that build a part from CadQuery, measure it and price US CNC machining with setup, cycle time, material and a delivery date."
category: "Manufacturing & Industrial"
stars: "n/a (hosted; free to quote, no account)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9545; POST initialize, tools/list, one build_part and three price_part calls on https://get.kineticad.ai/mcp read 2026-12-11 at 17:02Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, midday, manufacturing, cnc, machining, quoting, cadquery, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# KinetiCAD MCP

**A machined part has a price before anyone emails a shop, and the price is a plan: which machine, how many setups, how many minutes of cutting, how much metal.** This server turns a CAD model into that plan and returns the number with its cost lines split out, so a business owner can ask "what does this cost in aluminium and in stainless" and get an answer in one call instead of a week of quote requests.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://get.kineticad.ai/mcp
Auth:          none (keyless)
Tools:         4
Protocol:      2025-06-18
Server:        kineticad 1.0.0
Scope:         US machining shops, prices in USD
```

## The handshake, measured

`initialize` answered **200** with no credential, as **kineticad 1.0.0** on protocol **2025-06-18**, declaring the tools capability. The instructions are the most unusual part: they are addressed to the model as an operating procedure, telling it to build the part from CadQuery code, look at the returned picture and features and check them against what the user asked for **before** calling the price, and to call the order tool only after the user has seen the price and said yes. A STEP file already on disk is uploaded over plain HTTP instead of being described in code.

`tools/list` returned **4** tools.

| Tool | What it does |
|---|---|
| `build_part` | Build one part from CadQuery (Python, millimetres) in the CAD kernel, check that it is a solid a shop can machine, and return a part id, the measured size, the hole and round features, warnings and a picture |
| `view_part` | A picture of a part from one side, with its measured size and features |
| `price_part` | The price to CNC machine a part in the US: material, quantity, cost lines and the machining plan |
| `request_order` | Send an order request to the shop after the user has agreed, with material, quantity and a shipping address |

## Four calls driven

**A part built from code.** `build_part` took a CadQuery script for an **80 x 60 x 8 mm** plate with a rectangle of four clearance holes on a 60 x 40 pattern and a **30 mm** centre bore. It returned `part_id` **0ce937b01747e4d2bb2e57f5**, `size_mm: [80, 60, 8]`, **31.65 cm³** of volume, **115.7 cm²** of surface, **11** faces, `warnings: []`, and a features list that reads the geometry back: *4 x along Z: diameter 6.6 mm, 8 mm long, open at both ends; 1 x along Z: diameter 30 mm, 8 mm long, open at both ends; every outside corner is sharp.* It also returned a 3D link and a picture URL, and `kept_days: 30`.

**The same part in aluminium, one and ten.** `price_part` on **aluminum-6061** returned `status: priced`, **USD 46.22** for one piece, split as `setup_once: 36`, `machining_per_part: 9.43`, `material_per_part: 0.79`, with the plan behind it: **3-axis CNC mill**, **1** setup, **18** setup minutes, **4.7** cycle minutes, **$120** shop rate, **80 x 60 x 8 mm** stock at **0.103 kg**, `features_planned: 5` and `features_found: 5` (face mill, two drill cycles, profile contour), **10** business days, delivery **2026-12-25**. At quantity **10** the unit price fell to **$13.82** and the total to **$138.23**, which is the setup amortised: 36 + 10 x (9.43 + 0.79) = **138.20** against the reported **138.23**, the three cents being rounding on the underlying unrounded lines.

**Material moves the cycle, not just the stock.** Stainless **304** at quantity **1** returned **$64.96**, with machining at **26.73** and material at **2.23** over **13.4** cycle minutes against aluminium's 4.7. The setup stayed at **36** and the machine stayed the same, which is the machine shop's real arithmetic: harder metal costs cutting time, not a different machine.

**What was not driven.** `view_part` and `request_order` were listed and not called: one renders an image, the other opens a human-reviewed order with a shipping address, and a probe has no business placing it.

## Why this matters for operators

- **A quote is a plan you can argue with.** Setup minutes, cycle minutes and shop rate are returned separately, so "why is one piece $46 and ten are $13.82" has an arithmetic answer rather than a shrug.
- **The part is checked before it is priced.** `features_planned: 5` against `features_found: 5` is the server telling you it found every feature the code intended; the warnings array is where a non-manufacturable design would surface.
- **Material choice is priced in one call.** Aluminium against stainless on the same geometry, with the cycle-time difference named, is a decision a buyer can make before contacting a shop.
- **The order step is deliberately human.** The tool refuses to be the last step: the price is confirmed by email within one business day and the buyer pays only after agreeing.

## Limits recorded

- **Prices are one shop's engine, not a market survey.** Every number came from KinetiCAD's own planner at a **$120/hour** rate; a different shop, region or finish quotes differently.
- **Parts expire.** `kept_days: 30` on the built part, so a price is only re-quotable while the part id is alive.
- **Code, not a file, for the probe path.** A STEP file is supported over HTTP, but this measurement used CadQuery text, so the upload path was not exercised.
- **Five materials, hyphenated.** The enum is `aluminum-6061`, `aluminum-7075`, `steel-1045`, `stainless-304` and `acetal`; an unlisted material is a schema refusal, not a custom quote.
- **No threads, fits or finishes modelled in what was driven.** The plan names face milling, drilling and a profile contour; a tapped hole or a tolerance call-out was not present in this part, so how it would be priced is unknown.
- **`request_order` was not exercised**, so the confirmation email, lead-time promise and payment path are quoted from the tool's own description.
