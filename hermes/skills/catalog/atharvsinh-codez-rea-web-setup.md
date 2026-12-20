---
title: "REA-Web Skills - Reverse Engineer Any Website Setup"
description: "atharvsinh-codez/rea-web: 2.7K combined installs across 14 listings; reverse engineer any website into real code with its animations and interactions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/atharvsinh-codez-rea-web-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "web design", "reverse engineering", "frontend"]
---

# REA-Web Skills - Setup Guide

**Source:** [atharvsinh-codez/rea-web](https://www.skills.sh/atharvsinh-codez/rea-web) via skills.sh - 2.7K combined installs across 14 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 320 stars, MIT license, `main` branch, last pushed 2026-12-19, 14 skills at `skills/<name>/SKILL.md` with per-skill references and scripts (154 files).
**Category:** Web design / reverse engineering
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 28 Pass, 10 Warn, 4 Fail.

REA-Web (Reverse Engineer Any Website) is a suite by Atharv Jadav that turns a live public URL into a 1:1 coded copy. You paste a link, the agent captures the page through Context.dev, probes its motion and interactive widgets, rebuilds it as responsive Next.js (or another stack), compares its build side by side with the original, and fixes every visible difference. The result ships with working showcases, animations, and micro-interactions.

Five skills are the clone workflow: reverse-engineer-website (the entry point), design-to-code (the builder), plus micro-interactions, web-animations, and interactive-showcases. The other nine are unmodified design.how skills shipped under their MIT license, covering ui-review, token-mapping, make-font, make-logo, make-motion, and the design-system skills.

## Installation

Install all the skills and keep them side by side (they refer to each other by relative path):

```bash
npx skills add https://github.com/Atharvsinh-codez/REA-Web
```

Manual install clones the repo and copies the skill folders into your agent's skills directory, then installs the script dependencies once:

```bash
git clone https://github.com/Atharvsinh-codez/REA-Web.git
mkdir -p ~/.factory/skills
cp -r REA-Web/skills/* ~/.factory/skills/
npm install --prefix ~/.factory/skills/reverse-engineer-website/scripts
```

Requirements: Node.js 20 or newer, a Chromium-family browser (Google Chrome, Microsoft Edge, or Chromium; otherwise `npx playwright-core install chromium`), and a Context.dev API key for screenshots. The probe runs without a key.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-animations | 205 | Add or match page-level animation: load entrances, scroll reveals, staggered lists, sticky headers, marquees, counters, and parallax. |
| ui-review | 203 | Critique a screen, flow, prototype, or running build, accessibility included, and rank what is broken. |
| token-mapping | 202 | Report how hardcoded style values map onto existing design tokens (read-only). |
| design-to-code | 200 | Turn screenshots, Figma frames, mockups, and live sites into responsive, accessible frontend code. |
| build-design-system | 199 | Build a design system from the UI an app already ships: extract tokens, add states, replace hardcoded colors. |
| micro-interactions | 198 | Add or match small feedback animations on hover, press, focus, toggle, copy, and input. |
| reverse-engineer-website | 196 | Rebuild a live public website as a 1:1 coded copy from its URL, animations and working sections included. |
| interactive-showcases | 196 | Make interactive site parts work: tabs, accordions, carousels, pricing toggles, sliders, and demos. |
| design-system-boss | 193 | Route vague whole-app design system asks to the other skills. |
| component-docs | 192 | Write one component's documentation entry from its code, stories, and real call sites. |
| make-motion | 192 | Make a motion graphics video (launch video, feature demo, teaser, or explainer) in Remotion. |
| make-font | 191 | Make your own font fitted to the closest open-licence face, delivered as OFL web files. |
| migrate-design-system | 190 | Move an app onto a design system that already exists. |
| make-logo | 190 | Make a logo, mark, or wordmark, learned from logos you like, delivered as a logo book. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

Reverse engineering a site is a classic agent job that usually ends in a screenshot pasted behind a page. REA-Web enforces the harder path: a real full-page capture, a probe that records what animates and what a visitor can operate, a coded rebuild, and a tile-by-tile comparison that fixes differences instead of accepting them.

The workflow is explicitly verifiable. The agent screenshots its own build, puts it side by side with the original, measures the mismatch, and loops at least twice per viewport. Each Critical and High claim is tied to a captured difference, so the agent cannot declare "done" on vibes.

The design.how skills that ride along turn the clone into a design-system pass: token-mapping reports hardcoded values, build-design-system extracts tokens, and ui-review ranks what is broken before handover. A Hermes agent can run the same pipeline to move a reference design into a real codebase.

## Usage

| You say | What happens |
|---|---|
| "Reverse engineer https://example.com" | Asks for the stack (Next.js default) and a Context.dev key, then captures, rebuilds, and compares. |
| "Clone this website" | Triggers the reverse-engineer-website workflow. |
| "Add micro animations to the buttons and cards on this page" | Runs micro-interactions on an existing project, matching the reference or using restrained defaults. |
| "Add scroll animations to the landing page" | Runs web-animations for load entrances, scroll reveals, and staggers. |
| "Make the feature tabs and the testimonial slider work" | Runs interactive-showcases to rebuild widgets as real, keyboard-accessible DOM. |
| "Static copy only" | Skips animations and working widgets and produces the visual rebuild alone. |
| "Review my build before I ship" | Runs ui-review and ranks what is broken, accessibility included. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Atharvsinh-codez/REA-Web/main/skills/reverse-engineer-website/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/Atharvsinh-codez/REA-Web/main/skills/design-to-code/SKILL.md | head -10
```

After installing, confirm the Context.dev key is set (read the variable name only, never echo the value) and that `npx playwright-core install chromium` has run if no Chromium-family browser is present. Each script under `skills/reverse-engineer-website/scripts/` prints `--help`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-animations | Pass | Pass | Warn |
| ui-review | Pass | Pass | Warn |
| token-mapping | Pass | Pass | Pass |
| design-to-code | Pass | Pass | Warn |
| build-design-system | Pass | Pass | Warn |
| micro-interactions | Pass | Pass | Warn |
| reverse-engineer-website | Pass | Pass | Fail |
| interactive-showcases | Pass | Pass | Warn |
| design-system-boss | Pass | Pass | Fail |
| component-docs | Pass | Pass | Pass |
| make-motion | Pass | Pass | Warn |
| make-font | Fail | Pass | Warn |
| migrate-design-system | Pass | Pass | Fail |
| make-logo | Pass | Warn | Warn |

The sample covers all 14 indexed listings. Every skill passes Socket except make-logo (Warn), and every skill passes the Gen Agent Trust Hub except make-font (Fail). Four fails in total: make-font on the Gen Agent Trust Hub, plus Snyk fails on reverse-engineer-website, design-system-boss, and migrate-design-system.

## Limitations

- Snapshot data, verified 2026-12-20: 2,747 combined installs across 14 indexed listings; 320 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- One URL is one page; public pages only, and login, paywall, and bot-challenge pages are out of scope.
- Screenshots need a Context.dev API key; the probe does not, but motion and widget states are inferred when a site blocks the headless browser.
- Commercial fonts are not copied from the original; the agent substitutes a licensed or open equivalent and reports it.
- Back ends, real forms, accounts, and payments are not recreated.
- The nine design.how skills are unmodified copies shipped in the repo, so installing REA-Web installs them too.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Macfair - Mac Setup and Claude Skills Suite](/hermes/skills/catalog/cerico-macfair-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review the side-by-side comparison images before accepting a clone; the agent fixes differences, but you decide when it is done.
- Say "static copy only" when you want the visual rebuild without animations and working widgets.
- Export `CONTEXT_DEV_API_KEY` yourself instead of pasting the key into chat.
- Run `capture.mjs`, `probe.mjs`, and `compare.mjs` by hand (each prints `--help`) to debug a run.
- Only clone sites whose brand, copy, and images you have the right to reuse.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
