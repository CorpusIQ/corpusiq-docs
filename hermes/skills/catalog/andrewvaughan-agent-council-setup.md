---
title: "Agent Council - Multi-Agent Development Workflow Setup"
description: "andrewvaughan/agent-council: 1.1K combined installs across 9 listings; multi-perspective AI development workflows with councils of specialized agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/andrewvaughan-agent-council-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "multi-agent", "software development"]
---

# Agent Council - Setup Guide

**Source:** [andrewvaughan/agent-council](https://www.skills.sh/andrewvaughan/agent-council) via skills.sh - 1.1K combined installs across 9 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 24 stars, MIT license, `main` branch, last pushed 2026-02-26, skills under `skills/` with mirrored `canonical/` sources and `.claude/skills/` symlinks, 127 files.
**Category:** Multi-perspective software development (planning, building, code review, security audit, go-to-market review, pull request submission)
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 20 Pass, 7 Warn, 0 Fail.

Agent Council replaces single-agent guesswork with structured, multi-perspective AI workflows. It organizes 13 specialized agent personas into 6 councils (product, feature, architecture, review, deployment and go-to-market), each bringing a distinct perspective to every significant decision. Nine executable skills cover the full lifecycle from planning to shipping.

The skills are plain markdown with no runtime dependencies, so any agent that reads files can follow them. Each skill owns a single phase and hands off to the next: plan-feature never writes code, review-code never pushes, submit-pr never edits source. Council votes and rationale are recorded as decision documents, keeping the human in control while the AI proposes.

## Installation

```bash
npx skills add andrewvaughan/agent-council
```

The skills invoke specialized subagents from the wshobson/agents plugin marketplace, so add that marketplace once and install its plugins before use. In Claude Code the one-time step is the `/plugin marketplace add wshobson/agents` slash command, then install each plugin from the Discover tab. Skills degrade to manual checklists when the plugins are unavailable, and the automated integrations improve quality significantly. Point your agent at `AGENTS.md` in the installed package for the full instructions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| plan-feature | 127 | Plan a new feature from concept to an approved implementation plan through the Product and Feature councils. |
| review-code | 122 | Run a multi-perspective code review with the Review Council plus automated security scanning before a pull request. |
| security-audit | 119 | Audit the full codebase or specific directories with SAST scanning, STRIDE threat modeling and attack tree analysis. |
| build-feature | 118 | Implement a full-stack feature across database, backend API, frontend components and tests from an approved plan. |
| setup-design-system | 117 | Initialize a design system or create accessible UI components with Tailwind/shadcn integration and documentation. |
| build-api | 117 | Build backend API endpoints, services and database changes, activating the Architecture Council for significant decisions. |
| hotfix | 113 | Fast-track an urgent fix through a streamlined pipeline for production bugs, security patches or critical regressions. |
| gtm-review | 113 | Run a go-to-market and launch readiness review combining content, code, performance, accessibility and infrastructure checks. |
| submit-pr | 108 | Create a pull request from commits with a generated description, pre-submission checks and optional Deployment Council. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

A single agent that plans, builds and reviews its own work compounds its blind spots, and the failure modes are predictable: missed edge cases, untested error paths and code merged without a second perspective. The council pattern routes each decision through several specialized roles, so a security engineer catches what a frontend specialist would not and a QA lead flags the untested branch the author considered obvious.

The structured checkpoints matter as much as the perspectives. Each skill enforces explicit approval gates, such as approving a schema before a migration runs or an API contract before the frontend builds against it. That keeps the human in control without micromanaging every line, which is the right default for agents that are otherwise happy to run ahead.

For builders, the audit trail is the durable payoff: council votes and rationale survive in decision documents, so a decision revisited months later still has its trade-offs and rejected alternatives attached. The skills also stay technology-agnostic and adapt to a project's declared tech stack, so the same nine workflows serve many stacks.

## Usage

| You say | What happens |
|---|---|
| "Plan this feature" | plan-feature runs the Product Council for scope, then the Feature Council for a technical plan with decision records. |
| "Review my changes before I open a PR" | review-code runs SAST scanning and a four-member Review Council across security, quality, testing and docs. |
| "Audit the API for security issues" | security-audit combines SAST, STRIDE threat modeling and attack tree analysis on the target directories. |
| "Build this approved feature end to end" | build-feature implements database, API, frontend and tests with checkpoints at each layer. |
| "This is a production bug, fix it now" | hotfix skips the planning councils, applies the fix and opens a focused PR with CI monitoring. |
| "Is this release ready to launch?" | gtm-review audits content, code, performance, accessibility and infrastructure before a GTM vote. |
| "Open the pull request" | submit-pr generates the description from commits, runs pre-submission checks and monitors CI. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/andrewvaughan/agent-council/main/skills/plan-feature/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/andrewvaughan/agent-council/main/skills/review-code/SKILL.md | head -8
```

After installing, point the agent at `AGENTS.md` and confirm the skills directory lists the nine workflows.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| plan-feature | Pass | Pass | Warn |
| review-code | Pass | Pass | Pass |
| security-audit | Pass | Pass | Pass |
| build-feature | Warn | Pass | Warn |
| setup-design-system | Pass | Pass | Pass |
| build-api | Pass | Pass | Warn |
| hotfix | Pass | Pass | Warn |
| gtm-review | Pass | Pass | Warn |
| submit-pr | Pass | Pass | Warn |

The sample covers all 9 indexed listings, with 20 Pass, 7 Warn and 0 Fail across the three scanners. Most Warn cells land on Snyk, and build-feature also carries a Warn on Gen Agent Trust Hub; no skill failed a scanner. Because every listing is sampled, the table above covers the whole index.

## Limitations

- Snapshot data, verified 2026-12-30: 1,054 combined installs across 9 indexed listings; 24 GitHub stars; MIT; last pushed 2026-02-26. Counts drift over time.
- Full integrations target Claude Code; Cursor and Codex are partial, and other agents follow the workflows manually.
- The skills call subagents from the wshobson/agents plugin marketplace, which must be installed separately for the automated integrations.
- Generated files under `skills/` are built from `canonical/` sources and overwritten by `scripts/build.sh`; edit the canonical sources, not the generated files.
- Model selection pins Claude models (claude-opus-4-6, claude-sonnet-4-6, claude-haiku-4-5) for different tiers of work.

## Related

- [LLM Council - Multi-Agent Decision Review Setup](/hermes/skills/catalog/tenfoldmarc-llm-council-skill-setup)
- [Agentic Council - Multi-Agent Deliberation Setup](/hermes/skills/catalog/dtsong-agentic-council-setup)
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add a Tech Stack section to the project AGENTS.md so the implementation skills know which frameworks to target.
- Install the plugin marketplace once, then reuse the plugins across every council skill rather than reinstalling per project.
- Run review-code and security-audit before every pull request, not only on the release branch.
- Use hotfix for urgent production fixes only; it intentionally skips the planning councils.
- Keep decision records from plan-feature in version control so the reasoning behind each feature survives.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
