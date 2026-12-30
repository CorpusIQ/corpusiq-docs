---
title: "PAAD - Engineering-Driven AI Skills Setup"
description: "ovid/paad: 2.0K combined installs across 18 listings; review skills that push back on specs, align plans and audit architecture before code ships."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ovid-paad-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "spec review", "architecture audit", "test coverage"]
---

# PAAD - Setup Guide

**Source:** [ovid/paad](https://www.skills.sh/ovid/paad) via skills.sh - 2.0K combined installs across 18 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 178 stars, MIT license, `main` branch, last pushed 2026-12-29, skills under `plugins/paad/skills/<skill>/SKILL.md` (mirrored in `preview/paad/`, `.claude/skills/` and `kiro_and_antigravity/`), 214 files.
**Category:** Engineering review and discipline (spec pushback, plan alignment, architecture audit, code review, accessibility, security, test roadmap)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 42 Pass, 5 Warn, 1 Fail.

PAAD (Pushback, Alignment, Architecture, Discipline) is a review suite by Ovid that keeps the engineer in control of AI-assisted development. Each skill argues with a spec before anyone builds it, checks that the plan and the spec say the same thing, audits architecture while it is still cheap to fix, and reviews a branch before merge.

The suite installs as a Claude Code plugin or through `npx skills add` for 70+ other agents. The 18 indexed listings cover the full review loop; the README frames pushback, alignment and agentic review as the day-to-day workflow, with architecture, accessibility and test-roadmap for the heavier passes.

## Installation

The README offers a Claude Code plugin install and a one-command install for every other agent:

```bash
npx skills@latest add Ovid/paad
```

Install one skill by name with `npx skills@latest add Ovid/paad --skill pushback`. As a Claude Code plugin, run `/plugin marketplace add Ovid/paad`, then `/plugin install paad@paad` and `/reload-plugins`. Start with `/paad-help` to see every skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agentic-review | 149 | Reviews the current branch for bugs before merge with six specialist passes (logic, error handling, contract, concurrency, security, spec compliance). |
| pushback | 145 | Argues with a spec, PRD or design plan before implementation, surfacing contradictions, feasibility and scope issues. |
| alignment | 145 | Checks that requirements and implementation plans match before code is written, then rewrites tasks for TDD. |
| fix-architecture | 143 | Works through architecture findings one at a time, test-first, tracked back to the report. |
| agentic-architecture | 143 | Five specialists find structural debt while it is cheap to fix; diagnostic only, it does not propose fixes. |
| rethink | 139 | Checks whether the premises under a recommendation actually hold, against primary sources. |
| agentic-dedup | 139 | Finds duplicated meaning, not duplicated text, hidden behind different names and syntax (experimental). |
| agentic-a11y | 139 | Audits accessibility against WCAG 2.2 AA by disability category across web, mobile, desktop and more. |
| vibe | 138 | Small 1-3 file fixes with TDD guardrails still on. |
| test-roadmap | 136 | Builds a test suite that catches real regressions, one phase per run, proving each test by bug injection. |
| makefile | 136 | Creates or updates a project Makefile with standard targets, detecting the stack automatically. |
| agentic-owasp | 135 | Reviews code against the OWASP Top 10:2025 with an exploitability gate on every finding (experimental). |
| paad-help | 133 | Lists the available PAAD skills or explains one skill and its arguments. |
| handoff | 133 | Writes session state to a file for a fresh session, verifying facts with tools before writing. |
| backlog | 74 | Works the out-of-scope review backlog, clearing fixed entries or fixing the next one (experimental). |
| help | 5 | Legacy name for paad-help; the README notes the rename, so an old install can leave a stale help directory. |

The remaining 2 indexed listings range from 2 to 4 installs.

## Why This Matters for Hermes Agents

PAAD applies the review layers teams already believe in (spec review, plan review, architecture review, code review) at the speed an AI assistant works. For a Hermes agent that means arguing with a spec before building it, checking the plan matches the spec, and putting six specialist passes on a branch before merge. Every finding is an argument rather than a verdict, so the human stays responsible for the decision.

Several skills split one job across helper agents that each read the code from one angle (security, error handling, concurrency) and run in parallel. When a target agent does not support helper agents, the skill runs the passes sequentially in one conversation instead, which is slower but still completes. The suite reports to the engineer rather than deciding, so problems surface early and plainly.

## Usage

| You say | What happens |
|---|---|
| "Push back on this spec before we build" | Loads pushback and argues with the spec, surfacing contradictions, feasibility and scope issues first. |
| "Check my plan against the requirements" | Loads alignment and verifies the two documents match, then rewrites the task list for TDD. |
| "Review this branch before I merge" | Loads agentic-review and runs six specialist passes, deduplicating and ranking findings. |
| "Audit the architecture of the backend" | Loads agentic-architecture and five specialists find structural debt while it is cheap to fix. |
| "Fix the findings from the architecture report" | Loads fix-architecture and works through each flaw test-first, one at a time. |
| "Build a test suite that catches real regressions" | Loads test-roadmap and writes a phased roadmap, then executes one phase per run. |
| "Review this code against the OWASP Top 10" | Loads agentic-owasp and gates every candidate finding on exploitability before reporting. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Ovid/paad/main/plugins/paad/skills/pushback/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Ovid/paad/main/plugins/paad/skills/agentic-review/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agentic-review | Pass | Pass | Pass |
| pushback | Pass | Pass | Fail |
| alignment | Warn | Pass | Pass |
| fix-architecture | Pass | Pass | Pass |
| agentic-architecture | Pass | Pass | Pass |
| rethink | Pass | Pass | Warn |
| agentic-dedup | Warn | Pass | Pass |
| agentic-a11y | Pass | Pass | Pass |
| vibe | Pass | Pass | Pass |
| test-roadmap | Pass | Pass | Warn |
| makefile | Pass | Pass | Pass |
| agentic-owasp | Pass | Pass | Pass |
| paad-help | Pass | Pass | Warn |
| handoff | Pass | Pass | Pass |
| backlog | Pass | Pass | Pass |
| help | Pass | Pass | Pass |
| roadmap | not parsed | not parsed | not parsed |
| release | not parsed | not parsed | not parsed |

The sample covers 18 of 18 indexed listings, with 42 Pass, 5 Warn and 1 Fail across the three scanners. The single Fail cell lands in pushback (Snyk); roadmap and release returned not parsed, and the other rows are clean.

## Limitations

- Snapshot data, verified 2026-12-29: 2,038 combined installs across 18 indexed listings; 178 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- The install index outruns the tree in one spot: help is a legacy name for paad-help, so an old install can leave a stale help directory.
- Multi-agent skills degrade without helper agents: a single agent runs each pass sequentially, and test-roadmap loses its blind-test gate.
- Reports are non-deterministic, like the assistant being checked; the README recommends running the important skills more than once.
- roadmap and release carry install counts but return not parsed security verdicts in the sampled table.

## Related

- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [Chwezi Dev Engine - Software Engineering Skills Suite](/hermes/skills/catalog/peterbamuhigire-chwezi-dev-engine-setup)
- [Trellis - Agent Harness and Spec-Driven Dev Setup](/hermes/skills/catalog/mindfold-ai-trellis-setup)
- [lencx Skills - Coding Protocol and Keel Setup](/hermes/skills/catalog/lencx-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the full suite is a long list and some agents shorten long lists.
- Run pushback and alignment again whenever the spec or the task list changes.
- Run the important reviews more than once; PAAD is non-deterministic and overlapping, not identical, results are expected.
- Treat an analysis run as capable of writing; run it on a clean branch you can throw away.
- Start with `/paad-help` to see the available skills and when to use each one.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
