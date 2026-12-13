---
title: "E-Commerce Video Skills - Product Video Setup"
description: "Setup guide for iart-ai/ecommerce-video-skills: 5.7K combined installs across 3 indexed listings; AI skills that generate ecommerce product video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "video", "ecommerce", "motion graphics"]
---

# E-Commerce Video Skills - Setup Guide

**Source:** [iart-ai/ecommerce-video-skills](https://www.skills.sh/iart-ai/ecommerce-video-skills) via skills.sh - 5.7K combined installs across 3 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 20 stars, MIT license, `main` branch, last pushed 2026-12-08. Skills live under `skills/<name>/SKILL.md` with `references/` folders per skill and helper scripts under `scripts/`.

**Category:** Ecommerce and product video generation skills (product demos, sale promos, photo slideshows)

**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 8 Pass, 0 Warn, 1 Fail.

iart-ai builds the AI motion-video agent iart.ai, and ecommerce-video-skills is one of a 19-pack open-source collection of video-generation skills. This pack ships three skills that turn static assets - product screenshots, price and offer data, and folders of photos - into finished video, with no screen recording required.

The three skills map to the three core ecommerce video jobs: product-demo-video animates static screenshots into a polished demo, promo-video builds short sale spots with a discount reveal and price strike-through, and photo-slideshow turns a folder of photos into a finished video with Ken Burns motion. Two of the three (photo-slideshow and promo-video) carry the bulk of the 5.7K combined installs.

## Installation

Install the pack with the skills CLI, or add it as a Claude Code plugin marketplace:

```bash
npx skills add iart-ai/ecommerce-video-skills
```

```text
/plugin marketplace add iart-ai/ecommerce-video-skills
/plugin install ecommerce-video-skills
```

The skills run in Claude Code, Cursor, Codex and 40+ agents. The full agent runs at iart.ai.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| photo-slideshow | 2,859 | Turn a folder of photos into a video with per-photo Ken Burns motion, beat-synced transitions, mixed aspect ratios and captions. |
| promo-video | 2,792 | Build a short sale spot with a discount reveal, was-to-now price strike-through, promo code, countdown and CTA, batched across products. |
| product-demo-video | 1 | Turn static product or app screenshots into an animated demo with device frames, cursor clicks, zoom-to-region and callouts. |

All 3 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These skills encode a full video-production pipeline rather than a thin wrapper over an ffmpeg call: photo-slideshow handles per-photo Ken Burns motion, beat-synced timing, mixed aspect ratios and captioning, while product-demo-video builds device frames, a synthetic cursor with click ripple, zoom-to-region and callout annotations. A Hermes agent can drive marketing and content workflows end to end - from a screenshot or a CSV of offers to a rendered, captioned video - without handing off to a human editor.

promo-video is the most agent-friendly piece: it templates a single offer arc (discount reveal, strike-through, code, urgency, CTA) across many products, pulling prices from a data source, so one prompt can batch-render a whole catalog of promos. The skills are MIT licensed and small enough to read in full, which makes them a useful reference for anyone building their own video-generation skill.

## Usage

| You say | What happens |
|---|---|
| "Make a photo slideshow from this folder" | photo-slideshow builds a video with Ken Burns motion and beat-synced transitions. |
| "Turn these dashboard screenshots into a demo" | product-demo-video animates the screenshots with device frames, cursor clicks and callouts. |
| "Create a Black Friday promo at 40% off" | promo-video builds the discount reveal, price strike-through and countdown. |
| "Batch a promo across my offers CSV" | promo-video templates the offer arc across many products, pulling prices from the data. |
| "Add a promo code reveal with a countdown" | promo-video layers in the code, urgency and CTA. |
| "Animate a cursor click onto this screenshot" | product-demo-video adds a synthetic cursor and click ripple to the frame. |

## Verification

Confirm the skills landed, then fetch one SKILL.md from the `main` branch to review before use (returns 200):

```bash
ls -la skills/  # or the agent's skills directory
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/iart-ai/ecommerce-video-skills/main/skills/photo-slideshow/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| photo-slideshow | Pass | Pass | Pass |
| promo-video | Pass | Pass | Pass |
| product-demo-video | Pass | Pass | Fail |

All 3 indexed listings are sampled; product-demo-video carries a Snyk Fail.

## Limitations

- Snapshot data, verified Dec 13, 2026: 5,652 combined installs across 3 indexed listings; 20 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- product-demo-video carries a Snyk Fail (1 of 3 skills); review it on skills.sh before production use.
- The repo is small (20 stars) and one of a 19-pack collection; support and maintenance scale is limited.
- The skills generate video from static assets (screenshots, prices, image folders), not from live screen recordings.
- Only 3 skills are indexed; the other 18 packs in the collection cover adjacent niches but are out of scope here.

## Related

- [ai-video-generation - AI Video Production (196K installs)](/hermes/skills/catalog/ai-video-generation-setup)
- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with npx skills add for a standalone skill set, or /plugin marketplace add to manage it inside Claude Code.
- Use product-demo-video for UI walkthroughs from screenshots: it animates a cursor and click ripple, so you do not need a screen recording.
- Batch promo-video across a CSV of offers to render many sale videos from a single template.
- Drop photos into one folder and let photo-slideshow handle mixed aspect ratios, captions and intro/outro cards.
- Review product-demo-video's Snyk finding on skills.sh before shipping that skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
