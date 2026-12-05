---
title: "Bear Craft - Multi-Stack Claude Code Framework Setup"
description: "thebeardedbearsas/bear-craft: 7,873 combined installs across 52 indexed listings, a multi-stack framework of rules, agents, and commands for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bear-craft-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "multi-stack", "developer tooling"]
---

# Bear Craft - Setup Guide

**Source:** [thebeardedbearsas/bear-craft](https://www.skills.sh/thebeardedbearsas/bear-craft) via skills.sh - 7,873 combined installs across 52 indexed listings; verified 2026-12-04.

**GitHub:** [TheBeardedBearSAS/bear-craft](https://github.com/TheBeardedBearSAS/bear-craft), 109 stars, MIT license, branch main, last pushed 2026-12-04, not archived. 7,046 files in the tree; the README counts 55 skills, 33 default agents, and 82 commands across 18 namespaces.

**Category:** Developer Tooling - a Claude Code framework that installs standardized rules, agents, and commands across multiple technology stacks.

**Quality Tier:** 🟢 Green. 12 of 52 skills sampled: 36 Pass, 0 Warn, 0 Fail verdicts across the three scanners.

bear-craft, packaged as @the-bearded-bear/bear-craft, is a framework for Claude Code that installs per-stack rules, reviewer agents, slash commands, checklists, and skills into a project. It targets tech leads adopting Claude Code with a team: 11 stacks and 5 languages, with a sprint workflow, browser-based acceptance testing, and token-optimized reviewers. The repository is organized as a Claude Code plugin marketplace, one plugin per command namespace and per stack, plus a CLI that copies rules, references, and settings into the project.

skills.sh indexes 52 of the listings with 7,873 combined installs. The highest-installed skills are the cross-cutting ones - KISS/DRY/YAGNI discipline, React Native security, clean architecture, and testing.

## Installation

```bash
# Install to a project (picks your tech stack)
npx @the-bearded-bear/bear-craft install ~/my-project --tech=react --lang=en

# Zero-prompt install (auto-detects stack and locale)
npx @the-bearded-bear/bear-craft install --auto

# Or add the skills from skills.sh
npx skills add thebeardedbearsas/bear-craft
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kiss-dry-yagni | 269 | KISS, DRY, and YAGNI principles when reviewing code quality or refactoring. |
| security-reactnative | 243 | React Native security best practices when reviewing or hardening code. |
| architecture-clean-ddd | 223 | Clean architecture plus DDD and hexagonal layout when designing or reviewing structure. |
| testing-reactnative | 215 | Testing React Native when writing tests or reviewing coverage. |
| security-react | 215 | React security when implementing auth or hardening code. |
| architecture | 213 | Architecture principles and organization when designing or reviewing structure. |
| tooling | 210 | Configuring the React Native build and dev toolchain (Expo, EAS Build, Metro). |
| state-management | 210 | Managing application state with React Query, Zustand, and MMKV. |
| navigation | 209 | Navigation with Expo Router when implementing routing. |
| coding-standards | 209 | Reviewing code style and formatting against the project standard. |
| security-symfony | 207 | Symfony security and GDPR compliance when reviewing or hardening code. |
| ddd-patterns | 207 | Domain-driven design patterns when structuring a domain layer. |

These 12 rows are the skills skills.sh sampled for security, which are also the highest-installed. The remaining 40 indexed skills span testing, performance, Docker, event-driven design, and edge computing.

## Why This Matters for Hermes Agents

For a Hermes agent, bear-craft is a reference for how to enforce conventions rather than re-state them. The rules and reviewer agents encode SOLID, TDD, and clean architecture so a team does not re-type its standards every sprint, and a Hermes agent can read the same SKILL.md and rules files to match a project's conventions. The browser-based QA recette command shows a concrete pattern for capturing a regression test for every fixed bug, and the Ralph Wiggum loop demonstrates a bounded continuous-run workflow with a real definition of done. The repository also demonstrates token optimization - context forking, prompt caching, and per-task model routing - which maps directly to how a Hermes agent manages its own context budget across a long session.

## Usage

| You say | What happens |
|---|---|
| "Set up React standards for my project" | `bear-craft install --tech=react` copies rules, reviewers, and commands for the React stack. |
| "Audit my project" | `/bear-team:audit` runs an architecture, security, and quality audit. |
| "Run a sprint from plan to ship" | `/bear-workflow:init` starts a BMAD v6 workflow with quality gates. |
| "Add acceptance testing in the browser" | `/bear-qa:recette` drives Chrome to run acceptance tests and captures a regression test per fixed bug. |
| "Keep working until the definition of done holds" | `/bear-common:ralph-run` loops Claude until the DoD validators pass. |

## Verification

```bash
# Install the framework into a project
npx @the-bearded-bear/bear-craft install ~/my-project --tech=react --lang=en

# Add skills from skills.sh
npx skills add thebeardedbearsas/bear-craft

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/TheBeardedBearSAS/bear-craft/main/.claude/skills/kiss-dry-yagni/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kiss-dry-yagni | Pass | Pass | Pass |
| security-reactnative | Pass | Pass | Pass |
| architecture-clean-ddd | Pass | Pass | Pass |
| testing-reactnative | Pass | Pass | Pass |
| security-react | Pass | Pass | Pass |
| architecture | Pass | Pass | Pass |
| tooling | Pass | Pass | Pass |
| state-management | Pass | Pass | Pass |
| navigation | Pass | Pass | Pass |
| coding-standards | Pass | Pass | Pass |
| security-symfony | Pass | Pass | Pass |
| ddd-patterns | Pass | Pass | Pass |

Of the 36 sampled cells, all 36 are Pass, with 0 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-04: 7,873 combined installs across 52 indexed listings; 109 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- The CLI requires Claude Code (`claude`) to install plugins; there is no fallback install path without it.
- Platform support is Linux and macOS; Windows is not tested and not officially supported.
- The repository is maintained by a solo founder with a bus factor of one, per the README's governance notes.
- Installing a stack copies rules, references, agents, commands, skills, checklists, hooks, and templates; install one stack first to keep context lean.

## Related

- [BMad Method Skills - Agile AI Development Suite Setup](/hermes/skills/catalog/bmad-method-setup) - the BMAD workflow bear-craft implements as its sprint lifecycle.
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup) - the Claude Code assistant ecosystem this framework targets.
- [Awesome Hermes Agent Ecosystem - Comprehensive Ecosystem](/hermes/skills/catalog/awesome-hermes-agent-ecosystem-setup) - the broader Hermes skills ecosystem this plugs into.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install a single stack first (`--tech=react`) and confirm the review loop works before adding more stacks.
- Run `bear-craft sync` after a git clone to re-register the marketplace and plugins on the machine.
- Pick one hooks channel: the `bear-hooks` plugins or hooks merged into settings.json, not both, or every guard runs twice.
- Read a raw SKILL.md with curl before trusting a stack's conventions in a new project.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
