---
title: "Motionboard - Setup Guide"
description: "krisyangdev/motionboard: 0.2K combined installs across 2 listings; launch videos and motion graphics from 120 HyperFrames shot recipes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/krisyangdev-motionboard-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "launch video", "hyperframes"]
---

# Motionboard - Setup Guide

**Source:** [krisyangdev/motionboard](https://www.skills.sh/krisyangdev/motionboard) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 98 stars, MIT license, `main` branch, last pushed 2026-12-31, the `motionboard` skill in `skills/motionboard/SKILL.md` plus a `plugins/motionboard` copy and 120 recipe files, 1,123 files.
**Category:** Video and motion graphics (launch videos, product reveals, shot recipes)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 2 Warn, 1 Fail.

krisyangdev/motionboard lets a coding agent make launch videos and motion graphics in code. The motionboard skill ships 120 shot recipes rebuilt from Apple, Linear and Figma launch films, each recreated as an HTML page animated with GSAP and rendered to MP4 through HyperFrames.

Each recipe page on motionboard.app has a copy button that hands the agent one line: install the skill, then make that shot. The repository carries both a `skills/` copy and a `plugins/` copy of the skill, and the website is generated from the same recipe source.

## Installation

Install into every detected agent, or pick one with the `-a` flag:

```bash
npx skills add krisyangdev/motionboard
npx skills add krisyangdev/motionboard -a claude-code
```

Add `-g` to install globally, or hand your agent the repo link. In Claude Code you can also add it as a plugin:

```bash
/plugin marketplace add krisyangdev/motionboard
/plugin install motionboard@motionboard
```

Manual install symlinks the skill into the Claude and agents directories. Rendering needs Node.js 22 or newer, ffmpeg, and the HyperFrames CLI (`npx hyperframes`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motionboard | 188 | Make launch videos, promos and motion graphics in code from 120 shot recipes (match cut, logo reveal, kinetic typography, liquid glass, glitch and more). |
| motion-lexicon | 27 | Indexed listing with no matching directory in the current tree and no description in the repository. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Video is easy to ask for and hard to make well, and the failure modes are visual and unforgiving: flat transitions, generic titles and renders nobody checked. This skill packages that craft as 120 named shot recipes, so a Hermes agent gets a match cut or a logo reveal with the correct timing and motion instead of inventing one per project.

The cheap-before-expensive rule is built in: for a whole launch film the agent proposes a 4 to 6 shot storyboard with preview links and waits for approval before rendering each shot and joining them into one MP4. That keeps render spend predictable and the output reviewable.

## Usage

| You say | What happens |
|---|---|
| "Make a launch film for my product with Motionboard" | The agent proposes a 4 to 6 shot storyboard with preview links, waits for approval, then builds and joins the shots. |
| "Make a launch film for https://my-product.com" | One command: the agent captures the page, picks five recipes, renders each and joins them into a 22 to 32 second MP4. |
| "Use the match-cut recipe from my logo to the app" | The agent builds that one shot with your brand and UI and checks it against the preview. |
| "Port the Tilted UI with Depth of Field shot to my landing page" | The agent ports the recipe's GSAP timeline into your site as a hero animation. |
| "Add a VHS effect to this clip" | The agent applies the VHS recipe and renders the shot. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/krisyangdev/motionboard/main/skills/motionboard/SKILL.md | head -8
```

After installing, read the SKILL.md at the path the installer prints (usually `~/.agents/skills/motionboard/`) and confirm Node.js, ffmpeg and HyperFrames are present.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motionboard | Pass | Pass | Fail |
| motion-lexicon | Pass | Warn | Warn |

The motionboard listing carries a Snyk Fail and motion-lexicon carries Warn on Socket and Snyk. Check the skills.sh security pages before production use; the skill also downloads recipe source files from motionboard.app when a recipe is used.

## Limitations

- Snapshot data, verified 2027-01-01: 215 combined installs across 2 indexed listings; 98 GitHub stars; MIT; last pushed 2026-12-31. Counts drift over time.
- The motion-lexicon listing (27 installs) has no counterpart in the current tree and no description in the repository, so its purpose is unverified.
- Rendering needs Node.js 22 or newer, ffmpeg, and the HyperFrames CLI; it is not a zero-dependency skill.
- Recipes fetch their source files from motionboard.app at runtime, so an offline machine cannot render them.
- The install index and the two skill copies can drift; confirm the SKILL.md path the installer prints before relying on it.

## Related

- [HyperFrames - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/hyperframes-setup)
- [24fps Skills - AI Motion Graphics Setup](/hermes/skills/catalog/misbahsy-24fps-skills-setup)
- [Remotion Motion Graphics - Video Graphics Skill Setup](/hermes/skills/catalog/fernandokaraka-remotion-motion-graphics-skill-setup)
- [Video Motion Craft - Cinematic Video Editing Skill Setup](/hermes/skills/catalog/vibegameengine-video-motion-craft-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the storyboard before rendering a full film; renders are the expensive step.
- Install into one agent with `-a` rather than every agent when only one will do the video work.
- Ask for the shot by name (match cut, logo reveal, kinetic typography) rather than a vague request.
- Keep HyperFrames and ffmpeg updated; the recipes assume a current render chain.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
