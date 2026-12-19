---
title: "Animaxxing Skills - GSAP Animation Suite Setup"
description: "johnpolacek/animaxxing-skills: 1.8K combined installs across 11 listings; GSAP skills for page transitions and component motion."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/johnpolacek-animaxxing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "gsap", "animation", "motion", "page transitions"]
---

# Animaxxing Skills - Setup Guide

**Source:** [johnpolacek/animaxxing-skills](https://www.skills.sh/johnpolacek/animaxxing-skills) via skills.sh - 1.8K combined installs across 11 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 42 stars, MIT license, `main` branch, last pushed 2026-10-28, 11 skill directories under `skills/<name>/SKILL.md` with shared references and recipe files (155 files).
**Category:** Web animation / GSAP motion
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 32 Pass, 1 Warn, 0 Fail.

Animaxxing Skills is a collection of AI agent skills for production-ready GSAP animation, organized into three composable families. Framework skills (gsap-vanilla, gsap-astro, gsap-sveltekit, gsap-nuxt, gsap-react-router, gsap-tanstack-router, gsap-nextjs) own routing, rendering, animation timing, interruption and cleanup. Motion skills (animaxxing, animaxxing-webgl) supply reusable effects that preserve a project's design, and style skills (style-animaxxing) carry a complete art direction.

The skills sit above the official GSAP skills, which cover the GSAP API itself, and the README recommends installing both. Every framework skill ships four shared references: initialization and recovery, device guidance, smooth scrolling, and transition archetypes.

## Installation

The README's recommended install is the skills CLI:

```bash
npx skills add https://github.com/johnpolacek/animaxxing-skills
```

The CLI auto-detects the installed agent. To target one explicitly, pass an agent flag such as:

```bash
npx skills add https://github.com/johnpolacek/animaxxing-skills --agent cursor
```

Claude Code users can add the plugin marketplace instead:

```text
/plugin marketplace add johnpolacek/animaxxing-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animaxxing | 242 | Reusable GSAP motion recipes that preserve your design: split-text entrances, scroll reveals, pointer effects, drag tracks, Flip morphs and more. |
| animaxxing-webgl | 200 | GSAP-driven WebGL image effects on one shared OGL renderer per document, with an accessible image fallback. |
| gsap-nextjs | 195 | Build or review Next.js App Router animation: page transitions, component enter/exit, scroll effects and cleanup. |
| gsap-vanilla | 192 | Build or review animation on plain HTML/CSS/JavaScript sites, including View Transitions and fetch/swap navigation. |
| gsap-astro | 168 | Build or review Astro animation: GSAP page transitions and ClientRouter swap hooks. |
| style-animaxxing | 167 | Apply the Animaxxing art direction: monochrome editorial design, poster type and a curated motion treatment. |
| gsap-react-router | 165 | Build or review React Router v7/v8 animation in framework, data or declarative mode. |
| gsap-tanstack-router | 157 | Build or review TanStack Router and TanStack Start animation. |
| gsap-sveltekit | 156 | Build or review SvelteKit animation on Svelte 5: page transitions, enter/exit and cleanup. |
| gsap-nuxt | 154 | Build or review Nuxt 3/4 animation: pageTransition and layoutTransition hooks, enter/exit and cleanup. |
| aesthetic-animaxxing | 5 | The pre-0.3.1 name of style-animaxxing, since renamed; install style-animaxxing instead. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Page transitions and component lifecycle motion are exactly where hand-written animation code breaks: interrupted navigation, duplicated tweens, missed cleanup, and first-paint flashes. The framework skills encode the full mount to unmount lifecycle (initial state, intro, settled, outro, end state) per router, so the agent knows when each phase runs and what must be cleaned up.

The motion skills stay framework-free and design-preserving, so the same effect recipes work whether the app is Next.js, Nuxt, SvelteKit, Astro or vanilla. That separation matters for reuse: install the matching framework skill plus a motion skill and the effect code ports across stacks.

The verification story is unusually strong for a skill repo: a companion test repository runs Playwright specs that assert the promised lifecycle behavior (no flash before intro, outro finishes before navigation, reduced-motion through every phase). Builders shipping animation-heavy features can trust the guidance is backed by executed checks.

## Usage

| You say | What happens |
|---|---|
| "Animaxx it" | Loads the full treatment: framework skill, motion skill and style skill together. |
| "Add a page transition to my Next.js app" | Loads gsap-nextjs for App Router transition, enter/exit and cleanup guidance. |
| "Add WebGL image effects without restyling" | Loads animaxxing-webgl for a shared OGL renderer with an image fallback. |
| "Give it the Swiss monochrome look" | Loads style-animaxxing for the Animaxxing art direction and tokens. |
| "We're animaxxing this landing page" | Loads the framework skill plus animaxxing so every element enters, rests and leaves. |
| "Make scroll feel smooth on my Astro site" | Loads gsap-astro for ClientRouter transitions and smooth-scroll guidance. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/johnpolacek/animaxxing-skills/main/skills/animaxxing/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/johnpolacek/animaxxing-skills/main/skills/gsap-nextjs/SKILL.md | head -12
```

Each skill also ships a `references/verification.md` with effect, text-stability and portability checks.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animaxxing | Pass | Pass | Pass |
| animaxxing-webgl | Pass | Pass | Pass |
| gsap-nextjs | Pass | Pass | Warn |
| gsap-vanilla | Pass | Pass | Pass |
| gsap-astro | Pass | Pass | Pass |
| style-animaxxing | Pass | Pass | Pass |
| gsap-react-router | Pass | Pass | Pass |
| gsap-tanstack-router | Pass | Pass | Pass |
| gsap-sveltekit | Pass | Pass | Pass |
| gsap-nuxt | Pass | Pass | Pass |
| aesthetic-animaxxing | Pass | Pass | Pass |

The sample covers 11 of 11 indexed listings. Every listing carries a Pass on the Gen Agent Trust Hub and Socket; gsap-nextjs carries a Warn on Snyk and the rest Pass. No listing carries a Fail.

## Limitations

- Snapshot data, verified 2026-12-18: 1,801 combined installs across 11 indexed listings; 42 GitHub stars; MIT license; last pushed 2026-10-28. Counts drift over time.
- aesthetic-animaxxing is the pre-0.3.1 name of style-animaxxing; the current tree carries style-animaxxing only, so replace old installs to avoid duplicate discovery.
- The skills sit above the official GSAP skills and do not cover the GSAP API itself; install both for API-level questions.
- Framework skills are version-scoped (React Router v7/v8, Svelte 5, Nuxt 3/4, Next.js App Router); older setups may need adaptation.
- gsap-nextjs carries a Snyk Warn; review it before production use.

## Related

- [GSAP Skills - GreenSock Animation Platform Setup](/hermes/skills/catalog/greensock-gsap-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [IART Web Animation Skills - GSAP and SVG Suite](/hermes/skills/catalog/iart-web-animation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the official GSAP skills alongside for API-level questions; Animaxxing assumes that base.
- Pair a framework skill with animaxxing for effects, or animaxxing-webgl for WebGL image effects.
- Replace old installs of motion-animaxxing and aesthetic-animaxxing with the new names to avoid duplicate discovery.
- Read each skill's references/verification.md to run the same checks CI runs before shipping animation work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
