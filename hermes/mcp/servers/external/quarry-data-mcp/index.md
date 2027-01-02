---
title: "Quarry Data MCP - S&P 500 and GPU Pricing, Pay per Call"
description: "Thirteen tools for S&P 500 point-in-time constituents, SEC EDGAR filings and GPU rental prices, paid per call via x402."
category: "Finance & Commerce"
stars: "listing via mcpservers.org, December 17, 2026"
added: 2026-12-17
source: "mcpservers.org /sitemaps/servers/17.xml (December 17, 2026 midday sweep); https://quarry-data-api.netlify.app/mcp answered initialize 200 keylessly on 2026-12-17; the REST root and a sample GET were read the same day; not found in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, finance, sp500, sec-edgar, gpu-pricing, x402, usdc]
last_updated: "2026-12-17"
---

# Quarry Data API MCP

**Pay-per-call public datasets for finance and AI infrastructure: S&P 500 point-in-time constituents and change history, SEC EDGAR profiles, filings and XBRL facts, and a GPU cloud rental price benchmark. The catalogue is free; each data call is a fraction of a cent to two cents, settled in USDC on Base through x402.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://quarry-data-api.netlify.app/mcp
Auth:          x402 v2 payment per call (USDC on Base); ping and list_endpoints are free
Tools:         13 (11 paid, 2 free)
Registry:      no record found in the Official MCP Registry
Category:      Finance & Commerce / Data
```

## The handshake, measured

A keyless `initialize` at `https://quarry-data-api.netlify.app/mcp` answered **HTTP 200** on protocol **2025-06-18** as `quarry-data-mcp` version **1.0.0**, `tools` capability with `listChanged: true` and no instructions string.

`tools/list` answered **HTTP 200** with **13** tools. `ping` returned `pong` with `service: "Quarry Data API"` and a UTC timestamp. `list_endpoints` returned the whole price list: `service` Quarry Data API, `version` 1.0.0, and the payment block: protocol **x402**, `x402_version` 2, `scheme` exact, `network` USDC on Base, with the note that paid MCP tools return a PaymentRequired payload when called without payment.

## Thirteen tools and their prices

| Tool | Price | What it answers |
|---|---|---|
| `sp500_constituents` | $0.01 | S&P 500 index members as of a date (ticker, name, sector, sub-industry, headquarters, CIK, date added) |
| `sp500_changes` | $0.01 | Historical S&P 500 additions and removals from the public change log, with effective date and reason |
| `sp500_company` | $0.01 | One company by ticker (current or former) or partial name |
| `sec_company` | $0.01 | SEC EDGAR company profile by 10-digit CIK or ticker: legal name, SIC code, exchange |
| `sec_filings` | $0.02 | SEC EDGAR filing history by CIK or ticker, filterable by form type, since date and page |
| `sec_facts` | $0.02 | SEC EDGAR XBRL company facts by tag (for example Revenues), unit and limit |
| `sec_8k_events` | $0.02 | Recent Form 8-K current-report events across companies or one company |
| `gpu_prices` | $0.01 | GPU cloud rental prices across providers (H100, A100, L40S, RTX 4090, B200 and more) |
| `gpu_history` | $0.01 | Historical daily GPU rental price history for a model or provider |
| `gpu_stats` | $0.01 | Summary statistics for the GPU pricing dataset: offers, models, providers, min, max and median |
| `sp500_pack` | $19.00 | S&P 500 point-in-time reference pack: four CSV exports in one bundle |
| `ping` | Free | Health check - returns `pong` |
| `list_endpoints` | Free | Every endpoint, tool, price and parameter |

## The payment handshake, measured

Calling the paid tool `sp500_constituents` without payment returned **HTTP 200** with an x402 v2 `PaymentRequired` body inside the tool result: `x402Version: 2`, `error: "Payment required to access this tool"`, and one `accepts` entry: `scheme: "exact"`, `network: "eip155:8453"` (Base), `amount: "10000"`, asset `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913` (USD Coin, version 2), `payTo: 0x513f48bF141f81850539B8E407c57Ef03EF72723`, `maxTimeoutSeconds: 300`. A `bazaar` extension repeats the tool's input schema and a sample response.

The REST route behaves the same. `GET https://quarry-data-api.netlify.app/v1/sp500/constituents?date=2026-12-15` answered **HTTP 402** with a `payment-required` header (base64 JSON, 10000 atomic USDC units for this call) and the body `{"error":"Payment required"}`. The REST root at `https://quarry-data-api.netlify.app/` is a **15,133-byte** JSON manifest naming the facilitator `https://facilitator.payai.network`, the asset and the pack purchase links.

## Pricing and limits, measured

- **Unit prices:** $0.01 or $0.02 per call, stated in every tool description and returned in the `list_endpoints` payload; the pack is $19.00 one-time.
- **Settlement:** x402 v2, `exact` scheme, USDC on Base (chain id 8453); the server returns the 402 challenge unpaid and expects a `PAYMENT-SIGNATURE` header.
- **Two free tools:** `ping` and `list_endpoints` need no payment.
- **No registry record:** searches of the Official MCP Registry for `quarry-data` and `quarrydata` returned zero entries.
- **Public data only:** the vendor describes the datasets as public data with no personal data.
- **Pay route:** the pack can also be bought at `https://quarry-data-api.netlify.app/go/pack` (PayPal link on the manifest).

## Where this earns its place

Financial-data surfaces in this catalog are mostly free-tier or key-gated; [StockDatum MCP](/hermes/mcp/servers/external/stockdatum-mcp) (SEC filings, free with an API key) and the x402 pay-per-call shelf are the nearest precedents. Quarry Data is the first pay-per-call market dataset bundle: **point-in-time** S&P 500 constituents with a change history, plus a GPU cloud rental price history, each priced per call at one or two cents in USDC and readable keylessly through `list_endpoints`.

## Frequently asked

### Do I need a wallet to use the MCP server?

For the two free tools, no. Every paid tool returns an x402 v2 PaymentRequired payload quoting USDC on Base; an x402-capable client pays from a funded wallet and retries with a payment signature.

### What does S&P 500 point-in-time mean?

`sp500_constituents` takes a date and returns the index members as of that date, with the date each was added; `sp500_changes` gives the additions and removals log with effective dates and reasons.

### How much does a call cost?

$0.01 for `sp500_constituents`, `sp500_changes`, `sp500_company`, `sec_company`, `gpu_prices`, `gpu_history` and `gpu_stats`; $0.02 for `sec_filings`, `sec_facts` and `sec_8k_events`; $19.00 for the `sp500_pack`; `ping` and `list_endpoints` are free.

### Is the MCP server in the official registry?

No record was found. Searches of the Official MCP Registry for Quarry Data returned zero entries on December 17, 2026; the tools/list response is the source of truth for the tool list.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [StockDatum MCP - SEC Filings, Free With an API Key](/hermes/mcp/servers/external/stockdatum-mcp)
- [MCP Server Discovery - December 17, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december17-2026-midday)
