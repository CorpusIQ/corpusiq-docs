---
title: "Three.js Skills - WebGL Design and Game Development Setup"
description: "softwareinfocus/threejs-skills: 3.2K combined installs across 96 listings; agent skills for Three.js scenes, GSAP motion, WebGL effects and web games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/softwareinfocus-threejs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "three.js", "webgl", "gsap", "web design"]
---

# Three.js Skills - Setup Guide

**Source:** [softwareinfocus/threejs-skills](https://www.skills.sh/softwareinfocus/threejs-skills) via skills.sh - 3.2K combined installs across 96 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-08-18, skills nested under `agent-skills/<category>/<skill>/SKILL.md` (categories: codex, game-development, media, ui, web-design), 891 files.
**Category:** Web design and frontend engineering (Three.js scenes, WebGL effects, GSAP motion, scroll storytelling, web games, UI style systems)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 54 Pass, 3 Warn, 3 Fail.

softwareinfocus/threejs-skills is a large catalog of portable agent skills for designers and builders using Codex, Claude, Cursor and other AI coding agents. The README describes it as 123 skills across five categories: Codex workflows, media, UI, game development and web design. skills.sh indexes 96 listings, and the web-design category dominates with Three.js scenes, GSAP and Lenis motion systems, scroll storytelling, WebGL background effects and a long tail of visual style and layout systems.

Each skill is a plain Markdown folder: a SKILL.md playbook plus optional references, articles, scripts, assets and a portable demo/index.html proof page. Skills are loaded by copying the folder into the agent's setup or pointing the agent at the SKILL.md, not through a package manager.

## Installation

The skills.sh listing command is:

```bash
npx skills add softwareinfocus/threejs-skills
```

The README carries no installer. Skills are plain Markdown folders loaded per agent. For Codex, load the relevant SKILL.md before acting. For Claude Code, reference the skill from CLAUDE.md, copy it into your Claude skills setup, or open the SKILL.md directly. For Cursor, point rules or chat context at the skill folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threejs | 46 | Build or debug interactive 3D scenes with Three.js: scene, camera, renderer, lights, materials, GLTF loading, controls and performance. |
| build-awwwards-quality-sites | 41 | Art-direct motion-rich marketing, editorial and portfolio sites with original imagery, GSAP choreography and one smooth-scroll engine. |
| cinematic-gsap-lenis-motion-system | 40 | Build premium cinematic motion systems with GSAP, ScrollTrigger and Lenis for editorial and portfolio sites. |
| scroll-world-storytelling | 38 | Turn a story or article into a cinematic scroll-driven page with scrubbed video, a Three.js world or HTML/SVG typography. |
| scroll-scrubbed-visual-sequence | 37 | Build reversible scroll-controlled visual transformations over video, image sequences, canvas, SVG or DOM. |
| cinematic-scroll-storytelling | 37 | Create cinematic scroll-driven landing pages with Lenis, ScrollTrigger, sticky card stacks and parallax. |
| build-threejs-scroll-worlds | 37 | Build rich scroll-controlled Three.js experiences as one persistent 3D world across authored chapters. |
| webgl-3d-object | 36 | Create a faceted 3D WebGL hero object with physical materials, lighting and floating motion. |
| optimize-web-animations | 36 | Profile and optimize frontend animation, canvas and WebGL performance, memory leaks and jank. |
| gsap-scrolltrigger-storytelling | 36 | Build cinematic sticky product storytelling with GSAP ScrollTrigger and scroll-synced animation. |
| animation-systems | 36 | Design product-grade web motion like Stripe and Linear: easing, choreography, scroll and reduced motion. |
| optimize-threejs-games | 35 | Profile and improve Three.js or WebGL game performance without regressing gameplay. |
| high-contrast-skeuomorphic-clean | 35 | Create a high-contrast skeuomorphic design system with molded dark surfaces and tactile depth. |
| gsap | 35 | Add or debug professional web animations with GSAP timelines, ScrollTrigger, stagger and transforms. |
| background-grid-webgl | 35 | Create a perspective WebGL background grid with fading lines, particle haze and camera parallax. |
| add-shader-cursor-trail | 35 | Add a Shaders WebGPU halftone cursor-trail mouse effect with chromatic ripples and fallbacks. |

The remaining 80 indexed listings range from 32 to 34 installs.

## Why This Matters for Hermes Agents

Rich web motion is easy to ask for and hard to get right, and the failure modes are measurable: flat fades, janky scroll, heavy WebGL that tanks a frame budget. This catalog packages that craft as small, task-scoped SKILL.md files an agent picks per job, so a Hermes agent gets concrete presets for easing, scroll choreography, Three.js scene setup and shader effects instead of inventing them per project.

The performance skills matter for builders who pay per interaction: optimize-web-animations and optimize-threejs-games give the agent a checklist for draw calls, memory leaks and off-screen animation, which keeps motion from becoming a liability. The demo/index.html proof pages are also useful: they let the agent show a working effect before wiring it into a real page.

For agents running locally or in restricted environments, the skills are plain Markdown with no package manager, so they work anywhere the files can be copied and read.

## Usage

| You say | What happens |
|---|---|
| "Add a 3D hero object to this page" | Loads webgl-3d-object and builds a faceted WebGL object with materials and lighting. |
| "Make this scroll feel cinematic" | Loads cinematic-gsap-lenis-motion-system or gsap and applies GSAP, ScrollTrigger and Lenis motion. |
| "Turn this article into a scroll story" | Loads scroll-world-storytelling and picks a renderer: scrubbed video, Three.js world or HTML typography. |
| "Add a WebGL background grid" | Loads background-grid-webgl and creates a perspective grid with particle haze and parallax. |
| "This Three.js game is dropping frames" | Loads optimize-threejs-games and profiles draw calls, texture budgets and animation loops. |
| "Add a halftone cursor trail" | Loads add-shader-cursor-trail and applies the WebGPU shader effect with fallbacks. |
| "Build an Awwwards-style landing page" | Loads build-awwwards-quality-sites and art-directs the full page with motion and imagery. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/softwareinfocus/threejs-skills/main/agent-skills/web-design/threejs/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/softwareinfocus/threejs-skills/main/agent-skills/web-design/build-awwwards-quality-sites/SKILL.md | head -8
```

After installing, confirm the skill folder is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threejs | Pass | Pass | Pass |
| build-awwwards-quality-sites | Pass | Pass | Pass |
| cinematic-gsap-lenis-motion-system | Pass | Pass | Pass |
| scroll-world-storytelling | Pass | Pass | Fail |
| scroll-scrubbed-visual-sequence | Pass | Pass | Pass |
| cinematic-scroll-storytelling | Pass | Pass | Pass |
| build-threejs-scroll-worlds | Pass | Pass | Pass |
| webgl-3d-object | Fail | Pass | Pass |
| optimize-web-animations | Pass | Pass | Pass |
| gsap-scrolltrigger-storytelling | Warn | Warn | Pass |
| animation-systems | Pass | Pass | Pass |
| optimize-threejs-games | Pass | Pass | Pass |
| high-contrast-skeuomorphic-clean | Pass | Warn | Pass |
| gsap | Pass | Pass | Pass |
| background-grid-webgl | Fail | Pass | Pass |
| add-shader-cursor-trail | Pass | Pass | Pass |
| threejs-landscape | Pass | Pass | Pass |
| webgl-landing-steering | Pass | Pass | Pass |
| technical-wireframe-info-layout | Pass | Pass | Pass |
| shaders-cursor-ripples | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings, with 54 Pass, 3 Warn and 3 Fail across the three scanners. The three Fail cells land in scroll-world-storytelling (Snyk), webgl-3d-object (Gen Agent Trust Hub) and background-grid-webgl (Gen Agent Trust Hub). The remaining 76 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 3,200 combined installs across 96 indexed listings; 3 GitHub stars; MIT; last pushed 2026-08-18. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 123 skills while skills.sh indexes 96 listings, so the exact catalog size differs by source.
- Skills are plain Markdown folders with no package manager; install means copying folders or pointing the agent at the SKILL.md.
- The README's trailing repository section points at github.com/MengTo/Skills rather than the softwareinfocus/threejs-skills source.

## Related

- [Three.js Skills - 3D Graphics Toolkit for Agents](/hermes/skills/catalog/threejs-skills-setup)
- [Three.js Agent Skills - 3D & WebGL Suite Setup](/hermes/skills/catalog/threejs-agent-skills-setup)
- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup)
- [Web Design Studio - Cinematic Scroll and Motion Skills](/hermes/skills/catalog/mustbesimo-web-design-studio-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time by copying its folder; the catalog is large and a long skill list can bloat agent context.
- Ask for the result, not the skill name; the agent picks the right SKILL.md from its description.
- Open demo/index.html first when you want to see an effect before committing to a skill.
- Pair optimize-web-animations or optimize-threejs-games with any Three.js or GSAP skill to keep motion performant.
- Keep links in REFERENCES.md and long explanations in ARTICLE.md, matching the repo's own conventions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
