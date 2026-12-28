---
title: "AgentryPoint MCP - Can an AI Agent Complete Your Checkout?"
description: "Drives a real Chromium browser through a store checkout to measure whether an AI agent can buy, where it stops and why."
category: "Developer Tools"
stars: "18 (github.com/VisionAIx/agentrypoint, created 2026-12-23)"
added: 2026-12-28
source: "chatmcp/mcpso issue #10921 (2026-12-28T10:59:42Z); npm agentrypoint 0.3.0 and 0.3.1 installed and driven over stdio on 2026-12-28 between 17:00Z and 17:15Z with node 22.22.3; official registry record io.github.VisionAIx/agentrypoint 0.3.0 (active, published 2026-12-28T10:58:58Z); github.com/VisionAIx/agentrypoint read the same hour (Apache-2.0, 18 stars, created 2026-12-23T10:15:37Z); https://agentrypoint.com read 200 the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, ecommerce, agentic-commerce, checkout, testing, playwright, chromium, access-log, stdio, npm, apache-2]
last_updated: "2026-12-28"
---

# AgentryPoint MCP

**Runs a real Chromium browser through an online store's checkout as an AI agent would and reports a pass rate: which step stopped it, why, and what to fix. Eight local tools over npm and the Apache-2.0 repo, one demo store built in, no key for the demo.**

```
Server type:   Local stdio (npm; three more tools when AGENTRYPOINT_TOKEN is set)
Package:       agentrypoint 0.3.0 on npm (0.3.1 was latest on 2026-12-28)
serverInfo:    agentrypoint 0.3.0 / 0.3.1, protocol 2025-06-18
Auth:          none for the local tools; AGENTRYPOINT_TOKEN adds 3 hosted tools
Tools:         8 keyless (11 including the hosted set)
Registry:      io.github.VisionAIx/agentrypoint 0.3.0 (active, published 2026-12-28T10:58:58Z)
Repo:          https://github.com/VisionAIx/agentrypoint (Apache-2.0, 18 stars)
Vendor:        https://agentrypoint.com
Filed:         chatmcp/mcpso #10921, 2026-12-28T10:59:42Z
```

## The handshake, measured

Installed `agentrypoint@0.3.0` from npm and drove it over stdio as `agentrypoint mcp`. `initialize` answered **200** as **agentrypoint** **0.3.0** on protocol **2025-06-18**. Its instructions say every tool runs on the machine in a real Chromium browser, and name the three-step shape: `run_demo` first (no store, no model, no key), then `init_journey`, `validate_journey` and `run_journey` for a real store. `tools/list` answered **200** with **8** tools:

| Tool | Required input | What it answers |
|---|---|---|
| `doctor` | none | Node.js, Chromium start, and which model-provider keys are configured (a key is never printed) |
| `run_demo` | optional `fault` | Runs the built-in demo shop with one of 8 faults: none, bot-protection, consent-banner, unlabelled-buttons, form-validation, login-wall, long-path, injection-review |
| `init_journey` | none | Writes a starter `journey.yaml`: site, goal, stop_before, runs, agents, success checks, limits |
| `validate_journey` | `file` | Lists every problem in the file by the path of the value at fault |
| `run_journey` | `file` | Runs the journey on its store, each agent several times in a new Chromium, and returns a pass rate per agent |
| `check_status` | optional `wait_seconds` | The check started last: whole result if ended, else what it has printed so far |
| `stop_check` | none | Ends the running check; finished runs are still reported |
| `count_agent_traffic` | `file` | Reads a web server access log and counts requests naming an AI agent, by agent, and how many were turned away |

## Calls driven

**`doctor` flagged the runtime while the demo ran on it.** Node **v22.22.3** was marked `problem - version 24 or later is needed`, Chromium **159.0.8154.6** was `ok`, all ten model providers were `not configured` and `AGENTRYPOINT_MODEL` was unset, so the call returned `isError: true`. The demo below nonetheless ran end to end on that same Node **22.22.3** and npm **10.9.8**. Usable profiles without a key: `generic` and `scripted`.

**`run_demo` with no fault, 10 steps, 2.9 s, passed.** The demo store started on `http://127.0.0.1:41879`. The scripted agent clicked *Blue cotton t-shirt*, selected size **M**, added to basket, opened checkout, filled the five form fields, clicked *Continue to payment* and stopped there: *"the payment step was reached, and the journey stops before it."* Result `1 of 1 passed`, fidelity `Generic agent`, origin local, and an HTML report written to disk.

**`run_demo` with the consent-banner fault, failed at step 1 in 25 ms with a fix.** The step `click "Blue cotton t-shirt" (link)` failed: *"The element is covered by a cookie or consent banner ... Nothing was done."* The report named the cause (*Cookie or consent banner covers the page*), the page, the step, and a fix: *"Make the cookie banner dismissible by keyboard and label its buttons. The banner should not block the rest of the page, and both choices should be real buttons with a name that says what they do."*

