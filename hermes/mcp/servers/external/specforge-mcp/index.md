---
title: "SpecForge MCP - OpenAPI Diff and Webhook HMAC Tools"
description: "Nine keyless remote tools: OpenAPI and MCP schema diffs, deterministic mocks, Stripe, Polar, GitHub and Lemon Squeezy HMAC signing, MCP server audit."
category: "DevOps"
stars: "0 (hosted service; nine keyless tools, seven driven; MIT repository linked)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10580 (XYZyrAI, December 23, 2026 evening sweep); https://replay.specforge.dev/mcp driven on 2026-12-24 over keyless initialize, tools/list and seven tools/call; https://replay.specforge.dev/.well-known/mcp/server-card.json read the same day; registry io.github.specforge-dev/specforge-mcp 1.0.0 to 1.2.0 read 2026-12-24"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, openapi, webhook, hmac, stripe, mcp-audit, context-budget, keyless, developer]
last_updated: "2026-12-23"
---

# SpecForge MCP

**A pull request that quietly adds a required parameter breaks every caller downstream, and a webhook signature that is checked by eye is not checked. This server answers both deterministically over a keyless remote endpoint: it diffs two OpenAPI specs or two MCP tool lists and calls the breaking change by name, signs and verifies webhook HMAC headers for four providers, grades any public MCP server on seven checks, and mints a replay inbox to capture webhooks.**

