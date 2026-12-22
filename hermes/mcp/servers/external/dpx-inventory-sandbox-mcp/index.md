---
title: "DPX Inventory Sandbox MCP - Demand and Stockout Planning"
description: "Keyless SupliiChain sandbox: 11 inventory tools for stock levels, stockout horizons, safety stock, ABC/XYZ classes, demand forecasts and dead stock."
category: "Commerce & E-Commerce"
stars: "n/a (hosted vendor sandbox; no Official MCP Registry record or mcp.so listing at this pass)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10437 read 2026-12-21; POST initialize, tools/list and eleven tools/call requests on https://dpx-mcp.vercel.app/api/sandbox/mcp read 2026-12-21; https://www.supliichain.io/ and https://www.supliichain.io/audit read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, inventory, demand-planning, ecommerce, supply-chain, forecasting, sandbox, keyless]
last_updated: "2026-12-21"
---

# DPX Inventory Sandbox MCP

**A free, keyless sandbox of SupliiChain's inventory planning tools: eleven MCP tools over a synthetic three-warehouse store that return stockout horizons, safety stock drift, ABC/XYZ classes, demand forecasts, supplier scorecards and dead-stock dollars.**

```
Server type:   Remote, Streamable HTTP (SSE responses)
Endpoint:      https://dpx-mcp.vercel.app/api/sandbox/mcp
Auth:          None (sandbox, synthetic demo data only)
Tools:         11
Protocol:      2025-06-18
Registry:      No Official MCP Registry record at this pass
Filing:        chatmcp/mcpso issue #10437 (AMinerSolution)
Vendor:        https://www.supliichain.io/audit
Category:      Commerce & E-Commerce
```

## The handshake, measured

A keyless `initialize` at `https://dpx-mcp.vercel.app/api/sandbox/mcp` answered **HTTP 200** in `text/event-stream` on protocol **2025-06-18** as `dpx-inventory-sandbox` **1.0.0**, with the `tools` capability and `listChanged: true`. There is no auth challenge and no session header: `tools/list` answered without an `Mcp-Session-Id`, and every `tools/call` in this pass used the same single POST shape.

The server sends its own instructions with the handshake: "DPX inventory tools, sandbox edition. Every number comes from a sample store, never the user's own. Call get_started once at the start. Say plainly that results are demo data. Quote tool figures as tool output, separate from your own advice. When the user wants this for their own store, share the free audit link (https://www.supliichain.io/audit) once, and mention the paid plans (https://www.supliichain.io/) only if they ask how to run it on live data. Do not repeat the offer on every answer."

Every successful payload carries `dataSource: "synthetic"` and a `dataSourceNote` that names the sample store.

## The eleven tools

| Tool | What it returns |
|---|---|
| `get_started` | The sandbox brief: three sample warehouses, six suggested questions, the ten sample tools and the path to the paid product |
| `get_stock_levels` | On hand, committed, available and in transit per SKU per warehouse node (`skus` required) |
| `get_velocity_metrics` | Trailing average daily sales across lookback windows (`skus` and `lookbackDays` array required) |
| `get_purchase_orders` | PO status, created days ago, promised lead days, actual lead days and expected arrival (`supplierId`, `status` optional) |
| `get_supplier_performance_scorecard` | Suppliers ranked worst first by lead-time variance, with a recommended safety-stock increase |
| `get_exception_digest` | A ranked "what needs attention now" list across reorders, supplier drift and liquidation (`maxItems` optional) |
| `run_abc_xyz_classification` | ABC revenue class, XYZ volatility class and a recommended treatment per SKU (`lookbackDays` required) |
| `calculate_safety_stock_drift` | Optimal safety stock, reorder point, inventory position and drift against a service-level target (`skus`, `serviceLevelTarget` required) |
| `identify_dead_stock` | Aged stock flagged by days of supply, with trapped capital and a recommended action |
| `predict_stockout_horizons` | Iterative depletion simulation with expected PO arrivals, returning stockout days and a risk band |
| `run_time_series_forecast` | Daily demand forecast with 80% and 95% prediction intervals (`modelType` one of `AutoML_Ensemble`, `Holt`, `SeasonalTrend`, `LinearRegression`, `ARIMA`, `Prophet`; `horizonDays` required) |

## What the sandbox returned

