---
title: "Filip Stack - Agent Workflow Skills Setup"
description: "filipgutica/filip-stack: 3.1K combined installs across 31 listings; skills, plugins and machine setup for Claude Code and Codex engineering workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/filipgutica-filip-stack-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "pr automation"]
---

# Filip Stack - Setup Guide

**Source:** [filipgutica/filip-stack](https://www.skills.sh/filipgutica/filip-stack) via skills.sh - 3.1K combined installs across 31 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-23, standalone skills under `skills/` plus Workflow and Field Guide plugins under `plugins/`, 732 files.
**Category:** Engineering workflow / agent orchestration (review loops, PR automation, planning, host config)
**Quality Tier:** 🟠 Orange. 20 of 31 sampled skills, 3 scanners each: 41 Pass, 18 Warn, 1 Fail.

Filip Stack packages skills, plugins, and machine setup for developers using Claude Code and Codex, with plugin support for Antigravity. A skill is a folder of instructions an agent loads when a task matches it; a plugin packages skills or hooks so a host can install and update them together.

The collection splits into a Workflow plugin (engineering, planning, review, test-audit, technical-writing), a set of standalone skills installed individually with the skills CLI, and optional Field Guide, Workflow Analytics, and Guardrails plugins. The top listings (full-send, full-stop, review-loop, council, babysit-pr) encode an autonomous pull-request pipeline that reviews, babysits CI, and merges or returns a verdict.

## Installation

Add the marketplace and install the Workflow plugin:

```bash
claude plugin marketplace add filipgutica/filip-stack
claude plugin install workflow@filip-stack

codex plugin marketplace add filipgutica/filip-stack
codex plugin add workflow@filip-stack
```

Install standalone skills by name with the skills CLI:

```bash
npx skills add filipgutica/filip-stack --list
npx skills add filipgutica/filip-stack -g -a claude-code codex -s review-loop -y
npx skills add filipgutica/filip-stack -g -a claude-code codex -s full-send full-stop review-loop babysit-pr council -y
```

For shared global guidance and agent profiles, clone and apply the host config:

```bash
git clone https://github.com/filipgutica/filip-stack.git ~/code/filip-stack
brew install filipgutica/tap/filip-stack
filip-stack apply
```

On Antigravity, install the plugins directly with `agy plugin install https://github.com/filipgutica/filip-stack`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jira-work-links | 179 | Create, correct or review Jira links, blockers, dependency order and Development references. |
| pr-review-churn | 177 | Analyze recurring review feedback across authored GitHub pull requests. |
| full-send | 177 | Take a change or PR through review and CI to a merge, or a verdict, while you are away. |
| vue-best-practices | 175 | Build, refactor or review Vue components, composables, contracts and tests. |
| babysit-pr | 173 | Monitor a pull request through review and CI. |
| full-stop | 171 | Run the full-send work but stop with the PR ready for you to merge. |
| agent-ready-environments | 166 | Audit or set up a repository or its agent guidance so agents can check their own work. |
| hill-climb | 164 | Improve a finished change toward an open-ended goal in bounded rounds. |
| council | 164 | Ask several models for independent opinions, or gate a PR with a council score. |
| interface-design | 162 | Design, build, review or check interfaces for task completion and accessibility. |
| grill-me | 143 | Stress-test an idea, spec, plan or implementation through focused questions. |
| checkpoint | 140 | Produce a concise, evidence-backed checkpoint for pausing or handing off work. |
| simplify-pass | 139 | Simplify selected code while preserving behavior, after an independent review. |
| sol-loop | 136 | Review a change with Sol, verify each finding, make the smallest fix; renamed to review-loop in the current tree. |
| walkthrough | 135 | Explain a change in parts and wait for your acceptance of each part. |
| catch-up | 135 | Recap the thread in four lines and recommend whether to continue or drop the work. |

The remaining 15 indexed listings range from 1 to 113 installs.

## Why This Matters for Hermes Agents

The full-send and full-stop pair is the valuable part for autonomous work: they encode a complete merge pipeline (review, babysit CI, fix routine findings, gate on a council score) so an agent can carry a PR to the end instead of stopping at a diff. The dependency wiring is explicit in the README, which tells you full-send needs review-loop, babysit-pr, and council.

The standalone skills are unusually well-specified, each carrying a test scenario under `tests/skills/scenarios/`, so the behavior is verifiable rather than implied. This is a rare property in community skills and worth copying if you are building your own.

For builders, the Workflow plugin and the host-config CLI show a complete pattern for shipping skills as a plugin marketplace plus a machine-level config layer, with eval harnesses and evidence docs bundled in the repo.

## Usage

| You say | What happens |
|---|---|
| "Take this PR to merge" | Loads full-send, reviews the code and description, babysits CI, and merges or returns a verdict. |
| "Watch this PR through CI" | Loads babysit-pr and monitors review and CI, fixing verified problems in scope. |
| "Review this branch against main" | Loads review and reports findings ranked by impact with file and line numbers, changing no files. |
| "Gate this PR" | Loads council and asks several models separately, returning a score such as `council 9.5`. |
| "Stress-test this plan" | Loads grill-me and questions the proposal one decision at a time. |
| "Clean up this repo's agent setup" | Loads agent-ready-environments and audits the repository and its guidance files. |
| "Simplify this code" | Loads simplify-pass after a read-only review and preserves observable behavior. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/filipgutica/filip-stack/main/skills/full-send/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/filipgutica/filip-stack/main/skills/vue-best-practices/SKILL.md | head -12
```

After installing, list skills with `npx skills add filipgutica/filip-stack --list` and read a SKILL.md frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jira-work-links | Pass | Pass | Warn |
| pr-review-churn | Pass | Pass | Warn |
| full-send | Pass | Warn | Warn |
| vue-best-practices | Pass | Pass | Warn |
| babysit-pr | Pass | Pass | Warn |
| full-stop | Pass | Pass | Warn |
| agent-ready-environments | Pass | Pass | Warn |
| hill-climb | Pass | Pass | Warn |
| council | Pass | Pass | Warn |
| interface-design | Pass | Pass | Warn |
| grill-me | Pass | Pass | Warn |
| checkpoint | Pass | Pass | Warn |
| simplify-pass | Pass | Pass | Pass |
| sol-loop | Pass | Pass | Warn |
| walkthrough | Pass | Pass | Warn |
| catch-up | Pass | Pass | Warn |
| home-repo | Pass | Pass | Fail |
| scroll-story | Pass | Pass | Pass |
| fleet-sync | Pass | Pass | Warn |
| cli-tool-template | Pass | Pass | Warn |

The sample covers 20 of 31 indexed listings. One skill (home-repo) carries a Snyk Fail and 18 carry Warns across the Socket and Snyk columns; every skill passes Gen Agent Trust Hub. These are prompt-and-workflow skills with no installable dependencies, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 3,113 combined installs across 31 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-23. Counts drift over time.
- The repository has no LICENSE file; treat it as unlicensed unless the author clarifies.
- sol-loop (136 installs) was renamed to review-loop in the current tree; the indexed listing still carries the old name.
- Standalone skills ship from `main` with no versioning; the README says to avoid `npx skills update`, which installs into every detected agent.
- Field Guide and Guardrails install Claude Code and Codex lifecycle hooks; a Hermes agent can read them as guidance but should not treat them as native integration hooks.

## Related

- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup)
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install standalone skills one at a time with the `-s` flag instead of pulling the whole repo.
- Install review-loop separately before asking the engineering skill to open PRs.
- Reach for full-send to carry a PR to merge, and full-stop when you want to merge it yourself.
- Let council gate a PR with a score (for example `council 9.5`) rather than a single-model review.
- Run `filip-stack apply` from a local checkout to share global guidance and agent profiles across machines.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
