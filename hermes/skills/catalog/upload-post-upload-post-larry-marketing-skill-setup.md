---
title: "Upload-Post Larry Marketing Skill - TikTok Instagram Setup"
description: "upload-post/upload-post-larry-marketing-skill: 0.2K combined installs across 1 listing; AI-powered TikTok and Instagram slideshow marketing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/upload-post-upload-post-larry-marketing-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "tiktok", "instagram", "social media marketing"]
---

# Upload-Post Larry Marketing Skill - Setup Guide

**Source:** [upload-post/upload-post-larry-marketing-skill](https://www.skills.sh/upload-post/upload-post-larry-marketing-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 51 stars, MIT license, `main` branch, last pushed 2026-11-30, a root `SKILL.md` plus `scripts/` and `references/` (28 files).
**Category:** Social media marketing / TikTok + Instagram
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 1 Warn, 2 Fail.

Upload-Post Larry Marketing Skill automates a TikTok and Instagram slideshow marketing pipeline with AI: research competitors, generate slideshow images, overlay text, post to 10+ platforms at once via the Upload-Post API, and track analytics in a daily feedback loop. It is based on Larry's methodology that reached 7M+ views and $670/month MRR.

The skill ships a Node.js toolchain: onboarding and config validation, slide generation, node-canvas text overlays, multi-platform posting, analytics checking, and a daily report that applies a views-versus-conversions diagnostic to decide whether to scale, fix the CTA, fix the hooks, or reset.

## Installation

Install as a skill:

```bash
npx skills add Upload-Post/upload-post-larry-marketing-skill
```

Or clone directly and install the canvas dependency:

```bash
git clone https://github.com/Upload-Post/upload-post-larry-marketing-skill.git
npm install canvas
```

Initialize the workspace and validate the config:

```bash
node scripts/onboarding.js --init --dir tiktok-marketing/
node scripts/onboarding.js --validate --config tiktok-marketing/config.json
```

Prerequisites: Node.js 18+, node-canvas, an Upload-Post account, and an image-generation API key (OpenAI, Stability AI, Replicate, or local images). Fill `tiktok-marketing/config.json` with your app details and keys before generating.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tiktok-app-marketing | 241 | Automating TikTok and Instagram slideshow marketing: research competitors, generate slides, overlay text, post to 10+ platforms, track analytics. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Social media marketing is a loop, not a one-off: generate, post, measure, then change something. This skill encodes that loop as a pipeline of Node scripts and, crucially, a daily report that turns analytics into one of four actions (scale it, fix the CTA, fix the hooks, or full reset). An agent following it stops posting into the void and starts iterating on data.

The Upload-Post API is the part that makes the loop possible: one call posts to TikTok, Instagram, YouTube, LinkedIn, X, Threads, Pinterest, Reddit, and Bluesky, and every post gets a request_id for tracking. That collapses what would otherwise be nine separate platform integrations into one dependency.

For a builder, the skill is also a cautionary example: it carries Fail verdicts on two scanners, so it is a review-before-use package rather than a drop-in. The reference files (slide structure, analytics loop, RevenueCat) carry the methodology worth borrowing.

## Usage

| You say | What happens |
|---|---|
| "Generate a 6-slide TikTok post about my app" | Runs generate-slides.js with a prompts file to create slideshow images. |
| "Add text overlays sized for viral slides" | Runs add-text-overlay.js with node-canvas sizing from 100+ viral posts. |
| "Post to TikTok and Instagram at once" | Runs post-to-platforms.js through the Upload-Post API. |
| "Show me yesterday's per-post analytics" | Runs check-analytics.js for platform stats and upload history. |
| "What should I change today based on the data?" | Runs daily-report.js and applies the views-versus-conversions diagnostic. |
| "Track downloads to paying users" | Uses the RevenueCat integration for full-funnel conversion tracking. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Upload-Post/upload-post-larry-marketing-skill/main/SKILL.md | head -12
```

The repo ships scripts for onboarding, slide generation, text overlay, posting, and analytics, plus reference files for slide structure and the analytics loop.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tiktok-app-marketing | Fail | Warn | Fail |

The sample covers the single indexed listing. tiktok-app-marketing carries a Fail on the Gen Agent Trust Hub and Snyk, and a Warn on Socket. The scripts post to external platforms and require API keys, so review them before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 241 combined installs across 1 indexed listing; 51 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The skill carries Fail verdicts on the Gen Agent Trust Hub and Snyk; review the scripts before production use.
- The pipeline requires Upload-Post and image-generation API keys and cannot run without them.
- The results cited in the README come from Larry's methodology and are not guaranteed outcomes.
- competitor-research.js is marked a placeholder in the README, so that step is not fully implemented.

## Related

- [Terminal Skills - Open-Source Agent Skills Library](/hermes/skills/catalog/terminalskills-setup)
- [Upload-Post Skill - Social Media Uploads Setup](/hermes/skills/catalog/upload-post-upload-post-skill-setup)
- [Cloudinary Skills - Media API for Agents](/hermes/skills/catalog/cloudinary-dev-skills-setup)
- [LLM Wiki - Local Knowledge API Client Setup](/hermes/skills/catalog/llm-wiki-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always use portrait 9:16 to fill the TikTok screen.
- Use gpt-image-1.5 if on OpenAI; never gpt-image-1, which the README calls a massive quality difference.
- Post 3 times a day minimum; consistency beats sporadic viral hits.
- Cross-post the same content to more platforms for more surface area.
- Keep keys in config.json and never paste them into prompts or commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
