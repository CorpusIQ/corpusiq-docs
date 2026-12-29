---
title: "SVG Creator Skill - Illustration and Animation Setup"
description: "upbrew-tech/svg-creator-skill: 0.2K combined installs across 1 listing; production-quality SVG illustrations, characters and animations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/upbrew-tech-svg-creator-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "svg", "illustration", "animation"]
---

# SVG Creator Skill - Setup Guide

**Source:** [upbrew-tech/svg-creator-skill](https://www.skills.sh/upbrew-tech/svg-creator-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 52 stars, Apache-2.0 license, `main` branch, last pushed 2026-07-29, a single skill at the repository root (`SKILL.md`) with a references cookbook and a render script, 10 files.
**Category:** SVG illustration, character and animation generation (render-verify-fix loop)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

The SVG Creator skill guides an agent through a professional illustration workflow: it writes SVG using encoded best practices (gradients, lighting, shadows, character construction), renders to PNG, inspects the result, fixes issues and re-renders, then delivers the verified final SVG. That render-verify-fix loop, typically two to eight iterations, is what separates it from one-shot generation.

The skill covers multi-stop gradients, five-zone lighting, colored shadows, noise texture, character construction (thick rounded lines, circle joint covers, an 8-head proportion system), CSS and SMIL animation, and back-to-front scene composition. It ships a Python render script and an 885-line advanced-techniques cookbook loaded on demand.

## Installation

Copy the skill folder into the agent's skills directory:

```bash
cp -r svg-creator-skill ~/.claude/skills/svg-creator
cp -r svg-creator-skill .claude/skills/svg-creator
```

The GitHub README also shows a Claude Code plugin marketplace command (`/plugin marketplace add YOUR_USERNAME/svg-creator-skill`, with the username as a placeholder) for installing from a fork. It carries no `npx skills add` line; the skills.sh listing command is `npx skills add upbrew-tech/svg-creator-skill`. Rendering needs Python 3.8 or later and CairoSVG or Chromium, auto-installed on first run.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| svg-creator | 199 | Generate production-quality SVG illustrations, characters and animations with a render-verify-fix loop. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

One-shot SVG generation produces flat gradients, misaligned joints and wrong proportions, because the model never sees its own output. This skill closes that gap with a render-verify-fix loop: the agent renders the SVG to PNG, inspects it, fixes issues and re-renders until the result is clean, so a Hermes agent can produce an illustration it has actually looked at.

The encoded craft (five-zone lighting, colored shadows, multi-stop gradients, character construction, reduced-motion accessibility) gives the agent concrete defaults instead of freeform guesses. Progressive loading keeps the cost down: metadata stays in context, SKILL.md loads on trigger, and the 885-line advanced-techniques cookbook loads only for complex work.

## Usage

| You say | What happens |
|---|---|
| "Draw a cat astronaut in space" | Loads svg-creator and iterates through render-verify-fix to a clean SVG. |
| "Make an animated logo" | Applies CSS or SMIL animation with reduced-motion support. |
| "Design a character for my app" | Builds the character with joint covers and an 8-head proportion system. |
| "Render my SVG to check it" | Runs the render script to PNG for visual inspection. |
| "Add a gradient and lighting to this icon" | Applies multi-stop gradients and five-zone lighting. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/upbrew-tech/svg-creator-skill/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| svg-creator | Pass | Pass | Warn |

The single sampled skill carries 2 Pass and 1 Warn (Snyk) across the three scanners, with no Fail verdicts. Only one listing is indexed, so there are no unsampled listings to review.

## Limitations

- Snapshot data, verified 2026-12-29: 199 combined installs across 1 indexed listing; 52 GitHub stars; Apache-2.0; last pushed 2026-07-29. Counts drift over time.
- Rendering requires Python 3.8 or later plus CairoSVG or Chromium for SVG to PNG conversion.
- The skill produces node-based illustrations and animations, not data charts or diagrams.
- The GitHub README install path uses a Claude Code plugin marketplace command with a `YOUR_USERNAME` placeholder and manual folder copies rather than `npx skills add`.
- Character work takes the most iterations (five to eight); icons and logos take one or two.

## Related

- [Teddarific Skills - SVG and Video Setup](/hermes/skills/catalog/teddarific-skills-setup)
- [Vibe Motion Skills - SVG & Motion Renders Setup](/hermes/skills/catalog/vibe-motion-skills-setup)
- [RKnall Claude Skills - SVG Logo & GitLab Stack Setup](/hermes/skills/catalog/rknall-claude-skills-setup)
- [SVG Diagram - House-Style Diagram Skill Setup](/hermes/skills/catalog/bybit-exchange-svg-diagram-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Be specific about subject, pose, setting, style and mood; the skill rewards concrete prompts.
- Expect more iterations for characters (five to eight) than for icons and logos (one or two).
- The render script auto-installs CairoSVG or Chromium on first run; keep Python 3.8 or later available.
- Load the advanced-techniques cookbook only for complex work (filters, materials, animation) to keep context small.
- Reduced-motion is included for accessibility; keep it when shipping animations to the web.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
