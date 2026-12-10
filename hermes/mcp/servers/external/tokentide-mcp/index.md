---
title: "Tokentide MCP - AI Inference Priced by the Daily Tide"
description: "Live AI inference prices at today's market multiplier, a cost estimate for one request, and the hourly tide table that sets them."
category: "Business Operations"
stars: "n/a (hosted endpoint, keyless market and pricing tools)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9415 filed 2026-12-10T09:33:11Z; POST initialize, tools/list and five tools/call requests on https://api.tokentide.app/mcp read 2026-12-10 between 10:05Z and 10:12Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, ai-inference, pricing, cost-modeling, pareto, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# Tokentide MCP

**Every AI budget argument starts with a per-million-token price that was true last quarter.** Tokentide publishes one that moves hourly: a multiplier against the Venice list price that decays through the day, and a separate cheaper lane that opens at the daily reset. This server hands an agent the market, the model catalog at live prices, and the arithmetic that turns a token count into a charge.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://api.tokentide.app/mcp
Auth:          none for the public tools (market, models, estimates, status, methodology);
               OAuth 2.1 with dynamic client registration for account tools
Tools:         18
Protocol:      2025-06-18
Server:        tokentide 1.0.0
Metering:      the multiplier in force, restated on every priced call
Operator:      tokentide.app (product source closed)
```

## The handshake, measured

`initialize` with no credential answered **200** as **tokentide** version **1.0.0** on protocol **2025-06-18**, declaring the tools, resources and prompts capabilities. `tools/list` returned **18** tools in one pass, split cleanly by what a caller can reach: eleven read or price tools answer without a key, and the account surface (`get_account`, `get_usage`, `get_price_quote`, `chat_completion`, `create_embeddings`, `run_decision`) needs the signed-in connection.

| Tool | What it does |
|---|---|
| `get_market` | The live market: the Standard and Low Tide multipliers, the savings against the list price, the epoch state, seconds to reset, and the published hourly tide table with its hash |
| `estimate_cost` | One request priced at the list price, the current Standard and Low Tide charge, the cheapest remaining moment today and tomorrow's opening |
| `list_models` | The callable catalog with live per-million input and output prices on both lanes, context, max output and capabilities |
| `get_model` | One model in full, including the upstream specification, constraints and traits |
| `get_pareto_models` | The daily Pareto frontier of callable models across intelligence against a 3:1 blended token cost |
| `get_model_traits` | The trait names one model type accepts, such as default, fastest or most_intelligent |
| `get_model_compatibility_mapping` | The provider-name equivalents for a model type, so an OpenAI model name can be mapped onto what Tokentide serves |
| `get_service_status` | Health of the API, the market and the upstream, plus whether sales are paused |
| `explain_pricing` | The charge formula itself, with the numbers in force at the moment of the call |
| `price_video_job` and `price_music_job` | A generation job priced before it is queued |

## Three calls driven

**The market, at 10:07Z.** `get_market` returned epoch **2026-12-10** in state `open` with **49,967** seconds to the 00:00 UTC reset, `tau` **0.42168**, Standard at **0.703804×** the list price (**29.6%** off) and Low Tide open at **0.492663×** (**50.7%** off), tomorrow opening at **0.72×**. The tide table carries the decay that produces those numbers: a published table starting at **0.72** at 00:00Z and reading **0.719984**, **0.719875**, **0.719578** and **0.719** in the first four hours, with `decay_depth` **0.3**, `gamma` **3**, `m_min` **0.15** and `m_max` **0.9**, and a table hash of `6afa4b457d62a13892035d31e574953e99d16a917605c4a205276aad21aa19d8`. That hash is the part worth having: the schedule is a published document rather than a number the vendor can restate after the fact.

**One request, priced five ways.** `estimate_cost` on **gemini-4-carbon** at **1,000,000** input and **250,000** output tokens returned a list price of **$11.25** (input **$5** and output **$25** per million), a Standard charge of **$7.91766**, a Low Tide charge of **$5.542358**, a cheapest same-day moment of **$5.67126** at **0.504112×** for requests that finish before the reset, and tomorrow's opening charge of **$8.10**. Five prices for one workload, all from the same call, each with the multiplier beside it.

**The catalog, and the price spread inside it.** `list_models` returned **138** text models with the first **40** shown, and every row carries both lanes: `gemini-4-carbon` reads **1,000,000** context, **65,536** max output, capabilities of vision, reasoning, function calling, structured output, web search, audio input and video input, at Standard **$3.51899** input and **$17.59495** output per million against Low Tide **$2.463295** and **$12.316475**. The gap between the two lanes on the same model is the commercial fact: **30%** on Standard and **50%** on Low Tide against list, and the Low Tide lane is non-streaming requests that opt in.

## Why this matters for operators

- **A budget needs a date on it.** The same call priced today and tomorrow differs by design: this request is **$7.92** now, **$8.10** at tomorrow's open and **$5.67** at the cheapest moment today. An agent that reports one number without the epoch is reporting a price that expires at midnight UTC.
- **The cost question is answered before the work is done.** `estimate_cost` takes token counts rather than a prompt, so a finance reviewer can price a workload without sending it anywhere.
- **The frontier is published, not implied.** `get_pareto_models` returns the day's intelligence-against-cost frontier, which is the honest way to answer "cheaper model" without a blog post from the vendor.
- **The model catalog is the price list.** Per-million input and output on both lanes, per model, in one call. That is the table every inference comparison article rebuilds by hand.

## Limits recorded

- **The multiplier is a market, not a guarantee.** Low Tide can be closed: the same response has a `lowtide.open` flag, an `opens_at` field and a `reason` field that would explain its absence, and only the Standard lane is unconditional while the epoch is open.
- **Account tools were not driven.** `get_account`, `get_usage`, `get_price_quote`, `chat_completion`, `create_embeddings` and `run_decision` sit behind OAuth 2.1 with dynamic client registration. What was measured here is the public pricing surface, and this page does not claim a balance read or a billed call.
- **A wrong model id is refused cleanly.** `estimate_cost` with the invented id `qwen3-235b-a22b` returned `isError` with *"Tokentide API error 400 invalid_request: Unknown model. GET /v1/models lists the available models."* and a request id (**req_01M9FPQTQ5J7S51SXQCEX1TYN2**) rather than a zero price. The model ids are `gemini-4-carbon`-shaped, not provider names, which is what `get_model_compatibility_mapping` exists to bridge.
- **`list_models` pages at 40 rows.** The response states **138** text models and marks the list as the first 40, so a full catalog read needs more than one call.
- **Zero data retention is the vendor's claim** in the filing and is not measured here; what is measured is that the pricing tools answer without an account, which means a price check sends no data to retain.
- **One marketplace.** Venice is the upstream named in the pricing formula, so the "market" is one reseller's spread rather than a survey of every provider; a comparison against first-party list prices is still the caller's job.
