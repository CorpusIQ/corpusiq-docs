---
title: "AI Animation Skills - HTML Motion and Video Setup"
description: "unclecheng-li/ai_animation: 1.4K combined installs across 30 listings; skills that turn prompts into animated HTML pages and code-rendered videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/unclecheng-li-ai_animation-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "html animation", "motion design", "video rendering"]
---

# AI Animation Skills - Setup Guide

**Source:** [unclecheng-li/ai_animation](https://www.skills.sh/unclecheng-li/ai_animation) via skills.sh - 1.4K combined installs across 30 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 1,990 stars, MIT license, `master` branch, last pushed 2026-12-20, self-contained skills under `skills/<name>/SKILL.md` with README, references and assets, 11,155 files.
**Category:** Animated HTML / motion design and code-rendered video (demo pages, charts, UI simulation)
**Quality Tier:** 🟠 Orange. 20 of 30 sampled skills, 3 scanners each: 42 Pass, 9 Warn, 3 Fail.

AI Animation Skills (unclecheng-li/ai_animation) is a large collection of agent skills for generating polished animated HTML (its README title translates to "a collection of skills for generating cool HTML animations with AI"). Each skill is a self-contained folder with a SKILL.md instruction file, a human README, prompt references and template HTML assets.

The suite spans PPT-style presentations, educational flowcharts, network-protocol visualization, dynamic architecture diagrams, handwritten study notes, card-theater narratives, per-shot video demo pages, phone and Windows 11 UI simulations, Swiss-style chart pages, a 1,262-package GSAP motion library, deterministic code-rendered music videos, FrameProof video QA and an anime IP stage. The 30 indexed listings include short-name and motion-library entries that sit below the main 18 skills documented in the README.

## Installation

Install all skills from the listing, or a single skill by path:

```bash
npx skills add https://github.com/Unclecheng-li/AI_Animation
npx skills add https://github.com/Unclecheng-li/AI_Animation/tree/main/skills/ppt-animation
```

A git clone plus manual copy is also documented:

```bash
git clone https://github.com/Unclecheng-li/AI_Animation.git
```

The README's per-skill URLs reference a `main` branch while the repository's recorded default branch is `master`; adjust the path if the per-skill add fails.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dynamic-archify | 183 | Build architecture, workflow, sequence, dataflow and lifecycle diagrams as animated HTML with SVG and PNG/SVG/GIF/WebM export. |
| ppt-animation | 182 | Generate PPT-style paged HTML presentations with dark, newspaper or minimal themes. |
| flowchart | 169 | Generate educational flowchart and concept-diagram animation pages with CSS and SVG. |
| 学霸笔记 | 161 | Handwritten-notebook-style study notes as HTML; two template styles. |
| network-protocol-viz | 156 | Visualize network protocols such as TCP/IP, IPv4, Ethernet, routing and HTTPS as animated HTML. |
| card-theater | 109 | Sidebar narrative plus 3D card carousel demo pages with scroll, coverflow and focus modes. |
| video-shot-demos | 86 | One-shot-per-HTML demo animations for video scripts, with a cinematic player and 29 style rotations. |
| phone-ui-demos | 72 | Phone-system-UI style cinematic demo pages: lock screen, chat, settings and app screens. |
| stacked-data-cards | 53 | Stacked data argument cards that cascade in on a millisecond timeline, aligned to narration. |
| win11-ui-demos | 42 | Windows 11 system-UI simulation pages: desktop, Explorer, start menu, dialogs and recovery screens. |
| ui2v-motions | 40 | The UI2V motion library: 1,262 GSAP motion packages with a use-case index for demo pages. |
| swiss-shot-demos | 37 | Swiss-style chart-driven shot pages; editorial layout with one chart per page. |
| code-mv-render | 28 | Deterministic code-rendered music videos and data documentaries where frame equals function of time. |
| video-qa-frameproof | 25 | Post-generation QA for agent or code videos: blank frames, subtitles, audio and codec metadata. |
| opus-video-skills | 25 | Opus 5.5 code-video styles: hand-drawn animation MVs and kinetic-reel typography and WebGL. |
| lemo-opuscar | 24 | Lemo-Opuscar code-director video style library: 59 Canvas and WebGL styles for shorts and MVs. |

The remaining 14 indexed listings range from 1 to 23 installs.

## Why This Matters for Hermes Agents

Explaining a technical idea often fails on the visual layer, and hand-writing HTML for every diagram and demo page does not scale. This suite turns a prompt into a complete single-file animated page, which is the fastest path from a written explanation to a shareable visual.

The breadth is the point: the skills cover the same content in many visual idioms, from editorial Swiss-style charts to phone and desktop UI simulation to code-rendered music videos. A builder can pick the idiom that fits the audience rather than forcing every idea through one template.

The code-mv-render and FrameProof skills are the most engineering-relevant: they treat a video as a deterministic render where every frame is a function of time, then QA the output for blank frames, subtitle and codec issues. That deterministic-frame mindset transfers to any agent pipeline that must produce reproducible media.

## Usage

| You say | What happens |
|---|---|
| "Make a PPT-style demo about the HTTP protocol, dark theme, 5 pages" | Loads ppt-animation and generates the paged HTML presentation. |
| "Visualize the TCP three-way handshake" | Loads network-protocol-viz and produces an animated protocol diagram. |
| "Draw a microservices architecture diagram with flowing animation" | Loads dynamic-archify and renders the SVG diagram with a theme toggle and export. |
| "Turn these notes into handwritten study notes, style A" | Loads 学霸笔记 and produces the notebook-style HTML page. |
| "Turn this video script into per-shot demo pages" | Loads video-shot-demos and generates one HTML per shot. |
| "Show this app feature as a phone screen recording" | Loads phone-ui-demos and builds the phone-UI style demo page. |
| "QA this generated MP4 for blank frames and subtitles" | Loads video-qa-frameproof and runs the FrameProof checks. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/unclecheng-li/ai_animation/master/skills/ppt-animation/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/unclecheng-li/ai_animation/master/skills/dynamic-archify/SKILL.md | head -20
```

After installing, open one generated HTML file in a browser to confirm the animation renders, and read a skill's references prompts file to learn the inputs it expects before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dynamic-archify | Pass | Pass | Warn |
| ppt-animation | Pass | Pass | Pass |
| flowchart | Pass | Pass | Warn |
| 学霸笔记 | not parsed | not parsed | not parsed |
| network-protocol-viz | Pass | Pass | Pass |
| card-theater | Pass | Pass | Pass |
| video-shot-demos | Pass | Warn | Pass |
| phone-ui-demos | Pass | Pass | Pass |
| stacked-data-cards | Pass | Pass | Pass |
| win11-ui-demos | Pass | Pass | Pass |
| ui2v-motions | not parsed | not parsed | not parsed |
| swiss-shot-demos | Warn | Fail | Pass |
| code-mv-render | Pass | Pass | Pass |
| video-qa-frameproof | Pass | Pass | Warn |
| opus-video-skills | Pass | Pass | Pass |
| lemo-opuscar | Warn | Pass | Warn |
| hyperframes | Pass | Pass | Pass |
| nozomi-stage | Fail | Pass | Fail |
| wireframe-portal-title | Pass | Pass | Warn |
| diagram-design | Pass | Pass | Warn |

The sample covers 20 of 30 indexed listings. Two skills (学霸笔记 and ui2v-motions) have no parsed verdicts on any scanner. The remaining 18 show 3 Fail (nozomi-stage on the trust hub and Snyk, swiss-shot-demos on Socket) and 9 Warn. These are prompt-and-asset skills that produce local HTML files, but nozomi-stage and swiss-shot-demos carry flags, so re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,432 combined installs across 30 indexed listings; 1,990 GitHub stars; MIT; last pushed 2026-12-20. Counts drift over time.
- The 30 indexed listings outnumber the 18 skills the README documents; short-name and motion-library listings fill the rest, and some (such as dynami-carchify and archify) appear to be index typos or variants.
- The README references a `main` branch in install URLs while the repository's recorded default branch is `master`.
- One indexed listing, 学霸笔记, carries a Chinese skill name that is kept verbatim here and in the security table.
- Many skills are large (the ui2v-motions mirror alone is over 600 MB), so full installs are heavy.

## Related

- [Huashu Skills - 22-Skill Content Production Pack](/hermes/skills/catalog/huashu-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Diagram Design - Editorial HTML and SVG Diagrams](/hermes/skills/catalog/diagram-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need; the full repo includes a 600 MB-plus motion library.
- Pick the visual idiom per audience: Swiss-style charts for editorial, phone or Win11 simulation for product, code-mv-render for video.
- Use ppt-animation and flowchart for quick teaching visuals, and dynamic-archify when the output must export to PNG or WebM.
- Read a skill's references prompts file before generating, since each skill has its own input shape.
- Run video-qa-frameproof after any code-mv-render or HyperFrames export to catch blank frames and codec issues.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
