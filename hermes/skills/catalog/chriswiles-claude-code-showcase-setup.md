---
title: "Claude Code Showcase - Project Config Skills Setup"
description: "chriswiles/claude-code-showcase: 0.6K combined installs across 6 listings; Claude Code project config with skills, hooks, agents and Actions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chriswiles-claude-code-showcase-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "hooks", "github actions", "code review"]
---

# Claude Code Showcase - Setup Guide

**Source:** [chriswiles/claude-code-showcase](https://www.skills.sh/chriswiles/claude-code-showcase) via skills.sh - 0.6K combined installs across 6 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 6,094 stars, no LICENSE file, `main` branch, last pushed 2026-01-06, six skills under `.claude/skills/<name>/SKILL.md` alongside agents, commands and hooks, 30 files.
**Category:** Claude Code project configuration (skills, hooks, agents, slash commands and GitHub Actions workflows).
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

chriswiles/claude-code-showcase is a worked example of a full Claude Code project configuration: six domain skills plus agents, commands, hooks and GitHub Actions workflows that automate quality gates and maintenance. It is a template for teams that want an agent to generate code matching their patterns out of the box.

The six skills encode project-specific conventions: core-components documents the design system, testing-patterns covers Jest and TDD, and systematic-debugging enforces a four-phase methodology with root cause analysis before any fix. Around them sit a code review agent, a skill evaluation hook that suggests skills on every prompt, and scheduled workflows for docs sync, code quality and dependency audits.

## Installation

The repository is a configuration template rather than an npm package. Create the directory layout, then copy what you need:

```bash
mkdir -p .claude/{agents,commands,hooks,skills}
```

Copy the individual folders (skills, agents, commands, hooks) into your project's `.claude/` directory. For the skill evaluation hook, copy `.claude/hooks/` and register it in `.claude/settings.json` under the UserPromptSubmit event, then customize `skill-rules.json` with your project's skills and triggers.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| systematic-debugging | 189 | Four-phase debugging methodology with root cause analysis before any fix. |
| formik-patterns | 118 | Formik form handling with validation patterns. |
| react-ui-patterns | 91 | React UI patterns for loading states, error handling and data fetching. |
| testing-patterns | 85 | Jest testing patterns, factory functions, mocking and TDD workflow. |
| core-components | 79 | Core component library and design system patterns with design tokens. |
| graphql-schema | 74 | GraphQL queries, mutations and code generation patterns. |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Most teams bolt on skills and hooks piecemeal, but this repository shows how the pieces fit into one configuration: CLAUDE.md project memory, settings hooks that block edits on the main branch and auto-format, MCP servers for JIRA and GitHub, and skills that teach project conventions. A Hermes agent building out a repository's agent configuration can copy the structure instead of inventing it.

The skill evaluation hook is the most reusable idea: on every prompt it scores keywords, patterns, file paths and intent to suggest which skill should activate, so skills load when they are relevant rather than always or never. That routing pattern transfers directly to Hermes-style skill loading.

## Usage

| You say | What happens |
|---|---|
| "Add a test for this component" | testing-patterns applies Jest factories, mocking and the AAA pattern. |
| "Debug this failing test, no fixes without a root cause" | systematic-debugging runs the four-phase methodology. |
| "Build a form with validation" | formik-patterns applies Formik handling and validation patterns. |
| "Wire a loading state into this screen" | react-ui-patterns covers loading, error and empty states. |
| "Add a query to the API layer" | graphql-schema applies query, mutation and codegen patterns. |
| "Use the design system for this button" | core-components applies the component library and tokens. |

## Verification

Confirm a skill file exists on the `main` branch before copying:

```bash
curl -fsSL https://raw.githubusercontent.com/chriswiles/claude-code-showcase/main/.claude/skills/systematic-debugging/SKILL.md | head -12
```

After copying, confirm the skills appear under `.claude/skills/` and that `.claude/settings.json` references the hooks you want.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| systematic-debugging | Pass | Pass | Pass |
| formik-patterns | Pass | Pass | Pass |
| react-ui-patterns | Pass | Pass | Pass |
| testing-patterns | Pass | Pass | Pass |
| core-components | Pass | Pass | Pass |
| graphql-schema | Pass | Pass | Pass |

The sample covers all 6 indexed listings and every verdict is Pass across all three scanners: 18 Pass, 0 Warn, 0 Fail. The repository has no LICENSE file, so treat it as reference material and confirm the license before copying it into production.

## Limitations

- Snapshot data, verified 2026-12-24: 636 combined installs across 6 indexed listings; 6,094 GitHub stars; no LICENSE file; last pushed 2026-01-06. Counts drift over time.
- The repository has no LICENSE file even though the README describes it as MIT; treat it as reference material until a license is confirmed.
- The last push was January 2026, so the configuration may lag current Claude Code features.
- The GitHub Actions workflows need an ANTHROPIC_API_KEY repository secret, and scheduled runs carry a cost.
- The skill evaluation hook patterns target this repository's conventions, so you must customize skill-rules.json for your own.

## Related

- [Claude Workflow v2 - Universal Agent Skills Setup](/hermes/skills/catalog/cloudai-x-claude-workflow-v2-setup)
- [AIBlueprint Skills - Claude Code Configuration Setup](/hermes/skills/catalog/melvynx-aiblueprint-setup)
- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)
- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with CLAUDE.md, then add skills incrementally as pain points emerge.
- Copy the skill evaluation hook and rewrite skill-rules.json for your own skills.
- Use the PreToolUse hook to block edits on protected branches.
- Add the ANTHROPIC_API_KEY secret before enabling the PR review workflow.
- Commit everything except settings.local.json and user-specific credentials.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
