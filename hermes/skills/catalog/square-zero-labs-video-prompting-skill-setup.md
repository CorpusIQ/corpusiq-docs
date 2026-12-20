---
title: "Video Prompting Skill - Video Model Prompting Setup"
description: "square-zero-labs/video-prompting-skill: 1.0K combined installs across 1 listing; draft and refine prompts for video generation models."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/square-zero-labs-video-prompting-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "prompting", "text-to-video"]
---

# Video Prompting Skill - Setup Guide

**Source:** [square-zero-labs/video-prompting-skill](https://www.skills.sh/square-zero-labs/video-prompting-skill) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 206 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-20, one skill at `video-prompting/SKILL.md` with a per-model references tree (26 files).
**Category:** Video generation prompting
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Video Prompting is an agent skill for drafting and refining prompts for video generation models (text-to-video and image-to-video), plus a character-sheet workflow for image models when the goal is consistent characters before image-to-video. It ships model-specific guides for MiniMax H3, Seedance 2.0 and 2.5, LTX-2, LTX-2.3 and LTX-2.5, Veo 3/3.1, Wan 2.2, Wan Animate 2, and Ovi.

The character-sheet workflow covers reusable turnaround sheets, expression sheets and prop callouts, scene-still handoff prompts for image-to-video pipelines, and photoreal photographic identity sheets for real-person consistency. The recommended handoff order is character sheet, then scene still, then video prompt.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add square-zero-labs/video-prompting-skill
```

The README's install paths are manual: give the repository link to an agent and ask it to use the skill, or install per tool. In Claude, install the folder `video-prompting-skill/video-prompting/` (or build a `.skill` bundle). For Codex, copy the folder into a skill directory:

```bash
mkdir -p ~/.codex/skills
cp -R video-prompting-skill/video-prompting ~/.codex/skills/video-prompting
```

Restart Codex so it re-scans skills. A `.skill` bundle is just a zip of the skill folder, generated with `zip -r dist/video-prompting.skill video-prompting`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-prompting | 1,035 | Draft and refine prompts for video models, and build character-sheet prompts for consistent characters before image-to-video. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video models fail most often on the prompt, not the model. The skill encodes per-model prompting guidance (each model has its own references/models/<model>/prompting.md) so an agent routes a request to the right guide instead of emitting a generic prompt.

The character-sheet workflow is the durable part: it turns "consistent character across clips" from an aspiration into a sequence of reusable sheets, expression callouts and scene-still handoffs. For an agent generating many clips from one character, that handoff order (character sheet, then scene still, then video prompt) is the difference between coherent output and a pile of unrelated shots.

Because the guides live as reference files, the skill stays current by editing markdown rather than code, which is exactly the surface an agent can maintain.

## Usage

| You say | What happens |
|---|---|
| "Write a prompt for MiniMax H3" | The skill routes to the MiniMax H3 guide and drafts a model-specific prompt. |
| "Make a consistent character for a series of clips" | The character-sheet workflow produces a turnaround or identity sheet. |
| "Turn this image into a video prompt" | The skill drafts an image-to-video prompt from the reference. |
| "Create a scene-still handoff prompt" | The workflow produces a scene-still prompt for the image-to-video pipeline. |
| "Draft a text-to-video prompt for Veo 3" | The skill uses the Veo 3 guide to draft the prompt. |
| "Make a photoreal identity sheet for a real person" | The workflow produces a photographic identity sheet for real-person consistency. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/square-zero-labs/video-prompting-skill/main/video-prompting/SKILL.md | head -12
```

After installing, confirm the `video-prompting/references/models/` directory holds the per-model prompting guides, then ask the agent to state which model guide it will use before drafting.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-prompting | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listing, and it passes all three scanners. The skill is markdown guidance with no executable scripts, so the attack surface is limited to prompt content.

## Limitations

- Snapshot data, verified 2026-12-19: 1,035 combined installs across 1 indexed listing; 206 GitHub stars; Apache-2.0 license; last pushed 2026-12-20. Counts drift over time.
- The skill is prompt guidance, not a generator; it does not run video models or produce clips itself.
- The `.skill` bundle build and the Claude folder install are manual steps; the README's lazy path assumes the agent can follow the repository link.
- Model coverage is fixed to the guides shipped under references/models; new model releases need new guides.

## Related

- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Clanker Discipline - Agent Coding Discipline Setup](/hermes/skills/catalog/clanker-discipline-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Route every request to the model's own prompting.md before drafting; generic prompts underperform.
- Follow the handoff order: character sheet, then scene still, then video prompt.
- Use the photoreal identity sheet when real-person consistency matters rather than a stylized turnaround.
- Keep the .skill bundle build as a zip of the folder; Codex does not need the bundle and reads the directory directly.
- State which model guide you are using out loud in the prompt so the workflow is reviewable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
