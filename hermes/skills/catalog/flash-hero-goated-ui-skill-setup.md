---
title: "GOATED UI Skill - Awwwards-Grade Front-End Setup"
description: "flash-hero/goated-ui-skill: 0.3K combined installs across 1 listing; 474 verified recipes for Awwwards-grade front ends, from scroll to WebGL."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flash-hero-goated-ui-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "front-end", "animation", "gsap", "webgl"]
---

# GOATED UI Skill - Setup Guide

**Source:** [flash-hero/goated-ui-skill](https://www.skills.sh/flash-hero/goated-ui-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 27 stars, MIT, `main` branch, last pushed 2026-09-30, single skill `skills/frontend-atlas/SKILL.md` with 18 reference files and audit scripts, 38 files.
**Category:** Front-end design / motion and scroll engineering
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

flash-hero/goated-ui-skill ships frontend-atlas, a single agent skill that knows how to build the motion, scroll, type and interaction seen on award-winning sites. It holds 474 verified recipes: GSAP ScrollTrigger with Lenis, CSS scroll-driven animations, view transitions, text effects, WebGL shaders and modern CSS, for Claude Code, Cursor, Codex and 70+ other agents.

The skill is the implementation layer rather than taste advice: every TypeScript and TSX recipe type-checks against pinned library versions, and the signature recipes were run in Chromium and audited. A 250-line router (SKILL.md) plus an index of 474 anchored recipes means the agent opens only the section it needs from roughly 28,000 lines of references.

## Installation

As a Claude Code plugin:

```text
/plugin marketplace add flash-hero/GOATED-UI-SKILL
/plugin install goated-ui@goated-ui-skill
```

For any agent (Claude Code, Cursor, Codex, Gemini CLI, GitHub Copilot, OpenCode and 70+ more):

```bash
npx skills add flash-hero/GOATED-UI-SKILL
```

Or manually clone the repo and copy `skills/frontend-atlas` into `.claude/skills/`. The skill loads as `goated-ui:frontend-atlas` and activates on its own for UI work.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-atlas | 293 | 474 verified recipes for Awwwards-grade front ends: motion and easing tokens, GSAP ScrollTrigger and Lenis, CSS scroll animations, modern CSS, text effects, WebGL shaders and accessibility. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most design skills tell an agent what looks good; this one is the copy-pasteable layer that ships, with judgment built in: a five-line Design Read before any code, a lightest-tool-first stack rule (CSS, then Motion, then GSAP and Lenis, then WebGL), a page choreography budget and a list of motion slop to refuse.

The measured facts replace folklore: a default GSAP pin measured a layout shift of 0.75 at the pin per 100vh section in Chromium, while CSS sticky with a scrubbed timeline measured 0, so the skill knows which to reach for and says why. It also ships its own QA in `motion-audit.mjs`, which scrolls a page with real wheel input and reports layout shift, frame pacing and reveals that never fired.

## Usage

| You say | What happens |
|---|---|
| "Make this landing page feel premium" | Picks a motion personality and lightest-tool stack, then finds the right recipe. |
| "Add a stacked project section with no layout shift" | Uses CSS sticky with a scrubbed timeline instead of GSAP pin. |
| "Smooth scroll with a pinned hero" | Wires Lenis on the GSAP ticker with a pinned hero zoom. |
| "Reveal the headline line by line" | Applies a SplitText line-mask reveal that stays readable to screen readers. |
| "Add page transitions in Next.js" | Applies View Transitions or a GSAP curtain per the page-transitions reference. |
| "Audit the motion on localhost:3000" | Runs motion-audit.mjs with real wheel input and reports layout shift and frame pacing. |

## Verification

Confirm the single skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/flash-hero/goated-ui-skill/main/skills/frontend-atlas/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-atlas | Pass | Pass | Pass |

The single sampled skill passes all three scanners. The skill is a Markdown router plus reference files and Node audit scripts; review the scripts before running them in production.

## Limitations

- Snapshot data, verified 2026-12-23: 293 combined installs across 1 indexed listing; 27 GitHub stars; MIT; last pushed 2026-09-30. Counts drift over time.
- The audit scripts need Node 18+, playwright-core in the audited project, and an installed Chrome or Edge (or `AUDIT_BROWSER` set to a Chromium binary).
- Recipes are pinned to specific library versions (gsap 3.15, motion 13.4, lenis 1.3, three r186, next 16.3, react 19.3) verified on 2026-09-27; newer releases may drift.
- The skill is opinionated on purpose, refusing fade-up-on-everything and purple-to-blue aurora defaults, which may not suit every project.
- The GitHub repository name is `flash-hero/GOATED-UI-SKILL` (uppercase), while the skills.sh listing uses lowercase `goated-ui-skill`.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [pstack Skills - Portable Coding-Agent Workflows Setup](/hermes/skills/catalog/painhardcore-pstack-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run a Design Read (five lines: direction, motion personality, signature moment, supporting layer, stack) before any code.
- Follow the stack rule: CSS first, then Motion, then GSAP and Lenis, then WebGL only if the concept needs it.
- Verify with `motion-audit.mjs` in a real browser; not watched means not done.
- Let the agent open only the reference section it needs, since the router and index keep context light.
- Pair it with companion packs (GSAP official skills, Vercel agent skills, Impeccable) for deeper API coverage and taste.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
