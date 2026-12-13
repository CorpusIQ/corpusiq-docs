---
title: "Reseeko MCP: A Payment Claim, Then a Verdict"
description: "Four stdio tools that check an agent's payment or refund claim against the provider and refuse to call anything done before a signed verdict."
category: "Finance"
stars: "n/a (local stdio; account key required)"
added: 2026-12-12
source: "mcp.so feed card at /servers/reseeko read 2026-12-13T04:02Z carrying the stamp 2026-12-12T20:15Z; npm registry record for @reseeko/mcp 0.1.4 published 2026-12-12T11:31:59Z with the package README re-read from the same document; POST initialize, tools/list and one tools/call over stdio against the published package run 2026-12-13 at 04:12Z; https://reseeko.com/mcp answers 404, the stdio package is the transport"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, payments, stripe, verification, audit, fail-closed, stdio]
last_updated: "2026-12-12"
---

# Reseeko MCP

**An agent that says it refunded a customer is making a claim, not a fact.** The failure is quiet: a tool call returns, the model writes "I have processed your refund", and no money moved, or money moved twice. Reseeko takes the claim, reads the provider with a read-only restricted key, repeats the read at different times, and answers with a gate. Only one state authorizes treating the action as done, and the tool text says so on every call, including the failing ones.

```text
Server type:   local, stdio (npm)
Package:       @reseeko/mcp 0.1.4, published 2026-12-12T11:31:59Z
Registry:      io.github.reseeko/mcp
Tools:         4
Protocol:      2025-06-18 on the initialize this pass measured
Startup gate:  refuses to start without RESEEKO_API_KEY
```

## The handshake, measured

Run without a key, the package exits with `RESEEKO_API_KEY must start with rsko_ and be at most 256 bytes.` and starts no server, which is a startup check rather than authentication. With a syntactically valid placeholder key it answered `initialize` **200** as **@reseeko/mcp 0.1.4** on protocol **2025-06-18**, and `tools/list` returned **4** tools with their full input schemas.

## The four tools

| Tool | Required arguments | What it does |
|---|---|---|
| `verify_claim` | `action_type`, `title`, `idempotency_key`, `expectations` | Submits one claim. `action_type` is `payment`, `refund` or `email_sent`. Returns a verification id, not a verdict. |
| `get_verdict` | `verification_id` | Reads the current gate in one request. `gate.state` is `pending`, `verified`, `contradicted` or `unverifiable`, with `retry_after_seconds` and `deadline_at` while pending. |
| `wait_for_verdict` | `verification_id` | Polls the gate until it leaves pending or the budget ends. Default **120** seconds, maximum **600**, and a spent budget is not a tool error. |
| `get_verdict_record` | `verdict_record_id` | Fetches the public signed envelope. The package does no local cryptographic verification and its text names the independent verifier instead. |

The submission contract is narrower than a general API call and says so: a literal `idempotency_key` that is neither trimmed nor normalised with the `drv1_` prefix reserved, `expectations` carrying `currency` and a non-negative integer `amount_minor`, optional `provider_object_id`, `customer_ref` and `charge`, and legacy aliases deliberately excluded. The same key with the same details replays the existing claim, and the same key with different details is refused as a conflict.

## What the failing call returned, driven

`verify_claim` with a refund claim for **100 minor units** against the placeholder key returned `isError: true` with the text **"Not confirmed. Do not report this action as done."** and a structured error of `kind: "auth"`, `http_status: 401`. The refusal names the fix rather than the fault: the key did not work, copy it again from settings.

That is the contract working. A verification service whose failure mode is a permissive empty success is worse than no service, and this one fails into an explicit prohibition that the model reads inside the tool result.

## Two inconsistencies, recorded

- **The verdict vocabulary differs inside one product.** The README names the outcomes Verified, Pending, Contradicted or Inconclusive, while the live tool schema and the directory card use `pending`, `verified`, `contradicted` or `unverifiable`. Anything that switches on a string has to pick one spelling, and the live schema is the one a client sees.
- **The protocol claim is wider than the measurement.** The README states that the tested SDK negotiated protocol **2025-11-25**, while this pass measured `initialize` answering **2025-06-18**. That is a client-side negotiation difference rather than a defect, but the guide records what answered rather than what was claimed.

## Where this earns its place

Payments are the one category where a plausible sentence costs money. The catalogue holds servers that read Stripe and servers that recommend, and this is the first that turns an agent's own report into a checked, timestamped record, with the read repeated rather than taken once. For an operator running support automation, the useful shape is the gate: `verified` is the only state that lets the assistant tell a customer the refund happened, and the signed envelope is what an auditor reads later.

The limits are structural. Verification is only as good as the provider read, so the vendor holds a read-only restricted key against the Stripe account, and a claim about anything the provider does not record cannot be settled. The package does not verify its own envelope, so a party that needs cryptographic proof runs the external verifier the tool text names rather than trusting the package's summary. `RESEEKO_BASE_URL` accepts an HTTPS origin only, with loopback HTTP allowed for local testing, so a self-hosted base is possible but not the documented path.
