---
title: "Create Promo Video - Remotion Skill Setup"
description: "alentodorov/create-promo-video: 0.3K combined installs across 1 listing; a Remotion skill that generates TikTok-style promo videos from your codebase."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alentodorov-create-promo-video-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "video", "promo"]
---

# Create Promo Video - Setup Guide

**Source:** [alentodorov/create-promo-video](https://www.skills.sh/alentodorov/create-promo-video) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 11 stars, no LICENSE file, `main` branch, last pushed 2026-01-20, skill at `create-promo-video/SKILL.md` at the repo root, 5 files, archived.
**Category:** Promo video generation with Remotion for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

alentodorov/create-promo-video is a single Claude skill that generates promotional short videos for a software project using Remotion. It acts as a videographer and motion designer: it analyzes the codebase to understand what the project does, extracts branding such as colors and fonts, and generates a Remotion project in a video/ subfolder.

The generated composition follows a hook, product showcase and call-to-action structure, and renders in portrait (9x16) for TikTok, Shorts and Reels or landscape (16x9) for YouTube, X and LinkedIn. The repo is archived, so treat it as a reference implementation rather than an actively maintained project.

## Installation

The README carries no `npx skills add` line; it installs via the findskill CLI or a manual copy. The skills.sh listing command is `npx skills add alentodorov/create-promo-video`. Using findskill:

```bash
npx findskill install create-promo-video
```

Or download the repo and add the `create-promo-video` folder to your agent's skills directory, for example `.codex/skills/` or `.gemini/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-promo-video | 259 | Generate a Remotion-based promo video for a project in portrait or landscape. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A promo video is a whole production pipeline in miniature: understand the project, pull its branding, write a script, build a composition, render in the right aspect ratio. This skill compresses that into a single agent action, which is exactly the kind of multi-step creative task a Hermes agent should be able to hand to a skill rather than improvise each time.

The interactive editing loop matters too: the skill sets up a local Remotion Studio where the builder can preview changes live, tweak props through visual controls, and edit the code directly for custom animations. That keeps the human in control over the final look instead of accepting a one-shot render.

Because the repo is archived, the codebase analysis and Remotion setup are best treated as a pattern to adapt, not a dependency to build on long-term.

## Usage

| You say | What happens |
|---|---|
| "Make a promo video for this project" | Loads create-promo-video and analyzes the codebase for purpose and branding. |
| "Render it for TikTok" | Generates a portrait 9x16 composition and renders it. |
| "Render a YouTube version" | Generates a landscape 16x9 composition. |
| "Let me tweak the colors and text" | Opens Remotion Studio with live preview and prop controls. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alentodorov/create-promo-video/main/create-promo-video/SKILL.md | head -12
```

After installing, confirm the skill folder is present in your agent's skills directory, and note that the generated Remotion project lives in a video/ subfolder of your project.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-promo-video | Pass | Pass | Pass |

The single sampled skill passes all three scanners with zero Warn or Fail verdicts. It is a prompt-and-config skill over Remotion with no shipped runtime beyond the generated project, which matches the clean verdicts.

## Limitations

- Snapshot data, verified 2026-12-23: 259 combined installs across 1 indexed listing; 11 GitHub stars; no LICENSE file; last pushed 2026-01-20. Counts drift over time.
- The repository is archived, so it will not receive updates or fixes.
- There is no LICENSE file in the tree, so redistribution terms are unclear.
- The generated video project depends on Remotion, which the builder must have available to render.

## Related

- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Bang Motion Skill - Agent Motion Graphics Setup](/hermes/skills/catalog/bang-motion-setup)
- [Remotion Ads - Instagram Reels and Carousel Ad Setup](/hermes/skills/catalog/maartenlouis-remotion-ads-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the repo as a reference since it is archived, and vendor the SKILL.md if you build on it.
- Pick the aspect ratio up front: 9x16 for Shorts and Reels, 16x9 for YouTube and LinkedIn.
- Use the Remotion Studio preview to iterate on props before a full render.
- Extract branding from the codebase first so the video matches the project's look.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
