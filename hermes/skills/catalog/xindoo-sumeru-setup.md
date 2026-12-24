---
title: "Sumeru Writing - Chinese Web Novel Skills Setup"
description: "xindoo/sumeru: 6.7K combined installs across 15 listings; Chinese web-novel writing skills for topic, outline, drafting, review and polish."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xindoo-sumeru-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "novel writing", "web fiction", "chinese content"]
---

# Sumeru Writing - Setup Guide

**Source:** [xindoo/sumeru](https://www.skills.sh/xindoo/sumeru) via skills.sh - 6.7K combined installs across 15 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 265 stars, MIT license, `master` branch, last pushed 2026-10-29, eight `skills/sumeru-*` modules each with SKILL.md plus references and scripts, 44 files.
**Category:** Web-novel writing / long-form fiction (Chinese web fiction, from topic to multi-platform export)
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 43 Pass, 2 Warn, 0 Fail.

Sumeru Writing (xindoo/sumeru) is a Chinese-language skill suite for web-novel creation, positioned as an "AI co-pilot" that drives the full pipeline from topic selection through outline, chapter drafting, logic review, prose polish and multi-platform export. It targets Claude Code and OpenCode and works through natural-language instructions rather than a rigid UI.

The 15 indexed listings split into eight full `sumeru-*` modules (topic, outline, write, review, polish, finalize, deconstruct, worldbuilder) and seven short-name listings (write, worldbuilder, topic, review, polish, outline, final) that have no counterpart directories in the current tree. The suite persists intermediate data under a `.sumeru/` directory and writes final output into the working directory, with deterministic Python scripts for chapter planning, word counting, timeline validation and platform export.

## Installation

Install the skills from the skills.sh listing:

```bash
npx skills add xindoo/sumeru
```

The README drives each stage with slash commands. The full workflow starts with `/sumeru-worldbuilder <genre> "<idea>"`, and individual stages run as `/sumeru-topic`, `/sumeru-outline`, `/sumeru-write`, `/sumeru-review`, `/sumeru-polish`, `/sumeru-finalize` and `/sumeru-deconstruct`. Deterministic helper scripts ship alongside the skills, for example `python3 skills/sumeru-outline/scripts/plan-chapters.py --total-words 1000000 --chapter-words 3000 --volumes 5`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sumeru-polish | 961 | Polish novel prose at light, medium or deep levels; adjust style, tighten pacing, strengthen hooks and dialogue with automatic backup. |
| sumeru-outline | 952 | Design the novel outline, worldbuilding and character profiles, then generate chapter-by-chapter detail outlines with naming compliance checks. |
| sumeru-write | 950 | Write single or batch novel chapters; continue, rewrite and expand content driven by the chapter outlines. |
| sumeru-review | 940 | Review novel logic and plot; check timeline consistency, character OOC, foreshadowing and word count, then auto-fix issues. |
| sumeru-topic | 935 | Plan web-novel topics; generate three to five differentiated premises with hooks, selling points and feasibility scoring. |
| sumeru-worldbuilder | 928 | Orchestrate the whole workflow end to end, from topic through outline, writing, review, polish and export. |
| sumeru-finalize | 920 | Final-check and export a finished novel; proofread, scan sensitive content and export md, txt, html and epub per platform. |
| sumeru-deconstruct | 96 | Deconstruct a hit web novel for structure and hooks; output a beat curve, foreshadowing ledger and originality-checked template. |
| write | 1 | Short-name index listing; no counterpart directory in the current tree. |
| worldbuilder | 1 | Short-name index listing; no counterpart directory in the current tree. |
| topic | 1 | Short-name index listing; no counterpart directory in the current tree. |
| review | 1 | Short-name index listing; no counterpart directory in the current tree. |
| polish | 1 | Short-name index listing; no counterpart directory in the current tree. |
| outline | 1 | Short-name index listing; no counterpart directory in the current tree. |
| final | 1 | Short-name index listing; no counterpart directory in the current tree. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Long-form fiction is a long-horizon task where the agent must hold characters, timelines and foreshadowing consistent across dozens of chapters. This suite encodes that discipline as a pipeline, so a builder does not have to hand-roll the bookkeeping for every new writing product.

The stage-gate design is the transferable idea: each phase has executable acceptance conditions, and the review stage validates the timeline with a script rather than trusting the model's memory. That pattern ports directly to any agentic workflow that produces long documents.

Deterministic scripts handle chapter planning, word counting, timeline validation and export, which keeps the model from doing arithmetic on text length. The deconstruct skill also enforces an originality check, so structural analysis does not slide into copying source text.

For builders shipping Chinese-language content products, the suite is a working reference for how to structure a writing agent that both markets (topic selection) and polishes (style) its output.

## Usage

| You say | What happens |
|---|---|
| "Write me a fantasy web novel about a reborn tycoon" | Loads sumeru-worldbuilder and walks the full topic-to-export flow, pausing at each stage gate. |
| "Give me three story ideas for a cultivation novel" | Loads sumeru-topic and produces differentiated premises with hooks and feasibility scores. |
| "Outline a 20-chapter mystery novel" | Loads sumeru-outline and generates the worldbuilding, character cards and chapter detail outline. |
| "Write chapter 3 of my novel" | Loads sumeru-write and drafts the chapter against the outline and golden rhythm structure. |
| "Check my novel for plot holes and timeline errors" | Loads sumeru-review and runs the three-stage global, per-chapter and fix pass. |
| "Polish this chapter and tighten the pacing" | Loads sumeru-polish and rewrites at the requested level, backing up the original first. |
| "Export my finished novel for Qidian" | Loads sumeru-finalize and produces platform-formatted files after proofreading and content checks. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xindoo/sumeru/master/skills/sumeru-write/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/xindoo/sumeru/master/skills/sumeru-worldbuilder/SKILL.md | head -20
```

After installing, run a deterministic script such as `python3 skills/sumeru-outline/scripts/plan-chapters.py --validate` to confirm the tooling works, then read a module's SKILL.md frontmatter to confirm the trigger wording before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sumeru-polish | Pass | Pass | Pass |
| sumeru-outline | Pass | Pass | Pass |
| sumeru-write | Pass | Pass | Pass |
| sumeru-review | Pass | Pass | Pass |
| sumeru-topic | Pass | Pass | Pass |
| sumeru-worldbuilder | Pass | Pass | Pass |
| sumeru-finalize | Pass | Pass | Pass |
| sumeru-deconstruct | Pass | Pass | Pass |
| write | Pass | Pass | Pass |
| worldbuilder | Pass | Warn | Pass |
| topic | Pass | Pass | Warn |
| review | Pass | Pass | Pass |
| polish | Pass | Pass | Pass |
| outline | Pass | Pass | Pass |
| final | Pass | Pass | Pass |

The sample covers all 15 indexed listings. Every skill passes Gen Agent Trust Hub and Snyk; the only flags are two Socket/Snyk warnings (worldbuilder and topic), with zero failures. These are prompt-and-script skills over a local Python toolchain, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 6,689 combined installs across 15 indexed listings; 265 GitHub stars; MIT; last pushed 2026-10-29. Counts drift over time.
- The interface, README and skill descriptions are written in Chinese; the trigger phrases and generated output are Chinese-language oriented.
- Seven short-name listings (write, worldbuilder, topic, review, polish, outline, final) have no matching directories in the current tree and are not documented beyond the eight `sumeru-*` modules.
- Batch generation uses sub-agents with a cap of three chapters per agent; large jobs need that parallelism budget.
- The review and polish skills modify the `chapters/` directory in place and back up to `.sumeru/write/original/` before each change.

## Related

- [LLM Council - Five Advisor Decision Skill Setup](/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup)
- [Genjutsu - Front-End Craft Skills for Agents](/hermes/skills/catalog/genjutsu-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `/sumeru-worldbuilder` to run the whole flow, then drop into individual stages only when you need one piece.
- Let the deterministic scripts compute chapter counts and word totals instead of asking the model to estimate.
- Run sumeru-review before sumeru-polish so logic fixes land before prose polish.
- Keep the working directory clean: intermediate state lives in `.sumeru/` and survives restarts for resume.
- Read each module's SKILL.md frontmatter to learn the trigger wording that loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
