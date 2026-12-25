---
title: "Ultimate AI Media Generator - Image and Video Setup"
description: "zerolu/ultimate-ai-media-generator-skill: 0.4K combined installs across 1 listing; an AI image, video, audio and music generation skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zerolu-ultimate-ai-media-generator-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "ai image", "ai video", "media generation"]
---

# Ultimate AI Media Generator - Setup Guide

**Source:** [zerolu/ultimate-ai-media-generator-skill](https://www.skills.sh/zerolu/ultimate-ai-media-generator-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 133 stars, MIT license, `main` branch, last pushed 2026-09-08, single skill at the repository root (`SKILL.md` plus a `scripts/`, `src/cyberbara_cli/` and `workflows/` tree), 27 files.
**Category:** AI media generation (image, video, audio and music via the CyberBara API)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

zerolu/ultimate-ai-media-generator-skill is an open-source skill that lets an AI agent generate images, videos, sound effects and music on its own. It drives the CyberBara Public API v1, with support for models such as Nano Banana 2, Sora 2, Seedance, Kling, HappyHorse and Suno across text-to-image, text-to-video, text-to-audio and text-to-music scenes.

The skill is credit-aware: it quotes credits before submission, checks balance and usage, and returns task IDs and final media URLs. It also ships workflow templates for AI PPT, AI SEO article and AI comic drama production, plus a curated prompt library.

## Installation

The README installs with the skills CLI and then configures a free CyberBara API key:

```bash
# List and install from the repository
npx skills add ZeroLu/Ultimate-AI-Media-Generator-Skill --list
npx skills add ZeroLu/Ultimate-AI-Media-Generator-Skill --all
```

Get a free key at cyberbara.com/settings/apikeys and store it once:

```bash
python3 scripts/cyberbara_api.py setup-api-key "<your_api_key>"
```

The key is stored at ~/.config/cyberbara/api_key, so you do not need to export it each session. You can also skip the key step and read the SKILL.md directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ultimate-ai-media-generator-skill | 397 | Generate and monitor CyberBara image, video, audio and music tasks end-to-end. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Media generation is expensive and easy to waste on prompts that miss. This skill turns a vague "make me a video" into a credit-aware flow: quote first, decide, then generate and poll to completion, returning a final media URL. For a Hermes agent that bills by outcome, that means predictable spend instead of blind API calls.

The prompt library is the differentiator for builders: curated, production-ready prompts mean an agent does not have to invent stable prompting for image, video, audio or music scenes. The workflow templates (slides, SEO article covers, comic drama) extend the same single skill to multi-step media jobs.

The skill is a single listing, so routing is trivial: install it once and let any model the user points at CyberBara do the generation. The cost guard sits in the skill itself, not in the agent, which keeps the guardrail consistent across Claude Code, Codex, OpenClaw, Cursor and other platforms.

## Usage

| You say | What happens |
|---|---|
| "Generate an image of a kitten" | Quotes credits, creates a nano-banana image task, and returns the URL. |
| "Make a short promo video" | Creates a seedance or sora text-to-video task and polls to completion. |
| "Check my credit balance" | Reads the CyberBara balance and recent usage records. |
| "Quote before generating" | Returns estimated credits and can_afford before submission. |
| "Add a sound effect" | Creates a suno text-to-audio task and returns the audio URL. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zerolu/ultimate-ai-media-generator-skill/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md for the full command reference.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ultimate-ai-media-generator-skill | Pass | Warn | Pass |

The single sampled skill carries one Warn (Socket) and two Pass cells (Gen Agent Trust Hub, Snyk), with no Fail verdicts. Re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 397 combined installs across 1 indexed listing; 133 GitHub stars; MIT; last pushed 2026-09-08. Counts drift over time.
- The README writes the source as ZeroLu/Ultimate-AI-Media-Generator-Skill while skills.sh lists lowercase zerolu/ultimate-ai-media-generator-skill; both resolve to the same repository.
- Generation is paid through CyberBara credits; quote before submitting so spend stays predictable.
- One listing only, so the skill's scope is media generation rather than a multi-skill suite.

## Related

- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Higgsfield Skills - AI Video & Image Generation](/hermes/skills/catalog/higgsfield-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Quote credits before every batch or long generation so a job does not overspend.
- Store the API key once with setup-api-key instead of exporting it each session.
- Default cover images to nano-banana-2-lite unless the user asks for a specific model.
- Ask for the final media URL, not just the task ID, so the output is ready to use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
