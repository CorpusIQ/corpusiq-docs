---
title: "Motion Video Director - Motion Graphics Skill Setup"
description: "mattypark/motion-graphics-skill: 0.8K combined installs across 1 listing; animate, edit and sound-design videos rendered locally, no After Effects."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mattypark-motion-graphics-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "video editing", "animation", "sound design"]
---

# Motion Video Director - Setup Guide

**Source:** [mattypark/motion-graphics-skill](https://www.skills.sh/mattypark/motion-graphics-skill) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 319 stars, no LICENSE file, `main` branch, last pushed 2026-10-08, one skill at `skills/motion-video-director/SKILL.md` with five helper scripts (17 files).
**Category:** Video / motion graphics and editing
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

Motion Video Director, published by mattypark (Miftahul Islam Efaz), turns a coding agent into a video production team. It plans, animates, edits, captions and sound-designs complete videos, with every frame rendered locally through headless Chrome and ffmpeg, no After Effects or Premiere required.

The skill is a production playbook plus helper scripts that guide the agent through a fixed process with approval gates: brief, voiceover script, storyboard, build, preview, render and mix. It covers motion graphics in Canvas, SVG, Three.js and GSAP, footage editing with punch zooms and captions, ElevenLabs voiceover scripts, sound design normalized to -14 LUFS, and final MP4 renders in 9:16, 16:9 or 1:1.

## Installation

The README's quick install names the repo's former owner, which no longer resolves; use the current skills.sh source instead:

```bash
npx skills add mattypark/motion-graphics-skill
```

The README's stated command and Claude Code plugin path reference `Miftahul-Islam-Efaz/Motion-graphics-skill`, the repo's earlier name:

```bash
npx skills add Miftahul-Islam-Efaz/Motion-graphics-skill
```

```text
/plugin marketplace add Miftahul-Islam-Efaz/Motion-graphics-skill
/plugin install motion-video-director@motion-graphics-skill
```

Manual install: copy the `skills/motion-video-director` folder into `~/.claude/skills/` (every project) or `.claude/skills/` (one project), then restart the agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motion-video-director | 812 | Plan, direct and produce code-drawn 2D/3D motion graphics and edited videos on the local machine. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Motion graphics are usually the last thing an agent is trusted with, because the output is visual and the failure modes are subjective. This skill makes the process reviewable: the agent writes a voiceover script for approval, times every shot to the words, renders contact sheets for a preview, and only then renders the full video, so a human signs off at each gate before the expensive step.

The multi-tool stack is the interesting part. It is not one renderer but a director that picks Canvas, SVG, Three.js or GSAP for graphics, Motion Canvas or Revideo for scenes, ffmpeg for edits and mixing, and optional MCPs for stock assets and voiceover. That routing is what lets a single skill cover reels, explainers and talking-head edits without shipping three separate packs.

The `PROGRESS.md` convention is worth copying: progress is logged so a new session can continue where the last one stopped, which matters for multi-hour renders and iterative review loops.

## Usage

| You say | What happens |
|---|---|
| "Make a 30-second 9:16 launch reel for my SaaS. References attached." | Briefs, scripts and storyboards the reel, then previews and renders it. |
| "Edit my raw talking-head clip into a reel with captions and punch zooms." | Cuts the footage, adds captions and motion, and mixes to -14 LUFS. |
| "Create a 45-second product explainer of our dashboard." | Animates clean UI mockups with subtle sound design. |
| "Animate a 3D product shot with a camera fly-through." | Uses Three.js for the shot and ffmpeg for the render. |
| "Write a voiceover script I can paste into ElevenLabs." | Produces a paste-ready script with word-level timing per shot. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mattypark/motion-graphics-skill/main/skills/motion-video-director/SKILL.md | head -20
```

After installing, run the preflight helper to see what is present and what is missing:

```bash
bash skills/motion-video-director/scripts/preflight.sh
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motion-video-director | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listing. The skill passes the Gen Agent Trust Hub and carries Warn on Socket and Snyk. Rendering is local and free, but the skill can pull assets and voiceover through optional API keys and MCPs (ElevenLabs, Firecrawl, Freesound, Pexels, Pixabay, LottieFiles), so review those integrations before production.

## Limitations

- Snapshot data, verified 2026-12-18: 812 combined installs across 1 indexed listing; 319 GitHub stars; no LICENSE file; last pushed 2026-10-08. Counts drift over time.
- The repo has no LICENSE file and the README carries an "All rights reserved" copyright, so the skill is source-visible rather than under a standard permissive license.
- The README's install command points at `Miftahul-Islam-Efaz/Motion-graphics-skill`, an earlier repo name that no longer resolves; skills.sh indexes it as `mattypark/motion-graphics-skill`.
- Required: Node.js 18+, ffmpeg and ffprobe, and Playwright with headless Chrome; optional Python 3.10+ with faster-whisper, rembg and demucs for transcription, cutouts and stems.
- Cloud voiceover and stock-media APIs have their own pricing; their free tiers cover most projects but keep keys in a local `.env`.

## Related

- [Remotion Ads - Instagram Reels and Carousel Ad Setup](/hermes/skills/catalog/maartenlouis-remotion-ads-setup)
- [Remotion Video Toolkit - Programmatic React Video Setup](/hermes/skills/catalog/shreefentsar-remotion-video-toolkit-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `preflight.sh` first so the agent reports missing tools instead of failing mid-render.
- Review the preview contact sheets before the full render; they are the cheapest place to catch a bad cut.
- Keep API keys in the local `.env` (excluded from git) and pass them through the env file rather than pasting them into prompts.
- Check `PROGRESS.md` between sessions so a follow-up run resumes instead of restarting.
- Treat the README's `Miftahul-Islam-Efaz` paths as stale and use `mattypark/motion-graphics-skill` for installs and raw fetches.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
