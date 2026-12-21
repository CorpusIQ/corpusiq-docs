---
title: "Palmier Skills - AI Video Editing Skill Suite Setup"
description: "palmier-io/palmier-skills: 0.4K combined installs across 10 listings; color grading, UGC ads, multicam and podcast edits for Palmier Pro."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/palmier-io-palmier-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "color grading", "ugc", "podcast"]
---

# Palmier Skills - Setup Guide

**Source:** [palmier-io/palmier-skills](https://www.skills.sh/palmier-io/palmier-skills) via skills.sh - 0.4K combined installs across 10 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 88 stars, Apache-2.0 license, `main` branch, last pushed 2026-09-01, skills at `skills/<name>/SKILL.md` with a JSON catalog and schema (20 files).
**Category:** AI-native video editing (Palmier Pro)
**Quality Tier:** 🟢 Green. 10 of 10 sampled skills, 3 scanners each: 30 Pass, 0 Warn, 0 Fail.

Palmier Skills is the curated and community skill collection for Palmier Pro, the AI-native macOS video editor. Each skill encodes a specific editing workflow, from professional color grading and UGC ad creative through multi-camera cutting, captions, podcast ads and a reincarnated-lovers short.

The skills drive Palmier Pro's own tools directly rather than improvising prompts. color-grading uses inspect_color scopes and apply_color, the UGC skills drive generate_image and generate_video with the correct aspect ratios and reference handling, and multi-cam-editing builds a multicam group and verifies sync before cutting. A catalog.json plus a JSON schema validate every skill, and the README frames installation as one step inside the app.

## Installation

The README carries no `npx skills` line; skills install from inside Palmier Pro. The skills.sh listing command is `npx skills add palmier-io/palmier-skills`. In the app, go to Settings, then Skills: it fetches the catalog and downloads chosen skills to `~/.palmier/skills/`.

The repo also ships the catalog itself, so you can read every skill's SKILL.md from the source before enabling it. Contributions follow CONTRIBUTING.md, and `scripts/build-catalog.mjs` validates entries against `schema/skill.schema.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| color-grading | 195 | Color grade clips like a colorist: normalize, balance, match, then build a look with exposure, wheels, curves and LUTs. |
| ugc-photo-prompts | 45 | Ultra-realistic UGC and influencer-style stills that read as genuine phone photos instead of AI images. |
| ugc-video-prompts | 27 | Ultra-realistic UGC video clips using a still-then-animate pipeline, driving generate_video directly. |
| ugc-editing | 27 | Assemble and trim raw footage into UGC formats with talking-head and b-roll layouts and caption placement. |
| multi-cam-editing | 23 | Cut multi-camera and shared-audio sessions, verifying sync and mic-to-person mapping before cutting to the speaker. |
| caption-templates | 22 | Style captions from a catalog of 28 verified presets instead of guessing fonts, colors and animations. |
| timeless-love-story | 16 | Generate a roughly 70-second cinematic short of a couple reincarnated across five eras, in found-footage style. |
| create-skill-from-timeline | 16 | Reverse-engineer a finished timeline into a reusable SKILL.md that recreates or reapplies the same edit. |
| podcast-ad | 10 | Build converting podcast-style ads as an overheard two-person conversation with a sceptic-to-believer arc. |
| character-pipeline | 10 | Build consistent character stills, from identity plate to multi-angle sheet to light-matched scene placement. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Video editing prompts fail in a specific way: the model guesses at fonts, colors, aspect ratios and camera angles, and the result looks AI-generated. Palmier Skills attacks that failure with fixed workflows and fixed parameters. caption-templates constrains the agent to 28 verified presets, and ugc-photo-prompts reads as authentic precisely because it drives the right tools with the right model and reference handling.

The skill boundaries are as important as the workflows. character-pipeline hands off to video-prompting for motion and to ugc-photo-prompts for quick anchors, podcast-ad refuses single-hook talking-head ads, and timeless-love-story insists on its own execution order because the parallel sheet generation is the point. Each skill knows what it is not, which keeps an agent from drifting into a generic video prompt.

For a builder, the catalog design is the transferable part: a single JSON catalog, a schema that validates it, and a build script that regenerates it. It is a clean, auditable pattern for shipping a skill suite to any tool that can read a manifest.

## Usage

| You say | What happens |
|---|---|
| "Color grade these clips" | color-grading normalizes, balances and matches shots, then applies the look. |
| "Make it look like a real iPhone photo" | ugc-photo-prompts generates UGC-style stills that read as genuine phone photos. |
| "Cut this podcast with three cameras" | multi-cam-editing builds a multicam group, verifies sync and cuts to the speaker. |
| "Add TikTok-style captions" | caption-templates applies one of the 28 verified presets instead of guessing. |
| "Turn this edit into a reusable skill" | create-skill-from-timeline distills the timeline into a SKILL.md. |
| "Make a reincarnated-lovers short" | timeless-love-story generates the multi-era cinematic short from two reference photos. |

## Verification

Confirm a core skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/palmier-io/palmier-skills/main/skills/color-grading/SKILL.md | head -12
```

Every skill lives at `skills/<name>/SKILL.md`, and the catalog.json at the repo root lists them all with their metadata; cross-check the catalog against the skills directory before trusting the app's fetch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| color-grading | Pass | Pass | Pass |
| ugc-photo-prompts | Pass | Pass | Pass |
| ugc-video-prompts | Pass | Pass | Pass |
| ugc-editing | Pass | Pass | Pass |
| multi-cam-editing | Pass | Pass | Pass |
| caption-templates | Pass | Pass | Pass |
| timeless-love-story | Pass | Pass | Pass |
| create-skill-from-timeline | Pass | Pass | Pass |
| podcast-ad | Pass | Pass | Pass |
| character-pipeline | Pass | Pass | Pass |

The sample covers 10 of 10 indexed listings, and all 30 scanner verdicts are Pass. These are prompt-based instruction files with no executable code in the skill directories, so the risk is low; still, review a skill before it drives edits in your app.

## Limitations

- Snapshot data, verified 2026-12-21: 391 combined installs across 10 indexed listings; 88 GitHub stars; Apache-2.0 license; last pushed 2026-09-01. Counts drift over time.
- The skills target Palmier Pro specifically; their tool references (inspect_color, apply_color, generate_video) are meaningful only inside that app.
- The repo tree also carries three skills not in the install index (cinematic-motion, motion-graphics, video-prompting), so the index understates the full suite.
- timeless-love-story needs two reference photos and two names and will ask for them if missing.

## Related

- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from Settings, then Skills inside Palmier Pro; it fetches the catalog and downloads to ~/.palmier/skills/.
- Run ugc-photo-prompts first to produce the anchor still before ugc-video-prompts animates it.
- Color grade in order: normalize, balance, match, then build the look; the skill sequences these steps.
- Verify sync and mic-to-person mapping before cutting a multicam group.
- Before adding a skill, read catalog.json and schema/skill.schema.json so your entry passes the build script.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