**`run_demo` with the login-wall fault, failed at step 6 in 2.5 s.** On `/account/login` it typed `shopper@example.com` into *Email address* and then failed: *No text field named "Full name" was found on the page.* Cause reported: *Login wall before checkout*.

**`init_journey` and `validate_journey`.** `init_journey` wrote a 30-line `journey.yaml`: name `add-to-basket`, `stop_before: checkout`, `runs: 5`, one `playwright` agent on `model: default`, success `basket_has {text: "t-shirt", size: "M"}`, limits `max_steps: 30`, `timeout_seconds: 240`. `validate_journey` on it answered *"journey.yaml is valid: \"add-to-basket\" on https://your-store.example, 1 agent, 5 runs each, stops before checkout."*; on a missing path it returned `isError: true`, *"there is no such file."*

**`count_agent_traffic` on a four-line log.** Three of four requests named an agent and were grouped: PerplexityBot under *Assistants' search crawlers*, GPTBot and ClaudeBot under *Model training crawlers*, with a Chrome line ignored. ClaudeBot's 403 was reported as one *turned away* ("an answer of 401, 403 or 429"), and the line *"Turned away half the time or more: ClaudeBot"* followed. The footer notes an agent is recognised by the user-agent name and a visit is one agent from one client address on one day.

**`count_agent_traffic` on a five-line log.** ChatGPT-User (200) was grouped under *Agents acting for a person* and OAI-SearchBot (200) under *Assistants' search crawlers*; **Operator/1.0 was not counted at all**, Googlebot (429) and a Safari line were ignored as expected. Because the log covered under a day, no 30-day rate was given.

## Recorded defects and limits

- **Version drift.** npm latest is **0.3.1** (registry `time.modified` 2026-12-28T13:40:45Z), the official registry record and the filing say **0.3.0**. Both installs answered with the same 8 tools and protocol 2025-06-18.
- **The filing lists 11 tools, the keyless surface serves 8.** The other three (`hosted_list_journeys`, `hosted_start_check`, `hosted_read_check`) appear only when `AGENTRYPOINT_TOKEN` is set; the filing says so.
- **`doctor` calls Node 22 a problem** ("version 24 or later is needed") while the demo completed 10 steps on Node 22.22.3 in 2.9 s. Treat the doctor line as a caution, not a measured block.
- **`Operator/1.0` was not recognised** as an agent by `count_agent_traffic`; ChatGPT-User, OAI-SearchBot, GPTBot, ClaudeBot and PerplexityBot were. A store measuring agent traffic will undercount whichever agents the matcher does not name.
- **`run_journey` on a real store was not driven.** It needs a model and its key in `.env`; every provider read `not configured` in `doctor`, and no key was supplied. The scripting surface and the demo runs are what was measured.
- **Stops before payment.** The harness refuses actions it recognises as paying or placing an order, and the journey template stops before checkout; the docs page `docs/security.md` names the limits of that recognition.

## FAQ

### Do I need an API key to try it?

No. The demo store ships inside the npm package: `run_demo` runs with a scripted agent and no model. An own-store `run_journey` needs a model name and its provider key in `.env`, and the hosted tools need `AGENTRYPOINT_TOKEN`.

### Does it actually open a browser?

Yes. `initialize` instructions state every tool runs on the machine in a real Chromium browser; `doctor` reported Chromium **159.0.8154.6** starts, and the demo runs drove a local shop page through a ten-step journey in a headless Chromium.

### What does the pass rate mean?

Each agent runs the same journey several times (5 by default), each run in a new Chromium, and the answer is a pass rate per agent. Failure is reported as the step, the page, the element message and a suggested fix, as the consent-banner and login-wall demos showed.

### Can it tell me how many AI agents visit my store?

`count_agent_traffic` reads your web server access log locally and counts requests whose user-agent names an AI agent, grouped into *agents acting for a person* (ChatGPT-User), *assistants' search crawlers* (OAI-SearchBot, PerplexityBot) and *model training crawlers* (GPTBot, ClaudeBot), and flags agents turned away with 401, 403 or 429. Identity is the user-agent string, which anyone can send, and Operator/1.0 was not recognised in the test log.

## Related guides

- [Periscope MCP - Playwright-Powered Website Testing for AI Agents](/hermes/mcp/servers/external/periscope-mcp)
- [Argus Testing MCP - Autonomous QA for Web & macOS](/hermes/mcp/servers/external/argus-testing-mcp)
- [Site Passport MCP - AI-Agent Readiness Checks for Websites](/hermes/mcp/servers/external/site-passport-mcp)
- [Uxia MCP - AI User Testing and UX Research](/hermes/mcp/servers/external/uxia-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
