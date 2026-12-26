---
title: "Research-Plan-Implement Skills - Agent Workflow Setup"
description: "maibornwolff/acf-research-plan-implement-skills: 0.4K combined installs across 3 listings; research, plan and implement skills for codebase work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/maibornwolff-acf-research-plan-implement-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "research", "planning", "implementation", "workflow"]
---

# Research-Plan-Implement Skills - Setup Guide

**Source:** [maibornwolff/acf-research-plan-implement-skills](https://www.skills.sh/maibornwolff/acf-research-plan-implement-skills) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-10-29, one skill per `skills/<name>/SKILL.md` folder with references and scripts, 10 files.
**Category:** Codebase research, implementation planning and plan execution (structured RPI pipeline)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 2 Warn, 0 Fail.

MaibornWolff's acf-research-plan-implement-skills ships a three-step pipeline for structured codebase work: rpi-research investigates and writes a report, rpi-plan turns that into a phased, checkbox-tracked implementation plan, and rpi-implement executes the plan phase by phase with automated and manual verification. Each step's output feeds the next, and any stage can be run on its own.

The skills activate on trigger phrases like "deeply investigate", "create a plan" or "implement the plan", and default output locations can be overridden through AGENTS.md or CLAUDE.md.

## Installation

Install all three skills from the GitHub URL:

```bash
npx skills add https://github.com/MaibornWolff/acf-research-plan-implement-skills.git
```

Use `git@github.com:MaibornWolff/acf-research-plan-implement-skills.git` for SSH. Add `-g` to install globally, or `--skill rpi-research` to install a single skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rpi-research | 124 | Conduct deep codebase research and write a report saved to docs/agents/research/. |
| rpi-plan | 124 | Create phased, checkbox-tracked implementation plans through interactive iteration. |
| rpi-implement | 122 | Execute an approved plan phase by phase with automated and manual verification. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Large code changes go wrong when research, planning and implementation blur together in one long agent run. This suite splits them into a pipeline where each step produces an artifact that feeds the next: a research report, a phased plan, then execution with verification.

rpi-research documents the codebase as it is today without proposing changes, which keeps investigation honest. rpi-plan turns that into a checkbox-tracked plan the user iterates on before any code is written. rpi-implement then treats the plan as a progress tracker, running tests after each step and pausing for manual verification at milestones.

For a Hermes agent, the value is the discipline: trigger phrases route each request to the right stage, and the output locations (docs/agents/research and docs/agents/plans) are predictable and overridable.

## Usage

| You say | What happens |
|---|---|
| "Research how request handling works in this API" | Loads rpi-research and writes a report under docs/agents/research/. |
| "Deeply investigate the auth middleware" | Loads rpi-research and documents how it works today. |
| "Create a plan for rate limiting" | Loads rpi-plan, asks clarifying questions and writes a phased plan. |
| "Plan the refactor for this module" | Loads rpi-plan and produces a checkbox-tracked plan. |
| "Implement the plan" | Loads rpi-implement and works through phases with tests and checks. |
| "Start implementing from the approved plan" | Loads rpi-implement and marks tasks in progress as it goes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/maibornwolff/acf-research-plan-implement-skills/main/skills/rpi-plan/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/maibornwolff/acf-research-plan-implement-skills/main/skills/rpi-research/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rpi-research | Pass | Pass | Warn |
| rpi-plan | Pass | Pass | Warn |
| rpi-implement | Pass | Pass | Pass |

All 3 indexed listings were sampled, with 7 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells are rpi-research and rpi-plan (both Snyk).

## Limitations

- Snapshot data, verified 2026-12-26: 370 combined installs across 3 indexed listings; 11 GitHub stars; MIT; last pushed 2026-10-29. Counts drift over time.
- The suite is small: three skills that cover research, planning and execution, not code review, testing strategy or deployment.
- rpi-implement needs an approved plan file to be useful; it is not for ad-hoc coding tasks.
- The README installs from the GitHub URL, which the skills CLI needs to clone.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Sentimony Agentic Workflow - Spec to PR Setup](/hermes/skills/catalog/sentimony-agentic-workflow-setup)
- [Spec Kit Skills - Specify, Plan, Implement](/hermes/skills/catalog/speckit-agent-skills-setup)
- [Startup Validation Skills - Design, Pitch and Positioning](/hermes/skills/catalog/startup-validation-skills-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the pipeline end-to-end for large features, or start at any stage for small ones.
- Reference the research report when planning so rpi-plan builds on it instead of re-investigating.
- Point rpi-implement at the plan file; it uses the plan as a progress tracker.
- Override output locations via AGENTS.md or CLAUDE.md.
- Skip research for simple codebases where planning can start directly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
