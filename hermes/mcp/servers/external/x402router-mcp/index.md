---
title: "x402Router MCP - Swap Router and x402 Data Oracles"
description: "Twelve tools: an eight-DEX swap quote router and eight pay-per-call data oracles, each with a free preview, from Spanish electricity to Euribor."
category: "Data & Analytics"
stars: "mcp.so submission #10323, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10323 (x402router-mcp, December 20, 2026 night sweep); https://x402router.com/mcp initialized, listed and driven on 2026-12-20 including seven tools/call requests; registry record com.x402router/mcp 1.0.0 published 2026-12-18T12:08:07Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, x402, spain, electricity, euribor, fuel, llm-pricing, swap, remote]
last_updated: "2026-12-20"
---

# x402Router MCP - Swap Router and x402 Data Oracles

**Twelve tools on one remote endpoint: an eight-DEX non-custodial swap quote router, four free tools, and eight pay-per-call data oracles that each answer a free preview from Spanish electricity prices to ECB Euribor rates.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://x402router.com/mcp
Auth:          None for 4 free tools; x402 USDC payment for 8 (free preview with preview=true)
Tools:         12 (4 free, 8 x402)
Registry:      com.x402router/mcp 1.0.0 isLatest (server reports 50.0.0)
Category:      Data & Analytics
Repo:          github.com/vance-engine/x402router-mcp, MIT
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `com.x402router/mcp` version **50.0.0**, titled "x402Router: Safe-Swap & Base USDC x402 Oracles". `tools/list` answered **HTTP 200** with **12** tools.

Four are marked FREE: `safe_swap_quote`, `safe_swap_build`, `get_free_crypto_live_signal` and `get_x402_oracle_catalog`. Eight are x402-priced and carry `preview: true` for a rate-limited free trial: `x402_safe_swap_audit` ($0.005), `x402_spain_energy_pvpc` ($0.003), `x402_eu_euribor_rates` ($0.003), `x402_spain_fuel_nearest` ($0.004), `x402_spain_boe_grants` ($0.004), `x402_llm_cloud_pricing` ($0.003), `x402_crypto_regime_alpha` ($0.005) and `x402_mcp_agent_readiness` ($0.004).

