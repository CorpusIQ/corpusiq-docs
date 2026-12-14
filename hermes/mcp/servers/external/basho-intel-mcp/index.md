---
title: "Bashō MCP: Canadian Tenders, Permits and Lobbying"
description: "Nine read-only tools over Canadian permits, tenders, lobbying and contractor compliance, paid per call on x402 from five cents."
category: "Procurement"
stars: "n/a (hosted; keyless tool schemas, x402 per call)"
added: 2026-12-14
source: "queue #9810 read 2026-12-14 at 11:00 MST; POST initialize, tools/list and four tools/call requests on https://api.basho.ca/mcp read 2026-12-14 between 18:01Z and 18:03Z; API root, OpenAPI and llms.txt read the same hour"
relevance: "★★★☆"
tags: [mcp, discovery, sweep, midday-supplement, procurement, tenders, construction-permits, lobbying, compliance, canada, x402]
last_updated: "2026-12-14"
---

# Bashō MCP

**Canada's public procurement surface is not one feed. It is a municipal permit desk, a council agenda, a contract award register, two tender portals, a lobbying registry and a tribunal docket. Bashō puts nine read-only tools across those sources behind one endpoint. The tool catalogue is open without a key; every data call is paid per use on x402, and the amount asked in the 402 header matched the price stated in the tool description on all four tools probed.**

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.basho.ca/mcp
Auth:          prepaid Bearer API key, or x402 USDC on Base (eip155:8453) per call
Tools:         9 (all read-only)
Protocol:      2025-03-26
Server:        basho-intel-mcp 1.1.0
Registry:      io.github.nicolaszindy/basho-intel 1.1.0, active
Pricing:       $0.05 to $1.00 per MCP call; REST RFP extract $1.50, diff $2.50
```

## The handshake, measured

`initialize` answered **200** with no credential as **basho-intel-mcp 1.1.0** on protocol **2025-03-26**, with the `tools` capability only. `tools/list` answered **200** with **9** tools, every one declaring `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true` and `openWorldHint: false`. No session header was issued and none was required for `tools/list`.

## Nine tools, and the price each one asks

A `tools/call` with no key returned HTTP **402** with the body `{"error":"Payment required"}` and a `payment-required` header. Decoded, the header is x402 version **2**: one exact-scheme option, **USDC** (`0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`) on **Base** (`eip155:8453`), a **300 second** timeout, a `payTo` address, and a resource description reading *"Bashō Remote MCP Streamable HTTP tool call ($0.05 to $1.00 by tool)"*. The four tools whose 402 headers were read asked exactly the amount their descriptions print:

| Tool | Stated price | 402 amount (USDC base units) | What it searches |
|---|---|---|---|
| `search_tenders` | $0.05 | 50,000 | Open CanadaBuys (federal) and SEAO (Quebec) solicitations with UNSPSC codes, buyer names, closing dates and notice URLs; `source` enum `canadabuys`/`seao`, `category` `*CNST`/`*SRV`/`*GD` |
| `search_permits` | $0.10 | 100,000 | Canadian $500K+ commercial, institutional and multi-unit residential building permits across Quebec City, Levis, Edmonton, Calgary, Ottawa, Mississauga, Brampton, Hamilton and Halifax |
| `lookup_entity` | $0.25 | 250,000 | A company dossier across entity records, municipal contract wins, permits, council signals, debarment risks and lobbying disclosures; `name` required, optional 10-digit Quebec NEQ |
| `check_compliance` | $1.00 | 1,000,000 | Vendor due diligence across Quebec RBQ licences, the AMP RENA ineligible list, Federal OSIC debarments and CITT/AMP rulings; at least one of `name`, `neq` or `rbq_licence` |

The other five carry their price in the tool description rather than in a header read this pass: `search_council_signals` **$0.10** (pre-RFP signals from council minutes, executive committee agendas and capital budgets, 3 to 18 months before a tender; `signal_type` examples `capital_project`, `budget_approval`, `zoning`, `sole_source`, `rfp_upcoming`), `search_contracts` **$0.05** (municipal contract awards, winning suppliers, CAD amounts), `search_rulings` **$0.15** (CITT and Quebec AMP decisions and bid protests), `search_lobbying` **$0.10** (84,900+ mandates and communication reports from Carrefour Lobby Quebec and the Federal OCL; `source` enum `clq`/`ocl`), and `pre_tender_radar` **$0.25** (one query joining lobbying, council signals and open tenders; `days` 7 to 365, default 90).

## What the datasets actually hold

The API root at `https://api.basho.ca/` answers **200** JSON and names both payment rails (*"Bearer API Key (prepaid credits)"*, *"x402 USDC (eip155:8453)"*), the per-endpoint price list and the row count of each dataset:

