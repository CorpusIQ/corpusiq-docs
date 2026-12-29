---
title: "WTF Skills - Workflow Trace Framework Setup"
description: "xiduzo/wtf: 1.2K combined installs across 31 listings; agent skills that run the product lifecycle on GitHub Issues, from Epic to stacked PRs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xiduzo-wtf-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "github issues", "product lifecycle", "tdd"]
---

# WTF Skills - Setup Guide

**Source:** [xiduzo/wtf](https://www.skills.sh/xiduzo/wtf) via skills.sh - 1.2K combined installs across 31 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-10-10, one skill per folder (`skills/wtf.<skill>/SKILL.md` plus a standalone ste-writing skill), 164 files.
**Category:** Agent-driven product lifecycle on GitHub Issues (Epic to Feature to Trace, TDD, QA, stacked PRs)
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

WTF (Workflow Trace Framework) is a set of skills for AI coding assistants that runs the full product development lifecycle, from user insight to verified production code. The skills cover research, vision, planning, design, implementation, verification, release and retrospective, and they keep all work in your repository and in GitHub Issues, so you do not maintain a second system.

The central discipline is that agents do the structural work and humans make every decision that matters. Each skill stops at a judgment call and asks rather than guessing, and the GitHub issue holds the design, the implementation notes and the verification verdict together as the single source of truth. Work flows Epic to Feature to Trace, each Feature shipping as one linear stack of Trace PRs.

## Installation

Install the skills from your project root:

```bash
npx skills add https://github.com/xiduzo/wtf
```

Open your AI assistant and run the setup skill:

```
/wtf.setup
```

To update, run `npx skills update`. You need an AI assistant that supports skills and the GitHub CLI (`gh`), authenticated with the `repo` scope.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wtf.write-epic | 57 | Draft a strategic initiative as a GitHub Epic issue. |
| wtf.write-feature | 55 | Break an Epic into user-facing capabilities written as user stories. |
| wtf.setup | 55 | Set up WTF in a repository: verify gh auth, install templates, hooks and config. |
| wtf.report-bug | 54 | File a structured bug issue linking the originating Trace and failing Gherkin scenarios. |
| wtf.create-pr | 54 | Open a PR for a completed trace branch with a hierarchy-aware description. |
| wtf.epic-to-features | 53 | Decompose an Epic into its full set of Features in one pass. |
| wtf.steer-design | 52 | Generate or refine the design guidelines document (docs/steering/DESIGN.md). |
| wtf.reflect | 52 | Capture session learnings and save them into the steering docs. |
| wtf.refine | 52 | Re-validate an Epic, Feature or Trace when new insights change scope or scenarios. |
| wtf.write-task | 51 | Legacy task-writing step; replaced by the Trace model (wtf.write-trace), no counterpart in the current tree. |
| wtf.steer-vision | 51 | Generate or refine the project vision document (docs/steering/VISION.md). |
| wtf.steer-qa | 51 | Generate or refine the QA standards document (docs/steering/QA.md). |
| wtf.verify-task | 50 | Legacy task-verification step; replaced by the Trace model (wtf.verify-trace), no counterpart in the current tree. |
| wtf.steer-tech | 50 | Generate or refine the technical guidelines document (docs/steering/TECH.md). |
| wtf.implement-task | 49 | Legacy task-implementation step; replaced by the Trace model (wtf.implement-trace), no counterpart in the current tree. |
| wtf.design-task | 49 | Legacy task-design step; replaced by the Trace model (wtf.design-trace), no counterpart in the current tree. |

The remaining 15 indexed listings range from 2 to 48 installs.

## Why This Matters for Hermes Agents

WTF encodes a full plan-to-ship workflow as skills an agent routes between, with the GitHub issue as the persistent record. That is the value for a Hermes agent: the design, the implementation notes and the verification verdict stay linked in one place, so a job can pause for a human decision and resume without losing context.

The human-in-the-loop stance is deliberate and worth respecting. Skills stop at judgment calls rather than guessing, which keeps an autonomous agent from committing decisions it should not own. That makes the suite safer for teams than a fully autonomous pipeline, at the cost of requiring a person to stay in the loop.

The Trace model is a lighter unit of work than a whole feature: a Trace claims a subset of one story's Gherkin scenarios and implements them through every layer in one pass. That granularity, plus stacked Trace PRs per Feature, is what lets `wtf.loop` execute an entire Epic autonomously while still surfacing targeted gates for contradictions and ambiguities.

## Usage

| You say | What happens |
|---|---|
| "Write an epic for this initiative" | Loads wtf.write-epic and drafts a GitHub Epic issue. |
| "Set up WTF in this repo" | Loads wtf.setup and installs templates, hooks and gh extensions. |
| "Break this epic into features" | Loads wtf.epic-to-features and drafts the full Feature set. |
| "Report a bug in trace #42" | Loads wtf.report-bug and files a bug issue with failing scenarios. |
| "Create a PR for this trace branch" | Loads wtf.create-pr and writes the hierarchy-aware description. |
| "Run the whole feature autonomously" | Loads wtf.loop and chains implement, verify, PR and re-aim across Traces. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xiduzo/wtf/main/skills/wtf.write-epic/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xiduzo/wtf/main/skills/wtf.setup/SKILL.md | head -8
```

After running `/wtf.setup`, confirm the GitHub issue and pull request templates were installed in your repository.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wtf.write-epic | not parsed | not parsed | not parsed |
| wtf.write-feature | not parsed | not parsed | not parsed |
| wtf.setup | not parsed | not parsed | not parsed |
| wtf.report-bug | not parsed | not parsed | not parsed |
| wtf.create-pr | not parsed | not parsed | not parsed |
| wtf.epic-to-features | not parsed | not parsed | not parsed |
| wtf.steer-design | not parsed | not parsed | not parsed |
| wtf.reflect | not parsed | not parsed | not parsed |
| wtf.refine | not parsed | not parsed | not parsed |
| wtf.write-task | not parsed | not parsed | not parsed |
| wtf.steer-vision | not parsed | not parsed | not parsed |
| wtf.steer-qa | not parsed | not parsed | not parsed |
| wtf.verify-task | not parsed | not parsed | not parsed |
| wtf.steer-tech | not parsed | not parsed | not parsed |
| wtf.implement-task | not parsed | not parsed | not parsed |
| wtf.design-task | not parsed | not parsed | not parsed |
| wtf.feature-to-tasks | not parsed | not parsed | not parsed |
| wtf.loop | not parsed | not parsed | not parsed |
| wtf.health | not parsed | not parsed | not parsed |
| wtf.design-feature | not parsed | not parsed | not parsed |

All 20 sampled listings returned `not parsed` from every scanner, so there is no Pass, Warn or Fail signal here; check the skills.sh security pages directly before relying on any of these skills.

## Limitations

- Snapshot data, verified 2026-12-28: 1,172 combined installs across 31 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-10-10. Counts drift over time.
- Only 20 of the 31 indexed listings were sampled, and every verdict reads `not parsed`, so no scanner signal exists yet.
- The install index outruns the tree: wtf.write-task, wtf.verify-task, wtf.implement-task and wtf.design-task carry install counts but have no matching directories in the current tree (the Trace model replaced the task model).
- No LICENSE file is present in the repository, so treat licensing as unspecified rather than a standard permissive license.
- WTF is built around GitHub Issues and the GitHub CLI (`gh`) with the `repo` scope; it is not a fit for projects that do not use GitHub.

## Related

- [Graphite Skills - Stacked Pull Requests for Agents](/hermes/skills/catalog/graphite-agent-skills-setup)
- [Software Design Skills - DDD, GoF and TDD Setup](/hermes/skills/catalog/yonatankarp-software-design-skills-setup)
- [Solid Skills - SOLID and TDD Coding Standards](/hermes/skills/catalog/solid-skills-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run wtf.setup once per repository when onboarding, or when a contributor joins the project.
- Prefer the Trace model over the legacy task skills; the write-task and verify-task listings have no current counterpart in the tree.
- Let wtf.loop run an Epic only after the Epic, Feature and Trace tree is fully written.
- Read the steering docs after wtf.reflect so hard-won lessons actually land in TECH, QA, DESIGN or VISION.
- Use the `guided` planning mode for a single Feature, and `flow` when you want the whole set drafted in parallel.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
