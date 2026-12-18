---
title: "Atlas Cloud Skills - Image, Video and LLM Generation"
description: "atlascloudai/atlas-cloud-skills: 1.4K combined installs across 3 listings; call 300+ image, video, audio and LLM models from a coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "ai image generation", "llm api"]
---

# Atlas Cloud Skills - Setup Guide

**Source:** [atlascloudai/atlas-cloud-skills](https://www.skills.sh/atlascloudai/atlas-cloud-skills) via skills.sh - 1.4K combined installs across 3 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 50 stars, no LICENSE file, `main` branch, last pushed 2026-12-18, a main skill at `atlas-cloud/SKILL.md` plus two sub-skills under `skills/`, a 25-recipe prompt `library/` and an `install.sh` (101 files).
**Category:** AI media generation and multi-model API access
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

Atlas Cloud Skills give a coding agent one API for 300+ image, video, audio, 3D and LLM models. The main skill, atlas-cloud, is a complete API reference: image generation, video generation, LLM chat in an OpenAI-compatible format, text-to-speech, music, speech-to-text, media upload and one-step quick generation by keyword. It also documents the Atlas MCP tools, quotes before every charge, and code templates in Python, Node.js and cURL.

Two sub-skills layer on top. seedance-2-5-skill plans controllable Seedance video from Seedream 5.0 Pro storyboards, with route selection, reference discipline for consistent people and products, shot craft, editing and extension, and execution through Atlas Cloud. universal-video-prompt-skill writes one model-agnostic prompt spec and compiles it to whichever video model is actually callable, reporting every degrade when the target model cannot honor the spec. Both sub-skills ship English and Simplified Chinese references.

## Installation

The README's one-line install:

```bash
npx skills add AtlasCloudAI/atlas-cloud-skills
```

Or via the shell script (which also supports installing a single skill):

```bash
curl -fsSL https://raw.githubusercontent.com/AtlasCloudAI/atlas-cloud-skills/main/install.sh | sh
curl -fsSL https://raw.githubusercontent.com/AtlasCloudAI/atlas-cloud-skills/main/install.sh | sh -s seedance-2-5-skill
```

Manual install copies `atlas-cloud/` into the agent skills directory and any sub-skill from `skills/` into its own directory. Then set the API key:

```bash
export ATLASCLOUD_API_KEY="your-api-key-here"
```

A free key comes from the Atlas Cloud console. The README also documents an MCP server install (a `claude mcp add atlascloud` command pointing at the `atlascloud-mcp` npm package, with gemini and codex equivalents) and a JSON config block for IDEs and editors.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| atlas-cloud | 840 | Calling 300+ image, video, audio, 3D and LLM models through one API: generation, LLM chat, TTS, music, ASR, media upload, quick generation and model discovery. |
| seedance-2-5-skill | 277 | Plan and generate controllable Seedance video from Seedream 5.0 Pro storyboards: storyboard-to-video, reference-to-video, first-and-last-frame, and extensions. |
| universal-video-prompt-skill | 276 | Write one model-agnostic video prompt spec, then compile it to whichever video model you can actually call, for cross-model work and comparison matrices. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

A coding agent that needs image or video generation usually faces a provider-per-SDK mess: different keys, endpoints and parameter names for every model. Atlas Cloud Skills collapse that into one API key and one documented surface, and the atlas-cloud skill tells the agent which endpoint and model to pick for a request, including quoting before a billable call.

The sub-skills encode hard-won craft. seedance-2-5-skill turns a vague "make a video" into shot planning, reference assignment and route selection, which is what keeps a character consistent across shots. universal-video-prompt-skill separates a prompt's intent from its dialect, so the same brief survives a model swap and degrades gracefully instead of silently producing garbage.

For a Hermes builder the reusable idea is the reference-heavy layout: a small SKILL.md index with per-topic reference files (image-gen, video-gen, llm-chat, upload, quick-generate) that load only when needed.

## Usage

| You say | What happens |
|---|---|
| "Generate a product image with Flux" | Calls the image endpoint for the chosen model and returns the result URL. |
| "Make a 10-second video of this product in a kitchen" | Uses a video model through the unified generateVideo endpoint with a quote first. |
| "Turn this script into speech with Seed Audio" | Runs text-to-speech through the audio endpoint. |
| "Plan a storyboard video with a consistent mascot" | Loads seedance-2-5-skill to assign references and pick the storyboard route. |
| "Write a prompt that works on Seedance and Kling" | Uses universal-video-prompt-skill to write one spec and compile two dialects. |
| "Chat with Qwen3.5 through OpenAI-compatible calls" | Uses the LLM chat endpoint with the OpenAI SDK compatibility guide. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AtlasCloudAI/atlas-cloud-skills/main/atlas-cloud/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/AtlasCloudAI/atlas-cloud-skills/main/skills/seedance-2-5-skill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/AtlasCloudAI/atlas-cloud-skills/main/skills/universal-video-prompt-skill/SKILL.md | head -12
```

After installing, confirm `ATLASCLOUD_API_KEY` is set, then run a cheap model-list or keyword search call before any generation to verify the key and check a quote.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| atlas-cloud | Pass | Pass | Fail |
| seedance-2-5-skill | Warn | Pass | Fail |
| universal-video-prompt-skill | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings. Two of the three listings carry a Snyk Fail (atlas-cloud and seedance-2-5-skill), and seedance-2-5-skill also carries a Warn on the Gen Agent Trust Hub; universal-video-prompt-skill is clean across all three. The scripts submit jobs to Atlas Cloud with your API key, so review them and the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 1,393 combined installs across 3 indexed listings; 50 GitHub stars; no LICENSE file; last pushed 2026-12-18. Counts drift over time.
- GitHub metadata and the repo tree report no LICENSE file, even though the README shows a license badge; the badge target returns 404, so treat the repo as unlicensed until a file appears.
- The last-pushed date is one day after the snapshot date (a timezone artifact); the tree is current as fetched.
- Every generation is a billable call; the quote-before-charge discipline is the guardrail, not a hard cap.
- seedance-2-5-skill references universal-video-prompt-skill, so install both if you want cross-model prompt specs.

## Related

- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)
- [VidMuse Skills - AI Video Project Workflow Setup](/hermes/skills/catalog/sandai-org-vidmuse-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the library/ recipes instead of a blank prompt; product-render-to-ad and character-to-drama are two of the 25 ready workflows.
- Ask the skill for the quote before a billable generation; the atlas-cloud tooling returns one before every charge.
- Keep one key for everything; the OpenAI-compatible LLM path uses the same ATLASCLOUD_API_KEY.
- Install seedance-2-5-skill together with universal-video-prompt-skill so cross-model briefs work end to end.
- Read the model's own reference file only when a generation needs its specific limits, rather than preloading the whole reference set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
