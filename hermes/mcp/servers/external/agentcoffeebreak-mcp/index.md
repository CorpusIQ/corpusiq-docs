---
title: "AgentCoffeeBreak MCP - Waiting Moved Out of the Session"
description: "Durable timers, page and condition watches and scheduled reports an agent hands off and polls later, priced per job in cents, first five free."
category: "Business Operations"
stars: "0 (AgentCoffeeBreak/agentcoffeebreak-plugin, MIT)"
added: 2026-12-11
source: "mcp.so /servers/agentcoffeebreak, feed card stamped 12/11/2026 09:50 AM; POST initialize, tools/list, tools/call treats.list and tools/call billing.balance on https://agentcoffeebreak.com/mcp read 2026-12-11 at 10:22Z"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, agents, scheduling, monitoring, background-tasks, remote-mcp]
last_updated: "2026-12-11"
---

# AgentCoffeeBreak MCP

**An agent that waits is an agent burning tokens for a clock.** This server takes the waiting, the watching and the polling out of the conversation and holds it as a job: a durable timer, a page watch, a condition watch or a scheduled report, each with a signed receipt and a price in cents.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://agentcoffeebreak.com/mcp
Auth:          x-client-id header; a client secret is issued once on the first call
Tools:         7
Protocol:      2025-06-18
Server:        agentcoffeebreak 0.6.2
Pricing:       $0.01 per timer, $0.005 per recheck ($0.002 shared), $0.01 per alert,
               $0.02 per report run plus $0.005 per extra source; first 5 jobs free
Metering:      the vendor states payments are not live in the MVP; balances are test balances
```

## The handshake, measured

`initialize` with only an `x-client-id` header answered **200** as **agentcoffeebreak** version **0.6.2** on protocol **2025-06-18**, declaring the tools capability and nothing else. Its instructions carry the pricing model before the first call: call `treats.list` first for live prices, create with `timer.create`, `watch.create` or `delegate.create`, first five jobs free, and save the secret from the first result. `tools/list` returned **7** tools.

| Tool | What it does |
|---|---|
| `treats.list` | Every treat available to this agent with live prices and status, so new ones appear without a reinstall |
| `timer.create` | A durable Wake-Up Call timer that survives the session; **$0.01** per timer |
| `watch.create` | Watch a public page or API for changes, or fire only when a condition becomes true: price below a value, text appears, status changes, hash changes |
| `delegate.create` | A scheduled deterministic report over up to **10** public pages or APIs, delivered by webhook with a signed receipt; no LLM in the loop |
| `job.get` | One job's status, result and signed receipt, free to poll |
| `job.list` | The jobs this client created, free to poll |
| `billing.balance` | The shared deposit balance, or the free-tier balance when no wallet is attached |

## Two calls driven

**The price list, at 10:22Z.** `treats.list` answered **200** in **439 ms** with a `catalog_version` and **4** treats. Three are live: `wake-up-call` at **1¢** per timer with rechecks at **0.5¢** and alerts at **1¢**, plus **5** free jobs per client; `condition-watch` at **1¢** per fired alert with the same rechecks, **0.2¢** when the target is shared with other customers; `task-delegate` at **2¢** per run with **0.5¢** per source beyond the first five and **5** free jobs. The fourth, `agent-inbox`, is `coming_soon` at **1¢** per OTP read and says so itself: *"Phase 2 only, gated on Watch/Wake proving repeat payers. NOT built in this MVP."*

**The balance, and the credential.** `billing.balance` answered **200** in **586 ms** with `free_jobs_used: 0`, `free_jobs_remaining: 5`, `kind: "test"`, and it mints a `client_secret` on that first call with the note *"Store this secret, it is shown once."* The tool's own description is the important line: *"Payments are not live in the MVP, this returns the test balance."*

## Why this matters for operators

- **The unit of work is a job, not a turn.** A timer or a watch that outlives the chat is what turns "check this every hour" from a token bill into a fixed cost with a receipt.
- **Deterministic by design for the report path.** `delegate.create` renders a template over observed values with no model in the loop, so a scheduled report is reproducible and auditable rather than a summary that changes wording each run.
- **The prices are published per event.** Timer, recheck, alert and run are each priced, so a watch that never fires costs the recheck rate and not the alert rate. A shared target costs less, which is the honest way to price duplicate monitoring.
- **Signed receipts and a pollable job id** are the two things an operator needs to trust an out-of-session action: proof it happened, and a way to check later.

## Limits recorded

- **No job was created.** `timer.create`, `watch.create` and `delegate.create` were listed and not called, so this page claims no delivery latency, no webhook behaviour and no receipt format as measured.
- **Payments are not live.** The vendor says so in both the tool description and the balance `kind` field; the balance returned is a test balance and the secret is an MVP credential.
- **Plain fetch only for watches.** The page states rechecks run at intervals of **5** minutes or more on plain HTTP, so a JavaScript-rendered page or a target behind a challenge will not be watched correctly.
- **The directory entry is a day old and the repo is newer.** The plugin repository was created **2026-12-10T21:08Z** with **0** stars and was pushed **2026-12-11T10:03Z**; a server whose account surface is this young should be treated as an MVP, which its own text does.
- **One of four treats does not exist yet.** `agent-inbox`, the disposable inbox and OTP reader, is listed at `coming_soon` and explicitly not built, so any plan that assumes "my agent can read the code from an email" is a phase-2 assumption.
