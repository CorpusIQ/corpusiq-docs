---
title: "Zeative Motion Educator - Teardown Video Film Setup"
description: "zeative/motion-educator: 0.2K combined installs across 1 listing; an agent skill and film engine for teardown-style educational videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zeative-motion-educator-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "educational video", "explainer", "motion graphics", "three.js"]
---

# Zeative Motion Educator - Setup Guide

**Source:** [zeative/motion-educator](https://www.skills.sh/zeative/motion-educator) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 173 stars, MIT license, `main` branch, last pushed 2026-12-11, `SKILL.md` and `references/` at the repo root plus a Node kit under `kit/` and finished films under `examples/`, 897 files.
**Category:** Educational video generation: teardown-style explainer films built in HTML, GSAP and three.js.
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

zeative/motion-educator is an agent skill and the film engine behind it. An agent researches the facts of any topic, draws a storyboard, waits for approval, then renders a 1080p60 film frame by frame with narration, music and sound, in any of sixteen visual templates, from photoreal 3D to motion graphics, claymation, chalk, blueprint and pixel art.

The engine rebuilds devices, organs and machines from references and teardowns, then films them like a product with orbits, push-ins and macro close-ups. Every frame is code: no stock footage, no video model. Sixteen finished films live in the repo's `examples/` directory, each with its storyboard, source and narration.

## Installation

The README installs by cloning the skill folder where the agent looks for skills:

```bash
git clone --depth 1 https://github.com/zeative/motion-educator ~/.claude/skills/motion-educator
```

Then ask for a film, or call the skill by name with the `/motion-educator` slash command. It is a plain Agent Skills folder (`SKILL.md`, `references/`, a Node kit), so any skills-reading agent can use it; the README lists clone paths for Claude Code, Codex, Gemini CLI, GitHub Copilot and Cursor. skills.sh lists the repo, and the generic listing command is `npx skills add zeative/motion-educator`, which the README does not carry (it installs by git clone instead).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motion-educator | 231 | Make educational motion videos (explainers, lessons, concept films) in a chosen visual template, storyboard-first, rendered frame by frame to MP4. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Explainer video is expensive and failure-prone when an agent generates footage directly: wrong facts, unapproved shots, and no way to fix one frame without redoing the film. This skill inverts that. The storyboard is the film's clock, nothing renders until a checker passes it and the person approves it, and every frame is drawn by seeking a paused timeline so any shot can be fixed and re-rendered on its own.

The truth discipline matters for builders who publish: every number on screen sits in a fact sheet with its source and its arithmetic, and a bar that stands for 5.9 times is 5.9 times as tall. The render is then graded by a critic that did not build it.

For a Hermes agent, this is a complete media pipeline in one skill folder: research, storyboard, stills, render, mix and a measured review, all local and code-driven with no video model to pay for.

## Usage

| You say | What happens |
|---|---|
| "Make a 45-second explainer on why the Moon always shows us the same face" | Loads motion-educator, researches the facts and draws a storyboard, then waits for approval before rendering. |
| "/motion-educator why a full trolley is harder to push, in the Stickman template" | Starts a portrait film in the Stickman template and scaffolds a workspace. |
| "Storyboard it first" | Draws the board, runs the checker and shows stills before anything is built. |
| "Render it as a portrait short" | Produces a 9:16 film with narration, music and sound, cut to the voice. |
| "Make a new visual template from this reference site" | Runs the reanimate method to derive a new look from the reference. |

## Verification

Confirm the skill entry point and README exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zeative/motion-educator/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/zeative/motion-educator/main/README.md | head -8
```

After installing, run the doctor to check the machine is ready, then scaffold a test film and inspect a still before a full render.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motion-educator | not parsed | not parsed | not parsed |

skills.sh returned no parsed verdicts for this single sampled skill across any of the three scanners, so there is no automated security signal here. Treat it as community code and review the skill and its Node kit yourself before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 231 combined installs across 1 indexed listing; 173 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- Rendering needs Node 20 or later, FFmpeg, Python 3 with numpy, and Playwright's Chromium; on Linux without a GPU it needs Mesa's software Vulkan driver.
- Narration uses ElevenLabs, so a voiced film needs an ElevenLabs API key.
- Every sample film was made with Claude Code; the README states the other agents are untested.
- There is a single indexed listing, so the suite is one skill folder, not a per-topic library.

## Related

- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup)
- [Motion Graphics Skills - Launch Video Suite](/hermes/skills/catalog/motion-graphics-skills-setup)
- [Claude Remotion Skill - Motion Graphics Setup](/hermes/skills/catalog/haidrrrry-claude-remotion-skill-setup)
- [Remotion Superpowers - Full Video Studio Setup](/hermes/skills/catalog/dojocodinglabs-remotion-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the storyboard before anything renders; the board is the film's clock and fixes are cheap only before the full render.
- Pick the template by audience and subject, and name it on the board; a template is a look, never a topic.
- Run `node kit/tools/doctor.mjs` first to confirm Node, FFmpeg, Python and Chromium are all present.
- Read `examples/langit-biru` (captions only) and `examples/petir-guntur` (narrated) before your first film; they are the most reviewed.
- Fix a single shot by re-rendering just that segment rather than the whole film.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
