---
title: "Effect-TS Skills - Effect v4 Patterns and Scaffolds Setup"
description: "joelhooks/effectts-skills: 1.1K combined installs across 1 indexed listing; idiomatic Effect v4 TypeScript patterns, scaffolds and slash commands."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/joelhooks-effectts-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "effect", "typescript", "functional programming"]
---

# Effect-TS Skills - Setup Guide

**Source:** [joelhooks/effectts-skills](https://www.skills.sh/joelhooks/effectts-skills) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 49 stars, no LICENSE file, `main` branch, last pushed 2026-05-20, a single skill at `skills/effect-ts/SKILL.md` with 10 reference docs, plus a Pi extension and hooks (17 files).
**Category:** TypeScript / Effect functional programming
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Joel Hooks ships an Effect-TS plugin with comprehensive Effect v4 skills and smart context injection for the Pi agent. The extension detects Effect projects by scanning `package.json`, injects relevant patterns while you read Effect code, and provides scaffold tools and slash commands.

The skill covers the patterns that trip up new Effect users: ServiceMap.Service, layers and dependency injection, Schema.TaggedErrorClass errors, Schema.Class data modeling, @effect/vitest testing, effect/unstable/http clients, effect/unstable/cli tools, config and observability. It is built from three upstream sources: kitlangton/effect-solutions, the canonical effect-ts/effect monorepo, and artimath/effect-skills.

## Installation

```bash
# Pi (extension + skills)
pi install https://github.com/joelhooks/effectts-skills

# Claude Code (plugin + skills)
npx plugins add joelhooks/effectts-skills

# Just the skills (any agent)
npx skills add joelhooks/effectts-skills
```

The Pi route also installs the extension, which adds smart context injection, the `/effect:docs`, `/effect:service` and `/effect:test` commands, and the `effect_scaffold` and `effect_docs` tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| effect-ts | 1,059 | Write idiomatic Effect v4 TypeScript: services, layers, schemas, errors, testing, HTTP, CLI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Effect is a strongly opinionated TypeScript framework, and its idioms do not map cleanly onto generic TypeScript advice: tagged errors, service layers, branded types and dual error models are patterns a general-purpose agent gets wrong by default. A skill that encodes the official v4 practices from the effect-ts source tree converts those failures into correct, idiomatic code.

The progressive disclosure is the design worth copying. The SKILL.md holds the core patterns, and ten reference files cover one topic each (services-and-layers, data-modeling, error-handling, testing, http-clients, cli, config, processes, setup, schema-decisions), so an agent loads only the slice it needs instead of the whole manual.

The scaffold tools turn boilerplate into one call: generate a service with a layer and test layer, or a test scaffold with @effect/vitest. For a builder who wants an agent to produce Effect code that survives review, that removes the highest-friction step in the workflow.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a Config service" | The effect_scaffold tool generates the service with a layer and test layer. |
| "How do I model a tagged error?" | Loads error-handling reference: TaggedErrorClass, catchTag, TypeId and refail. |
| "Set up @effect/vitest for this" | The effect_scaffold tool emits a test scaffold with the right imports. |
| "Add an HTTP client with retries" | Loads http-clients reference for effect/unstable/http requests and middleware. |
| "Class vs Struct for this schema?" | Loads schema-decisions reference with the decision flowchart. |
| "Review my Effect code" | The skill applies ServiceMap.Service, Effect.gen and Layer composition conventions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/joelhooks/effectts-skills/main/skills/effect-ts/SKILL.md | head -12
```

The skill and its ten reference files live under `skills/effect-ts/`; the Pi extension and hooks sit alongside them at the repository root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| effect-ts | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listing: 2 Pass, 1 Warn (Socket) and 0 Fail. The skill is documentation-heavy and does not run a network service, but review the hooks before enabling the Pi extension in production.

## Limitations

- Snapshot data, verified 2026-12-20: 1,059 combined installs across 1 indexed listing; 49 GitHub stars; no LICENSE file; last pushed 2026-05-20. Counts drift over time.
- The repo README states MIT, but the repository carries no LICENSE file and GitHub reports no license; treat licensing as unconfirmed.
- Last pushed 2026-05-20; the skill targets Effect v4 and may lag behind newer Effect releases.
- The smart context injection and slash commands are Pi- and Claude Code-specific; the plain skill layer is the portable part.
- The repo merges patterns from three upstream sources; attribute a specific pattern before assuming it is canonical.

## Related

- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup)
- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup)
- [Agent-XLSX - Excel CLI for Agents Setup](/hermes/skills/catalog/apetta-agent-xlsx-setup)
- [AvdLee Swift Testing Skill - XCTest Migration Setup](/hermes/skills/catalog/avdlee-swift-testing-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the scaffold tools for boilerplate (services, schemas, errors, tests) instead of letting the model invent it from memory.
- Read schema-decisions first when choosing Class, Struct or TaggedClass; the decision flowchart prevents a rewrite later.
- Load one reference per task; the ten files are split by topic so you never need the whole manual at once.
- Treat ServiceMap.Service and Layer composition as the default patterns; the skill cites the Effect source for each one.
- Keep testing close to the code with @effect/vitest and TestClock for time-dependent logic.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
