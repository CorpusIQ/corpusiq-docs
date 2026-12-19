---
title: "Builder's Essential Skills - Builder Workflow Suite Setup"
description: "tamdogood/builder-essential-skills: 1.2K combined installs across 18 listings; reusable workflows for building, researching, validating and writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tamdogood-builder-essential-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "builder", "workflow", "orchestration"]
---

# Builder's Essential Skills - Setup Guide

**Source:** [tamdogood/builder-essential-skills](https://www.skills.sh/tamdogood/builder-essential-skills) via skills.sh - 1.2K combined installs across 18 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 234 stars, MIT license, `main` branch, last pushed 2026-11-27, 18 skills at `skills/<name>/SKILL.md` with per-skill READMEs and `agents/` definitions (156 files).
**Category:** Builder / agent workflow orchestration
**Quality Tier:** 🟡 Yellow. 18 of 18 sampled skills, 3 scanners each: 39 Pass, 15 Warn, 0 Fail.

Builder's Essential Skills is a considered collection of 18 reusable workflows for planning, building, researching, learning, validating, writing, and reviewing with Claude Code and Codex. It ships as both a skills.sh listing and an npm package (@tamng0905/builder-essential-skills) with a bundled installer.

The standout entries are provider-neutral orchestrators: lead turns a goal into an approved plan and one pull request by dispatching implementation and review subagents, and lead-research runs deep research through native subagents. Around them sit writing (orwell-writing, write-blog), market validation, naming, learning, and two testing skills: build-scenario-tests for deterministic coverage and run-smoke-tests for auditable user journeys.

## Installation

```bash
npx skills add tamdogood/skills
npx skills add tamdogood/skills --skill lead
```

Or use the bundled npm installer:

```bash
npx @tamng0905/builder-essential-skills
npx @tamng0905/builder-essential-skills --project
npx @tamng0905/builder-essential-skills --skill lead
```

From a cloned checkout, the local scripts install the same files: `./install.sh` on macOS and Linux, `./install.ps1` on Windows. Restart Claude Code or Codex after installation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| orwell-writing | 237 | Draft, rewrite, edit and humanize prose using Orwell's six rules and simplified technical English. |
| write-blog | 67 | Write and ship SEO-friendly blog posts that read like a human wrote them. |
| create-marketing-kit | 66 | Create truthful marketing campaigns with positioning, copy, artwork and layouts. |
| validate-market | 65 | Audit market fit and viability and produce a decision doc with pass and kill criteria. |
| async-learning-teacher | 65 | Turn saved links and papers into AI teaching artifacts and interactive tutoring. |
| make-playbook | 63 | Apply an indie-maker playbook for building, launching and monetizing bootstrapped apps. |
| create-skill | 61 | Create or update a repository skill with instructions, references, scripts and artwork. |
| run-smoke-tests | 59 | Run auditable end-to-end user-journey tests against the real product. |
| build-scenario-tests | 59 | Turn Markdown behavior scenarios into deterministic tests in the native test stack. |
| top-one-percent | 58 | Teach any topic from first principles and build evidence-based mastery paths. |
| name-your-business | 58 | Generate, refine and validate names for businesses and products. |
| map-the-landscape | 58 | Map a domain or codebase's boundaries, layers, actors and flows. |
| lead | 57 | Orchestrate an autonomous build from goal to pull request via subagents. |
| code-standards | 57 | Apply a disciplined engineering workflow to any code change. |
| session-profiler | 56 | Profile and debug Hermes sessions from their JSONL transcripts. |
| paper-opportunity-radar | 54 | Sweep research papers daily and surface overlooked opportunities. |
| lead-research | 54 | Orchestrate provider-neutral deep research with native subagents. |

The remaining 1 indexed listing is repo-system-map (46 installs), citation-backed interactive repository architecture maps.

## Why This Matters for Hermes Agents

Builders use agents for the fuzzy, high-variance work: turning an idea into a plan, validating a market, writing content that does not sound like a bot. This collection packages those workflows as portable skills, so the discipline survives across sessions and runtimes instead of living in one prompt. The two orchestrators are the most reusable: lead enforces a plan, approve, dispatch, review loop with a single pull request, and lead-research delegates search and synthesis to subagents while one lead makes scope calls. Both are provider-neutral, probing the runtime's concurrency, isolation, and tooling at startup rather than hard-coding model IDs. The writing and validation skills encode real safeguards (no em dashes, no invented claims, pre-committed pass and kill criteria), which makes them directly useful to a content or growth agent.

## Usage

| You say | What happens |
|---|---|
| "Build the smallest version of this feature and open a PR" | lead turns the goal into a plan, dispatches implementers and reviewers, and finishes with one pull request. |
| "Research the state of the art for this topic" | lead-research scopes the study and dispatches subagents to search, synthesize and write it up. |
| "Teach me this paper step by step" | async-learning-teacher walks the paper and quizzes your understanding. |
| "Rewrite this draft so it reads human" | orwell-writing applies Orwell's six rules and simplified technical English. |
| "Is this idea a real business?" | validate-market researches traction and competitors and returns a pass, middle, or kill decision doc. |
| "Show me how this repository fits together" | map-the-landscape maps the codebase's layers, actors, and flows. |
| "Audit this topic's buried research for opportunities" | paper-opportunity-radar sweeps papers and flags overlooked project ideas. |

## Verification

Confirm two representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tamdogood/builder-essential-skills/main/skills/lead/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tamdogood/builder-essential-skills/main/skills/session-profiler/SKILL.md | head -12
```

session-profiler needs Python 3; after install, point the `SP` wrapper at the Hermes skills directory to profile your sessions.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| orwell-writing | Pass | Pass | Pass |
| write-blog | Pass | Warn | Pass |
| create-marketing-kit | Pass | Pass | Pass |
| validate-market | Pass | Pass | Warn |
| async-learning-teacher | Warn | Pass | Warn |
| make-playbook | Pass | Pass | Pass |
| create-skill | Pass | Pass | Pass |
| run-smoke-tests | Pass | Pass | Warn |
| build-scenario-tests | Pass | Pass | Pass |
| top-one-percent | Pass | Pass | Pass |
| name-your-business | Pass | Pass | Warn |
| map-the-landscape | Pass | Pass | Warn |
| lead | Warn | Warn | Warn |
| code-standards | Pass | Pass | Pass |
| session-profiler | Pass | Pass | Warn |
| paper-opportunity-radar | Pass | Pass | Warn |
| lead-research | Pass | Pass | Warn |
| repo-system-map | Pass | Warn | Warn |

The sample covers all 18 indexed listings: 39 Pass, 15 Warn, and no Fails. lead is the most flagged, with a Warn on all three scanners. Eleven of the eighteen skills carry at least one Warn; the remaining seven pass all three scanners cleanly.

## Limitations

- Snapshot data, verified 2026-12-18: 1,240 combined installs across 18 indexed listings; 234 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- The README's install commands reference `npx skills add tamdogood/skills` and skills.sh/tamdogood/skills, while skills.sh indexes the source as tamdogood/builder-essential-skills; both point at the same repository.
- lead and lead-research require a runtime with native subagent delegation; a runtime without one stops instead of degrading silently.
- session-profiler reads Hermes JSONL transcripts, which can contain prompts, code, file paths, and other sensitive project context; review traces before sharing.
- The installers target Claude Code and Codex directories specifically; other agents need a manual copy into their own skills path.

## Related

- [Boring Marketing Skills - Marketing Operator Suite Setup](/hermes/skills/catalog/boring-marketing-skills-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [Qodex AI Agent Skills - 81 Skill Starter Library](/hermes/skills/catalog/qodex-ai-agent-skills-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill with `--skill lead` when you only want the orchestrator, not the whole suite.
- Restart Claude Code or Codex after installation so the new skills load.
- Let lead write plans only; it never writes code, edits files, or reviews its own work.
- Treat session-profiler cost figures as estimates based on public pricing, not billing records.
- Re-run the installer after adding or changing a skill, since installs copy the folder rather than link it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
