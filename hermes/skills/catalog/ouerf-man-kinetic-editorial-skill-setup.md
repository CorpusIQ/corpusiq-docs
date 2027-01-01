---
title: "Kinetic Editorial Skill - Word-by-Word Caption Reels Setup"
description: "ouerf-man/kinetic-editorial-skill: 0.3K combined installs across 1 listing; word-by-word kinetic caption reels built with HyperFrames and Three.js."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ouerf-man-kinetic-editorial-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video", "hyperframes", "three.js"]
---

# Kinetic Editorial Skill - Setup Guide

**Source:** [ouerf-man/kinetic-editorial-skill](https://www.skills.sh/ouerf-man/kinetic-editorial-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 26 stars, no LICENSE file, `main` branch, last pushed 2026-09-29, a single SKILL.md at the repository root with references/ and scripts/, 13 files.
**Category:** Video generation (kinetic caption reels built with HyperFrames and Three.js)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

This Claude Code skill turns a topic, script or voiceover into a vertical 9:16 kinetic editorial reel. Every spoken word appears on screen as it is said, with one red keyword per line and a literal hero object for each phrase. Scenes alternate between warm cream paper and black glow, with slam hits, camera pushes and sound effects, built on HyperFrames and Three.js.

The skill runs a five-step flow: intake, storyboard, preparation, build, then verify and preview. It asks for the topic, voiceover, transcript, edit speed, assets and sound; writes a frame-by-frame storyboard that must be approved before building; then prepares assets and word timings with bundled scripts before one HyperFrames composition is built.

## Installation

The README installs the skill by cloning it into a skills folder, and it carries no npx skills add line. As a skills.sh listing, the skill installs with:

```bash
npx skills add ouerf-man/kinetic-editorial-skill
```

Clone it directly instead:

```bash
git clone https://github.com/ouerf-man/kinetic-editorial-reel .claude/skills/kinetic-editorial-reel
```

Requirements: the HyperFrames skills via `npx hyperframes skills update general-video`, Node.js, ffmpeg, and Python 3 with numpy, scipy and Pillow (`pip install numpy scipy pillow`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kinetic-editorial-reel | 279 | Turn a topic, script or voiceover into a word-by-word kinetic 9:16 caption reel. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Caption reels are easy to ask for and hard to make well, because the craft lives in the details: word timing, keyword emphasis, safe framing and sound placement. This skill encodes that craft, so an agent produces a planned, approved reel instead of a generic captioned export.

The approval gate is the standout choice. The skill writes a frame-by-frame storyboard, including an image-generation prompt list when assets are missing, and builds nothing until the user approves it. That keeps spend and rework down, since rendering only happens when the user says so.

The bundled scripts do the heavy lifting offline: word timings come from the voice's loudness envelope rather than a speech-to-text model, sound effects are synthesized deterministically, and assets are prepared by removing plain backgrounds from opaque images. A Hermes agent following this skill gets a repeatable pipeline, not a one-off prompt.

## Usage

| You say | What happens |
|---|---|
| "Make a kinetic reel from my voiceover" | Runs intake, then writes a storyboard for approval before building. |
| "Turn my script into captions" | Estimates word timings from the voice and lays out word-by-word captions. |
| "Add sound effects to my reel" | Synthesizes an offline SFX pack and places cues automatically. |
| "Prep these images as assets" | Removes plain backgrounds from opaque images and keeps transparent PNGs as-is. |
| "Preview before rendering" | Lints, snapshots and checks, then opens the Studio preview without rendering. |

## Verification

Confirm the skill file exists at the repository root on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ouerf-man/kinetic-editorial-skill/main/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter for the trigger wording, and confirm the HyperFrames skills are present with `npx hyperframes skills update general-video`.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kinetic-editorial-reel | Pass | Pass | Pass |

The single sampled listing is clean across all three scanners. Re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 279 combined installs across 1 indexed listing; 26 GitHub stars; no LICENSE file; last pushed 2026-09-29. Counts drift over time.
- The skill needs Claude Code, the HyperFrames skills, Node.js, ffmpeg and Python 3 with numpy, scipy and Pillow.
- Some sounds are converted at run time from the sound library bundled with HyperFrames' media-use skill under the Pixabay Content License; no audio files ship in this repository.
- Rendering only happens when the user approves, so the skill stops short of a finished export by itself.
- There is no LICENSE file, so default copyright applies.

## Related

- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Claude Video Skills - Remotion Editing Suite Setup](/hermes/skills/catalog/imtamiliniyan-claude-video-skills-setup)
- [Claude Video Skills - Motion Graphics Film Setup](/hermes/skills/catalog/neelshah1810-claude-video-skills-setup)
- [Cut as Code - Agentic Video Editing Skills Setup](/hermes/skills/catalog/whitetowerai-cut-as-code-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the storyboard before building so renders only run when the output is agreed.
- Keep the HyperFrames skills updated, since the reel composition depends on them.
- Pair the offline SFX script with the word-timing script for a fully local asset pass.
- Ask for the preview, not a render, until the reel looks right.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
