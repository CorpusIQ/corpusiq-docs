---
title: "Magic Hour AI Media Skills - Setup Guide"
description: "magichourhq/skills: 1.3K combined installs across 23 listings; AI image, video and audio generation skills using Magic Hour MCP or API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/magichourhq-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "ai image", "media generation"]
---

# Magic Hour AI Media Skills - Setup Guide

**Source:** [magichourhq/skills](https://www.skills.sh/magichourhq/skills) via skills.sh - 1.3K combined installs across 23 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-12-29, 23 skills under `skills/<name>/SKILL.md` plus `distribution/` copies and an `mcp.json`, 163 files.
**Category:** AI media generation (images, video and audio) via Magic Hour MCP, CLI or API
**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

magichourhq/skills is a collection of 23 AI media skills for Codex, Claude Code and other agents. Each skill guides the creative decisions for one workflow and creates media with Magic Hour through the creation MCP, the `mh` CLI, or API requests. Installing a skill does not authenticate an account; generation uses Magic Hour credits.

The suite spans image-to-video, face and body swaps, character consistency, talking portraits, music videos, brand and campaign kits, thumbnails, and a programmatic Remotion route. A dedicated ai-media-quality-review skill inspects finished output before delivery.

## Installation

Install one skill by name with the skills CLI:

```bash
npx skills add magichourhq/skills --skill magic-hour-image-to-video
```

Install the whole collection:

```bash
npx skills add magichourhq/skills --skill '*'
```

As a Claude Code plugin, run `/plugin install magic-hour --marketplace magichourhq/skills` to add every skill plus a Magic Hour connection, then sign in. For terminal agents, install the Magic Hour CLI (`brew install magichourhq/tap/mh`) and authenticate with `mh login`. A Magic Hour account and API key is otherwise required; skills themselves are free to install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| magic-hour-image-to-video | 76 | Animate a supplied product photo, portrait, character, artwork or scene with Magic Hour. |
| ai-video-generation | 72 | Create finished AI videos, routing approved images to motion, Talking Photo, Lip Sync and Video Translator. |
| magic-hour-character-consistency | 66 | Keep a recurring character recognizable across Magic Hour images, storyboards and video shots. |
| ai-media-quality-review | 66 | Inspect generated images, video and audio before delivery with metadata, contact-sheet and black-frame checks. |
| magic-hour-face-swap | 65 | Put a supplied face into an existing video or photo while preserving performance, shot and cast. |
| magic-hour-character-replace | 63 | Replace a subject in an existing video or transfer its performance onto a reference character. |
| magic-hour-media | 61 | Create, edit or retrieve media: songs, speech, voice cloning, image animation, lip sync and dubbing. |
| magic-hour-talking-video | 60 | Make a still portrait speak from supplied audio, or lip-sync existing video to replacement audio. |
| magic-hour-product-visuals | 58 | Create or edit product images with controlled composition, geometry, branding and copy space. |
| magic-hour-image-editing | 58 | Edit an existing image or apply the same edit to a folder of images with Magic Hour. |
| magic-hour-video-editing | 57 | Edit or repurpose footage with generative visual edits, subtitles, and precise trims, crops or joins. |
| magic-hour-thumbnails | 56 | Create readable, truthful video thumbnails and covers, testing composition at small display size. |
| magic-hour-body-swap | 55 | Place a supplied person into a scene image, preserving identity and checking pose, scale and contact. |
| creator-video-remix | 55 | Turn a reference video, format or creative premise into an original finished short. |
| magic-hour-text-to-video | 54 | Turn an idea into a short video when no exact identity or starting frame is required. |
| magic-hour-music-video | 54 | Turn a supplied song or instrumental into a visualizer, music video or performance clip. |
| magic-hour-marketplace-images | 54 | Build a product listing image set with a clean main image, detail and lifestyle shots. |
| magic-hour-campaign-kit | 54 | Finish a product ad with exact copy and layout or create coordinated assets from one reference. |

The remaining 5 indexed listings range from 6 to 53 installs.

## Why This Matters for Hermes Agents

Media generation is easy to ask for and easy to get wrong: a face swap that drifts, a thumbnail nobody can read at feed size, or a render that never gets inspected before posting. This collection packages each Magic Hour workflow as a task-scoped skill, so a Hermes agent gets the routing, reference handling and finishing rules for a job instead of inventing them per request.

The skills also enforce a cheap-before-expensive discipline: routes are chosen against the live tool schema and the agent's budget, and the ai-media-quality-review skill measures a finished file before delivery. For builders, the split between free-to-install skills and credit-based generation keeps costs predictable and separate from workflow knowledge.

## Usage

| You say | What happens |
|---|---|
| "Animate my product photo" | Loads magic-hour-image-to-video and animates an approved still, editing only for a needed visual change. |
| "Put my face on the performer in this clip" | Loads magic-hour-face-swap and preserves the original performance, shot and cast. |
| "Turn this song into a music video" | Loads magic-hour-music-video and builds a visualizer or performance clip from the supplied track. |
| "Keep my character consistent across scenes" | Loads magic-hour-character-consistency and reviews continuity across shots. |
| "Review this render before I post it" | Loads ai-media-quality-review and runs metadata, contact-sheet and black-frame checks. |
| "Make three new hooks for this ad" | Loads magic-hour-ad-variants and reuses accepted footage to finish named variants. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/magichourhq/skills/main/skills/magic-hour-image-to-video/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/magichourhq/skills/main/skills/magic-hour-media/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and connect the Magic Hour MCP or API before generating.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| magic-hour-image-to-video | Pass | Pass | Warn |
| ai-video-generation | Pass | Pass | Fail |
| magic-hour-character-consistency | Pass | Pass | Pass |
| ai-media-quality-review | Pass | Pass | Warn |
| magic-hour-face-swap | Pass | Pass | Pass |
| magic-hour-character-replace | Pass | Pass | Pass |
| magic-hour-media | Pass | Pass | Warn |
| magic-hour-talking-video | Pass | Pass | Pass |
| magic-hour-product-visuals | Pass | Pass | Warn |
| magic-hour-image-editing | Pass | Pass | Pass |
| magic-hour-video-editing | Pass | Pass | Pass |
| magic-hour-thumbnails | Pass | Pass | Pass |
| magic-hour-body-swap | Pass | Pass | Pass |
| creator-video-remix | Pass | Pass | Pass |
| magic-hour-text-to-video | Pass | Pass | Pass |
| magic-hour-music-video | Pass | Pass | Pass |
| magic-hour-marketplace-images | Pass | Pass | Pass |
| magic-hour-campaign-kit | Pass | Pass | Pass |
| magic-hour-brand-kit | Pass | Pass | Pass |
| magic-hour-explainer-video | Pass | Pass | Warn |

The sample covers 20 of 23 indexed listings, with 54 Pass, 5 Warn and 1 Fail across the three scanners. The single Fail cell lands in ai-video-generation (Snyk); the other three listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 1,276 combined installs across 23 indexed listings; 22 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- Only 20 of the 23 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Skills are free to install but generation uses Magic Hour credits, and most workflows need a Magic Hour account, API key or MCP connection.
- The repository ships duplicate skill copies under distribution/ for Copilot and Hermes packaging, so the tree is larger than the 23 source skills.

## Related

- [Higgsfield Skills - AI Video & Image Generation](/hermes/skills/catalog/higgsfield-skills-setup)
- [APIMart Media Skill - Image and Video Generation Setup](/hermes/skills/catalog/apimart-ai-apimart-skills-setup)
- [Skills Collective AI Media - Image & Video Generation](/hermes/skills/catalog/skills-collective-ai-media-setup)
- [Ultimate AI Media Generator - Image and Video Setup](/hermes/skills/catalog/zerolu-ultimate-ai-media-generator-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Approve a still before video and read the cost estimate before a batch or a long render.
- Pair ai-media-quality-review with any generation skill so every render is measured before it ships.
- Reuse saved references and accepted work across jobs instead of paying to recreate them.
- Keep the Magic Hour MCP connected only when a job needs generation; installing a skill does not authenticate an account.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
