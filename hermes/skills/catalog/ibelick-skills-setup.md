---
title: "Ibelick Skills - UI Design and Taste Setup Guide"
description: "ibelick/skills: 32.1K combined installs across 15 listings; UI design, taste extraction, accessibility and motion skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ibelick-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "taste", "front-end"]
---

# Ibelick Skills - Setup Guide

**Source:** [ibelick/skills](https://www.skills.sh/ibelick/skills) via skills.sh - 32.1K combined installs across 15 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 3,520 stars, MIT license, `main` branch, last pushed 2026-12-11, 15 skills at `skills/<name>/SKILL.md` (45 files).
**Category:** UI design / taste extraction / front-end craft
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 36 Pass, 7 Warn, 2 Fail.

Ibelick Skills is the "Making things with agents" collection behind UI Skills, browseable at ui-skills.com. The 15 skills center on one idea: let an agent see a visual reference as a working canvas of palette, fonts, type scale and key elements, then build, audit and polish interfaces against that evidence.

The suite splits into three tracks. Taste skills (extract-taste, refine-taste, create-canvas, component-canvas) turn references into explorable canvases. Build and audit skills (improve-ui, baseline-ui, fixing-accessibility, fixing-metadata, fixing-motion-performance, create-design-md, ui-skills-root) clean up, document and correct interfaces. Presentation skills (device-frames, photographing-software, filming-software, session-reels) frame and film the result, including turning past coding sessions into a swipeable reel feed.

## Installation

The README carries a skills.sh install command:

```bash
npx skills add ibelick/skills
```

From a local checkout, run `npx skills add .` in the repo root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| extract-taste | 4,196 | Turn a website, image, video or app into a taste canvas of palette, fonts, type scale and key elements. |
| improve-ui | 2,822 | Audit a product surface against its own design evidence and write implementation plans for verified UI issues. |
| baseline-ui | 2,440 | Quickly deslop UI code by fixing spacing, hierarchy, typography and small layout issues. |
| fixing-accessibility | 2,275 | Audit and fix HTML accessibility issues: ARIA labels, keyboard navigation, focus, contrast and form errors. |
| ui-skills-root | 2,202 | Select the smallest useful UI Skills context through the ui-skills CLI before UI work. |
| fixing-motion-performance | 2,182 | Audit and fix animation performance issues: layout thrashing, compositor properties and scroll-linked motion. |
| create-design-md | 2,110 | Create or update a DESIGN.md documenting a product's design language, tokens and guidance. |
| fixing-metadata | 2,027 | Audit and fix HTML metadata: titles, meta descriptions, canonical URLs, Open Graph and JSON-LD. |
| device-frames | 1,932 | Place screenshots, videos or live mockups inside phone, tablet, watch, laptop and browser frames. |
| component-canvas | 1,890 | Build a full-screen, interactive canvas to explore existing UI components and variants. |
| photographing-software | 1,889 | Create photographic images of software on realistic devices with depth of field and film finish. |
| filming-software | 1,881 | Make a product film of software as moving shots joined by hard cuts, rendered frame by frame to MP4. |
| create-canvas | 1,865 | Build a freeform canvas to explore, compare and iterate on anything. |
| session-reels | 1,781 | Turn past coding-agent sessions into a swipeable web feed of short visual reels, exportable as MP4. |
| refine-taste | 598 | Bring a taste canvas closer to its source one version at a time, saving each pass as v2, v3. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Design work for agents usually fails at the same step: the agent has no durable reference for what "the style" is, so every screen drifts. extract-taste solves that by encoding a reference as real code the agent can build from, and refine-taste turns one-shot extraction into an iterable loop that converges on the source.

The audit skills are explicitly read-only or plan-only. improve-ui writes implementation plans for another agent rather than editing product source, and create-design-md distills tokens and conventions without promoting accidental patterns into design decisions. That separation of "diagnose" from "execute" is a pattern worth copying into any agent pipeline.

The presentation track fills the gap between a working build and a launchable artifact: device frames, photographed or filmed software, and a session reel that turns a week of agent output into a browsable visual history.

## Usage

| You say | What happens |
|---|---|
| "Extract the taste of this site" | extract-taste builds a canvas of palette, fonts, type scale and key elements in code. |
| "Clean up this screen's spacing and hierarchy" | baseline-ui fixes spacing, hierarchy, typography and layout issues. |
| "Audit this page for accessibility problems" | fixing-accessibility checks ARIA, keyboard navigation, focus, contrast and forms. |
| "Write a design doc for this product" | create-design-md produces a DESIGN.md with tokens and conventions. |
| "Put this screenshot in a phone frame" | device-frames places the image in a phone, tablet or laptop frame. |
| "Make a launch film of the app" | filming-software renders moving shots with hard cuts to MP4. |
| "Show me what I built this week" | session-reels opens a swipeable reel feed of past sessions. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ibelick/skills/main/skills/improve-ui/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ibelick/skills/main/skills/extract-taste/SKILL.md | head -12
```

After installing, confirm the skills directory holds the 15 `SKILL.md` files, then run extract-taste on a reference before wiring it into a build loop.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| extract-taste | Warn | Pass | Fail |
| improve-ui | Pass | Pass | Pass |
| baseline-ui | Pass | Pass | Pass |
| fixing-accessibility | Pass | Pass | Pass |
| ui-skills-root | Pass | Pass | Warn |
| fixing-motion-performance | Pass | Pass | Pass |
| create-design-md | Pass | Pass | Warn |
| fixing-metadata | Pass | Pass | Pass |
| device-frames | Pass | Pass | Warn |
| component-canvas | Pass | Pass | Pass |
| photographing-software | Pass | Pass | Warn |
| filming-software | Pass | Pass | Warn |
| create-canvas | Pass | Pass | Pass |
| session-reels | Pass | Pass | Fail |
| refine-taste | Pass | Pass | Warn |

The sample covers all 15 indexed listings. One skill (extract-taste) carries a Gen Agent Trust Hub Warn and a Snyk Fail, session-reels carries a Snyk Fail, and six skills carry a Snyk Warn; the rest pass all three scanners. Review extract-taste and session-reels before running them against untrusted references.

## Limitations

- Snapshot data, verified 2026-12-19: 32,090 combined installs across 15 indexed listings; 3,520 GitHub stars; MIT license; last pushed 2026-12-11. Counts drift over time.
- extract-taste ships a canvas toolchain with a `measure.mjs` script and a canvas HTML surface; review those before pointing it at untrusted third-party references.
- The README frames the repo as skills for agents generally, and the `allowed-tools` frontmatter field is a Claude Code convention that other agents may ignore.
- refine-taste depends on extract-taste having already produced a taste canvas; it cannot start from nothing.
- session-reels renders past sessions to a local web feed and MP4 export; it needs the session history those reels are built from.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Genjutsu - Front-End Craft Skills for Agents](/hermes/skills/catalog/genjutsu-setup)
- [UX UI Agent Skills - Design Gates for Coding Agents](/hermes/skills/catalog/ux-ui-agent-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with extract-taste on the reference, then refine-taste to converge; never hand-edit the canvas before the first extraction run.
- Use ui-skills-root before UI work to load only the smallest useful set of skills for the task.
- Treat improve-ui and create-design-md as read-only diagnostics; let a second agent execute the plan they produce.
- For launch assets, prefer photographing-software for stills and filming-software for motion; both render real-looking results rather than flat mockups.
- Pair session-reels with a weekly recap prompt to turn accumulated agent output into a reviewable reel.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