Without a preview flag a paid oracle answered with the requirement sentence: "PAYMENT-SIGNATURE (x402 v2 EIP-3009) or X-PAYMENT-TX-HASH ($0.003 USDC on Base, Arbitrum, Polygon, or Solana) required. Append ?preview=1 for a free rate-limited trial." The catalog tool states settlement on eip155:8453 with USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`, plus accepted networks Arbitrum, Polygon and Solana.

The official MCP registry carries **com.x402router/mcp 1.0.0** `isLatest`, published **2026-12-18T12:08:07Z**, with a streamable-http remote on the same endpoint; the repository is **MIT** and was created on 2026-12-18.

## Driven: the free tools

- `get_free_crypto_live_signal` returned live mid prices from Hyperliquid and the swap hooks: BTC **46,437.50**, ETH **1,548.35**, SOL **59.6085** and HYPE **66.0095**.
- `get_x402_oracle_catalog` returned **12,798** characters: x402 version 2, solver settlement networks, the pay-to addresses and the full paid endpoint list.
- `safe_swap_quote` for 10 USDC to WETH on Base returned 13,549 characters: `status: OK`, `tokenSecurity.safetyScore` **100** with verdict CANONICAL_TRUSTED_ASSET and `isHoneypot: false`, `auditedRouterShield: VERIFIED_ALLOWLIST_ONLY`, and an integrator fee tier M2M_AGENT_10BPS (10 bps, 0.1%) with LI.FI integrator id `matt-vans`.

## Driven: previews of the paid oracles

Each preview returned `status: FREE_TRIAL_PREVIEW` and a `remainingPreviewsThisHour` counter, which read 9 on the first preview and 8 on the next.

| Oracle | Preview result |
|---|---|
| `x402_spain_energy_pvpc` | Red Electrica PVPC 2.0TD prices for **2026-12-20**: mean **0.1067 EUR/kWh**, minimum **0.07323** at 09:00 CET, maximum **0.20052** at 21:00 CET, recommended 4-hour window 09:00 to 12:00; a washing machine cycle costs **0.132 EUR** off-peak against **0.361 EUR** at peak and a 15 kWh home EV charge **1.10** against **3.01** |
| `x402_eu_euribor_rates` | 12M **3.314%**, 6M **3.379%**, 3M **3.459%**, reference period **2026-11**; the mortgage simulator on 200,000 EUR at 25 years with a 65 bps spread returned a 3.964% effective annual rate, **1,051.70 EUR** a month, **660.67 EUR** first-month interest and **115,510.67 EUR** total interest (660.67 re-checks as 200,000 x 0.03964 / 12) |
| `x402_spain_fuel_nearest` | **11,573** MITECO stations, national g95 mean **1.434 EUR/litre**; near the Madrid default point the cheapest match was **1.219 EUR/litre** (PLENERGY, Villaverde, 7.78 km), a **11.82 EUR** saving on a 55-litre tank |
| `x402_mcp_agent_readiness` | **corpusiq.io** scored **65 / 100, grade B**, `botFriendlyEdge: true`; the first checks passed `llms_txt` (/llms.txt, HTTP 200, 20 points) and `well_known_mcp` (/.well-known/mcp.json, HTTP 200, 20 points) |

The other four paid oracles (`x402_safe_swap_audit`, `x402_spain_boe_grants`, `x402_llm_cloud_pricing`, `x402_crypto_regime_alpha`) were listed and priced but not previewed in this pass.

## Limits, measured

- The free preview is IP-rate-limited by the server's own counter: `remainingPreviewsThisHour` read 9 and then 8 across two previews.
- The swap side returns quotes and ready-to-sign transaction calldata; `safe_swap_build` was listed but not driven here because it needs a wallet address and a chain decision. The router lists eight venues: 0x v2, 1inch v6.1, KyberSwap, LI.FI, Relay, OpenOcean, Odos and Jupiter Pro.
- One server, two jobs: a crypto swap router and a set of public-data oracles. A caller looking only for Spanish electricity or Euribor rates should ignore the swap tools.
- The registry record (1.0.0) does not track the server's own release number (50.0.0).
- The oracle data is third-party (REE, ECB, MITECO, BOE) and each response carries its source field; quote the data date.

## Where this earns its place

The catalog carries x402-priced data tools already, among them [ATLAS MCP](/hermes/mcp/servers/external/atlas-data-qa-mcp/) and [EducatedBets MCP](/hermes/mcp/servers/external/educatedbets-mcp/), but no oracle for European household and mortgage inputs. A Spanish electricity price curve, the ECB Euribor set with a mortgage calculator, 11,573 fuel stations and BOE grant notices in one place, each with a free preview, is a new surface for operators working in Spain or the euro zone.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-20 at https://x402router.com/mcp; `serverInfo` `com.x402router/mcp` 50.0.0, protocol 2025-06-18, **12** tools.
- 7 `tools/call` requests answered **HTTP 200**: 3 free tools, 1 unpaid oracle challenge, and 4 previews; figures quoted above.
- Official MCP Registry search `x402router`: `com.x402router/mcp` 1.0.0, published 2026-12-18T12:08:07Z, remote streamable-http.
- No account was created; no payment was made.

## Frequently asked

### Do the data oracles require payment?
Each x402 oracle accepted `preview: true` for a free IP-rate-limited preview; without it, the response asks for x402 USDC payment of $0.003 to $0.005 on Base, Arbitrum, Polygon or Solana.

### Which oracles are free without a preview?
`safe_swap_quote`, `safe_swap_build`, `get_free_crypto_live_signal` and `get_x402_oracle_catalog`.

### What did the Euribor oracle report?
12M Euribor at 3.314%, 6M at 3.379% and 3M at 3.459% for reference period 2026-11, with a 200,000 EUR 25-year mortgage simulated at 1,051.70 EUR a month.

### What does the readiness oracle say about corpusiq.io?
It scored 65 out of 100, grade B, with botFriendlyEdge true; llms.txt and .well-known/mcp.json both answered 200 and scored 20 points each.

### Is the swap router custodial?
The catalog states it is non-custodial, allowlist-only for audited routers and pre-screens tokens with GoPlus; the quote shown here carried a 10 bps integrator fee tier.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Night)](/hermes/mcp/sweeps/sweep-december20-2026-night)
- [ATLAS MCP - CSV Pre-Import QA and Email Verification](/hermes/mcp/servers/external/atlas-data-qa-mcp/)
- [EducatedBets MCP - Sports Leans With a Public Track Record](/hermes/mcp/servers/external/educatedbets-mcp/)
