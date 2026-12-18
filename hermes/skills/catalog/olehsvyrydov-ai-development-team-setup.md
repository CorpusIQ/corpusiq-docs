---
title: "AI Development Team - Agent Workflow Framework Setup"
description: "olehsvyrydov/ai-development-team: 1.5K combined installs across 42 listings; an AI dev team of specialist agents with an enforced workflow."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/olehsvyrydov-ai-development-team-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "agents", "workflow", "code review", "tdd"]
---

# AI Development Team - Setup Guide

**Source:** [olehsvyrydov/ai-development-team](https://www.skills.sh/olehsvyrydov/ai-development-team) via skills.sh - 1.5K combined installs across 42 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 20 stars, MIT license, `main` branch, last pushed 2026-11-19, skills at `claude/skills/<category>/<name>/SKILL.md` with 304 files.
**Category:** AI development team and workflow agent skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 46 Pass, 12 Warn, 2 Fail.

AI Development Team is a reusable agent-team framework: a 15-agent core team (Product Owner, Scrum Master, Business Analyst, Solution Architect, developers, reviewers, testers, SecOps and more) plus on-demand specialists, auto-loading language skills and cross-cutting process skills, all governed by a proportional workflow with approval gates. The framing is process, not prompts: each change gets right-sized gates recorded per ticket instead of left to a model's memory.

It installs as a Claude Code plugin (where it can also block git commit, push and PR creation while a hard pre-implementation gate is unmet) or via a universal installer for Cursor, Kiro and VS Code. A `workflow-engine` skill classifies each change and records the gates it requires, and a `workflow.yaml` definition right-sizes the process via solo, small-team and regulated presets.

## Installation

As a Claude Code plugin, declare it per project in `.claude/settings.json`:

```jsonc
{
  "extraKnownMarketplaces": {
    "aidevteam": {
      "source": { "source": "github", "repo": "olehsvyrydov/AI-development-team" }
    }
  },
  "enabledPlugins": { "ai-dev-team@aidevteam": true }
}
```

Trust the directory when prompted; verify with `claude plugin details ai-dev-team`. Skills arrive namespaced (`ai-dev-team:arch`) with short aliases (`/arch`) intact.

For any editor, use the universal installer:

```bash
git clone https://github.com/olehsvyrydov/AI-development-team.git
cd AI-development-team
./install.sh
```

Non-interactive: `./install.sh --editors=all --preset=solo --yes`. The preset is `solo`, `small-team`, `parallel-team` or `regulated`.

The README carries no bare `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add olehsvyrydov/ai-development-team
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| legal-counsel | 253 | Senior Legal Counsel: legal advice, contract drafting, compliance, data protection, employment law. |
| accountant | 191 | Senior Accountant and CFO: tax planning, VAT/sales tax, forecasting, accounting app logic. |
| ui-designer | 120 | Senior UI/UX Design Architect: landing pages, dashboards, design systems, brand-aligned UI. |
| frontend-reviewer | 75 | TypeScript-focused code review: ESLint, accessibility. |
| backend-reviewer | 75 | Java/Kotlin-focused code review: Checkstyle, SonarQube. |
| product-owner | 61 | Product Owner: vision, backlog, user stories with acceptance criteria, releases and sprints. |
| business-analyst | 59 | Business Analyst: market research, requirements, process models, cost-benefit analysis. |
| e2e-tester | 43 | E2E testing with Playwright and Detox: critical flows, cross-browser, visual regression. |
| frontend-tester | 42 | Frontend QA: React unit tests, React Testing Library, custom hooks, API mocking. |
| tester | 41 | QA Engineer: test case design, BDD specs, feature validation, exploratory testing. |
| backend-tester | 41 | Java testing: JUnit unit tests, Testcontainers integration tests, StepVerifier reactive tests. |
| technical-writer | 37 | Technical Writer: API docs, C4 and Mermaid diagrams, changelogs, READMEs. |
| solution-architect | 35 | Principal Solution Architect: technology choices, Saga and CQRS patterns, ADRs. |
| reviewer | 35 | Senior full-stack code reviewer: Java/Kotlin and TypeScript/React quality, security, style. |
| secops-engineer | 34 | Principal Security Engineer: threat modeling, auth, supply chain, Zero Trust, compliance. |
| devops-engineer | 34 | DevOps Engineer: Terraform, Kubernetes, CI/CD with GitHub Actions, Docker, secrets. |
| apex | 34 | Product Marketing Manager and CSO: GTM strategy, positioning, growth funnels, SEO content. |

The remaining 25 indexed listings range from 1 to 29 installs.

## Why This Matters for Hermes Agents

The core idea worth copying is proportional process: a typo fix should not carry the same gate weight as a payment feature, and the right-sized gates are written down per ticket rather than held in a model's memory. The `workflow-engine` classifies each change and records the gates it requires, so an agent stops at an unmet gate instead of drifting.

The role-persona split is also a useful pattern. Each agent is a role, and technology stacks are references the role loads on demand rather than separate micro-agents, which keeps the roster small while preserving depth. Language skills for Rust, Java, TypeScript and SQL are the deliberate exception: they auto-load from context with no persona and no command.

For a builder, the one mechanical enforcement is the Claude Code plugin's commit-gate hook, and the README is honest that it is a guardrail, not a security boundary. That is the right posture to copy: gates reduce forgetting, but they do not replace review.

## Usage

| You say | What happens |
|---|---|
| "Define a product vision and backlog for this" | Loads the product-owner skill to write user stories with behavioral acceptance criteria. |
| "Review this architecture decision" | Loads solution-architect and produces an ADR with pattern trade-offs. |
| "Do a security review of this auth change" | Loads secops-engineer as a safety-override gate; never skipped for being small. |
| "Review this pull request" | Loads reviewer for full-stack quality, security and requirements validation. |
| "Write the E2E tests for this flow" | Loads e2e-tester with Playwright or Detox patterns. |
| "What does the workflow require before I commit?" | Loads workflow-engine, which names the active ticket's gates and tells the agent to stop at unmet ones. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/olehsvyrydov/AI-development-team/main/claude/skills/management/product-owner/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/olehsvyrydov/AI-development-team/main/claude/skills/workflow-engine/SKILL.md | head -12
```

After a plugin install, run `claude plugin details ai-dev-team` to list the component inventory, and `/agents` inside Claude Code to list the team.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| legal-counsel | Pass | Pass | Warn |
| accountant | Pass | Pass | Fail |
| ui-designer | Pass | Pass | Warn |
| frontend-reviewer | Fail | Pass | Warn |
| backend-reviewer | Pass | Pass | Pass |
| product-owner | Pass | Pass | Warn |
| business-analyst | Pass | Pass | Warn |
| e2e-tester | Pass | Pass | Pass |
| frontend-tester | Pass | Pass | Pass |
| tester | Pass | Pass | Warn |
| backend-tester | Pass | Pass | Pass |
| technical-writer | Pass | Pass | Warn |
| solution-architect | Pass | Pass | Pass |
| reviewer | Pass | Pass | Warn |
| secops-engineer | Pass | Pass | Pass |
| devops-engineer | Pass | Pass | Warn |
| apex | Pass | Pass | Warn |
| scrum-master | Pass | Pass | Warn |
| mlops-engineer | Pass | Pass | Pass |
| ai-dev-team | Pass | Pass | Warn |

The sample covers 20 of 42 indexed listings. Across the sample, the Gen Agent Trust Hub carries 19 Pass and 1 Fail, Socket carries 20 Pass, and Snyk carries 7 Pass, 12 Warn and 1 Fail. The commit-gate hook blocks git commit, push and PR creation while a hard gate is unmet; review the hook and the skills before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,459 combined installs across 42 indexed listings; 20 GitHub stars; MIT license; last pushed 2026-11-19. Counts drift over time.
- The commit-gate hook is a guardrail, not a security boundary: `bash -c`, `eval`, aliases and other commit-creating commands bypass it, and a missing python3, crash or timeout lets the command through.
- The hook only blocks git commit, push and PR creation in Claude Code; review and verification gates, and everything in Cursor, Kiro and VS Code, remain instructions.
- The installer deploys skills, commands, templates and workflow but not hooks, so the commit gate is plugin-only.
- The README describes a 43-skill roster plus 50 slash commands, while the install index lists 42 listings; the two views differ slightly and the `ai-dev-team` contract skill is the always-on core.
- The accountant and legal-counsel agents default to UK jurisdiction, so non-UK builders should check the loaded reference before relying on them.

## Related

- [SuperClaude Skills - Claude Code Persona Suite Setup](/hermes/skills/catalog/tony363-superclaude-setup)
- [Laravel Claude Agents - Laravel Skills and Subagents Setup](/hermes/skills/catalog/laravel-claude-agents-setup)
- [Subagent Cortex Code - Snowflake Routing Skill Setup](/hermes/skills/catalog/subagent-cortex-code-setup)
- [writing-plans + subagent-driven-development Setup Guide](/hermes/skills/catalog/writing-plans-subagent-development-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as the Claude Code plugin first; the commit SHA is the version, so every push to the repo is an update with no manual bump.
- Pick a preset (`--preset=solo|small-team|parallel-team|regulated`) to right-size the workflow to the change class.
- Read `claude/workflow/README.md` to understand exactly what the gate blocks and how to clear a block.
- Start with `/agents` to list the team, then `/po` to begin with the Product Owner.
- For non-Claude editors, run `./install.sh --dry-run` first to preview what it will install before changing anything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
