---
title: "NextStage Agent Skills - Spec-Driven Development Setup"
description: "nextstage-brasil/agent-skills: 9.3K combined installs across 96 listings; spec-driven development, GitLab integration, and agent engineering skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nextstage-brasil-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "gitlab", "agent engineering"]
---

# NextStage Agent Skills - Setup Guide

**Source:** [nextstage-brasil/agent-skills](https://www.skills.sh/nextstage-brasil/agent-skills) via skills.sh - 9.3K combined installs across 96 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-16, flat catalog of skills at `skills/<skill-id>/SKILL.md` with `references/` and `evals/` per skill (782 files).
**Category:** Spec-driven development / GitLab agent workflows
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 43 Pass, 14 Warn, 3 Fail.

NextStage Brasil maintains agent-agnostic skills for the open skills ecosystem. The catalog spans spec-driven development, GitLab issue execution, code quality gates, testing and brownfield onboarding, decoupled from any single harness. Skills use a session boot (`AGENTS.md` at the project root, then `.nextstage-harness/rules/`).

The suite is a flat catalog, one directory per skill, with nested workers for project management and a five-stage agent pipeline (`ns-agent-adaptation` through `ns-agent-app-integration`). Install happens through the Skills CLI or the `npx @nextstage-brasil/harness` wizard.

## Installation

The recommended path is the interactive harness wizard:

```bash
npx @nextstage-brasil/harness
```

It picks a preset, resolves skill dependencies, runs `npx skills add`, and optionally scaffolds `AGENTS.md` plus a `docs/` layout. Non-interactive: `npx @nextstage-brasil/harness --preset spec-driven --yes`.

Manual install via the Skills CLI (pass `--full-depth` so reference files come along):

```bash
npx skills add nextstage-brasil/agent-skills@ns-harness --full-depth -y
npx skills add nextstage-brasil/agent-skills --full-depth --all -y
```

Global install of a single skill adds `-g`. Browse the catalog with `npx skills add nextstage-brasil/agent-skills --list --full-depth`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ns-gitlab-board-sync | 1,467 | Sync existing GitLab issues with local planning: milestone, labels, status, assignee, estimates and spent time. |
| ns-harness | 303 | Harness boot and brownfield prepare: architecture rules, brownfield map, reverse spec and AGENTS.md generation. |
| ns-spec-driven | 259 | Spec-driven delivery face: clarify, requirements, tasks, implement and resume a version from disk. |
| ns-gitlab-ci-generator | 247 | Generate and adapt .gitlab-ci.yml for SaaS monorepos with backend and frontend. |
| ns-project-manager | 223 | Gated PM: clarify, RICE/WSJF prioritization, sprint, PERT/Monte Carlo, PRD and roadmap. |
| ns-execution-gitlab-issue | 212 | Execute a GitLab issue end-to-end with status gates, worktree isolation and atomic delivery. |
| ns-requirements-enricher | 211 | Produce a codebase-grounded implementation brief for one GitLab issue or pasted scope. |
| ns-langgraph-agents | 209 | LangGraph.js agent runtime: StateGraph, MCP wiring, HITL/SSE, guard and coverage gates. |
| ns-best-practices | 207 | Security, compatibility, accessibility and Web Interface Guidelines review. |
| ns-frontend-design | 206 | Distinctive production UI: layout, typography, motion and polish, avoiding AI-slop. |
| ns-investigator | 205 | Root-cause diagnosis from errors, logs, stack traces or failing tests. |
| ns-autonomous | 205 | Autonomous execution engine: plans depth, resolves doubts, multi-agent work in an isolated worktree. |
| ns-e2e-tests | 204 | Implement or refactor Cypress E2E specs in an independent tests-e2e/ directory. |
| ns-docs-writer | 203 | Human-facing project docs: README, docs/ guides, runbooks and contributor markdown. |
| ns-coder | 203 | Ad-hoc coding: bug fixes, refactors, scripts and migrations without full SDD. |
| ns-backend-tests | 203 | PHPUnit unit and integration tests in the backend package, Docker-only. |

The remaining 80 indexed listings range from 7 to 194 installs.

## Why This Matters for Hermes Agents

Spec-driven development and GitLab integration are exactly the workflows where an agent either follows a strict contract or silently diverges. These skills encode the contract: status gates, worktree isolation, a mandatory code-then-judge loop, and a reviewer that only approves at score 10.

The delivery loop is deliberately sequential, so the agent cannot skip steps. ns-coder or ns-execution-gitlab-issue produce the change, ns-reviewer gates it, ns-judge proves delivery against acceptance criteria, and ns-living-spec folds the result into living docs. For a builder wiring an agent into a real delivery pipeline, that ordering is the reusable pattern.

The suite is also honest about scope. The routing rules tell each skill what not to do, so an agent that wants a quick fix lands in ns-coder while a multi-day feature lands in ns-spec-driven instead of muddling through.

## Usage

| You say | What happens |
|---|---|
| "Prepare this repo" | The harness brownfield flow reverse-specs the codebase and generates architecture rules plus AGENTS.md. |
| "Spec a new feature" | ns-spec-driven runs clarify, requirements, tasks (unit and e2e), then implement and close. |
| "Execute this GitLab issue" | ns-execution-gitlab-issue runs status gates, worktree isolation and the code-then-judge loop, then opens an MR. |
| "Why does this test fail?" | ns-investigator root-causes from logs and stack traces, with an optional minimal fix. |
| "Review this code" | ns-reviewer runs the SOLID/security gate; ns-judge proves delivery against acceptance criteria. |
| "Plan the sprint" | ns-project-manager runs clarification, RICE/WSJF prioritization and PERT/Monte Carlo scheduling. |
| "Wire MCP tools into my LangGraph agent" | ns-langgraph-agents scaffolds the agent runtime and wires MCP plus HITL streaming. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nextstage-brasil/agent-skills/main/skills/ns-spec-driven/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/nextstage-brasil/agent-skills/main/skills/ns-coder/SKILL.md | head -12
```

After installing, confirm the skills land under `.agents/skills/` (Cursor, Antigravity) or the `.claude/skills/` symlink, then run `npx @nextstage-brasil/harness list --presets` to see what is available.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ns-gitlab-board-sync | Pass | Pass | Warn |
| ns-harness | Pass | Pass | Warn |
| ns-spec-driven | Pass | Pass | Warn |
| ns-gitlab-ci-generator | Pass | Warn | Fail |
| ns-project-manager | Pass | Pass | Warn |
| ns-execution-gitlab-issue | Pass | Pass | Warn |
| ns-requirements-enricher | Pass | Pass | Warn |
| ns-langgraph-agents | Pass | Warn | Warn |
| ns-best-practices | Pass | Pass | Fail |
| ns-frontend-design | Pass | Pass | Pass |
| ns-investigator | Pass | Pass | Pass |
| ns-autonomous | Pass | Pass | Warn |
| ns-e2e-tests | Pass | Pass | Pass |
| ns-docs-writer | Pass | Pass | Pass |
| ns-coder | Pass | Pass | Warn |
| ns-backend-tests | Pass | Pass | Fail |
| ns-reviewer | Pass | Pass | Warn |
| ns-living-spec | Pass | Pass | Pass |
| mcp-gitlab-usage | Pass | Pass | Warn |
| ns-judge | Pass | Pass | Warn |

Across the 20 sampled skills the scanners returned 43 Pass, 14 Warn and 3 Fail verdicts. The three Fails are Snyk findings on ns-gitlab-ci-generator, ns-best-practices and ns-backend-tests; the Gen Agent Trust Hub is Pass on every sampled skill.

## Limitations

- Snapshot data, verified 2026-12-20: 9,318 combined installs across 96 indexed listings; 0 GitHub stars; Apache-2.0 license; last pushed 2026-12-16. Counts drift over time.
- The install index carries 96 listings, far more than the README's curated catalog; many low-install rows are retired or alias names (ns-agent-engineering and ns-multi-agent-architect map to newer skills via retired-skills.json).
- The `depends` field in skill frontmatter is ignored by `skills@1.5.14` until vercel-labs/skills#861 merges, so peer skills must be installed manually.
- The qa preset requires Python 3.9+ and is warned on every install path.
- The README frames the repo for Claude Code and Cursor; other SKILL.md-capable agents can read the skill layer.

## Related

- [Agents Best Practices - Harness Design Skill Setup](/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [vladmdgolam Agent Skills - Blender and Cinema 4D Setup](/hermes/skills/catalog/vladmdgolam-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `npx @nextstage-brasil/harness --preset <name> --yes` for a non-interactive install of a whole preset (spec-driven, gitlab, qa, project-manager, frontend, agents, full).
- Pass `--full-depth` on every `npx skills add` so reference files come along.
- Run `/ns-harness prepare this repo` before any brownfield implementation work.
- Chain the delivery loop in order: ns-coder / ns-execution-gitlab-issue / ns-autonomous, then ns-reviewer, then ns-judge, then ns-living-spec.
- `mcp-gitlab-usage` is provisioned by the GitLab MCP server on first use, not installed from the catalog.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
