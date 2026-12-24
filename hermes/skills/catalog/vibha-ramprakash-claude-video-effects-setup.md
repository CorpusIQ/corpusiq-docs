---
title: "Claude Video Effects - Talking-Head Effects Setup"
description: "vibha-ramprakash/claude-video-effects: 0.3K combined installs across 1 listing; 56 free face-tracking video effects for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vibha-ramprakash-claude-video-effects-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "video", "video effects", "shorts", "reels"]
---

# Claude Video Effects - Setup Guide

**Source:** [vibha-ramprakash/claude-video-effects](https://www.skills.sh/vibha-ramprakash/claude-video-effects) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 1,667 stars, NOASSERTION license, `main` branch, last pushed 2026-12-04, one skill at `SKILL.md` in the repo root with fonts, models and an effects script, 29 files.
**Category:** Face-tracking video effects for short-form video
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

vibha-ramprakash/claude-video-effects ships 56 free viral video effects for Instagram Reels, TikTok and YouTube Shorts, made inside Claude Code. You drop a talking-head clip into Claude, type `/effects` and an effect name, and the skill does the rest: face tracking via OpenCV YuNet and person cut-out via MediaPipe Selfie Segmenter, with anything that would cover your face moved behind your head instead.

The effects are the free starter versions from Hop Studio, the author's paid AI video editing studio inside Claude. The repo is one SKILL.md plus fonts, models and an effects script; the first run sets itself up (about two minutes), installing ffmpeg and Python if they are missing. The README install path is a git clone into the skills directory.

## Installation

The README installs by cloning into the skills directory:

```bash
git clone https://github.com/Vibha-Ramprakash/claude-video-effects ~/.claude/skills/effects
```

Then restart Claude Code. The skills.sh listing command is `npx skills add vibha-ramprakash/claude-video-effects`, though the README carries none. The first run sets up ffmpeg and Python if missing, then renders `yourvideo_effects.mp4` next to the original.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| effects | 299 | Drop in a talking-head clip and type an effect name to add face-following overlays, captions and transitions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Short-form editing is a stack of real measurements: face tracking that follows the subject, layers that fall behind the head, and renders that keep audio intact. This skill packages 56 of those patterns as a single skill, so a Hermes agent told to "add orbit from 3 to 6 seconds" can produce the actual edit instead of describing one. Effects can be stacked in one go, and timing is given in plain words that the skill resolves to exact seconds.

The face-tracking approach is the reusable lesson: every effect follows the face, and anything that would cover it goes behind the head instead. That is a specific, transferable rule for any agent doing talking-head video. The repo is also transparent about its model stack, crediting OpenCV YuNet and MediaPipe Selfie Segmenter, which makes it easy to audit before running.

The license is the main caveat: free to use in your own videos including client work, but not to resell or repackage. A builder shipping this inside a product needs to check the PolyForm Shield terms first.

## Usage

| You say | What happens |
|---|---|
| "/effects orbit from 3 to 6 seconds" | The effect circles reels around the head, behind the top, for the given window. |
| "/effects spotlight when I say 'kill the lights'" | The lights drop and the speaker stays lit at the spoken cue. |
| "/effects comment-box at the end, typing CLAUDE" | An Instagram comment types itself and posts at the end. |
| "Add locked-on from 6 to 10s, then orbit to 13s." | The effects stack in sequence on one clip. |
| "/effects glass-widgets for the first 3 seconds" | Frosted glass widgets and artifacts float around the head at the start. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vibha-ramprakash/claude-video-effects/main/SKILL.md | head -12
```

After installing, restart Claude Code and confirm the skill registered by typing `/effects` with a short clip attached.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| effects | Warn | Pass | Fail |

The single indexed listing carries 1 Pass, 1 Warn and 1 Fail across the three scanners: a Gen Agent Trust Hub Warn and a Snyk Fail, with Socket passing. It runs a Python script and downloads model files on first use, so review the effects script and the security page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-24: 299 combined installs across 1 indexed listing; 1,667 GitHub stars; NOASSERTION license; last pushed 2026-12-04. Counts drift over time.
- GitHub reports NOASSERTION, but the README licenses the effects as PolyForm Shield 1.0.0: free to use in your own videos including client work, but not to resell, repackage or build into a competing product.
- The first run needs ffmpeg and Python, and sets them up automatically; the render is 1080p by default with 4K on request (slower).
- These are starter versions; they will not match the author's exact reel, and no sounds or captions are added.
- Only one indexed listing was sampled for the security verdicts above, and it carries a Fail.

## Related

- [Claude Reel Editor - Branded Reel Cutdown Setup](/hermes/skills/catalog/nicolapocock-claude-reel-editor-setup)
- [Take One - One-Line Video Studio Skill Setup](/hermes/skills/catalog/talsiach-take-one-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Vertical phone videos with you in frame work best; give Claude a folder of screenshots for the reels-based effects.
- Say timing in plain words like "when I say watch", and the skill finds the exact second.
- Use your real numbers in charts, counters and headlines rather than letting the skill invent them.
- Watch the result before you post; the effects draft and you approve.
- Ask for 4K explicitly only when you need it, since it renders slower than the 1080p default.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
