---
title: "Blueprint - Senior Engineering Habits Setup"
description: "owainlewis/blueprint: 8,065 combined installs across 39 indexed listings, senior engineering habits for coding agents that ship reviewed pull requests."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blueprint-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "coding agents", "software development", "code review"]
---

# Blueprint - Setup Guide

**Source:** [owainlewis/blueprint](https://www.skills.sh/owainlewis/blueprint) via skills.sh - 8,065 combined installs across 39 indexed listings; verified 2026-12-04.

**GitHub:** [owainlewis/blueprint](https://github.com/owainlewis/blueprint), 449 stars, MIT license, branch main, last pushed 2026-11-25, not archived. The tree ships skills under `skills/<name>/` alongside guides, scripts, and an examples directory.

**Category:** Developer Tooling - small skills for Claude Code and Codex that turn an idea into a reviewed, tested pull request.

**Quality Tier:** 🟡 Yellow. 12 of 39 skills sampled: 29 Pass, 7 Warn, 0 Fail verdicts across the three scanners. All seven Warns are Snyk warnings on plan, review, task-to-pr, spec, improve, test, and architecture-review.

blueprint is a repository of small, single-purpose skills that encode senior engineering habits for coding agents. Each skill gives the agent a template, a standard of proof, and a second pair of eyes: write down what you are building before you build it, prove it works, and get someone else to check it. The skills run in both Claude Code and Codex and are opt-in by design, so "fix this bug" keeps the agent's normal behavior while "use /task-to-pr to fix this bug" invokes the full workflow.

skills.sh indexes 39 of the listings with 8,065 combined installs. The highest-installed skills cover spec writing, planning, implementation, testing, and review - the stages of the design-plan-build-verify loop documented in the repository.

## Installation

```bash
# Add all skills from this repository (skills.sh form)
npx skills add owainlewis/blueprint

# Skills surface as slash commands in Claude Code and Codex
# /spec  /plan  /task-to-pr  /review  /test
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| plan | 810 | Split a spec or brief into agent-ready vertical slices sized for one pull request. |
| review | 808 | Independent read-only review of a change: spec fit, correctness, security, and standards. |
| task-to-pr | 475 | Turn a spec or issue into a pull request that passes checks, CI, and review. |
| spec | 463 | Write a feature spec with requirements plus the technical design an agent builds from. |
| improve | 396 | Simplify existing code without changing behavior. |
| test | 387 | Prove a change works: run checks until green, then prove each acceptance criterion. |
| architecture-review | 378 | Review a technical proposal before any code is written. |
| tdd | 371 | Drive implementation from failing tests first. |
| refactor | 362 | Restructure code safely to improve its design. |
| architecture | 353 | Write an optional project-level ARCHITECTURE.md from a fixed template. |
| commit | 331 | Write conventional commit messages from a change. |
| design | 315 | Design guidance for user interfaces and visual work. |

These 12 rows are the skills skills.sh sampled for security, which are also the highest-installed. The remaining 27 indexed skills cover build, coverage, requirements, PRs, milestones, and issue coordination.

## Why This Matters for Hermes Agents

For a Hermes agent, blueprint supplies the judgment layer a raw model lacks: a fixed template for a spec or PR, a standard of proof that every check passes and every acceptance criterion has a test, and a second pair of eyes that reviews against the spec before a human sees it. The plan skill turns a large spec into vertical slices sized for one pull request each, and task-to-pr drives the whole loop - build, test, review, wait for CI - and leaves the PR open unless merging was authorized. Because each skill is a short Markdown SKILL.md with YAML frontmatter, the agent can read the contract directly before acting, which keeps answers grounded. The repository's verification guide and check scripts give a concrete, reproducible way to prove a change works, so a Hermes agent can adopt the same proof standard in any repo.

## Usage

| You say | What happens |
|---|---|
| "Use /spec for capturing a new lead" | spec interviews you on open choices and writes a feature spec with requirements and technical design. |
| "Use /plan for docs/capture-lead/spec.md" | plan returns ordered vertical slices sized for one PR each. |
| "Use /task-to-pr to fix this bug" | task-to-pr builds, tests, and opens a reviewed pull request, left open unless you say merge it. |
| "Review this diff" | review runs spec fit, correctness and security, and design standards checks. |
| "Prove this change works" | test runs every repository check until green and proves each acceptance criterion. |

## Verification

```bash
# Add all skills from this repository
npx skills add owainlewis/blueprint

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/owainlewis/blueprint/main/skills/spec/SKILL.md | head -n 5

# Run the repository's own check script against a change
./scripts/check
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| plan | Pass | Pass | Warn |
| review | Pass | Pass | Warn |
| task-to-pr | Pass | Pass | Warn |
| spec | Pass | Pass | Warn |
| improve | Pass | Pass | Warn |
| test | Pass | Pass | Warn |
| architecture-review | Pass | Pass | Warn |
| tdd | Pass | Pass | Pass |
| refactor | Pass | Pass | Pass |
| architecture | Pass | Pass | Pass |
| commit | Pass | Pass | Pass |
| design | Pass | Pass | Pass |

Of the 36 sampled cells, 29 are Pass, 7 are Warn, and 0 are Fail, so review plan, review, task-to-pr, spec, improve, test, and architecture-review before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 8,065 combined installs across 39 indexed listings; 449 GitHub stars; MIT license; last pushed 2026-11-25. Counts drift over time.
- The tree listing shows 12 skill directories under skills/, while skills.sh indexes 39 listings, so the indexed set is broader than the sampled tree.
- Skills are opt-in: the agent runs them only when invoked by name, which keeps normal behavior but makes the workflow easy to skip.
- Each skill is short by design and gives the agent a template, a standard of proof, and a review, trusting the rest to the model's judgment.
- Seven of the twelve sampled skills carry a Snyk Warn verdict, so vet those before production use.

## Related

- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup) - persistent on-disk planning, a complement to blueprint's plan skill.
- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup) - another skills methodology for agentic coding workflows.
- [Awesome Hermes Agent Ecosystem - Comprehensive Ecosystem](/hermes/skills/catalog/awesome-hermes-agent-ecosystem-setup) - the broader Hermes skills ecosystem this plugs into.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the full set with `npx skills add owainlewis/blueprint`, then invoke skills by name only when a task needs the workflow.
- The cheapest verification is to curl a raw SKILL.md and read the frontmatter before trusting a skill's behavior.
- Keep plan and task-to-pr paired: plan slices the spec, task-to-pr ships each slice as a reviewed pull request.
- Read the repository's guides/verification.md before wiring test and review into a new repo.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
