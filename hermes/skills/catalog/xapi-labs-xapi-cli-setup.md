---
title: "xAPI CLI - Agent-Friendly API Discovery and Calls Setup"
description: "xapi-labs/xapi-cli: 0.4K combined installs across 3 listings; xapi-to CLI for discovering and calling APIs and deploying Workers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xapi-labs-xapi-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "api", "cli", "cloudflare workers"]
---

# xAPI CLI - Setup Guide

**Source:** [xapi-labs/xapi-cli](https://www.skills.sh/xapi-labs/xapi-cli) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-16, three skills at skills/<name>/SKILL.md alongside the full TypeScript CLI in src/.
**Category:** API discovery / CLI tooling / Workers deployment
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

xapi-labs/xapi-cli is the home of xapi-to, an agent-friendly command-line interface for the xAPI platform (https://xapi.to) that lets an agent discover and call capabilities and APIs from the terminal. It bundles three skills: xapi (call social, search, crypto, domains, AI, and SMS services), xapi-provider (register and operate API provider services), and xapi-workers (deploy and operate applications on xAPI-managed Cloudflare Workers for Platforms).

The CLI is a full TypeScript project with a large test suite, sandbox lifecycle commands, OAuth binding, provider management, and hosted Workers commands. It runs on Node.js 18.17+ for the published CLI; Bun is only required for local source development and tests.

## Installation

Run the CLI without installing:

```bash
npx xapi-to --help
```

Or install globally:

```bash
npm install -g xapi-to
```

Teach an agent the xAPI skill:

```bash
npx skills add xapi-labs/xapi-cli
```

Providers and Workers projects install the other two skills explicitly:

```bash
npx skills add xapi-labs/xapi-cli --skill xapi-provider
npx skills add xapi-labs/xapi-cli --skill xapi-workers
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xapi | 255 | Access real-time external data, cloud sandboxes, and hosted Workers: social platforms, domains and DNS, crypto, BlockPI RPC, Binance Web3, search, AI generation, and SMS. |
| xapi-provider | 51 | Register and operate xAPI provider services through the CLI: HTTP, streaming, AI, and WebSocket services with auth, billing, revisions, publishing, and rollback. |
| xapi-workers | 48 | Deploy and operate apps on xAPI-managed Cloudflare Workers for Platforms: preview and production deployment, KV, D1, R2, Durable Objects, Queues, Workflows, and logs. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Calling a third-party API from an agent usually means writing a bespoke client per service, handling auth and billing, and guessing parameter schemas. xapi-to collapses that into one workflow: search for the action, read its schema with `get`, then `call` it with the right input, all through a single CLI and a scoped key.

For Hermes specifically, the skills turn that CLI into guidance the agent can follow: the xapi skill walks social, search, crypto, and AI calls; xapi-provider walks registering a service with OpenAPI import, config, submit, and wait; xapi-workers walks deploying a JavaScript agent to hosted Workers with explicit preview-to-production promotion and rollback.

The sandbox commands add a safe cloud compute path: `sandbox run` applies a default hourly ceiling and terminates the instance even on failure, which is the kind of guardrail a long-running agent needs before spending on arbitrary compute.

## Usage

| You say | What happens |
|---|---|
| `What is the price of BTC?` | The xapi skill guides xapi-to to call crypto.token.price after a key is set. |
| `Search tweets about a topic` | Binds a Twitter OAuth account, then calls twitter.search. |
| `Register a new API provider service` | The xapi-provider skill walks import, configure, submit, and wait for publication. |
| `Deploy this agent as a persistent Worker` | The xapi-workers skill walks init, plan, push, and promote to production. |
| `Run a one-shot command in a sandbox` | Runs xapi-to sandbox run --command with automatic cleanup and a cost ceiling. |

## Verification

Probe a skill before installing. The SKILL.md at skills/xapi/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/xapi-labs/xapi-cli/main/skills/xapi/SKILL.md | head -20
```

The other two skills sit at skills/xapi-provider/SKILL.md and skills/xapi-workers/SKILL.md. After installing the CLI, confirm connectivity with `xapi-to config health`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xapi | Pass | Pass | Fail |
| xapi-provider | Pass | Pass | Fail |
| xapi-workers | Pass | Pass | Warn |

The sample covers 3 of 3 indexed listings. Two skills carry a Fail cell on Snyk: xapi and xapi-provider. xapi-workers carries Warn on Snyk. All three pass both the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-16: 354 combined installs across 3 indexed listings; 16 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- Two of three skills carry a Snyk Fail (xapi and xapi-provider); review the scanner findings on skills.sh before production use.
- The CLI needs an xAPI account and API key; capability calls are billed, and some services need OAuth bindings before use.
- The published CLI requires Node.js 18.17+; Bun is only for local source development and tests.
- The key file at ~/.xapi/config.json and any topup payment URL are sensitive and must not be shared publicly.

## Related

- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)
- [Maton API Gateway Skill - Managed Auth Setup](/hermes/skills/catalog/maton-ai-api-gateway-skill-setup)
- [Apideck API Skills - 146 Connector Unified API Setup](/hermes/skills/catalog/api-skills-setup)
- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Register first with `xapi-to register`, then verify with `xapi-to config health` before any calls.
- Always `xapi-to get <action-id>` before `xapi-to call` so the schema drives the parameters.
- Use `--format table` for human-readable listings and `--format json` for scripts and structured error handling.
- Prefer `sandbox run` over a manual create/exec/terminate loop; it enforces a cost ceiling and cleans up on failure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
