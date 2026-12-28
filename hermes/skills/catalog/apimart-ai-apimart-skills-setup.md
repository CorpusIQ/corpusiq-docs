---
title: "APIMart Media Skill - Image and Video Generation Setup"
description: "apimart-ai/apimart-skills: 0.1K combined installs across 1 listing; discover and call APIMart image and video models through a bundled local API client."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/apimart-ai-apimart-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "video generation", "media"]
---

# APIMart Media Skill - Setup Guide

**Source:** [apimart-ai/apimart-skills](https://www.skills.sh/apimart-ai/apimart-skills) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-08-06, a single skill under skills/apimart-generate-media with references, an agent spec and a bundled client script, 8 files.
**Category:** AI media generation (APIMart image and video model discovery and generation)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

apimart-ai/apimart-skills is a single agent skill for the APIMart media API. It discovers image and video models, reads each model's live Markdown documentation and compatibility schema, uploads reference images, and submits text-to-image, text-to-video or image-to-video generations through a bundled local API client. Async generation tasks are polled and resumed in place.

The repository ships a Chinese integration guide (docs/skill-integration-guide.zh-CN.md) that documents install, API key setup and update commands. The GitHub README itself was not fetched during the sweep.

## Installation

The GitHub README was not fetched during the sweep. The repository's Chinese integration guide documents the install; its Claude Code command is:

```bash
npx --yes skills@1.5.21 add https://github.com/apimart-ai/apimart-skills -g --agent claude-code --skill apimart-generate-media -y
```

The same command targets Codex or Cursor by changing the `--agent` value. Set `APIMART_API_KEY` in the environment (API_KEY is a legacy alias); the guide recommends unsetting it during install so the key is not inherited by an untrusted installer. As the skills.sh listing command, use `npx skills add apimart-ai/apimart-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| apimart-generate-media | 133 | Discover APIMart image and video models, read each model's live docs and schema, and submit image or video generations through the bundled client. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Calling a media API through an agent usually fails at the parameter level, because each model accepts a different set of options. This skill's compatibility-schema step makes the agent read what a model actually supports before submitting, which cuts the retry loop. The bundled local client keeps generation logic on the machine instead of asking the agent to hand-roll requests, and async task polling means long generations are resumed rather than restarted. For builders wiring image or video generation into a pipeline, it is a thin, focused layer over one provider.

## Usage

| You say | What happens |
|---|---|
| "Find an APIMart model for image generation" | Loads the skill and reads the model's live docs and compatibility schema. |
| "Generate an image from this prompt" | Submits a text-to-image job through the bundled local API client. |
| "Turn this image into a video" | Uploads the reference image and submits an image-to-video generation. |
| "Resume my APIMart generation task" | Checks the async task and resumes it where it left off. |
| "Edit this image" | Submits an edit generation with the local reference image. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/apimart-ai/apimart-skills/main/skills/apimart-generate-media/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and confirm `scripts/apimart-media.mjs` is alongside the SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| apimart-generate-media | Fail | Pass | Warn |

The single sampled listing carries 1 Pass (Socket), 1 Warn (Snyk) and 1 Fail (Gen Agent Trust Hub). Review the bundled API client and how it handles the APIMart API key before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 133 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-08-06. Counts drift over time.
- The GitHub README was not fetched during the sweep; install and capability detail here comes from the repository's Chinese integration guide and the SKILL.md description.
- The single listing carries a Gen Agent Trust Hub Fail; review the bundled API client before production use.
- The skill needs an APIMART_API_KEY, read from the environment.
- It is a single skill, not a suite; coverage is limited to APIMart media model discovery and generation.

## Related

- [Ultimate AI Media Generator - Image and Video Setup](/hermes/skills/catalog/zerolu-ultimate-ai-media-generator-skill-setup)
- [Article2Media - Article and Video to Visual Skills Setup](/hermes/skills/catalog/threerocks-article2media-setup)
- [Toosean Skills - Media and Utility Skill Suite Setup](/hermes/skills/catalog/toosean-skills-setup)
- [Varg AI Video Skills - 85 Video Skills Suite Setup](/hermes/skills/catalog/varghq-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Unset APIMART_API_KEY during install so an untrusted installer cannot inherit the key.
- Read each model's compatibility schema before submitting so parameters match what the model accepts.
- Poll async tasks through the bundled client rather than starting duplicate generations.
- Keep the API key in the environment only, never in chat, screenshots or source control.
- Confirm the scripts/apimart-media.mjs file is present after install before relying on the client.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
