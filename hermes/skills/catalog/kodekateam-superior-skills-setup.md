---
title: "Superior Skills - Coding Agent Rule Set Setup"
description: "kodekateam/superior-skills: 2.3K combined installs across 20 listings; an opinionated rule set for interfaces, content, and production-ready code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kodekateam-superior-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "coding standards", "engineering"]
---

# Superior Skills - Setup Guide

**Source:** [kodekateam/superior-skills](https://www.skills.sh/kodekateam/superior-skills) via skills.sh - 2.3K combined installs across 20 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 113 stars, MIT license, `main` branch, last pushed 2026-12-11, 20 skills at `skills/<name>/SKILL.md` with per-skill references and a tutorial tree (161 files).
**Category:** Coding standards / engineering rules
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

Superior Skills is an opinionated instruction package from KodekaTeam for making software changes that are contextual, evidence-based, and free of a generic template feel. Rather than a list of stylistic prohibitions, it routes work by type: UI creation (superior-ui) is separate from UI auditing (superior-ui-audit), so an implementation request does not turn into a read-only audit.

The 20 skills span UX, UI, accessibility, logic, documentation, debugging, database, performance, code review, reliability, testing, delivery, and security. Shared baseline rules live in AGENTS.md, while specialist detail is loaded through per-skill `references/` files, and agents record verified implementation work into an indexed `docs/implementation-timeline/` by default.

## Installation

Install from skills.sh with the interactive installer:

```bash
npx skills add KodekaTeam/superior-skills
```

Hermes agents can find individual skills through the skills-sh source:

```bash
hermes skills search superior --source skills-sh
```

The repo also ships packaged plugins for other hosts. Claude Code runs `/plugin marketplace add KodekaTeam/superior-skills` then `/plugin install superior-skills@superior-skills`; Codex runs `codex plugin marketplace add KodekaTeam/superior-skills` then `codex plugin add superior-skills@superior-skills`; Gemini CLI runs `gemini extensions install https://github.com/KodekaTeam/superior-skills`. Standalone agents can copy the folders inside `skills/` into their project or user skills directory. Start a new session after install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| superior-ux | 129 | Design or review product experiences through user goals, journeys, task flows, and feedback. |
| superior-ui | 129 | Build or refine product interfaces from project evidence, real content, and functional states. |
| superior-accessibility | 129 | Review or implement accessibility: semantics, keyboard, focus, contrast, status, and assistive tech. |
| superior-logic | 128 | Implement or review behavior, APIs, state transitions, and business rules with explicit contracts. |
| superior-docs | 128 | Create or record durable repo documentation and curated implementation memory. |
| superior-debugging | 128 | Diagnose and repair failures by tracing evidence to a root cause. |
| superior-database | 128 | Design or repair schemas, queries, row-level security, indexes, transactions, and migrations. |
| superior-ui-audit | 127 | Read-only interface audit with implementation-ready recommendations. |
| superior-responsive | 127 | Design or repair responsive layouts across narrow, wide, zoomed, and touch viewports. |
| superior-api-security | 127 | Implement, harden, or review defensive security controls for REST APIs. |
| superior-performance | 126 | Investigate or optimize performance with measurements, profiles, budgets, and load tests. |
| superior-code-review | 126 | Review a change, diff, branch, or PR for defects, regressions, security risks, and compatibility breaks. |
| superior-reliability | 125 | Improve operational reliability: service objectives, failure isolation, recovery, observability. |
| superior-testing | 124 | Design or review automated tests for behavior, regressions, contracts, and flaky failures. |
| superior-lean | 123 | Simplify code by reusing capabilities and removing unjustified abstraction and duplication. |
| superior-delivery | 121 | Design or repair CI/CD pipelines, releases, rollouts, verification, and rollback. |

The remaining 4 indexed listings range from 50 to 120 installs.

## Why This Matters for Hermes Agents

The package's central principle is decisions from evidence, not preference. Superior favors local project evidence over generic defaults, hierarchy and task flow before decoration, honest data and claims, controls and states that actually work, and verification proportionate to the risk of the change. That is a useful counterweight to the generic-template feel agents otherwise produce.

Routing by work type is the practical payoff. Implementation requests go to superior-ui, read-only assessments to superior-ui-audit, logic to superior-logic, and data to superior-database, so an agent does not silently audit when you asked it to build, or build when you asked it to audit.

The documentation continuity model is worth copying: agents record verified material work into an indexed timeline by default, and the package keeps specialist detail behind progressive disclosure so the context window stays lean until a skill is actually needed.

## Usage

| You say | What happens |
|---|---|
| "$superior-ux redesign our checkout flow" | Designs the flow from user goals, journeys, and task flows, not decoration. |
| "$superior-code-review this PR" | Returns a read-only review of defects, regressions, security risks, and compatibility breaks. |
| "$superior-ui-audit the dashboard" | Audits the interface and prepares implementation-ready recommendations without editing. |
| "$superior-api-security our billing endpoints" | Hardens auth, validation, rate limiting, and safe errors for the endpoints. |
| "$superior-docs record what we just changed" | Writes a focused implementation-timeline entry for the verified change. |
| "$superior-debugging the flaky signup" | Traces the symptom to a root cause before proposing a fix. |
| "$superior-delivery our release pipeline" | Reviews or repairs CI/CD, rollout, verification, and rollback. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/KodekaTeam/superior-skills/main/skills/superior-ux/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/KodekaTeam/superior-skills/main/skills/superior-docs/SKILL.md | head -10
```

After installing, start a new session and confirm the skills are discovered (for example `$superior-ux`). The repo ships `scripts/validate-plugin.ps1` and a per-skill reference tree you can review before trusting a skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| superior-ux | Pass | Pass | Pass |
| superior-ui | Pass | Pass | Warn |
| superior-accessibility | Pass | Pass | Pass |
| superior-logic | Pass | Pass | Pass |
| superior-docs | Pass | Pass | Warn |
| superior-debugging | Pass | Pass | Warn |
| superior-database | Pass | Pass | Pass |
| superior-ui-audit | Pass | Pass | Pass |
| superior-responsive | Pass | Pass | Pass |
| superior-api-security | Pass | Pass | Fail |
| superior-performance | Pass | Pass | Warn |
| superior-code-review | Pass | Pass | Pass |
| superior-reliability | Pass | Pass | Pass |
| superior-testing | Pass | Pass | Pass |
| superior-lean | Pass | Pass | Pass |
| superior-delivery | Pass | Pass | Pass |
| superior-comments | Pass | Pass | Pass |
| superior-copy | Pass | Pass | Pass |
| superior-architecture | Pass | Pass | Pass |
| superior-copywriting | Pass | Pass | Warn |

The sample covers all 20 indexed listings. One fail (superior-api-security on Snyk) and five Snyk warns; the Gen Agent Trust Hub and Socket pass on all 20 sampled skills.

## Limitations

- Snapshot data, verified 2026-12-20: 2,340 combined installs across 20 indexed listings; 113 GitHub stars; MIT license; last pushed 2026-12-11. Counts drift over time.
- superior-copy (76 installs) is a stale listing: the copywriting skill is now superior-copywriting and the old folder no longer appears in the tree.
- Superior is a skills-only plugin; it installs no MCP server, lifecycle hook, or credential.
- Standalone copies do not update automatically; plugin hosts keep their own cached copy and need a marketplace refresh.
- superior-docs records an implementation timeline in the target project by default (opt-out), which adds files to the repo.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [WooCommerce Agent Skills - Store Development](/hermes/skills/catalog/woocommerce-agent-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Claude Code Harness - Plan Work Review Setup](/hermes/skills/catalog/chachamaru127-claude-code-harness-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke skills explicitly with $superior-ux or $superior-code-review, or let the agent route by task context.
- Keep UI creation (superior-ui) and UI auditing (superior-ui-audit) separate so implementation requests do not become read-only audits.
- If you still reference superior-copy, update to superior-copywriting.
- When installing standalone, merge the AGENTS.md or CLAUDE.md sections instead of replacing project rules.
- Start a new session after install so the new skills load.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
