---
title: "Agent Skills Workflow - Scoped Change Delivery Setup"
description: "b-mendoza/agent-skills: 4,757 installs across 45 listings; 28 workflow skills that carry one ticket from fetch and plan through scoped commits and PR prep."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/b-mendoza-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "code review", "pull request", "jira"]
---

# Agent Skills Workflow - Setup Guide

**Source:** [b-mendoza/agent-skills](https://www.skills.sh/b-mendoza/agent-skills) via skills.sh - 4.8K combined installs across 45 indexed listings; first seen 2026-12-05 (evening sweep).

**GitHub:** [b-mendoza/agent-skills](https://github.com/b-mendoza/agent-skills), 3 stars, None license, branch main, last pushed 2026-12-06, not archived. 59 SKILL.md files in a 885-file tree. Under skills/<name>/, 28 first-party skills plus subagents and references, mirrored into .claude/skills and .agents/skills for discovery.

**Category:** Engineering Workflow Skills - work-item intake, plan validation, scoped commits, PR creation and review response.

**Quality Tier:** 🟠 Orange - two sampled skills carry Snyk Fail cells (pr-creator and diagnosing-root-causes) beside 16 Warn cells.

A workflow repository rather than a skill dump: 28 first-party skills arranged around one work-item pipeline, with pinned copies mirrored into `.claude/skills/` and `.agents/skills/` so both Claude Code and OpenCode discover them without extra wiring. The pipeline is explicit - `fetching-work-item` snapshots a Jira ticket or GitHub issue into `docs/<KEY>.md`, `planning-work-item-tasks` turns it into a task plan, `clarifying-assumptions` interrogates the plan, `planning-task-execution` writes the brief and test spec, and `executing-work-item-task` carries one task through implementation and review.

The utility skills are where the install count concentrates. `validate-implementation-plan` alone carries 1,785 installs, and the rest of the top of the index is delivery hygiene: `recency-guard`, `pr-creator`, `review-pull-request`, `committing-scoped-changes`, `responding-to-pr-review-comments`, `diagnosing-root-causes`, `improving-test-suites`. Every phase is platform-agnostic: the skills detect Jira or GitHub from the input and load the matching playbook just in time.

## Installation

```bash
# Clone the repository and copy the skills into your agent
git clone https://github.com/b-mendoza/agent-skills
cp -r agent-skills/skills/* ~/.claude/skills/

# The repo already pins its own copies for discovery
ls agent-skills/.claude/skills/ agent-skills/.agents/skills/
```

The repository is the artifact: `skills-lock.json` records the pinned skill set, and `.claude/skills/` plus `.agents/skills/` mirror it for discovery. If you work from the clone instead of a user directory, point the agent at the clone and the mirrors resolve in place.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| validate-implementation-plan | 1,785 | Review an implementation plan against the repository before code is written, and return a pass or repair verdict. |
| recency-guard | 219 | Check whether the working tree and references are current before acting on stale context. |
| pr-creator | 212 | Prepare and open a pull request from the current branch with a review-ready description. |
| review-pull-request | 177 | Structured PR review with per-file findings and a merge or repair recommendation. |
| committing-scoped-changes | 169 | Build atomic commits from an explicit file or folder list, keeping unrelated work out. |
| responding-to-pr-review-comments | 157 | Work through reviewer comments one by one with a reply and a code change per thread. |
| clarifying-assumptions | 143 | Surface and resolve open questions in a plan before implementation starts. |
| refactoring-code | 140 | Behaviour-preserving refactor with stated scope and a test check after each step. |
| rewriting-code-strictly | 138 | Rewrite a module to a strict specification without inventing scope. |
| diagnosing-root-causes | 138 | Evidence-first root-cause analysis for runtime bugs, crashes and failing CI. |
| improving-test-suites | 135 | Harden or trim a test suite around public contracts and business logic. |
| planning-codebase-restructuring | 113 | Read-only architecture map and a restructuring plan with a persisted decision record. |

The remaining 33 indexed listings range from 1 to 92 installs.

## Why This Matters for Hermes Agents

Almost every agent failure in delivery work is a scope failure: it commits files it did not touch, re-plans work already planned, or answers a review comment with a rewrite. This suite constrains each of those steps separately, which is what makes it useful to a Hermes agent running long tickets. The intake phases also solve a problem that compounds at scale - the ticket, the plan and the test spec all land as files under `docs/`, so a later session can resume from artefacts instead of re-reading a transcript. The prompt families under `prompts/` follow the same contract, with a catalog and addition rules rather than free-form additions.

## Usage

| You say | What happens |
|---|---|
| "Validate this implementation plan before I start" | validate-implementation-plan reviews the plan against the repo and returns a pass or repair list. |
| "Commit only the files I list" | committing-scoped-changes builds atomic commits from those paths and leaves other changes staged-free. |
| "Open a PR for this branch" | pr-creator prepares the description and opens the pull request. |
| "Work through the review comments on my PR" | responding-to-pr-review-comments answers each thread with a change and a reply. |
| "Why is CI failing on this job?" | diagnosing-root-causes traces the failure from evidence and writes a root-cause report. |
| "Plan the work for TICKET-412" | fetching-work-item and planning-work-item-tasks write the snapshot and the task plan under docs/. |

## Verification

```bash
# Confirm a workflow skill landed
ls ~/.claude/skills/orchestrating-workflow/SKILL.md
# Read the plan validator contract
curl -s https://raw.githubusercontent.com/b-mendoza/agent-skills/main/skills/validate-implementation-plan/SKILL.md | head -n 12
# Check the pinned skill set
curl -s https://raw.githubusercontent.com/b-mendoza/agent-skills/main/skills-lock.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| validate-implementation-plan | Pass | Pass | Warn |
| recency-guard | Pass | Pass | Warn |
| pr-creator | Pass | Pass | Fail |
| review-pull-request | Pass | Pass | Warn |
| committing-scoped-changes | Pass | Pass | Pass |
| responding-to-pr-review-comments | Pass | Pass | Warn |
| clarifying-assumptions | Pass | Pass | Warn |
| refactoring-code | Pass | Pass | Warn |
| rewriting-code-strictly | Pass | Pass | Warn |
| diagnosing-root-causes | Pass | Pass | Fail |
| improving-test-suites | Pass | Pass | Warn |
| planning-codebase-restructuring | Pass | Pass | Warn |
| generate-handoff-document | Pass | Pass | Pass |
| fetching-work-item | Pass | Pass | Warn |
| orchestrating-workflow | Pass | Pass | Warn |
| planning-work-item-tasks | Pass | Pass | Warn |
| fetching-jira-ticket | Pass | Pass | Warn |
| executing-work-item-task | Pass | Pass | Warn |
| planning-task-execution | Pass | Pass | Warn |
| creating-work-item-children | Pass | Pass | Warn |

Of the 60 sampled cells, 42 are Pass, 16 are Warn, and 2 are Fail; the Fail cells sit on pr-creator, diagnosing-root-causes.

## Limitations

- Snapshot data, verified 2026-12-05: 4,757 combined installs across 45 indexed listings; 3 GitHub stars; None; last pushed 2026-12-06. Counts drift over time.
- The repository ships no LICENSE file, so reuse terms are undefined; record the commit you install and ask the author before redistribution.
- Three GitHub stars: this is a personal working set with an active push history, not a supported product, and skill names can change without notice.
- The 45 indexed listings exceed the 28 first-party skills, because supporting entries and prompt families are indexed as separate listings.
- pr-creator and diagnosing-root-causes carry Snyk Fail cells at this snapshot, with 16 Warn cells across the rest of the sample.
- The workflow assumes Jira or GitHub as the work-item source; other trackers need a playbook of your own.

## Related

- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup)
- [Git PR Reviewer - Automated PR review checklist](/hermes/skills/catalog/git-pr-reviewer-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from orchestrating-workflow when a ticket has several phases; entering mid-pipeline loses the assumption gate.
- Keep the docs/<KEY>.md artefacts in the repository so a later session can resume without replaying context.
- Use committing-scoped-changes with an explicit path list every time; it is the cheapest guard against accidental commits.
- Pair validate-implementation-plan with clarifying-assumptions before any code is written, not after a failed build.
- Look in prompts/ before writing a new prompt family; the README documents the addition rules and the catalog.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
