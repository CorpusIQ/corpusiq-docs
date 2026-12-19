---
title: "Responsive Craft Skill - Responsive Design Setup"
description: "kylezantos/responsive-craft: 0.9K combined installs; responsive design skill with live multi-breakpoint preview and design forks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kylezantos-responsive-craft-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "responsive design", "css", "frontend"]
---

# Responsive Craft Skill - Setup Guide

**Source:** [kylezantos/responsive-craft](https://www.skills.sh/kylezantos/responsive-craft) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 86 stars, no LICENSE file, `main` branch, last pushed 2026-04-04, a root `SKILL.md` plus `workflows/*.md`, `references/*.md` and `scripts/*` (16 files).
**Category:** Responsive web design
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

Responsive Craft is a Claude Code skill for implementing responsive design, from standard mobile-first layouts to complex patterns like sticky element coordination, independent scroll regions, responsive data tables and dashboard layouts. It compensates for the absence of a visual canvas in code-first environments by front-loading decisions before CSS is written.

The skill runs in three modes: transform an existing codebase (`audit`), build from scratch (`build`), and open a live multi-breakpoint preview (`preview`). Its differentiator is design forks: when a responsive translation has several valid approaches (a sidebar that could become a drawer, tabs or an accordion), the skill presents the options with tradeoffs instead of silently picking one. A live preview tool renders interactive iframes at 375px, 768px, 1024px and 1440px against the dev server.

## Installation

The README installs all agents with one command:

```bash
npx skills add kylezantos/responsive-craft
```

Target specific agents with the `-a` flag:

```bash
npx skills add kylezantos/responsive-craft -a claude-code
```

Or clone into an agent's skills path:

```bash
git clone https://github.com/kylezantos/responsive-craft.git ~/.claude/skills/responsive-craft
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| responsive-craft | 908 | Build, retrofit and preview responsive layouts with an escalation model, design forks and a live multi-breakpoint preview. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Responsive work breaks most often in the in-between sizes, and a code-first agent cannot see those sizes as it types. Responsive Craft replaces that reactive loop (write, preview, resize, fix) with deliberate behavior description before CSS, which is the single highest-leverage change an agent can make to its responsive output.

The escalation model is a concrete, copyable rule: intrinsic CSS first (`auto-fit`, `flex-wrap`, `clamp()`), then container queries, then media queries last. That ordering alone eliminates a class of brittle, breakpoint-stuffed stylesheets.

The design-forks concept matters for trust: an agent that surfaces two or three valid options with tradeoffs, instead of silently defaulting, produces layouts the human can actually reason about. And the multi-breakpoint preview is a verification tool, not just a renderer: actual live iframes at four widths, with headless snapshots, give an agent a way to check its own work.

## Usage

| You say | What happens |
|---|---|
| "Make this responsive" | Auto-triggers the skill and audits or builds responsive behavior. |
| "/responsive-craft audit" | Audits the existing responsive implementation and fixes issues in priority order. |
| "/responsive-craft build" | Describes responsive behavior before CSS and builds mobile-first. |
| "/responsive-craft preview" | Opens a live multi-breakpoint preview at 375px, 768px, 1024px and 1440px. |
| "The sidebar breaks on tablet" | Surfaces the sidebar design fork (drawer, tabs or accordion) with tradeoffs. |

## Verification

Confirm the root skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kylezantos/responsive-craft/main/SKILL.md | head -20
```

After installing, launch the preview tool to confirm it serves and opens the breakpoints against your dev server:

```bash
node scripts/preview.js
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| responsive-craft | Pass | Warn | Warn |

The single sampled skill carries a Pass on the Gen Agent Trust Hub and Warn on both Socket and Snyk. The scripts run a static server and headless screenshots against your dev server, so review them before running the preview in an untrusted environment.

## Limitations

- Snapshot data, verified 2026-12-19: 908 combined installs across 1 indexed listing; 86 GitHub stars; no LICENSE file; last pushed 2026-04-04. Counts drift over time.
- The README claims MIT at the bottom, but the tree carries no LICENSE file; confirm the license before redistributing.
- Core functionality works on any AI coding agent, but tappable mode selection (AskUserQuestion) is Claude Code-specific; other agents get plain-text fallbacks.
- The live preview needs a running dev server; static HTML files are also supported but the interactive iframes point at whatever server you give it.
- A single indexed listing means no breadth of install data to judge long-term stability.

## Related

- [Apollo GraphQL Skills - GraphQL and Rust Setup](/hermes/skills/catalog/apollographql-skills-setup)
- [ast-grep Skill - Structural Code Search](/hermes/skills/catalog/ast-grep-agent-skill-setup)
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)
- [Axiom Skills - Observability and Event Queries Setup](/hermes/skills/catalog/axiom-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Describe responsive behavior before writing CSS; the skill treats the spec as the first deliverable.
- Follow the escalation model in order: intrinsic CSS, container queries, then media queries.
- Resize continuously from 280px to 2560px rather than jumping between fixed breakpoints.
- Watch the 13 AI failure patterns (100vh on mobile, desktop-first queries, missing min-width: 0) before they reach production.
- Run the live preview after every audit or build; it is offered automatically for a reason.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
