---
title: "IART Motion Skills - Motion Graphics and Video Setup"
description: "iart-ai/motion-skills: 19.4K combined installs across 10 listings; motion graphics, animation and video skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iart-ai-motion-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "animation", "video"]
---

# IART Motion Skills - Setup Guide

**Source:** [iart-ai/motion-skills](https://www.skills.sh/iart-ai/motion-skills) via skills.sh - 19.4K combined installs across 10 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 3,310 stars, MIT license, `master` branch, last pushed 2026-12-09, ten skills under `skills/` each with a SKILL.md, `references/` and `scripts/` toolkit (124 files).
**Category:** Motion graphics, animation and video production
**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 28 Pass, 2 Warn, 0 Fail.

IART Motion Skills (iart-ai/motion-skills) is the core pack from iArt, the AI motion agent. The repo ships ten open-source skills that teach a coding agent to make motion graphics, animation and video, and it is the center of a larger ecosystem of 19 packs covering 56+ skills aimed at TikTok, YouTube, ads, e-commerce, WebGL, Manim and kinetic type.

The ten skills span the full pipeline: animation-principles for easing and timing, explainer-video and chart-animation for scripted and data-driven films, remotion-video and javascript-animation for code-rendered output, lower-thirds and talking-head-b-roll for broadcast overlays, and motion-art-direction for the senior creative judgment that sits above the techniques. Each skill is a folder with SKILL.md, references/ and a small scripts/ toolkit (freeze a frame, tile a contact sheet, probe the MP4), so the agent checks its own output before it hands it over.

## Installation

Install all ten core skills in one line:

```bash
npx skills add iart-ai/motion-skills
```

Or in Claude Code via the marketplace:

```bash
/plugin marketplace add iart-ai/motion-skills
/plugin install motion-skills@motion-skills
```

For live preview while the agent edits, run the local studio from the root of any repo:

```bash
npx iart-motion ~/Videos/launch-video
```

The studio rebuilds as the agent edits, tags each saved change as a git version, and accepts click-to-mark visual feedback. Code-only films need no API keys; optional ElevenLabs and Gemini keys add narration and generated pictures.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animation-principles | 2,027 | Easing curves and timing so motion feels natural, not stiff or robotic; tech-agnostic motion review. |
| animated-infographic | 1,996 | Sequenced infographic reveals: icons, key-number counters, connectors and section pacing. |
| motion-art-direction | 1,988 | Motion language, tone, pacing and cross-shot consistency for a whole piece. |
| talking-head-b-roll | 1,973 | B-roll motion graphics over a talking-head recording, timed to the spoken words. |
| chart-animation | 1,964 | Bar chart races, CSV-to-video, animated statistics and template x dataset batch rendering. |
| explainer-video | 1,956 | Script to storyboard to scene build to narration and caption sync for animated explainers. |
| lower-thirds | 1,904 | Transparent lower thirds and stream overlays rendered to WebM alpha or ProRes 4444. |
| javascript-animation | 1,903 | Zero-asset films drawn frame by frame on a canvas, rendered to MP4 with code-made music. |
| remotion-video | 1,860 | Programmatic React video rendered to MP4/GIF via the Remotion CLI. |
| repo-launch-video | 1,806 | A 15-30s launch video for a repo built from its README, code and changelog. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Motion graphics is a multi-step craft: write the script, storyboard the scenes, pick easing and pacing, draw or render the frames, then check the output frame by frame. These skills turn that whole pipeline into on-demand procedural knowledge an agent can load skill by skill, so a one-line request can become a rendered MP4 without the agent guessing at motion fundamentals.

The layout is agent-friendly. Each skill bundles its SKILL.md instructions with a references/ directory and a scripts/ toolkit that freezes frames, tiles contact sheets and probes the MP4, which means the agent can verify its own render instead of handing back a broken file. The repo-launch-video skill even traces every on-screen fact to a file in the repository, which is the right discipline for any agent that writes about code.

The scope is broad enough to be a default motion reference: charts from CSV, explainers, transparent lower thirds, b-roll timed to a transcript, Remotion and canvas rendering all live in one install. For a Hermes agent asked to produce video or motion output, this pack covers most of what the request will actually be.

## Usage

| You say | What happens |
|---|---|
| "Make a 20-second launch video for this repo" | repo-launch-video reads the README and code, renders to out/launch.mp4 and checks frames before finishing. |
| "Turn this CSV into an animated bar chart race" | chart-animation drives keyframes from the data and renders the video. |
| "This animation feels stiff, make it natural" | animation-principles picks easing curves and durations. |
| "Add b-roll to my talking-head recording" | talking-head-b-roll transcribes with word timings and overlays graphics. |
| "Make a transparent lower third for my stream" | lower-thirds draws it on a canvas and renders WebM with alpha. |
| "Draw every frame in JavaScript, no image assets" | javascript-animation produces a self-contained HTML canvas film and renders it to MP4. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iart-ai/motion-skills/master/skills/repo-launch-video/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/iart-ai/motion-skills/master/skills/animation-principles/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animation-principles | Pass | Pass | Pass |
| animated-infographic | Pass | Pass | Pass |
| motion-art-direction | Pass | Pass | Pass |
| talking-head-b-roll | Pass | Pass | Warn |
| chart-animation | Pass | Pass | Pass |
| explainer-video | Pass | Pass | Pass |
| lower-thirds | Pass | Pass | Pass |
| javascript-animation | Pass | Pass | Pass |
| remotion-video | Pass | Pass | Pass |
| repo-launch-video | Pass | Pass | Warn |

The sample covers all 10 indexed listings. Eight skills are clean Pass across all three scanners; talking-head-b-roll and repo-launch-video each carry a Snyk Warn, and there are no Fails.

## Limitations

- Snapshot data, verified 2026-12-18: 19,377 combined installs across 10 indexed listings; 3,310 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The repo frames the skills for Claude Code, Codex, Cursor, Gemini CLI and 40+ other agents; Hermes reads the SKILL.md layer, but the `.claude-plugin/` manifest and `allowed-tools` frontmatter are Claude Code conventions.
- Two skills carry a Snyk Warn; read the security pages before production use.
- This repo is a daily sync target: the skills folders are synced from 19 individual skill repos, which stay the source of truth, so the indexed install counts can drift from the tree over time.
- Optional narration and generated images need ElevenLabs or Gemini keys; without them the skills still produce code-only films.

## Related

- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup)
- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup)
- [E-Commerce Video Skills - Product Video Setup](/hermes/skills/catalog/iart-ai-ecommerce-video-skills-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the repo-launch-video skill from the root of a repo; it reads the README, package manifest, changelog and examples and traces every on-screen fact to a file.
- Use chart-animation for any "numbers into a video" request, and javascript-animation for zero-asset code-drawn films; the skills cross-reference each other for the right tool.
- Run the per-skill scripts (contact-sheet.sh, probe-mp4.sh, seek-shot.sh) so the agent checks frames before delivering output.
- Keep `npx iart-motion` running for live preview and click-to-mark feedback with Claude Code or Codex.
- Install the whole pack with one `npx skills add iart-ai/motion-skills` line rather than cherry-picking individual skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
