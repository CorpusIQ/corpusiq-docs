---
title: "Nodox Sandbox MCP - Stripe and Slack Failures on Demand"
description: "Thirteen MCP tools drive Stripe and Slack sandbox APIs that return 429s, 5xx errors, slow replies and duplicate webhooks on command."
category: "Developer Tools"
stars: "mcp.so submission #10235, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10235; https://api.nodox.ai/mcp initialized, listed and driven keyless on 2026-12-19; scenario reference read at https://www.nodox.ai/api-reference/scenarios the same day; registry record ai.nodox/sandbox 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, testing, sandbox, stripe, slack, failure-injection, remote]
last_updated: "2026-12-19"
---

# Nodox Sandbox MCP

**Stripe-compatible and Slack-compatible sandbox APIs that fail when you tell them to. Thirteen MCP tools switch a 429, a 5xx, a slow reply or a duplicate webhook on, then read the request log and the webhook deliveries back.**

```
Server type:   Remote, Streamable HTTP (server-sent events)
Endpoint:      https://api.nodox.ai/mcp
Auth:          None for list_services and get_docs; a free sandbox key (Authorization: Bearer) for the other 11 tools
Tools:         13 (services, docs, scenarios, request log, findings, webhooks)
Registry:      ai.nodox/sandbox 1.0.0 isLatest (streamable-http)
Category:      Developer Tools
```

## The handshake, measured

`initialize` at `https://api.nodox.ai/mcp` answered **HTTP 200** on protocol **2025-06-18** as `nodox-sandbox`, title **Nodox sandbox**, version **1.0.0**, with responses in server-sent events. The `instructions` string states the purpose in one paragraph: the sandbox runs Stripe- and Slack-compatible APIs at `https://api.nodox.ai` that fail on purpose, sandboxes and keys are created in the signed-in dashboard and never through MCP, and the free limits are **1,000 calls a day per key, 1,500 per account and 120 a minute**. It closes with the vendor's own disclaimer: "Nodox is an independent sandbox. It is not affiliated with, endorsed by or sponsored by Stripe or Slack."

`tools/list` answered **HTTP 200** with **13** tools.

## Thirteen tools

| Tool | Annotation | What it does |
|---|---|---|
| `list_services` | read-only | The sandbox services, their base URLs, where the key goes and the docs URL. No key needed |
| `get_docs` | read-only | Markdown docs for a service, or for one endpoint when `endpoint` is given. No key needed |
| `list_scenarios` | read-only | The six failure scenarios you can switch on, with parameters, defaults and examples |
| `set_scenario` | write | Stores a failure scenario on the key's sandbox until cleared; counters start at zero when set |
| `clear_scenario` | write | Switches off the scenario stored on the key's sandbox |
| `get_sandbox` | read-only | The key's sandbox: label, key hint, active scenario, webhook, today's usage and limits |
| `reset_sandbox` | destructive | Deletes every object the key's sandbox created; keeps the request log; needs `confirm: true` |
| `get_request_log` | read-only | Recent requests newest first: method, path, status, scenario that fired, latency, redacted headers and bodies capped at 2 KB, 7 days, newest 50 |
| `get_findings` | read-only | What the log shows about how the client handles failures: retries inside Retry-After, idempotency keys on retries, calls after an auth error, webhook handling |
| `set_webhook` | write | Sets the https URL that receives the sandbox's events and returns the signing secret (`whsec_...`) |
| `rotate_webhook_secret` | destructive | Replaces the signing secret and returns the new one; needs `confirm: true` |
| `trigger_event` | write | Sends a service event to the webhook URL, e.g. `{"service":"stripe","type":"invoice.payment_failed","entity_id":"in_..."}` |
| `get_webhook_deliveries` | read-only | The latest webhook deliveries: event, status, attempt, and the response code the receiver gave |

## What the keyless calls returned

`list_services` answered **HTTP 200** with **two** services under one base URL, `https://api.nodox.ai`:

| Service | Key prefix (Authorization: Bearer) | Rate limit per minute (field) | Docs |
|---|---|---|---|
| Stripe-compatible | `sk_test_ndx_...` | 100 | https://www.nodox.ai/api-reference/stripe |
| Slack-compatible | `xoxb-ndx_...` | 50 | https://www.nodox.ai/api-reference/slack |

The same answer carried `mcpUrl` https://api.nodox.ai/mcp, `controlUrl` https://api.nodox.ai/control, and the one-request header shape `Nodox-Scenario: <name>; key=value`.

`get_docs` for `service: "stripe"` returned a **188,073-character** markdown document: the base URL, the key format (a leading `sk_test_` is accepted, so a real Stripe SDK accepts the key), the stated limits (100 a minute on the service, 120 a minute and 1,000 a day per key, 1,500 a day per account; a call refused by a limit does not count), sandbox state (every sandbox starts from the same seed data, kept per key, up to 200 objects), the Stripe documentation page the sandbox is checked against, the webhook event list, and the endpoint list across customers, charges, refunds, subscriptions, payment intents, balance, products, prices and invoices. The same call with `endpoint: "POST /v1/customers"` narrowed the answer to **6,959 characters**, so the endpoint parameter is honoured.

