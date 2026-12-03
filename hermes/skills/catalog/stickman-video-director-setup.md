---
title: "Stickman Video Director - Faceless Animated Video Setup"
description: "kaomei/stickman-video-director: 1.8K combined installs across 1 indexed listing, a skill for faceless YouTube, Shorts and TikTok stickman videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stickman-video-director-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "stickman animation", "faceless youtube", "tiktok"]
---

# Stickman Video Director - Setup Guide

**Source:** [kaomei/stickman-video-director](https://www.skills.sh/kaomei/stickman-video-director) via skills.sh - 1.8K combined installs across 1 indexed listing; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [kaomei/stickman-video-director](https://github.com/kaomei/stickman-video-director), 9,692 stars, MIT license, branch main, last pushed 2026-12-03, not archived. The single skill lives at skills/directing-stickman-videos/SKILL.md with a large asset tree of audio and preview media.

**Category:** Video creation - an agent skill that turns topics, articles or scripts into animated stickman videos for faceless channels

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 2 Pass, 1 Warn, 0 Fail verdicts across the three scanners; Snyk flags the single listing with a Warn.

Stickman Video Director by kaomei turns a topic, requirement, article or script into a stick figure animated video, for explainers, short stories and faceless YouTube, Shorts or TikTok content. It ships one skill, directing-stickman-videos, that covers a gallery of styles from minimal line art and retro TV to pixel art, rubber hose and meme animation, with voiceover, captions and sound effects.

The skill runs in two modes. Model Engine (A) delivers storyboards and standalone prompts or drives video generation models to produce finished clips; Code Engine (B, formerly Autopilot) generates layered assets, writes code and renders a narrated, captioned video locally. It works with Claude Code, Codex and any agent that can read and write files and run commands.

## Installation

```bash
npx skills add kaomei/stickman-video-director --skill directing-stickman-videos
```

The README's quick start is to let your agent run the setup and first-use flow by sending it the repo URL:

```text
Help me install this skill:
https://github.com/kaomei/stickman-video-director

After installation, read SKILL.md and tell me you're ready.
```

If the remote install times out on the large asset tree, clone sparsely and add the local copy:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/kaomei/stickman-video-director.git stickman-video-director
npx skills add ./stickman-video-director --skill directing-stickman-videos
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| directing-stickman-videos | 1,843 | Turn topics, articles or scripts into stickman animated videos with voiceover, captions and sound effects |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a single-skill reference for how far one well-scoped agent skill can carry an end-to-end creative pipeline. The skill encodes the whole production flow, from script and storyboard to style, voiceover, captions, sound effects and local rendering, so an agent can go from a rough idea to a finished video in one session. Its two engines are a clean split of the same director role into different execution strategies: Model Engine feeds prompts into video models, while Code Engine writes code to animate layered assets locally, which lets a builder pick the path that matches available tools and budget. The bundled asset library, hundreds of licensed sound effects and music tracks plus a thumbnail and publishing kit, shows how to ship reusable media and metadata so the agent does not have to source them on every run. It is also a useful pattern for faceless-channel automation, where the value is a repeatable script-to-render loop rather than any single video.

## Usage

| You say | What happens |
|---|---|
| "Turn this article into a stickman video" | The skill extracts the core conflict, writes a script and proposes a storyboard and style |
| "Use Code Engine (B), 8 minutes, style B1" | The agent prepares assets, writes code and renders a narrated, captioned video locally |
| "Use Model Engine (A), 30 seconds, style A3" | The agent delivers a story outline, an audio plan and self-contained prompts per scene |
| "Make a thumbnail and title" | The Thumbnail and Publishing Kit produces a 16:9 cover, five title variants and metadata |
| "Keep the character consistent" | Code Engine reuses image assets across scenes; Model Engine uses a character reference image |
| "Adjust just the intro" | The agent edits only that section while keeping the approved parts |

## Verification

Review the SKILL.md and the manual install reference before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/kaomei/stickman-video-director/main/skills/directing-stickman-videos/SKILL.md
curl -sL https://raw.githubusercontent.com/kaomei/stickman-video-director/main/skills/directing-stickman-videos/references/installation-troubleshooting.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| directing-stickman-videos | Pass | Pass | Warn |

Across the 1 sampled skill there are 2 Pass and 1 Warn cells. The single Warn comes from Snyk; the Gen Agent Trust Hub and Socket both pass.

## Limitations

- Snapshot data, verified 2026-12-03: 1,843 combined installs across 1 indexed listing; 9,692 GitHub stars; MIT license; last pushed 2026-12-03. Counts drift over time.
- Snyk flags the single listing with a Warn; re-check the security page before production use.
- Model Engine (A) consumes video generation credits on platforms such as Google Flow, and longer videos scale significantly in cost.
- Code Engine (B) needs an agent that can read and write files and run terminal commands, plus configured image and text-to-speech tools.
- Third-party music, sound effects and other assets remain subject to their own licenses and attribution requirements.

## Related

- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [ai-video-generation - AI Video Production (196K installs)](/hermes/skills/catalog/ai-video-generation-setup)
- [TikTok Video Skills - Short-Form Video Suite Setup](/hermes/skills/catalog/tiktok-video-skills-setup)
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Send the repo URL to your agent and let it run the setup and first-use flow before doing anything manual.
- For results closest to the demos, use Codex for Code Engine and Google Flow for Model Engine clips.
- Start with a short sample with audio to check style, captions and sound before rendering the full video.
- Use the sparse git clone plus a local `npx skills add ./...` path if the remote install times out on the large asset tree.
- The thumbnail kit needs an available image tool; if none is configured, the agent still delivers the text pack.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
