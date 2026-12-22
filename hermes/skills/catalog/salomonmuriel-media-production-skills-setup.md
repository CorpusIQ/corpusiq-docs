---
title: "Media Production Skills - Video Production Suite Setup"
description: "salomonmuriel/media-production-skills: 0.2K combined installs across 2 listings; director-level Remotion video, voice, image and sound skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/salomonmuriel-media-production-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video production", "remotion", "media"]
---

# Media Production Skills - Setup Guide

**Source:** [salomonmuriel/media-production-skills](https://www.skills.sh/salomonmuriel/media-production-skills) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 9 stars, MIT license, `main` branch, last pushed 2026-11-02, five skill directories under `skills/<name>/SKILL.md` (video-director, sound-design, scriptwriting, image-generation, voice-direction) with templates and scripts (132 files).
**Category:** Media production / video
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Media Production Skills is a set of five agent skills that turn Claude into a director-level video, voice, image, sound and script producer. Only two are indexed on skills.sh, `video-director` and `sound-design`, but the repo also ships `scriptwriting`, `voice-direction` and `image-generation`, which `video-director` orchestrates for a full film.

The skills encode a straight-through production process with measured craft rules instead of vibes: noise-floor gates for synthetic voices, spring damping ratios, caption timing and loudness targets, all with numbers. There is a single review pass by three read-only critics (Director, Picture, Taste), and an explicit anti-AI pass that strips AI mannerisms from scripts. The README is explicit that generated imagery is never treated as evidence and no numbers or testimonials are invented.

## Installation

These skills defer to the official Remotion skills for the API, so install those first:

```bash
npx skills add remotion-dev/skills
```

Then install this set. As a Claude Code plugin:

```
/plugin marketplace add salomonMuriel/media-production-skills
/plugin install media-production@media-production-skills
```

With the skills CLI:

```bash
npx skills add salomonMuriel/media-production-skills
```

Or copy the folders into your skills directory:

```bash
git clone https://github.com/salomonMuriel/media-production-skills
cp -R media-production-skills/skills/* ~/.claude/skills/
```

The skills.sh listing slug is lowercase `salomonmuriel`, while the README's own commands use `salomonMuriel`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-director | 135 | Director-level video production in Remotion: launch and promo films, demos, motion graphics, social cuts and delivery. |
| sound-design | 32 | Music, sound effects, mixing and loudness for podcasts, apps and games, mastered to platform loudness targets. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Video is a domain where agents usually stop at "generate a script and maybe some images." This suite goes further by encoding a full render pipeline in Remotion and, critically, by measuring what the agent cannot see or hear. Critics confirm motion claims on frame strips because AI video judges sample about 1 fps, and audio rests on measured reports rather than the model's guesses.

The honesty rules are the transferable part: no invented numbers or testimonials, generated imagery is never evidence, and every money-spending script has a `--dry-run`. For any agent that produces media or marketing content, those three constraints prevent exactly the failure modes that get agents into trouble.

The single-review design is also worth noting: after the draft render, three read-only critics look once, the fixes go in, and the film is done, instead of an open-ended polish loop.

## Usage

| You say | What happens |
|---|---|
| "Make a 45 second launch video for this product" | `video-director` runs the brief through storyboard, motion design, render and delivery. |
| "Caption this interview for social" | `video-director` produces the captioned cut for Reels, Shorts, TikTok or LinkedIn. |
| "Write a 30 second ad script" | `scriptwriting` produces a script with an anti-AI pass and writing-for-the-ear structure. |
| "Find a warm Colombian Spanish voice" | `voice-direction` casts and directs an AI voice with a feeling-to-settings matrix. |
| "Score music for my podcast" | `sound-design` analyzes music, syncs picture to beats and masters to loudness targets. |
| "Generate a consistent cast of characters" | `image-generation` produces consistent characters with locked style suffixes. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/salomonmuriel/media-production-skills/main/skills/video-director/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/salomonmuriel/media-production-skills/main/skills/sound-design/SKILL.md | head -12
```

Requirements are uv for the self-contained Python scripts, ffmpeg and ffprobe with loudnorm, and Node 20 or newer plus pnpm for Remotion projects.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-director | Pass | Pass | Pass |
| sound-design | Pass | Warn | Pass |

The sample covers all 2 indexed listings, with 5 Pass, 1 Warn and 0 Fail. The single Warn is `sound-design` on Socket; Gen Agent Trust Hub and Snyk are Pass on both. Every script that spends money has a `--dry-run`, and the skills make network calls only to the AI and audio providers you configure with API keys.

## Limitations

- Snapshot data, verified 2026-12-21: 167 combined installs across 2 indexed listings; 9 GitHub stars; MIT license; last pushed 2026-11-02. Counts drift over time.
- The repo ships five skills but only two (`video-director`, `sound-design`) are indexed on skills.sh; `scriptwriting`, `voice-direction` and `image-generation` are unindexed.
- Video sound comes from the separate cinetic skill's score workflow, installed by copying `skills/cinetic` at a pinned commit, with earshot in its own virtualenv.
- Remotion is free for individuals and small companies; larger companies need a company license.
- `sound-design` carries a Socket Warn; read the skill before production use.

## Related

- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Glebis Claude Skills - Solopreneur Skill Library](/hermes/skills/catalog/glebis-claude-skills-setup)
- [Roblox Game Dev Skills - Claude Code Suite Setup](/hermes/skills/catalog/roblox-game-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy `skills/video-director/assets/project-template/` into your repo as `video/` and fill `CREATIVE.md` from the template to start a film.
- Run every money-spending script with `--dry-run` first to preview the request without cost.
- Keep the anti-AI pass in the loop; it removes explanatory text the picture already says and lazy visual defaults.
- Connect only the API keys for the tools you use (ElevenLabs, OpenAI, OpenRouter), and leave the rest unset.
- Check the Remotion license before commercial use if your company is above the free tier.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
