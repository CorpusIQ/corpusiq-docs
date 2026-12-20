---
title: "UnitCostLab MCP - China to US Landed Cost Calculator"
description: "One HTSUS-quoted tool prices China and Hong Kong to US landed cost, Section 301 and 232 duties, freight and margin at $0.12 a call."
category: "Business Operations / Trade"
stars: "mcp.so submission #10282, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10282 (UnitCostLab, December 20, 2026 night sweep, lead of a 38-filing fleet); https://api.unitcostlab.com/mcp/cn-us-landed-cost initialized and listed keyless on 2026-12-20; tools/call 401 with WWW-Authenticate resource_metadata; PRM 200; https://api.unitcostlab.com/openapi/cn-us-landed-cost.json read the same day; registry record com.unitcostlab.api/cn-us-landed-cost 1.6.1 published 2026-12-20T08:53:20Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, trade, customs, tariff, landed-cost, hts, china, us-imports, oauth, paid]
last_updated: "2026-12-20"
---

# UnitCostLab MCP - China to US Landed Cost Calculator

**One remote tool prices a China or Hong Kong import into the United States: HTSUS MFN duty, Section 301 and Section 232 layers, CBP MPF and HMF fees, freight comparison and margin math, at $0.12 per valid call.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.unitcostlab.com/mcp/cn-us-landed-cost
Auth:          OAuth 2.1 or bearer API key (tools/call 401; initialize and tools/list keyless)
Tools:         1 (calculate_cn_us_landed_cost)
Registry:      com.unitcostlab.api/cn-us-landed-cost 1.6.1 isLatest (server reports 1.7.0)
Category:      Business Operations / Trade
Price:         $0.12 per valid result (12 credits); $0.00 on validation, auth or upstream errors
```

## The handshake, measured

`initialize` answered **HTTP 200** on protocol **2025-06-18** as `unitcostlab-cn-us-landed-cost` version **1.7.0**. The instructions name the scope: China and Hong Kong to US landed cost, 2026 HTSUS MFN plus Section 301 (9903.05.31) and Section 232 duties, CBP MPF and HMF, air or ocean freight, and a boundary: "Dated USITC estimate; confirm final entry with a licensed broker."

`tools/list` answered **HTTP 200** with **1** tool, `calculate_cn_us_landed_cost`, annotated `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`.

A `tools/call` without a credential answered **HTTP 401** with the header `WWW-Authenticate: Bearer resource_metadata="https://api.unitcostlab.com/.well-known/oauth-protected-resource/mcp/cn-us-landed-cost"` and a JSON body: `AUTH_REQUIRED`, asking for a bearer authorization header or OAuth 2.1 authorization to execute tools, and noting that `initialize` and `tools/list` are publicly discoverable.

The protected-resource document answered **HTTP 200** at the `/mcp`-suffixed route and at the bare route: `resource` https://api.unitcostlab.com/mcp/cn-us-landed-cost, `authorization_servers` https://api.unitcostlab.com, `bearer_methods_supported` ["header"], `scopes_supported` ["mcp:tools"], `resource_documentation` https://api.unitcostlab.com/docs. The vendor also publishes **OpenAPI 3.1** at https://api.unitcostlab.com/openapi/cn-us-landed-cost.json (version 1.7.0).

The official MCP registry carries **com.unitcostlab.api/cn-us-landed-cost 1.6.1**, published **2026-12-20T08:53:20Z**; six versions landed between 2026-12-19T17:41Z and that record, and the endpoint reports 1.7.0, so the record lags the server by one minor version.

## The tool: inputs and modes

`calculate_cn_us_landed_cost` asks for:

- `hts_code` (6 to 16 characters, a 10-digit HTSUS code preferred) or `product_description` (2 to 400 characters, English or common Chinese sourcing terms);
- `origin_country` CN or HK (default CN) and `destination_country` US (fixed);
- `unit_fob_usd` (number, or a factory CSV/TSV with freight bids) and `quantity` (1 to 10,000,000);
- `shipping_mode` express_air, air_freight, ocean_lcl or ocean_fcl (default express_air), plus optional `freight_usd`, `freight_quotes_usd` per mode and `broker_csv` for government charge ceilings.

The OpenAPI description says the call returns an itemised per-unit landed cost, the duty stack, a freight comparison, margin and maximum-FOB math, `meta.quote_status`, and AD/CVD and UFLPA warnings. The instructions add the pricing rule: 12 credits ($0.12) per valid result and nothing on errors.

## Limits, measured

- Documented tier: `initialize` and `tools/list` answered keyless, but no call returned a priced result without a credential, so no landed-cost arithmetic was reproduced in this pass.
- US destination only, CN or HK origin only.
- One tool per endpoint: the vendor's 38 MCP servers are separate paths under the same host, one tool each (see the fleet note below).
- The registry record (1.6.1) trails the reported server version (1.7.0).
- The vendor's own boundary: a dated USITC estimate, not a customs ruling; confirm with a licensed broker.

## Where this earns its place

The catalog has US-duty lookups already: [Tariff Monitor MCP](/hermes/mcp/servers/external/tariff-monitor-mcp/) (a free local npm server over 19,856 HTS lines that stacks MFN, Section 301 and 232 and prices exposure) and [DutyKit MCP](/hermes/mcp/servers/external/dutykit-mcp/) (a pre-action compliance gate). UnitCostLab is the first entry that turns the tariff stack into an all-in landed-cost calculator: freight mode comparison, CBP MPF and HMF charges, per-unit margin and the reverse maximum-FOB ceiling, from a single call.

## The 38-filing fleet, dispositioned

The same author filed **38** servers in one batch (**#10282 to #10319**), each a single tool on `https://api.unitcostlab.com/mcp/<slug>` at $0.12 per call with the same OAuth metadata. One was catalogued (this landed-cost calculator). The other **37** are held as one fleet, with the shelves named: trade and sourcing (packaging-fee-cliff, max-fob-reverse-calc, wholesale-1688-moq-margin-room, customs-bol-budget-probe, overseas-pain-to-sourcing-brief, china-supplier-audit), US compliance (us-compliance-guard, cert-lab-verify, us-job-posting-compliance, promo-price-compliance, app-sdk-privacy-diff, food-allergen-recall-qa, vehicle-recall-complaint-roi), entity and KYB (entity-domain-consistency, eu-global-entity-kyb-graph), web and catalogue diffing (shopify-catalog-diff, saas-pricing-diff, ad-landing-drift, brand-channel-price-gap, unit-price-normalize, citation-freshness-check, local-hours-holiday-check, local-review-inflection), jobs (job-board-verify, app-market-review-triage), SEO (serp-intent-overlap, cross-platform-topic-echo, ai-site-readiness-audit), developer tooling (oss-package-health-audit, oss-major-upgrade-risk, academic-citation-integrity), and niche verticals (place-dedupe-increment, collectible-bid-grading-suite, music-catalog-split-audit, outdoor-event-weather-guard, tutorial-faq-gap-falsifier, return-vs-rewrite-triage).

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-20 at https://api.unitcostlab.com/mcp/cn-us-landed-cost; `serverInfo` `unitcostlab-cn-us-landed-cost` 1.7.0, protocol 2025-06-18, **1** tool.
- `tools/call` without a credential: **HTTP 401**, `WWW-Authenticate` with `resource_metadata`, body `AUTH_REQUIRED`.
- PRM: **HTTP 200** at the `/mcp`-suffixed and bare routes; OpenAPI 3.1: **HTTP 200** at /openapi/cn-us-landed-cost.json.
- Official MCP Registry search `cn-us-landed-cost`: `com.unitcostlab.api/cn-us-landed-cost` 1.6.1, published 2026-12-20T08:53:20Z, status active.
- No account was created; no OAuth sign-in was started; no payment was made.

