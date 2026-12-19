---
title: "Harper Agent Skills - Harper Development Skills Setup"
description: "harperfast/skills: 1.2K combined installs across 3 listings; teach agents to build apps on Harper with best practices, local dev and MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/harperfast-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "harper", "backend", "mcp"]
---

# Harper Agent Skills - Setup Guide

**Source:** [harperfast/skills](https://www.skills.sh/harperfast/skills) via skills.sh - 1.2K combined installs across 3 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 3 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, three skills at the repo root (`harper-best-practices/`, `harper-mcp/`, `harper-local-dev/`) with rules manifests and doc-generation scripts (105 files).
**Category:** Backend platform / Harper development guidance
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 2 Warn, 1 Fail.

Harper Agent Skills provides three auto-generated developer skills for building applications on Harper (harper.fast), a platform that replaces common backend services with a single component. The skills are aimed at agents like Cursor, Windsurf, and Junie, and are generated from the Harper documentation.

harper-best-practices maps common services (Postgres, Redis, Express, Socket.io, Kafka, S3, Pinecone, auth libraries) to the Harper feature that replaces them, then covers one rule per feature. harper-mcp documents Harper's Model Context Protocol surface, and harper-local-dev covers running Harper on a developer machine. A generation pipeline under scripts/ rebuilds the rules from the docs.

## Installation

```bash
brew install gh
gh skill add harperfast/skills
gh skill update
```

Or with the skills.sh CLI:

```bash
npx skills add harperfast/skills
```

Manual install (when a corporate network blocks the CLI): download the repository ZIP from GitHub, extract it, and copy the skill folders into your agent's directory (`.agent/skills` for Junie, Cursor and Windsurf; `.claude/skills` for Claude Desktop; otherwise the agent's own skills or rules directory).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| harper-best-practices | 913 | Map common services (Postgres, Redis, Express, S3) to the Harper feature that replaces them, then implement each correctly. |
| harper-mcp | 166 | Set up and use Harper's Model Context Protocol interface, tools, prompts, resources and quotas. |
| harper-local-dev | 108 | Run Harper dev instances on a machine, across worktrees, with loopback addresses and data roots. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Harper's pitch is that a single component absorbs the database, cache, queue, real-time, search, and storage layers that would otherwise each need a separate service. The risk is that an agent, trained on conventional stacks, keeps reaching for Postgres and Redis anyway. harper-best-practices exists precisely to redirect that instinct: it names the Harper feature that replaces each service and gives one rule per feature, from schema design and automatic REST APIs to vector indexing and deployment. harper-mcp matters because exposing Harper data and behavior to agents is the platform's integration point, and the skill covers tools, prompts, resources, rate limits, and the security model. For anyone operating Harper locally, harper-local-dev covers the fiddly parts: parallel instances per worktree, loopback addresses, and port-conflict handling.

## Usage

| You say | What happens |
|---|---|
| "Plan a new Harper app" | harper-best-practices maps each intended service to the Harper feature that replaces it. |
| "Add a table with relationships" | harper-best-practices covers schema design and relationship rules. |
| "Expose my Harper data to an agent" | harper-mcp walks the MCP server setup and client connection. |
| "Add custom MCP tools and prompts" | harper-mcp covers custom mcpTools and mcpPrompts. |
| "Run two Harper dev instances side by side" | harper-local-dev sets up per-worktree instances with loopback addresses. |
| "Fix an EADDRINUSE port conflict" | harper-local-dev resolves dev-mode port and reload-loop conflicts. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/HarperFast/skills/main/harper-best-practices/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/HarperFast/skills/main/harper-mcp/SKILL.md | head -12
```

After installing, run `gh skill update` or re-run the npx command to pick up newly generated rules.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| harper-best-practices | Pass | Pass | Fail |
| harper-mcp | Pass | Pass | Warn |
| harper-local-dev | Warn | Pass | Pass |

The sample covers all 3 indexed listings. harper-best-practices carries a Snyk Fail, harper-mcp a Snyk Warn, and harper-local-dev a Warn on the Gen Agent Trust Hub. Socket passes all three.

## Limitations

- Snapshot data, verified 2026-12-18: 1,187 combined installs across 3 indexed listings; 3 GitHub stars; Apache-2.0 license; last pushed 2026-12-18. Counts drift over time.
- The rules are auto-generated from documentation, so they can lag the product or carry generation artifacts.
- harper-best-practices carries a Snyk Fail; review its generated rules before using them in a production Harper project.
- The GitHub CLI path (gh skill add) requires the gh CLI and GitHub auth; the npx path is the lighter alternative.
- These skills are Harper-specific and offer little value outside a Harper-based project.

## Related

- [VueJS AI Skills - Vue Best Practices Suite Setup](/hermes/skills/catalog/vuejs-ai-skills-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `gh skill update` (or re-run the npx command) to refresh rules after the docs regenerate.
- Read the planning rules before scaffolding so the app ships as one Harper component.
- Check the MCP security-posture rule before exposing a public endpoint.
- Use the per-worktree local-dev setup when an agent session needs its own isolated Harper instance.
- Treat generated rules as a starting point and verify against live Harper docs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
