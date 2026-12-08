---
title: "Agent Skills for Vibe Coding CLI - Setup Guide"
description: "dokhacgiakhoa/agent-skills-4-vibe-coding-cli - 1.9K combined installs: 96 agent skills for vibe-coding CLI work, led by notion-mcp at 965 installs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "vibe coding", "cli", "antigravity"]
---

# Agent Skills for Vibe Coding CLI - Setup Guide

**Source:** [dokhacgiakhoa/agent-skills-4-vibe-coding-cli](https://www.skills.sh/dokhacgiakhoa/agent-skills-4-vibe-coding-cli) via skills.sh - 1.9K combined installs across 96 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI](https://github.com/Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI), 510 stars, NOASSERTION license (GitHub API; the README footer states MIT), branch main, last pushed 2026-06-11, not archived. Skills live under .agent/skills/<name>/SKILL.md alongside .agent/rules/, .agent/workflows/, .agent/agents/ and a .agent/.shared/ library, with a GEMINI.md at the root.

**Category:** Agent Skills and Developer Tooling - an AntiGravity workspace scaffolder bundling 575 skills, 16 rules and 30 workflows for vibe-coding CLI projects.

**Quality Tier:** 🟡 Yellow. 9 Pass, 0 Warn, 0 Fail across 3 sampled skills; all three pass every scanner, but the repository reports NOASSERTION rather than a standard license.

dokhacgiakhoa/agent-skills-4-vibe-coding-cli is the "Agent skills setup for AntiGravity" installer: an npx command that scaffolds a self-contained AI coding workspace into a project. The installer drops a GEMINI.md at the root and a .agent/ directory holding rules, skills, workflows, agent personas and a shared library of API, database and security standards. The README states the system matrix as 575 skills, 16 rules, 30 flows, 10.9k files and 669k lines, with a watchdog for hang detection and self-healing repair logic.

The skills.sh index surfaces 96 of those listings, led by the notion-mcp skill at 965 installs. The top entries are a mix of official Model Context Protocol server skills (Notion, Filesystem, Puppeteer, PostgreSQL) and broad builder skills covering UI/UX design, backend patterns, serverless, architecture and app scaffolding.

## Installation

```bash
npx agent-skills-setup-for-antigravity [project-name]
```

The installer uses a dual-scope strategy: it writes GEMINI.md at the project root and installs rules, skills and workflows into the .agent/ workspace. Power commands:

```bash
npx agent-skills-setup-for-antigravity .          # repair and sync both scopes
npx agent-skills-setup-for-antigravity validate   # health check
npx agent-skills-setup-for-antigravity update     # upgrade core DNA
npx agent-skills-setup-for-antigravity manager    # realtime swarm dashboard
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| notion-mcp | 965 | Official Notion MCP server for workspace interaction. |
| ui-ux-pro-max-skill | 140 | Premium design and micro-interactions toolkit. |
| filesystem-mcp | 30 | Official Filesystem MCP server for local file operations. |
| penetration-tester-master | 26 | Offensive security master skill. |
| 3d-games | 26 | 3D game development principles; lives as a nested sub-skill under game-development. |
| puppeteer-mcp | 24 | Official Puppeteer MCP server for browser automation. |
| 3d-web-experience | 23 | Three.js, React Three Fiber, Spline and WebGL 3D web experiences. |
| ui-ux-pro-max | 18 | UI/UX design intelligence: 50 styles, palettes, font pairings and 9 component stacks. |
| postgres-mcp | 15 | Official PostgreSQL MCP server for database interaction. |
| ui-ux-designer | 14 | Interface designs, wireframes, design systems and design tokens. |
| web-design-guidelines | 12 | Review UI code for Web Interface Guidelines compliance. |
| powershell-windows | 12 | PowerShell Windows patterns and pitfalls. |
| cloud-architect-master | 12 | Multi-cloud architecture master skill. |
| ai-engineer | 12 | AI architecture and machine learning engineering. |
| agent-orchestration | 11 | Multi-agent orchestration and state management. |
| modern-web-architect | 11 | Frontend and web architecture. |
| agent-backend-patterns | 10 | Backend logic, APIs, microservices, REST, GraphQL, caching and transactions. |
| telegram-mini-app | 10 | Telegram Mini Apps, the TON ecosystem, payments and user authentication. |
| aws-serverless | 10 | Production serverless on AWS: Lambda, API Gateway, DynamoDB, SQS/SNS and SAM/CDK. |
| architecture | 10 | Architectural decision-making framework. |
| app-builder | 10 | Main application-building skill: coordinates scaffolding, tech-stack selection and feature building. |
| api-documenter | 10 | API documentation with OpenAPI 3.1. |

The remaining 74 indexed listings range from 5 to 9 installs.

The index lists 96 entries while the tree holds 575 skill directories; most index names match a top-level .agent/skills/ directory, but 3d-games is a nested sub-skill under game-development rather than a top-level listing.

## Why This Matters for Hermes Agents

This repository demonstrates the "workspace as brain" pattern at scale: instead of one flat prompt file, it installs a layered .agent/ directory where skills, rules, workflows and shared standards each carry their own scope. For an agent operator, the value is breadth on a single install: one command brings in official MCP connectors (Notion, Filesystem, Puppeteer, PostgreSQL) plus builder skills for design, backend patterns, serverless, architecture and app scaffolding. The sub-skills are named for specific failure modes (cache-aside, N+1 query prevention, tool overload, memory hoarding), which turns each skill into a checklist an agent can follow rather than prose it must interpret. The repair and validate commands encode a discipline worth copying: a workspace that can detect and fill its own gaps beats one that silently degrades. Adoption is cheap but the trust surface is not: the license is unasserted, the 96 indexed listings are only a slice of the 575 shipped skills, and the last push predates the sweep by six months.

## Usage

| You say | What happens |
|---|---|
| "Connect my agent to Notion" | The notion-mcp skill provides the Notion MCP server for workspace interaction. |
| "Design a landing page" | ui-ux-pro-max or ui-ux-designer supplies styles, palettes, font pairings and component guidance. |
| "Add a database to this app" | postgres-mcp exposes the PostgreSQL MCP server; agent-backend-patterns covers queries, caching and transactions. |
| "Automate this browser flow" | puppeteer-mcp drives browser automation through the Puppeteer MCP server. |
| "Build a serverless API" | aws-serverless covers Lambda, API Gateway, DynamoDB and SQS/SNS event patterns. |
| "Scaffold a full-stack app" | app-builder orchestrates scaffolding, tech-stack selection and feature building. |
| "Write API docs" | api-documenter produces OpenAPI 3.1 documentation. |

## Verification

```bash
# Confirm the source page and two representative skills resolve on main
curl -sL -o /dev/null -w "skills.sh: %{http_code}\n" https://skills.sh/dokhacgiakhoa/agent-skills-4-vibe-coding-cli
curl -sL https://raw.githubusercontent.com/Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI/main/.agent/skills/notion-mcp/SKILL.md | head -n 12
curl -sL https://raw.githubusercontent.com/Dokhacgiakhoa/Agent-Skills-4-Vibe-Coding-CLI/main/.agent/skills/filesystem-mcp/SKILL.md | head -n 12
```

All three URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| notion-mcp | Pass | Pass | Pass |
| ui-ux-pro-max-skill | Pass | Pass | Pass |
| filesystem-mcp | Pass | Pass | Pass |

All three sampled skills pass every scanner, but only 3 of 96 listings carry a sampled verdict, and the repository has no declared license (NOASSERTION), so confirm redistribution terms before use.

## Limitations

- Snapshot data, verified December 7, 2026: 1,889 combined installs across 96 indexed listings; 510 GitHub stars; NOASSERTION license; last pushed 2026-06-11. Counts drift over time.
- The GitHub API reports NOASSERTION while the README footer states MIT; treat the license as unasserted rather than a standard permissive OSI license.
- The index lists 96 entries but the tree holds 575 skill directories; most other listings are not indexed on skills.sh.
- Only 3 of 96 listings carry a skills.sh security verdict; the rest are unscanned.
- The last push is 2026-06-11, roughly six months before this snapshot, so the package has been quiet for a while.
- 3d-games is a nested sub-skill under game-development rather than a top-level skill directory.

## Related

- [AI Toolkit - Full-Stack Engineering Skill Suite Setup](/hermes/skills/catalog/c0x12c-ai-toolkit-setup)
- [Notion Plugin - Official Claude Code Integration Setup](/hermes/skills/catalog/notion-plugin-setup)
- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run npx agent-skills-setup-for-antigravity my-app once; it scaffolds .agent/ and GEMINI.md in a single pass.
- Use the repair command (npx agent-skills-setup-for-antigravity .) to fill gaps after you edit rules or skills.
- Prefer notion-mcp (965 installs) when the agent needs Notion workspace interaction.
- Run validate (npx agent-skills-setup-for-antigravity validate) as a health check before relying on the workspace.
- Browse .agent/skills/ directly for the full 575-skill set; the skills.sh index only surfaces 96 of them.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
