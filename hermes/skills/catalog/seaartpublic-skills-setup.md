---
title: "SeaArt Skills - Image and Video Prompt Planning Setup"
description: "seaartpublic/skills: 0.7K combined installs across 4 listings; prompt building, preflight, and storyboard skills for image and video generation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/seaartpublic-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "prompt engineering", "image generation", "video generation", "storyboard"]
---

# SeaArt Skills - Setup Guide

**Source:** [seaartpublic/skills](https://www.skills.sh/seaartpublic/skills) via skills.sh - 0.7K combined installs across 4 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-06-05, one skill folder per skill at the repo root (`<name>/SKILL.md`) plus a `setup` script, 14 files.
**Category:** Creative image and video generation (prompt building, GPT Image workflows, preflight advice, storyboard planning).
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

seaartpublic/skills is a small set of text-first skills that help AI coding agents plan, improve and prepare creative generation prompts. The four skills cover prompt building, GPT Image workflows, preflight advice and storyboard planning for image and video generation. They install no dependencies, store no secrets, and require no SeaArt CLI; each is a prompt-writing skill that returns ready-to-copy prompt text.

The skills are deliberately boundaries: they do not call generation tools unless the host environment explicitly provides and requests one, and they keep product, brand, identity, text and reference constraints explicit in the prompt. Each skill maps to a slash command in the `seaart:` namespace when installed as a plugin.

## Installation

Pick one installation path. Recommended, cross-agent:

```bash
npx skills add seaartpublic/skills
```

GitHub CLI v2.90+, or the Claude Code marketplace, or a universal local fallback:

```bash
gh skill install seaartpublic/skills
git clone --depth 1 https://github.com/seaartpublic/skills.git && cd skills && ./setup
```

Inside Claude Code you can also run `/plugin marketplace add seaartpublic/skills` then `/plugin install seaart@seaart`. More options are in `INSTALL.md`, and agent-driven install instructions are in `INSTALL_FOR_AGENTS.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| storyboard-prompt-assistant | 192 | Convert concepts, scripts and ad copy into storyboard prompts, shot lists and AI-video prompt tables. |
| generation-prompt-builder | 160 | Build or optimize generation prompts for image, video, audio and mixed creative work. |
| prompt-preflight-advice | 158 | Concise, goal-aligned advice before generating or optimizing a prompt. |
| gpt-image-assistant | 155 | GPT Image workflow assistant for text-to-image, editing, inpainting, posters, typography and mockups. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Generation models are sensitive to how a request is phrased, and a vague brief wastes render budget on the wrong image or video. These skills front-load the planning: a Hermes agent turns a rough idea, script or product description into a polished prompt, gets preflight advice on risks and alternatives, and breaks a video idea into a shot-by-shot storyboard before any generation is paid for.

The text-first design matters for builders because it is cheap and safe: no dependencies, no secrets, no SeaArt account, and the skills only call a generation tool when the host explicitly provides one. That makes the suite useful as a pure planning layer on top of whichever generator the environment already exposes.

The four skills are complementary rather than interchangeable, and the boundaries are explicit: the builder produces final prompt text, the preflight skill gives suggestions only, the GPT Image skill handles GPT Image-specific workflows, and the storyboard skill turns narratives into shot lists.

## Usage

| You say | What happens |
|---|---|
| "Turn my product info into a generation prompt" | Loads generation-prompt-builder and returns ready-to-copy prompt text. |
| "Break my script into shots for an AI video" | Loads storyboard-prompt-assistant and produces a shot list and multi-shot prompt table. |
| "Advise me before I finalize this prompt" | Loads prompt-preflight-advice with risks, alternatives and direction. |
| "Prepare a GPT Image edit with this reference" | Loads gpt-image-assistant and writes the edit and inpainting instructions. |
| "Make a storyboard from this ad copy" | Loads storyboard-prompt-assistant and maps the copy to camera-ready shots. |
| "Polish this rough idea into a usable prompt" | Loads generation-prompt-builder and optimizes the wording without executing a tool. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/seaartpublic/skills/main/generation-prompt-builder/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/seaartpublic/skills/main/storyboard-prompt-assistant/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| storyboard-prompt-assistant | Pass | Pass | Pass |
| generation-prompt-builder | Pass | Pass | Pass |
| prompt-preflight-advice | Pass | Pass | Pass |
| gpt-image-assistant | Pass | Pass | Pass |

The sample covers all 4 indexed listings, with 12 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 665 combined installs across 4 indexed listings; 3 GitHub stars; MIT; last pushed 2026-06-05. Counts drift over time.
- These are text-first skills: they install no packages, create no `.env` files, and store no API keys.
- The skills do not call generation tools unless the host environment explicitly provides and requests one, so output depends on the surrounding harness.
- The storyboard and preflight skills produce advice and prompt text, not rendered images or video.
- The four skills are designed to be combined for one workflow rather than used in isolation.

## Related

- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [OpenArt AI Skills - Video and Image Generation Setup](/hermes/skills/catalog/openart-ai-skills-setup)
- [Bria AI Skill - Controllable Image Generation Setup](/hermes/skills/catalog/bria-ai-bria-skill-setup)
- [Higgsfield Skills - AI Video & Image Generation](/hermes/skills/catalog/higgsfield-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use generation-prompt-builder for final prompt text and gpt-image-assistant for GPT Image-specific workflows.
- Run prompt-preflight-advice before finalizing, to catch risks and alternatives while changes are cheap.
- Reach for storyboard-prompt-assistant whenever the goal is video; it maps a narrative to shots before generation.
- Install via one path only; the skills are the same markdown whichever installer you use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
