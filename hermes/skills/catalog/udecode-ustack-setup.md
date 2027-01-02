---
title: "ustack - Agent Engineering Skills Suite Setup"
description: "udecode/ustack: 1.4K combined installs across 41 listings; shared agent skills for test-driven engineering, pstack workflows, audits and cleanup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/udecode-ustack-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "engineering", "pstack", "tdd", "audit"]
---

# ustack - Setup Guide

**Source:** [udecode/ustack](https://www.skills.sh/udecode/ustack) via skills.sh - 1.4K combined installs across 41 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 1,170 stars, no LICENSE file, `main` branch, last pushed 2027-01-01, one skill per folder under `skills/` (SKILL.md plus scripts and references) with SKILLS.md and upstream-skills.json at the root, 194 files.
**Category:** Agent engineering and workflow (test-driven development, pstack setup and sync, audits, cleanup, video clips and transcripts)
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 48 Pass, 7 Warn, 5 Fail.

ustack is a shared skills suite from udecode that complements the pstack plugin. The README frames it as the skills pstack does not cover: check and test audits, skill and override audits, video clips and transcripts, and pstack setup and sync. The core engineering method, including tdd and the review flow, lives in the pstack plugin itself and is not vendored here.

The index outruns the tree. skills.sh lists 41 listings, but 24 of them have no matching folder under `skills/` and are documented instead through `SKILLS.md` and `upstream-skills.json`; their source is not copied into this repository. The remaining 17 listings map to real skill folders; two further folders in the tree (launch-film and sota) are present but not indexed. The 20 sampled security verdicts cover the top of the install list; the tail listings are unreviewed.

## Installation

Install a skill with the Skills CLI, naming the skill and each agent:

```bash
npx skills add udecode/ustack --skill check-audit --agent codex claude-code
```

Project scope is the default; use `--global` only for a user-wide install. For repository development, the README also documents `scripts/validate-skills` and `node scripts/build-workflow.mjs`, which check frontmatter, size budgets and every test file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tdd | 237 | A pstack-plugin method named in the README among the principle skills; ustack does not vendor it. |
| debug | 192 | A pstack-plugin method not vendored in this repository. |
| autogoal | 116 | A pstack-plugin method not vendored in this repository. |
| video-transcripts | 115 | Extract one-frame-per-second stills and speech audio from a video, transcribe them, and verify the transcript against the frames. |
| orchestrator | 97 | A pstack-plugin method not vendored in this repository. |
| sync-pstack | 75 | Set up pstack in a project and keep projects on one pinned tag and a shared AGENTS.md overrides block. |
| cleanup | 59 | Audit disk usage and remove idle git worktrees, Next.js caches, test databases and unused Bun, npx, uv and Docker caches. |
| plan-page | 53 | A pstack-plugin method not vendored in this repository. |
| chips | 52 | A pstack-plugin method not vendored in this repository. |
| resolve-pr-feedback | 48 | A pstack-plugin method not vendored in this repository. |
| test-audit | 30 | Test-pruning audit; the README notes its core is adapted from openclaw, and no matching folder is vendored here. |
| changelog | 23 | A pstack-plugin method not vendored in this repository. |
| agent-native-reviewer | 23 | A pstack-plugin method not vendored in this repository. |
| skill-audit | 22 | Audit custom skills, playbooks, AGENTS.md rules and pstack overrides for drift, overlap, dead routes and size bloat. |
| hard-cut | 22 | A pstack-plugin method not vendored in this repository. |
| dig | 21 | A pstack-plugin method not vendored in this repository. |

The remaining 25 indexed listings range from 1 to 19 installs.

## Why This Matters for Hermes Agents

ustack is a curated set of operational skills that assume a larger method (the pstack plugin) for the core engineering loop. For a Hermes agent, the concrete value is the vendored subset: cleanup reclaims disk, skill-audit keeps the skill catalog itself honest, sync-pstack keeps projects pinned and consistent, and video-transcripts turns a video into verifiable stills plus a transcript. The audit and cleanup skills ship their own tests, so an agent can run them and confirm behavior instead of trusting a description. The main lesson for builders is the drift itself: a listing can carry an install count without a matching folder in the repository, so verify what is actually installable before wiring a workflow around it.

## Usage

| You say | What happens |
|---|---|
| "Clean up my disk and idle worktrees" | Loads cleanup and removes unused caches, worktrees and test databases while keeping active checkouts. |
| "Audit my skills and AGENTS.md for drift" | Loads skill-audit and reports overlap, dead routes, size bloat and prose that should route to pstack:no-prose. |
| "Set up pstack in this repo" | Loads sync-pstack and pins the project to one plugin tag with a shared AGENTS.md overrides block. |
| "Transcribe this clip and verify it" | Loads video-transcripts, extracts per-second stills and speech audio, transcribes, then checks the transcript against the frames. |
| "Record a demo clip" | Loads clip and records, checks and renders a demo clip or before-and-after images for a bug repro or post. |
| "Start an independent work thread" | Loads start and launches a standalone top-level T3 Code worktree thread for the task. |

## Verification

Confirm two vendored skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/udecode/ustack/main/skills/cleanup/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/udecode/ustack/main/skills/sync-pstack/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tdd | Pass | Pass | Pass |
| debug | Pass | Pass | Pass |
| autogoal | Pass | Pass | Pass |
| video-transcripts | Pass | Pass | Fail |
| orchestrator | Pass | Pass | Warn |
| sync-pstack | Pass | Pass | Warn |
| cleanup | Pass | Pass | Fail |
| plan-page | Pass | Pass | Fail |
| chips | Pass | Pass | Fail |
| resolve-pr-feedback | Pass | Pass | Warn |
| test-audit | Pass | Pass | Warn |
| changelog | Pass | Pass | Pass |
| agent-native-reviewer | Pass | Pass | Pass |
| skill-audit | Pass | Pass | Warn |
| hard-cut | Pass | Pass | Pass |
| dig | Warn | Pass | Warn |
| walkthrough | Pass | Pass | Pass |
| sync-vision | Pass | Pass | Pass |
| start | Pass | Pass | Pass |
| clip | Pass | Pass | Fail |

The sample covers 20 of 41 indexed listings, with 48 Pass, 7 Warn and 5 Fail across the three scanners. The five Fail cells land in video-transcripts, cleanup, plan-page, chips and clip, all in the Snyk column; dig carries the lone Gen Agent Trust Hub Warn. The other 21 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 1,398 combined installs across 41 indexed listings; 1,170 GitHub stars; no LICENSE file; last pushed 2027-01-01. Counts drift over time.
- The index outruns the tree: 24 of 41 indexed listings have no matching `skills/` folder and are not vendored here, so they cannot be installed from this repository.
- The repository ships no LICENSE file, so treat the source as all-rights-reserved until the publisher states terms.
- The core engineering method (tdd and the review flow) lives in the pstack plugin, not in this suite; installing ustack alone does not supply it.
- Only 20 of 41 listings carry a sampled security verdict; the tail is unreviewed here.

## Related

- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup)
- [Atelier - Spec-Driven Agent Skills Setup](/hermes/skills/catalog/martinffx-atelier-setup)
- [Agent Teams Lite - Spec-Driven Development Skills Setup](/hermes/skills/catalog/gentleman-programming-agent-teams-lite-setup)
- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` and name the agents; project scope is the default.
- Run `scripts/validate-skills` before trusting a fork of this repository; it checks frontmatter, size budgets and every test file.
- For the non-vendored pstack methods, install the pstack plugin itself rather than expecting ustack to carry them.
- Use cleanup's daily scan before a long build session; stale caches and idle worktrees are the usual disk hogs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
