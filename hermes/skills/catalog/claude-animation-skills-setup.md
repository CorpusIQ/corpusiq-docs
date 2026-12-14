---
title: "Claude Animation Skills - 16 Motion Styles Setup"
description: "Setup guide for artemnovitckii/claude-animation-skills: 5.7K combined installs across 12 listings; 16 footage-free reel animation styles."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claude-animation-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "reel video", "motion graphics"]
---

# Claude Animation Skills - 16 Motion Styles Setup

**Source:** [artemnovitckii/claude-animation-skills](https://www.skills.sh/artemnovitckii/claude-animation-skills) via skills.sh - 5.7K combined installs across 12 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 2,701 stars, MIT license, `main` branch, last pushed 2026-12-14. Sixteen skills live under `skills/<name>/SKILL.md`, each with a `build.py` and `template.html`, plus a shared `kit/` for fonts, setup and word timings.

**Category:** Reel animation (footage-free vertical video styles)

**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 30 Pass, 3 Warn, 3 Fail.

artemnovitckii/claude-animation-skills is a suite of 16 Claude Code skills that turn a prompt into a finished vertical reel animation, with no footage and no editing app. Type a skill name and an idea, and the skill renders a 1080x1920 mp4 plus a contact sheet with Instagram's safe area marked, entirely on your own computer.

The styles span PS2-era game scenes, Sims, Roblox, Anthropic, Vox, low-poly, Minecraft, Kurzgesagt, Dan Koe, stick-figure and Zack D. Films-style explainers. Quick 2D skills render in about 10 seconds and 3D ones in about 1.5 to 2.5 minutes. The suite builds on HyperFrames, three.js, GSAP and Playwright, with a free Kokoro voice and NVIDIA Parakeet word timings, and is MIT licensed.

## Installation

Any agent via the skills CLI:

```bash
npx skills add artemnovitckii/claude-animation-skills
```

Or a single skill:

```bash
npx skills add artemnovitckii/claude-animation-skills --skill graph
```

The README's tested route clones the repo and runs the one-time setup (macOS or Linux with ffmpeg, Node.js 18+ and Python 3.9+):

```bash
brew install ffmpeg node
git clone https://github.com/artemnovitckii/claude-animation-skills.git ~/claude-animation-skills
cd ~/claude-animation-skills && ./install.sh
```

Claude Code via the plugin marketplace:

```
/plugin marketplace add artemnovitckii/claude-animation-skills
/plugin install animation-skills@claude-animation-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zach-d-films | 735 | 3D cartoon "what if" explainer shorts in three.js, timed to a voiceover. |
| stick-figure | 713 | Code-animated stick-figure explainer reels with captions and cartoon sound. |
| breakdown | 616 | 3D exploded-view teardown of a device with labelled parts and leader lines. |
| map-route | 609 | 3D city-map animation with a self-drawing route, pin drop and ETA card. |
| minimalistic-graphics | 593 | Minimal black-and-white line-art motion graphics with one moving dot. |
| graph | 586 | Minimal line-graph animation with one big number counting up. |
| zach-3d-films | 488 | 3D cartoon explainer, the same skill as zach-d-films under the reel name. |
| kurzgesagt | 480 | Kurzgesagt-style flat-vector space explainer shots with glowing planets. |
| minecraft | 469 | Minecraft-style blocky voxel build that assembles itself block by block. |
| dan-koe | 451 | Dan Koe style minimal black-and-white line art, one dot growing into a tree. |
| roblox | 1 | Roblox-style blocky game-world story animations with one-word captions. |
| ps2 | 1 | PlayStation-2-era game scene with a radar, wanted stars and MISSION PASSED. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Short-form reel animation normally requires footage, an editing app and a designer, so an agent that is asked for a clip usually stops at a script. These skills collapse that into a render step the agent can drive end to end, so a Hermes agent can deliver a finished mp4 rather than a storyboard.

The suite is organized by visual style, not by tool, which maps cleanly onto how people ask. A request for "a Kurzgesagt-style explainer" reaches for kurzgesagt, "a Minecraft build" for minecraft, "a PS2 chase" for ps2. That name-level mapping means the agent picks the right skill without re-reading a manual.

For operators, the range matters too: the same brief can be rendered in different styles for testing a hook, and every skill renders locally with no footage licensing risk. The only heavier investments are the two full explainer skills, which add a voiceover and timed captions.

## Usage

| You say | What happens |
|---|---|
| "Make a PS2 clip of grandma outrunning the cops" | ps2 renders a PlayStation-2-era chase scene with a radar, wanted stars and MISSION PASSED. |
| "Animate my phone coming apart" | breakdown builds a 3D exploded view with every part labelled and leader lines. |
| "Make a stick-figure explainer for this question" | stick-figure generates a code-animated 9:16 reel with a voiceover and timed captions. |
| "Could ancient armour stop an arrow?" | zach-d-films makes a 3D cartoon "what if" short in three.js with slow-motion impacts. |
| "Do all the planets fit between Earth and the Moon?" | kurzgesagt renders a flat-vector space scene with all seven planets to scale. |
| "Animate 0 to 100K followers" | graph draws one line while a big number counts up to the final value. |

## Verification

Confirm the skills landed, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/artemnovitckii/claude-animation-skills/main/skills/graph/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zach-d-films | Pass | Pass | Pass |
| stick-figure | Pass | Pass | Pass |
| breakdown | Pass | Pass | Pass |
| map-route | Pass | Pass | Pass |
| minimalistic-graphics | Warn | Pass | Pass |
| graph | Fail | Pass | Pass |
| zach-3d-films | Pass | Pass | Fail |
| kurzgesagt | Warn | Pass | Pass |
| minecraft | Pass | Pass | Pass |
| dan-koe | Pass | Pass | Fail |
| roblox | Pass | Pass | Pass |
| ps2 | Warn | Pass | Pass |

The sample covers 12 of 12 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 5,742 combined installs across 12 indexed listings; 2,701 GitHub stars; MIT; last pushed 2026-12-14. Counts drift over time.
- The verdict sample covers all 12 indexed listings, so there is no coverage gap; three skills carry Fail cells (graph on the Gen Agent Trust Hub, zach-3d-films and dan-koe on Snyk) and three carry Warnings (minimalistic-graphics, kurzgesagt and ps2 on the Gen Agent Trust Hub).
- The repo holds 16 skills but only 12 are indexed on skills.sh; the anthropic, sims, vox and low-poly styles are present in the repo but absent from this listing.
- Rendering is macOS/Linux only for most skills; the README notes Windows support is limited to zach-d-films via its PowerShell setup, with older quick skills run from Git Bash.
- The free voice and word-timing downloads (Kokoro and Parakeet) add about 1 GB at setup and need Python 3.10 to 3.13.
- stick-figure and zach-3d-films are full explainer reels with a script, voiceover and timed captions, so plan a working session rather than a single command.

## Related

- [Animation Principles Skills - Motion Setup](/hermes/skills/catalog/dylantarre-animation-principles-setup)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)
- [Pixel Point Animate Text - Text Animation Catalog Setup](/hermes/skills/catalog/pixel-point-animate-text-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the free voice once with `./install.sh --voice` (about 1 GB) if you plan to use stick-figure or zach-3d-films.
- Re-run `./install.sh` after editing any skill so the updated SKILL.md links back into `~/.claude/skills/`.
- Use the quick 2D styles (graph, breakdown, minimalistic-graphics) for roughly 10-second renders; reserve the 3D styles for the longer 1.5 to 2.5 minute renders.
- Set `ANIM_IPV4=1 ./install.sh` if IPv6 stalls the setup downloads on your network.
- The plugin route prefixes names, so the graph skill becomes `/animation-skills:graph`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*