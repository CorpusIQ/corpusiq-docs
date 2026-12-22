---
title: "OpenCode Engineering Skills - Backend and Frontend Setup"
description: "sayem7456/opencode-engineering-skills: 1.4K combined installs across 27 listings; reusable engineering skills and slash commands for OpenCode."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sayem7456-opencode-engineering-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "opencode", "backend", "frontend", "code review"]
---

# OpenCode Engineering Skills - Setup Guide

**Source:** [sayem7456/opencode-engineering-skills](https://www.skills.sh/sayem7456/opencode-engineering-skills) via skills.sh - 1.4K combined installs across 27 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-07-13, 27 skills under `skills/<name>/SKILL.md`, 14 slash commands under `commands/`, four custom tools and six role packs (84 files).
**Category:** Engineering standards / OpenCode
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

OpenCode Engineering Skills is a curated collection of reusable engineering skills and slash commands for OpenCode. It spans Python, FastAPI, SQLAlchemy, PostgreSQL, Next.js, React and TypeScript, with structured workflows for testing and debugging, code review, security review and production readiness. The goal is more consistent, maintainable and secure results across backend and frontend projects.

Alongside the skills, the repo ships four OpenCode custom tools (repo_map, diff_summarizer, context_compressor, prompt_budget) that save tokens and understand diffs, and a token-saving trio (token-saver, context-engineering, repository-navigation) that teaches the agent to read selectively rather than loading whole files.

## Installation

The README offers a full installer or a skills-only install. Clone and run the installer for skills, commands and tools:

```bash
git clone https://github.com/Sayem7456/opencode-engineering-skills.git
cd opencode-engineering-skills
chmod +x scripts/install-opencode.sh
./scripts/install-opencode.sh
```

Skills only, via the skills CLI:

```bash
npx skills add Sayem7456/opencode-engineering-skills --skill '*' --agent opencode --global
```

Install specific skills by naming them, or list what is available first with `npx skills add Sayem7456/opencode-engineering-skills --list`. Role packs install via `./scripts/install-pack.sh <role>` (backend, frontend, review, production, ai-engineer, fullstack).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| repository-navigation | 102 | Navigate unfamiliar repos with a compact repo map and targeted file reads. |
| token-saver | 100 | Reduce token usage by reading selectively, summarizing and avoiding unnecessary output. |
| context-engineering | 93 | Build, compress and reuse task context across complex OpenCode sessions. |
| testing-and-debugging | 86 | Reproduce failures, find root causes, add regression tests and verify fixes. |
| security-review | 84 | Review code for vulnerabilities, authorization flaws and unsafe data handling. |
| python-quality | 72 | Write and refactor production-quality Python with typing, error handling and tests. |
| code-review | 71 | Perform focused, evidence-based code reviews for Python, FastAPI, SQLAlchemy and Next.js. |
| production-readiness | 61 | Assess whether a service is ready for safe production deployment. |
| ui-ux-design | 60 | Design accessible, responsive, polished interfaces for React and Next.js. |
| skill-orchestrator | 52 | Pick the right lead skill and supporting skills, and avoid unnecessary activation. |
| fastapi-backend | 49 | Build and debug production FastAPI services with routing, validation and auth. |
| sqlalchemy-postgres | 48 | Work with SQLAlchemy and PostgreSQL: sessions, transactions, pooling and migrations. |
| nextjs-frontend | 46 | Build production Next.js and React apps with safe server/client boundaries. |
| system-architecture | 42 | Design and document system architecture from components to deployment topology. |
| multi-agent-orchestration | 39 | Design multi-agent workflows with subagents, context isolation and error recovery. |
| llm-app-security | 39 | Harden LLM apps against prompt injection, data leakage and unsafe tool use. |

The remaining 11 indexed listings range from 29 to 37 installs.

## Why This Matters for Hermes Agents

The token-saving trio is the most immediately useful piece: token-saver, context-engineering and repository-navigation encode the reading discipline that many agent configs leave to chance. The README publishes measured savings (93% on repo exploration, 98% on large-file inspection, 89% on branch diffs), so the guidance is grounded in numbers rather than vibes.

The skill-orchestrator skill is worth studying: it selects a lead skill and only the supporting skills a task needs, with a distinctness test for when to extend an existing skill versus add a new one. That is exactly the discipline a growing skill library needs to avoid overlap and context bloat. For teams that already run Hermes-style agents, the security-review, code-review and production-readiness skills are solid, stack-aware checklists.

## Usage

| You say | What happens |
|---|---|
| "Review this PR for correctness and security" | code-review and security-review produce evidence-based, severity-ranked findings. |
| "Why is this FastAPI endpoint slow?" | fastapi-backend and sqlalchemy-postgres check queries, sessions and pooling. |
| "Harden this LLM app" | llm-app-security models the threat and applies allowlists, sandboxing and output validation. |
| "Compress this long session" | context-engineering and token-saver produce a compact working summary. |
| "Is this service ready to deploy?" | production-readiness checks config, migrations, health checks and rollback. |
| "Explore this unfamiliar repo" | repository-navigation builds a repo map and skips generated files. |
| "Pick the right skills for this task" | skill-orchestrator selects a lead skill and only the necessary supporting skills. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Sayem7456/opencode-engineering-skills/main/skills/repository-navigation/SKILL.md | head -12
```

After installing, verify the counts:

```bash
find ~/.config/opencode/skills -maxdepth 2 -name SKILL.md -print | wc -l
ls ~/.config/opencode/commands/*.md | wc -l
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| repository-navigation | Pass | Pass | Pass |
| token-saver | Pass | Pass | Pass |
| context-engineering | Pass | Pass | Pass |
| testing-and-debugging | Pass | Pass | Pass |
| security-review | Pass | Pass | Pass |
| python-quality | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| production-readiness | Pass | Pass | Pass |
| ui-ux-design | Pass | Pass | Pass |
| skill-orchestrator | Pass | Pass | Pass |
| fastapi-backend | Pass | Pass | Pass |
| sqlalchemy-postgres | Pass | Pass | Pass |
| nextjs-frontend | Pass | Pass | Pass |
| system-architecture | Pass | Pass | Pass |
| multi-agent-orchestration | Pass | Pass | Pass |
| llm-app-security | Pass | Pass | Pass |
| ai-cost-optimization | Pass | Pass | Pass |
| mcp-development | Pass | Pass | Pass |
| ai-system-architecture | Pass | Pass | Pass |
| ai-evaluation | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings: 59 Pass and 1 Warn, with no Fails. The single Warn is on `code-review` under Snyk; every sampled listing passes the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-21: 1,420 combined installs across 27 indexed listings; 1 GitHub star; MIT license; last pushed 2026-07-13. Counts drift over time.
- The repo is OpenCode-specific: commands and custom tools target `~/.config/opencode/`, though the skills themselves are standard `SKILL.md` files.
- Only 20 of 27 indexed listings carry skills.sh verdicts; the other 7 are unverified.
- The skills improve process but do not guarantee correctness, security or passing tests; the README says to always verify generated changes.
- The custom tools' TypeScript wrappers need `@opencode-ai/plugin` (run `npm install`), with Python fallbacks in `tools/`.

## Related

- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Do not activate every skill for every task; the skill-orchestrator skill exists precisely to avoid that.
- Install by role pack (`./scripts/install-pack.sh backend`) when you only need one workflow.
- Keep project-specific rules in the project's own `AGENTS.md`; these skills stay reusable and stack-aware.
- For high-risk database, security or deployment work, name the relevant skills explicitly in the prompt.
- Run `scripts/validate-skills.sh` after adding or editing a skill; it checks frontmatter, names and descriptions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
