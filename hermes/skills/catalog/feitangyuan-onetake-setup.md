---
title: "Onetake - Motion Films Without Cuts Setup"
description: "feitangyuan/onetake: 1.7K combined installs across 1 listing; motion films that never cut, every beat growing from the last, made by a coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/feitangyuan-onetake-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "motion design", "video", "film production"]
---

# Onetake - Setup Guide

**Source:** [feitangyuan/onetake](https://www.skills.sh/feitangyuan/onetake) via skills.sh - 1.7K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 5,281 stars, NOASSERTION (the README and LICENSE state PolyForm Noncommercial 1.0.0), `main` branch, last pushed 2026-12-03, a single SKILL.md at the repo root with `lib/`, `scripts/`, `references/`, `templates/`, `cases/` and `gallery/` (123 files).
**Category:** Motion design / product film production
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Onetake is a Claude Agent Skill for motion films that never cut to the next slide: product launch films, teasers and feature demos where every beat grows out of the one before, on one continuous camera. Its single listing, onetake, carries 1,700 installs and 5,281 GitHub stars.

The method treats the boundary between two beats as the thing to design. At every cut point, something on screen survives and visibly becomes the next beat, and one camera holds the whole take. Continuity is measured, not hoped for: a probe script records what is on screen in every frame, finds each boundary and checks what carried across it, and a film whose beats replace each other fails before a human watches it.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add feitangyuan/onetake
```

The README installs by cloning into an agent skills directory:

```bash
# Claude Code
git clone https://github.com/feitangyuan/onetake.git ~/.claude/skills/onetake
# Codex / other agents that read skills
git clone https://github.com/feitangyuan/onetake.git ~/.agents/skills/onetake
```

Requires python3 with `playwright` (chromium), `numpy`, `scipy`, `Pillow`, `matplotlib` (`opencv-python` for reference analysis), `ffmpeg` and `node`. Narration adds `faster-whisper` and Kokoro TTS. Music is royalty-free by default.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| onetake | 1,700 | Motion films that never cut: product launch films and feature demos where every beat grows from the last. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent-generated motion video reads as a slideshow because scenes replace each other with nothing connecting them. Onetake gives a builder-facing agent a concrete, verifiable contract for continuity instead: a move library of measured springs, entrances, carries and camera paths, a beat sheet where every boundary names what survives it, and an oracle that rejects a film whose beats do not carry.

The verification loop is the reusable part for Hermes. A script scores continuity per boundary, fails uniform cadence, clipped audio and fast moves without motion blur, and only then does a human see the film. That pattern, a deterministic gate before the expensive human review, is exactly how an agent pipeline should treat any visual deliverable.

## Usage

| You say | What happens |
|---|---|
| "Make a 15 s launch video for my app" | Composes one HTML film on the move library and renders with motion blur. |
| "A UI reel for my product from these screenshots" | Rebuilds the interface in HTML and flies the camera through it. |
| "A feature demo, no screen recording" | Rebuilds each screen and animates the flow without capturing footage. |
| "My motion video feels like a slideshow, fix it" | Re-plans the beat sheet so something carries across every cut. |
| "Record this WebGL page as game footage" | step_record.py records on a stepped clock with real 180-degree shutter blur. |

## Verification

Confirm the skill file resolves on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/feitangyuan/onetake/main/SKILL.md | head -12
```

After install, run the built-in oracle on a draft (`probe.py` records each frame and checks continuity) before showing any film to a human.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| onetake | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. The skill passes the Gen Agent Trust Hub and Socket and carries a Warn on Snyk. Rendering runs local Python and Node and pulls model weights and fonts at setup time, so review the scripts and the dependency list before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 1,700 combined installs across 1 indexed listing; 5,281 GitHub stars; NOASSERTION license; last pushed 2026-12-03. Counts drift over time.
- GitHub reports NOASSERTION, but the README and LICENSE state PolyForm Noncommercial 1.0.0: free for personal, educational and research use, commercial use not permitted. Onetake Pro adds a commercial licence.
- The films' source code is not included; each case ships the finished film and a breakdown only.
- Rendering is dependency-heavy: playwright with chromium, numpy, scipy, Pillow, matplotlib, ffmpeg and node, plus faster-whisper and Kokoro TTS for narration.
- The 13 shipped cases were made while the skill was called ohmymotion, so early films show the old name.

## Related

- [Huashu Motion - Launch Film Production Setup](/hermes/skills/catalog/huashu-motion-setup)
- [Cinetic Skills - Motion Design for Coding Agents Setup](/hermes/skills/catalog/leonxlnx-cinetic-setup)
- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read references/ui-reel.md before a product reel; the method was measured across 30 reels.
- Draft at 1080p30 and only render finals at 4K60 to keep iteration fast.
- Use `--plate` rendering so rebuilt UI stays crisp while the camera creeps, and let `legible.py` gate text size.
- Run the oracle (`probe.py`) before a human review; it catches uniform cadence, clipped audio and blurless fast moves.
- Keep continuity score on the beat sheet so every boundary names what survives it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