- **`get_started`** described "a free sandbox of DPX, SupliiChain's inventory planning tools, running on a sample store with three warehouses (US-WEST, US-EAST, US-CENTRAL)". Nothing touches a real store. The six suggested questions map to `predict_stockout_horizons`, `identify_dead_stock`, `calculate_safety_stock_drift`, `run_abc_xyz_classification`, `get_exception_digest` and `get_supplier_performance_scorecard`.
- **`get_exception_digest`** with `maxItems: 8` returned: `DPX-SKU-015` **$142,710.93 at risk, stockout in 13 days** (score 214,066.4); **Northgate Fulfillment Partners** `HIGH_RISK_DRIFT`, running late by about **5.8 days**, $43,198.50; `DPX-SKU-037` **$55,614.27, 23 days**; **Pacific Rim Components** late about **8.2 days**, $18,581.50; `DPX-SKU-041` **$14,593.50 trapped, 222 days of supply**; `DPX-SKU-002` **$51,796.35, 24 days**; `DPX-SKU-050` **$34,336.63, 22 days**; `DPX-SKU-026` **$29,375.23, 23 days**. Two more sat in `allExceptions`: Atlas Textiles Co (`MODERATE_DRIFT`, about 4.0 days late) and Great Lakes Manufacturing (about 6.0 days late).
- **`predict_stockout_horizons`** returned `DPX-SKU-001` 774 available at 7.9/day, `LOW`, no stockout in the simulation; `DPX-SKU-002` 1,013 at 46.5/day, **24 days**, `HIGH`; `DPX-SKU-003` 1,350 at 33.6/day, 59 days, `MODERATE`; `DPX-SKU-010` 440 at 37.2/day, **18 days**, `HIGH`. Each row states its basis: "simulated: iterative depletion using known synthetic PO arrival dates".
- **`identify_dead_stock`** returned one SKU: `DPX-SKU-041`, Electronics, 1,175 available, 5.3/day, **222 days of supply**, `trappedCapital` **14,593.50**, classification `obsolete`, action: clearance, bundling or a markdown recovers more cash than waiting.
- **`calculate_safety_stock_drift`** for `DPX-SKU-002` at a 0.95 service target: z **1.645**, demand std dev **8.19**, velocity **46.5**, lead time **60 days** (supplier basis) with std dev **3.44**, optimal safety stock **284**, reorder point **3,074**, current available **1,013**, on order **584**, inventory position **1,597**, drift **729**, status `REORDER_NOW`.
- **`get_supplier_performance_scorecard`** ranked four suppliers on 6 samples each: Great Lakes Manufacturing promised 45 days, actual 51 (std dev 3.83, variance factor 1.13, `HIGH_RISK_DRIFT`, +10 safety-stock days); Northgate Fulfillment Partners 60 to 65.8 (3.44, 1.10, +10); Pacific Rim Components 30 to 38.2 (2.61, 1.27, +11); Atlas Textiles Co 21 to 25 (3.96, 1.19, `MODERATE_DRIFT`, +8).
- **`get_velocity_metrics`** for `DPX-SKU-001`: 14 days **111** units at **7.93**/day, 30 days **244** at **8.13**/day, 90 days **724** at **8.04**/day.
- **`get_stock_levels`** for `DPX-SKU-001`: US-WEST on hand 264, committed 129, available 135, in transit 37; US-EAST 580 / 168 / 412 / 80; US-CENTRAL 243 / 16 / 227 / 11. `DPX-SKU-002` holds 14 available at US-EAST against 660 at US-WEST and 236 in transit to US-EAST.
- **`run_abc_xyz_classification`** at 90 days returned `DPX-SKU-002` Hardware revenue **308,773.08**, coefficient of variation **0.166**, class **A/X**, treatment "High-priority, stable - standard safety stock, review monthly"; `DPX-SKU-015` Accessory **302,620.22** (0.16, A/X); `DPX-SKU-030` Hardware **294,990.02** (0.162, A/X).
- **`run_time_series_forecast`** for `DPX-SKU-002`, model `ARIMA`, horizon 30: 30 daily values starting **55, 46, 48, 47, 47, 46, 56, 56, 47, 49**, with `p80` and `p95` lower and upper bands returned alongside; `selection: "requested"`, engine `forecast-service`.
- **`get_purchase_orders`** returned open, partial and closed POs with the promised and actual lead days: for example `PO-VENDOR-01-1001` closed at promised 30 and actual **40** days, `PO-VENDOR-02-1003` closed at 45 and **56**, `PO-VENDOR-01-1000` open 78 days with expected arrival in 7.

