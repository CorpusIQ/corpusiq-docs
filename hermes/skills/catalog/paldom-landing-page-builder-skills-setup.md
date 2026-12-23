---
title: "Landing Page Builder Skills - Non-Generic Pages Setup"
description: "paldom/landing-page-builder-skills: 0.5K combined installs across 12 listings; skills for landing pages that do not look generated, copy and A/B tests."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/paldom-landing-page-builder-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "landing pages", "next.js", "ux"]
---

# Landing Page Builder Skills - Setup Guide

**Source:** [paldom/landing-page-builder-skills](https://www.skills.sh/paldom/landing-page-builder-skills) via skills.sh - 0.5K combined installs across 12 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-23, one skill per directory under `skills/` with per-skill `references/` and evals, plus `.claude/skills/` for the repo-maintenance skills, 83 files.
**Category:** landing-page production (art direction, copy, Next.js, motion, accessibility, SEO, experimentation)
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 33 Pass, 3 Warn, 0 Fail.

paldom/landing-page-builder-skills is a suite of ten skills that take a coding agent from "make me a landing page" to one with its own look, copy from real customers, and code that is fast, accessible and safe to deploy. Copy, structure, design and testing work with any stack; the build skill is for Next.js with React, Tailwind CSS and shadcn/ui.

The suite is opinionated about the failures a default model makes: the centered purple-gradient hero, invented stats, a scroll library for a simple fade, and design rules that fade as the session grows. The skills replace those defaults with a named art direction, voice-of-customer copy, the lightest motion tool, and a zero-dependency lint wired as Claude Code hooks.

## Installation

```bash
npx skills add Paldom/landing-page-builder-skills
```

Target specific agents with `npx skills add Paldom/landing-page-builder-skills -a claude-code -a codex`. With GitHub CLI 2.90 or newer, `gh skill install Paldom/landing-page-builder-skills` works. For Claude Code, use the plugin route: `/plugin marketplace add Paldom/landing-page-builder-skills` then `/plugin install landing-page-builder-skills@landing-page-builder-skills`. The installer needs Node.js 22.20 or newer and an agent that reads Agent Skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| landing-page-structure | 70 | Design the section skeleton of a landing page as one sequenced argument. |
| landing-page-copywriting | 62 | Write conversion copy from real customer words, not invented numbers. |
| landing-page-accessibility | 50 | Make a page WCAG 2.2 AA accessible (semantic HTML, contrast, focus, labels). |
| scroll-motion | 50 | Add scroll-triggered motion with the lightest tool, honoring reduced motion. |
| landing-page-art-direction | 49 | Commit to a named art direction before code, rejecting the AI-default look. |
| web-vitals-and-seo | 49 | Engineer the page to rank and load fast (LCP, INP, CLS, structured data). |
| visual-design-system | 48 | Encode palette, typography and spacing as tokens in a DESIGN.md. |
| landing-page-experimentation | 44 | Set up flicker-free A/B testing with honest sample sizes. |
| nextjs-landing-page | 44 | Build the page in Next.js App Router with React, shadcn/ui and Tailwind. |
| ux-guardrails | 39 | Enforce UX quality with a zero-dependency lint wired as hooks. |
| publish-repo | 2 | Publish this skills repository to skills.sh with pre-flight checks. |
| add-skill | 2 | Author or improve a skill through the eval-first workflow. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

This suite targets the exact places a general model produces same-looking, half-true landing pages: no named art direction, a hero headline with no grounding, a heavy animation library for a fade, and accessibility and Core Web Vitals treated as afterthoughts. Loading the relevant skill gives a Hermes agent a concrete standard instead of a vague request.

The design-system and art-direction skills are the anti-slop core: they force a committed visual direction and encode it as DESIGN.md tokens, so generated output stops defaulting to the same purple-gradient look every time. The ux-guardrails lint then enforces that standard mechanically, which is stronger than a prompt rule that fades as context grows.

The experimentation and web-vitals skills are honest where defaults overpromise: no flicker, a sample size worked out first, and an explicit "do not test this" for traffic too small to measure, plus sources for each WCAG and Core Web Vitals claim.

## Usage

| You say | What happens |
|---|---|
| "Make me a landing page that does not look generated" | Commits an art direction, then plans structure, copy and tokens before code. |
| "Write the hero from the reviews in reviews.txt" | Loads landing-page-copywriting and mines voice-of-customer language. |
| "Build this page in Next.js with shadcn" | Loads nextjs-landing-page and scaffolds the App Router page. |
| "Add scroll effects without a slow page" | Loads scroll-motion and picks CSS first, then GSAP or Motion. |
| "Check this page for accessibility" | Loads landing-page-accessibility and applies WCAG 2.2 AA fixes. |
| "Install the design lint here" | Loads ux-guardrails and wires the hook that blocks bad edits. |
| "Can we A/B test this with 2,000 visits a week?" | Loads landing-page-experimentation and sizes the test honestly. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/paldom/landing-page-builder-skills/main/skills/landing-page-structure/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/paldom/landing-page-builder-skills/main/skills/nextjs-landing-page/SKILL.md | head -12
```

After installing, run `/ux-guardrails install it here` on a stock shadcn project to confirm the lint surfaces findings, and read `skills/index.json` if present for the shipped skill list.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| landing-page-structure | Pass | Pass | Pass |
| landing-page-copywriting | Pass | Pass | Pass |
| landing-page-accessibility | Pass | Pass | Pass |
| scroll-motion | Pass | Pass | Pass |
| landing-page-art-direction | Pass | Pass | Pass |
| web-vitals-and-seo | Pass | Pass | Pass |
| visual-design-system | Pass | Pass | Pass |
| landing-page-experimentation | Pass | Pass | Pass |
| nextjs-landing-page | Warn | Pass | Pass |
| ux-guardrails | Pass | Pass | Pass |
| publish-repo | Warn | Pass | Pass |
| add-skill | Pass | Pass | Warn |

The sample covers all 12 indexed listings. Two listings carry a Gen Agent Trust Hub Warn (nextjs-landing-page and publish-repo) and one carries a Snyk Warn (add-skill); nothing fails. These are prompt-and-workflow skills, though ux-guardrails ships a small zero-dependency lint script, so re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 509 combined installs across 12 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-12-23. Counts drift over time.
- The build skill is Next.js only, and the lint reads .tsx, .jsx, .css and .html; the automatic hook is for Claude Code, though other agents can run the same check in CI.
- No promised conversion lift: good structure and copy help, but the skills do not claim a percentage, and accessibility needs a human for the keyboard and screen-reader pass.
- Facts were checked in December 2026; the skills tell the agent what to look up again before relying on version-specific advice.
- Two of the twelve listings (publish-repo, add-skill) are repo-maintenance skills rather than landing-page skills, which is why they sit at 2 installs each.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Frontend Design Skills - UI Composition and UX Review](/hermes/skills/catalog/hueyexe-frontend-agent-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Paste docs/setup-prompt.md into a fresh session and fill in one product line to run all ten skills in order with a check after each step.
- Try `/ux-guardrails install it here` first; on a stock shadcn project it surfaces a concrete contrast finding in seconds.
- Collect reviews, tickets or interviews before landing-page-copywriting; the skill refuses to invent quotes.
- Read the DESIGN.md sections so art-direction and token choices survive into the next session.
- Run `make check` locally to run every check CI runs before committing a skill change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
