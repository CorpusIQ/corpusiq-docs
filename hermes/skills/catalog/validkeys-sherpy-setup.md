---
title: "Sherpy - Project Planning CLI and Skills Setup"
description: "validkeys/sherpy: 1.3K combined installs across 18 listings; a Go CLI and skills that plan software from requirements interviews to QA-ready delivery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/validkeys-sherpy-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "project planning", "requirements", "CLI"]
---

# Sherpy - Setup Guide

**Source:** [validkeys/sherpy](https://www.skills.sh/validkeys/sherpy) via skills.sh - 1.3K combined installs across 18 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-06-17, skills under `skills/<skill>/SKILL.md`, 224 files.
**Category:** Software project planning (requirements interviews to QA-ready delivery plans)
**Quality Tier:** 🟡 Yellow. 18 of 18 sampled skills, 3 scanners each: 51 Pass, 3 Warn, 0 Fail.

Sherpy (validkeys/sherpy) is a Go CLI plus a set of agent skills for structured software project planning. The CLI validates Sherpy YAML documents against schemas, converts them to Markdown, and syncs plans to Jira Cloud, while the skills run the planning workflow from requirements interviews through implementation plans to a QA-ready delivery plan.

The 18 indexed listings cover the full pipeline: requirements interviews, gap analysis, style anchors, wireframe planning, implementation planning and review, definition of done, architecture decisions, delivery timeline, QA test plan, summaries, and three orchestrators (sherpy-flow, sherpy-cli-planner, sherpy-cli). Each step produces a validated YAML artifact, so every stage has a machine-checkable output.

## Installation

The README installs the CLI with an install script, from source, or via Go. It carries no `npx skills add` line; the skills.sh listing installs the skills with `npx skills add validkeys/sherpy`.

```bash
curl -fsSL https://raw.githubusercontent.com/validkeys/sherpy/main/install.sh | bash
```

Or from source, or via Go:

```bash
git clone https://github.com/validkeys/sherpy.git && cd sherpy
make build && sudo make install
# or
go install github.com/validkeys/sherpy@latest
```

The install script offers to install the sherpy-cli-planner skill for Claude Code when it detects it. Requirements: Go 1.26 or later, Git, and Make (Node and npm are optional for skill installation).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| business-requirements-interview | 111 | Run a context-aware interview that analyzes the project idea, finds gaps and generates business-requirements.yaml. |
| technical-requirements-interview | 104 | Interview to derive technical requirements, producing technical-requirements.yaml from business requirements. |
| implementation-plan-review | 94 | Review implementation plans for task sizing, style anchors, TDD and drift prevention. |
| qa-test-plan | 92 | Generate a QA test plan keyed to functional requirements and personas. |
| implementation-planner | 90 | Generate milestones and tasks for AI, human or hybrid audiences. |
| implementation-plan-best-practices | 83 | Teach best practices for implementation plans that prevent drift. |
| definition-of-done | 83 | Add acceptance criteria and exit checklists to milestones.yaml. |
| executive-summary | 82 | Summarize planning artifacts for non-technical stakeholders. |
| create-continuation-prompt | 75 | Create a continuation prompt for context clearing and resume. |
| architecture-decision-record | 75 | Formalize architectural decisions as ADR markdown files. |
| gap-analysis-worksheet | 74 | Analyze requirements for gaps and produce a worksheet. |
| delivery-timeline | 74 | Generate a delivery timeline and workback dates from milestones. |
| sherpy-flow | 73 | Orchestrate the full planning workflow from requirements to a QA-ready plan. |
| style-anchors-collection | 67 | Collect exemplar code patterns as style anchors. |
| developer-summary | 66 | Summarize planning artifacts for developers. |
| sherpy-cli-planner | 42 | Orchestrate the workflow through the sherpy CLI, loading step prompts on demand. |

The remaining 2 indexed listings range from 20 to 38 installs.

## Why This Matters for Hermes Agents

Sherpy is a complete requirements-to-delivery pipeline where every stage emits a validated artifact, so an agent can hand off between steps without losing state. That is a model for builders who want multi-step planning that survives context resets.

The CLI approach is the key architectural idea: instead of loading all 17 planning skills into context, sherpy-cli-planner loads one step at a time through `sherpy prompt`, which the README estimates cuts context usage by 72 to 86 percent. That pattern transfers directly to any large skill suite.

The three audience modes (AI, human, hybrid) show how to make the same plan useful at different detail levels, which is a practical answer to the question of whether to write agent tasks or human tasks.

For teams on Jira, the sherpy-to-jira command syncs plans into epics, stories and sub-tasks idempotently, closing the loop from planning to issue tracking.

## Usage

| You say | What happens |
|---|---|
| "Plan this project from requirements to delivery" | Loads sherpy-flow or sherpy-cli-planner and steps through the pipeline. |
| "Interview me about my business requirements" | Loads business-requirements-interview and generates business-requirements.yaml. |
| "Generate milestones and tasks for my AI agent to build" | Loads implementation-planner with the AI audience for step-level tasks. |
| "Review this implementation plan for drift risks" | Loads implementation-plan-review and validates sizing and anchors. |
| "Add acceptance criteria to these milestones" | Loads definition-of-done and updates milestones.yaml in place. |
| "Produce a delivery timeline with workback dates" | Loads delivery-timeline and emits timeline.yaml. |
| "Sync the plan to Jira" | Runs sherpy-to-jira init, setup and sync to create epics and stories. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/validkeys/sherpy/main/skills/business-requirements-interview/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/validkeys/sherpy/main/skills/sherpy-cli/SKILL.md | head -12
```

After installing the CLI, run `sherpy types` to list the supported document types, then `sherpy prompt --list` to confirm the embedded skill prompts are available.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| business-requirements-interview | Pass | Warn | Pass |
| technical-requirements-interview | Pass | Pass | Pass |
| implementation-plan-review | Pass | Pass | Pass |
| qa-test-plan | Pass | Pass | Pass |
| implementation-planner | Pass | Pass | Pass |
| implementation-plan-best-practices | Pass | Pass | Pass |
| definition-of-done | Pass | Pass | Pass |
| executive-summary | Pass | Pass | Pass |
| create-continuation-prompt | Pass | Pass | Pass |
| architecture-decision-record | Pass | Pass | Pass |
| gap-analysis-worksheet | Pass | Pass | Pass |
| delivery-timeline | Pass | Pass | Pass |
| sherpy-flow | Pass | Pass | Pass |
| style-anchors-collection | Pass | Pass | Warn |
| developer-summary | Pass | Pass | Pass |
| sherpy-cli-planner | Pass | Pass | Warn |
| sherpy-cli | Pass | Pass | Pass |
| ux-wireframe-planning | Pass | Pass | Pass |

The sample covers all 18 indexed listings. Every skill passes Gen Agent Trust Hub and Snyk; the only flags are Socket-only, with 3 Warn and no Fail. The CLI itself enforces path-traversal protection, a 10MB file limit, and 0600 output permissions, but re-check the skills.sh pages before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,343 combined installs across 18 indexed listings; 1 GitHub star; MIT; last pushed 2026-06-17. Counts drift over time.
- The skills are instructions over the sherpy CLI, so most of them do nothing useful without the CLI installed.
- A single GitHub star means this is early, low-adoption code; treat it as community code pending your own review.
- The sherpy-to-jira sync needs a Jira Cloud account, API token and email, and is a separate opt-in path.
- The install index and the tree can drift: two listings (sherpy-cli at 38 and ux-wireframe-planning at 20) sit below the table cutoff while the README documents them as first-class skills.

## Related

- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [GodMode - Engineering Discipline for Coding Agents Setup](/hermes/skills/catalog/noobygains-godmode-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the sherpy-cli-planner path over installing all 17 skills when you want to minimize context usage.
- Validate every artifact with `sherpy validate -t <type> -f <file>` before handing it to the next step.
- Pick the audience mode (AI, human, hybrid) at step five; regenerate with a different audience to change task detail.
- Use `sherpy prompt -t <skill>` to load one step's instructions on demand instead of keeping them all resident.
- Check `sherpy to-markdown` output for a human-readable copy of any YAML plan before sharing it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
