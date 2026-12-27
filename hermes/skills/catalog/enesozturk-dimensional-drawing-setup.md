---
title: "Dimensional Drawing - Apple-Style Component Drawing Setup"
description: "enesozturk/dimensional-drawing: 3.3K combined installs across 2 listings; Apple-style dimensional drawings of UI components and a motion skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/enesozturk-dimensional-drawing-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "dimensional drawing", "ui design", "spec sheets"]
---

# Dimensional Drawing - Setup Guide

**Source:** [enesozturk/dimensional-drawing](https://www.skills.sh/enesozturk/dimensional-drawing) via skills.sh - 3.3K combined installs across 2 indexed listings; first seen Dec 26, 2026 (evening sweep)

**GitHub:** 2,563 stars, MIT license, `main` branch, last pushed 2026-10-24, two skills under `skills/` (`skills/dimensional-drawing/SKILL.md` and `skills/dimensional-drawing-motion/SKILL.md`, with examples, templates and adapters), 18 files.

**Category:** UI and product technical drawings (Apple-style dimensional drawings and motion films)

**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

enesozturk/dimensional-drawing teaches an agent to draw any UI component or physical product the way Apple publishes accessory dimensional drawings: one dense monochrome sheet with a title block, plan view, exploded layers and variable-based dimensions. Copy and content are left out on purpose, so the drawing stays true when the text changes. House rules keep it grays-only, architecture-not-content, and never invent values: unknowns stay marked as TBD.

A second skill, dimensional-drawing-motion, turns a finished sheet into a short Apple-style motion film where lines draw themselves in and layers lift into an exploded view. It ships a headless Playwright plus ffmpeg renderer for agents that do not run Claude's Motion artifact.

## Installation

Install both skills with the skills CLI, or copy them into the Claude Code skills directory:

```bash
git clone https://github.com/enesozturk/dimensional-drawing
cp -r dimensional-drawing/skills/* ~/.claude/skills/
```

```bash
npx skills add enesozturk/dimensional-drawing
```

For claude.ai or Claude desktop, zip a skill folder (for example `skills/dimensional-drawing`) and add it under Settings, Capabilities, Skills. The headless motion renderer needs Node 18+ and ffmpeg: run `npm install` inside `skills/dimensional-drawing-motion/adapters/headless`, then `node render.mjs` with the scene and stylesheet templates.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dimensional-drawing | 1,768 | One-page Apple-style monochrome drawing of a component or product with title block, plan view, exploded layers and variable-based dimensions. |
| dimensional-drawing-motion | 1,536 | Turn a finished sheet into a short motion film where lines draw in, the camera pulls back and layers lift into an exploded view. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

A spec sheet is the one artifact a design handoff actually hinges on, and it is easy to get subtly wrong: invented padding values, missing radii, layers that drift. This skill encodes the craft as a repeatable format, so a Hermes agent emits a measured, labeled drawing instead of improvising one per job. Because dimensions are variables rather than hardcoded numbers, the sheet stays consistent when a value changes.

The motion skill adds a second, harder deliverable: a short film that draws the sheet itself. It runs as a pure function of time, so the same scene renders with Claude's Motion artifact or through the headless renderer when Claude is not in the loop. For builders who want spec-sheet animations without locking into one agent runtime, that is the useful part.

## Usage

| You say | What happens |
|---|---|
| "Make a dimensional drawing of the Card component in src/components/Card.tsx" | Loads dimensional-drawing and produces a title block plus one dense sheet with plan view, exploded layers and variable tables. |
| "Draw the anatomy of our settings dialog, same style as the examples" | Produces a dialog sheet with fixed width, scrim, viewport placement, header controls and footer actions. |
| "Animate this drawing" | Loads dimensional-drawing-motion and builds a motion film of the sheet drawing itself, exported as MP4. |
| "Do a spec sheet for this thermos" | Draws a physical product with third-angle views in millimeters from published specs only. |
| "Run the animation without Claude" | Renders the same scene headlessly with Playwright plus ffmpeg from the adapters directory. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/enesozturk/dimensional-drawing/main/skills/dimensional-drawing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/enesozturk/dimensional-drawing/main/skills/dimensional-drawing-motion/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dimensional-drawing | Pass | Pass | Warn |
| dimensional-drawing-motion | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both skills pass Gen Agent Trust Hub and Socket, with a Warn from Snyk each; there are no Fails in the sample.

## Limitations

- Snapshot data, verified 2026-12-26: 3,304 combined installs across 2 indexed listings; 2,563 GitHub stars; MIT; last pushed 2026-10-24. Counts drift over time.
- The motion skill is tuned for Claude's Motion artifact; the headless renderer is tested with Playwright (Chromium) and ffmpeg only, and other animation libraries are not tested.
- The drawing style is deliberately monochrome and unbranded, so it will not produce colored marketing visuals.
- Headless rendering needs Node 18+ and ffmpeg installed locally.

## Related

- [Apple Design Skill - HIG Review Across Frameworks](/hermes/skills/catalog/apple-design-skill-setup)
- [Apple Design Skills - Apple-Grade UI Skill Family Setup](/hermes/skills/catalog/s1gmamale1-apple-design-skills-setup)
- [Batu Skills - UI Craft and Motion for Web Apps Setup](/hermes/skills/catalog/batuhankarasakal-skills-setup)
- [Animation Skills - 3D Particles and Isometric Icons Setup](/hermes/skills/catalog/kelvinkn17-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point the skill at a source (a repo file, a Storybook story, a URL or a screenshot) so the drawing measures the real thing.
- Ask for the result, not the skill name: the agent picks the right skill from its description.
- Pair the two skills in order: draw the sheet first, then animate the finished sheet.
- Keep unknowns honest; the skill marks unresolved values as TBD rather than inventing them.
- For physical products, feed it published specs only, since the skill will not guess measurements.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
