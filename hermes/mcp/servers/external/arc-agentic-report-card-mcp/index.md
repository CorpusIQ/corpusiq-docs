---
title: "ARC MCP - Agent Commerce Checkout Reachability"
description: "A neutral, dated record of which online stores AI agents can actually buy from, with readiness checks, fix lists and monitoring for e-commerce teams."
category: Commerce & E-Commerce
stars: n/a (new listing)
added: 2026-10-13
source: "mcp.so feed + official MCP registry (ai.arcreport/mcp; October 13, 2026 evening sweep)"
relevance: ★★★
tags: [agentic-commerce, checkout, agent-readiness, ecommerce, ucp, keyless, remote-mcp]
last_updated: "2026-12-30"
---

# ARC Agentic Report Card MCP

**Hosted MCP service (Streamable HTTP, keyless for reads)** - ARC, the Agentic Report Card, is a free and neutral record of which online stores AI agents can actually buy from, with dated evidence, plus readiness testing and fix lists for the stores themselves.

```
Server type: Remote (Streamable HTTP), hosted service at arcreport.ai
Auth: None for the record reads and checkout reporting (vendor stated, keyless)
Connectors: https://www.arcreport.ai/api/mcp (store checks, 8 tools) and https://www.arcreport.ai/api/ask (public index, 27 tools)
Registry: ai.arcreport/mcp and ai.arcreport/ask (official MCP Registry)
Pricing: Free; the underlying dataset is open (CC-BY-4.0) at arcreport.ai/data
Built by: ARC (arcreport.ai)
Listing: mcp.so feed, October 13, 2026 evening sweep
```

## Why This Matters for Operators

Agent commerce turns "can a customer check out on my store" into "can an agent check out on my store", and that question is about to sit in front of every product conversation an assistant has. ARC keeps the checkable record: which stores support machine checkout, which protocols they speak, when the last verification ran, and which checks are failing.

For an e-commerce team the useful half is the second one. The readiness checks and the fix list turn "agents may not be able to buy from us" into a work queue: product data, checkout surface, protocol support. The weekly rundown and the dated change lists keep the answer current instead of being a one-time audit.

## Tools & Capabilities

Store checks connector (`/api/mcp`, 8 tools):

| Tool | Purpose |
|---|---|
| check_store | Check whether an AI agent can reach checkout on a store, with dated evidence |
| find_stores | Find stores where a saved check shows an agent can reach checkout; filter by platform, protocol, category, min_grade or in_product_data |
| can_agent_checkout | Saved plain-HTTP checkout-link check for any public store URL |
| google_checkout_readiness | Saved public Google agentic checkout readiness checks for a store |
| product_data_check | Latest saved product data and return/shipping policy check for one store |
| get_store_hub | A store card by host: saved measurements and brand-claim ownership metadata |
| report_checkout | Report how far one agent got at one store, as dated community evidence |
| weekly_rundown | What changed this week across ARC's Store Ledger, as totals per change kind |

Public index connector (`/api/ask`, 27 tools):

