---
title: "AI Factory Skills - Spec-Driven Dev Environment Setup"
description: "lee-to/ai-factory: 3.7K combined installs across 55 listings; spec-driven AI development skills, CLI and multi-agent harness."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lee-to-ai-factory-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "ai factory", "coding workflow", "multi-agent"]
---

# AI Factory Skills - Setup Guide

**Source:** [lee-to/ai-factory](https://www.skills.sh/lee-to/ai-factory) via skills.sh - 3.7K combined installs across 55 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 1,185 stars, no LICENSE file, `2.x` branch, last pushed 2026-12-12, 35 skill directories under `skills/<name>/SKILL.md` plus CLI source, subagent bundles and docs (540 files).
**Category:** Spec-driven development / AI coding framework
**Quality Tier:** 🟠 Orange. 20 of 55 sampled skills, 3 scanners each: 51 Pass, 8 Warn, 1 Fail.

AI Factory is a one-command AI development environment built around a spec-driven workflow. The `ai-factory init` wizard asks which agent you use, installs the relevant `aif-*` skills, and configures MCP servers, then exposes slash commands that take a feature from plan to implementation to review. The skills-only path, `npx skills add lee-to/ai-factory --skill '*'`, installs just the skill files without the CLI, MCP auto-configuration, agent transformers or the interactive wizard.

The 55 indexed listings span the whole lifecycle: planning (`aif-plan` in fast, full and ultra modes), implementation (`aif-implement`), review (`aif-review`), fixes that feed back into the skills themselves (`aif-fix` and `aif-evolve`), plus security, docs, CI, Docker and build-automation skills. It ships native subagent bundles for Claude Code, Codex and Google Antigravity 2.0, and transformers for several other agents.

## Installation

The full CLI environment:

```bash
npm install -g ai-factory
# or
mise use -g npm:ai-factory
```

Then initialize a project (interactive wizard, or non-interactive with flags):

```bash
ai-factory init
ai-factory init --agents claude,codex --mcp playwright,github
```

For the skills only, without the full setup:

```bash
npx skills add lee-to/ai-factory --skill '*'
npx skills add lee-to/ai-factory --skill '*' --global
```

The README notes the skills-only path installs only the skill files; CLI commands (`ai-factory init/update/upgrade`), MCP auto-configuration, agent transformers and the interactive wizard are not available that way.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aif-plan | 148 | Plan a feature in fast, full or ultra mode; ultra creates an indexed multi-file bundle with deeply specified phases. |
| aif-implement | 141 | Execute tasks from the current plan sequentially, marking completion and preserving progress across sessions. |
| aif-improve | 140 | Refine an existing plan with a second iteration; the +check flag validates via a fresh-context subagent. |
| aif-skill-generator | 139 | Generate complete Agent Skills packages with SKILL.md, references, scripts and templates. |
| aif-commit | 138 | Create Conventional Commits messages from staged changes. |
| aif-security-checklist | 136 | Run a security audit checklist based on OWASP Top 10 and best practices. |
| aif-fix | 136 | Fix a bug, fix-now or plan-first; reproduce first on regressions, then implement and rerun. |
| aif | 135 | Set up agent context for a project: analyze the stack, install skills, generate custom skills, configure MCP. |
| aif-review | 135 | Review staged changes or a pull request for bugs, security and performance; +check validates findings. |
| aif-evolve | 135 | Self-improve skills from project context, accumulated patches and codebase patterns. |
| aif-docs | 135 | Generate and maintain project documentation with a lean README landing page and topic docs. |
| aif-verify | 132 | Verify completed implementation against the plan, including compile, tests and quality standards. |
| aif-grounded | 132 | Reliability gate forcing evidence-based reasoning and explicit uncertainty instead of guesses. |
| aif-roadmap | 130 | Create or update the project roadmap with milestones. |
| aif-rules | 128 | Append project-specific rules and conventions to the RULES.md artifact. |
| aif-build-automation | 128 | Generate or enhance a Makefile, Taskfile.yml, Justfile or Magefile with missing targets and best practices. |

The remaining 39 indexed listings range from 1 to 127 installs.

## Why This Matters for Hermes Agents

Spec-driven development is a repeatable answer to the hardest part of building with AI: keeping the agent on a reviewed plan instead of wandering. AI Factory encodes that as a plan file the agent executes task by task, which makes work resumable, reviewable and predictable across sessions.

The self-improvement loop is the interesting part. `/aif-fix` records what went wrong, and `/aif-evolve` turns those patches into refined skill rules, so the tooling gets sharper as you use it. For a builder maintaining their own agent skills, that is a pattern worth studying even if you never adopt the framework.

The suite also lands the unglamorous but load-bearing work: conventional commits, security checklists, Docker and CI generation, and a reliability gate (`aif-grounded`) that forces evidence over guesses. Multi-agent support is broad, with native subagent bundles and transformers rather than one hard-coded host.

## Usage

| You say | What happens |
|---|---|
| "Plan user authentication with OAuth" | `/aif-plan` analyzes the codebase and creates a branch and a step-by-step plan file. |
| "Implement the plan" | `/aif-implement` works through the tasks in order and commits at checkpoints. |
| "Does this repo already support OAuth providers?" | `/aif-grounded` returns a strictly evidence-based answer instead of guessing. |
| "Review this PR" | `/aif-review` checks for bugs, security issues and performance problems. |
| "Fix: TypeError on property of undefined" | `/aif-fix` reproduces, implements a fix and records the lesson for `/aif-evolve`. |
| "Set up CI with GitHub Actions" | `/aif-ci github` generates a pipeline with linting, static analysis and tests. |
| "Generate docs for the project" | `/aif-docs` writes a README landing page plus topic docs in the configured docs directory. |

## Verification

Confirm the skill files exist on the `2.x` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lee-to/ai-factory/2.x/skills/aif/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lee-to/ai-factory/2.x/skills/aif-plan/SKILL.md | head -12
```

After installing the CLI, run `ai-factory init` and confirm it lists your agent and the skills it proposes before accepting.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aif-plan | Pass | Pass | Pass |
| aif-implement | Pass | Pass | Pass |
| aif-improve | Pass | Pass | Warn |
| aif-skill-generator | Pass | Pass | Warn |
| aif-commit | Pass | Pass | Pass |
| aif-security-checklist | Pass | Pass | Pass |
| aif-fix | Pass | Pass | Pass |
| aif | Pass | Pass | Warn |
| aif-review | Pass | Pass | Warn |
| aif-evolve | Pass | Pass | Warn |
| aif-docs | Pass | Pass | Warn |
| aif-verify | Pass | Pass | Pass |
| aif-grounded | Pass | Pass | Pass |
| aif-roadmap | Pass | Pass | Pass |
| aif-rules | Pass | Pass | Pass |
| aif-build-automation | Pass | Pass | Pass |
| aif-best-practices | Pass | Pass | Pass |
| aif-architecture | Pass | Pass | Pass |
| aif-dockerize | Pass | Warn | Warn |
| aif-loop | Fail | Pass | Pass |

The sample covers 20 of 55 indexed listings, with 51 Pass, 8 Warn and 1 Fail across the three scanners. Most listings are clean; the one Fail is `aif-loop` on the Gen Agent Trust Hub, and `aif-dockerize` carries a Warn there. Socket is Pass across the board.

## Limitations

- Snapshot data, verified 2026-12-21: 3,740 combined installs across 55 indexed listings; 1,185 GitHub stars; no LICENSE file; last pushed 2026-12-12. Counts drift over time.
- The 55 indexed listings include 20 index-only names (18 `ai-factory.*` dot-prefixed names plus `ai-factory` and `aif-deploy`) that have no separate directories in the current tree; they are dispatched by the CLI and plugin layer.
- The README declares MIT, but no LICENSE file is present in the current tree; treat licensing as unverified.
- The skills-only `npx skills` path omits the CLI, MCP auto-configuration, agent transformers and the interactive wizard.
- `aif-loop` carries a Gen Agent Trust Hub Fail and `aif-dockerize` a Warn there; read those skills before production use.

## Related

- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup)
- [CoBrew Skills - Standardized Coding Workflow Setup](/hermes/skills/catalog/buiducnhat-cobrew-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the `--agents` and `--mcp` flags for a non-interactive `ai-factory init` in scripts.
- Start features with `/aif-plan` and let `/aif-implement` run the plan task by task so progress survives session restarts.
- Reach for `/aif-grounded` whenever you need a strictly verified answer before changing anything.
- Keep the skills-only install in mind for projects where you want the `aif-*` skills without the CLI or MCP auto-configuration.
- Let `/aif-fix` feed `/aif-evolve`; the improvement loop is where the suite pays off over time.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
