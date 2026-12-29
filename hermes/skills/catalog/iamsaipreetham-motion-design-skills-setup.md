---
title: "Iamsaipreetham Motion Design - Five Animation Styles Setup"
description: "iamsaipreetham/motion-design-skills: 1.5K combined installs across 5 listings; five animation-style Claude skills that render MP4s from an idea."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iamsaipreetham-motion-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "motion design", "animation", "video"]
---

# Iamsaipreetham Motion Design - Setup Guide

**Source:** [iamsaipreetham/motion-design-skills](https://www.skills.sh/iamsaipreetham/motion-design-skills) via skills.sh - 1.5K combined installs across 5 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 42 stars, MIT license, `main` branch, last pushed 2026-12-26, one self-contained SKILL.md per top-level folder plus an `examples/` directory of MP4 and GIF outputs, 17 files.
**Category:** Motion design and animation (3D toy characters, kinetic type, hand-drawn cartoons, system diagrams, data story charts)
**Quality Tier:** 🟢 Green. 5 of 5 sampled skills, 3 scanners each: 15 Pass, 0 Warn, 0 Fail.

iamsaipreetham/motion-design-skills turns five animation styles into single self-contained Claude skills. Pick a look, describe the idea, and the agent builds the video in code and renders an MP4, vertical or horizontal. The five styles are 3D toy characters, kinetic typography, hand-drawn cartoons, system diagrams and data story charts.

Each skill is one SKILL.md that works copied into a skills folder, or pasted straight into a chat. Every example in the repository is the same 15-second story, a tiny robot learns to fly, made from one skill each.

## Installation

The README installs by cloning the repository and copying skill folders into the Claude Code skills directory. The skills.sh listing command is:

```bash
npx skills add iamsaipreetham/motion-design-skills
```

Install from source instead:

```bash
git clone https://github.com/iamsaipreetham/motion-design-skills.git
cp -r motion-design-skills/3d-toy-character motion-design-skills/kinetic-typography motion-design-skills/hand-drawn-cartoon motion-design-skills/system-diagram-animation motion-design-skills/data-story-charts ~/.claude/skills/
```

Requirements: Node.js 22+, FFmpeg, and HyperFrames run through `npx` (check with `npx hyperframes doctor`). Blender is optional for the high-end 3D route. Rendering runs locally in a headless browser with no GPU required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hand-drawn-cartoon | 421 | Storybook cartoons with boiling ink lines, paper grain and crayon hatching, built in SVG and GSAP. |
| 3d-toy-character | 358 | Soft vinyl-toy 3D characters with studio lighting and squash-and-stretch acting in Three.js. |
| kinetic-typography | 329 | Big words that slam, stack and stretch on the beat, with colour flips. |
| data-story-charts | 303 | Animated charts that carry the argument: lines that draw, counters that tick, axes that rescale. |
| system-diagram-animation | 56 | Architecture and flow diagrams that build node by node, with data packets along the edges. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Motion graphics are easy to ask for and hard to do well, and the failure modes are measurable: flat fades, generic captions, renders nobody checked. These five skills package the craft as task-scoped prompts a Hermes agent picks per job, so a video comes out with the right style rules, timing caps and failure modes handled instead of invented per project.

Every skill carries the same twelve sections, including a motion discipline, a self-critique loop and a poster frame baked in as the thumbnail. That structure matters for builders who want a repeatable, postable result, not a test render. Because every frame is computed from time, renders are reproducible, which helps when a revision needs only a changed brief, not a full re-shoot.

## Usage

| You say | What happens |
|---|---|
| "Make a 15-second vertical video explaining how a CDN works" | Loads system-diagram-animation and builds the request flow node by node. |
| "Turn these stats into a short video" | Loads data-story-charts and animates the trend with drawing lines and a ticking counter. |
| "Animate a storybook cartoon for my brand" | Loads hand-drawn-cartoon with boiling ink lines and paper grain. |
| "Make a punchy kinetic-type ad" | Loads kinetic-typography and slams the words on the beat. |
| "Give me a friendly 3D mascot" | Loads 3d-toy-character with soft studio lighting and contact shadows. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iamsaipreetham/motion-design-skills/main/hand-drawn-cartoon/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/iamsaipreetham/motion-design-skills/main/system-diagram-animation/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory. Each SKILL.md is self-contained, so you can also read it directly to review the options and defaults before rendering.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hand-drawn-cartoon | Pass | Pass | Pass |
| 3d-toy-character | Pass | Pass | Pass |
| kinetic-typography | Pass | Pass | Pass |
| data-story-charts | Pass | Pass | Pass |
| system-diagram-animation | Pass | Pass | Pass |

The sample covers 5 of 5 indexed listings, with 15 Pass, 0 Warn and 0 Fail across the three scanners. Every sampled skill clears all three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 1,467 combined installs across 5 indexed listings; 42 GitHub stars; MIT; last pushed 2026-12-26. Counts drift over time.
- Rendering needs Node.js 22+, FFmpeg and HyperFrames; the high-end 3D route optionally uses Blender.
- The skills render to a video file in a headless browser, not a live preview, so each iteration produces a new MP4.
- Each skill is a single self-contained SKILL.md with no shared helper packages between them.
- The repository contains no third-party video, footage or artwork; it only links to the example assets.

## Related

- [Motion Design Skills - Five Animation Styles Setup](/hermes/skills/catalog/phantomtonyt-motion-design-skills-setup)
- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy a single skill folder rather than all five; each one is self-contained.
- Paste a SKILL.md into the chat when not using Claude Code; it works without an install.
- Check the render setup with `npx hyperframes doctor` before the first video.
- Approve a storyboard or still before a full render to keep the spend predictable.
- Every frame is computed from time, so a revised brief re-renders the same video deterministically.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