Two tools refused the keyless call, both with `isError: true` and the same sentence: `No sandbox key. Send Authorization: Bearer *** (create a key at nodox.ai/sandbox).` So `list_scenarios` and `get_sandbox` need a key even though the six scenarios are published as a public page.

## Six failure scenarios, quoted from the reference

The scenarios page at https://www.nodox.ai/api-reference/scenarios names **six** deterministic failures injected "in each service's own error format". Counts, not chance: a test that fails once fails every time. The header wins over the key, counters start again when a scenario is set, and every answer a scenario changed carries a `Nodox-Scenario-Applied` header and a request-log entry.

| Scenario | Header or key | Parameters recorded |
|---|---|---|
| `rate_limit` | both | `after` 1 to 1,000 (key only, default 3); `retry_after` 1 to 3,600 s (Slack only, default 10). Slack 429 carries `Retry-After`; Stripe's carries `Stripe-Rate-Limited-Reason` and no `Retry-After`, as Stripe documents |
| `server_error` | both | `status` 500, 502, 503 or 504 (default 500); `fail_first` 1 to 100; `every_nth` 2 to 1,000. On Stripe a POST with an `Idempotency-Key` keeps its 5xx on retry, the way Stripe does |
| `slow` | both | `latency_ms` 1 to 25,000 (default 3,000); `every_nth`; every started 5 seconds of delay counts as one extra metering unit |
| `expired_token` | both | `variant` `expired` or `revoked`; Stripe answers 401 `api_key_expired`, Slack answers HTTP 200 with `token_expired` in the body |
| `webhook_retry` | key only | `fail_first` 1 to 10 (default 2) attempts per event treated as failed, then retried with the service's retry headers |
| `webhook_duplicate` | key only | `delay_ms` 0 to 60,000 (default 3,000): every event delivered twice with the same event id |

## Plans and pricing

- Free during the beta, no card (the site: "Free during the beta · No card"; the docs: get a free key, one key is one sandbox, **3** keys at once).
- Stated limits: 100 requests a minute on the Stripe-compatible service and 50 on Slack; 120 a minute and 1,000 a day per key; 1,500 a day per account.
- The site shows the operator as Remillo Agency s.r.o., with hi@nodox.ai as the contact.

## Where this earns its place

Nothing in the catalog injected failures into a payment or messaging API before this entry. The sandboxes already catalogued - [Superserve MCP](/hermes/mcp/servers/external/superserve-mcp/) and the code-execution VMs beside it - run untrusted code; they do not answer a Stripe SDK with a Stripe-shaped 429 or a 5xx that sticks across an idempotent retry. Nodox puts the failure mode and the evidence in one loop: switch a scenario, run the client, read `get_request_log` and `get_findings`. That is the retry-and-idempotency test an agent builder otherwise writes by hand, and the same header works for SDKs, n8n and Make flows that cannot pass extra arguments.

## Verification

- `initialize` and `tools/list` at `https://api.nodox.ai/mcp`: **HTTP 200** on 2026-12-19, server `nodox-sandbox` 1.0.0, protocol 2025-06-18, **13** tools.
- `list_services` and `get_docs` (whole service and one endpoint) answered **HTTP 200** keyless; `list_scenarios` and `get_sandbox` answered `isError: true` with the no-key sentence.
- Official MCP Registry search for `nodox` returned `ai.nodox/sandbox` 1.0.0 `isLatest`, streamable-http.
- No account was created and no sandbox key was held, so the key-gated tools were not driven; the scenario parameters above are quoted from the vendor's published reference, not from a live call.

## Frequently asked

### Do I need an account to use the MCP server?

No for `list_services` and `get_docs`; yes for the other eleven. A free sandbox key is created in the dashboard at https://www.nodox.ai/sandbox, and the key goes in the `Authorization: Bearer` header.

### Are these real Stripe and Slack APIs?

No. Nodox is an independent sandbox with Stripe-compatible and Slack-compatible endpoints at `https://api.nodox.ai`. It states it is not affiliated with, endorsed by or sponsored by Stripe or Slack; the docs page it checks against is Stripe's own API reference.

### How do I make one request fail without changing my SDK?

Send the `Nodox-Scenario: <name>; key=value` header on that request. For code you do not control - an SDK, an n8n or Make flow, an agent - set the scenario on the key instead with `set_scenario` or `PUT /control/scenario`, optionally matched on service, method and path.

### What differs between the Stripe and Slack rate-limit answers?

Slack's 429 carries `Retry-After`; Stripe's 429 carries `Stripe-Rate-Limited-Reason` and no `Retry-After`, as Stripe documents. Both carry `Nodox-Scenario-Applied`.

### Is the sandbox limit the same everywhere it is printed?

Not exactly. `list_services` carries 100 requests a minute for the Stripe-compatible service and 50 for Slack, while the `instructions` string and the docs quote 120 a minute per key. Treat the lower, service-level field as the number the server reports.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december19-2026-midday)
- [Superserve MCP](/hermes/mcp/servers/external/superserve-mcp/)
