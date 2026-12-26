---
title: "Sakuga VFX Skills - Anime UI Controls Setup"
description: "finktheartist/sakuga-vfx: 0.3K combined installs across 1 listing; a UI skill for building controls that react like anime with no dependencies."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/finktheartist-sakuga-vfx-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "ui animation", "custom elements", "motion"]
---

# Sakuga VFX Skills - Setup Guide

**Source:** [finktheartist/sakuga-vfx](https://www.skills.sh/finktheartist/sakuga-vfx) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 1,733 stars, MIT license, `main` branch, last pushed 2026-12-25, one skill at `skills/sakuga-vfx/SKILL.md` plus 30 standalone component folders at the repo root, 136 files.
**Category:** UI animation and custom elements (anime-style reactive controls, one file per component, no dependencies)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

sakuga-vfx is a single skill (plus 31 standalone components) that makes ordinary UI controls react like anime: springs with squash and overshoot, drawn smoke, impact bursts, slashes, splashes and 38 traced manga sound-effect words. Each component is one file with no dependencies and no build step, MIT licensed.

The skill is the workflow the set was made by: it teaches an agent to build a control from beats the way a key animator would, check it frame by frame, and re-theme with CSS variables instead of editing effects.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add finktheartist/sakuga-vfx
```

The 30 standalone components install separately with the shadcn CLI, which places each file in public/sakuga-vfx/:

```bash
npx shadcn add finktheartist/sakuga-vfx/dial
```

Or copy a component file into the project by hand and load it with a plain script tag. To run the gallery locally, serve the repo root with python3 -m http.server 8000.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sakuga-vfx | 321 | Build, change or wire in a UI control that reacts like anime (springs, drawn smoke, bursts, slashes and manga lettering) with the Sakuga VFX core. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Motion is easy to ask for and hard to get right, and the failure modes are specific: opacity fades instead of shrinking, gradients instead of flat tones, idle animation on an element that should be plain at rest. This skill encodes the corrections an experienced animator makes, so a Hermes agent adds motion that reads as crafted rather than generic.

The beat-first workflow also makes the work verifiable: an agent writes the anticipation, hit, follow-through and settle before coding, then steps the result frame by frame with look.mjs instead of calling a running component "done" because it did not error.

## Usage

| You say | What happens |
|---|---|
| "Add an anime-style confirm button" | Loads sakuga-vfx and wires in a control that squashes, overshoots and bursts on press. |
| "Change how my toggle reacts" | Loads sakuga-vfx and adjusts the spring and effect beats, then re-checks frame by frame. |
| "Re-theme the controls to my brand" | Sets the --sk-* CSS variables instead of editing the effects. |
| "Make a new control in the same style" | Loads sakuga-vfx and follows the beat-first workflow, drawing in-betweens before coding. |
| "Wire an existing component into my app" | Loads the file with a plain script tag and uses the custom element. |
| "Check my animation before shipping" | Runs look.mjs to step the reaction to chosen moments and read each frame. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/finktheartist/sakuga-vfx/main/skills/sakuga-vfx/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the four decisions to make before animating.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sakuga-vfx | Pass | Pass | Pass |

The sample covers the single indexed listing with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-26: 321 combined installs across 1 indexed listing; 1,733 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- The effects canvas sits on top of everything at the highest z-index and ignores the pointer.
- Effects drawn behind a control can be clipped by an ancestor with overflow: hidden.
- Reduced motion turns every effect off; the springs and state changes stay.
- Components ship as single files with no build step, but the local gallery needs an HTTP server to serve the folder.

## Related

- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup)
- [Animate UI - Animated Components Setup](/hermes/skills/catalog/imskyleen-animate-ui-setup)
- [beUI Skills - Animated Component Library Setup](/hermes/skills/catalog/starc007-ui-components-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the "Copy a prompt for your agent" button in the gallery to point an agent at the real component file.
- Read llms.txt to see every component file and what it does.
- Step the animation frame by frame with look.mjs before you call it done.
- Re-theme with the --sk-* CSS variables; never edit the effects to restyle someone else's component.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
