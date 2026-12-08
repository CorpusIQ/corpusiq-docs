---
title: "Good CSS - Opinionated Modern CSS Skill Setup"
description: "vojtaholik/good-css: 2.3K combined installs across 1 listing; opinionated modern CSS techniques as an agent skill, each with a live specimen."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vojtaholik-good-css-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "css", "styling"]
---

# Good CSS - Setup Guide

**Source:** [vojtaholik/good-css](https://www.skills.sh/vojtaholik/good-css) via skills.sh - 2.3K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [vojtaholik/good-css](https://github.com/vojtaholik/good-css), 416 stars, MIT license, branch main, last pushed 2026-11-05, not archived. The skill is a single file at skills/good-css/SKILL.md with eight generated reference files under skills/good-css/references/; the 139-file tree also ships a harness of live specimens under harness/demos/, PRACTICES.md as the human source of truth, and a deploy/ site builder.

**Category:** Opinionated modern CSS techniques, packaged as an agent skill.

**Quality Tier:** 🟢 Green. 3 Pass, 0 Warn, 0 Fail across 1 sampled skill.

vojtaholik/good-css packages a list of opinionated modern CSS techniques as a single agent skill. With it installed, a coding agent reaches for one declaration that adapts on its own before a set of breakpoints, and for a CSS feature before a script. Every technique is a set of properties and values, so it works in plain CSS, Tailwind, StyleX, CSS-in-JS and inline styles. The same list ships in three forms: PRACTICES.md for people (with when-to-use, the CSS, why it works, and credits), the skill for agents (cut down to what they need while writing CSS), and good-css.com, which runs every entry as a live specimen.

The skill fires on any write, edit or review of styles, even when the user never mentions CSS. Reference files are generated from PRACTICES.md by bun scripts/build-skill.js and drop the "Why it works" explanations and credits; SKILL.md itself is written by hand.

## Installation

```bash
npx skills@latest add vojtaholik/good-css
```

Add `-g` to install for every project on the machine. For Claude Code, install as a plugin that follows the repo:

```text
claude plugin marketplace add vojtaholik/good-css
claude plugin install good-css@good-css
```

If you are an agent and the user asked you to install it, skip the confirmation prompts you cannot answer:

```bash
npx skills@latest add vojtaholik/good-css --agent <claude-code|codex|cursor> --yes
```

By hand, copy the skills/good-css folder into the directory your agent reads skills from (`.claude/skills/` for Claude Code, `.agents/skills/` for Codex and Cursor).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| good-css | 2,336 | Modern CSS techniques that replace breakpoint ladders, wrapper elements and scripts; use when writing, editing or reviewing styles in any form. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

good-css encodes a specific philosophy into one skill: prefer CSS features over scripts and self-adapting declarations over breakpoint ladders. The value for builders is the coverage, not a library import: the skill reaches for clamp-based fluid sizing, intrinsic grids, container queries, logical properties, OKLCH color, and `:has()` for parent and page state, so an agent writes resilient CSS instead of hand-rolled media queries. Because it is plain properties and values, the guidance ports to Tailwind, StyleX and CSS-in-JS without translation. The harness matters too: each technique ships a live specimen under harness/demos/, and good-css.com runs them all, so you can read the behavior before you trust the CSS. The contributor model is strict by design, with PRs limited to fixes and new entries starting as issues, which keeps the opinion coherent.

## Usage

| You say | What happens |
|---|---|
| Make this layout responsive | good-css applies one adaptive declaration (fluid sizes with clamp, intrinsic grid, container queries) before a breakpoint ladder. |
| Add a focus ring | good-css uses one :focus-visible rule instead of ad-hoc outlines. |
| Fix the hover styles | good-css scopes hover to devices that have hover via the hover media feature. |
| Animate this section in | good-css handles enter and exit transitions from display:none and cross-document view transitions without a script. |
| Restyle this card | good-css uses logical properties, one fluid scale, and one set of light and dark color tokens. |
| Review my CSS | good-css flags patterns that could be a single CSS feature instead of a script or a wrapper element. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/vojtaholik/good-css/main/skills/good-css/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/vojtaholik/good-css/main/README.md | head -40
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/vojtaholik/good-css
```

The skill file, the README, and the skills.sh source page all resolve (the two raw paths and the source page return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| good-css | Pass | Pass | Pass |

All 3 of 3 verdict cells pass for the single sampled skill; 1 of 1 listings was sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 2,336 combined installs across 1 indexed listing; 416 GitHub stars; MIT license; last pushed 2026-11-05. Counts drift over time.
- This is a single skill, not a suite: the one SKILL.md plus eight generated reference files are the whole deliverable.
- The reference files are generated from PRACTICES.md and drop the "Why it works" explanations and credits; the human list is the source of truth.
- Pull requests are limited to fixes; new entries and changes of opinion start as issues, so extending the list is a slower, gated process.
- Only 1 of 1 listings was sampled for security; the verdict is clean, but the sample is the entire (single) surface.

## Related

- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [Gluestack Agent Skills - UI Component Styling Setup](/hermes/skills/catalog/gluestack-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `npx skills@latest add vojtaholik/good-css`; add `-g` for every project on the machine.
- As an agent that cannot answer prompts, use `--agent <claude-code|codex|cursor> --yes` to skip the installer's confirmation.
- When you cannot install, read skills/good-css/SKILL.md straight from the repo and follow it for the task, then tell the user how to install it.
- Browse the live specimens at good-css.com (mirrored by harness/demos/*.html in the repo) to see each technique before trusting the CSS.
- Propose new entries as issues, not PRs; the maintainer accepts PRs for fixes only.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
