---
title: "Effekseer VFX Skill - Game VFX Agent Skills Setup"
description: "kanaworksai-hue/effekseer-vfx-skill: 0.2K combined installs across 2 listings; skills that make real-time game VFX in Effekseer, Godot and Unity."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kanaworksai-hue-effekseer-vfx-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "vfx", "effekseer", "godot", "unity"]
---

# Effekseer VFX Skill - Setup Guide

**Source:** [kanaworksai-hue/effekseer-vfx-skill](https://www.skills.sh/kanaworksai-hue/effekseer-vfx-skill) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 263 stars, MIT license, `main` branch, last pushed 2026-10-29, two skills under `skills/<name>/SKILL.md` plus a `vfx` CLI, a Python toolchain and Godot/Unity assets (239 files).
**Category:** Game development / VFX
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

The Effekseer VFX Skill lets a coding agent make real-time game VFX the way a VFX artist iterates, in code: design brief, painted textures, a Python recipe, an EffekseerCore build, a real Godot filmstrip review, then fix one thing and repeat, with an independent review at the end. Two skills ship: `effekseer-vfx` for authoring and `vfx-review` for scoring a rendered strip against a fixed rubric without seeing the recipe, so the author never grades its own work.

The toolchain is substantial: craft rules, verified Effekseer and Godot engine conventions, about 30 composable layer primitives, a static linter, the official EffekseerCore compiler, a Godot Lab that stages every effect, filmstrip capture with pixel flags, and tamper-evident evidence tying a review to the exact build it saw. Three ways to make an effect are supported: procedural (Effekseer to Godot), video-model flipbooks (Unity URP or Godot), and a combined path.

## Installation

The simplest path is to give the repository URL to your coding agent and let it follow the install steps; or install it yourself. Other agents (Cursor, Gemini CLI, Copilot, OpenCode):

```bash
npx skills add kanaworksai-hue/effekseer-vfx-skill
```

Claude Code (type these in Claude Code):

```
/plugin marketplace add kanaworksai-hue/effekseer-vfx-skill
/plugin install effekseer-vfx@effekseer-vfx
```

Codex (skills land in `~/.codex/skills`):

```
$skill-installer install https://github.com/kanaworksai-hue/effekseer-vfx-skill/tree/main/skills/effekseer-vfx
$skill-installer install https://github.com/kanaworksai-hue/effekseer-vfx-skill/tree/main/skills/vfx-review
```

Or copy the `skills/effekseer-vfx` and `skills/vfx-review` folders into your agent's skills directory. After install, run `sh <skill>/scripts/vfx doctor` from a project to check the machine.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| effekseer-vfx | 138 | Author real-time game VFX as code for Effekseer, verify them in a Godot render, and turn video clips into flipbook skills for Effekseer, Godot or Unity. |
| vfx-review | 109 | Independently score one rendered VFX filmstrip against a fixed rubric and return a JSON verdict. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

VFX authoring is an unusual case where the agent has to close the loop with a real render, not just emit code. The skill builds the effect, opens a Godot window, captures a filmstrip, and only then iterates, which keeps the agent honest about what actually renders rather than what the code says should render.

The reviewer split is the design lesson. A separate `vfx-review` skill scores the strip without seeing the recipe, so the author never grades its own work, and the evidence chain ties a review to the exact build it saw. For any agent pipeline that produces artifacts needing judgment, separating author from reviewer is a pattern worth copying.

The environment honesty is also notable: the skill's `doctor` command reports what a machine can actually do, and the docs insist an agent must not claim build or render works where `doctor` says it does not.

## Usage

| You say | What happens |
|---|---|
| "Make a fire explosion effect" | `effekseer-vfx` writes a brief, builds the recipe and renders a Godot filmstrip to iterate on. |
| "Make a lightning strike for a targeted spell" | The skill authors the effect, reviews strips over several rounds and hands it to the independent reviewer. |
| "Review this VFX strip" | `vfx-review` scores the filmstrip against a fixed rubric and returns a JSON verdict. |
| "Make a water-column skill from a video flipbook" | The video-flipbook path keys, crops, masks and packs the clip into sheets for Unity or Godot. |
| "Set up the effekseer-vfx skill and show me the fire example" | The agent runs `vfx doctor`, setup, init, then builds and reviews the fire example. |
| "Play my effect library" | `vfx showcase` opens the library in the Godot Lab. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kanaworksai-hue/effekseer-vfx-skill/main/skills/effekseer-vfx/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kanaworksai-hue/effekseer-vfx-skill/main/skills/vfx-review/SKILL.md | head -12
```

After installing, run `sh <skill>/scripts/vfx doctor` from a project and confirm the reported modes match what you need before claiming build or render works.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| effekseer-vfx | Pass | Pass | Pass |
| vfx-review | Pass | Pass | Pass |

The sample covers all 2 indexed listings, with 6 Pass, 0 Warn and 0 Fail. Both skills are clean across all three scanners. The skill downloads the EffekseerCore compiler and the Effekseer Godot plugin into `~/.cache/effekseer-vfx` on first setup, so review the setup script before running it.

## Limitations

- Snapshot data, verified 2026-12-21: 247 combined installs across 2 indexed listings; 263 GitHub stars; MIT license; last pushed 2026-10-29. Counts drift over time.
- Build and render are verified only on macOS ARM64 and Windows x64; Linux runs authoring mode and its build path is not verified.
- Headless Linux capture is not supported, and review, preview and showcase open a Godot window on the user's desktop.
- Setup downloads about 250 MB of toolchain into `~/.cache/effekseer-vfx`, and the first `vfx init` downloads the Effekseer Godot plugin.
- Complex painted shapes come from an image-generation model, so image quality depends on that model and its terms.

## Related

- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `vfx doctor` first and report only what it confirms; do not claim build or render works where it does not.
- Use `--authoring-only` for the setup outside macOS ARM64 and Windows x64.
- Run `vfx review` with the user's approval outside a sandbox, since it opens a Godot window.
- Set `EFFEKSEER_VFX_HOME` if you want the toolchain somewhere other than `~/.cache/effekseer-vfx`.
- Until the independent `vfx-review` submits and `vfx overview` is rerun, report "builds and renders" rather than "verified".

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
