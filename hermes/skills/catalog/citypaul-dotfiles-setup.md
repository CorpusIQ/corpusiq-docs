---
title: "CityPaul Dotfiles Skills - AI Coding Guidelines Setup"
description: "citypaul/.dotfiles: 7.0K combined installs across 53 listings; TDD, testing, TypeScript and architecture skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/citypaul-dotfiles-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "tdd", "testing", "typescript", "software architecture"]
---

# CityPaul Dotfiles Skills - Setup Guide

**Source:** [citypaul/.dotfiles](https://www.skills.sh/citypaul/.dotfiles) via skills.sh - 7.0K combined installs across 53 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 774 stars, NOASSERTION license, `main` branch, last pushed 2026-11-21, skills at `claude/.claude/skills/<name>/SKILL.md` with 770 files.
**Category:** AI coding guidelines and software engineering skills
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

CityPaul Dotfiles is a personal dotfiles repository that became popular for its CLAUDE.md development guidelines rather than its shell configs. It now serves two purposes: the original shell, git and editor setup, and a large skills layer under `claude/.claude/skills/` built for AI-assisted programming with Claude Code and OpenCode.

The skills cover a TDD-centric software engineering workflow: behavior-driven testing, mutation testing, TypeScript strict mode, functional programming, refactoring, and a set of architecture skills (hexagonal, domain-driven design, event sourcing, BFF). The README describes them as auto-discovered, on-demand patterns that keep always-loaded context small. The repo also ships nine specialized Claude Code agents, three slash commands, and an evaluation harness under `evals/skills/`.

## Installation

The repo recommends installing from an inspected, immutable checkout. Clone, pin the commit, review the installer, then run it:

```bash
git clone https://github.com/citypaul/.dotfiles.git citypaul-dotfiles
cd citypaul-dotfiles
INSTALLER_REF=$(git rev-parse HEAD)
git switch --detach "$INSTALLER_REF"
less install-claude.sh
./install-claude.sh --version "$INSTALLER_REF"
```

`./install-claude.sh --skills-only` installs just the skills via skills.sh; `--claude-only` installs only CLAUDE.md; and `--agent codex --agent cursor` (repeatable) adds other targets alongside the default `claude-code`. The installer requires Node.js for the `npx` skills step.

The README carries no bare `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add citypaul/.dotfiles
```

Skills install through skills.sh with the pinned `npx skills@1.5.22 add` CLI, and `npx skills@1.5.22 list -g` shows which skills each agent can see.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| teach-me | 280 | Structured learning and tutoring for any topic, invoked via /teach-me [topic]. |
| front-end-testing | 249 | Behavior-driven UI testing across Vitest Browser Mode, Playwright and DOM Testing Library. |
| react-testing | 237 | React component testing patterns for components, hooks, context and forms. |
| refactoring | 236 | Behavior-preserving refactoring assessment and patterns with a passing baseline. |
| cli-design | 236 | Unix-composable CLI design: stream separation, format flags, exit codes, composability. |
| typescript-strict | 229 | TypeScript strict mode: schema-first development, branded types and strict tsconfig flags. |
| hexagonal-architecture | 223 | Ports and adapters architecture for projects that explicitly opt in to hex. |
| twelve-factor | 220 | Twelve-Factor App patterns for SaaS and long-running process applications. |
| tdd | 216 | RED-GREEN-REFACTOR workflow for production behavior changes with mutation testing. |
| functional | 213 | Functional programming patterns with immutable data, composition and Effect programs. |
| api-design | 213 | Stable consumer-facing API design: contract-first, RFC 9457 errors, idempotency. |
| testing | 212 | Behavior-driven test patterns: factories, file structure, what to test. |
| domain-driven-design | 212 | DDD patterns for TypeScript: aggregates, value objects, domain events, bounded contexts. |
| diagrams | 211 | Create or audit maintainable diagrams when relationships are clearer visually than in prose. |
| storyboard | 209 | Produce a mock-audit storyboard page for reviewing multiple UX surfaces side by side. |
| planning | 206 | Plan work as vertical slices or mechanism-reduction programs in small increments. |

The remaining 37 indexed listings range from 3 to 200 installs.

## Why This Matters for Hermes Agents

Builders spend real time wiring up the same engineering discipline over and over: how to test, how to refactor, how to structure a codebase, how to design an API. CityPaul's suite distills that into a coherent, mutually-referencing skill set where each skill points at the sibling it should load alongside, so an agent is told to run `tdd` together with `functional`, `front-end-testing` and the architecture skill the repo declares.

The skills are written for agents first: descriptions encode precise triggers and explicit do-not-use boundaries, and the heavier detail lives in `resources/` and `references/` files loaded on demand. That keeps the always-loaded surface small while still giving the agent a deep reference when a topic fires.

For an agent that edits production code, the practical value is the workflow discipline: RED-GREEN-REFACTOR as the default for behavior change, mutation testing as the end-of-phase evidence gate, and architecture skills that only apply when a project has opted in. Copying that opt-in convention keeps agents from over-applying heavy patterns like hexagonal architecture to CRUD code that does not need them.

## Usage

| You say | What happens |
|---|---|
| "Add a feature with tests first" | Loads the tdd skill and drives RED-GREEN-REFACTOR increments with functional alongside for logic changes. |
| "Refactor this function without changing behavior" | Loads refactoring, checks for a passing baseline and classifies the change by priority. |
| "Review this TypeScript for type safety" | Loads typescript-strict and applies the schema-first and branded-type guidance. |
| "Our tests pass but bugs still slip through" | Loads mutation-testing and runs Stryker to find surviving mutants and weak tests. |
| "Design a REST API for this service" | Loads api-design and applies contract-first conventions, RFC 9457 errors and pagination. |
| "Walk me through how to structure this codebase" | Loads structure-codebase and picks the lightest honest source-tree shape. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/citypaul/.dotfiles/main/claude/.claude/skills/tdd/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/citypaul/.dotfiles/main/claude/.claude/skills/planning/SKILL.md | head -12
```

After installing, run `npx skills@1.5.22 list -g` to confirm the skills are visible to your agent.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| teach-me | Pass | Pass | Pass |
| front-end-testing | Pass | Pass | Pass |
| react-testing | Pass | Pass | Pass |
| refactoring | Pass | Pass | Pass |
| cli-design | Pass | Pass | Pass |
| typescript-strict | Pass | Pass | Pass |
| hexagonal-architecture | Pass | Pass | Pass |
| twelve-factor | Pass | Pass | Pass |
| tdd | Pass | Pass | Pass |
| functional | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| domain-driven-design | Pass | Pass | Pass |
| diagrams | Pass | Pass | Pass |
| storyboard | Pass | Pass | Pass |
| planning | Pass | Pass | Pass |
| find-gaps | Pass | Pass | Pass |
| mutation-testing | Pass | Pass | Pass |
| characterisation-tests | Pass | Pass | Pass |
| expectations | Pass | Pass | Pass |

The sample covers 20 of 53 indexed listings, and all 60 verdicts are Pass across the Gen Agent Trust Hub, Socket and Snyk scanners. The remaining 33 listings carry no sampled verdicts. The installer is the main attack surface: it runs a shell script from a clone, so review install-claude.sh before executing it.

## Limitations

- Snapshot data, verified 2026-12-18: 6,950 combined installs across 53 indexed listings; 774 GitHub stars; NOASSERTION license; last pushed 2026-11-21. Counts drift over time.
- This is a personal dotfiles repository, not a dedicated skills product: the skills and CLAUDE.md are the popular part, while shell, tmux, zellij, gnupg and editor configs are also bundled.
- GitHub reports NOASSERTION for the license and the repo carries a LICENSE file; treat licensing as unverified rather than permissive by default.
- The recommended installer executes a shell script from a clone; inspect install-claude.sh and prefer a pinned commit over a moving main.
- Skills are auto-discovered patterns loaded on demand, and the install index (53 listings) outruns the sampled verdict set (20 skills).
- Slash commands and the nine Claude Code agents are Claude-Code-specific; other agents get the skills only.

## Related

- [Juparave Dotfiles - Flutter Riverpod Expert Setup](/hermes/skills/catalog/juparave-dotfiles-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [SuperClaude Skills - Claude Code Persona Suite Setup](/hermes/skills/catalog/tony363-superclaude-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `--skills-only` and add `--agent codex --agent cursor` if you want the skills without the Claude-Code-specific agents and commands.
- Load `tdd` alongside `functional`, `front-end-testing` and the architecture skill your repo declares; the skills are designed to combine, not to be used alone.
- Pin the install to a reviewed commit with `--version <tag-or-commit>` rather than a moving branch.
- Use `npx skills@1.5.22 find <query>` after install to discover more skills on skills.sh.
- Review `install-claude.sh` before executing; it is the one step that runs downloaded code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
