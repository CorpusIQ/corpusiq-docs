---
title: "PixVerse Skills - Image and Video Generation Setup"
description: "pixverseai/skills: 1,156 installs across 2 listings; agent skills that generate and edit images and videos with the PixVerse CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pixverseai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "image generation", "pixverse"]
---

# PixVerse AI Skills - Setup Guide

**Source:** [pixverseai/skills](https://www.skills.sh/pixverseai/skills) via skills.sh - 1.2K combined installs across 2 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [pixverseai/skills](https://github.com/pixverseai/skills), 68 stars, MIT license, branch main, last pushed 2026-11-25, not archived. One skill entrypoint at skills/SKILL.md routes each task to capability, workflow, reference and script files under skills/.

**Category:** Image and Video Generation Skills - a PixVerse CLI agent skill library covering image, video, speech and music generation plus MiniApps and Canvas workflows.

**Quality Tier:** 🟠 Orange. 2 of 2 skills sampled: 4 Pass, 1 Warn, 1 Fail verdicts across the three scanners. Snyk returned Fail on pixverse-ai-image-and-video-generator and Warn on pixverse.

PixVerse CLI is a UI-free version of pixverse.ai: the same models, parameters and capabilities are exposed as CLI commands with structured JSON output. This repository ships skill files that teach an agent which flags to pass, which models support which parameters, how to chain commands into multi-step pipelines and how to handle errors. The entrypoint is skills/SKILL.md, which routes each task to the single capability or workflow file it needs; the linked Markdown files are supporting instructions, not separately installed commands.

The library documents CLI 1.4.24. Capability queries such as `pixverse capabilities create --model v6 --json` run offline and need no login, while Canvas nodes and MiniApp schemas are live and must be discovered at request time. Generation runs on the user's PixVerse account and credits, so the website's subscription and credit system applies.

The skills/scripts/ directory holds update helpers and a storyboard media helper that requires ImageMagick and ffmpeg. A community project, pixverse-character-pipeline, builds on the CLI to turn one speaker image plus a YAML config into multi-language talking-head videos.

## Installation

```bash
# Install the CLI (Node.js 22.12 or later)
npm install -g pixverse

# Authenticate (CLI access requires a subscription)
pixverse auth login

# Create a video
pixverse create video --prompt "A cat astronaut floating in space" --json
```

The skills are Markdown files under skills/ in this repository; fetch them from skills.sh or clone the repository so the agent can read skills/SKILL.md. Pass --json for machine-readable results.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pixverse-ai-image-and-video-generator | 1,153 | Generate and edit images, videos, speech, and music with the PixVerse CLI; run effect templates, MiniApps, and Canvas workflows. |
| pixverse | 3 | Shim listing that points at the same skills/SKILL.md entrypoint; no separate SKILL.md in the repository tree. |

Both indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Agents that call a media-generation API need to know more than the command name: which flags a model supports, which parameters apply to which mode, and how to recover when a task is still processing. This skill encodes that knowledge as routed Markdown, so an agent loads one capability or workflow file instead of a wall of API documentation. The workflow files are the useful part, because they turn multi-step deliverables such as text-to-video or storyboard-to-final-edit into an ordered procedure the agent can follow. The execution contract separates generation from waiting and recovery, which is where naive integrations fail. Because generation runs on the user's PixVerse account and credits, the skill keeps the agent honest about authentication and cost before it submits work. For builders, the tradeoff is a paid, account-bound tool rather than a local renderer; this documents a remote service, not a library you can run offline.

## Usage

| You say | What happens |
|---|---|
| "Create a video of a cat astronaut in space" | pixverse create video runs with --json and returns the task output. |
| "Animate this image" | The image-to-video pipeline walks the agent through reference handling and video generation. |
| "Generate a voiceover for this" | The create-voice capability adds speech with the requested voice settings. |
| "Make a soundtrack" | The create-music capability composes and returns audio. |
| "Turn this text into a finished video" | The text-to-video pipeline chains generation into a completed clip. |
| "Build a four-shot storyboard and final edit" | The storyboard-to-video workflow produces a storyboard and renders the edit. |

## Verification

```bash
# Confirm the CLI is installed and authenticated
pixverse --version
pixverse auth status --json
# Read the skill entrypoint before install
curl -s https://raw.githubusercontent.com/pixverseai/skills/main/skills/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-06) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pixverse-ai-image-and-video-generator | Pass | Pass | Fail |
| pixverse | Pass | Pass | Warn |

Of the 6 sampled cells, 4 are Pass, 1 is Warn, and 1 is Fail (the Snyk Fail sits on pixverse-ai-image-and-video-generator).

## Limitations

- Snapshot data, verified 2026-12-06: 1,156 combined installs across 2 indexed listings; 68 GitHub stars; MIT license; last pushed 2026-11-25. Counts drift over time.
- Only two indexed listings exist: the main generator skill and a 3-install pixverse shim, so nearly all installs sit on the single generator listing.
- Generation work consumes PixVerse credits and requires a subscribed account; the skill cannot produce media without an authenticated, paid login.
- The pixverse shim (3 installs) has no separate SKILL.md in the tree; it points at the same skills/SKILL.md entrypoint.
- The library documents CLI 1.4.24; capabilities and Canvas and MiniApp schemas are live, so older installs may need an upgrade.

## Related

- [Video Spec Builder - Shot List to Render Setup](/hermes/skills/catalog/video-spec-builder-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at skills/SKILL.md and follow only the links a task needs; do not load the whole catalog.
- Query the live CLI for capability and model IDs (`pixverse capabilities create --model v6 --json`) instead of trusting a static table.
- Always pass --json so the agent can parse structured output instead of prose.
- Read references/execution-contract.md once before running a creation chain for output shapes, waiting and recovery.
- Run `python3 -m unittest discover -s tests -v` for the offline regression suite; it exercises the recipes without generating media or consuming credits.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
