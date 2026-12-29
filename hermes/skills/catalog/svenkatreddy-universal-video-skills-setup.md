---
title: "Universal Video Skills - AI Video Production Setup"
description: "svenkatreddy/universal-video-skills: 1.3K combined installs across 12 listings; vendor-neutral AI video skills for prompts, direction, story and QA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/svenkatreddy-universal-video-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "ai video", "video production", "prompt craft"]
---

# Universal Video Skills - Setup Guide

**Source:** [svenkatreddy/universal-video-skills](https://www.skills.sh/svenkatreddy/universal-video-skills) via skills.sh - 1.3K combined installs across 12 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 40 stars, MIT license, `main` branch, last pushed 2026-12-28, one skill per folder (`skills/<skill>/SKILL.md` plus references and scripts), 123 files.
**Category:** AI video production (prompt craft, cinematic direction, storyboarding, character consistency, assembly, QA)
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 32 Pass, 3 Warn, 1 Fail.

Universal Video Skills is a vendor-neutral skill suite for AI agents that make video. Twelve skills cover the whole job: an all-in-one router that runs a job from brief to delivery, prompt writing, camera direction, multi-shot story planning, character consistency, dialogue and audio, editing existing footage, stitching the final cut, and checking the result before it ships, plus end-to-end Google Veo web and Meta Muse Video 2 workflows.

The defining choice is no lock-in: write the prompt once, then translate it for whichever generator you use (Muse, Gemini/Veo, Sora, Kling, Runway, Pika, Luma or Hailuo) through a per-model adapter sheet. The skills work in any agent that reads the open Agent Skills format, and the suite is explicit that it does not generate video itself: it teaches an agent to direct a generator.

## Installation

```bash
npx skills add svenkatreddy/universal-video-skills
```

Or via npm:

```bash
npm install universal-video-skills
```

Per-agent install paths for Claude Code, Muse, Gemini CLI, Grok, Cursor and others are in `docs/install.md`. Install all twelve skills or just the ones a job needs; each is a thin `SKILL.md` that routes into deep reference files and cross-links with relative paths.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| character-consistency | 211 | Keep faces, products and props identical across shots with an asset registry and reference sheets. |
| video-qa | 153 | Review clips like a QC department with per-shot checklists and frame evidence. |
| cinematic-direction | 138 | Direct camera language, lighting, color and style so a prompt names a real shot, not just a subject. |
| story-and-shots | 137 | Plan beats, shot lists and storyboards with review gates and a fast track for simple jobs. |
| video-prompt-craft | 136 | Write text-to-video and image-to-video prompts with shot-brief grammar and negative prompts. |
| assembly-and-delivery | 126 | Stitch finished clips with ffmpeg concat, transitions, titles, watermarks, subtitles and exports. |
| model-adapters | 125 | Translate a finished shot brief into per-model instructions for eight generators. |
| dialogue-and-audio | 124 | Cast TTS voices, time lines, write SRT subtitles and mix loudness for spoken video. |
| muse-google-veo-web | 121 | Generate with Google Veo through Google Flow on a Google AI Pro subscription. |
| muse-video-2 | 19 | Generate, extend and edit with Meta Muse Video 2, with per-second cost control. |
| editing-existing-footage | 17 | Edit footage that already exists with transcript-first cuts and a written edit plan. |
| video-production | 14 | One intake that routes a job to the skill that owns each step, with five gates to delivery. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Video is easy to ask for and hard to make well, and the failure modes are measurable: prompts that name a subject but no shot, faces that drift between generations, and renders nobody checked. This suite packages that craft as twelve task-scoped skills, so a Hermes agent gets a shot-brief grammar, continuity discipline and review gates instead of inventing them per job.

The vendor-neutral stance matters most for builders who switch models by cost or capability. The prompt grammar and review gates are written in plain English, with model-specific quirks isolated in adapter sheets that are dated and honest about going stale. That means the investment in a prompt survives a model change.

The QA skill closes the loop: every clip is checked against its brief with frame evidence before it ships. And the suite is explicit about its own limits, which is itself a signal of quality: it cannot make a model render readable text or perfect lip sync, and it tells the agent to verify model specs rather than plan around a stale number.

## Usage

| You say | What happens |
|---|---|
| "Plan a two-minute product video for my launch" | Loads video-production and runs intake, then routes to the skill that owns each step. |
| "Write the prompt for a cinematic dolly shot" | Loads cinematic-direction and adds camera language, movement and lighting. |
| "Keep this character's face identical across shots" | Loads character-consistency and locks an asset registry and reference sheet. |
| "Check this render before I post it" | Loads video-qa and writes per-shot verdicts with frame evidence. |
| "Translate my prompt for Runway" | Loads model-adapters and applies the Runway adapter sheet. |
| "Cut my interview down to the good parts" | Loads editing-existing-footage and works transcript-first with an edit plan. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/svenkatreddy/universal-video-skills/main/skills/video-production/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/svenkatreddy/universal-video-skills/main/skills/video-qa/SKILL.md | head -8
```

After installing, read `docs/honest-limits.md` in the repository for the suite's own list of what it cannot do.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| character-consistency | Pass | Pass | Pass |
| video-qa | Pass | Pass | Pass |
| cinematic-direction | Pass | Pass | Pass |
| story-and-shots | Pass | Pass | Warn |
| video-prompt-craft | Pass | Pass | Pass |
| assembly-and-delivery | Pass | Pass | Pass |
| model-adapters | Pass | Pass | Pass |
| dialogue-and-audio | Pass | Pass | Warn |
| muse-google-veo-web | Pass | Pass | Pass |
| muse-video-2 | Pass | Pass | Pass |
| editing-existing-footage | Pass | Pass | Fail |
| video-production | Pass | Pass | Warn |

The sample covers 12 of 12 indexed listings, with 32 Pass, 3 Warn and 1 Fail across the three scanners. The single Fail cell is editing-existing-footage (Snyk), and the three Warn cells sit in story-and-shots, dialogue-and-audio and video-production, also under Snyk.

## Limitations

- Snapshot data, verified 2026-12-28: 1,321 combined installs across 12 indexed listings; 40 GitHub stars; MIT; last pushed 2026-12-28. Counts drift over time.
- The suite does not generate video; it teaches an agent to direct a generator, and generation still needs an image or video model behind the agent.
- Adapter sheets go stale by design, so a model's specs and prices should be verified before planning around them.
- Muse Video 2 and Veo web workflows assume the corresponding subscriptions (Meta Muse and Google AI Pro respectively).
- The one Snyk Fail (editing-existing-footage) and three Warn cells are noted above; the suite does not ship code that runs on its own, but review before production use.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup)
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with video-production for intake and routing, then hand each step to its owning skill.
- Lock characters and style before generating anything; the QA skill checks against that locked bar.
- Write the prompt once, then translate through the target model's adapter instead of rewriting per model.
- Approve stills or storyboards before spending on a batch of generations.
- Read docs/honest-limits.md before committing to the suite, so you know where the generator will fall short.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
