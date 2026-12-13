---
title: "AG-UI Skills - Agent-User Interaction Protocol Setup"
description: "Setup guide for ag-ui-protocol/ag-ui: 0.6K combined installs across 23 listings; skills for building and extending the AG-UI .NET SDK and protocol."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ag-ui-protocol-ag-ui/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "agent protocol", "dotnet", "generative ui"]
---

# AG-UI Skills - Setup Guide

**Source:** [ag-ui-protocol/ag-ui](https://www.skills.sh/ag-ui-protocol/ag-ui) via skills.sh - 0.6K combined installs across 23 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 22,869 stars, MIT license, `main` branch, last pushed 2026-12-12. The 23 indexed skills live across three trees: `.github/skills/` (13 .NET SDK contributor skills), `sdks/dotnet/plugins/ag-ui-dotnet/skills/` (nine .NET SDK skills packaged as the `ag-ui-dotnet` Claude Code plugin), and `skills/ag-ui-a2ui-integration/`. `.claude-plugin/marketplace.json` ships only the `ag-ui-dotnet` plugin.

**Category:** Agent-user interaction protocol (AG-UI: event-based protocol connecting agents to frontend apps, plus the .NET SDK contributor skills)

**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

ag-ui-protocol/ag-ui is the home of AG-UI, the open event-based protocol that standardizes how AI agents connect to user-facing applications. Agents stream tokens, call tools mid-response, update shared state, pause for a human and spawn subagents; AG-UI replaces each framework's custom wiring with one bi-directional event stream, so the same agent can power a web app, mobile app, terminal or Slack. AG-UI 1.0 has a stable, frozen spec backed by a JSON Schema, with TypeScript, Python and .NET SDKs generated from it; the repo carries an MIT license and 22,869 GitHub stars.

The 23 indexed skills are almost entirely .NET SDK contributor skills: they encode how to build, test, document and extend the AG-UI .NET SDK (AGUI.Abstractions, AGUI.Client, AGUI.Server, AGUI.Formatting, AGUI.Protobuf). One skill, ag-ui-a2ui-integration, covers wiring A2UI rendering into any AG-UI-supported framework. The skills live in `.github/skills/`, `sdks/dotnet/plugins/ag-ui-dotnet/skills/`, and `skills/`.

## Installation

```sh
npx create-ag-ui-app@latest
```

This scaffolds a frontend (CopilotKit on Next.js, or a terminal client) wired to the agent framework you pick. The generated templates call OpenAI, so set `OPENAI_API_KEY` before `npm run dev`.

That command builds an app on the protocol; it does not install the skills. The nine .NET SDK skills are distributed as a Claude Code plugin (`ag-ui-dotnet`), declared in `.claude-plugin/marketplace.json` with source `sdks/dotnet/plugins/ag-ui-dotnet`. The remaining 14 listings live in repo-local trees (`.github/skills/` contributor skills and `skills/ag-ui-a2ui-integration/`) and are read in place rather than installed.

For direct protocol use without the skills, install the SDK for your language:

```sh
npm install @ag-ui/client        # TypeScript
pip install ag-ui-protocol       # Python
dotnet add package AGUI.Client   # .NET
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ag-ui-a2ui-integration | 67 | Add A2UI rendering to any AG-UI-supported framework or custom app, scaffolding or adapting integrations to emit A2UI surfaces. |
| agui-dotnet-wire-types | 26 | Add or modify a wire/protocol type in the .NET SDK: events, messages, content parts, the AOT serializer context, or JSON converters. |
| agui-playwright-validate | 25 | Manually validate a running web app or docs site with the Playwright MCP server: navigate, assert, screenshot, check console errors. |
| agui-dotnet-troubleshoot | 25 | Diagnose and fix a misbehaving .NET app: history truncation, null ConversationId, unknown-tool errors, 406 responses, interrupt resume. |
| agui-dotnet-streaming-chat | 25 | Bootstrap a first streaming-chat app with the .NET SDK packages, stateless or hosted agents, client plus server. |
| agui-dotnet-shared-state | 25 | Share structured, evolving state between an agent and its client via snapshots and JSON Patch deltas. |
| agui-dotnet-server-tools | 25 | Expose server-side C# tools an agent can call, with AOT-safe arguments and concurrent invocation. |
| agui-dotnet-reasoning | 25 | Surface a reasoning model's intermediate thoughts separately from its final answer across turns. |
| agui-dotnet-protobuf | 25 | Use the protobuf wire transport instead of SSE, negotiated via the Accept header with SSE fallback. |
| agui-dotnet-multimodal | 25 | Send images, audio, PDFs and other binary content to a vision or multimodal model. |
| agui-dotnet-human-in-the-loop | 25 | Gate a tool behind approval or interrupt a run to collect input, then resume. |
| agui-dotnet-client-tools | 25 | Expose client-side frontend tools the client executes and feeds results back from. |
| agui-dojo | 25 | Run the Dojo demo viewer locally and wire the .NET SDK in as a dojo integration. |
| agui-cross-sdk-parity | 25 | Keep the .NET SDK at feature and wire-format parity with the TypeScript and Python reference SDKs. |
| agui-dotnet-unit-tests | 24 | Author unit tests for the .NET SDK: serialization round-trips, protobuf codecs, client builder and server conversion tests. |
| agui-dotnet-transport | 24 | Add or modify a wire transport or event-stream encoding: protobuf codec, SSE framing, content negotiation. |
| agui-dotnet-sdk-docs | 24 | Author and validate the .NET SDK docs pages on docs.ag-ui.com under the .NET nav group. |
| agui-dotnet-sample-step | 24 | Add a GettingStarted sample Step (Server plus Client pair) demonstrating one protocol feature. |
| agui-dotnet-integration-tests | 24 | Write integration tests: SSE or protobuf streaming, ChatResponseUpdate mapping, multi-turn conversations. |
| agui-dotnet-feature-workflow | 24 | Orchestrator for implementing a feature or change in the .NET SDK, routing to the focused sibling skills. |
| agui-dotnet-cross-language-tests | 24 | Author cross-language interop tests proving .NET wire compatibility with the TypeScript SDK. |
| agui-dotnet-code-review | 24 | Review C#/.NET SDK changes against AOT, package-boundary, PublicAPI and wire-compatibility rules. |
| agui-dotnet-agents-sync | 24 | Keep sdks/dotnet/AGENTS.md and docs/architecture.md in sync with the code tree after refactors. |

All 23 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

AG-UI matters to a Hermes agent in two ways. First, it is the protocol that lets the agent's output surface in a real frontend: instead of a framework-specific message shape, the agent emits typed events (lifecycle, text, tool calls, state, reasoning, subagents) that any AG-UI client renders, whether web, mobile, terminal or Slack. Second, the skill set is a worked example of contributor discipline: the .NET SDK skills encode a specific house style (AOT-safe serialization, a no-ASP.NET boundary in src/, the PublicAPI analyzer workflow, wire compatibility with the TypeScript reference) and route every change through a defined workflow rather than leaving it to memory. For a Hermes agent that builds on the .NET SDK, these skills are the difference between a change that compiles and a change that stays wire-compatible, AOT-safe and documented. For an agent that only needs to move data between an agent and an app, AG-UI is the runtime protocol worth knowing alongside MCP (tools) and A2A (agent-to-agent).

## Usage

| You say | What happens |
|---|---|
| "Scaffold an AG-UI app" | `npx create-ag-ui-app@latest` generates a CopilotKit or terminal frontend wired to a framework you pick. |
| "Add a new event type to the .NET SDK" | agui-dotnet-wire-types walks the AOT-safe type, JSON converter and PublicAPI steps. |
| "How do I implement this .NET feature?" | agui-dotnet-feature-workflow routes the change through the focused sibling skills. |
| "Test the .NET SDK against the TypeScript SDK" | agui-dotnet-cross-language-tests adds a wire-parity interop test in both directions. |
| "Validate this docs page in a browser" | agui-playwright-validate drives the Playwright MCP server to assert, screenshot and check console errors. |
| "Pause the agent for user approval" | agui-dotnet-human-in-the-loop gates a tool behind approval or interrupts a run for input. |
| "Review this .NET PR" | agui-dotnet-code-review runs a phased, rule-by-rule review against the SDK house style. |

## Verification

Probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/ag-ui-protocol/ag-ui/main/skills/ag-ui-a2ui-integration/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ag-ui-a2ui-integration | Pass | Pass | Pass |
| agui-dotnet-wire-types | Pass | Pass | Pass |
| agui-playwright-validate | Pass | Pass | Warn |
| agui-dotnet-troubleshoot | Pass | Pass | Pass |
| agui-dotnet-streaming-chat | Pass | Pass | Warn |
| agui-dotnet-shared-state | Pass | Pass | Pass |
| agui-dotnet-server-tools | Pass | Pass | Pass |
| agui-dotnet-reasoning | Pass | Pass | Pass |
| agui-dotnet-protobuf | Pass | Pass | Pass |
| agui-dotnet-multimodal | Pass | Warn | Pass |
| agui-dotnet-human-in-the-loop | Pass | Pass | Warn |
| agui-dotnet-client-tools | Pass | Warn | Fail |
| agui-dojo | Pass | Pass | Pass |
| agui-cross-sdk-parity | Pass | Pass | Pass |
| agui-dotnet-unit-tests | Pass | Pass | Pass |
| agui-dotnet-transport | Pass | Pass | Warn |
| agui-dotnet-sdk-docs | Pass | Pass | Pass |
| agui-dotnet-sample-step | Pass | Pass | Pass |
| agui-dotnet-integration-tests | Pass | Pass | Pass |
| agui-dotnet-feature-workflow | Pass | Pass | Pass |

## Limitations

- Snapshot data, verified December 12, 2026: 609 combined installs across 23 indexed listings; 22,869 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.
- The security sample covers 20 of the 23 indexed listings; agui-dotnet-agents-sync, agui-dotnet-code-review and agui-dotnet-cross-language-tests have no published verdicts here.
- The install index outruns the packaged plugin: `.claude-plugin/marketplace.json` ships only the nine .NET SDK skills; the `.github/skills/` and `skills/` trees are repo-local and not installable as a plugin.
- Most skills are contributor-focused on the .NET SDK (sdks/dotnet); only ag-ui-a2ui-integration targets app developers directly.

## Related

- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup)
- [mcp2cli - MCP, OpenAPI and GraphQL CLI Setup](/hermes/skills/catalog/knowsuchagency-mcp2cli-setup)
- [Three-Agent Bridge Protocol Setup Guide](/hermes/skills/catalog/three-agent-bridge-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx create-ag-ui-app@latest` first if you want a working app; the skills are for extending the SDK, not for scaffolding.
- Route every .NET change through agui-dotnet-feature-workflow so you do not skip a definition-of-done step (code, AOT serialization, tests, docs, AGENTS.md sync).
- The TypeScript SDK is the wire-format oracle: when in doubt, match it, not the .NET fixture you just wrote.
- Use agui-dotnet-troubleshoot to inspect the raw event stream (curl SSE frames, RawEvent) before guessing at a fix.
- Read the three repo-local SKILL.md files directly (for example `.github/skills/agui-dotnet-code-review/SKILL.md`) since those listings are not in the packaged plugin.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
