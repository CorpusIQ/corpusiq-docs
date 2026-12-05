---
title: "AI Toolkit - Full-Stack Engineering Skill Suite Setup"
description: "c0x12c/ai-toolkit: 3,265 combined installs across 35 indexed listings of full-stack engineering, QA, security, and Terraform agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/c0x12c-ai-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "engineering", "qa", "terraform"]
---

# AI Toolkit - Setup Guide

**Source:** [c0x12c/ai-toolkit](https://www.skills.sh/c0x12c/ai-toolkit) via skills.sh - 3,265 combined installs across 35 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [c0x12c/ai-toolkit](https://github.com/c0x12c/ai-toolkit), 113 stars, no license file, branch master, last pushed 2026-11-13, not archived. 61 SKILL.md files across `.codex/skills/<name>/` (26) and `toolkit/skills/<name>/` (35) in a 492-file tree, with no `.claude/skills` copies.

**Category:** Engineering Skills - full-stack engineering, QA, security, and Terraform agent skills for AI coding agents.

**Quality Tier:** 🟠 Orange - 20 sampled skills carry a Gen Agent Trust Hub Fail on service-debugging plus 4 Warn cells, and the repo has no license file.

c0x12c/ai-toolkit, branded Spartan AI Toolkit in its README, is a full-stack engineering skill suite for AI coding agents. It packages 61 SKILL.md files across two trees - `.codex/skills/<name>/` (26 skills) and `toolkit/skills/<name>/` (35 skills) - alongside slash commands, coding rules, stack profiles, and review agents, all orchestrated by `/spartan` command workflows.

The highest-installed skills are browser-qa and backend-api-design (135 installs each), then design-intelligence (131) and kotlin-best-practices (130). Coverage spans backend API design, Kotlin and Python standards, database work, QA, CI/CD, security, Terraform, and research/product workflows. The repo has 113 stars, branch master, last pushed 2026-11-13, and no license file.

## Installation

```bash
# Install (interactive menu, 30 seconds) - recommended
npx @c0x12c/ai-toolkit@latest --local

# Pick specific packs
npx @c0x12c/ai-toolkit@latest --local --packs=backend-micronaut,frontend-react

# Install everything
npx @c0x12c/ai-toolkit@latest --local --all

# Or via the setup script
git clone https://github.com/c0x12c/ai-toolkit.git
cd ai-toolkit/toolkit
chmod +x scripts/setup.sh && ./scripts/setup.sh --local
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| browser-qa | 135 | Run real browser QA with Playwright: test frontend features, verify UI before PR, smoke test after deploy, or investigate visual bugs. |
| backend-api-design | 135 | Design RPC-style APIs with a layered Controller to Manager to Repository architecture for new endpoints, contracts, and reviews. |
| design-intelligence | 131 | Bootstrap a design system by turning project context into design tokens, Tailwind config, and CSS variables. |
| kotlin-best-practices | 130 | Kotlin coding standards: null safety, Either error handling, coroutines, and Exposed ORM patterns. |
| testing-strategies | 128 | Testing patterns for Micronaut/Kotlin backends: repository tests, integration tests, and test data builders. |
| database-patterns | 124 | Database design patterns: schema design, migrations, soft deletes, and Exposed ORM. |
| ci-cd-patterns | 123 | CI/CD pipeline patterns for GitHub Actions, PR automation, and deployment workflows. |
| security-checklist | 123 | Security best practices for Micronaut/Kotlin backends: auth, authorization, input validation, and OWASP prevention. |
| deep-research | 122 | Run deep research: web searches, data collection, source checking, and a structured report. |
| database-table-creator | 122 | Create a database table with full Kotlin synchronization from SQL migration to Table to Entity to Repository to Tests. |
| ui-ux-pro-max | 121 | UI/UX design intelligence with searchable style, palette, typography, and chart databases. |
| terraform-security-audit | 120 | Security audit for Terraform codebases: IAM, networking, encryption, secrets, access control, and compliance. |
| ops-investigate-alert | 119 | Investigate a monitoring alert end-to-end via metrics, logs, traces, and recent code changes to find root cause. |
| brainstorm | 119 | Run a structured brainstorm session for startup ideas with quick gut-checks. |

The remaining 21 indexed listings range from 69 to 78 installs.

## Why This Matters for Hermes Agents

For a Hermes agent this is a broad full-stack engineering layer, not a single-purpose skill. The 61 SKILL.md files span backend API design, Kotlin and Python standards, database work, QA, CI/CD, security, Terraform, research, and startup/product workflows, so one install covers many of the checks an agent should run before shipping code. The highest-installed skills are browser-qa and backend-api-design, which points to frontend verification and API contract design as the publisher's strongest ground. Each skill is plain Markdown the agent can read directly, and the `/spartan` command workflows call the right skill at the right step, so the agent gets domain knowledge without having to remember to load it. The security and testing skills are the most operationally useful for an agent that must not ship sloppy code: security-checklist and terraform-security-audit give the review step concrete checklists, and testing-strategies keeps the build honest. The caveat is provenance: the repo has no license file and one sampled skill carries a Gen Agent Trust Hub Fail, so vet it before trusting it in production.

## Usage

| You say | What happens |
|---|---|
| "Run QA on this frontend before the PR" | browser-qa drives Playwright to test the feature and report visual bugs. |
| "Design a new API" | backend-api-design gives RPC-style layered architecture guidance for endpoints and contracts. |
| "Add a database table" | database-table-creator walks the SQL migration to Table to Entity to Repository to Tests chain. |
| "Write Kotlin that matches our standards" | kotlin-best-practices enforces null safety, Either handling, coroutines, and Exposed ORM patterns. |
| "Audit this Terraform before deploy" | terraform-security-audit checks IAM, networking, encryption, secrets, access control, and compliance. |
| "Investigate this production alert" | ops-investigate-alert pulls metrics, logs, traces, and recent changes to find root cause. |
| "Do a deep dive on a topic" | deep-research gathers sources, checks them, and writes a structured report. |

## Verification

```bash
# Confirm a skill landed (Codex install path)
ls .codex/skills/browser-qa/SKILL.md

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/c0x12c/ai-toolkit/master/.codex/skills/browser-qa/SKILL.md | head -n 5

# Confirm the README the install guidance comes from
curl -s https://raw.githubusercontent.com/c0x12c/ai-toolkit/master/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| browser-qa | Pass | Pass | Pass |
| backend-api-design | Pass | Pass | Pass |
| design-intelligence | Pass | Pass | Pass |
| kotlin-best-practices | Pass | Pass | Pass |
| testing-strategies | Pass | Pass | Pass |
| database-patterns | Pass | Pass | Pass |
| ci-cd-patterns | Pass | Pass | Pass |
| security-checklist | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |
| database-table-creator | Pass | Pass | Pass |
| ui-ux-pro-max | Pass | Pass | Pass |
| terraform-security-audit | Pass | Pass | Pass |
| ops-investigate-alert | Pass | Pass | Warn |
| brainstorm | Pass | Pass | Warn |
| python-testing-strategies | Pass | Pass | Pass |
| python-best-practices | Pass | Pass | Pass |
| js-security-audit | Pass | Pass | Pass |
| service-debugging | Fail | Pass | Pass |
| api-endpoint-creator | Pass | Pass | Pass |
| web-to-prd | Pass | Pass | Warn |

Of the 60 sampled cells, 55 are Pass, 4 are Warn, and 1 is Fail; service-debugging carries the Fail on Gen Agent Trust Hub, and the repo has no license file.

## Limitations

- Snapshot data, verified 2026-12-05: 3,265 combined installs across 35 indexed listings; 113 GitHub stars; no license file; last pushed 2026-11-13. Counts drift over time.
- The repo tree contains no LICENSE file (the README's license section says MIT but no file is present), so reuse terms are unconfirmed.
- Only 20 of 35 indexed listings were security-sampled by skills.sh; the other 15 have no verdicts.
- service-debugging carries a Gen Agent Trust Hub Fail, so review it before production use.
- Most skills target Kotlin/Micronaut backends and React/Next.js frontends; other stacks get thinner coverage.

## Related

- [Upstash Skills - Serverless Backend Setup](/hermes/skills/catalog/upstash-skills-setup) - serverless backend skills.
- [Convex Skills - Backend and Agent Skills Setup](/hermes/skills/catalog/convex-skills-setup) - backend and agent skills.
- [Momentic Skills - AI QA Testing Suite Setup Guide](/hermes/skills/catalog/momentic-skills-setup) - AI QA testing skills.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install per-project with `npx @c0x12c/ai-toolkit@latest --local` so the setup is version-controlled; use `--global` to share across projects.
- Pass `--agent=codex` for a full install into `.codex/`; Cursor, Windsurf, and Copilot get rules only.
- Vet service-debugging before use: it carries a Gen Agent Trust Hub Fail.
- The repo has no license file, so confirm reuse terms with the owner before redistributing.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
