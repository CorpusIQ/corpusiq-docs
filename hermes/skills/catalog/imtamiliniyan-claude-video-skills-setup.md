---
title: "Claude Video Skills - Remotion Editing Suite Setup"
description: "imtamiliniyan/claude-video-skills: 0.4K combined installs across 5 listings; Remotion-based video-editing automation for Claude Code, end to end."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/imtamiliniyan-claude-video-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "remotion", "motion graphics", "shorts"]
---

# Claude Video Skills - Setup Guide

**Source:** [imtamiliniyan/claude-video-skills](https://www.skills.sh/imtamiliniyan/claude-video-skills) via skills.sh - 0.4K combined installs across 5 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 29 stars, MIT license, `main` branch, last pushed 2026-07-26, skills under `.claude/skills/<name>/SKILL.md` with per-engine Remotion projects and scripts, 395 files.
**Category:** Video editing and motion graphics (Remotion-based automation for Claude Code)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 9 Pass, 6 Warn, 0 Fail.

imtamiliniyan/claude-video-skills is video-editing automation for Claude Code built on Remotion. Drop a pre-cut clip or a voiceover plus an idea into `projects/<name>/raw/`, tell Claude what you are making, and it runs transcription, a beat-timed graphics plan, captions, b-roll, zooms and a full audio score end to end.

The unified entry point is the make-video router skill, which asks what you are making and dispatches to the right engine: video-edit for vertical 9:16 shorts, video-edit-longform for 16:9 uploads, motion-design-edit for faceless voiceover reels, and reel-script for scripts only.

## Installation

The README carries no `npx skills add` line; it installs system tools and a Python environment by hand. The skills.sh listing command is `npx skills add imtamiliniyan/claude-video-skills`.

Manual install per the README:

```bash
brew install node ffmpeg
python3.11 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Then edit `.env` and set one transcription key (ASSEMBLYAI_API_KEY or OPENAI_API_KEY). The full install, including each engine's own `npm install` and the one-time brand setup, is documented in SETUP.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-edit-longform | 77 | One-shot edit a pre-cut 16:9 long-form video with captions, viz-graphics overlays, zoom punch-ins and an audio score. |
| reel-script | 75 | Write a short-form voiceover script in the paper-reel style, beat by beat, ready to record and drop into a broll plan. |
| video-edit | 71 | One-shot edit a pre-cut 9:16 vertical short with captions, template overlays, zoom punch-ins and an audio score. |
| motion-design-edit | 70 | Render a faceless motion-graphics reel from a voiceover with punch-color cards and proof cards timed to the audio. |
| make-video | 70 | The entry-point router that asks what you are making and dispatches to the right engine end to end. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Video editing for an agent is usually a chain of brittle, disconnected steps; this suite binds transcription, planning, captions, b-roll, zooms and scoring into named skills with a router in front, so a single request reaches the right pipeline without the agent guessing which tool applies.

The router split is the design worth borrowing: one skill asks what you are making and hands off to a specialist, which keeps the context small and the dispatch explicit. The engines also degrade cleanly when assets are missing, so an unscored render or a skipped SFX cue is a documented behavior rather than a crash.

The repo is deliberately code-only: no music, SFX, logos or mascot art ship, so the licensing stays MIT and the agent pulls brand assets on demand. That matters for a Hermes agent producing video for real channels, where bundled third-party media would otherwise create a clearance problem.

## Usage

| You say | What happens |
|---|---|
| "/make-video" | The router asks what you are making, scaffolds the project and runs the right pipeline end to end. |
| "Edit this vertical 9:16 short" | Loads video-edit and adds captions, overlays, zooms and a music bed plus timed SFX. |
| "Edit my 16:9 YouTube upload" | Loads video-edit-longform and edits chapter by chapter with viz-graphics overlays. |
| "Turn this voiceover into a faceless reel" | Loads motion-design-edit and renders paper-reel graphics timed to the audio. |
| "Write a reel script for this idea" | Loads reel-script and returns a beat-by-beat script mapped to the card kinds. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/imtamiliniyan/claude-video-skills/main/.claude/skills/make-video/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/imtamiliniyan/claude-video-skills/main/.claude/skills/reel-script/SKILL.md | head -20
```

After installing, follow SETUP.md for the brand setup flow and run each engine's own `npm install` before its first render.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-edit-longform | Pass | Warn | Pass |
| reel-script | Pass | Pass | Warn |
| video-edit | Warn | Warn | Warn |
| motion-design-edit | Pass | Warn | Pass |
| make-video | Pass | Pass | Pass |

The sample covers all 5 indexed listings: 9 Pass, 6 Warn, 0 Fail. video-edit is Warn across all three scanners, and the remaining four skills carry one Warn each (Socket or Snyk); no skill fails. The scripts are local Python and shell with no bundled media, which keeps the supply-chain risk low.

## Limitations

- Snapshot data, verified 2026-12-23: 363 combined installs across 5 indexed listings; 29 GitHub stars; MIT; last pushed 2026-07-26. Counts drift over time.
- The video-edit and video-edit-longform skills are finishers, not cutters: trim raw multi-take footage to a clean pre-cut clip yourself first.
- Each engine ships its own Remotion project needing its own `npm install`, so expect a few hundred MB per engine you actually use.
- Cloud transcription (AssemblyAI or OpenAI Whisper) uploads audio to the provider; use the local WhisperX alternative for sensitive clips.
- The repo is code-only and every media directory ships empty, so brand logos, music and SFX are on you to supply or fetch.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Motion Graphics Skills - B-roll and Explainer Video](/hermes/skills/catalog/barty-motion-graphics-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Herk Edit Kit - AI Video Editing Setup](/hermes/skills/catalog/herk-edit-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always start at /make-video rather than picking video-edit, motion-design-edit or reel-script directly; the router picks correctly.
- Run the one-time brand setup in SETUP.md before your first real render so templates match your brand, not the example preset.
- Match the engine to the aspect ratio: video-edit for 9:16 shorts, video-edit-longform for 16:9 uploads.
- Point the skill at a clean pre-cut clip; it finishes, it does not do rough-cut removal.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
