---
title: "Cooked AI Video Editor - Talking Head Edit Skills Setup"
description: "nextwork-projects/ai-video-editor-cooked: 1.0K combined installs across 17 listings; the cooked. talking-head video editor skills for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nextwork-projects-ai-video-editor-cooked-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "claude code", "motion design"]
---

# Cooked AI Video Editor - Setup Guide

**Source:** [nextwork-projects/ai-video-editor-cooked](https://www.skills.sh/nextwork-projects/ai-video-editor-cooked) via skills.sh - 1.0K combined installs across 17 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 245 stars, MIT license, `main` branch, last pushed 2026-12-31, skills under `plugins/ai-editor/skills/<name>/SKILL.md` and `plugins/creator-teardown/skills/creator-teardown/`, 504 files.
**Category:** AI video editing (talking-head cuts, styles, motion graphics, product videos, creator teardowns)
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 39 Pass, 8 Warn, 4 Fail.

cooked. (nextwork-projects/ai-video-editor-cooked) is an open-source talking-head video editor for Claude Code. You give it a video and three to six videos edited the way you want; it measures their cut speed, zooms, captions, cards, graphics and sound into a style, then edits your video to match, with approval checkpoints on the cut, the look and the render.

Built by NextWork, it also makes shorts from a long video or podcast, a product video from a website URL, and creator teardowns that reverse-engineer a short-form creator's format from real view counts. It runs on Mac, Windows and Linux and is free and open source (MIT).

## Installation

The editor is a set of Claude Code skills. Install the plugin in Claude Code, or use the skills CLI on another agent:

```text
/plugin marketplace add nextwork-projects/ai-video-editor-cooked
/plugin install ai-editor@nextwork
```

```bash
npx skills add nextwork-projects/ai-video-editor-cooked
```

Open it from a terminal with `nextwork-editor`, which launches the browser editor plus Claude Code behind it. The first run installs Python, ffmpeg, Node, the transcription model and the Remotion renderer. AGENTS.md (and its GEMINI.md copy) tells other agents where to start; the skills share code in `plugins/ai-editor/lib/` and the renderer in `plugins/ai-editor/remotion/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| creator-teardown | 78 | Reverse-engineers a creator's short-form video format from real view and save numbers. |
| cut | 73 | Cuts raw talking-head footage into a clean jump cut with retakes and pauses removed. |
| motion-design | 72 | Applies motion design principles and Disney animation adapted for UI. |
| taste | 71 | Remembers how the user likes videos edited so a correction is never given twice. |
| style-edit | 71 | Turns an approved cut into a finished video in a creator's measured style. |
| clips | 70 | Turns one long video or podcast into the best short vertical clips. |
| start | 69 | The front door: takes a video and a few answers, then runs the whole edit. |
| product-video | 69 | Makes a product launch or demo video from a website URL. |
| improve | 69 | Turns maintainer feedback into lasting, test-enforced fixes in the editor repository. |
| overlays | 66 | Edits one beat of an already rendered video without re-running the whole edit. |
| update | 59 | Updates cooked. to its newest version, preserving the user's fork changes. |
| skill-improver | 58 | Turns a finished video's feedback into lasting rules in the style or skill. |
| motion | 58 | Builds bespoke motion graphics, one animated clip per beat. |
| skill-maker | 56 | Helps the user build their own Claude Code video editing skill, step by step. |
| logo-pack | 56 | Builds clean brand-colour logos for every company or app named in a video. |
| trial-reels | 39 | Makes Instagram Trial Reels versions of a reel the user already made. |

The remaining 1 indexed listing is setup (12 installs), the first-run installer that checks Python, ffmpeg, Node, git and the renderer.

## Why This Matters for Hermes Agents

Video editing is a chain of small decisions (cut timing, caption size, safe zones, transition lengths) that a general model gets subtly wrong every time, and the defects are only visible after a render. cooked. packages the craft as task-scoped skills with approval checkpoints, so an agent produces a cut, a look and a render the user signs off on instead of one long guess.

The measurable-style loop is the differentiator: rather than prompting a vague "make it like this creator", the editor measures a creator's real output (cut speed, zooms, captions, cards, sound) into a style.json and edits from numbers, which keeps the result close to the reference without copying assets.

For builders who care about cost, the estimate-before-render flow keeps spend predictable, and the taste and skill-improver skills turn every correction into a durable rule, so the editor gets better with each video instead of repeating the same mistake.

## Usage

| You say | What happens |
|---|---|
| "Edit my video like @creator" | Loads start, asks a few multiple-choice questions, then runs teardown, cut and style-edit in order. |
| "Cut my raw talking-head take" | Loads cut and removes retakes, false starts, fillers and dead pauses. |
| "Make shorts from my podcast" | Loads clips and finds the best short vertical clips with previews. |
| "Make a launch video for my site" | Loads product-video and records a real product walkthrough into a launch film. |
| "Add captions and zooms" | Loads style-edit and renders the approved cut with the chosen style. |
| "Teardown of @handle" | Loads creator-teardown and writes a teardown plus a reusable style. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nextwork-projects/ai-video-editor-cooked/main/plugins/ai-editor/skills/cut/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/nextwork-projects/ai-video-editor-cooked/main/plugins/ai-editor/skills/start/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| creator-teardown | Pass | Pass | Warn |
| cut | Pass | Pass | Pass |
| motion-design | Pass | Pass | Pass |
| taste | Pass | Pass | Pass |
| style-edit | Fail | Pass | Fail |
| clips | Pass | Pass | Pass |
| start | Fail | Pass | Fail |
| product-video | Pass | Pass | Warn |
| improve | Pass | Pass | Warn |
| overlays | Pass | Pass | Warn |
| update | Pass | Pass | Warn |
| skill-improver | Warn | Pass | Pass |
| motion | Pass | Pass | Warn |
| skill-maker | Pass | Pass | Pass |
| logo-pack | Pass | Pass | Pass |
| trial-reels | Pass | Pass | Pass |
| setup | Pass | Pass | Warn |

The sample covers all 17 indexed listings, with 39 Pass, 8 Warn and 4 Fail across the three scanners. The four Fail cells are style-edit and start (Gen Agent Trust Hub and Snyk each), the two skills that run scripts and renders; the Warns spread across the render and analysis skills.

## Limitations

- Snapshot data, verified 2027-01-02: 1,046 combined installs across 17 indexed listings; 245 GitHub stars; MIT; last pushed 2026-12-31. Counts drift over time.
- 16 of the 17 listings sit at or above the 39-install cutoff; only the setup installer falls below.
- motion-design is a reference the other skills read, not a skill you call directly.
- The Remotion renderer is free for individuals and companies of up to three people; larger companies need a Remotion licence.
- The first setup downloads the renderer and transcription model (roughly 1.5 GB), and optional Gemini and ElevenLabs keys need separate signup.

## Related

- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [Aimvgg Claude Video Editing Skills - Video Editing Setup](/hermes/skills/catalog/aimvgg-claude-video-editing-skills-setup)
- [Video Edit CLI - Setup Guide](/hermes/skills/catalog/computerlovetech-video-edit-cli-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the cut and the stills before the render; every approval checkpoint is cheaper than a re-render.
- Ask for the result, not the skill name; start routes the whole edit from a video and a few answers.
- Paste a YouTube or TikTok link instead of a local file where possible; the download path is already handled.
- Keep keys (Gemini, ElevenLabs) out of the chat; setup hands you a command that saves them from your own terminal.
- Read the estimate before a batch or a cloud render so spend stays predictable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
