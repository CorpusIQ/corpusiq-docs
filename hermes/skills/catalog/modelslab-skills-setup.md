---
title: "ModelsLab Skills - AI Image and Video Generation Setup"
description: "modelslab/skills: 1.1K combined installs across 13 listings; skills for ModelsLab image, video, audio and 3D generation plus the API control plane."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/modelslab-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "ai image generation", "ai video", "3d generation", "modelslab"]
---

# ModelsLab Skills - Setup Guide

**Source:** [modelslab/skills](https://www.skills.sh/modelslab/skills) via skills.sh - 1.1K combined installs across 13 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 14 stars, MIT license, `main` branch, last pushed 2026-02-21, one skill per top-level folder (`<skill>/SKILL.md`), 15 files.
**Category:** AI media generation (image, video, audio, 3D) and the ModelsLab API control plane
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 35 Pass, 4 Warn, 0 Fail.

ModelsLab's official agent skills wrap its AI API platform, which covers image, video, audio and 3D generation plus a control-plane API for accounts, billing and model discovery. The generation skills call models like FLUX, CogVideoX and voice cloning through a single API key, and the control-plane skills let an agent bootstrap its own account, rotate API keys and manage billing headlessly.

Each skill is a short SKILL.md in its own top-level folder. Installation is a single `npx skills add` command; the only prerequisite is an API key from modelslab.com.

## Installation

```bash
npx skills add modelslab/skills --all
```

Install specific skills by name:

```bash
npx skills add modelslab/skills --skill modelslab-image-generation --skill modelslab-video-generation
```

Target specific agents with `npx skills add modelslab/skills --all -a claude-code -a cursor`. Get an API key from the ModelsLab dashboard before generating.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| modelslab-interior-design | 190 | AI interior design, room decoration and space transformation for virtual staging and renovation planning. |
| modelslab-3d-generation | 100 | Generate 3D models from text or convert 2D images to 3D for game assets and prototypes. |
| modelslab-video-generation | 98 | Generate videos from text or animate static images with models like CogVideoX. |
| modelslab-image-editing | 94 | Background removal, upscaling and AI image editing for e-commerce and real estate photos. |
| modelslab-deepfake | 86 | High-quality face swapping in images and videos for entertainment and character variations. |
| modelslab-image-generation | 77 | Generate AI images from text or transform existing ones across 10,000+ models. |
| modelslab-audio-generation | 73 | Generate speech, music and sound effects with voice cloning. |
| modelslab-webhooks | 66 | Handle async operations with real-time webhook notifications for batch jobs. |
| modelslab-sdk-usage | 64 | Official SDKs for Python, TypeScript, PHP, Go and Dart with type safety. |
| modelslab-model-discovery | 63 | Search 50,000+ models, check usage analytics and monitor generation history. |
| modelslab-billing-subscriptions | 62 | Manage billing, wallet balance, payment methods, subscriptions and coupons. |
| modelslab-account-management | 59 | Signup, login, API key CRUD and team management via the Agent Control Plane API. |
| modelslab-chat-generation | 58 | Chat with 60+ LLM models through the OpenAI-compatible Chat Completions API. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

ModelsLab is one API surface for a wide range of media models, and this suite turns that surface into inspectable skill folders instead of ad hoc curl calls. The generation skills are thin wrappers over documented endpoints, so an agent can switch between image, video, audio and 3D models without holding a separate integration per provider.

The more interesting half for builders is the Agent Control Plane: account-management and billing-subscriptions let an agent sign up, create and rotate API keys, read the wallet balance and manage subscriptions headlessly. That is a complete bootstrap-and-operate loop in skills, which is rare among media suites. model-discovery closes the loop by searching the model catalog and monitoring usage and cost.

For Hermes agents, the webhooks skill matters for async generation: batch jobs signal completion through webhooks rather than blocking the agent. The trade-off is plain: every generation call is billed against a ModelsLab account, so the API key is the one hard dependency and spend is visible in the billing skill.

## Usage

| You say | What happens |
|---|---|
| "Generate an image of a sunset over mountains" | modelslab-image-generation calls the ModelsLab image API. |
| "Create a video of a spaceship flying through space" | modelslab-video-generation animates from text. |
| "Remove the background from this product photo" | modelslab-image-editing runs background removal. |
| "Sign up for a ModelsLab account and create an API key" | modelslab-account-management runs headless signup and key creation. |
| "Check my wallet balance and fund it if low" | modelslab-billing-subscriptions reads and tops up the wallet. |
| "Find the best Flux image models" | modelslab-model-discovery searches the model catalog. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/modelslab/skills/main/image-generation/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/modelslab/skills/main/video-generation/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| modelslab-interior-design | Pass | Pass | Pass |
| modelslab-3d-generation | Pass | Pass | Pass |
| modelslab-video-generation | Pass | Pass | Pass |
| modelslab-image-editing | Pass | Pass | Pass |
| modelslab-deepfake | Pass | Pass | Pass |
| modelslab-image-generation | Pass | Pass | Pass |
| modelslab-audio-generation | Pass | Pass | Warn |
| modelslab-webhooks | Pass | Pass | Pass |
| modelslab-sdk-usage | Pass | Pass | Pass |
| modelslab-model-discovery | Pass | Pass | Warn |
| modelslab-billing-subscriptions | Pass | Pass | Warn |
| modelslab-account-management | Pass | Pass | Warn |
| modelslab-chat-generation | Pass | Pass | Pass |

The sample covers all 13 indexed listings with 35 Pass, 4 Warn and 0 Fail across the three scanners. The four Warn cells are modelslab-audio-generation, modelslab-model-discovery, modelslab-billing-subscriptions and modelslab-account-management (all Snyk).

## Limitations

- Snapshot data, verified 2026-12-26: 1,090 combined installs across 13 indexed listings; 14 GitHub stars; MIT; last pushed 2026-02-21. Counts drift over time.
- Generation calls are billed against a ModelsLab account, so every skill needs a valid API key.
- The deepfake and face-swap skill raises consent and misuse considerations; review its scope before use.
- modelslab-chat-generation is indexed and in the tree but not described in the README's Available Skills tables.
- Last pushed 2026-02-21, so the repository has not been updated recently.

## Related

- [Vidu Skills - AI Video Generation Setup](/hermes/skills/catalog/shengshu-ai-vidu-skills-setup)
- [Ultimate AI Media Generator - Image and Video Setup](/hermes/skills/catalog/zerolu-ultimate-ai-media-generator-skill-setup)
- [Varg AI Video Skills - 85 Video Skills Suite Setup](/hermes/skills/catalog/varghq-skills-setup)
- [Article2Media - Article and Video to Visual Skills Setup](/hermes/skills/catalog/threerocks-article2media-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install individual skills with `--skill` to keep the list short; `--all` installs the whole control plane.
- Keep the API key in the ModelsLab dashboard, not in a skill file; the skills never store secrets.
- Use webhooks for batch jobs so async generation does not block the agent.
- Prefer the SDK skill for type-safe integration in your language.
- Read the billing skill before automating recharge so spend stays under your control.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
