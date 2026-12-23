---
title: "spirit-sh Superpowers - Belt CLI AI Skills Setup"
description: "spirit-sh/superpowers: 19.2K combined installs across 85 listings; belt CLI agent skills for image, video, audio, 3D, LLMs, search and social."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/spirit-sh-superpowers-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "belt cli", "image generation", "video generation"]
---

# spirit-sh Superpowers - Setup Guide

**Source:** [spirit-sh/superpowers](https://www.skills.sh/spirit-sh/superpowers) via skills.sh - 19.2K combined installs across 85 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-12-22, skill layout split across `tools/`, `sdk/` and `guides/` with one SKILL.md per capability, 139 files.
**Category:** belt CLI agent skills (image, video, audio, 3D, LLM, search, social, utilities)
**Quality Tier:** 🟠 Orange. 20 of 85 sampled skills, 3 scanners each: 37 Pass, 1 Warn, 21 Fail.

spirit-sh/superpowers is a collection of machine instructions for LLM agents built around the inference.sh belt CLI. Each skill covers one capability or model family: generating and editing images and video, running LLMs, searching the web, posting to social, and driving cloud sandboxes. The skills follow the ASD-STE100 writing style, one instruction per sentence with exact commands and explicit rules.

The repo is organized into three trees: `tools/` holds one skill per capability, `sdk/` holds the JavaScript and Python SDKs plus app building, and `guides/` holds design, video, writing, social and product workflows. The top listings are the entry-point CLI and the image, LLM and video skills that wrap specific model families (FLUX, Gemini, GPT, Veo, HeyGen, Kling and more).

## Installation

```bash
npx skills add spirit-sh/superpowers
```

Install a single skill with `npx skills add spirit-sh/superpowers@<skill>`. For Claude Code, use the plugin route: `/plugin marketplace add spirit-sh/superpowers` then `/plugin install superpowers@spirit-sh-superpowers`. Manual install: `cp -r tools/* sdk/* guides/* ~/.claude/skills/`. Before use, install the CLI (see `cli-install.md`), log in with `belt login`, and list apps with `belt app list`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| infsh-cli | 1,161 | Run cloud AI apps (image, video, LLM, search, 3D, Twitter) through the belt CLI. |
| nano-banana-2 | 821 | Generate and edit images with Google Gemini Nano Banana 2.1 via the belt CLI. |
| llm-models | 821 | Call Claude, Gemini, Kimi and GLM through one input format on the belt CLI. |
| javascript-sdk | 821 | Build agents and call any model with the JavaScript/TypeScript SDK (@inferencesh/sdk). |
| python-sdk | 634 | Build agents and run AI apps with the Python SDK (pip install inferencesh). |
| inferencesh-app-development | 585 | Develop apps on inference.sh; no counterpart in the current tree (sdk/building-apps covers app building). |
| image-upscaling | 585 | Upscale and raise image resolution with Real-ESRGAN, Topaz and FLUX upscalers. |
| image-editing | 585 | Edit images (object removal, background swap, outpainting, product cutouts) via Bria, Reve and Phota. |
| heygen | 585 | Make avatar videos, talking photos, lipsync, translation and voice clones via HeyGen apps. |
| gpt-image | 585 | Generate and edit images with OpenAI GPT-Image-2.6 through the belt CLI. |
| gemini | 585 | Run Google Gemini chat apps (Vertex AI) on inference.sh with the belt CLI. |
| image-to-video | 585 | Turn still images into video by choosing the right app and motion prompt. |
| happyhorse | 585 | Generate and edit video with Alibaba HappyHorse 1.0 apps via the belt CLI. |
| gpt | 585 | Run OpenAI GPT apps (GPT-6 Astra, Sol, Luna) through the belt CLI. |
| google-veo | 585 | Make videos from text prompts with Google Veo apps via the belt CLI. |
| flux-image | 585 | Generate images with Black Forest Labs FLUX apps via the belt CLI. |

The remaining 69 indexed listings range from 1 to 554 installs.

## Why This Matters for Hermes Agents

The belt CLI is the common denominator here: every tool skill is a thin instruction layer over one CLI, so a Hermes agent can reach image, video, audio, 3D and LLM providers without learning a separate API per vendor. The skills do the model-selection thinking for the agent, naming the specific apps and models available for each capability and when to use each one.

The SDK skills (javascript-sdk, python-sdk) matter for builders who want the agent to write integration code rather than shell out to the CLI. They encode the streaming, file-upload, agent and tool-builder patterns a correct integration needs, which is exactly the kind of detail a generic model gets subtly wrong.

The guides/ tree is the workflow layer: it chains the tools together for a finished outcome like a launch post, a product photo or a video. That layering means a Hermes agent can load a single workflow guide and pull in the tool skills it needs, instead of carrying the whole 85-listing library in context.

## Usage

| You say | What happens |
|---|---|
| "Generate a product image with FLUX" | Loads flux-image and calls a FLUX app through the belt CLI. |
| "Turn this photo into a short video" | Loads image-to-video and picks the right app plus a motion prompt. |
| "Run this through GPT" | Loads gpt and calls a GPT app through the belt CLI. |
| "Transcribe this meeting audio" | Loads speech-to-text and runs ElevenLabs Scribe or GPT Transcribe. |
| "Upscale this low-res image" | Loads image-upscaling and raises resolution with Real-ESRGAN or Topaz. |
| "Make an avatar video with HeyGen" | Loads heygen and drives avatar, lipsync and translation apps. |
| "Call Claude through one API" | Loads llm-models and routes the prompt through the belt CLI model family. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/spirit-sh/superpowers/main/tools/infsh-cli/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/spirit-sh/superpowers/main/tools/image/nano-banana-2/SKILL.md | head -12
```

After installing, confirm the CLI is present with `belt --help`, then read a skill's frontmatter `description` to confirm the trigger scenario matches your task.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| infsh-cli | Fail | Pass | None |
| nano-banana-2 | Pass | Pass | Fail |
| llm-models | Pass | Pass | Fail |
| javascript-sdk | Pass | Pass | Fail |
| python-sdk | Warn | Pass | Fail |
| inferencesh-app-development | Fail | Pass | Fail |
| image-upscaling | Pass | Pass | Fail |
| image-editing | Pass | Pass | Fail |
| heygen | Pass | Pass | Fail |
| gpt-image | Pass | Pass | Fail |
| gemini | Pass | Pass | Fail |
| image-to-video | Pass | Pass | Fail |
| happyhorse | Pass | Pass | Fail |
| gpt | Pass | Pass | Fail |
| google-veo | Pass | Pass | Fail |
| flux-image | Pass | Pass | Fail |
| speech-to-text | Pass | Pass | Fail |
| text-to-speech | Pass | Pass | Fail |
| nano-banana | Pass | Pass | Fail |
| kling | Pass | Pass | Fail |

The sample covers 20 of 85 indexed listings. Nineteen of the twenty carry a Snyk Fail, one carries a Gen Agent Trust Hub Warn, and two carry a Gen Agent Trust Hub Fail (infsh-cli and inferencesh-app-development); the rest pass. These are prompt-and-workflow skills with no installable dependencies, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 19,237 combined installs across 85 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-22. Counts drift over time.
- GitHub reports no license even though the README states MIT and no LICENSE file appears in the tree; treat the repo as unlicensed unless the publisher adds one.
- The install index outruns the tree: inferencesh-app-development carries installs but has no matching directory in the current tools/ tree.
- Snyk flags 19 of the 20 sampled listings as Fail; the skills are instructions only, but re-check the security pages before production use.
- Skills are spread across three trees (tools/, sdk/, guides/), so installing the whole repo pulls a full capability library rather than one cohesive skill set.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the belt CLI first and run `belt login`; every tool skill assumes the CLI is authenticated.
- Install one capability at a time with `npx skills add spirit-sh/superpowers@<skill>` rather than the whole repo.
- Read each SKILL.md frontmatter `description` before relying on a skill, since the trigger wording is what loads it.
- For custom code, reach for the sdk/ skills (javascript-sdk, python-sdk) instead of driving the CLI from shell.
- The guides/ tree carries whole workflows (video, writing, social) that chain the tools/ skills together.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
