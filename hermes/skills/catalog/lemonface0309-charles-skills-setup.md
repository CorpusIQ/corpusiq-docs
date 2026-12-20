---
title: "Charles Skills - Design, Reel Editing and QoL Setup"
description: "lemonface0309/charles-skills: 8.1K combined installs across 38 listings; design craft, reel editing and quality-of-life skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lemonface0309-charles-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "animation", "video editing"]
---

# Charles Skills - Setup Guide

**Source:** [lemonface0309/charles-skills](https://www.skills.sh/lemonface0309/charles-skills) via skills.sh - 8.1K combined installs across 38 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 650 stars, MIT license, `main` branch, last pushed 2026-12-20, skills grouped into four shelves (`design`, `drops`, `editing`, `qol`) under `skills/` with a SKILL.md per skill (1,343 files).
**Category:** UI design / animation / video editing
**Quality Tier:** 🟠 Orange. 20 of 38 sampled skills, 3 scanners each: 39 Pass, 16 Warn, 2 Fail.

Charles Skills is the working toolbox of LemonFace0309, a designer who publishes his app-design and reel-making skills on Instagram as @charles.unemployed. Every skill he has given away there lives in this repository, written for Claude Code, Codex and any agent that reads SKILL.md.

The 38 indexed listings split across four shelves. Design holds the app-craft skills (charles-unslop, charles-polish, charles-color-analysis, charles-unreasonable-craft, charles-ux-animation), drops holds one-craft specialists (hero mockups, posters, app audits, cinematic grading), editing holds the reel pipeline (scripting voice, talking-head editing, 3D and arcade explainer assets), and qol holds small time-savers (eli14, learn-anything, storage cleanup, analytics deep dives). The top listings are charles-unslop (717 installs) and charles-ux-animation (639).

## Installation

Install every skill with the skills.sh listing command:

```bash
npx skills add LemonFace0309/charles-skills --skill '*'
```

Add `-g` to install for every project. For one skill, name it:

```bash
npx skills add LemonFace0309/charles-skills --skill charles-unslop
```

In Claude Code you can add a whole shelf at once:

```text
/plugin install design --marketplace LemonFace0309/charles-skills
/plugin install drops --marketplace LemonFace0309/charles-skills
/plugin install editing --marketplace LemonFace0309/charles-skills
/plugin install qol --marketplace LemonFace0309/charles-skills
```

By hand, clone and copy a skill folder into `~/.claude/skills/` or `~/.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| charles-unslop | 717 | Turns AI-looking UI into a designed interface with a point of view. |
| charles-ux-animation | 639 | Decides how an interface moves: easing, springs, press states and the laws of UX. |
| charles-polish | 499 | Takes a working interface from fine to exceptional, fixing states, contrast, type and motion. |
| charles-design-laws | 373 | The 20 design laws as one procedure for designing or reviewing a screen or flow. |
| charles-color-analysis | 348 | Critiques a visual's colour with measurements and ranks OKLCH and hex fixes. |
| charles-unreasonable-craft | 347 | Award-level web and app design held to an Awwwards or Apple Design Award bar. |
| charles-store-screenshots | 342 | Renders App Store and Google Play screenshot sets that compete on the store. |
| charles-design-tips | 328 | 20 practical design tips as one procedure for building or reviewing a screen. |
| charles-hero-mockups | 303 | Mocks up award-level landing-page heroes as images. |
| charles-storage-cleanup | 289 | Finds what fills a Mac disk and frees space by clearing unused files safely. |
| charles-claude-editing | 282 | Edits raw talking-head footage into a finished reel with captions and music. |
| charles-3d-explainers | 277 | Cinematic 3D explainers and cutaways timed to a voiceover. |
| charles-arcade-assets | 273 | Retro pixel-art motion graphics timed to a voiceover. |
| charles-eli14 | 272 | Explains anything the way a great teacher would to a sharp 14-year-old. |
| charles-learn-anything | 271 | Builds a short interactive lesson that opens in Chrome. |
| charles-explainers-assets | 269 | Builds the visual for each point in a reel, timed to the words. |

The remaining 22 indexed listings range from 6 to 264 installs.

## Why This Matters for Hermes Agents

Builder-facing agents spend most of their time on screens that work but look generic, and on motion that reads as a slideshow. This suite attacks both ends at once: charles-unslop and charles-polish convert AI-looking UI into designed interfaces, while charles-ux-animation gives buttons, menus and page changes intent. Each skill encodes a named procedure with its own numbers and checks, so the agent is not improvising taste.

The editing shelf is the same idea applied to video: charles-scripting-voice makes scripts sound human, charles-claude-editing turns raw footage into a captioned reel, and charles-3d-explainers plus charles-arcade-assets generate timed visuals in two distinct looks. The qol shelf adds small deterministic helpers, from a 14-year-old-level explainer to a disk-space audit, that compose cleanly with other skills.

## Usage

| You say | What happens |
|---|---|
| "Unslop this login page" | charles-unslop audits the AI tells and restyles the screen with a point of view. |
| "Animate the add-to-cart flow" | charles-ux-animation plans easing, springs and press states for the interaction. |
| "Make three App Store screenshot sets" | charles-store-screenshots renders sets at Apple's exact sizes. |
| "Critique my hero image colours" | charles-color-analysis measures the palette and ranks OKLCH fixes with previews. |
| "Edit my talking-head video into a reel" | charles-claude-editing cuts dead space, adds captions, overlays and music. |
| "Make a pixel-art explainer for this voiceover" | charles-arcade-assets generates retro motion graphics timed to the words. |
| "Explain anti-aliasing to me" | charles-eli14 answers first, then defines terms in plain words. |

## Verification

Confirm the SKILL.md files resolve on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LemonFace0309/charles-skills/main/skills/design/charles-unslop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/LemonFace0309/charles-skills/main/skills/design/charles-polish/SKILL.md | head -12
```

After install, start a new session and invoke a skill by name (for example `/charles-unslop this login page`) to confirm it loads.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| charles-unslop | Pass | Pass | Warn |
| charles-ux-animation | Pass | Pass | Pass |
| charles-polish | Pass | Pass | Fail |
| charles-design-laws | Pass | Pass | Pass |
| charles-color-analysis | Pass | Pass | Warn |
| charles-unreasonable-craft | Pass | Pass | Warn |
| charles-store-screenshots | Pass | Pass | Warn |
| charles-design-tips | Pass | Pass | Pass |
| charles-hero-mockups | Pass | Pass | Warn |
| charles-storage-cleanup | Pass | Pass | Warn |
| charles-claude-editing | Pass | Pass | Warn |
| charles-3d-explainers | not parsed | not parsed | not parsed |
| charles-arcade-assets | Pass | Warn | Warn |
| charles-eli14 | Pass | Pass | Pass |
| charles-learn-anything | Pass | Pass | Warn |
| charles-explainers-assets | Pass | Pass | Warn |
| charles-reel-plans | Pass | Pass | Warn |
| charles-scripting-voice | Pass | Pass | Warn |
| charles-create-posters | Pass | Warn | Warn |
| charles-app-audit | Pass | Warn | Fail |

The sample covers 20 of 38 indexed listings. Every skill passes the Gen Agent Trust Hub; two skills carry a Snyk Fail (charles-polish, charles-app-audit) and charles-app-audit also carries a Socket Warn. charles-3d-explainers returned not parsed on all three scanners, so treat it as unreviewed.

## Limitations

- Snapshot data, verified 2026-12-19: 8,050 combined installs across 38 indexed listings; 650 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- The MIT licence has exceptions the README spells out: charles-unslop is CC BY 4.0 (adapted from unslop), Paper Shaders inside charles-hero-effects keep Apache-2.0, and the editing kits bundle SIL Open Font License fonts with third-party textures and models.
- charles-hero-effects downloads and runs Paper Shaders and Depth Anything V2, so it pulls third-party code at render time.
- The skills are written for Claude Code and Codex; SKILL.md-capable agents can read them, but the `/plugin` and `$skill` invocation syntax is host-specific.
- Some editing skills expect the user's own footage and references, so they cannot run unattended without inputs.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Genjutsu - Front-End Craft Skills for Agents](/hermes/skills/catalog/genjutsu-setup)
- [iart JavaScript Animation Skills - Code-Drawn Motion](/hermes/skills/catalog/iart-javascript-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one shelf at a time rather than all 38 skills; the four shelves map cleanly to design, drops, editing and qol work.
- A screen that still looks AI-made goes to charles-unslop first; a designed screen that needs finishing goes to charles-polish.
- Leave off `--skill` on the npx command to pick from a list grouped by shelf.
- Prefer one install method: a skill installed both as a plugin and by hand loads twice.
- The editing skills assume the user's own footage, so gather references and clips before invoking them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
