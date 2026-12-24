---
title: "Motion Graphics Skills - Code-Rendered Showreel Setup"
description: "mort1d/motion-graphics-skills: 0.3K combined installs across 1 listing; a skill that directs, animates, scores and renders motion videos from code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mort1d-motion-graphics-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "video", "showreel", "animation"]
---

# Motion Graphics Skills - Setup Guide

**Source:** [mort1d/motion-graphics-skills](https://www.skills.sh/mort1d/motion-graphics-skills) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 105 stars, MIT license per README (GitHub reports NOASSERTION), `main` branch, last pushed 2026-12-23, a single skill under `skills/motion-graphics/SKILL.md` with a bundled template and fonts, 86 files.
**Category:** Code-driven motion graphics and video production (direction, animation, scoring and MP4 rendering).
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

mort1d/motion-graphics-skills is a single agent skill that produces showreel-grade motion graphics from code, with an original soundtrack for every video. Give the agent a link, a repository, screenshots or clips, and it directs the film, animates it in code, composes the music and renders the MP4.

The skill directs before it builds: three concepts, one of nine looks, and a plan checked against your words. It reads a brand from a link, cuts footage on the beat, and critiques itself until every score reaches 8 of 10, then checks every frame.

## Installation

Install the skill from the skills.sh listing:

```bash
npx skills add Mort1d/motion-graphics-skills
```

As a Claude Code plugin, run `/plugin marketplace add Mort1d/motion-graphics-skills` then `/plugin install motion-graphics@motion-graphics-skills`. Works with Claude Code, Codex, Cursor, Gemini CLI, OpenCode and any agent that supports Agent Skills. Requirements: Node.js 22.4+, ffmpeg and Chrome, Edge or Chromium.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motion-graphics | 344 | Direct, animate, score and render a showreel-grade motion video from code. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A motion video usually needs a director, an animator, a sound designer and an editor. This skill compresses that into one code-driven pipeline where the agent plans before it builds and scores its own output, so a Hermes agent can produce a finished promo from a link or a set of clips without After Effects or a video generator.

The self-critique loop is the durable lesson: the skill fixes the worst issues until every score reaches 8 of 10, then checks every frame, which gives an agent concrete acceptance criteria instead of "make it look good". The plan check catches a mismatch between the words and the energy of the cut before a single frame renders.

## Usage

| You say | What happens |
|---|---|
| "Here is our site, a 20-second launch promo, energetic" | The skill reads the site, directs a concept and renders out/name.mp4. |
| "A 6-second logo sting, heavy and cinematic" | The skill animates the logo with an original score. |
| "Clips from a trip, a vertical reel with bold transitions" | The skill cuts on the beat and exports a 9:16 reel. |
| "Slow down the second scene" | The skill re-renders the project with the edit applied. |
| "Use my brand colours" | The skill reads the brand from the link or the files you give it. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Mort1d/motion-graphics-skills/main/skills/motion-graphics/SKILL.md | head -12
```

After installing, confirm the skill appears under `.claude/skills/` or `.agents/skills/`, and check Node.js, ffmpeg and a Chromium browser are available before rendering.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motion-graphics | Warn | Pass | Pass |

The sample covers the single indexed listing: 2 Pass and 1 Warn across the three scanners. The Gen Agent Trust Hub verdict is Warn, so read the skills.sh security page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-24: 344 combined installs across 1 indexed listing; 105 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- GitHub reports NOASSERTION while the README states MIT, so confirm the license before redistributing.
- Rendering needs Node.js 22.4+, ffmpeg and a Chromium browser; no npm packages, API keys, stock footage or AI video are required.
- A photoreal human face is outside the code-only approach.
- The bundled fonts are Montserrat and JetBrains Mono under the SIL Open Font License 1.1.

## Related

- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)
- [Slashskills - Reusable Agent Workflow Skills Setup](/hermes/skills/catalog/tushaarmehtaa-tushar-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give it a real link or files; facts come only from you or your site's public pages.
- Run it on a host with ffmpeg and Chromium so MP4 export works end to end.
- Expect out/name.mp4 at 60 fps and -14 LUFS, plus a project that re-renders with one command.
- Review the rendered MP4 before publishing; the skill scores itself but you have the final signoff.
- Keep the safe-zone and silent-audio checks in mind for vertical uploads.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
