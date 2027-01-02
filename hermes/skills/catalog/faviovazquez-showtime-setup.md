---
title: "Showtime - Local Video Studio for Coding Agents Setup"
description: "faviovazquez/showtime: 0.2K combined installs across 1 listing; a local video studio that renders agent-directed videos with no API keys."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/faviovazquez-showtime-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video", "motion graphics", "local render"]
---

# Showtime - Setup Guide

**Source:** [faviovazquez/showtime](https://www.skills.sh/faviovazquez/showtime) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 363 stars, MIT license, `main` branch, last pushed 2026-10-17, skill at `skills/showtime/SKILL.md` with docs and assets, 1,383 files.
**Category:** Local AI video generation and editing for coding agents
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 1 Warn, 2 Fail.

FavioVazquez/showtime is a local video studio for coding agents: describe a video in one sentence and the agent directs while your machine renders. It covers motion graphics, voice-over, music, sound design, captions, footage editing and platform exports, with no cloud AI services, no API keys and no uploads.

It works in Claude Code, Codex, Cursor, Devin, OpenCode and any agent that supports Agent Skills. Every request gets its own folder (`showtime-out/<name>-<timestamp>/`) with `final.mp4`, `poster.jpg`, `share.txt`, `exports/` and `work/`, and nothing is ever overwritten.

## Installation

Install the two prerequisites (uv and Node.js 24 or 22 LTS), restart your agent, then add showtime. In Claude Code:

```bash
/plugin marketplace add FavioVazquez/showtime
/plugin install showtime@showtime
```

For any agent that supports Agent Skills:

```bash
npx skills add FavioVazquez/showtime
```

Then ask for a video. The first run checks what is missing, tells you the download size and time, and runs setup once you say yes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| showtime | 182 | Makes, edits and finishes videos locally: promos, demos, tutorials, shorts, captions, voice-over, music and footage edits. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video requests are where coding agents usually hand off to a cloud service and a bill. Showtime keeps the whole job on the machine: the agent states its assumptions in one line, shows a first look as stills or a fast draft, renders, then checks the result with `showtime qa` before handing anything over.

The two-setting design is the reusable part for builders: quick or studio controls how much the agent asks before building, and quality or lean controls how much it checks afterwards. A critic reviews every finished video in quality mode and skips in lean mode, so the same skill scales from a quick draft to a publishable deliverable.

It also turns agent artifacts into media directly: a failing Playwright trace becomes a narrated bug-report video, a Claude Code session becomes a recap film, and a data stream becomes an X-ray film, all without exposing typed values or transcript text.

## Usage

| You say | What happens |
|---|---|
| "Make a 20-second launch video for this repo" | Directs a local render with voice-over and music, showing stills before the full-quality pass. |
| "Turn my raw screen recording into a demo" | Cuts ums, removes silences and tightens the talking-head footage. |
| "X-ray this instrument clip" | Draws the machine's inside on the frames its own sound says. |
| "Reframe this to vertical for TikTok" | Reframes and exports to the platform spec. |
| "Make a living diagram of this system" | Builds an isometric figure that explains the system over time. |
| "Show me options before you build" | Switches to studio mode and shows a concept, look, music bed and storyboard first. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/FavioVazquez/showtime/main/skills/showtime/SKILL.md | head -8
```

After installing, confirm the prerequisites are visible to your agent, then ask for a short test video to check the install end to end.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| showtime | Fail | Warn | Fail |

The sample covers the single indexed listing, with 0 Pass, 1 Warn and 2 Fail across the three scanners. The two Fail cells are Gen Agent Trust Hub and Snyk; the Warn is Socket. Re-check the skills.sh security page for showtime before production use.

## Limitations

- Snapshot data, verified 2027-01-01: 182 combined installs across 1 indexed listing; 363 GitHub stars; MIT; last pushed 2026-10-17. Counts drift over time.
- The single sampled verdict is Fail on two of three scanners, so treat the skill as pending your own review despite the MIT license and healthy star count.
- Rendering is local and heavy: the first setup downloads about 0.5 to 0.75 GB, and a full install occupies 1.4 to 1.8 GB in `~/.showtime`.
- Bigger pieces (the transcription model, Manim, music tracks) download the first time a video needs them.
- The repo is version 0.4 and early; install paths and flags have changed across recent releases.

## Related

- [FavStash AI Video Editing Skills - Video Studio Setup](/hermes/skills/catalog/alisadiq-ai-favstash-ai-video-editing-skills-setup)
- [Remotion Superpowers - Full Video Studio Setup](/hermes/skills/catalog/dojocodinglabs-remotion-superpowers-setup)
- [Universal Video Skills - AI Video Production Setup](/hermes/skills/catalog/svenkatreddy-universal-video-skills-setup)
- [Remotion Video Toolkit - Programmatic React Video Setup](/hermes/skills/catalog/shreefentsar-remotion-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say "show me options first" for studio mode, or "no crew" to keep the whole job in one session.
- Approve the first look (stills or fast draft) before the full-quality render to avoid wasting a long render.
- Run `showtime qa` yourself on anything you are about to publish; quality mode does it by default, lean does not.
- Start with a 5-second test video to check the install before committing to a bigger job.
- The repo name is case-sensitive in the plugin command (FavioVazquez/showtime), while the skills.sh listing is lowercase faviovazquez.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
