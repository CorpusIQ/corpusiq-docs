---
title: "Seedance 2.0 Skills - AI Video Prompt Suite Setup"
description: "emily2040/seedance-2.0: 1.3K combined installs across 29 listings; a production pipeline for directed Seedance 2.0 video prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/emily2040-seedance-2-0-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "ai filmmaking", "prompt engineering"]
---

# Seedance 2.0 Skills - Setup Guide

**Source:** [emily2040/seedance-2.0](https://www.skills.sh/emily2040/seedance-2.0) via skills.sh - 1.3K combined installs across 29 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 8,652 stars, MIT license, `main` branch, last pushed 2026-10-03, a root SKILL.md (seedance-20) plus 28 sub-skills under skills/ with references/, schemas/, scripts/ and docs/ (343 files).
**Category:** AI video generation / prompt engineering
**Quality Tier:** 🟡 Yellow. 20 of 29 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Seedance 2.0 Skill OS is a 29-listing suite for directed AI filmmaking with ByteDance's Seedance 2.0 video model, maintained by Emily (Iamemily2050). The root skill, seedance-20, routes a request to the right one of 28 sub-skills covering prompt writing, camera, lighting, motion, VFX, audio, style, characters, sequencing, continuation and multilingual vocabulary.

The suite's philosophy is "direct the model, don't micro-manage the frame." Every prompt goes through a moderation pre-screen and is directed for the model with one action per shot, reactions written as a feeling plus one physical anchor, and a lock line closing every shot. Published shot tables sit beside each example prompt so geometry can be checked on paper before a take is paid for.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add emily2040/seedance-2.0
```

The repo's own installer targets Codex and Claude Code user or project scope, plus any client via `--dest`:

```bash
git clone https://github.com/Emily2040/seedance-2.0.git
cd seedance-2.0
python scripts/install_codex_skill.py --client codex --scope user
```

The installer stages and validates the repository before promoting it to `<dest>/seedance-20`. For Hermes Agent the README lists `~/.hermes/skills/seedance-20/` as the primary target, with a project `skills/seedance-20/` directory discovered only after its parent is added to `skills.external_dirs` in `~/.hermes/config.yaml`. Restart the client afterwards, then select `seedance-20`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seedance-20 | 576 | Root skill that routes a request to the matching sub-skill and keeps prompts compact before loading specialized skills. |
| seedance-camera | 43 | Camera movement, shot scale, lens feel, framing and dolly, pan, tilt or push-in direction. |
| seedance-prompt | 33 | Writing, improving, translating and compressing T2V, I2V, V2V and R2V video prompts. |
| seedance-vfx | 31 | Particles, energy, destruction, transformations, weather, explosions, smoke, fire and water effects. |
| seedance-antislop | 30 | Stripping generic AI filler, hollow superlatives and bloated adjectives for sharper production wording. |
| seedance-characters | 29 | Character consistency, identity lock, multi-character blocking and wardrobe continuity. |
| seedance-style | 27 | Visual style, art direction, render feel and style-safe alternatives to studio or franchise references. |
| seedance-vocab-zh | 26 | Chinese cinematic vocabulary and translation of camera, lighting, action, VFX and audio terms. |
| seedance-sequence | 26 | Splitting a long story into stateful clips with a story spine and continuity bible. |
| seedance-prompt-short | 26 | Compressing prompts to a 30-100 word output and removing unnecessary language. |
| seedance-motion | 26 | Body action, choreography, physics, movement timing and stunt direction. |
| seedance-lighting | 26 | Lighting design, atmosphere, time of day, color temperature, shadows and mood transitions. |
| seedance-audio | 26 | Dialogue, lip-sync, music, sound effects, ambience and beat-sync direction. |
| seedance-recipes | 25 | Genre recipes, templates and reusable production patterns for ads and scenes. |
| seedance-examples-zh | 25 | Chinese prompt examples and safe versions of working Chinese video prompts. |
| seedance-continuation | 25 | Continuing or extending a clip from accepted footage and repairing the tail. |

The remaining 13 indexed listings range from 20 to 23 installs.

## Why This Matters for Hermes Agents

Text-to-video models are sensitive to the exact wording of a prompt, and Seedance 2.0 in particular keeps nothing across a cut that the prompt does not repeat. The suite turns that into a repeatable operating loop: a root skill routes the request, a specialized sub-skill shapes it, and validation scripts check the authoring state before a paid generation is spent.

Builder agents benefit from the shot-table discipline. Each example is rendered from a published shot table, so camera, light, blocking and last-frame geometry can be checked on paper before the take. The moderation pre-screen and the IP-safe rewrite path are worth copying for any agent that writes prompts touching real people, brands or franchises.

The suite is multilingual: six languages carry full pages, quickstarts and vocabulary. The reference library and JSON schemas make the whole pipeline auditable, which is rare for a creative prompt library.

## Usage

| You say | What happens |
|---|---|
| "I have a vague idea for a video" | Loads seedance-interview-short and returns a brief and first draft, or one blocking question. |
| "I know the scene I want" | Loads seedance-prompt and returns a production-ready prompt. |
| "This is a longer story" | Loads seedance-sequence and returns a story spine, continuity bible and Clip 01 contract. |
| "Continue this video from the last accepted clip" | Loads seedance-continuation and writes a successor prompt from accepted footage. |
| "It came out blurry and off-prompt" | Loads seedance-troubleshoot and returns a root-cause diagnosis and a repaired prompt. |
| "This mentions a brand and a real person" | Loads seedance-copyright and returns a safer rewrite that keeps the creative function. |

## Verification

Confirm the root skill and one sub-skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Emily2040/seedance-2.0/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Emily2040/seedance-2.0/main/skills/seedance-prompt/SKILL.md | head -12
```

After installing, confirm `seedance-20` appears in the client's skill list, then run the read-only installer doctor before replacing an existing copy:

```bash
python scripts/install_doctor.py
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seedance-20 | Pass | Pass | Pass |
| seedance-camera | Pass | Pass | Pass |
| seedance-prompt | Pass | Pass | Pass |
| seedance-vfx | Pass | Pass | Pass |
| seedance-antislop | Pass | Pass | Pass |
| seedance-characters | Pass | Pass | Pass |
| seedance-style | Pass | Pass | Pass |
| seedance-vocab-zh | Pass | Pass | Pass |
| seedance-sequence | Pass | Pass | Pass |
| seedance-prompt-short | Pass | Pass | Pass |
| seedance-motion | Pass | Pass | Pass |
| seedance-lighting | Pass | Pass | Pass |
| seedance-audio | Pass | Pass | Pass |
| seedance-recipes | Pass | Pass | Pass |
| seedance-examples-zh | Pass | Pass | Pass |
| seedance-continuation | Pass | Pass | Pass |
| seedance-troubleshoot | Pass | Pass | Pass |
| seedance-pipeline | Pass | Pass | Pass |
| seedance-copyright | Warn | Pass | Pass |
| seedance-interview | Pass | Pass | Pass |

The sample covers 20 of 29 indexed listings. Nineteen skills carry Pass across all three scanners; seedance-copyright carries a single Warn on the Gen Agent Trust Hub with Pass on Socket and Snyk. No Fail verdicts in the sample.

## Limitations

- Snapshot data, verified 2026-12-17: 1,276 combined installs across 29 indexed listings; 8,652 GitHub stars; MIT license; last pushed 2026-10-03. Counts drift over time.
- The install index carries 29 listings; the repo ships one root SKILL.md plus 28 sub-skills, so seedance-20 resolves to the repo root rather than a skills/ directory.
- Live model scores and rendered-pilot results remain pending; repository checks passing are not a rendered-quality verdict.
- Every Seedance 2.0 platform number in the repo is a 2.0 number; confirm which model line a surface runs before quoting API availability, pricing or regions.
- Prompt preparation does not authorize paid generation; the skill never spends requests without the user's direction.

## Related

- [VidMuse Skills - AI Video Project Workflow Setup](/hermes/skills/catalog/sandai-org-vidmuse-skills-setup)
- [MoneyPrinterTurbo - AI Short Video Generator Setup](/hermes/skills/catalog/harry0703-moneyprinterturbo-setup)
- [Remotion Video Toolkit - Programmatic React Video Setup](/hermes/skills/catalog/shreefentsar-remotion-video-toolkit-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Describe the situation, not the prompt; the root skill loads what the situation needs.
- Check the shot table before paying for a take; geometry can be corrected on paper first.
- Run the read-only install_doctor.py before replacing an existing install, and keep the directory name `seedance-20`.
- Verify any API, pricing or model-name claim against references/api-status.md and its last_verified date.
- Treat duration and aspect ratio as provider-surface controls when that surface owns them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
