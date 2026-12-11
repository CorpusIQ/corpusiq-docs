---
title: "Ark Node AI MCP - AI Tasks Priced in Sats"
description: "Fourteen pay-per-task AI services over one endpoint at 15 to 100 sats a call, funded by M-Pesa or Bitcoin Lightning, with daily caps and idempotency keys."
category: "Business Operations"
stars: "0 (the-ark-ai/ark-node-ai-mcp, MIT)"
added: 2026-12-11
source: "mcp.so /servers/ark-node-ai-386177, feed card stamped 12/11/2026 05:58 AM; POST initialize, tools/list, tools/call list_services and tools/call get_account on https://api.arknode.ai/mcp read 2026-12-11 at 10:22Z"
relevance: "★☆☆"
tags: [mcp, discovery, sweep, night, payments, bitcoin, lightning, mpesa, africa, remote-mcp]
last_updated: "2026-12-11"
---

# Ark Node AI MCP

**Most AI services are sold as a subscription and priced as a mystery. This one is sold per task and priced in sats.** Four services are exposed as tools over a single endpoint, and the catalog behind them carries fourteen task types from **15** to **100** sats, paid from a wallet funded by M-Pesa or Bitcoin Lightning.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.arknode.ai/mcp
Auth:          Ark developer API key as a Bearer token for paid calls; catalog is keyless
Tools:         4
Protocol:      2025-06-18
Server:        Ark Node AI 1.0.0-beta
Repository:    the-ark-ai/ark-node-ai-mcp (MIT, created 2026-12-11)
Metering:      sats per task, daily spend caps, idempotency keys, automatic refunds
```

## The handshake, measured

`initialize` with no credential answered **200** as **Ark Node AI** version **1.0.0-beta** on protocol **2025-06-18**, declaring tools, prompts and resources, all with `listChanged` false. The instructions state the pricing rule before any call: prices are in sats, call `list_services` first, and paid calls need the user's Ark developer API key as a Bearer token. `tools/list` returned **4** tools.

| Tool | What it does |
|---|---|
| `list_services` | Every service with its price in sats; free, no key needed |
| `get_account` | Wallet balance, today's spend and the daily cap for the key in use; free |
| `run_service` | Run one named service and return the result, charged in sats from the wallet |
| `translate` | Translation into African and world languages (Kiswahili `sw`, Amharic `am`, Hausa `ha`, Yoruba `yo`, Zulu `zu`, Somali `so`, French `fr`) |

## Two calls driven

**The price list, at 10:22Z.** `list_services` answered **200** in **151 ms** with `api_version` **1.0.0-beta**, `currency` **sats** and **14** services. The spread is narrow and explicit:

| Service | Sats | Service | Sats |
|---|---|---|---|
| `summarize` | 15 | `research` | 15 |
| `code_gen` | 45 | `code_explain` | 45 |
| `regex_gen` | 45 | `translate` | 45 |
| `rewrite` | 45 | `grammar_check` | 45 |
| `content_write` | 45 | `bug_finder` | 100 |
| `code_review` | 100 | `unit_test` | 100 |
| `security_scan` | 100 | `doc_gen` | 100 |

**The refusal, at 10:22Z.** `get_account` with no key answered **200** at the JSON-RPC layer and **isError** in the result body: *"Ark error 401 invalid_api_key: Missing or invalid API key. Send Authorization: Bearer."* The split is worth recording: the transport succeeds and the error is carried inside the tool result, so a client that only checks the HTTP status will read a failed call as a successful one.

## Why this matters for operators

- **A per-task price is a budget line.** Fourteen tasks with a published sats figure each converts "AI usage" from an estimate into a number that can be multiplied, which is what a small operator without a finance team actually needs.
- **A daily cap is the control, not the invoice.** The server exposes today's spend against the cap on the same call as the balance, so the guard sits where the spending decision is made.
- **Idempotency keys stop the double charge.** A retried paid call carrying the same key is not billed twice, which is the failure mode that makes per-call billing hard to trust from an agent that retries.
- **The payment rails are the interesting part.** M-Pesa and Lightning are the two funding paths named, which is a different market from the card-first rest of the ecosystem and shows in the price scale.

## Limits recorded

- **No paid task was run.** `run_service` and `translate` were listed and not called, so this page claims no output quality, no latency under load and no charge as measured.
- **No fiat conversion exists in the response.** Prices come back in sats with no exchange rate attached, so converting to a currency is the caller's job and moves with the market rather than with the vendor's price list.
- **The key carries the wallet.** The daily cap is per API key, so a shared key is a shared budget, and the tool description's own warning is to keep a real key out of public configs, issues and screenshots.
- **A day-old repository.** The GitHub repo was created **2026-12-11T05:50Z** with **0** stars, and the API still reports itself as **1.0.0-beta**. This is a new operator with a small surface, not a settled vendor.
- **Only four tools for fourteen services.** `run_service` is the generic door, which means the per-service parameters (`params`, such as `{"target_language": "sw"}`) are not individually described in the tool list and have to be learned from the service catalog.