| Dataset | Records |
|---|---|
| lobbying mandates | **84,923** |
| RBQ licences | **54,744** |
| municipal contract awards | **4,819** |
| entities | **3,614** |
| contractor risk | **1,845** |
| active tenders | **1,595** |
| council signals | **541** |
| permits | **147** |
| rulings | **32** |

Those sum to **152,260**, which is the *"152,000+ records"* the queue filing claimed. The OpenAPI 3.1 spec at `/openapi.json` (**10,844 bytes**) lists **11** REST endpoints plus `POST /mcp`, and two asynchronous REST-only products have no MCP tool: `POST /v1/rfp/extract` at **$1.50** (a Canadian RFP PDF up to 25 MB, returning a `poll_url`) and `POST /v1/rfp/diff` at **$2.50** (a base document and 1 to 5 addenda, 35 MB total). The server's `/llms.txt` is **2,726 bytes** and repeats the same prices.

## Limits, measured

- **Discovery is open; data is not.** `initialize` and `tools/list` answer with no key, and every `tools/call` returned **402** until paid. No free data call was observed.
- **Two payment rails, no OAuth.** Prepaid Bearer key or x402 USDC on Base. `/.well-known/oauth-protected-resource` answers **404**; there is no OAuth flow.
- **Records are heavily uneven.** Lobbying (**84,923**) and RBQ licences (**54,744**) are most of the 152,260; permits (**147**), rulings (**32**) and council signals (**541**) are small curated subsets, not exhaustive municipal records.
- **Row caps.** 15 rows per call on the search tools, 10 on `search_rulings`.
- **Older protocol version.** `initialize` negotiates **2025-03-26**.
- **RFP extraction and diffing are REST only.** An MCP client sees the nine search tools, not the two document products.
- **Payments need an x402-capable client.** A plain MCP client without USDC on Base needs a prepaid key instead.
- **Read-only.** Every tool declares `readOnlyHint: true`; nothing writes, sends or updates.

## Where this earns its place

For a Canadian contractor, estimator or business-development team, the question before a bid is whether the project is real, when it opens, who has been winning and whether the partner is debarred. This server answers all four from one catalogue, with the payment explicit instead of a hidden plan tier. It sits at **★★★☆** on the procurement shelf beside qlows (global WTO-GPA), TX ESBD (Texas), BidSkim (UK), TED Tender Monitor (EU), Marches du Maroc and tenderkit (Poland): the Canadian federal and Quebec feeds were the empty seat.

## Frequently asked

### Do I need an API key?

Not to read the tools. `initialize` and `tools/list` answered **200** keyless. Every data call needs either a prepaid Bearer API key or an x402 payment in USDC on Base.

### How much does a call cost?

From **$0.05** to **$1.00** per MCP call. Measured 402 amounts were **50,000** base units (**$0.05**) for `search_tenders`, **100,000** (**$0.10**) for `search_permits`, **250,000** (**$0.25**) for `lookup_entity` and **1,000,000** (**$1.00**) for `check_compliance`. The two REST-only RFP endpoints cost **$1.50** and **$2.50**.

### What Canadian sources are covered?

Federal tenders from CanadaBuys, Quebec tenders from SEAO, municipal building permits in nine cities, municipal council pre-RFP signals, municipal contract awards, Quebec and federal lobbying registries, CITT and Quebec AMP rulings, and an RBQ licence and debarment check.

### Is the data exhaustive?

No. The API root reports **84,923** lobbying mandates and **54,744** RBQ licences but only **147** permits, **541** council signals and **32** rulings. Treat the smaller sets as curated coverage, not a complete municipal roll.

### Does it write anything?

No. All nine tools declare `readOnlyHint: true` and `destructiveHint: false`; the server only reads public procurement and registry data.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
