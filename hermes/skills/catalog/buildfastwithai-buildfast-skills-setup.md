---
title: "BuildFast Skills - Web, Game and Avatar Build Setup"
description: "buildfastwithai/buildfast-skills: 1.4K combined installs across 8 listings; build playbooks for web UI, browser games, SVGs and avatars."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/buildfastwithai-buildfast-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "landing page", "svg", "threejs", "ui"]
---

# BuildFast Skills - Setup Guide

**Source:** [buildfastwithai/buildfast-skills](https://www.skills.sh/buildfastwithai/buildfast-skills) via skills.sh - 1.4K combined installs across 8 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 23 stars, MIT license, `main` branch, last pushed 2026-11-17, one self-contained folder per skill at the repo root (268 files).
**Category:** Web build playbooks
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 3 Warn, 0 Fail.

BuildFast Skills packages the missing craft between an AI-generated first draft and a finished product into repeatable build playbooks. Each skill gives an agent the decisions, reference material, starter assets, guardrails and a verification loop for one outcome: a landing page, a storefront, a premium UI revamp, a talking avatar, a Three.js browser game, an SVG illustration, or a motion-graphics MP4.

Every skill follows the same philosophy: one clear job, one deliberate workflow, one measurable finish line. The collection uses the portable SKILL.md format, keeps each skill self-contained, and is explicit about what it will not fake (production checkout, testimonials, lip sync driven by a timer, a pretty scene passed off as a finished game).

## Installation

Install the collection and pick skills:

```bash
npx skills@latest add https://github.com/buildfastwithai/buildfast-skills
```

Or install one skill directly:

```bash
npx skills@latest add https://github.com/buildfastwithai/buildfast-skills --skill premium-ui-revamp-skill
```

Add `--global` to use a skill across projects, then restart the agent and ask for the outcome in plain language. For agents without a skill system, copy a complete `*-skill` folder into the agent's skill directory, keeping `references/`, `scripts/` and `assets/` intact.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motion-studio | 246 | Produce motion-graphics MP4s from a brief in 51 visual styles and any aspect ratio. |
| create-svg | 212 | Make polished, editable SVGs in 44 styles: illustrations, logos, icons and posters. |
| premium-ui-revamp-skill | 190 | Audit and revamp an existing web interface into a polished, product-specific experience. |
| talking-avatar-skill | 184 | Build a realtime voice-chat app with a talking avatar from a photo or description. |
| threejs-game-generator-skill | 183 | Build or extend an original 3D browser game with a complete loop, controls and audio. |
| landing-page-generator-skill | 183 | Generate a production-ready, high-converting landing page as a single HTML file. |
| crazy-ecommerce-builder-skill | 181 | Build an unconventional, brand-specific storefront from a loose product brief. |
| godot-web-3d-demo-skill | 44 | Build a short, polished Godot 4 3D browser demo or visual vertical slice. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

These skills answer the hardest part of code generation: getting from a plausible first draft to something coherent, responsive and finished. Each playbook bakes in the decisions, references, starter assets and a verification loop that a general-purpose agent would otherwise have to invent per task, so the same request lands consistently.

The collection is deliberately outcome-shaped rather than tool-shaped. A landing page, a storefront, a game and an avatar are different finish lines, and the skills keep them separate, with an honest completion standard and a "what BuildFast will not fake" list that prevents the agent from claiming a decorative scene is a playable game.

For a builder who already has a coding agent, the two newer skills, motion-studio and create-svg, add a visual layer the core five do not cover: a motion designer and an SVG art director that plan, render and inspect their own output before delivering.

## Usage

| You say | What happens |
|---|---|
| "Redesign this dashboard, keep every workflow" | premium-ui-revamp-skill revamps the interface while preserving behavior. |
| "A signup page for the webinar" | landing-page-generator-skill produces a conversion-focused HTML page. |
| "Make a talking avatar from this photo" | talking-avatar-skill scaffolds a realtime voice-chat app with lip sync. |
| "Turn this idea into a playable browser game" | threejs-game-generator-skill builds the loop, controls, audio and states. |
| "Draw a fox as a cyberpunk SVG" | create-svg routes the style, builds layered art and renders it for inspection. |
| "Make a 30-second product ad from this brief" | motion-studio plans a storyboard, renders frames and runs QC. |
| "Build a wild storefront for my brand" | crazy-ecommerce-builder-skill invents a visual direction and a working cart. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/buildfastwithai/buildfast-skills/main/premium-ui-revamp-skill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/buildfastwithai/buildfast-skills/main/motion-studio-skill/SKILL.md | head -12
```

The README's own validation confirms discovery and the bundled Python helpers:

```bash
npx skills@latest add . --list
python -m compileall -q landing-page-generator-skill/scripts
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motion-studio | Warn | Warn | Pass |
| create-svg | Pass | Pass | Pass |
| premium-ui-revamp-skill | Pass | Pass | Pass |
| talking-avatar-skill | Pass | Pass | Pass |
| threejs-game-generator-skill | Pass | Pass | Pass |
| landing-page-generator-skill | Pass | Pass | Pass |
| crazy-ecommerce-builder-skill | Pass | Pass | Pass |
| godot-web-3d-demo-skill | Pass | Pass | Warn |

The sample covers all 8 indexed listings. There are no Fail cells; motion-studio carries Warn on the Gen Agent Trust Hub and Socket, and godot-web-3d-demo-skill carries a Snyk Warn. Six of eight skills are clean on all three scanners.

## Limitations

- Snapshot data, verified 2026-12-21: 1,423 combined installs across 8 indexed listings; 23 GitHub stars; MIT license; last pushed 2026-11-17. Counts drift over time.
- The listing names for two skills (motion-studio, create-svg) differ from their repo folders (motion-studio-skill, create-svg-skill); the SKILL.md files live under the folder names.
- The README's main table advertises five skills, but the install index lists eight; motion-studio, create-svg and godot-web-3d-demo-skill are documented only in their own folders.
- The skills require an agent with SKILL.md support; for agents without a skill system you must attach the SKILL.md and its linked files manually.
- Some outputs need external services (OpenAI Realtime for the avatar, ecommerce providers), and the skills will surface missing credentials rather than fake them.

## Related

- [AnySearch - Real-Time Search Engine Skill](/hermes/skills/catalog/anysearch-skill-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Mention the skill by name for explicit control, or just describe the job and let a compatible agent match the description.
- Keep the `*-skill` folder intact when copying, so linked references, scripts and assets stay available.
- Run the Python compileall checks in Verification before trusting a fresh install.
- For a storefront, start from a brand or product idea and let crazy-ecommerce-builder-skill invent the direction rather than pasting a template.
- Use `--global` only when you want the skill across projects; otherwise omit it to keep the install project-scoped.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
