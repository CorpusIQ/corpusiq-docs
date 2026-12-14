---
title: "Design Team Skills - Creative Roles Setup"
description: "Setup guide for pablostanley/designteam-app: 2.3K combined installs across 17 indexed listings; designer, copywriter and brand role skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pablostanley-designteam-app-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "design", "branding", "ux", "copywriting"]
---

# Design Team Skills - Creative Roles Setup

**Source:** [pablostanley/designteam-app](https://www.skills.sh/pablostanley/designteam-app) via skills.sh - 2.3K combined installs across 17 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 21 stars, no LICENSE file, `main` branch, last pushed 2026-04-19. Seventeen skills live under `skills/<name>/SKILL.md` (16 specialist roles plus the design-team orchestrator), alongside a Next.js team-builder app and a control-plane CLI.

**Category:** Design team roles (graphic, UX, brand, copy)

**Quality Tier:** 🟡 Yellow. 17 of 17 sampled skills, 3 scanners each: 48 Pass, 3 Warn, 0 Fail.

pablostanley/designteam-app turns a coding agent into a full design crew: 16 specialist roles plus the design-team orchestrator that research, strategize, write, design, build and review. The 17 indexed listings span print, graphic, editorial, motion, UX, brand, copy, content, SEO and accessibility, with print-designer (374) and social-media-designer (271) carrying the most installs.

Beyond the skills, the repo ships a personality system with emotions and mood, per-agent and team-scoped memory, a shared user profile, relationship tracking and cloud sync, plus a control-plane CLI for autonomous work. Skills install through skills.sh for any compatible tool, so a Hermes agent gains the whole crew in one command.

## Installation

Install the full skill set for any skills.sh-compatible tool (Claude Code, Cursor, Codex, Windsurf):

```bash
npx skills add pablostanley/designteam-app
```

Or install a specific team by ID:

```bash
npx designteam install <team-id>
```

The full install brings all 16 role skills plus the design-team orchestrator. The `designteam` CLI can also recruit individual roles, manage memory and profile state, and run an autonomous control plane.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| print-designer | 374 | Print and physical media: business cards, flyers, invitations, packaging and posters. |
| social-media-designer | 271 | Platform-specific social content: carousels, stories, thumbnails and feed aesthetics. |
| graphic-designer | 166 | Color systems, typography, composition, imagery direction and visual identity. |
| editorial-designer | 127 | Grid systems, spacing, reading rhythm, responsive layouts and editorial structure. |
| creative-director | 127 | Orchestrating multi-phase projects: briefs, quality gates and sequencing specialist work. |
| ux-writer | 125 | Interface microcopy: button labels, error messages, empty states, tooltips and onboarding. |
| ux-designer | 112 | User flows, information architecture, interaction patterns, wireframes and usability. |
| brand-strategist | 110 | Brand identity: visual systems, color palettes, typography, voice/tone and guidelines. |
| design-team | 108 | The full team orchestrator: 17 specialists that research, strategize, write, design, build and review. |
| motion-designer | 107 | Animation, transitions, micro-interactions, loading states and scroll-driven motion. |
| design-engineer | 105 | Translating designs into production components, layouts, design tokens and CSS/React code. |
| copywriter | 103 | Headlines, body copy, CTAs, value propositions, messaging and voice development. |
| accessibility-specialist | 102 | Accessibility audits, WCAG 2.1 AA compliance, contrast checks, keyboard and screen-reader testing. |
| content-strategist | 100 | Content architecture, editorial calendars, taxonomy and content audits. |
| researcher | 100 | Competitive analysis, audience profiling and positioning gaps before design begins. |
| seo-specialist | 99 | On-page SEO, meta tags, structured data, keyword strategy and technical SEO. |

The remaining 1 indexed listing ranges from 95 to 95 installs.

## Why This Matters for Hermes Agents

Design work is iterative and opinionated, and a coding agent left to its own judgment drifts on voice, accessibility and craft. These skills give a Hermes agent a fixed roster of specialists, each with a narrow mandate, so design, copy, UX and brand decisions come from the same playbook every time. The design-team orchestrator sequences the specialists through research, strategy, writing, design, build and review, which matters when one agent is doing all of those jobs in a single session. Because roles carry personalities, memory and a shared user profile, the agent can keep brand and taste consistent across tasks instead of re-deriving them. The accessibility-specialist and seo-specialist skills encode compliance and discoverability checks that a generalist agent tends to skip. For a business operator, one install turns a coding agent into a repeatable design review layer.

## Usage

| You say | What happens |
|---|---|
| "Build a team for my landing page" | The AI team builder assembles roles with personalities, traits and avatars from one description. |
| "Design a business card and flyer for my brand" | print-designer handles physical media layout, print specs and packaging. |
| "Write the copy for this launch" | copywriter produces headlines, body copy and CTAs; ux-writer covers interface microcopy. |
| "Audit this page for accessibility" | accessibility-specialist runs WCAG 2.1 AA, contrast and keyboard navigation checks. |
| "Create a social media carousel" | social-media-designer produces platform-specific posts, stories and thumbnails. |
| "Plan our brand identity" | brand-strategist builds visual systems, palettes, typography and guidelines. |
| "Organize this content-heavy site" | content-strategist plans content architecture, editorial calendars and taxonomy. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/pablostanley/designteam-app/main/skills/accessibility-specialist/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| print-designer | Pass | Pass | Pass |
| social-media-designer | Pass | Pass | Pass |
| graphic-designer | Pass | Pass | Pass |
| editorial-designer | Pass | Pass | Pass |
| creative-director | Pass | Pass | Pass |
| ux-writer | Pass | Pass | Pass |
| ux-designer | Pass | Pass | Pass |
| brand-strategist | Pass | Pass | Pass |
| design-team | Warn | Pass | Warn |
| motion-designer | Pass | Pass | Pass |
| design-engineer | Pass | Pass | Pass |
| copywriter | Pass | Pass | Pass |
| accessibility-specialist | Pass | Pass | Pass |
| content-strategist | Pass | Pass | Pass |
| researcher | Pass | Pass | Warn |
| seo-specialist | Pass | Pass | Pass |
| marketing-strategist | Pass | Pass | Pass |

The sample covers 17 of the 17 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 2,331 combined installs across 17 indexed listings; 21 GitHub stars; no LICENSE file; last pushed 2026-04-19. Counts drift over time.
- The repo has no LICENSE file, so reuse terms are unspecified; review before commercial adoption.
- Installs are concentrated in print-designer (374) and social-media-designer (271); the remaining skills sit at or below 166 installs.
- The repo has been quiet since the April 2026 push, so the skills may lag newer design and accessibility guidance.
- Cloud sync of team state depends on Supabase and the designteam.app service; the role skills themselves work standalone.

## Related

- [Bergside Design Skills - Design Systems Setup](/hermes/skills/catalog/bergside-awesome-design-skills-setup)
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)
- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full set once, then recruit only the roles a project needs so the agent's context stays focused.
- Fill the shared user profile first (business, industry, audience, voice); every agent reads it before responding.
- Run accessibility-specialist on every design before ship; its checks are the easiest craft win to standardize.
- Use `designteam report` after work to trigger XP, mood and memory, keeping the team's state current.
- Keep the control plane's approval gates on for autonomous plans so no task ships without review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
