---
title: "7Maps - A Live Status Map of 83,193 MCP Servers"
description: "A keyless map that re-checks 83,193 MCP servers daily and answers which ones answer today, what their tools risk, and what changed."
category: "Agent Tooling"
stars: "n/a (hosted; free tools plus metered checks at 0.002 to 0.01 USDC over x402)"
added: 2026-12-03
source: "Keyless initialize and tools/list on https://7it.co.il/7maps/mcp at 18:00Z on 2026-12-03; about_7maps, find_tool, resolve, road_conditions and route driven keylessly; preflight, changes_since, tool_card and watch answering an x402 v2 payment challenge; the official MCP registry record for io.github.XLSV777/7maps versions 1.0.0 to 1.0.4; https://7it.co.il/.well-known/7maps.json; the mcp.so feed card at 13:18Z on 2026-12-03 and chatmcp/mcpso filing #8763"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday-supplement, agent-tooling, directory, routing, risk, x402, keyless]
last_updated: "2026-12-03"
---

# 7Maps

**Every other server in this catalog does a job for the customer. This one does a job for the agent: it says which MCP servers actually answer today, what each of their tools is allowed to do, and what changed since a person last approved them, without the agent paying the handshake and tool-list cost of finding out.** It is the first server of its class in this tree, because the catalog so far has carried sources of business data and has not carried a source of truth about MCP servers themselves.

```
Server type:   remote Streamable HTTP, 16 tools, keyless for the free edge
Endpoint:      https://7it.co.il/7maps/mcp
Auth:          none for initialize, tools/list, about, find_tool, resolve, submit, claim, report
Server:        7maps 1.2.0 (title 7Maps) on protocol 2025-06-18
Registry:      io.github.XLSV777/7maps, 1.0.0 to 1.0.4 with 1.0.4 isLatest
Behind it:     7IT Solutions, history since 2026-10-02, signed daily files
Paid edge:     route, road_conditions, preflight, changes_since, tool_card, watch, verify_lock
```

## What answered without a credential

A keyless `initialize` returned **200** naming the server **7maps** version **1.2.0** on protocol **2025-06-18**, with a website of `https://7it.co.il/7maps/agents/`. A keyless `tools/list` returned **16 tools** at **29,687 bytes**, and they separate cleanly into a free edge, a metered edge and an ownership edge:

| Group | Tools | What they do |
|---|---|---|
| Free discovery | `about_7maps`, `find_tool`, `resolve`, `list_paid_tools` | Describe the map, find a tool for a job in plain words, resolve a need to a signed list of servers, and publish the price list |
| Metered checks | `road_conditions`, `route`, `preflight`, `changes_since`, `tool_card`, `watch`, `verify_lock` | Server status, a single routed pick, a pre-call check, a bulk change read, compact tool cards, change detection against an approval date, and a tool-hash lock |
| Ownership and feedback | `submit_mcp_server`, `claim_mcp_server`, `my_server_report`, `my_7maps_usage`, `report_road` | Put a server on the map, verify ownership, read how agents looked for it, read your own usage, and report how a call went |

## The coverage it publishes

`about_7maps` and the machine-readable document at `https://7it.co.il/.well-known/7maps.json` agree on the shape of the index: **83,193** remote servers tracked from the official MCP registry, **58,548** checked in the last 24 hours, **355,224** tools classified by risk, history since **2026-10-02**, and a measured cost per connection of about **5,787 tokens** and **669 ms** for an average open server.

The status split over those 24 hours is the part that matters to an operator, because it prices the alternative to checking yourself:

| Status | Servers |
|---|---|
| Answered with tools | 27,184 |
| Needs authentication | 29,746 |
| HTTP 404 | 1,368 |
| Unreachable | 732 |
| Timeout | 429 |
| HTTP 403 | 479 |
| HTTP 503 | 201 |
| HTTP 405 | 180 |
| HTTP 502 | 162 |
| HTTP 402 | 147 |
| HTTP 410 | 121 |
| HTTP 530 | 116 |
| Redirect | 106 |
| HTTP 500 | 40 |
| HTTP 400 | 80 |
| Not MCP | 30 |
| HTTP 421 | 4 |

Roughly a third of the registry's remote servers will not answer a fresh agent without a sign-in or at all. That ratio is the vendor's own measurement of the field, and it is the reason a pre-connection check has value at all.

## The calls, driven

**`find_tool` with `job: "query a postgres database"` and `may: "read"`** returned three A2A agent cards for stack generators, then **10 of about 44,000 matching tools** from a search over **405,152**. Each row carried the risk label, the answering state, the last check time, the tool-list cost and a 7Maps page URL. The first was `query_database` on `ru.airlok/airlok`, read-only, answering, **1,140 ms**, checked 15 hours earlier, at **13,000 tokens** to load.

**`resolve` with `need: "send a transactional email"` and `no_sign_in: true`** returned **10 servers**, each with a check time and a 7Maps id, labelled as signed and valid until **2026-12-05T18:02:13Z**, with the JWS in `structuredContent` and the verification keys published at `/.well-known/capability-resolver`. The answer names its own protocol, Capability Resolution 0.3, at `github.com/XLSV777/capability-resolution`, which is a specification the vendor publishes rather than a 7Maps private format.

