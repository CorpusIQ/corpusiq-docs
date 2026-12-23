---
title: "Animation Skills - 3D Particles and Isometric Icons Setup"
description: "kelvinkn17/skills: 0.4K combined installs across 2 listings; free animation skills for 3D particle clouds and isometric icons."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kelvinkn17-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "webgl", "icons"]
---

# Animation Skills - Setup Guide

**Source:** [kelvinkn17/skills](https://www.skills.sh/kelvinkn17/skills) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 139 stars, MIT license, `main` branch, last pushed 2026-12-01, per-skill layout `skills/<name>/SKILL.md` with bundled kit and site, 50 files.
**Category:** Animation / visual assets (3D particle clouds, animated isometric icons, WebGL2)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 0 Warn, 1 Fail.

kelvinkn17/skills ships two free, MIT-licensed animation skills for Claude Code and Codex. Each skill lives in `skills/<name>/` with its `SKILL.md`, a kit for live playback and export, and a published generator site. The agent draws the graphic, animates it, and hands back code or a looping transparent video.

cool-particles draws objects, words, logos and 3D meshes as glowing dot clouds in WebGL2 with no dependencies, offering six palettes, five dot styles, seven post effects and nine looping motions including shape morphing. fun-isometric draws sharp isometric stickers (flat fill, thick outline, extruded slab) and animates them on After Effects grade keyframe presets replayed like lottie-web, so the motion is fluid character animation. Both need Node 22 or newer.

## Installation

Install both skills through the skills CLI:

```bash
npx skills add kelvinkn17/skills@cool-particles
npx skills add kelvinkn17/skills@fun-isometric
```

The CLI asks which agents to add them to (Claude Code, Codex, Cursor and more) and whether to install everywhere. As Claude Code plugins they appear as slash commands:

```text
/plugin marketplace add kelvinkn17/skills
/plugin install cool-particles@kelvinkn17-skills
/plugin install fun-isometric@kelvinkn17-skills
```

Start a new session, then ask for `/cool-particles` or `/fun-isometric` (in Codex, `$cool-particles` or `$fun-isometric`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fun-isometric | 342 | Draw and animate sharp isometric stickers with Lottie-style keyframe presets, live on canvas or exported to looping alpha video. |
| cool-particles | 22 | Draw glowing 3D dot clouds from text, logos and meshes in WebGL2, live in a web page or exported to looping video. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

These two skills fill a gap most coding agents have: producing original, animated visual assets instead of generic placeholders. An agent can ask for a particle logo, a morphing point cloud or animated onboarding stickers and get back either a React component that plays live with no dependencies, or a transparent looping video (webm or HEVC mp4) for use in landing pages, headers and empty states.

Both skills keep color and motion parametric (palettes, dot styles, effects, keyframe presets), so the same request can be repainted for a brand or a hue shift without redrawing. Live playback needs WebGL2; checks and video export need Bun and ffmpeg, with Playwright's Chromium installing itself on first use.

## Usage

| You say | What happens |
|---|---|
| "/cool-particles a rocket launching" | Draws and lights a rocket as a looping dot cloud and returns code or video. |
| "/fun-isometric a pen scribbling on a pad" | Draws an animated isometric sticker on keyframe presets. |
| "Make a particle logo from this SVG" | Builds a dot cloud from the SVG path and animates it. |
| "Give me onboarding icons that move" | Runs fun-isometric and returns animated icon modules. |
| "Morph one shape into another" | Runs cool-particles with a shape-to-shape motion. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kelvinkn17/skills/main/skills/fun-isometric/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kelvinkn17/skills/main/skills/cool-particles/SKILL.md | head -12
```

After installing, start a new session and confirm the slash commands are available. Read each `SKILL.md` to confirm the Node, Bun and ffmpeg requirements for export.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fun-isometric | Pass | Pass | Fail |
| cool-particles | Pass | Pass | Pass |

The sample covers both indexed listings. fun-isometric carries a Snyk Fail while cool-particles passes all three scanners; there are no Warns. The skills themselves are prompt-and-workflow instructions, but export runs Bun, ffmpeg and a self-installing Playwright Chromium, so review those dependencies before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 364 combined installs across 2 indexed listings; 139 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- Live playback needs WebGL2, and checks and video export need Bun and ffmpeg, so the skills are not fully dependency-free at runtime.
- The `@cool-particles` and `@fun-isometric` install syntax targets specific skills; a bare `npx skills add kelvinkn17/skills` is not the documented path.
- fun-isometric is heavily inspired by the stickers in Slush, so treat the style as derived rather than original.

## Related

- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)
- [Chalk AI Plugins - Claude Code & Codex Marketplace Setup](/hermes/skills/catalog/chalk-ai-chalk-ai-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for video export when you need a transparent looping asset rather than a React component.
- Reuse a palette across both skills to keep particle heroes and stickers visually consistent with a brand.
- Install Node 22 or newer first; export and checks additionally need Bun and ffmpeg.
- Use the generator sites (skills.klvn.dev) to preview a design before asking the agent to render it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
