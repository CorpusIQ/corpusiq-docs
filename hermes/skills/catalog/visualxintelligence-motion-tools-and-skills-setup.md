---
title: "Motion Tools and Skills - AI Motion Design Setup"
description: "visualxintelligence/motion-tools-and-skills: 5.5K combined installs across 96 listings; agent skills and tools for AI-assisted motion design and film."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/visualxintelligence-motion-tools-and-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "motion design", "video", "threejs", "remotion"]
---

# Motion Tools and Skills - Setup Guide

**Source:** [visualxintelligence/motion-tools-and-skills](https://www.skills.sh/visualxintelligence/motion-tools-and-skills) via skills.sh - 5.5K combined installs across 96 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 35 stars, MIT license, `main` branch, last pushed 2026-12-20, 46 skill directories under `skills/` (including the nested `claude-motion` and `video-production-skills` suites) plus `design/`, `engineering/`, `tools/`, `starters/`, `prompts/` and `docs/` (6,929 files).
**Category:** Motion design and AI film production
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 48 Pass, 10 Warn, 2 Fail.

Motion Tools and Skills is a large collection of agent skills, tools, prompts and starters for making motion graphics with AI agents. It targets launch films, news explainers and music videos across Three.js plus GSAP, HyperFrames, Remotion, Blender, Unreal and ComfyUI, with QA gates, sound design, captions and licence notes folded in.

The collection is organized by job rather than by stack: launch films and promos, explainers and news, music videos and styled films, 3D and AI film, then craft and finishing. A `docs/techniques.md` distils the shared method, and every folder carries a `NOTES.md` stating what it does, when to use it and what was changed.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add visualxintelligence/motion-tools-and-skills
```

The README install path is to copy a skill folder into `~/.claude/skills/` (macOS, Linux, WSL) or `%USERPROFILE%\.claude\skills\` (Windows), or symlink it there, then describe the video you want in Claude Code. Details live in `skills/README.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lemo-opuscar | 99 | Directs and produces a short film made entirely in code in a named Lemo-Opuscar style. |
| motion-design-principles | 89 | Applies motion design principles for emotionally-driven, technically sound animation. |
| claude-motion-motion-design | 85 | Taste rules for Remotion motion graphics with concrete timing, easing and typography numbers. |
| claude-motion-sound-design | 81 | Procedural sound design with the sfx engine against a video timeline, mastered to -14 LUFS. |
| hyperframes-motion-reel | 79 | Showreel-quality motion graphics with HyperFrames (HTML plus GSAP), license-free. |
| claude-motion-review-loop | 79 | Visual self-review loop: render, contact sheets, critique, fix, repeat. |
| video-shotcraft | 78 | Cinematic product videos from shot recipe cards and Remotion templates. |
| img2threejs | 76 | Turns a reference image into an animation-ready procedural Three.js model. |
| 3d-product | 73 | One-shot hardware product film pipeline in Blender from prompt to graded sequences. |
| video-shot-planner | 72 | Turns a stable voiceover into event-based shots, source intervals and asset gaps. |
| video-release-qa | 72 | Reviews a video or prepares platform copy with factual, AV, cover and rights checks. |
| painted-animation | 72 | Hand-painted watercolour-and-ink cartoon videos with p5.js and ffmpeg. |
| lower-thirds | 71 | Animated lower thirds and broadcast overlays as transparent video files. |
| opus-visual-motion-engine | 71 | Motion graphics and explainers as single-file HTML with render QA and MP4 export. |
| claude-motion-web-sims | 70 | Simulation-style videos as one HTML page captured frame by frame to mp4. |
| motion-graphics-music-video | 69 | Animated character music videos from a song and prompt with Fal and p5. |

The remaining 80 indexed listings range from 48 to 68 installs.

## Why This Matters for Hermes Agents

Motion work is a long pipeline, and the failure modes are visual: a cut that does not sync, a render that looks off, audio that clips. This collection breaks the pipeline into gated stages and gives each stage its own skill, so the agent produces a film the way a small studio would: brief, style, plan, render, review, finish.

The review-loop and QA skills are the most transferable part. `claude-motion-review-loop` renders a draft, builds contact sheets at every timeline beat, looks at them, critiques against a checklist and repeats, and `video-release-qa` separates factual, technical, audiovisual, cover and rights checks before publication. Builders writing any visual-output skill can copy that render-then-look loop.

The licence discipline matters too: the collection carries `hyperframes-motion-reel` as a license-free alternative to the Remotion path, and `docs/reference-only.md` records useful material that could not be copied and why. For commercial output, that provenance bookkeeping is worth having.

## Usage

| You say | What happens |
|---|---|
| "Make a launch film for this product" | Picks a launch-film skill and walks the brief, style and render stages. |
| "Turn this webpage into a promo video" | Loads `video-shotcraft` and drives Remotion from the shot recipe cards. |
| "Give me a motion showreel without licence issues" | Loads `hyperframes-motion-reel` and renders beat-synced video with HyperFrames. |
| "This scene looks off, review it" | Loads `claude-motion-review-loop` and critiques against the checklist. |
| "Add sound design to this edit" | Loads `claude-motion-sound-design` and writes a cue sheet against the timeline. |
| "Make a transparent lower third for OBS" | Loads `lower-thirds` and renders a WebM with alpha. |
| "QA this video before I post it" | Loads `video-release-qa` and runs factual, AV, cover and rights checks. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/VisualxIntelligence/motion-tools-and-skills/main/skills/lemo-opuscar/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/VisualxIntelligence/motion-tools-and-skills/main/skills/claude-motion/claude-motion-motion-design/SKILL.md | head -12
```

After installing, check that the skill folder appears in `~/.claude/skills/` (or the symlink resolves) and read its `NOTES.md` for the requirements it declares.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lemo-opuscar | Fail | Pass | Warn |
| motion-design-principles | Pass | Pass | Fail |
| claude-motion-motion-design | Pass | Pass | Pass |
| claude-motion-sound-design | Pass | Pass | Pass |
| hyperframes-motion-reel | Pass | Pass | Pass |
| claude-motion-review-loop | Pass | Pass | Pass |
| video-shotcraft | Pass | Pass | Warn |
| img2threejs | Warn | Warn | Warn |
| 3d-product | Warn | Pass | Pass |
| video-shot-planner | Pass | Pass | Pass |
| video-release-qa | Pass | Pass | Pass |
| painted-animation | Warn | Warn | Pass |
| lower-thirds | Pass | Pass | Pass |
| opus-visual-motion-engine | Pass | Pass | Pass |
| claude-motion-web-sims | Pass | Pass | Pass |
| motion-graphics-music-video | Pass | Pass | Warn |
| video-reference-study | Pass | Pass | Warn |
| voice-subtitle-sync | Pass | Pass | Pass |
| video-workflow | Pass | Pass | Pass |
| explainer-motion | Pass | Pass | Pass |

The sample covers 20 of 96 listings. Most sampled skills are clean, but two carry Fails: `lemo-opuscar` on the Gen Agent Trust Hub and `motion-design-principles` on Snyk. The render and generation skills (`img2threejs`, `painted-animation`, `3d-product`) carry Warn cells and run third-party engines or generation services, so read those before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 5,516 combined installs across 96 indexed listings; 35 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- The 96 indexed listings include nested skills under `claude-motion/` and `video-production-skills/` that outnumber the 46 top-level skill directories.
- The README installs by copying or symlinking folders into `~/.claude/skills/`; there is no `npx skills` line in the repo itself.
- Two sampled skills carry a Fail verdict, and the render-heavy skills depend on local engines (Blender, Unreal, ComfyUI) and third-party generation services.
- Some skills keep upstream licences from the sources they were copied from; check each folder's `NOTES.md` before commercial reuse.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read `docs/techniques.md` first; it distils the shared method behind every skill in the collection.
- Use `docs/choosing-a-skill.md` to pick one default per job instead of loading several overlapping film skills.
- Run the render-then-look review loop after any visual or timing change, not just at the end.
- Prefer `hyperframes-motion-reel` when licence terms matter; it avoids the Remotion Company Licence.
- Check `docs/reference-only.md` before reusing material you saw mentioned but cannot find in the tree.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
