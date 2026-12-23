---
title: "Chief Skills - Structured Coding Workflow Setup"
description: "thaitype/chief: 1.8K combined installs across 15 listings; structured planning and milestone workflow skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thaitype-chief-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "planning", "milestones"]
---

# Chief Skills - Setup Guide

**Source:** [thaitype/chief](https://www.skills.sh/thaitype/chief) via skills.sh - 1.8K combined installs across 15 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 68 stars, MIT license, `main` branch, last pushed 2026-09-29, `skills/<category>/<skill-name>/SKILL.md` layout with 69 files.
**Category:** Structured planning and milestone workflow for AI coding agents
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 44 Pass, 1 Warn, 0 Fail.

Chief is a structured workflow for AI coding agents, published by thaitype. The idea is to give every project the same shape: `AGENTS.md` for rules, `.chief/_rules/` for standards, and `.chief/milestone-N/` for current work, so an agent always knows where to read and write and prompts shrink to one sentence. The README describes the stable v4.2.0 line, with a v5 alpha (story/ticket model and parallel milestone execution) announced at the top.

The 15 skills split into setup (chief-install, chief-upgrade), planning (chief-plan, shape-up, slim-down, grill-design, chief-grill), execution (chief-autopilot, chief-loop), reflection (chief-retro, chief-rule) and loop safety (loop-readiness, loop-preflight), plus a quick commit helper (dump-commit). The top listings are chief-install (161 installs), grill-design (146) and shape-up (138).

## Installation

Install the skills:

```bash
npx skills@latest add thaitype/chief
```

Then run the framework install inside your agent, making sure `chief-install` is included:

```
/chief-install
```

Optionally bootstrap project context:

```
/chief-init
```

To pin a version, use `npx skills@latest add thaitype/chief#v4.0.0`, and upgrade with `/chief-upgrade`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chief-install | 161 | Install the Chief framework into the current project (subagents and AGENTS.md); `.chief/` is created lazily at runtime. |
| grill-design | 146 | Stress-test a design or approach by interviewing the user one question at a time with self-critique, without persistence overhead. |
| shape-up | 138 | Co-write a top-down design spec, working layer by layer from vision through scope to detail. |
| chief-grill | 137 | Deep grill that verifies each answer against the codebase via a background answer-verifier-agent and persists the session. |
| slim-down | 136 | Cut an over-engineered plan down to one achievable increment by reading the codebase and trimming scope. |
| dump-commit | 136 | Quick commit of all files with a short one-line message, skipping detailed diff analysis. |
| chief-init | 135 | Bootstrap `.chief/project.md` by interviewing the user about stack, dev commands, architecture and rules. |
| chief-retro | 134 | Run a retrospective on the current milestone or latest batch, checking goal and contract coverage and proposing rule updates. |
| chief-plan | 134 | Plan a new milestone step by step with review gates, from grill through goal, contract, todo and task specs. |
| chief-autopilot | 134 | Run chief-agent in full autopilot, creating todos and delegating until the milestone is done. |
| chief-rule | 133 | Capture a decision as a permanent rule in `.chief/_rules/`, classified into a category, written after confirmation. |
| chief-upgrade | 113 | Upgrade Chief to a specific version via `upgrade.sh`, falling back to manual install if the script fails. |
| chief-loop | 47 | Run chief-agent across a full milestone in batches, writing one report per task. |
| loop-readiness | 46 | Review whether a plan is ready to run as an unattended loop, checking feedforward guidance and feedback verification. |
| loop-preflight | 36 | Actually run a loop's pre-existing gates, test suites and checks before the loop starts to confirm they still work. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Chief solves the context-reset problem: every AI session starts blank, so a team re-explains decisions, workarounds and rules each time. By giving every project the same markdown shape, Chief lets an agent read the rules and the current milestone instead of being re-briefed, which is directly reusable by a Hermes agent that must persist state across sessions.

The controlled and autonomous working styles map cleanly onto agent orchestration. chief-plan walks a milestone with approval gates at each step, while chief-autopilot and chief-loop run the same plan without human intervention, writing one report per task. loop-readiness and loop-preflight are the safety pair: the first reviews whether a plan is well-instrumented, the second actually executes the pre-existing gates before an unattended run starts.

## Usage

| You say | What happens |
|---|---|
| "Set up Chief in this project" | chief-install installs subagents and AGENTS.md, then `.chief/` appears lazily as work starts. |
| "Plan this feature" | chief-plan runs grill, goals, contracts, todo and task specs, pausing for approval at each step. |
| "Build the approved plan" | chief-autopilot reads goals and contracts and runs all tasks without further prompts. |
| "Run the milestone to completion" | chief-loop drives the milestone batch after batch, with a report per task. |
| "Stress-test this design" | grill-design interviews one question at a time and critiques its own recommendations. |
| "Cut this down to the MVP" | slim-down trims the over-engineered plan to the smallest useful increment. |
| "Capture this decision as a rule" | chief-rule classifies and writes the rule into `.chief/_rules/` after confirmation. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/thaitype/chief/main/skills/setup/chief-install/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/thaitype/chief/main/skills/chief/chief-plan/SKILL.md | head -12
```

After installing, confirm the framework files (`AGENTS.md`, `.chief/`) exist and read a skill's `SKILL.md` frontmatter to check its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chief-install | Pass | Pass | Pass |
| grill-design | Pass | Pass | Pass |
| shape-up | Pass | Pass | Pass |
| chief-grill | Pass | Pass | Pass |
| slim-down | Pass | Pass | Pass |
| dump-commit | Pass | Pass | Pass |
| chief-init | Pass | Pass | Pass |
| chief-retro | Pass | Pass | Warn |
| chief-plan | Pass | Pass | Pass |
| chief-autopilot | Pass | Pass | Pass |
| chief-rule | Pass | Pass | Pass |
| chief-upgrade | Pass | Pass | Pass |
| chief-loop | Pass | Pass | Pass |
| loop-readiness | Pass | Pass | Pass |
| loop-preflight | Pass | Pass | Pass |

The sample covers all 15 indexed listings. One listing carries a Warn (chief-retro on Snyk), and everything else passes with zero Fail. The install and upgrade skills run shell scripts, so review those before giving them write access.

## Limitations

- Snapshot data, verified 2026-12-22: 1,766 combined installs across 15 indexed listings; 68 GitHub stars; MIT license; last pushed 2026-09-29. Counts drift over time.
- The README describes stable v4.2.0, while a v5 alpha (ticket model, parallel mode) is announced separately; the skills here reflect the v4 line.
- Symlink install mode on Windows requires Developer Mode and `core.symlinks true`, though the install skill auto-detects and falls back to copy mode.
- Several agents and skills reference Claude Code conventions (subagents, `/chief-*` commands); a Hermes agent can read the instruction layer but should treat those as guidance.

## Related

- [Doctrine Skills - Agentic Engineering Workflow Setup](/hermes/skills/catalog/davidlee-doctrine-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)
- [Basilic Skills - Slash Playbooks for Coding Agents](/hermes/skills/catalog/basilic-skills-setup)
- [Claude Code Harness - Plan Work Review Setup](/hermes/skills/catalog/chachamaru127-claude-code-harness-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use chief-plan for unfamiliar domains and chief-autopilot for well-defined goals, or mix them: plan with gates, then autopilot the approved plan.
- Prefer chief-grill over grill-design when correctness matters more than speed, since it verifies answers against the codebase.
- Run loop-preflight before an unattended chief-loop to confirm the plan's existing gates actually run.
- Pin a version (`#v4.0.0`) if you need a reproducible install rather than the rolling latest.
- Capture lessons as rules with chief-rule after a retro so they persist into the next milestone.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