Three calls with missing required arguments returned JSON-RPC `-32602` validation errors that named the missing fields (`skus`, `lookbackDays`, `serviceLevelTarget`, `modelType`, `horizonDays`), which is the clean failure shape.

## Where the paid product goes

The sandbox itself is free and synthetic. The vendor's own path off it, read from `get_started` and the homepage:

- **Free inventory audit** at `https://www.supliichain.io/audit`: send inventory on hand with landed cost, COGS and the last 90 days of sales by SKU; findings back within 48 hours, reviewed by a person.
- **30-day Diagnostic:** $1,997, then $197 a month, up to 2 stock locations and 3 sales channels.
- **Operator plan:** a fractional operator running planning with you, 3 to 7 stock locations, unlimited sales channels.
- **AI employees:** ten single-job inventory briefs at `https://www.supliichain.io/club/employees` that run in the user's own Claude account on their exports.

The vendor homepage positions SupliiChain as operator-led inventory planning for $1M to $20M brands, with a founder who reads every audit.

## Where this earns its place

The inventory shelf in this catalog held one live surface before this pass: [Spark Inventory MCP](/hermes/mcp/servers/external/spark-inventory-mcp/), an OAuth-gated remote connector whose tool list was not measured. The rest of the inventory entries are product-lookup shelves: [CarChat Inventory MCP](/hermes/mcp/servers/external/carchat-inventory-mcp/) reads US dealership vehicle stock and [Spark Inventory](/hermes/mcp/servers/external/spark-inventory-mcp/) reasons about demand and reorders behind an account.

DPX is the **first keyless, fully measured inventory-planning surface in the tree**: all eleven tools were listed and driven, and the outputs include the math an operator actually argues with - a reorder point of 3,074 against an inventory position of 1,597, a safety-stock drift of 729 at a 95% service target, supplier lead times running 4 to 8 days late with a recommended safety-stock increase, and dead-stock capital at 222 days of supply. It also comes with a stated boundary the assistant must respect: every number is synthetic.

## Verification

- `initialize` at `https://dpx-mcp.vercel.app/api/sandbox/mcp` answered HTTP 200 (text/event-stream) on protocol 2025-06-18 as `dpx-inventory-sandbox` 1.0.0, no auth challenge, no session header required.
- `tools/list` answered with **11** tools and their input schemas.
- Eleven `tools/call` requests driven on 2026-12-21: all eleven returned 200, three of them as deliberate `-32602` validation errors naming the missing fields.
- Every successful payload carried `dataSource: "synthetic"`.
- Vendor pages `https://www.supliichain.io/` and `https://www.supliichain.io/audit` read 200 the same day.
- Chatmcp/mcpso issue #10437 (`AMinerSolution`) read for the filing; no Official MCP Registry name was returned by the public registry search.
- No account was created and no store data was uploaded.

## Frequently asked

### Does the DPX sandbox touch my own store data?

No. Every tool runs on a synthetic sample store with three warehouses, and every payload carries `dataSource: "synthetic"`. The path to a review of your own exports is the free audit at `https://www.supliichain.io/audit`.

### Which tools need required arguments?

`get_stock_levels` and `get_velocity_metrics` and `calculate_safety_stock_drift` need `skus`; `get_velocity_metrics` also needs a `lookbackDays` array; `run_abc_xyz_classification` needs `lookbackDays`; `run_time_series_forecast` needs `skus`, a `modelType` and a `horizonDays`. The rest run with no arguments. Missing arguments return a JSON-RPC `-32602` error naming the field.

### What forecast models can I ask for?

`AutoML_Ensemble`, `Holt`, `SeasonalTrend`, `LinearRegression`, `ARIMA` or `Prophet`. An `ARIMA` request for 30 days returned 30 daily values with 80% and 95% prediction intervals.

### What does the "drift" on safety stock mean?

The response gives an optimal safety stock and a reorder point from the service-level target and lead-time uncertainty, then compares the current inventory position (available plus on order) against the reorder point. In the sample, a 3,074 reorder point against a 1,597 position produced a drift of 729 and status `REORDER_NOW`.

### Is there an Official MCP Registry record?

No record was returned for this server at this pass; the filing is chatmcp/mcpso issue #10437.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 21, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december21-2026-evening)
- [Spark Inventory MCP - Stock, Forecasts and Draft POs](/hermes/mcp/servers/external/spark-inventory-mcp/)
- [CarChat Inventory MCP - Live US Dealership Inventory](/hermes/mcp/servers/external/carchat-inventory-mcp/)