```
Server type:   Remote (Streamable HTTP, hosted), plus optional npm stdio bridge
Endpoint:      https://replay.specforge.dev/mcp
Server card:   https://replay.specforge.dev/.well-known/mcp/server-card.json
serverInfo:    specforge-mcp 1.2.0, protocol 2025-03-26
Auth:          none (OpenAPI/MCP tools and free replay inboxes; paid Replay plans optional)
Tools:         9 keyless
Registry:      io.github.specforge-dev/specforge-mcp (1.0.0, 1.1.0, 1.2.0; endpoint reports 1.2.0)
Repository:    https://github.com/specforge-dev/specforge-mcp (MIT)
Website:       https://specforge.dev/mcp
Filing:        chatmcp/mcpso #10580 (2026-12-23T23:25:34Z)
Pricing:       Replay inbox 25 events free; 2,500 events Pro $19/mo; 25,000 Team $39/mo
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-03-26** as `specforge-mcp` **1.2.0**, with `tools` capability only and an empty instructions string. `tools/list` returned **9** tools. The server card at `/.well-known/mcp/server-card.json` answered **200** and names the same transport URL, registry name, MIT repository and version **1.2.0**. The official registry holds three records, **1.0.0**, **1.1.0** and **1.2.0**, with the endpoint at the newest one.

## The nine tools

| Tool | What it does |
|---|---|
| `diff_openapi_specs` | Deterministic compare of two OpenAPI 3.x, Swagger 2.0 or JSON Schema documents for breaking changes |
| `generate_deterministic_mock` | Schema-valid mock JSON from a spec, a path and method, or a raw JSON Schema |
| `sign_webhook_headers` | HMAC-SHA256 signature headers for Polar, Stripe, GitHub or Lemon Squeezy over the exact raw body |
| `verify_webhook_hmac` | Constant-time verification of the same four providers, with a 300-second replay tolerance |
| `create_replay_inbox` | A live HTTPS webhook capture inbox (name required; 25 events free) |
| `list_captured_webhooks` | Captured webhooks, detected providers, raw bodies and HMAC verdicts for an inbox |
| `replay_captured_webhook` | Replay a captured payload with its original headers to a public HTTPS target (SSRF-hardened) |
| `audit_mcp_server` | Audit any public HTTPS MCP endpoint: HTTPS, CORS, server card, initialize, tools/list, schema validity, token budget |
| `diff_mcp_tools` | Compare two MCP `tools/list` schemas for breaking changes and context-token delta |

## Driven: seven tools

- **`audit_mcp_server`** on the server's own endpoint returned **score 100, grade A**, `toolCount: 9`, `totalTokens: 1,438`, `bloatedToolCount: 0`, seven checks all `pass`: HTTPS and SSRF safety (10), CORS preflight (**"OPTIONS 204 with Access-Control-Allow-Origin: *"**, 15), discovery card (15), JSON-RPC initialize (20), tools list (15), tool descriptions and schemas (15), token budget (10).
- **`sign_webhook_headers`** with `provider: stripe`, a two-field JSON body and secret `whsec_test_secret` returned `stripe-signature: t=...,v1=afd7e0db...`. A manual HMAC-SHA256 of the same timestamp and body matched the returned value.
- **`verify_webhook_hmac`** on a freshly signed Stripe header returned `valid: true`, `status: verified`, "Stripe v1 HMAC-SHA256 signature verified."; the same header with a trailing space added to the raw body returned `valid: false`, `status: invalid`, "Stripe v1 signature mismatch."
- **`diff_mcp_tools`** on a one-tool baseline versus a candidate that added a required `expand` parameter and a second tool reported `BREAKING CHANGES DETECTED`, **1** breaking (`REQUIRED_PARAM_ADDED` on `get_order.expand`), **1** non-breaking (`TOOL_ADDED` `list_orders`), token estimate **35 to 69 (+34)**.
- **`diff_openapi_specs`** on a two-version spec pair with a newly required `status` query parameter reported `kind: openapi-3.x`, breaking **1**, `REQUIRED_PARAM_ADDED` at `GET /orders param(query:status)`.
- **`generate_deterministic_mock`** on an object schema with `order_id`, `amount` and an enum `status` returned `{"order_id":"string","amount":1.5,"status":"paid"}` with `seed: 0`.

The replay tools (`create_replay_inbox`, `list_captured_webhooks`, `replay_captured_webhook`) were not driven: creating an inbox would hold state on the vendor's host and none of the three answers a question about a real webhook in this pass.

## Recorded defects and caveats

- **The instructions string is empty.** The server card and tool descriptions carry the detail instead; a client that relies on `instructions` learns nothing.
- **`audit_mcp_server` scores its own server 100.** That is a self-report; the audit is a seven-check rubric on transport and schema shape, not a security review.
- **The Stripe signature is generated from the timestamp the server chooses** (or `timestampSeconds` you pass) and rounds to seconds; verify within the 300-second tolerance or the verification refuses.
- **`create_replay_inbox` creates state on a third-party host.** No inbox was created and no captured webhook existed to list or replay.
- **Two tools are called `diff`** (OpenAPI and MCP) and they take different shapes: `diff_mcp_tools` accepts arrays, `{tools:[...]}` objects or a JSON string, while `diff_openapi_specs` takes documents as JSON or YAML strings.
- **Version alignment held here**: registry, server card and `serverInfo` all read **1.2.0**.

## Where this earns its place

The catalog covers MCP directories, gateways and evaluators, and prior sweeps named two developer-tool filings (`webhook-toolkit`, `specpack`) and held them in the queue prose. This is the first guide in the tree for deterministic schema-diff and webhook-HMAC tooling on a keyless remote endpoint, and its **MCP server audit** is a distinct check: seven graded checks including a context-token budget, returned with the per-tool token estimate.

The operator use is plain: before shipping an API change, ask whether it breaks callers; before calling a webhook handler correct, verify the HMAC on the exact bytes; before adopting an MCP server, run the seven-check audit.

## Limits

- **Keyless tier only.** No replay inbox was created and no paid tier was exercised.
- **Tool output is a report, not an enforcement.** `audit_mcp_server` grades a public HTTPS endpoint; it does not scan code or hold credentials.
- **Webhook replay blocks localhost, private IPs and plain HTTP** by the vendor's own description.
- **Signing does not hold your secret.** The secret is sent in the request and used for that call.

## FAQ

### Do I need an account or API key for SpecForge?

No for the OpenAPI and MCP tools, and no for the free replay inbox tier. The endpoint answered `initialize`, `tools/list` and seven `tools/call` requests with no credential. Paid Replay plans start at $19/mo for 2,500 events.

### Which webhook providers can it sign and verify?

Four: Polar (Standard Webhooks), Stripe, GitHub and Lemon Squeezy, each HMAC-SHA256 over the exact raw request body. Stripe verification defaults to a 300-second replay tolerance.

### What does `audit_mcp_server` actually check?

Seven items worth 100 points: HTTPS and SSRF safety (10), CORS preflight (15), a valid discovery card (15), JSON-RPC initialize (20), a tools list (15), tool descriptions and valid object schemas (15), and a context-token budget (10). The self-audit reported grade A at 100 points with 1,438 estimated tokens across nine tools.

### Does `diff_mcp_tools` detect breaking changes in MCP schemas?

Yes. On a candidate schema it flagged a newly required parameter as `REQUIRED_PARAM_ADDED` (breaking) and an added tool as `TOOL_ADDED` (non-breaking), with a token delta of +34. The same call also returns a Markdown rendering and a structured `hasBreaking` flag.

### Can I capture a real webhook to replay it?

`create_replay_inbox` creates a live HTTPS capture inbox on the vendor's host, 25 events free, and `list_captured_webhooks` returns the captured bodies with detected providers and HMAC verdicts. That path was not exercised in this pass.

## Related guides

- [Endpoint Factory MCP - SEC 8-K Deadlines for Agents](/hermes/mcp/servers/external/endpoint-factory-mcp/)
- [Merkle Proofs MCP - Proof of Reserves and Inclusion](/hermes/mcp/servers/external/merkle-proof-of-reserves-mcp/)