## Frequently asked

### Can I call UnitCostLab without an account?
`initialize` and `tools/list` answer keyless. `tools/call` returns 401 with a protected-resource pointer, so a call needs an OAuth 2.1 token or a bearer API key.

### What does one call cost?
12 credits, quoted as $0.12 per valid result, with nothing charged on validation, auth or upstream errors, per the tool instructions and the OpenAPI description.

### What does the tool need from me?
`unit_fob_usd` and `quantity` plus an `hts_code` or a `product_description`; shipping mode and freight quotes are optional inputs that widen the comparison.

### Does it cover anything beyond duty?
The tool description names the duty stack (HTSUS MFN, Section 301, Section 232, exclusions), CBP MPF and HMF fees, express, air and ocean freight quotes, margin and maximum-FOB math, plus AD/CVD and UFLPA warnings.

### Is the estimate a customs ruling?
No. The instructions call it a dated USITC estimate and ask the user to confirm the final entry with a licensed customs broker.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Night)](/hermes/mcp/sweeps/sweep-december20-2026-night)
- [Tariff Monitor MCP - Stacked US Import Duty by HTS Code](/hermes/mcp/servers/external/tariff-monitor-mcp/)
- [DutyKit MCP - The Compliance Gate Before an Agent Acts](/hermes/mcp/servers/external/dutykit-mcp/)
