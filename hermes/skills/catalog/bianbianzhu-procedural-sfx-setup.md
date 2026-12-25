---
title: "Procedural SFX - Code-Synthesized Sound Effects Setup"
description: "bianbianzhu/procedural-sfx: 0.2K combined installs across 1 listing; synthesize sound effects from numpy/scipy and mix them under video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bianbianzhu-procedural-sfx-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "sound effects", "procedural audio", "ffmpeg"]
---

# Procedural SFX - Setup Guide

**Source:** [bianbianzhu/procedural-sfx](https://www.skills.sh/bianbianzhu/procedural-sfx) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-09-30, one skill at `skills/procedural-sfx/SKILL.md` with `scripts/`, `references/`, `assets/` and an `agents/` manifest, 22 files.
**Category:** Procedural sound effects synthesis and frame-accurate mixing (numpy/scipy, no sample libraries).
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

bianbianzhu/procedural-sfx is a single agent skill that synthesizes sound effects from code (numpy and scipy, no sample libraries) and mixes them frame-accurately under video or animation. It ships 18 built-in recipes (impacts, footsteps, whooshes, UI sounds, gunshots, explosions, sci-fi and ambience beds), an event-driven stereo mixer with voice ducking and a masking report, and analysis tools so an agent that cannot listen can still check its sounds by numbers.

Because every sound is generated from noise, sine waves, filters and envelopes, the output carries no third-party sample licences and renders identically on every run. It targets stylized work (animation, explainers, UI, motion graphics, game prototypes) rather than photoreal film foley.

## Installation

Install the skill with the skills CLI, interactively or non-interactively:

```bash
npx skills add bianbianzhu/procedural-sfx
npx skills add bianbianzhu/procedural-sfx --agent claude-code -y
npx skills add bianbianzhu/procedural-sfx --agent claude-code -g -y
```

Or copy `skills/procedural-sfx/` into the agent's skills directory. Runtime dependencies: Python 3.9 or newer with `numpy`, `scipy` and `soundfile` (install with `pip install -r skills/procedural-sfx/scripts/requirements.txt`); ffmpeg 4.2 or newer is optional, for loudness mastering and muxing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| procedural-sfx | 185 | Synthesize sound effects from code, mix them frame-accurately under video with ducking and masking checks, and master to a loudness target. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Audio is the part of code-rendered video most agents skip, and the alternative (licensed sample libraries) carries licence risk. This skill makes sound procedural, deterministic and licence-clean, so a Hermes agent can score an explainer or game prototype without a sample library. The "check by numbers" loop matters specifically for agents, which cannot listen: attack time, ring time, spectral centroid and band balance stand in for ears.

The frame-accurate event model (event times taken from the same constants that drive the animation) is the right pattern for keeping audio in sync with picture.

## Usage

| You say | What happens |
|---|---|
| "Add footsteps and a door slam to my animation" | Loads the skill, picks recipes, and writes an events.json keyed to the animation's own timing. |
| "Generate a laser sound from code" | Renders the laser recipe and checks it by numbers before placing it. |
| "Mix these effects under my video" | Runs the mixer and muxes the result under the video, replacing its audio. |
| "Make my mix loud enough for social" | Masters the mix to the -14 LUFS target with a true-peak check. |
| "Check my sounds before I ship" | Runs analysis and hands off the not-ear-tuned table for human listening. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bianbianzhu/procedural-sfx/main/skills/procedural-sfx/SKILL.md | head -8
```

After installing, run `python scripts/check_env.py` from the skill directory to confirm numpy, scipy and soundfile are present.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| procedural-sfx | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-24: 185 combined installs across 1 indexed listing; 1 GitHub star; MIT; last pushed 2026-09-30. Counts drift over time.
- Single skill, single listing; the Green tier reflects one sampled skill.
- Requires Python 3.9 or newer with numpy, scipy and soundfile; ffmpeg 4.2 or newer for mastering and muxing.
- Built for stylized work; photoreal foley is better served by recorded samples (the mixer accepts file events as a hybrid).
- Some recipes are marked "starting point" (measured, not ear-tuned), so hand off for listening before release.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Motion Video Director - Motion Graphics Skill Setup](/hermes/skills/catalog/mattypark-motion-graphics-skill-setup)
- [Sonilo Skills - Music, SFX and Dubbing for Video](/hermes/skills/catalog/sonilo-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `render_sfx.py --list` to see the 18 built-in recipes before designing a new one.
- Use `analyze.py` to measure each sound; the agent cannot listen, so trust the numbers.
- Vary repeated sounds (pitch, level, pan) so footsteps and gunfire do not sound cloned.
- Take event times from the same constants that drive the animation.
- Hand off the "not ear-tuned yet" table to a human for final listening.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
