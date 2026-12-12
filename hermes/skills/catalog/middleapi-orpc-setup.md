---
title: "oRPC Skills - Typesafe API Setup"
description: "Setup guide for middleapi/orpc: 2.0K combined installs across 4 listings; oRPC typesafe API skills for contracts, OpenAPI, and tRPC migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/middleapi-orpc-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "rpc", "openapi"]
---

# oRPC Skills - Setup Guide

**Source:** [middleapi/orpc](https://www.skills.sh/middleapi/orpc) via skills.sh - 2.0K combined installs across 4 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 5,825 stars, MIT license, `main` branch, last pushed 2026-12-09. Four skills under `skills/` (orpc, orpc-contract, orpc-openapi, orpc-migrate); the repo also carries a separate blume docs skill set under `.agents/skills/` and `.claude/skills/` that is not part of the skills.sh index.
**Category:** TypeScript typesafe API framework (RPC, contracts, OpenAPI)
**Quality Tier:** 🟠 Community - 2 Fail cells (orpc and orpc-migrate both fail the Gen Agent Trust Hub) and 1 Warn cell (orpc-contract on Snyk) across 4 sampled verdicts.

oRPC is a TypeScript framework for building end-to-end typesafe APIs: write the API once as plain TypeScript functions and get a fully typed client, a REST API with an OpenAPI document, and MCP tools for AI agents, with no code generation. The four skills map to the framework's own surfaces: core builder and serving, contract-first design, OpenAPI exposure, and migration.

The skills bias toward retrieval from the oRPC docs over pre-trained knowledge, because pre-trained models describe oRPC v1 and are wrong for v2. Each skill routes to its sibling for the cases it does not cover.

## Installation

The README documents the framework rather than the skills; the skills are distributed through the skills.sh listing:

```bash
npx skills add middleapi/orpc
npx skills add middleapi/orpc --list
```

Install individual skills:

```bash
npx skills add middleapi/orpc --skill orpc
npx skills add middleapi/orpc --skill orpc-contract
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| orpc | 620 | Build, serve, and call end-to-end typesafe APIs with oRPC v2: os procedures, routers, middleware and context, ORPCError, RPCHandler adapters, server and client clients, TanStack Query, and SSE streaming. |
| orpc-contract | 483 | Design oRPC v2 APIs contract-first with oc from @orpc/contract, implement them with implement from @orpc/server, and consume the contract from typesafe clients. |
| orpc-openapi | 482 | Expose an oRPC router as a spec-compliant OpenAPI HTTP API: openapi() routes, OpenAPIHandler, Smart Coercion, OpenAPILink, OpenAPIGenerator, and Scalar or Swagger docs. |
| orpc-migrate | 395 | Migrate existing codebases to current oRPC: tRPC to oRPC (incremental wrapping or full rewrite) and oRPC v1 to v2 with package renames and a safe order of operations. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

oRPC is a case where pre-trained knowledge is actively wrong: models trained on oRPC v1 will emit v1 idioms for a v2 project. The orpc skill says so up front and tells an agent to load it even for a one-procedure change, which is exactly the discipline a Hermes agent needs when the correct answer lives in current docs rather than training data.

The four-way split keeps each skill narrow: orpc for building and serving, orpc-contract for defining the contract as a single source of truth, orpc-openapi for REST exposure and spec generation, and orpc-migrate for tRPC or v1 upgrades. Cross-references between the skills route an agent to the right one instead of letting it cram everything into the core skill.

## Usage

| You say | What happens |
|---|---|
| "Build a typesafe API in this project" | orpc defines procedures with the os builder and serves them via RPCHandler. |
| "Design this API contract-first" | orpc-contract defines the contract with oc and implements it with implement. |
| "Expose my oRPC router as OpenAPI" | orpc-openapi adds openapi() routes, the handler, and Scalar or Swagger docs. |
| "Migrate this tRPC project to oRPC" | orpc-migrate wraps the tRPC router incrementally or maps a full rewrite. |
| "Upgrade oRPC v1 to v2" | orpc-migrate applies the package renames and breaking-change order of operations. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/middleapi/orpc/main/skills/orpc/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Two of the 4 sampled skills carry a Fail cell on the Gen Agent Trust Hub (orpc and orpc-migrate), and one carries a Warn cell on Snyk (orpc-contract), so review those pages before relying on the skills in production.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| orpc | Fail | Pass | Pass |
| orpc-contract | Pass | Pass | Warn |
| orpc-openapi | Pass | Pass | Pass |
| orpc-migrate | Fail | Pass | Pass |

The sample covers all 4 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 1,980 combined installs across 4 indexed listings; 5,825 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- Two of 4 sampled verdicts carry a Fail cell on the Gen Agent Trust Hub (orpc and orpc-migrate), so production use should wait on a closer review of those skills.
- The README documents the framework rather than the skills; the skills.sh listing is the distribution path.
- The repo also ships a separate blume docs skill set under `.agents/skills/` and `.claude/skills/` that is not part of the skills.sh index.

## Related

- [Vercel AI SDK Skills - TypeScript AI Development Setup](/hermes/skills/catalog/vercel-ai-skills-setup)
- [Mastra AI Skills - TypeScript Agent Framework Setup](/hermes/skills/catalog/mastra-ai-skills-setup)
- [19 Matt Pocock TypeScript Skills for Hermes Agent](/hermes/skills/catalog/mattpocock-skills-setup)
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the orpc skill even for a one-procedure change; pre-trained knowledge describes v1.
- Use orpc-contract for contract-first work and orpc-openapi for REST exposure; the core skill covers plain RPC.
- For tRPC or v1 migrations, prefer orpc-migrate over the core skill.
- Trust retrieval from orpc.dev docs over pre-trained knowledge in every one of these skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
