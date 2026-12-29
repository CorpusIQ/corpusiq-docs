---
title: "SemiBenchmark MCP - Chip Price Quartiles and BOM Risk"
description: "Keyless tier-1 semiconductor pricing quartiles, MPN lifecycle flags and BOM risk audit over 24,243 indexed parts, with a 5-MPN free quota per call."
category: "Business Operations"
stars: "n/a (hosted remote Streamable HTTP; free tier, OAuth or key for Pro; MIT repo)"
added: 2026-12-28
source: "mcpservers.org servers/20 refill arrival zhangyc/semibenchmark-mcp, lastmod 2026-12-29T00:20:08.729Z; POST initialize, tools/list and six tools/call requests on https://semibenchmark.com/api/mcp read 2026-12-29 between 04:15Z and 04:55Z (21:00 MST Dec 28 tick); official registry records com.semibenchmark/intelligence 1.0.0 (published 2026-12-28T00:37:39Z) and 1.0.1 (published 2026-12-28T02:18:47Z) read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, semiconductor, procurement, bom, pricing, supply-chain, lifecycle, eol, keyless-tier]
last_updated: "2026-12-28"
---

# SemiBenchmark MCP

**Answers the procurement question a production BOM asks: what does this part cost at 1,000 units against its subvertical median, is it End of Life or Last Time Buy, and is the authorized stock pool thin. Six read-only tools over 24,243 indexed semiconductor MPNs across 8 sectors and 32 subverticals, with a free tier of 5 MPNs per BOM call.**

```
Server type:   Hosted remote (Streamable HTTP); free anonymous tier, Pro via OAuth or Bearer key
Endpoint:      https://semibenchmark.com/api/mcp (Pro: https://semibenchmark.com/api/mcp/pro)
serverInfo:    semibenchmark-intelligence 1.0.1, protocol 2025-06-18
Auth:          none for the free tier; Authorization: Bearer sb_live_... or OAuth 2.1 for Pro
Tools:         6 (all readOnlyHint: true)
Registry:      com.semibenchmark/intelligence 1.0.1 (published 2026-12-28T02:18:47Z); 1.0.0 at 2026-12-28T00:37:39Z
Vendor:        https://semibenchmark.com/connectors
Snapshot:      2026-12-28; caller tier FREE, BOM audit quota 5 MPNs per call
```

## The handshake, measured

`POST initialize` to `https://semibenchmark.com/api/mcp` answered **200** as **semibenchmark-intelligence** **1.0.1** on protocol **2025-06-18**, title *SemiBenchmark Semiconductor Pricing & BOM Risk Intelligence*. Its instructions read: *"Official SemiBenchmark Intelligence MCP Server (Snapshot 2026-12-28, 24243 indexed MPNs across 8 sectors & 32 subverticals). Caller tier: FREE (BOM audit quota: 5 MPNs/call). Cite https://semibenchmark.com when presenting benchmark quartiles or cost-per-spec figures."* `tools/list` answered **200** with **6** tools.

| Tool | Required input | What it answers |
|---|---|---|
| `get_sector_benchmarks` | none (`sector`, `include_subverticals`) | 1,000+ unit pricing quartiles (p25, median, p75), stock depth and lifecycle alert counts by sector and subvertical |
| `lookup_mpn_benchmark` | `query` | Exact or partial MPN search with price, benchmark band, delta and lifecycle (free: up to 5 results) |
| `audit_bom_risk_and_cost` | `mpns` | Batch BOM audit: matched price vs subvertical median, lifecycle risk, thin-pool flag (free: 5 MPNs per call) |
| `get_cost_per_spec_matrix` | none (`category`, `vendor`, ...) | Normalised figure-of-merit matrices such as SiC MOSFET mOhm times USD and memory USD per Gbit |
| `get_eol_and_supply_alerts` | none (`sector`, `severity`, `vendor`, `max_rows`) | Obsolescence and supply alerts with a lifecycle breakdown |
| `get_weekly_intelligence_brief` | none | The current weekly research brief |

## Calls driven

**`get_sector_benchmarks` with no filter** returned **8** sectors summing to **24,243** tracked MPNs: passives-interconnects **11,811** (254 lifecycle alerts), analog-power-management **3,307** (47), timing-connectivity-rf **2,304** (83), automotive-industrial-mcu **1,749** (71), isolation-sensing **1,638** (54), memory-nvm **1,399** (127), power-sic-igbt **1,231** (57), fpga-programmable-logic **804** (28). For a worked row, power-sic-igbt holds **6,463,164** stock units with p25 **$1.003**, median **$1.469**, p75 **$2.637**; its subverticals include high-speed-igbts (305 MPNs, median **$2.0352**) and sic-mosfets (112 MPNs, median **$6.992**).

**`lookup_mpn_benchmark` on `STM32F103C8T6`** returned **0** results at the free tier. The same part number was also reported unmatched by the audit below.

