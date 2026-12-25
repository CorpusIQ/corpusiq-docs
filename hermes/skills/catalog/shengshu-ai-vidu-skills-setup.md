---
title: "Vidu Skills - AI Video Generation Setup"
description: "shengshu-ai/vidu-skills: 0.4K combined installs across 1 listing; generate and deliver Vidu videos, images and speech through vidu-cli."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shengshu-ai-vidu-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "video generation", "text to video"]
---

# Vidu Skills - Setup Guide

**Source:** [shengshu-ai/vidu-skills](https://www.skills.sh/shengshu-ai/vidu-skills) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 86 stars, no LICENSE file, `main` branch, last pushed 2026-10-29, single SKILL.md at the repo root with reference docs under `references/`, 15 files.
**Category:** AI video, image and speech generation through the Vidu API
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

ShengShu AI publishes the Vidu skill, which generates and delivers Vidu videos, images and speech through the `vidu-cli` command-line tool. It covers text-to-image, text-to-video, image and head-tail-to-video, reference-to-video, TTS and lip-sync, video compose, task management and personal voice cloning. Skill 1.5.0 requires vidu-cli v0.2.36 or newer and a Vidu API token.

The skill uses the host's available command execution tool, with no batch orchestration dependency. Generation runs on Vidu's servers, so prompts, local media and task parameters are sent to the Vidu API; the README asks you to confirm that is acceptable before use.

## Installation

Install the skill, then install vidu-cli:

```bash
npx skills add shengshu-ai/vidu-skills
clawhub install github:shengshu-ai/vidu-skills
```

vidu-cli needs Node.js 14 or newer and version v0.2.36 or later:

```bash
npm install -g vidu-cli@latest
vidu-cli --version
```

If the reported CLI version is older than v0.2.36, upgrade before using the skill. Legacy fallback command flows are not maintained.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vidu-skills | 408 | Generate and deliver Vidu videos, images and speech, and manage tasks, reference assets, creations and cloned voices through vidu-cli. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video and image generation is a natural fit for agent automation because the CLI is deterministic: tasks submit with explicit model versions, durations and resolutions, and IDs for tasks, voices and pagination must come from prior responses rather than being invented. That predictability lets a Hermes agent chain a quote, a submission and a download without guessing.

The skill also exposes cost control as commands. Cost and quota endpoints let an agent quote a generation, a TTS call, a lip-sync or an upscale before committing credits, which matters when a builder pays per generation and wants predictable spend.

For agents running in a mainland China or overseas context, the base URL and token source differ, so the skill keeps credentials in environment variables (`VIDU_TOKEN`, `VIDU_BASE_URL`) and documents both regions.

## Usage

| You say | What happens |
|---|---|
| "Make a 5 second video of a cat running" | Submits a text2video task, waits, and downloads the output. |
| "Turn this photo into a video" | Submits an img2video task with the image and a transition. |
| "Narrate this script" | Lists official voices, then runs tts with the selected voice ID. |
| "How much will this generation cost?" | Quotes credits with task cost before submitting. |
| "Upscale this video to 4k" | Quotes the upscale, then submits with the same source and settings. |
| "Clone my voice" | Creates a personal voice, then uses the ready voice for TTS. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shengshu-ai/vidu-skills/main/SKILL.md | head -8
```

After installing vidu-cli, confirm the version meets the v0.2.36 minimum before running the skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vidu-skills | Pass | Pass | Warn |

The sample covers the single indexed listing, with 2 Pass and 1 Warn across the three scanners. The Warn cell lands in Snyk. The skill sends user content to Vidu's servers, so review Vidu's terms and privacy policy and use a limited-scope token where possible.

## Limitations

- Snapshot data, verified 2026-12-24: 408 combined installs across 1 indexed listing; 86 GitHub stars; no LICENSE file; last pushed 2026-10-29. Counts drift over time.
- No LICENSE file ships in the repo, so treat it as source-available rather than under a stated OSI license.
- Skill 1.5.0 requires vidu-cli v0.2.36 or newer; older CLI versions are not supported.
- Prompts, local media and task parameters are sent to Vidu's servers, and voice recordings are uploaded for review and cloning.
- Generation needs a Vidu API token from vidu.cn (mainland China) or vidu.com (overseas).

## Related

- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup)
- [Deep Research Skill - Citation-Tracked Research Setup](/hermes/skills/catalog/claude-deep-research-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Check `vidu-cli --version` first and upgrade if it is below v0.2.36.
- Set `VIDU_BASE_URL` to the overseas endpoint if you use vidu.com rather than vidu.cn.
- Quote cost before submitting a batch or a long render.
- Use `task get --details` to inspect a task, and read `state` separately from `ok`.
- Prefer a directory output for multi-artifact tasks or TTS with subtitle JSON.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
