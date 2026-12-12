---
title: "Van Born Labs Data Tools MCP: 51 Tools Priced Per Call"
description: "Web, SEO, market and crypto data behind one keyless endpoint where the only free call is the price list, and every data call returns an x402 payment challenge naming its amount in USDC."
category: "Commerce & Product Data"
stars: "n/a (hosted; keyless discovery, pay-per-call)"
added: 2026-12-11
source: "chatmcp/mcpso filing #9578 of 2026-12-11T22:07:13Z; POST initialize, tools/list and six tools/call requests on https://vanbornlabs.com/mcp read 2026-12-11 between 23:44Z and 23:58Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, pay-per-call, x402, usdc, seo, geo, market-data, keyless, remote-mcp]
last_updated: "2026-12-11"
---

# Van Born Labs Data Tools MCP

**Agent payments become a pricing question the moment a tool is honest about being paid.** Van Born Labs publishes 51 data tools with a fixed price each, in cents, and refuses every one of them until an x402 payment arrives. The refusal is the interesting part: it is a machine-readable invoice, returned inside an HTTP 200 tool result, naming the amount, the token, the chain and the address. Nothing is charged by surprise, and nothing is guessed.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://vanbornlabs.com/mcp
Auth:          none to connect; each data call needs an x402 payment
Tools:         52 listed, 51 priced, list_prices free
Protocol:      2025-06-18
Server:        vanbornlabs 1.0.0
Payment:       x402 v2, USDC on Base (eip155:8453) or Solana mainnet
```

## The handshake, measured

`initialize` answered **200** with no credential as **vanbornlabs 1.0.0** on protocol **2025-06-18**. `tools/list` returned **52** tools. The list prices itself: `list_prices` is the one tool that returns content without payment.

## The price list, as it returns

`list_prices` answered with **51** rows. The shape is a tool name, a title and a price in USD:

| Tool | Price | What it sells |
|---|---|---|
| `redirect_chain` | $0.003 | Redirect chain with status and Location per hop |
| `dns_lookup` | $0.003 | A, AAAA, MX, NS, TXT, CNAME, CAA and SOA records |
| `page_to_markdown` | $0.005 | Page fetched and converted to clean Markdown |
| `page_metadata` | $0.005 | Title, canonical, Open Graph, JSON-LD types, H1s |
| `email_validate` | $0.01 | Syntax, MX, SPF and DMARC, typo suggestion, verdict |
| `ai_readiness` | $0.01 | GEO check: robots rules for 21 AI bots, llms.txt, JSON-LD, score |
| `seo_audit` | $0.05 | Technical SEO audit with a site score and prioritised issues |
| `hiring_signals` | $0.05 | Hiring intent by department, location and seniority |
| `website_compliance_audit` | $0.10 | Real-browser pass for pixels, session replay and consent |
| `token_deep_scan_batch` | $0.15 | Up to 10 tokens in one paid call |

The rest of the ladder sits between: App Store search and charts, Google Trends now, Google Ads Transparency, YouTube comments, Shopify and WooCommerce catalogue snapshots with a diff against the previous snapshot, ATS job listings, Merchant Center feed checking, email deliverability DNS, WHOIS, TLS inspection, OFAC screening, and a crypto safety set from token and wallet checks to liquidation maps.

## The refusal, measured

Three data tools were called and all three returned the same envelope at the transport with `isError: true` in the result:

```json
{"x402Version": 2, "error": "Payment required to access this tool",
 "resource": {"url": "https://vanbornlabs.com/mcp?tool=ai_readiness",
              "description": "AI Search Readiness (GEO) Check...",
              "tags": ["geo", "ai-search", "llms-txt", "seo", "robots-txt"]},
 "accepts": [{"scheme": "exact", "network": "eip155:8453",
              "amount": "10000", "asset": "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913",
              "payTo": "0x890c6Ce32c638300DaEF35604B4e7Eba2e16A2De",
              "maxTimeoutSeconds": 120, "extra": {"name": "USD Coin", "version": "2"}},
             {"scheme": "exact", "network": "solana:5eykt4UsFv8P8NJdTREpY1vzqKqZKvdp",
              "amount": "5000", "asset": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"}]}
```

Read it as an invoice. `amount` is in the token's smallest unit, so `10000` at six decimals on USDC is **$0.01**, matching the price list; `seo_audit` and `page_to_markdown` returned `5000`, **$0.005**. Two payment rails are offered side by side, Base and Solana, with the asset contract and the receiving address named in full. `maxTimeoutSeconds: 120` is the window the quote stays valid.

This is the catalog's cleanest example of how a paid tool should refuse: HTTP **200**, a structured body, the human description of what was bought, and no ambiguity about what the agent is being asked to sign.

## What it is and is not

It is a price table and a payment contract, both verified. It is not a working guide to the data: no data tool was paid for and none returned a result, so nothing here should be read as a measurement of audit quality. Two facts matter for anyone integrating it anyway. First, the free `list_prices` call means an agent can decide whether a call is worth its price before spending anything, which is the whole point of a per-call model. Second, the tool descriptions are unusually specific about what each call returns, so the purchase decision can be made from the catalogue rather than by trial.

## Where this fits

The SEO and GEO tools are on our own beat: `ai_readiness` checks robots rules for 21 AI crawlers plus llms.txt and JSON-LD, which is the same question our AEO work asks, and `seo_audit` bundles TTFB, redirects, headings, alt text and broken links into one scored report. At five cents a page, a sweep of a competitor set costs less than a coffee. The Shopify and WooCommerce snapshot-plus-diff pair is the more interesting business pattern: a store's catalogue captured, then diffed, which is competitive pricing intelligence as a two-call primitive.

## Limits

Every data tool requires an x402 payment in USDC; there is no free tier, no key, and no monthly plan on this endpoint. The price list is public, the data is not. Nothing in the catalogue is resellable without paying per call, and the paid crypto safety tools are a separate universe from the web and SEO set. Payment amounts are quoted in the smallest unit and must be converted correctly before an agent signs; at a hundredth of a dollar a call, that conversion is the easiest place to be wrong by a factor of a thousand.
