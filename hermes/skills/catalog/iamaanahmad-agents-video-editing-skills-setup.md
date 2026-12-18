---
title: "Agent Video Editing Skills - AI Video Workflows Setup"
description: "iamaanahmad/agents-video-editing-skills: 5.4K combined installs across 26 listings; agent video editing with FFmpeg, Remotion, captions and voiceover."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iamaanahmad-agents-video-editing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "ffmpeg", "remotion", "captions"]
---

# Agent Video Editing Skills - Setup Guide

**Source:** [iamaanahmad/agents-video-editing-skills](https://www.skills.sh/iamaanahmad/agents-video-editing-skills) via skills.sh - 5.4K combined installs across 26 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 34 stars, MIT license, `main` branch, last pushed 2026-12-17, 26 skills at `skills/<name>/SKILL.md` with a single installer (`scripts/install.py`) and `agents.json` routing (46 files).
**Category:** Video editing / agent media production
**Quality Tier:** 🟡 Yellow. 20 of 26 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

This is an open-source collection of video editing skills for AI coding agents, built as one installer that drops the same folders into wherever each agent looks for them: Claude Code, OpenAI Codex, Kiro, GitHub Copilot, Antigravity, Windsurf, Cursor, Gemini CLI, Cline, OpenCode and Zed. Each skill is an open-standard `SKILL.md` folder with a name and description at startup and a full playbook on activation.

The suite spans the whole production chain: FFmpeg and moviepy for direct edits, Remotion and Motion Canvas for code-authored animation, Blender and Three.js for 3D, captions and voiceover for finishing, plus platform export and a QA probe skill. The design rules are notable too: a portable frontmatter core, progressive disclosure, safe-by-default behavior, and no lock-in to paid tools.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add iamaanahmad/agents-video-editing-skills
```

The README's own installer is a no-clone npx wrapper (Node.js 18.3+) or a Python script:

```bash
npx agents-video-editing-skills --agent claude,kiro,codex --rules
npx agents-video-editing-skills --agent all --rules --dry-run
npx agents-video-editing-skills --agent claude,kiro --scope user
npx agents-video-editing-skills list
```

From a clone, the Python installer (3.9+, standard library only) writes identical files:

```bash
git clone https://github.com/iamaanahmad/agents-video-editing-skills
cd agents-video-editing-skills
python scripts/install.py --agent claude,kiro,codex,copilot --rules --project /path/to/your/project
python scripts/install.py --agent claude,kiro --scope user
python scripts/install.py --agent all --rules --symlink --project /path/to/your/project
```

Then restart the agent and ask for a video task.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-qa | 437 | Quality-check a rendered video before delivery: probe resolution, fps, duration, codecs, loudness, black frames and silence. |
| captions-subtitles | 428 | Create, edit, translate and burn in captions and subtitles with Whisper, SRT/VTT/ASS and word-highlight Shorts captions. |
| audio-mixing | 423 | Mix voiceover, music and sound effects with ducking, fades, LUFS loudness and noise reduction. |
| ffmpeg-essentials | 405 | Core FFmpeg and ffprobe recipes: trim, join, convert, resize, compress, speed, fades, audio and GIF. |
| vertical-shorts | 403 | Turn video into 9:16 vertical clips for Shorts, Reels and TikTok with smart reframing and safe zones. |
| motion-design-craft | 399 | Motion design rules for durations, easing, springs, staggering, read time and transitions. |
| video-planning | 380 | Plan a video first: brief, script, scene list, voiceover timing and asset checklist. |
| platform-export | 368 | Export a master for YouTube, Shorts, X, LinkedIn, Instagram, TikTok or web with correct codec and loudness. |
| voiceover-tts | 358 | Generate and time narration with ElevenLabs, OpenAI TTS, Kokoro, Piper, Fish Speech or Chatterbox. |
| video-editing-router | 357 | Entry point for any video request: picks the right route and companion skills. |
| thumbnails | 357 | Create thumbnails, cover images, contact sheets and poster frames with FFmpeg frame extraction. |
| remotion-programmatic-video | 324 | Build videos as React code with Remotion: compositions, springs, interpolation, audio sync and MP4 rendering. |
| screen-recording-demos | 323 | Record scripted product demos with Playwright, cursor polish, speed ramps and narration sync. |
| moviepy-python-video | 315 | Compose and edit video in pure Python with moviepy 2.x: text overlays, cut and join, audio, single-file builds. |
| video-footage-sourcing | 11 | Find and download authorized video or audio assets with yt-dlp. |
| demucs-stem-separation | 11 | Separate vocals, accompaniment, drums or bass stems with Demucs for remixing and post-production. |

The remaining 10 indexed listings range from 9 to 10 installs.

## Why This Matters for Hermes Agents

Most video tooling skills teach one renderer; this one teaches the routing problem. The `video-editing-router` skill is the entry point that maps a request to the right companion skill, which is exactly how a well-structured agent skill suite should behave: cheap trigger descriptions, deep playbooks loaded on demand.

The quality discipline is worth copying. `video-qa` probes resolution, fps, codecs, loudness and detects black frames and silence after every render, and `motion-design-craft` encodes the timing, easing and stagger rules that separate deliberate motion from the "AI-generated look". For an agent that ships media, that means the difference between a first-take render and a reviewed one.

The portability layer matters for anyone serving multiple agents. One `agents.json` and one installer write the same skill folders to Claude Code, Codex, Kiro, Copilot, Cursor and the rest, so a single skill repo covers a whole fleet instead of per-agent forks.

## Usage

| You say | What happens |
|---|---|
| "Trim the first 10 seconds, add captions, and export for LinkedIn." | Routes through ffmpeg-essentials, captions-subtitles and platform-export. |
| "Turn this 16:9 recording into a 9:16 Short with burned-in word captions." | Uses vertical-shorts for reframing and captions-subtitles for the word-highlight burn. |
| "Build a 30 second Remotion explainer from this script, synced to the voiceover." | Uses remotion-programmatic-video plus motion-design-craft for timing. |
| "Mix music under the narration and normalize to -14 LUFS." | Runs audio-mixing for ducking and loudness. |
| "Check this render before I send it: resolution, audio, black frames." | Runs video-qa to probe and report pass criteria. |
| "Separate the vocals from this licensed track and mix the instrumental under narration." | Uses demucs-stem-separation then audio-mixing. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iamaanahmad/agents-video-editing-skills/main/skills/video-editing-router/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/iamaanahmad/agents-video-editing-skills/main/skills/ffmpeg-essentials/SKILL.md | head -12
```

After installing, list the target folder (for example `.claude/skills/ffmpeg-essentials/SKILL.md` should exist), restart the agent, and ask for a video task.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-qa | Pass | Pass | Pass |
| captions-subtitles | Pass | Pass | Pass |
| audio-mixing | Pass | Pass | Pass |
| ffmpeg-essentials | Pass | Pass | Pass |
| vertical-shorts | Pass | Pass | Pass |
| motion-design-craft | Pass | Pass | Pass |
| video-planning | Pass | Pass | Pass |
| platform-export | Pass | Pass | Pass |
| voiceover-tts | Pass | Pass | Pass |
| video-editing-router | Pass | Pass | Pass |
| thumbnails | Pass | Pass | Pass |
| remotion-programmatic-video | Pass | Pass | Pass |
| screen-recording-demos | Pass | Pass | Warn |
| moviepy-python-video | Pass | Pass | Pass |
| video-footage-sourcing | Pass | Pass | Warn |
| demucs-stem-separation | Pass | Pass | Pass |
| threejs-video-scenes | Pass | Pass | Pass |
| rembg-background-cutouts | Pass | Pass | Pass |
| blender-video-production | Pass | Pass | Pass |
| motion-canvas-video | Pass | Pass | Pass |

The sample covers 20 of 26 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; two skills (screen-recording-demos and video-footage-sourcing) carry a Snyk Warn and none carry a Fail. The voiceover and music skills list cloud APIs as optional, so review any API-key usage before production.

## Limitations

- Snapshot data, verified 2026-12-18: 5,392 combined installs across 26 indexed listings; 34 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The skills instruct your agent, which then runs FFmpeg, Remotion, moviepy or Playwright locally; nothing is uploaded by the project, but you need FFmpeg and, for some skills, Node.js or Python packages.
- Most skills need FFmpeg and ffprobe; Remotion, HyperFrames, Motion Canvas and Tone.js need Node.js, and moviepy needs `moviepy>=2` and `pillow`.
- The README frames the repo for Claude Code; the `allowed-tools` frontmatter convention is Claude-specific even though the SKILL.md content is portable across agents.
- The install index outruns the head of the README table in places; the tree lists 26 skill directories and the skills.sh index carries the same 26 listings, so treat the `skills/` directory as the current source of truth.

## Related

- [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every request at `video-editing-router`; it maps the task to the right companion skills so the agent does not load the whole suite.
- Run `python scripts/install.py --list` (or `npx agents-video-editing-skills list`) to see which target folders the installer will write before committing.
- Use `--dry-run` first to preview what the installer writes without touching the project.
- Treat the official `remotion-dev/skills` repo as the source for deep Remotion API knowledge; this pack covers the surrounding workflow.
- For cloud voiceover and music options, keep your own API keys in env vars and prefer the local engines (Kokoro, Piper) for offline runs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
