---
title: "Alexander Zuev Agent Skills - Architecture Setup"
description: "alexander-zuev/agent-skills: 3.3K combined installs across 6 listings; software architecture skills for coding agents (DDD, CQRS, hexagonal design)."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alexander-zuev-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "software architecture", "typescript", "cloudflare"]
---

# Alexander Zuev Agent Skills - Setup Guide

**Source:** [alexander-zuev/agent-skills](https://www.skills.sh/alexander-zuev/agent-skills) via skills.sh - 3.3K combined installs across 6 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [alexander-zuev/agent-skills](https://github.com/alexander-zuev/agent-skills), 0 stars, Apache-2.0 license, branch main, last pushed 2026-11-30, not archived. Skills live under `skills/<name>/SKILL.md` (typescript-standards, product-research, cloudflare-backend, composition-root, tech-spec, and tanstack-frontend); cloudflare-backend, tanstack-frontend, and typescript-standards also ship references/ subdirectories.

**Category:** Software architecture skills for coding agents: DDD, CQRS, hexagonal design, and Feature-Sliced frontends.

**Quality Tier:** 🟠 Orange. 15 Pass, 2 Warn, 1 Fail across 6 sampled skills; tanstack-frontend carries a Gen Agent Trust Hub Fail, product-research and cloudflare-backend carry Snyk Warns.

alexander-zuev/agent-skills is a single-author repo that packages software architecture rules for coding agents: DDD, CQRS, hexagonal design, and Feature-Sliced frontends. The six skills split into a TypeScript domain-modeling core (typescript-standards, composition-root), a Cloudflare Workers backend path (cloudflare-backend), a React/TanStack frontend path (tanstack-frontend), a spec-before-code step (tech-spec), and an idea-validation step (product-research).

The README is explicit that these are the rules the author enforces in review and uses daily on his own products; the repo has 0 stars and should be read as one practitioner's architecture stance, not community consensus. All six listings sit between 532 and 564 installs.

## Installation

Any agent that supports the Agent Skills format:

```bash
npx skills add alexander-zuev/agent-skills
```

Add `-s <skill>`, `-g`, or `-a <agent>` to narrow the install. Claude Code plugin:

```bash
/plugin marketplace add alexander-zuev/agent-skills
/plugin install agent-skills@agent-skills
```

Cloud agents, in the environment setup script:

```bash
npx skills add alexander-zuev/agent-skills -g -y
```

claude.ai users can upload a zip from the latest release in Settings, Capabilities, Skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| typescript-standards | 564 | Domain modeling and module design in TypeScript: DDD roles, ports and adapters, branded types, tagged errors, and tests through real seams. |
| product-research | 557 | Validate product ideas from Reddit pain points, competitor reviews, and market signals, with a scored list. |
| cloudflare-backend | 536 | DDD and CQRS backends on Cloudflare Workers: thin entrypoints, message bus, unit of work, outbox, and idempotency. |
| composition-root | 535 | Dependency injection for Cloudflare Workers: one composition root and binding adapters behind ports. |
| tech-spec | 532 | Typed architecture spec before code: alternatives, contracts, call stacks, and a test plan. |
| tanstack-frontend | 532 | React and TanStack Start frontends with Feature-Sliced Design, Fowler's component layers, and query and mutation factories. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent skills teach tool use; this repo teaches architecture discipline. The core claim is that coding agents write code that runs but does not last, and that skills can make them follow the structure a senior engineer enforces in review. typescript-standards is the most transferable artifact: it encodes parse-don't-validate, branded types, tagged errors, domain/service/adapter roles, and tests through real seams, all of which an agent can apply to any TypeScript codebase. cloudflare-backend and composition-root show how to carry DDD and CQRS onto Cloudflare Workers, including thin entrypoints, a message bus, a unit of work with outbox, and idempotency. tanstack-frontend applies Feature-Sliced Design to React and TanStack Start, with query and mutation factories. tech-spec and product-research round out the loop: a typed spec before code, and evidence-based idea validation before building. For a builder, the value is the set of enforceable rules, not the packaging.

## Usage

| You say | What happens |
|---|---|
| Review this TypeScript module | typescript-standards checks domain modeling, module design, typed errors, and test seams. |
| Design a backend on Cloudflare Workers | cloudflare-backend applies DDD and CQRS: thin entrypoints, message bus, unit of work, outbox, idempotency. |
| Wire dependency injection for my Worker bindings | composition-root builds one composition root and binding adapters behind ports. |
| Write a tech spec before we build | tech-spec produces a typed architecture spec with alternatives, contracts, call stacks, and a test plan. |
| Validate this app idea | product-research gathers Reddit pain points, competitor reviews, and market signals into a scored list. |
| Set up a TanStack Start frontend | tanstack-frontend applies Feature-Sliced Design and query and mutation factories. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/alexander-zuev/agent-skills/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/alexander-zuev/agent-skills/main/skills/typescript-standards/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/alexander-zuev/agent-skills
```

The README, the typescript-standards SKILL.md (branch main, under skills/), and the skills.sh source page all resolve; both raw paths and the source page return 200.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| typescript-standards | Pass | Pass | Pass |
| product-research | Pass | Pass | Warn |
| cloudflare-backend | Pass | Pass | Warn |
| composition-root | Pass | Pass | Pass |
| tech-spec | Pass | Pass | Pass |
| tanstack-frontend | Fail | Pass | Pass |

1 of 6 sampled skills carries a Gen Agent Trust Hub Fail (tanstack-frontend) and 2 carry Snyk Warns (product-research, cloudflare-backend); all 6 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 3,256 combined installs across 6 indexed listings; 0 GitHub stars; Apache-2.0 license; last pushed 2026-11-30. Counts drift over time.
- The repository has 0 stars; the architecture rules reflect one author's review stance rather than community-vetted conventions.
- tanstack-frontend carries a Gen Agent Trust Hub Fail and product-research and cloudflare-backend carry Snyk Warns; review those skills' content before production use.
- The skills target a specific stack (TypeScript, React, TanStack Start, Cloudflare Workers, D1, Postgres through Hyperdrive, Zod); the platform rules do not generalize to other backends or frontends.
- Six listings is a small surface; the repo is a focused architecture set, not a general skill library.

## Related

- [Agent Skills Collection - 181 Engineering Skills Setup](/hermes/skills/catalog/emmraan-agent-skills-setup)
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)
- [AWS Agent Skills - Per-Service Cloud Engineering Setup](/hermes/skills/catalog/aws-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole repo with `npx skills add alexander-zuev/agent-skills`, or pull one skill with `-s <skill>` when you only need part of the set.
- Read typescript-standards first; the other skills build on its domain/service/adapter roles and port conventions.
- Pair tech-spec with the implementation skills so the typed spec drives cloudflare-backend and tanstack-frontend work.
- Treat product-research as a pre-build gate: validate the idea before writing a tech-spec.
- Review the security pages on skills.sh for tanstack-frontend, product-research, and cloudflare-backend before relying on them.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
