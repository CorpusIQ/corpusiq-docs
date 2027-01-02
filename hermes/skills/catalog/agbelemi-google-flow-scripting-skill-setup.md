---
title: "Google Flow Scripting Skill - Setup Guide"
description: "agbelemi/google-flow-scripting-skill: 0.2K combined installs across 1 listing; Google Flow and Veo prompting for character-consistent AI video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agbelemi-google-flow-scripting-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "google flow", "veo", "storyboarding"]
---

# Google Flow Scripting Skill - Setup Guide

**Source:** [agbelemi/google-flow-scripting-skill](https://www.skills.sh/agbelemi/google-flow-scripting-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 93 stars, MIT license, `main` branch, last pushed 2026-07-29, a root `SKILL.md` plus `core/`, `formats/` and `reference/` specialist files, 106 files.
**Category:** AI video prompting (Google Flow, Veo character consistency and storyboarding)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

agbelemi/google-flow-scripting-skill is an open-source Google Flow and Veo 3.1 prompting workflow for character-consistent AI video. The google-flow-scripting skill turns continuity into an explicit production system with canonical reference handles, storyboard contact sheets and mechanical prompt validation.

It is an unofficial workflow and is not affiliated with Google. The repository ships a cross-platform Python installer, a prompt validator, and specialist files for story architecture, asset management, storyboard direction and continuity auditing.

## Installation

The README installs through a Python installer rather than the skills CLI. Clone, verify, then install into a target tool:

```bash
git clone https://github.com/agbelemi/google-flow-scripting-skill.git
cd google-flow-scripting-skill
python scripts/verify_package.py .
python tests/run_tests.py
python scripts/install.py --tool cursor
```

Supported installer targets are claude-code, cursor, windsurf and generic. Bash and PowerShell launchers are also included. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add agbelemi/google-flow-scripting-skill`. You can also use it without installation by opening SKILL.md in an assistant or pasting `reference/PLAYBOOK.md` into the conversation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-flow-scripting | 178 | Produce character-consistent, multi-scene AI video with Google Flow and Veo 3.1 through reference handles, storyboard contact sheets and pre-generation validation. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Independent AI video generations have no implicit memory: faces drift, clothing changes, sets rearrange and clips fail to join. This skill makes continuity an explicit system a Hermes agent can follow, with canonical reference handles, cast and environment inventories, and model-specific reference allocation.

The validator is the mechanical safety net: it checks vague backward references, text-bleed tokens, canonical handles, storyboard panel order and duration compatibility before any generation is paid for. That shifts the failure cost from a wasted render to a cheap validation error.

## Usage

| You say | What happens |
|---|---|
| "Keep this character consistent across all scenes" | The agent assigns a canonical reference handle and carries it through asset records and prompts. |
| "Generate a storyboard contact sheet for this script" | The agent emits a storyboard prompt that commands image generation and declares panel count and layout. |
| "Validate my video script before I generate" | The agent runs the validator against surface, model, mode and duration and reports issues. |
| "Plan a 10 second scene with Veo" | The agent picks the supported segment length and the four-panel 2x2 contact sheet. |
| "Check my install for updates" | The agent runs the checksum-verified updater and refuses a silent replacement. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/agbelemi/google-flow-scripting-skill/main/SKILL.md | head -8
```

After installing, run `python scripts/verify_package.py .` and `python tests/run_tests.py` to confirm the package is intact, then read SKILL.md for the production profile (surface, model, mode, segment length, aspect ratio).

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-flow-scripting | Pass | Pass | Warn |

The single listing carries Pass on Gen Agent Trust Hub and Socket and Warn on Snyk. The skill's own installer is checksum-verified and refuses silent replacement, but check the skills.sh security page for the specific finding before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 178 combined installs across 1 indexed listing; 93 GitHub stars; MIT; last pushed 2026-07-29. Counts drift over time.
- The workflow is unofficial and is not affiliated with Google; it documents an interface that can change.
- Segment lengths and capabilities differ by surface and model, so the active interface must be re-confirmed before each project.
- The validator catches mechanical issues but does not replace visual review or continuity judgment.
- The package enforces its own prompt style rules (including rejecting em dashes), which may not match every team's writing habits.

## Related

- [SeaArt Skills - Image and Video Prompt Planning Setup](/hermes/skills/catalog/seaartpublic-skills-setup)
- [AI Storyboard - Film Storyboarding Agent Skills Setup](/hermes/skills/catalog/rainlib-ai-storyboard-setup)
- [Higgsfield Skills - AI Film Production Setup](/hermes/skills/catalog/mojomast-open-higgsfield-skills-setup)
- [Onetake - Motion Films Without Cuts Setup](/hermes/skills/catalog/feitangyuan-onetake-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every project with the production profile (surface, model, mode, segment length, aspect ratio) before writing timed scenes.
- Run the validator before generation; a validation error is cheaper than a wasted render.
- Reuse the same canonical handle in asset records, operator notes and prompts so the auditor can trace continuity.
- Confirm the active interface from `reference/FLOW-FEATURES.md`, since capabilities change between releases.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
