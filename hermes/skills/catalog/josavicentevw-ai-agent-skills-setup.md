---
title: "AI Agent Skills Collection - 13 Role Skills Setup"
description: "josavicentevw/ai-agent-skills: 0.4K combined installs across 13 listings; role-based agent skills for HR, design, testing, architecture and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/josavicentevw-ai-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "role-based", "engineering", "product management"]
---

# AI Agent Skills Collection - Setup Guide

**Source:** [josavicentevw/ai-agent-skills](https://www.skills.sh/josavicentevw/ai-agent-skills) via skills.sh - 0.4K combined installs across 13 indexed listings; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-02-05, thirteen skills under skills/ (human-resources through code-analysis) plus a README writer directory.
**Category:** Role-based agent skills / software engineering and team workflows
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 33 Pass, 6 Warn, 0 Fail.

josavicentevw/ai-agent-skills is a collection of role-based Agent Skills following Anthropic's best practices. It spans technical roles (code analysis, testing, architecture, refactoring, DevSecOps, UX/UI) and non-technical roles (product owner, engineering manager, HR, marketing, communications, documentation). Each skill is a SKILL.md plus examples; code-analysis also ships an analyze script.

The README badge says 14 skills, but the indexed listing is 13. The tree also carries skills/README writer/SKILL.md (a directory with a space in its name), which is not an indexed listing.

## Installation

The README has no npx skills line; its install is copy-based. For GitHub Copilot in VS Code:

```bash
mkdir -p .github/skills
cp -r skills/* .github/skills/
```

Then enable Agent Skills in VS Code (Settings > chat.useAgentSkills). For Claude, package one skill with `./package-skills.sh code-analysis`, or copy a directory straight into .claude/skills/. The skills.sh listing command is:

```bash
npx skills add josavicentevw/ai-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| human-resources | 293 | Recruiting, onboarding, engagement, policies, performance management and HR operations. |
| ux-ui-design | 36 | User research, wireframing, prototyping, visual and interaction design, accessibility, design systems and responsive design. |
| testing | 7 | Unit, integration and E2E testing strategies, TDD and coverage analysis. |
| architecture | 7 | Design, evaluate and document software architectures: system design, patterns, scalability and technology selection. |
| engineering-manager | 5 | Team leadership, 1-on-1s, performance reviews, hiring and career development. |
| refactoring | 4 | Systematic refactoring, code modernization and technical-debt reduction while preserving functionality. |
| quality-assurance | 4 | Test strategy, plans, quality gates, defect triage and release readiness across functional and non-functional testing. |
| product-owner | 4 | Backlogs, user stories, roadmaps, requirements gathering and stakeholder communication. |
| marketing | 4 | Content creation, campaigns, SEO, social media, analytics and growth strategy. |
| documentation | 4 | API docs, READMEs, architecture documentation, user guides and code comments. |
| devsecops | 4 | Security automation, vulnerability management, secure CI/CD, container security and compliance. |
| communications | 4 | Internal comms, press releases, messaging, crisis and stakeholder updates. |
| code-analysis | 4 | Code quality analysis, code smells, bug detection and improvement recommendations. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

The skills are modular, file-system-based resources that load on demand: metadata always, instructions on activation, and referenced files only when needed. That keeps context small, which matters for agents with limited prompt budgets.

For Hermes agents, a role skill is a ready procedure and prompt for a domain without rebuilding it from scratch, and skills compose: a feature slice can pull product-owner for stories, architecture for design, testing for coverage, and code-analysis for review.

## Usage

| You say | What happens |
|---|---|
| "Write a job description for a senior backend engineer." | human-resources drafts it, following the repo's example structure. |
| "Analyze the code in main.py." | code-analysis reviews quality, complexity and improvement recommendations. |
| "Create a test plan for this feature." | quality-assurance (or testing) produces strategy and test cases. |
| "Design a system for a food-delivery app." | architecture covers system design, patterns and trade-offs. |
| "Refactor this legacy module without changing behavior." | refactoring applies systematic techniques and modernizes the code. |
| "Write an incident communication for our users." | communications drafts the internal and external update. |
| "Set up a security pipeline for our CI." | devsecops covers SAST/DAST, secrets management and container scanning. |

## Verification

Probe a skill before installing. The SKILL.md under skills/ returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/josavicentevw/ai-agent-skills/main/skills/human-resources/SKILL.md | head -20
```

Each of the thirteen skills lives at skills/<name>/SKILL.md on the same branch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| human-resources | Pass | Pass | Pass |
| ux-ui-design | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| architecture | Pass | Pass | Pass |
| engineering-manager | Pass | Pass | Warn |
| refactoring | Pass | Pass | Pass |
| quality-assurance | Pass | Pass | Pass |
| product-owner | Pass | Pass | Warn |
| marketing | Pass | Pass | Warn |
| documentation | Pass | Pass | Pass |
| devsecops | Pass | Warn | Warn |
| communications | Pass | Pass | Warn |
| code-analysis | Pass | Pass | Pass |

The sample covers 13 of 13 indexed listings. devsecops carries Warn on both Socket and Snyk; engineering-manager, product-owner, marketing and communications each carry Warn on Snyk. There are no Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 380 combined installs across 13 indexed listings; 1 GitHub star; MIT license; last pushed 2026-02-05. Counts drift over time.
- The README badge says 14 skills but the indexed listing is 13; the tree also carries skills/README writer/SKILL.md (a directory with a space), which is not an indexed listing.
- The README install is copy-based for GitHub Copilot in VS Code and Claude; there is no npx skills line.
- The repo is small and low-activity (1 star, last pushed 2026-02-05); treat it as a reference collection rather than an actively maintained library.
- Skills can execute code and access files; the README itself warns to use only trusted sources.

## Related

- [PracticalSwan Agent Skills - 253 Skill Library](/hermes/skills/catalog/practicalswan-agent-skills-setup)
- [Pedro Nauck Skills - Curated Agent Skill Library](/hermes/skills/catalog/pedronauck-skills-setup)
- [Claude Software Skills - Coding Skills Collection Setup](/hermes/skills/catalog/claude-software-skills-setup)
- [Agent Skills Collection - 181 Engineering Skills Setup](/hermes/skills/catalog/emmraan-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the skills you need (cp -r skills/code-analysis ...) rather than skills/*.
- Use ./package-skills.sh <name> to package a single skill for Claude.
- Combine role skills: product-owner plus architecture plus testing for one feature slice.
- The code-analysis skill ships an analyze.py script for deterministic runs.
- The README writer directory has a space in its name; quote it when copying.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
