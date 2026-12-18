---
title: "Stickman Video Director - AI Animation Skill Setup"
description: "doorlessai/stickman-video-director: 3.0K combined installs across 1 listing; turn scripts into stickman MP4 videos across 20 styles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/doorlessai-stickman-video-director-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "video", "animation", "content creation"]
---

# Stickman Video Director - Setup Guide

**Source:** [doorlessai/stickman-video-director](https://www.skills.sh/doorlessai/stickman-video-director) via skills.sh - 3.0K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 12,451 stars, MIT license, `main` branch, last pushed 2026-12-17, one skill at `skills/directing-stickman-videos/SKILL.md` with references, assets, and tests (2,831 files).
**Category:** AI video generation / animation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Stickman Video Director turns topics, notes, articles, or scripts into finished 2D stickman and whiteboard animated MP4 videos for explainers, short stories, faceless YouTube, Shorts, and TikTok. One skill, directing-stickman-videos, covers 20 styles ranging from minimal line art and VideoScribe-style whiteboard to Greek myth, retro CRT, pixel art, and Ghibli.

The skill runs in two modes. Model Engine (A) produces storyboards and video-model prompts for platforms like Google Flow, while Code Engine (B, Autopilot) renders voiced, captioned, SFX-mixed videos locally through FFmpeg, including zero-API pure-code styles. The README positions it as a free, MIT-licensed alternative to faceless-video SaaS tools, built for Claude Code, Codex, and any agent that can read and write files and run commands.

## Installation

The README installs the skill by asking your agent to set it up from the repo URL, and it carries no `npx skills` line. The skills.sh listing command is:

```bash
npx skills add doorlessai/stickman-video-director
```

The README's own install path is to send this to your agent:

```text
Help me install this skill:
https://github.com/doorlessai/stickman-video-director

After installation, read SKILL.md and tell me you're ready.
```

If the terminal install times out, the repo ships a manual installation guide at `skills/directing-stickman-videos/references/installation-troubleshooting.md`. Code Engine (B) needs local image generation and rendering tools, and Model Engine (A) needs a logged-in video platform with credits before automatic production.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| directing-stickman-videos | 3,036 | Turn topics, notes, articles, or scripts into finished 2D stickman and whiteboard animated MP4 videos across 20 styles for explainers, faceless YouTube, Shorts, and TikTok; Model Engine (A) for storyboards and video-model prompts, Code Engine (B) renders voiced, captioned, SFX-mixed videos locally via FFmpeg. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a worked example of an agent-orchestrated media pipeline: one skill directs an agent through scripting, storyboarding, asset preparation, code-driven animation, captions, audio, and a local render. For Hermes builders shipping video content, it is a reusable template for wrapping FFmpeg and image tooling behind a single instruction set.

The two-engine design maps cleanly onto agent capabilities. Code Engine (B) uses the agent's coding quota to animate layered assets and render locally with zero video-model credits, while Model Engine (A) hands prompts to an external video model. That split lets you pick the engine that matches your cost and tooling, and the 20s voiced preview gate keeps the agent from rendering a full video before you approve the style.

The publishing layer is the bonus: after the render, the same skill produces a thumbnail, five title variants, a description, and a pinned-comment hook in one pass, closing the loop from script to publish-ready video.

## Usage

| You say | What happens |
|---|---|
| "Turn this article into a stickman video" | The skill extracts the core conflict, writes a 3-second hook, and structures the story to the chosen style and length. |
| "Make an 8-minute explainer in Minimal Line Art" | Code Engine (B) checks local tools, then writes a script plus a 20s voiced preview for approval before rendering the full video. |
| "Make a 30-second video in Prehistoric Cave style" | Model Engine (A) returns a story outline, audio plan, and storyboard, then self-contained prompts for each scene. |
| "Add a thumbnail, title, and description" | The Thumbnail and Publishing Kit generates a matched 16:9 thumbnail, title variants, tags, and a pinned-comment hook. |
| "Fix the third scene but keep the rest" | The agent adjusts just that section while keeping the approved parts. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/doorlessai/stickman-video-director/main/skills/directing-stickman-videos/SKILL.md | head -12
```

The skill directory also ships a `references/` folder (installation troubleshooting, YouTube title formats, an audio library reference) and a `tests/` folder with narrative-blueprint and runtime checks.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| directing-stickman-videos | Pass | Pass | Warn |

The single sampled listing carries Pass on the Gen Agent Trust Hub and Socket, and Warn on Snyk. The README states the pipeline runs locally with Python, Node.js, and FFmpeg with zero telemetry, and optional API keys are read strictly from environment variables when configured.

## Limitations

- Snapshot data, verified 2026-12-18: 3,036 combined installs across 1 indexed listing; 12,451 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- Model Engine (A) consumes video-model generation credits that scale with video length and re-rolls; Code Engine (B) still needs basic image and text-to-speech tooling configured.
- The skill is free under MIT, but connected services cost money: the agent's plan, image and voice APIs, and video generation credits on external platforms.
- Image generation requires an available tool and cost approval; if unavailable, the agent still delivers the text pack but not the thumbnail art.
- Third-party music, sound effects, and assets remain subject to their own licenses and attribution requirements.

## Related

- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup)
- [Seedance 2.0 Skills - AI Video Prompt Suite Setup](/hermes/skills/catalog/emily2040-seedance-2-0-setup)
- [MoneyPrinterTurbo - AI Short Video Generator Setup](/hermes/skills/catalog/harry0703-moneyprinterturbo-setup)
- [Claude Animation Skills - 16 Motion Styles Setup](/hermes/skills/catalog/claude-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with Code Engine (B) if you have coding quota but no video-model credits; it renders locally for zero API cost.
- Always approve the 20s voiced preview before letting the agent render the full video.
- For character consistency in Model Engine (A), keep a stick-figure reference image and reuse it across clips.
- Run the finishing kit only after the final cut is confirmed; thumbnail and title prompts work best against the approved art style.
- Keep optional API keys in environment variables only; the skill never stores them in the repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
