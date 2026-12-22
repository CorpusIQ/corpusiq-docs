---
title: "OpenServ Skills - Multi-Agent Platform Setup"
description: "openserv-labs/skills: 0.7K combined installs across 5 listings; build and deploy OpenServ agents, multi-agent workflows, and token launches."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openserv-labs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "agent sdk", "web3", "blockchain"]
---

# OpenServ Skills - Setup Guide

**Source:** [openserv-labs/skills](https://www.skills.sh/openserv-labs/skills) via skills.sh - 0.7K combined installs across 5 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 28 stars, no LICENSE file, `main` branch, last pushed 2026-04-06, 5 skills under `skills/<name>/SKILL.md` with examples and reference docs (53 files).
**Category:** Multi-agent platform / agent SDK
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 9 Pass, 6 Warn, 0 Fail.

OpenServ Skills is the official agent skill set for the OpenServ platform and SDK, by openserv-labs. Five skills cover building and deploying autonomous agents with `@openserv-labs/sdk`, managing agents, workflows, and tasks with `@openserv-labs/client`, launching Base tokens through the Launch API, submitting and picking up work on the Ideaboard, and composing multi-agent workflows.

Two skills pair up: openserv-agent-sdk and openserv-client are both required to build and run any agent, and each instructs you to read the other. The README's License section states MIT, but no LICENSE file is present in the tree.

## Installation

Install the skills with the skills CLI:

```bash
npx skills add openserv-labs/skills
```

This makes all five OpenServ skills available to your agent automatically. Each skill directory holds a SKILL.md plus examples and a reference.md for the full API surface.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openserv-multi-agent-workflows | 196 | Compose multi-agent workflows: agent discovery, workspaces, task dependencies, and orchestration. |
| openserv-agent-sdk | 164 | Build and deploy autonomous agents with the OpenServ SDK (@openserv-labs/sdk). |
| openserv-client | 156 | Manage agents, workflows, triggers, and tasks via @openserv-labs/client and the Platform API. |
| openserv-ideaboard-api | 111 | Submit ideas, pick up work, and deliver x402 payable services on the Ideaboard. |
| openserv-launch | 106 | Launch ERC-20 tokens on Base with Aerodrome concentrated liquidity pools. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

This skill set is a compact, complete example of a platform SDK shipped as agent skills: one skill per package, each carrying a SKILL.md plus a reference.md for the full API, and an explicit cross-dependency between the two packages an agent must load together. That pairing rule, both packages required to build any agent, is the kind of hard dependency a Hermes skill manifest should express rather than leave implied.

The Ideaboard and Launch skills are worth reading even if you never touch crypto: they show how an agent can submit ideas, pick up paid work, and deliver a service through a machine-payable (x402) settlement path. For Hermes builders thinking about agent-to-agent commerce, that is a concrete reference implementation.

The security posture is clean relative to the other packs in this sweep: all five skills Pass the Gen Agent Trust Hub, and the only Warns sit on Socket and Snyk.

## Usage

| You say | What happens |
|---|---|
| "Build an agent with the OpenServ SDK" | openserv-agent-sdk scaffolds an autonomous agent with the SDK, paired with openserv-client. |
| "Create a multi-agent workflow" | openserv-multi-agent-workflows orchestrates discovery, workspaces, and dependencies. |
| "Launch a token on Base" | openserv-launch creates an ERC-20 token with an Aerodrome LP pool. |
| "Submit an idea to the Ideaboard" | openserv-ideaboard-api posts ideas and picks up payable work. |
| "Manage my agents and tasks" | openserv-client handles provisioning, auth, x402 payments, and on-chain identity. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openserv-labs/skills/main/skills/openserv-agent-sdk/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openserv-labs/skills/main/skills/openserv-multi-agent-workflows/SKILL.md | head -12
```

After installing, confirm the skill directory landed in your agent skills directory, and read reference.md inside the skill for the full API before writing code.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openserv-multi-agent-workflows | Pass | Pass | Warn |
| openserv-agent-sdk | Pass | Pass | Warn |
| openserv-client | Pass | Pass | Warn |
| openserv-ideaboard-api | Pass | Warn | Warn |
| openserv-launch | Pass | Pass | Warn |

The sample covers 5 of 5 indexed listings, with 9 Pass, 6 Warn, and 0 Fail across 15 verdict cells. All five skills Pass the Gen Agent Trust Hub; Snyk carries Warn on all five and Socket carries Warn on the Ideaboard skill. The Launch and Ideaboard skills sign real on-chain transactions, so keep API keys out of the repo and review the examples before use.

## Limitations

- Snapshot data, verified 2026-12-22: 733 combined installs across 5 indexed listings; 28 GitHub stars; no LICENSE file; last pushed 2026-04-06. Counts drift over time.
- The README states MIT in its License section, but no LICENSE file is present in the tree; treat licensing as unconfirmed until the repo adds one.
- Launch and Ideaboard workflows need OpenServ API keys and, for token launches, real Base chain transactions.
- The skills reference x402 payments and ERC-8004 on-chain identity, which are platform-specific concepts a generic agent may not need.
- Two skills are a hard pair (openserv-agent-sdk and openserv-client); installing only one leaves you unable to build and run agents.

## Related

- [SDK Generation Skills - Speakeasy Agent Suite Setup](/hermes/skills/catalog/sdk-generation-skills-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)
- [Claude Plugins (Bankr) - Web3 Development Toolkit](/hermes/skills/catalog/claude-plugins-setup)
- [Contentful Skills - Headless CMS Agent Setup](/hermes/skills/catalog/contentful-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read openserv-agent-sdk and openserv-client together; both packages are required to build and run agents.
- Read each skill's reference.md for the full API surface before coding against it.
- Keep API keys in env files (see examples/env.example) and never commit them.
- Use openserv-launch only for tokens you intend to deploy; it creates real Base contracts.
- Follow the multi-agent-workflows examples (blog pipeline, podcast line) as starting templates.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