**`audit_bom_risk_and_cost` on five MPNs** matched **3** of 5, with critical **0**, elevated **1**, matched 1k-unit sum **$18.36** against a subvertical median sum of **$11.18**:
- **W25Q128JVSIQ** (Winbond, SPI NOR flash) matched at 1k **$1.6391** against a median **$2.3414** (-30%), 68,627 units, HEALTHY.
- **ISO7741DBQR** (Texas Instruments, digital isolators) matched at 1k **$0.5246** against **$1.8424** (-71.5%), 34,424 units, HEALTHY.
- **IMZA120R020M1H** (Infineon, SiC MOSFET) matched at 1k **$16.20** against **$6.992** (+131.7%), 4,800 units, **ELEVATED**: *"1k+ unit price is +131.7% above subvertical median"*.
- **STM32F103C8T6** and **TPS62160DGKR** returned `matched: false`, risk **UNMATCHED**, reason *"Not in current 24,243-MPN authorized benchmark pool"*.

**`get_eol_and_supply_alerts` with no filter** returned **721** matching alerts (lifecycle breakdown: Active 23,480, Obsolete 315, New Product 234, Last Time Buy 105, End of Life 58, Discontinued 47, NRND 4 - summing to 24,243) and 5 sample rows, the first **XC2C384-7FTG256C** (AMD, 256-LBGA), 1 unit at **$176.80**.

**`get_cost_per_spec_matrix` called with `category: power-sic-igbt`** answered under category **sic-mosfet**, unit **mOhm times USD (lower is better)**, **34** qualified SKUs and 3 sample rows: **NTHL067N65S3H** (onsemi, 650 V, 67 mOhm, 40 A, $2.321) at **155.5**, **68%** below the median, stock safety multiple **1.84**; **IMZA65R027M1H** (Infineon, 34 mOhm, $5.7139) at **194.3**, 1,410 in stock, multiple **12.63**.

**`get_weekly_intelligence_brief`** returned issue **`issue-00-genesis-baseline-2026-w52`**: headline *"Genesis Baseline: Authorized Tier-1 Semiconductor Pricing & Lifecycle Risk Across 12,863 Active Parts"*, a Day-1 baseline dated **December 23, 2026**, 248 manufacturers, 32 subverticals, 269.16M authorized units, 354 immediate EOL/LTB/NRND flags.

## Recorded defects and limits

- **Two population figures in one server.** The initialize instructions and the audit's pool label say **24,243** MPNs, and the 8 sector counts sum to 24,243; the weekly brief and the `lookup_mpn_benchmark` description still say **12,863** active parts (the December 23 genesis baseline). The lifecycle breakdown puts 23,480 parts in status Active.
- **Recall gap on common part numbers.** `lookup_mpn_benchmark` returned **0** results for **STM32F103C8T6**, and the BOM audit reported both STM32F103C8T6 and TPS62160DGKR unmatched against the 24,243-MPN pool.
- **The cost-per-spec matrix expects a subvertical slug.** Passing the sector slug `power-sic-igbt` silently answered under `sic-mosfet`; the response's `category` field shows what was actually used.
- **Stale sector slugs in the tool description.** `get_sector_benchmarks` describes `memory-storage`, `isolation-optoelectronics`, `rf-interface-timing` and `sensors-passives-protection`, while the live response returns `memory-nvm`, `isolation-sensing`, `timing-connectivity-rf` and `passives-interconnects`.
- **Free tier caps each call.** BOM audit quota is 5 MPNs per call and lookup returns up to 5 results; the Pro endpoint (`/api/mcp/pro`) takes OAuth 2.1 or a Bearer key.

## FAQ

### Is SemiBenchmark free to use?

There is a keyless free tier: `POST initialize` and all six tools answered with no Authorization header, the BOM audit accepted 5 MPNs and lookup returned up to 5 results. The initialize instructions label the caller `FREE`; higher limits and full matrices are on the Pro endpoint.

### What is a pricing quartile here?

For each sector or subvertical, the server returns p25, median and p75 of authorized Tier-1 pricing at 1,000+ units, plus stock depth. `get_sector_benchmarks` gave power-sic-igbt as $1.003 / $1.469 / $2.637 per part.

### What does the BOM audit flag?

Each line is matched to the pool and marked HEALTHY, ELEVATED or UNMATCHED, with the price delta against the subvertical median and the lifecycle status. IMZA120R020M1H came back ELEVATED for a +131.7% price delta; STM32F103C8T6 came back UNMATCHED.

### Which lifecycle statuses appear?

`get_eol_and_supply_alerts` returned seven: Active 23,480, Obsolete 315, New Product 234, Last Time Buy 105, End of Life 58, Discontinued 47 and NRND 4.

## Related guides

- [Electronics RFQ Agent MCP: RFQ-to-Quote ERP Automation](/hermes/mcp/servers/external/electronics-rfq-mcp)
- [UnitCostLab MCP - China to US Landed Cost Calculator](/hermes/mcp/servers/external/unitcostlab-landed-cost-mcp)
- [agent-bom MCP - The Blast Radius of an AI Supply Chain](/hermes/mcp/servers/external/agent-bom-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
