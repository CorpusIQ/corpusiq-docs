---
title: "Blueprint - Sketch to 3D House Setup"
description: "nyxera0x/blueprint: 1.4K combined installs across 1 listing; turn a sketch or floor plan into a 3D house built and filmed in Blender."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nyxera0x-blueprint-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "blender", "3d", "architecture"]
---

# Blueprint - Setup Guide

**Source:** [nyxera0x/blueprint](https://www.skills.sh/nyxera0x/blueprint) via skills.sh - 1.4K combined installs across 1 indexed listing; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 570 stars, MIT license, `main` branch, last pushed 2026-11-24, a single SKILL.md at the repo root with `houses/` build scripts, a `kit/` module, `sfx/` sound code and `tools/`, 55 files.
**Category:** Architecture visualization: sketch or floor plan to a 3D Blender house and a build film
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

nyxera0x/blueprint is a single Claude Code skill that turns a pen sketch, a floor plan or a few reference images into a photoreal 3D house, then a film of it building itself. Every footing, post, board, tatami mat, shoji strip and roof panel is its own Blender object written as code, and no 3D file of the house exists: the scene is a Python script that Claude writes, renders, looks at and fixes.

The skill ships three example houses (a courtyard house, a cliff villa and an apartment) built from CC0 Poly Haven materials, plus an in-code sound kit. The README pitches a numbers-first method: the input becomes rooms, walls, openings and furniture in metres before any geometry, stills are rendered next to the references and corrected, and the film opens on the input itself.

## Installation

Install the skill for Claude Code:

```bash
npx skills add Nyxera0x/blueprint -g -a claude-code
```

You also need Blender 4.2 or newer, Python 3 with `pillow` (plus `opencv-python` and `numpy` to read a plan image), and ffmpeg. Fetch the CC0 materials once per house:

```bash
python ~/.claude/skills/blueprint/houses/courtyard/fetch_assets.py
```

Then open Claude Code and type `/blueprint` with your sketch, plan or references.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blueprint | 1,392 | Turn a floor plan, sketch or reference images into a 3D Blender house and a film of it assembling. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Generative architecture tools usually stop at a static image or a hand-built model. Blueprint is interesting because it makes the whole scene a Python program: the agent writes a Blender script where every part is a separate, stage-tagged object, then renders stills against the source references and fixes what differs before filming. A Hermes agent gets a repeatable, code-reviewable path from input to render instead of a black box.

The numbers-first rule matters for correctness: a sketch's dimension labels beat its pixels, so rooms and walls resolve in metres before any geometry exists. That is the kind of constraint that keeps an agent honest about scale instead of producing a pretty but wrong floor plan.

For builders, the constraint that everything fits an 8 GB card (bevels baked before motion blur, scanned plants decimated) makes the skill usable on ordinary hardware rather than a render farm.

## Usage

| You say | What happens |
|---|---|
| "Turn this pen sketch into a 3D house" | Reads the sketch into rooms, walls and openings, then writes the house as a Blender script. |
| "Build an apartment from this brochure plan" | Traces walls from the plan's scale bar and reads doors and furniture on a metre grid. |
| "Make a film of the house building itself" | Renders the assembly film, opening on the input and walking inside. |
| "Match this villa to my reference images" | Renders stills beside the references, lists the differences and fixes them. |
| "Render a courtyard house" | Runs the courtyard example and writes stills and frames to the output folder. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Nyxera0x/blueprint/main/SKILL.md | head -12
```

Before the first run, confirm Blender 4.2 or newer is on PATH (the SKILL.md requires `blender`), along with Python with `pillow` and ffmpeg. Renders land in `$BLUEPRINT_OUT`, which defaults to `./blueprint-out`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blueprint | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings, with 3 Pass, 0 Warn and 0 Fail across the three scanners. The single listing passed all three scanners, and its CC0 materials and MIT code are noted in the README credits.

## Limitations

- Snapshot data, verified 2026-12-26: 1,392 combined installs across 1 indexed listing; 570 GitHub stars; MIT; last pushed 2026-11-24. Counts drift over time.
- Rendering needs Blender 4.2 or newer with an OptiX or CUDA GPU; the README notes 8 GB is enough with the fit-the-card steps.
- Reading a plan image needs `opencv-python` and `numpy`; the counter overlay needs `pillow`.
- The film soundtrack uses an ELEVENLABS_API_KEY for music; without it, only the action sounds are mixed.
- It is a single skill targeting Claude Code, not a multi-skill suite.
- Install uses the Nyxera0x casing; the skills.sh source and URL use lowercase nyxera0x.

## Related

- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [CC Blender Skill - 3D Production for Agents](/hermes/skills/catalog/cc-blender-skill-setup)
- [Blender Skills - MCP Production Pipeline](/hermes/skills/catalog/blender-skills-setup)
- [Blender Agent Studio - Blender 3D Workflow Setup](/hermes/skills/catalog/ifbars-blender-agent-studio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve stills next to the references before authorizing the film render; corrections are cheaper at low resolution.
- Fetch each house's CC0 materials once with its fetch_assets.py so later renders skip the download.
- Pass render options like sample count and resolution after the build script path instead of editing the script.
- Set `$BLUEPRINT_OUT` to a project folder so renders do not pile up in the repo root.
- Read the SKILL.md "Fit the card" section before rendering on a smaller GPU.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
