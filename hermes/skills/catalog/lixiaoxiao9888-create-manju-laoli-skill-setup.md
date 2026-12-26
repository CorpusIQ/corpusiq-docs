---
title: "Manju Laoli Skill - AIGC Short-Drama Pipeline Skills"
description: "lixiaoxiao9888-create/manju-laoli-skill: 2.4K combined installs across 14 listings; AIGC short-drama production pipeline skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lixiaoxiao9888-create-manju-laoli-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "aigc short drama", "video generation", "scriptwriting", "seedance"]
---

# Manju Laoli Skill - Setup Guide

**Source:** [lixiaoxiao9888-create/manju-laoli-skill](https://www.skills.sh/lixiaoxiao9888-create/manju-laoli-skill) via skills.sh - 2.4K combined installs across 14 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 4,192 stars, MIT license, `main` branch, last pushed 2026-12-22, one router (short-drama-director) plus ten sd-*-engine sub-skills and a legacy v5.0 listing, 183 files.
**Category:** AIGC short-drama (manga drama) production pipeline (scriptwriting, storyboards, assets, combat scenes, QC and feed-ready prompts)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 33 Pass, 3 Warn, 3 Fail.

The Manju Laoli skill is a V9.0.0 industrial pipeline for AI-generated short dramas, organized as one router skill plus ten sub-skills across four layers. The router, short-drama-director, holds the opening locks, 55 rulebooks, the 7-section feed-prompt assembly and machine QC (C1 to C41), and routes work to the sub-skills. The sub-skills cover scriptwriting, storyboards, asset locking, research, combat scenes, feed-layer gating and final QC, producing prompts that feed Seedance 2.6, 2.5 and 2.0.

The package ships with Python tooling: an 11-item suite self-check, a per-episode brief compiler, a feed gate checker, a mini workbench for image and video output, and a wiki retrieval engine. The upstream documentation is written in Simplified Chinese, and the pipeline is designed for OpenClaw, Coze, Dify, WorkBuddy, Claude Code, Cursor and Codex.

## Installation

`npx skills add lixiaoxiao9888-create/manju-laoli-skill` is the skills.sh listing command; the README carries no skills CLI line (it documents package self-checks and per-stage Python scripts instead):

```bash
npx skills add lixiaoxiao9888-create/manju-laoli-skill
```

After installing, the README documents these entry points: `python run_all_checks.py` for the 11-item suite check, `python short-drama-director/scripts/compile_episode_brief.py --model 2.5 --aspect 16:9 --seam hardcut` to compile a per-episode brief, and `python short-drama-director/scripts/board_studio.py master.md` to open the mini workbench.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| short-drama-director | 272 | The router: opening locks, 55 rulebooks, routing to sub-skills and 7-section feed-prompt assembly. |
| sd-script-engine | 208 | Scriptwriting and novel adaptation through a six-stage writer chain with roundtable review. |
| sd-combat-engine | 205 | Combat scene storyboard prompts: fight ideas, eight-step writing, camera locks and crowd checks. |
| sd-storyboard-engine | 204 | Drama and everyday scene storyboards, storyboard sheets and segment linkage. |
| sd-asset-engine | 204 | Asset locking: extract character, prop and scene lists and produce image prompts plus a wiring sheet. |
| sd-recon-engine | 201 | Benchmark and trend research: pull public data on a reference hit and deliver an intelligence card. |
| sd-qc-engine | 201 | Final QC and continuity: ledgers, transitions, sound design and BGM cue sheets. |
| sd-xuanhuan-engine | 200 | Xuanhuan and xianxia (fantasy cultivation) combat storyboards with a dual physics parameter library. |
| sd-real-engine | 200 | Live-action realistic combat storyboards with an 11-link kinetic chain. |
| sd-feed-engine | 200 | Feed-layer gates, the asset wiring sheet and multi-segment continuity before delivery. |
| sd-decision-engine | 200 | Decision routing: context mapping, emotion anchors and composition guardrails. |
| sd-overseas-engine | 59 | Overseas-market variant of the pipeline (name-derived; no directory in the current tree). |
| sd-jieshuo-engine | 58 | Narration and commentary variant (name-derived; no directory in the current tree). |
| manju-laoli-v5.0 | 1 | Legacy V5.0 listing; no directory in the current tree and no parsed security verdict. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Short-drama video is a chain where every link can silently break: a character drifts between scenes, a generated clip cannot be fed to the model, or a QC check was never run. This package turns that chain into an explicit, machine-checkable pipeline, so a Hermes agent asks the user the five opening-lock questions and then runs the lock, route, mount and check steps internally instead of improvising per project.

The cost discipline matters for builders who pay per generation: nine P0 "burn" red lines fail the script before any model spend, and the pipeline locks the Seedance model version up front. The QC and feed engines close the loop by validating continuity and assembling a feed-ready prompt, so the output is verifiable rather than a best guess.

## Usage

| You say | What happens |
|---|---|
| "Write a short-drama script for me" | The router asks the opening-lock questions, then sd-script-engine drafts the script. |
| "Turn my novel chapter into a drama" | sd-script-engine adapts the source through the six-stage writer chain. |
| "Lock the characters and scenes" | sd-asset-engine extracts the three lists and produces image prompts plus a wiring sheet. |
| "Storyboard the fight scene" | sd-combat-engine or sd-xuanhuan-engine generates combat storyboard prompts. |
| "Check my draft before I render" | sd-feed-engine and sd-qc-engine run the feed gates and C-series machine checks. |
| "Benchmark this hit drama" | sd-recon-engine pulls public data and returns an intelligence card. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lixiaoxiao9888-create/manju-laoli-skill/main/short-drama-director/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lixiaoxiao9888-create/manju-laoli-skill/main/sd-script-engine/SKILL.md | head -8
```

After installing, run `python run_all_checks.py` from the package root to confirm the 11-item suite check passes before the first use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| short-drama-director | Warn | Fail | Fail |
| sd-script-engine | Pass | Pass | Warn |
| sd-combat-engine | Pass | Pass | Pass |
| sd-storyboard-engine | Pass | Pass | Pass |
| sd-asset-engine | Pass | Pass | Pass |
| sd-recon-engine | Pass | Pass | Warn |
| sd-qc-engine | Pass | Pass | Pass |
| sd-xuanhuan-engine | Pass | Pass | Pass |
| sd-real-engine | Pass | Pass | Pass |
| sd-feed-engine | Pass | Pass | Fail |
| sd-decision-engine | Pass | Pass | Pass |
| sd-overseas-engine | Pass | Pass | Pass |
| sd-jieshuo-engine | Pass | Pass | Pass |
| manju-laoli-v5.0 | not parsed | not parsed | not parsed |

The sample covers all 14 indexed listings, with 33 Pass, 3 Warn and 3 Fail across the three scanners. The three Fail cells land in short-drama-director (Socket and Snyk) and sd-feed-engine (Snyk). The manju-laoli-v5.0 listing returned not parsed for all three scanners, so it carries no verdict here.

## Limitations

- Snapshot data, verified 2026-12-25: 2,413 combined installs across 14 indexed listings; 4,192 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- The upstream docs and rulebooks are written in Simplified Chinese; the descriptions here are English summaries.
- Three indexed listings (sd-overseas-engine, sd-jieshuo-engine, manju-laoli-v5.0) have no matching directory in the current tree, so their behavior is inferred from their names only.
- The router skill short-drama-director carries a Gen Agent Trust Hub Warn plus Socket and Snyk Fail, so review it before production use.
- The package produces prompts and wiring sheets, not rendered video; generation runs on an external Seedance account or model provider.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [AnySearch - Real-Time Search Engine Skill](/hermes/skills/catalog/anysearch-skill-setup)
- [Human Strongest Director - Content Direction Skill Setup](/hermes/skills/catalog/human-strongest-director-human-strongest-director-skill-setup)
- [Seedance 2.0 API - AI Video Generation Skill Setup](/hermes/skills/catalog/seedance2-api-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the router ask the opening-lock questions; the locks are a hard gate, not a default you can skip.
- Run the 11-item self-check before the first use so broken rulebook links surface early.
- Lock the Seedance model version up front; the 2.6, 2.5 and 2.0 syntax contracts differ.
- Read the P0 red lines before approving any paid generation; they fail fast to avoid wasted spend.
- Ask for the result, not the skill name; the router picks the sub-skill from the task.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
