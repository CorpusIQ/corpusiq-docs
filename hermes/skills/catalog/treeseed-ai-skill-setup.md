---
title: "TreeSeed - Agent Control Plane Skill Setup"
description: "treeseed-ai/skill: 0.9K combined installs across 1 listing; operate a TreeSeed control plane for project, knowledge, governance and execution work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/treeseed-ai-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "mcp", "governance", "knowledge management"]
---

# TreeSeed - Setup Guide

**Source:** [treeseed-ai/skill](https://www.skills.sh/treeseed-ai/skill) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 0 stars, NOASSERTION license (LICENSE file present), `main` branch, last pushed 2026-10-05, SKILL.md at the repo root with `references/`, `scripts/verify.py`, `agents/openai.yaml` and `treeseed.package.yaml` (15 files).
**Category:** Agent control plane and knowledge governance
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

TreeSeed is an agent skill that operates a TreeSeed control plane through its current MCP capabilities for project, knowledge, governance and execution work. The skill's own description is careful about its boundary: use it when a task targets TreeSeed records or governed project-agent chat, and do not use it as authority to run agents or mutate repositories.

The skill is distributed through the open Vercel Labs Skills ecosystem, with five reference files (knowledge, governance, projects, execution and mcp) that route the agent to the right guidance, plus a verify.py script and a package receipt that pins the published SDK and API evidence for the installed copy.

## Installation

The SKILL.md pins the Vercel Labs Skills CLI version recorded by the consuming project:

```bash
npx skills@1.5.23 add treeseed-ai/skill --skill treeseed --agent codex --yes
npx skills@1.5.23 update treeseed --project --yes
```

The first command installs the project-scoped skill for the codex agent; the second updates it. The `--yes` flag confirms without prompts. Installed files and `skills-lock.json` belong to the consuming project, while this repository remains the source of releases.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| treeseed | 932 | Operate a TreeSeed control plane through its MCP tools for project, knowledge, governance and execution work, treating the connected server as the authority for identity, access, scheduling and receipts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent skills add a capability; TreeSeed adds a governance layer. It points an agent at a control plane that is authoritative for identity, access, scheduling and receipts, which is exactly the boundary discipline that stops a busy agent from claiming authority it does not have and mutating a repository on its own.

The skill's operating rules are a ready-made safety contract: read current state before a consequential mutation, follow returned blockers and concurrency tokens, treat `input_required` as a signed confirmation checkpoint, and never put credentials or bearer tokens in tool arguments. Any builder wiring agents to a shared system can lift those rules directly.

The reference-file routing is also a clean pattern: instead of one giant SKILL.md, it dispatches to five narrow files by task type, which keeps context small and the instructions precise.

## Usage

| You say | What happens |
|---|---|
| "What TreeSeed capabilities are available now?" | Discovers the server's current MCP tools, resources, templates, prompts, schemas and capability annotations before choosing an operation. |
| "Prepare this decision for governance review" | Reads references/governance.md for proposals, decisions, estimates, reviews and discussions. |
| "Look up our project repository bindings" | Reads references/projects.md for teams, projects, repositories and provider bindings. |
| "Plan a workday for this agent" | Reads references/execution.md for capacity, plans, workdays, assignments and explicit project-agent chat. |
| "Diagnose a TreeSeed connection error" | Reads references/mcp.md for discovery, protocol behavior, errors, subscriptions and confirmations. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/treeseed-ai/skill/main/SKILL.md | head -12
```

The repo is small (15 files), so that fetch plus the five `references/` files is the whole skill. After install, the skill instructs the agent to discover current capabilities from the connected server rather than rely on a remembered tool list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| treeseed | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings, and the skill carries Pass on all three scanners. Its own text adds the hard rules: never place credentials, session material, private keys or bearer tokens in tool arguments or model-visible content, and treat confirmation checkpoints as exact-argument gates.

## Limitations

- Snapshot data, verified 2026-12-19: 932 combined installs across 1 indexed listing; 0 GitHub stars; NOASSERTION license; last pushed 2026-10-05. Counts drift over time.
- GitHub reports NOASSERTION, so read the LICENSE file for the actual terms before redistributing.
- The skill is a thin client: without a connected TreeSeed server advertising MCP tools, there is nothing to operate.
- The skill is explicitly not authority to run agents or mutate repositories; it only operates governed records and chat.
- The repository README was not fetched at snapshot time, so grounding here comes from the SKILL.md and reference files rather than a README.

## Related

- [Dogfooded Skills - Agent Skill Library Setup](/hermes/skills/catalog/fellowship-dev-dogfooded-skills-setup)
- [Vercel Open Agents - Cloud Agent Skills Setup Guide](/hermes/skills/catalog/vercel-labs-open-agents-setup)
- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [HCLS Agent Skills - Healthcare and Life Sciences Suite](/hermes/skills/catalog/awslabs-hcls-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Discover capabilities from the live server each session; do not rely on a remembered tool list or hand-built REST paths.
- Read current state before any consequential mutation and follow the returned blockers, concurrency tokens and next actions.
- Treat `input_required` as a signed, exact-argument checkpoint: ask the human, never synthesize confirmation state.
- Keep credentials and bearer tokens out of tool arguments and out of anything the model can see.
- Install with the pinned CLI version (`npx skills@1.5.23`) recorded by the consuming project so the copy matches its receipt.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