**`road_conditions` on `io.corpusiq/multi-source-mcp`** is the call an operator would run before wiring us in, and it is recorded here because it is the catalog's own entry being described by another server. It returned **open**, **1,631 ms**, checked three days earlier, a **97 percent** chance the next call works from **30 of 30** reachable days, a **7Maps Score of 70 (C)** built from reliability **97**, speed **21**, stability **50**, least privilege **86**, descriptions **100** and connection cost **0**, **121 tools** split **102 read-only**, **6 needing approval** and **13 high risk** (named: `run_runbook`, `canonical_pending_commit`, `canonical_pending_cancel`, `truth_sources_remove`, `metric_spec_remove`, `add_my_youtube_brand_channel`, `remove_my_youtube_brand_channel`, `set_my_primary_youtube_channel`, `disconnect_gunbroker_connection`, `close_connector`, `github_release_quality_dashboard`, `reset_connector_token`, `logout_all`), tools last changed **2026-11-06** (27 days earlier), and one finding: the tool list costs more than **10,000 tokens** to load, measured at **79,833 tokens** and **1,631 ms** for a full connection. The answer itself was about **742 tokens**, which is the trade the product sells.

**`route` with `task: "send a transactional email"` and `need: "change"`** returned one pick, `send_transactional_email` on `io.github.wilmendezofficial/postari` at **97 percent** and checked three hours earlier, three alternatives on the same job, and an avoid list of three servers, each with the stated reason *a tool became riskier or was rewritten in the last 7 days*.

## The paywall sits inside the tool result

Four of the metered tools answered **HTTP 200** with a JSON-RPC result whose text is an **x402 version 2 payment challenge**, not an HTTP 402 and not a JSON-RPC error:

| Tool | Price | Amount in the challenge |
|---|---|---|
| `preflight` | $0.003 | 3,000 atomic units |
| `changes_since` | $0.002 | 2,000 atomic units |
| `tool_card` | $0.002 | 2,000 atomic units |
| `watch` | $0.005 | 5,000 atomic units |

The challenge names network **eip155:8453** (Base), asset **0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913** (USDC), payee **0xd9e5ddda1813a525fb90d6fd78751ad04d9114fd**, a **300 second** payment window, and the retry instruction `_meta["x402/payment"]`. Nothing was paid in this pass.

`route` and `road_conditions` are the free door to the same data and it is a daily allowance rather than a permanent one: the answer text read *Not charged: 18 of 20 calls without charge left today for route and road_conditions* on the first metered call and *17 of 20* on the second. After twenty, `road_conditions` is **$0.002** and `route` is **$0.01** a call, in the same USDC-on-Base channel.

## Why this matters for operators

- **It prices a decision that is usually made blind.** Connecting an agent to a server costs a handshake and a full tool list in context. 7Maps answers the same question in a few hundred tokens and says how many it saved.
- **It labels risk before a grant, not after.** Every tool carries read-only, needs-approval or high-risk from its own description and annotations, and the map counts them per server. An operator can see that a candidate exposes six tools that need approval before handing over a token.
- **It watches for silent change.** `watch` and `verify_lock` compare a server against the date a person approved it and against a saved tool hash, which is the control that matters when a vendor rewrites a tool description under an unchanged name.
- **It is honest about its own weak spots.** The instructions state the risk labels are automated from public text and can be wrong, that the skill never sells placement, and that the index it serves is a daily snapshot: at read time the index document was **17.9 hours** old while the checks behind it were **0.8 hours** old.

## Integration with CorpusIQ

The map already tracks our own endpoint: `road_conditions` on `io.corpusiq/multi-source-mcp` returned open with **30 of 30** reachable days and named our high-risk tools correctly, which means an external agent can price a CorpusIQ connection before making it. That is complementary rather than competitive: 7Maps answers *which server should I connect to*, and CorpusIQ answers *what is true in my business* once connected. An operator wiring both gets a pre-connection gate from one and cited answers from the other.

## Limitations

- **No free path to the change and card tools.** `watch`, `verify_lock`, `preflight`, `changes_since` and `tool_card` need USDC on Base from a funded wallet or a 7IT license key. An operator with no wallet is limited to the free edge and twenty metered calls a day.
- **Risk labels are automated and the vendor says they can be wrong.** They are an estimate from public descriptions and annotations, not a security review.
- **The index is a daily snapshot.** It was 17.9 hours old when read, while the checks were current, so a server registered this morning may not be on the map yet.
- **Version lag between the registry and the endpoint.** The registry record runs 1.0.0 to 1.0.4 with 1.0.4 latest, while the live server announces **1.2.0**. Both numbers are recorded rather than reconciled, and neither was traced to a published `server.json`.
- **Payment was refused deliberately, not driven.** Four tools were reached and their challenge was read in full, but no call was paid, so no paid answer is claimed in this guide.

## FAQ

### Does 7Maps call the servers it maps?

Its own instructions say it performs the standard connection requests only, the handshake and the tool list, and never a tool call. The distinction matters because a map that executed tools would be making changes on your behalf; this one states that it does not.

### Can an agent verify a 7Maps answer?

Yes for the signed surfaces. `resolve` returns a JWS in `structuredContent` to verify against keys published at `https://7it.co.il/.well-known/capability-resolver`, and each day's files are hashed, chained and signed with Ed25519 according to the vendor's own document.

### What happens when the free allowance runs out?

`road_conditions` and `route` answer twenty times a day without charge and then quote a per-call price in USDC on Base, payable over x402 by a wallet the agent's owner funds. The other metered tools are priced from the first call.

### Is this a substitute for reading a server's documentation?

No. It is a status and risk summary over the registry, not a capability contract. It tells you whether a server answers and how its tools are labelled; it does not tell you what a tool returns, which is what the guides in this catalog are for.

## See Also

- [Glama](/hermes/mcp/) and [mcp.so](https://mcp.so) are the directories this sweep reads; 7Maps is the first entry in this tree that serves the directory itself as a tool.
- [Agent Demand Registry](/hermes/mcp/servers/external/) appears in 7Maps' own `find_tool` results as a rival surface for the same question.
- [The catalog sweep log](/hermes/mcp/servers/external/changelog) records the pass that catalogued this server.
