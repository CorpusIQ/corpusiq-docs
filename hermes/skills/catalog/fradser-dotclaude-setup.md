---
title: "DotClaude Skills - Claude Code Plugin Collection Setup"
description: "fradser/dotclaude: 5.3K combined installs across 95 listings; 23 Claude Code plugins for git, GitHub, BDD and dev workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fradser-dotclaude-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "git workflow", "bdd", "plugin"]
---

# DotClaude Skills - Setup Guide

**Source:** [fradser/dotclaude](https://www.skills.sh/fradser/dotclaude) via skills.sh - 5.3K combined installs across 95 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 600 stars, MIT license, `main` branch, last pushed 2026-11-06, 23 Claude Code plugins each with `<plugin>/skills/<name>/SKILL.md` plus a `.claude-plugin/marketplace.json` (2,550 files).
**Category:** Development workflow / Claude Code plugin collection
**Quality Tier:** 🟠 Orange. 20 of 95 sampled skills, 3 scanners each: 50 Pass, 5 Warn, 5 Fail.

DotClaude is a curated collection of 23 Claude Code plugins covering git automation, GitHub project operations, BDD-first engineering, refactoring, hardware EDA, video authoring, and office document generation. The flagship plugins are git and git-flow (conventional commits plus feature, hotfix and release pipelines), git-agent (an AI-first git CLI with health scans and secret-leak checks), and superpowers (BDD and workflow orchestration with self-improving skills).

The collection is broader than git: it mirrors upstream projects such as mattpocock/skills, larksuite/cli, heygen-com/hyperframes and coreyhaines31/marketingskills, and ships specialized agents for patent generation, SwiftUI review, image generation, autonomous research and long-form article writing. Most plugins install with a single `claude plugin install <name>@frad-dotclaude` command.

## Installation

The repo README carries no `npx skills` line; it installs per plugin with Claude Code's plugin command. The skills.sh listing command is:

```bash
npx skills add fradser/dotclaude
```

In Claude Code, install individual plugins from the collection by name:

```bash
claude plugin install git@frad-dotclaude
claude plugin install github@frad-dotclaude
claude plugin install superpowers@frad-dotclaude
claude plugin install refactor@frad-dotclaude
```

Each plugin ships a `.claude-plugin/plugin.json` and its own skills under `<plugin>/skills/`, so a Hermes or SKILL.md-capable agent can also drop the individual skill directories straight into its skills folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| patent-architect | 628 | Searches prior art via SerpAPI and generates Chinese patent application forms. |
| agent-browser | 156 | Indexed listing with no counterpart in the current tree. |
| behavior-driven-development | 153 | Applies BDD with Gherkin scenarios and TDD before writing production code. |
| executing-plans | 128 | Executes a written plan via per-batch sub-agent coordinators with verification between batches. |
| commit-and-push | 128 | Creates conventional git commits and pushes to the remote repository. |
| brainstorming | 126 | Turns a feature idea into implementation-ready BDD specs via autonomous codebase research. |
| writing-plans | 125 | Breaks a brainstorming design into detailed per-batch implementation tasks. |
| systematic-debugging | 125 | Runs a 4-phase root-cause analysis before any code change. |
| refactor-project | 124 | Automated project-wide refactoring with cross-file optimization. |
| plugin-best-practices | 123 | Validates Claude Code plugin structure and frontmatter compliance. |
| finish-release | 123 | Merges a release into main and develop with a tag via git-flow. |
| commit | 123 | Creates clean, conventional git commits using standard git. |
| finish-hotfix | 122 | Merges a hotfix into main and develop via git-flow. |
| start-release | 120 | Begins a version release branch via git-flow. |
| finish-feature | 120 | Merges a feature branch into develop via git-flow. |
| start-hotfix | 119 | Begins a hotfix branch for a production issue via git-flow. |
| start-feature | 119 | Starts a feature branch via git-flow. |
| optimize-plugin | 119 | Validates and optimizes Claude Code plugins against best practices. |
| create-prd | 119 | Writes a product requirements document from a feature request. |

The remaining 76 indexed listings range from 2 to 118 installs.

## Why This Matters for Hermes Agents

Most of these skills encode a discipline agents are rarely given by default: write the plan before the code, commit atomically with conventional messages, and finish work through an explicit release pipeline. A builder who layers the git and superpowers plugins onto an agent gets a repeatable loop from idea to merged release, with verification and commits between every batch.

The git-flow skills are the notable part. Rather than a generic "commit this" helper, they give the agent the full start/feature/hotfix/release lifecycle with semantic versioning and post-finish cleanup, so a multi-branch release is a scripted sequence instead of an ad-hoc set of merges.

The collection also demonstrates how to package many small skills as plugins. Each plugin is self-contained with its own README, marketplace entry and skill folders, which makes the whole set easy to audit and copy piecemeal into a Hermes skills directory.

## Usage

| You say | What happens |
|---|---|
| "Start a new feature" | start-feature creates a git-flow feature branch from develop. |
| "Commit and push my changes" | commit-and-push writes a conventional commit and pushes to the remote. |
| "Why is this test failing?" | systematic-debugging runs root-cause analysis before touching code. |
| "Turn this idea into a plan" | brainstorming writes BDD specs, then writing-plans turns them into per-batch tasks. |
| "Ship a release" | start-release then finish-release cuts a tagged release on main and develop. |
| "File a patent for this invention" | patent-architect searches prior art and generates Chinese patent forms. |

## Verification

Confirm representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/fradser/dotclaude/main/git/skills/commit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/fradser/dotclaude/main/superpowers/skills/writing-plans/SKILL.md | head -12
```

In Claude Code, run `/plugin marketplace add` against the repo and `/plugin validate` on a plugin before installing it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| patent-architect | Pass | Pass | Warn |
| agent-browser | Warn | Pass | Fail |
| behavior-driven-development | Pass | Pass | Pass |
| executing-plans | Pass | Warn | Fail |
| commit-and-push | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Fail |
| writing-plans | Pass | Warn | Fail |
| systematic-debugging | Pass | Pass | Fail |
| refactor-project | Pass | Pass | Pass |
| plugin-best-practices | Pass | Pass | Pass |
| finish-release | Pass | Pass | Pass |
| commit | Pass | Pass | Pass |
| finish-hotfix | Pass | Pass | Pass |
| start-release | Pass | Pass | Pass |
| finish-feature | Pass | Pass | Pass |
| start-hotfix | Pass | Pass | Pass |
| start-feature | Pass | Pass | Pass |
| optimize-plugin | Pass | Pass | Pass |
| create-prd | Pass | Pass | Pass |
| create-issues | Pass | Pass | Warn |

The sample covers 20 of 95 indexed listings: 50 Pass, 5 Warn and 5 Fail verdicts. All five Fails are Snyk results (agent-browser, executing-plans, brainstorming, writing-plans, systematic-debugging); the Warns land on Snyk (patent-architect, create-issues), Socket (executing-plans, writing-plans) and the Gen Agent Trust Hub (agent-browser). Read the security pages for the five Snyk-flagged skills before wiring them into an automated pipeline.

## Limitations

- Snapshot data, verified 2026-12-20: 5,348 combined installs across 95 indexed listings; 600 GitHub stars; MIT license; last pushed 2026-11-06. Counts drift over time.
- The install index outruns the tree: agent-browser carries 156 installs but has no matching SKILL.md anywhere in the current tree, and commit and commit-and-push exist in two plugins (git and git-agent) under one indexed listing each.
- The README and install commands target Claude Code; Hermes can read the SKILL.md layer, but plugin hooks, slash commands and `.claude-plugin/` metadata are Claude Code conventions.
- Several skills call external services: patent-architect uses SerpAPI, and the antigravity plugin needs GEMINI_API_KEY and uv, so not every skill is usable without extra keys.
- Security verdicts cover only 20 of the 95 indexed listings; the remaining 75 are unscored.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [writing-plans + subagent-driven-development Setup Guide](/hermes/skills/catalog/writing-plans-subagent-development-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins you need; each plugin is self-contained, so you can pick git plus superpowers and skip the rest.
- Treat the git-flow skills as a sequence: start-feature before finish-feature, start-release before finish-release, or the pipeline will not find its branches.
- Use systematic-debugging before any edit on a bug with an unknown cause; it enforces root-cause analysis over guessing.
- Keep API keys out of prompts; the antigravity and generate-image plugins read GEMINI_API_KEY from the environment.
- Before installing, curl the plugin's SKILL.md on the `main` branch to confirm the listing matches what the tree actually ships.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
