---
title: "Claude Software Skills - Coding Skills Collection Setup"
description: "miles990/claude-software-skills: 7.3K combined installs across 56 indexed listings. Modular software skills plus an Auto-Dev workflow."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claude-software-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "software development", "claude code", "coding"]
---

# Claude Software Skills - Setup Guide

**Source:** [miles990/claude-software-skills](https://www.skills.sh/miles990/claude-software-skills) via skills.sh - 7.3K combined installs across 56 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [miles990/claude-software-skills](https://github.com/miles990/claude-software-skills), 26 stars, MIT license, branch main, last pushed 2026-01-20, not archived. Each skill is a `<name>/SKILL.md` under one of six category directories, and a `.claude-plugin/marketplace.json` exposes the suite as a Claude Code plugin marketplace.

**Category:** Software Development - modular domain skills for coding agents

**Quality Tier:** 🟡 Yellow. 12 of 56 sampled: 33 Pass, 3 Warn, 0 Fail verdicts; the Warns sit on devops-cicd (Socket) and saas-platforms (Socket and Snyk).

miles990/claude-software-skills bundles 55 modular software development skills across six categories: software design, software engineering, development stacks, tools and integrations, domain applications, and programming languages. Each skill is a SKILL.md plus optional templates or scripts, and the suite ships as a Claude Code plugin marketplace so individual skills can be installed selectively instead of all at once.

The suite also includes Auto-Dev, a Human-in-the-Loop GitHub Actions workflow that lets Claude open issues and pull requests triggered by an issue label or an `@claude` comment, with API-key or Claude Max OAuth setup. skills.sh lists 56 indexed listings, which includes the Flame game sub-skills (flame, flame-core, flame-systems, flame-templates) split into their own entries.

## Installation

Plugin marketplace (recommended):

```bash
/plugin marketplace add miles990/claude-software-skills
/plugin
/plugin install frontend@claude-software-skills
```

The `/plugin` command opens the interactive management UI, and `/plugin install <name>@<marketplace>` installs one skill. Clone the whole suite into a skills directory instead:

```bash
git clone https://github.com/miles990/claude-software-skills.git ~/.claude/skills/software-skills
```

Or serve the skills through an MCP server with `pip install claude-skills-mcp` and point its `SKILLS_PATH` at the cloned repository.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| code-quality | 787 | Clean code principles, SOLID, and code review practices |
| devops-cicd | 612 | CI/CD pipelines, infrastructure as code, and deployment strategies |
| game-development | 424 | Game development patterns, architectures, and best practices |
| project-management | 401 | Agile methodologies, issue tracking, and team collaboration |
| e-commerce | 380 | E-commerce platforms, payment processing, and shopping cart patterns |
| saas-platforms | 366 | SaaS architecture, multi-tenancy, and subscription management |
| architecture-patterns | 283 | Software architecture patterns and best practices |
| developer-tools | 219 | CLI tools, SDKs, and developer experience patterns |
| frontend | 195 | Modern frontend development with React, Vue, and web technologies |
| flame-game-dev | 162 | Flame Engine 2D game development for Flutter (flame parent skill) |
| automation-scripts | 154 | Build automation, task runners, and scripting tools |
| git-workflows | 115 | Git version control, branching strategies, and collaboration patterns |
| shell-bash | 113 | Shell scripting and Bash programming |
| flame-core | 104 | Flame Engine core fundamentals: components, input, collision, camera, animation, scenes |
| desktop-apps | 103 | Desktop apps with Electron and Tauri |

The remaining 41 indexed listings range from 50 to 98 installs.

## Why This Matters for Hermes Agents

Claude Software Skills is a broad, category-organized reference for the whole software development surface, so it doubles as a quick knowledge base for a coding agent that needs correct patterns per domain. Each SKILL.md encodes key concepts, best practices, pitfalls, and a decision guide, which is exactly the shape a Hermes builder wants when handing a coding agent a focused contract before it edits code. The semantic-search design means an agent can pull the relevant skill without a user naming it, and the cross-domain relationship metadata lets skills delegate to each other. The Flame sub-skills show a real pattern for splitting one large domain into a parent skill plus narrow child skills that stay individually installable. Auto-Dev is a worked example of Human-in-the-Loop automation: the agent opens work from an issue label or a comment, then a human reviews the PR before it merges. The main caution is freshness, since the repo last pushed in January 2026, so treat patterns as reference rather than current-version guidance.

## Usage

| You say | What happens |
|---|---|
| "Help me design a microservices architecture for an e-commerce platform" | The agent loads architecture-patterns, e-commerce, and api-design together |
| "Review this Python code for performance issues" | The agent loads python, performance-optimization, and code-quality |
| "Set up CI/CD for a React + Node.js monorepo" | The agent loads devops-cicd, frontend, backend, and git-workflows |
| "Build a 2D game in Flutter" | The agent loads the flame parent skill plus flame-core, flame-systems, and flame-templates |
| "Add a shopping cart to this storefront" | The agent loads e-commerce for cart and checkout patterns |

## Verification

After installing, confirm the skill is registered through the plugin UI or check the cloned directory:

```bash
ls ~/.claude/skills/software-skills/software-engineering/
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/miles990/claude-software-skills/main/software-engineering/code-quality/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| code-quality | Pass | Pass | Pass |
| devops-cicd | Pass | Warn | Pass |
| game-development | Pass | Pass | Pass |
| project-management | Pass | Pass | Pass |
| e-commerce | Pass | Pass | Pass |
| saas-platforms | Pass | Warn | Warn |
| architecture-patterns | Pass | Pass | Pass |
| developer-tools | Pass | Pass | Pass |
| frontend | Pass | Pass | Pass |
| flame-game-dev | Pass | Pass | Pass |
| automation-scripts | Pass | Pass | Pass |
| git-workflows | Pass | Pass | Pass |

Two sampled skills carry Warns: devops-cicd (Socket) and saas-platforms (Socket and Snyk). The other 44 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-01: 7,253 combined installs across 56 indexed listings; 26 GitHub stars; MIT license; last pushed 2026-01-20. Counts drift over time.
- Repo freshness: the last push was January 2026, so framework-specific patterns may lag current versions.
- The install index lists 56 listings while the README describes 55 skills; the difference comes from the Flame sub-skills being indexed separately.
- The indexed name flame-game-dev corresponds to the flame parent skill directory in the tree.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Agentic Coding - Agent Rules and Skills Setup](/hermes/skills/catalog/sammcj-agentic-coding-setup)
- [TStack - Agentic Coding Workflow Skills](/hermes/skills/catalog/tstack-setup)
- [Clanker Discipline - Agent Coding Discipline Setup](/hermes/skills/catalog/clanker-discipline-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills your project needs; the plugin marketplace supports per-skill installs so you are not carrying 55 modules.
- Hand a coding agent a single relevant SKILL.md as a focused contract before it edits code in that domain.
- Pair a domain skill with a discipline skill (for example, code-quality) so patterns and review rules travel together.
- For Flame work, install the flame parent plus the specific sub-skill you need instead of the whole game-development folder.
- Auto-Dev is opt-in and needs a GitHub secret or Claude Max OAuth; set it up only when you want automated issue and PR workflows.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
