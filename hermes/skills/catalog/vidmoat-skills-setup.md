---
title: "Vidmoat Skills - Video Editing Craft Suite Setup"
description: "vidmoat/skills: 4.5K combined installs across 60 listings; video editing skills for captions, audio, colour and pacing in agent coding tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vidmoat-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "captions", "audio", "colour grading"]
---

# Vidmoat Skills - Setup Guide

**Source:** [vidmoat/skills](https://www.skills.sh/vidmoat/skills) via skills.sh - 4.5K combined installs across 60 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 8 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-14, one skill per folder under `skills/core/`, `skills/community/` and `skills/vidmoat/` (`<skill>/SKILL.md` with references, scripts and evals), 144 files.
**Category:** Video editing craft (captions, audio mixing, colour, pacing and specialist edit plans)
**Quality Tier:** 🟡 Yellow. 20 of 60 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

vidmoat/skills is the open-sourced editing craft behind Vidmoat, an AI video editor. The repository writes down the how of video editing as Agent Skills: how to caption so people can read it, how to sit music under a voice, and the rest. Every skill is a folder with a `SKILL.md` that any skills-aware agent can load when the task calls for it, across Claude Code, Codex, GitHub Copilot, Cursor, Gemini CLI and others.

The skills are tool-agnostic and every one has a path that needs nothing but ffmpeg. `core` skills are maintainer-curated; the `vidmoat` tier holds the specialists the editor loads; `community` skills are contributed and never loaded automatically. Each skill ships a Gotchas section of corrections learned from real failures and an eval suite that checks the skill loads when it should and stays out of the way on near misses.

## Installation

The README's primary install path is the Claude Code plugin system:

```bash
claude plugin marketplace add vidmoat/skills
claude plugin install vidmoat-core@vidmoat-skills
```

Add `vidmoat/skills#stable` instead to stay on released versions only. Community skills are a separate plugin (`vidmoat-community@vidmoat-skills`) so you opt in deliberately; the official product skills are `vidmoat-editor@vidmoat-skills`, most useful with the Vidmoat MCP server. Inside Claude Code you can also run `/plugin marketplace add vidmoat/skills` then `/plugin install vidmoat-core@vidmoat-skills`.

To use a single skill without the plugin system, copy its folder into `.claude/skills/` (project) or `~/.claude/skills/` (every project). Other clients read from a skills directory; `.agents/skills/` and `~/.agents/skills/` are the shared convention at the time of writing:

```bash
git clone --depth 1 --branch stable https://github.com/vidmoat/skills.git vidmoat-skills
mkdir -p .agents/skills
cp -r vidmoat-skills/skills/core/caption-styling .agents/skills/
```

The skills CLI should also work; the README lists it as a community installer and suggests `npx skills add vidmoat/skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| audio-ducking | 125 | Mix voice over music so every word stays clear: music bed levels, ducking under speech without pumping, and mastering to a platform loudness target. |
| caption-styling | 116 | Style, time and place captions and subtitles so they read on a phone with the sound off. |
| pacing | 100 | Cut rhythm and joins: shot lengths by format, varied rhythm, strong openings, jump and match cuts, meaningful transitions. |
| beat-sync | 92 | Cut on a measured beat grid: markers, one slice, grouped snapping, the last cut on the beat. |
| film-editor | 90 | A Film Editor specialist consulted for a cutting plan: where to cut, how long to hold, J/L cuts, match on action. |
| camera-motion | 90 | Virtual camera moves: punch-ins, Ken Burns, impact shake, rack focus, whip pans and subtle depth. |
| speed-ramps | 89 | Slow motion and speed ramps: speed keyframes, the source-time integral, replays, freezes and reverses. |
| sound-designer | 88 | A Sound Designer specialist consulted for a mix plan: a voice-led soundtrack, ducking that does not pump, the delivery loudness stated. |
| j-l-cuts | 88 | Split edits where sound and picture change at different moments: detach, lead or lag, real handles. |
| highlight-reel | 87 | Gaming, sports and action highlights: approach, impact, reaction, slowed impacts, a replay, best moment first. |
| music-bed | 83 | Music and SFX under an edit: a licence-safe track, fades, ducking under speech, risers and impacts. |
| colour-grade | 83 | Colour correction and grading: match shots first, then one restrained look, with setColor's real scales. |
| gaming-editor | 82 | A Gaming Editor specialist consulted to turn streams and gameplay into highlights, montages and vertical clips from audio and chat peaks. |
| audio-cleanup | 82 | Fix voice and source audio: the right control for hiss, rumble, hum and sibilance, levels and EQ. |
| titles | 79 | Titles, hooks, lower thirds, callouts and end cards that read: addTitle roles, reading-time holds, eased entrances, type pairing. |
| motion-designer | 79 | A Motion Designer specialist consulted for a motion design pass: easing, overshoot, stagger, reading holds, title-safe type scale. |

The remaining 44 indexed listings range from 61 to 76 installs.

## Why This Matters for Hermes Agents

Editing is full of measured rules that an agent otherwise invents badly: caption character limits, how loud music sits under a voice, how long a shot should hold. This catalog writes those rules down as task-scoped skills, so a Hermes agent gets exact guidance instead of guessing per project.

The suite is cheap to run: every skill has a path that needs nothing but ffmpeg, and the skills are tool-agnostic, so they work no matter which agent or editor fronts them. The Gotchas sections matter for reliability because they encode corrections learned from real failures, and the eval suites prove a skill loads when it should and stays out of the way on near misses.

For builders, the specialist skills (film-editor, sound-designer, shortform-strategist) turn a vague request into a named plan before any footage is cut, which keeps multi-step editing jobs on rails.

## Usage

| You say | What happens |
|---|---|
| "Mix this music under my voiceover" | Loads audio-ducking and sets music bed levels, ducks the music under speech and masters to a loudness target. |
| "Cut this stream into Shorts" | Loads long-to-shorts and clips one idea with a payoff, reframes vertical on faces and adds a hook. |
| "Why does my scene feel flat?" | Loads film-editor and returns a cutting plan: where to cut, how long to hold, J/L cuts and match on action. |
| "Add captions people can actually read" | Loads caption-styling and styles, times and places captions for a phone with the sound off. |
| "Make the cuts hit on the beat" | Loads beat-sync and cuts on a measured beat grid with grouped snapping. |
| "Review my mix before I post" | Loads sound-designer and returns a mix plan with ducking that does not pump and a stated delivery loudness. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vidmoat/skills/main/skills/core/audio-ducking/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/vidmoat/skills/main/skills/vidmoat/titles/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| audio-ducking | Pass | Pass | Pass |
| caption-styling | Pass | Pass | Pass |
| pacing | Pass | Pass | Pass |
| beat-sync | Pass | Pass | Pass |
| film-editor | Pass | Pass | Pass |
| camera-motion | Pass | Pass | Pass |
| speed-ramps | Pass | Pass | Pass |
| sound-designer | Pass | Pass | Warn |
| j-l-cuts | Pass | Pass | Pass |
| highlight-reel | Pass | Pass | Pass |
| music-bed | Pass | Pass | Pass |
| colour-grade | Pass | Pass | Pass |
| gaming-editor | Pass | Pass | Warn |
| audio-cleanup | Pass | Pass | Pass |
| titles | Pass | Pass | Pass |
| motion-designer | Pass | Pass | Pass |
| motion-graphics | Pass | Pass | Warn |
| long-to-shorts | Pass | Pass | Pass |
| colourist | Pass | Pass | Pass |
| shortform-strategist | Pass | Pass | Pass |

The sample covers 20 of 60 indexed listings, with 57 Pass, 3 Warn and 0 Fail across the three scanners. The three Warn cells are Snyk flags on sound-designer, gaming-editor and motion-graphics. The other 40 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 4,502 combined installs across 60 indexed listings; 8 GitHub stars; Apache-2.0; last pushed 2026-11-14. Counts drift over time.
- Only 20 of the 60 indexed listings carry a sampled security verdict above; the other 40 are unreviewed here.
- The repository uses dual licensing: skill prose and docs are CC-BY-4.0 (LICENSE-CONTENT) and code is Apache-2.0 (LICENSE); the repository metadata reports Apache-2.0.
- The README does not pin one universal installer: the plugin commands target Claude Code, and other clients copy folders into a skills directory themselves.
- Every skill has a path that needs nothing but ffmpeg, but the specialist skills assume an editing tool (or Vidmoat's commands) is present to apply them.

## Related

- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [Motion Video Director - Motion Graphics Skill Setup](/hermes/skills/catalog/mattypark-motion-graphics-skill-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill folder at a time; the full 60-listing suite is a lot to keep in any agent's skill list.
- Ask for the outcome, not the skill: the agent picks the right specialist from its description.
- Read a skill's Gotchas section before trusting its output on real footage; they encode failures learned in practice.
- Use the core skills with plain ffmpeg for a no-cost path; the vidmoat tier names Vidmoat editing commands but the craft carries to any editor.
- For production, pin an exact commit or a release archive and verify its checksum, per docs/consuming.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
