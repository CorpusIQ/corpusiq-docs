---
title: "Code Virtuoso - Skills, Agents and Playbooks for Coding"
description: "krzysztofsurdy/code-virtuoso: 1.8K combined installs across 49 listings; engineering skills, sub-agents and playbooks for Claude Code and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/krzysztofsurdy-code-virtuoso-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "claude code", "codex", "tdd"]
---

# Code Virtuoso - Setup Guide

**Source:** [krzysztofsurdy/code-virtuoso](https://www.skills.sh/krzysztofsurdy/code-virtuoso) via skills.sh - 1.8K combined installs across 49 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 27 stars, MIT license, `main` branch, last pushed 2026-10-27, seven plugin bundles (knowledge, tools, playbooks, frameworks, ai, agents, loop) with skills under nested `skills/<bundle>/<name>/SKILL.md` paths plus `agents/` and `roles/` directories, 594 files.
**Category:** Software engineering skills, sub-agents and team workflows
**Quality Tier:** 🟠 Orange. 20 of 49 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

Code Virtuoso is an agent-agnostic collection of 45 skills, 20 agents and 3 team workflows for software engineering, built on the open Agent Skills standard. It installs as a Claude Code plugin marketplace and works in Codex or any tool that reads SKILL.md files.

Contents ship in seven bundles: six knowledge skills, thirteen tool skills, eight playbooks, six framework skills, two AI-engineering skills, the agents bundle (twenty agents plus team workflows), and an opt-in delivery-loop plugin. Skills marked run by name never load on their own, costing no context until called.

## Installation

Install via the skills CLI, as a Claude Code plugin, or in Codex:

```bash
npx skills add krzysztofsurdy/code-virtuoso
```

Claude Code plugin commands:

```
/plugin marketplace add krzysztofsurdy/code-virtuoso
/plugin install knowledge-virtuoso@code-virtuoso
/plugin install agents-virtuoso@code-virtuoso
```

The agents in agents-virtuoso preload skills from knowledge-virtuoso, so install both. Codex installs skills from the marketplace and agents from a script: run `codex plugin marketplace add krzysztofsurdy/code-virtuoso` then `scripts/install-codex-agents.sh`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| symfony-upgrade | 133 | Deprecation-first Symfony upgrades. |
| symfony-components | 108 | Indexed listing with no counterpart in the current tree. |
| agentic-rules-writer | 69 | Write a short rules file, or trim an existing CLAUDE.md or AGENTS.md. |
| solid | 68 | Indexed listing with no counterpart in the current tree. |
| php-upgrade | 67 | PHP 7.4 to 8.5 upgrades with Rector and breaking changes. |
| design-patterns | 61 | Indexed listing with no counterpart in the current tree. |
| clean-architecture | 56 | Indexed listing with no counterpart in the current tree. |
| refactoring | 52 | Indexed listing with no counterpart in the current tree. |
| testing | 51 | Indexed listing with no counterpart in the current tree. |
| debugging | 50 | Root-cause method and post-mortem templates. |
| security | 49 | OWASP Top 10:2025, auth, secrets and secure coding. |
| api-design | 48 | Indexed listing with no counterpart in the current tree. |
| database-design | 44 | Indexed listing with no counterpart in the current tree. |
| scrum | 43 | Indexed listing with no counterpart in the current tree; the scrum-master agent covers this role. |
| git-workflow | 42 | Indexed listing with no counterpart in the current tree. |
| accessibility | 42 | WCAG 2.1 and 2.2, ARIA, keyboard use and a11y testing. |

The remaining 33 indexed listings range from 1 to 41 installs.

## Why This Matters for Hermes Agents

Agent-assisted software engineering fails quietly when the agent skips verification, guesses an API, or writes code before a spec exists. Code Virtuoso encodes the counter-patterns as reusable skills and sub-agents: a tdd playbook that enforces red before green, a finishing-branch playbook that blocks pushing while tests are red, and a verification-before-completion skill that requires evidence before claiming done.

The delivery-loop plugin is the strongest fit for a Hermes agent running in Claude Code: it feeds one small backlog item at a time and accepts it only when a verify command passes and a write-boundary guard approves. Opt-in guard hooks (secret files, edits to committed tests, a lint-and-test gate before stopping) protect ordinary sessions too.

For builders, the bundle structure matters: install only the bundles a job needs, and rely on run-by-name skills that cost no context until invoked. The suite also ships evals that check whether skills actually fire and behave, which is how a team verifies the prompts are doing work rather than assuming it.

## Usage

| You say | What happens |
|---|---|
| "Write a Symfony upgrade plan" | Loads symfony-upgrade and follows the deprecation-first approach. |
| "Trim my CLAUDE.md to what matters" | Loads agentic-rules-writer and writes or trims a short rules file. |
| "Upgrade this PHP service to 8.4" | Loads php-upgrade and applies Rector with breaking-change checks. |
| "Review my PR before merge" | Dispatches the review-squad workflow for parallel reviews merged into one report. |
| "Make this component accessible" | Loads accessibility and applies WCAG 2.1/2.2 and ARIA patterns. |
| "Root-cause this bug before patching" | Loads debugging and follows the reproduce-before-patch method. |

## Verification

Confirm skill files exist on the `main` branch; note the nested bundle paths:

```bash
curl -fsSL https://raw.githubusercontent.com/krzysztofsurdy/code-virtuoso/main/skills/knowledge/security/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/krzysztofsurdy/code-virtuoso/main/skills/frameworks/symfony/symfony-upgrade/SKILL.md | head -8
```

The skills.sh index lists these by flat name, but on disk they live under `skills/<bundle>/<name>/SKILL.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| symfony-upgrade | Pass | Pass | Fail |
| symfony-components | Pass | Pass | Pass |
| agentic-rules-writer | Pass | Pass | Pass |
| solid | Pass | Pass | Pass |
| php-upgrade | Pass | Pass | Warn |
| design-patterns | Pass | Warn | Pass |
| clean-architecture | Pass | Pass | Pass |
| refactoring | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| debugging | Pass | Pass | Pass |
| security | Pass | Pass | Pass |
| api-design | Pass | Pass | Pass |
| database-design | Pass | Pass | Pass |
| scrum | Pass | Pass | Pass |
| git-workflow | Pass | Pass | Pass |
| accessibility | Pass | Pass | Pass |
| performance | Pass | Pass | Pass |
| microservices | Pass | Pass | Pass |
| frontend-dev | Pass | Pass | Pass |
| cicd | Pass | Pass | Pass |

The sample covers 20 of 49 indexed listings, with 57 Pass, 2 Warn and 1 Fail across the three scanners. The single Fail is a Snyk finding on symfony-upgrade; the two Warn cells are Snyk on php-upgrade and Socket on design-patterns. The other 29 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 1,804 combined installs across 49 indexed listings; 27 GitHub stars; MIT; last pushed 2026-10-27. Counts drift over time.
- Ten table rows are indexed listings with no matching skill directory in the current tree (symfony-components, solid, design-patterns, clean-architecture, refactoring, testing, api-design, database-design, scrum, git-workflow); they carry install counts from an earlier flat layout.
- Only 20 of the 49 indexed listings carry a sampled security verdict above.
- Skills and agents live in nested bundle paths, so the skills.sh flat names do not match the on-disk directory structure one to one.
- The loop-virtuoso delivery-loop bundle is Claude Code only, because it ships hooks and scripts.

## Related

- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)
- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup)
- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup)
- [Fusengine Claude Plugins - PHP and JS Plugin Suite Setup](/hermes/skills/catalog/fusengine-claude-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the bundles a job needs; run-by-name skills cost no context until called.
- In Claude Code, use `/loop-virtuoso:doctor` to audit a setup and `/loop-virtuoso:scaffold` for starter templates.
- Read the agent specs in AGENTS.md before relying on them headless.
- Run the evals in evals/README.md to confirm skills fire and behave before wiring them into a workflow.
- Install both knowledge-virtuoso and agents-virtuoso, since the agents preload the knowledge skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*