| Tool | Purpose |
|---|---|
| before_checkout | Decide whether a store's checkout has current evidence before an agent tries it |
| why_blocked_and_fix | Diagnose why an agent cannot reach checkout at a store, with the recorded fix |
| find_stores | Pick stores for a product need where a saved check shows an agent reached checkout |
| find_agent_ready_stores | Every store whose saved check returned a checkout link in the last 30 days, with grade and freshness |
| store_record | Cite what ARC published about one store: verdict, dated readings and fix |
| store_card | A store's public card: badge, platform, claim links and any brand statement |
| compare | Choose between 2 to 10 named stores: the one where an agent is most likely to reach checkout |
| guide | Advise a store operator on its stage and the next 3 steps |
| precheck / precheck_bulk | The full saved precheck record for one store, or one record each for a list of up to 100 domains |
| can_agent_checkout | Inspect the agent-catalog HTTP lane alone for one URL: catalog, product, checkout link, UCP profile, blocks and one fix |
| ask_arc | Answer a free-text question about AI agent checkout, or look up a brand on the ARC Index |
| agent_commerce_adoption | Count agent commerce adoption across ARC's sample, by category and commerce platform |
| product_data_check | Saved product data and return and shipping policy check for one store |
| google_checkout_readiness | Pre-check one store against Google's agentic checkout from saved public evidence |
| get_agent_facts / list_category_agent_facts | Typed agent facts for one page or store, or for every store in a category |
| dataset_info | Download links for ARC's latest open dataset snapshot (CSV and Parquet) |
| protocol_matrix | Store support per agentic commerce protocol (UCP, ACP, PAP, WebMCP, MCP, agent payments) |
| agent_leaderboard / submit_leaderboard_run | Rank shopping agents on ARC's open leaderboard; submit your agent's run against ARC-100 v1 |
| validate_ucp_profile | Validate a UCP business profile against the published JSON Schema and spec rules |
| get_benchmark | ARC Agent Shopping Index pilot results (3 AI models called through the OpenRouter API) |
| generate_fixes | Draft starter files and snippets for the failed Agent Readiness Grade audits of one store |
| what_changed | Dated changes at one store, or across the ~1,230 well-known stores in ARC's Store Ledger, over up to 7 days |
| weekly_rundown | Tally the newest 7 days of measured changes per change kind across the Store Ledger |
| report_outcome | Log one checkout attempt an agent already made at one store |

## Installation

```
claude mcp add --transport http arc https://www.arcreport.ai/api/mcp
claude mcp add --transport http arc-ask https://www.arcreport.ai/api/ask
```

Any MCP client that speaks Streamable HTTP can add the same URLs. Reading the record needs no sign-in.

## Configuration

```json
{
  "mcpServers": {
    "arc": {
      "type": "http",
      "url": "https://www.arcreport.ai/api/mcp"
    }
  }
}
```

## Business Relevance

- **E-commerce and DTC teams** test whether agents can complete a checkout on their store, get the fix list for what is broken, and re-check the result over time
- **Agencies and platforms** check client stores in one call and compare protocol coverage before recommending changes
- **Agent builders** find agent-ready stores to route purchases to, and read the protocol matrix and the adoption numbers
- **Brands and marketplaces** submit their store, add dated evidence, and watch the leaderboard

## Integration with CorpusIQ

ARC covers the agent-commerce layer: whether agents can buy, what is broken and what changed. CorpusIQ answers the surrounding business question from connected sources such as store data, spreadsheets, email and accounting, so a readiness conversation that starts in a product meeting can pull the checkout evidence into the same thread.

Used together: ask CorpusIQ for the operating view (orders, inventory, marketing, correspondence) and ask ARC for the agent-commerce view (reachability, protocol support, fixes). ARC stays the source of record for the checkout evidence; CorpusIQ remains the place the rest of the question is answered alongside.

## Limitations

- A store absent from the record is not proven non-buyable; coverage depends on the checks that have been run, so read the dates on the evidence
- The record reads and checkout reporting need no sign-in; the evidence is only as current as the last saved check, so read the dates
- The agent checkout space is young and moving fast; protocol support changes, so re-check before making claims to customers
- Operated as a free service by ARC; the dataset is published openly (CC-BY-4.0)

## FAQ

### Is it really keyless?

Yes for the record: reading saved checks (`check_store`, `find_stores`) and reporting a checkout attempt need no sign-in. A live probe returned 200 with all 8 tools on the store checks connector and all 27 on the public index connector.

### What can an assistant actually do with it?

Ask whether a store is agent-buyable and see the dated evidence, run readiness checks and read the fix list, compare protocol support across stores, read adoption and leaderboard numbers, and check what changed at a store or across the Store Ledger.

### Who is it for?

E-commerce and DTC operators, agencies that manage stores, agent builders that need to route purchases, and brands that want their store on the record.

### What does it cost?

The record and the checks are free. The underlying dataset is open (CC-BY-4.0) at arcreport.ai/data.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external/)
- [CorpusIQ Connectors](/hermes/mcp/connectors/)
