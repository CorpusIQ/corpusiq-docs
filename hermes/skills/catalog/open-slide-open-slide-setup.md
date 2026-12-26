---
title: "Open Slide - Agent Slide Framework Setup"
description: "open-slide/open-slide: 0.8K combined installs across 16 listings; a slide framework built for agents, with skills for authoring, themes and design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-slide-open-slide-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "slides", "presentations", "react", "frontend design"]
---

# Open Slide - Setup Guide

**Source:** [open-slide/open-slide](https://www.skills.sh/open-slide/open-slide) via skills.sh - 0.8K combined installs across 16 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 10,427 stars, MIT license, `main` branch, last pushed 2026-12-23, core authoring skills in `packages/core/skills/` with adopted design skills under `.agents/skills/` and `.claude/skills/`, 865 files.
**Category:** Slide and presentation framework for coding agents (authoring, themes, comment application, design review)
**Quality Tier:** 🟡 Yellow. 16 of 16 sampled skills, 3 scanners each: 43 Pass, 5 Warn, 0 Fail.

open-slide is a slide framework built for agents: describe a deck and your coding agent writes it as React on a fixed 1920 x 1080 canvas, while open-slide handles scaling, navigation, hot reload, editing and present mode. It has 10,427 GitHub stars and is MIT licensed.

skills.sh indexes 16 listings in two groups: the core authoring skills that ship in the repo (create-slide, slide-authoring, apply-comments, create-theme, current-slide), and a set of adopted design and review skills (frontend-design, shadcn, apple-design, review-animations, the Vercel React rules and others) that bundle under `.agents/skills/` and `.claude/skills/`.

## Installation

The README carries no `npx skills add` line; it installs the framework itself:

```bash
npx @open-slide/cli init my-deck
cd my-deck
npm run dev
```

The skills.sh listing command is `npx skills add open-slide/open-slide`. The bundled authoring skills (create-slide, apply-comments, create-theme) work with any coding agent, including Claude Code, Codex and Cursor, and the agent panel connects the Claude Code or Codex CLI you already use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-slide | 130 | Draft new slides or a whole deck in this repo; you only write files under slides/<id>. |
| slide-authoring | 122 | Technical reference for writing open-slide pages: canvas, type scale, palette, steps and morphs. |
| apply-comments | 112 | Apply pending @slide-comment markers the inspector writes into slide source, then remove them. |
| create-theme | 110 | Create a theme bundle: a palette and typography markdown plus a runnable demo slide. |
| current-slide | 107 | Resolve which slide, page or element the user is viewing in the dev server. |
| frontend-design | 50 | Create distinctive, production-grade frontend interfaces with high design quality. |
| web-design-guidelines | 44 | Review UI code for Web Interface Guidelines compliance and accessibility. |
| vercel-react-best-practices | 44 | React and Next.js performance patterns from Vercel Engineering. |
| vercel-composition-patterns | 44 | React composition patterns that scale: compound components, render props and React 19 changes. |
| ui-screenshots | 29 | Shoot framed webp screenshots of the open-slide dev UI for docs and changelog. |
| create-video | 2 | Indexed listing with no counterpart in the current repo tree. |
| create-image | 2 | Indexed listing with no counterpart in the current repo tree. |
| shadcn | 1 | Manage shadcn/ui components and projects: adding, styling and composing UI. |
| review-animations | 1 | Review animation and motion code against a high craft bar. |
| emil-design-eng | 1 | Emil Kowalski's philosophy on UI polish, component design and animation decisions. |
| apple-design | 1 | Apple's approach to interface design and fluid, physical motion, translated for the web. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Slides are a classic agent failure mode: the agent writes correct content in a broken layout, or produces a deck nobody can navigate. open-slide fixes the framework half so the agent only authors content on a fixed 1920 x 1080 canvas, with scaling, navigation, hot reload and present mode handled for it.

The core skills encode the workflow: create-slide drafts, slide-authoring holds the file contract, apply-comments applies the reviewer's markers, and current-slide resolves "this page" references. The bundled design skills raise the visual bar so decks do not look AI-generated.

The interesting pattern for a Hermes agent is deictic context: current-slide reads a live cursor file on every turn, so "make this bigger" lands on the right element instead of the wrong page.

## Usage

| You say | What happens |
|---|---|
| "Make a deck about our Q3 results" | Loads create-slide and drafts pages under slides/<id> on the canvas. |
| "Apply my comments" | Loads apply-comments, performs the marked edits and deletes the @slide-comment markers. |
| "Edit this page" | Loads current-slide to resolve the page, then slide-authoring guides the edit. |
| "Create a brand theme for my deck" | Loads create-theme and writes a theme markdown plus a demo slide. |
| "Review my UI for accessibility" | Loads web-design-guidelines and checks against best practices. |
| "Review the animation on this component" | Loads review-animations and flags motion against a high craft bar. |
| "Add a shadcn component" | Loads shadcn and manages the component and project wiring. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/open-slide/open-slide/main/packages/core/skills/apply-comments/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/open-slide/open-slide/main/.agents/skills/review-animations/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-slide | Pass | Pass | Pass |
| slide-authoring | Pass | Pass | Warn |
| apply-comments | Pass | Pass | Pass |
| create-theme | Pass | Pass | Warn |
| current-slide | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |
| vercel-composition-patterns | Pass | Pass | Pass |
| ui-screenshots | Pass | Pass | Warn |
| create-video | Warn | Pass | Pass |
| create-image | Pass | Pass | Pass |
| shadcn | Pass | Pass | Warn |
| review-animations | Pass | Pass | Pass |
| emil-design-eng | Pass | Pass | Pass |
| apple-design | Pass | Pass | Pass |

The sample covers all 16 indexed listings, with 43 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells land in slide-authoring, create-theme, ui-screenshots and shadcn (all Snyk) and create-video (Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-26: 800 combined installs across 16 indexed listings; 10,427 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The install index outruns the tree: create-video and create-image carry install counts but have no matching skill directories in the current repo.
- The authoring skills target the open-slide repo itself (files under slides/<id>); the adopted design skills are general-purpose.
- The agent panel feature is built for the Claude Code and Codex CLIs; other agents use the bundled skills directly.

## Related

- [Agent Slides - PowerPoint Deck Skill Suite Setup](/hermes/skills/catalog/mpuig-agent-slides-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)
- [Guizang PPT Skill - Editorial HTML Slide Decks](/hermes/skills/catalog/guizang-ppt-skill-setup)
- [Visual Explainer - HTML Diagrams and Slide Decks Setup](/hermes/skills/catalog/nicobailon-visual-explainer-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the deck, not the skill name; the agent picks create-slide from the phrase.
- Read slide-authoring before any page edit; it is the file contract reference.
- Use current-slide when the user says "this page" so edits land on the right slide.
- Approve a theme before drafting so every page shares one design system.
- Export to HTML, PDF or PPTX when the deck is final.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
