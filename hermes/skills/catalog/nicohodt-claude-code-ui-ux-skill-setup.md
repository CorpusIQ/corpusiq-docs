---
title: "Claude Code UI UX Skill - AI Design Intelligence Setup"
description: "nicohodt/claude-code-ui-ux-skill: 0.7K combined installs across 7 listings; UI/UX design intelligence: 84 styles, 192 palettes, 161 industry rules."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nicohodt-claude-code-ui-ux-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "ui ux", "design system", "tailwind", "shadcn"]
---

# Claude Code UI UX Skill - Setup Guide

**Source:** [nicohodt/claude-code-ui-ux-skill](https://www.skills.sh/nicohodt/claude-code-ui-ux-skill) via skills.sh - 0.7K combined installs across 7 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 24 stars, MIT license, `main` branch, last pushed 2026-09-01, skills under `.claude/skills/<name>/SKILL.md` (mirrored in `cli/assets/skills/` and `src/ui-ux-pro-max/`), plus a gallery, a CLI package and a `stack/` design-review workflow, 587 files.
**Category:** UI/UX design (styles, color palettes, typography pairings, design systems, banners, brand, slides)
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 16 Pass, 5 Warn, 0 Fail.

nicohodt/claude-code-ui-ux-skill is an open-source design-intelligence skill that gives an agent a searchable database of 84 UI styles, 192 color palettes, 74 font pairings, 99 UX guidelines and 161 industry reasoning rules across 22 tech stacks, plus a generator that turns a product brief into a concrete design system before any CSS is written.

The flagship ui-ux-pro-max skill matches a product type to style, colors, typography and anti-patterns, and runs a pre-delivery checklist for contrast, focus states and reduced motion. Companion skills cover banner design, brand identity, design systems, HTML presentations and shadcn/ui styling, all fully offline (local CSV plus the Python standard library).

## Installation

Install in Claude Code via the plugin marketplace:

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

Or install with the CLI, which works with every supported assistant:

```bash
npm install -g ui-ux-pro-max-cli
uipro init --ai claude
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add nicohodt/claude-code-ui-ux-skill`. Install for other assistants with `uipro init --ai cursor`, `--ai windsurf`, `--ai copilot` and others. The search scripts need Python 3.x (standard library only) and make no network calls.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-ux-pro-max | 134 | The flagship design-intelligence skill: searchable 84 styles, 192 palettes, 74 font pairings, 99 UX guidelines and 161 industry rules, plus a design-system generator. |
| design | 93 | Comprehensive design: brand identity, design tokens, UI styling, logo generation (55 styles), a corporate identity program, HTML presentations, banner and icon design. |
| design-system | 90 | Token architecture, component specs and slide generation: three-layer tokens (primitive, semantic, component), CSS variables, spacing and typography scales. |
| ui-styling | 90 | Beautiful, accessible interfaces with shadcn/ui components, Tailwind utility-first styling and canvas-based visual designs. |
| banner-design | 89 | Designs banners for social, ads, website heroes, creative assets and print, with multiple art-direction options and AI-generated visuals. |
| brand | 89 | Brand voice, visual identity, messaging frameworks, asset management and brand consistency. |
| slides | 88 | Strategic HTML presentations with Chart.js, design tokens, responsive layouts, copywriting formulas and contextual slide strategies. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

AI coding assistants are good at components and bad at deciding what those components should look like; left alone they converge on the same generic output. This skill replaces that average with an explicit, industry-matched choice plus anti-patterns, then checks contrast, focus states and reduced motion before delivery. For builders, the value is offline and deterministic: local CSV lookups, no API keys and no telemetry, so design decisions are reproducible across sessions.

The `--persist` flag writes a `design-system/MASTER.md` that a new session reads, so a project keeps its design system between agents and runs. The accessibility posture is verified in CI rather than claimed: every palette is checked against WCAG contrast on each push, and the test suite covers CSV integrity and search behaviour.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page for my SaaS" | Loads ui-ux-pro-max and generates a matched style, palette, typography and anti-pattern list before writing code. |
| "Design a banner for our product launch" | Loads banner-design and returns multiple art-direction options with AI-generated visuals. |
| "Create a design system with tokens" | Loads design-system and emits three-layer tokens with CSS variables and component specs. |
| "Make this page accessible" | Loads ui-styling and applies shadcn/ui components with accessible, responsive, themeable styling. |
| "Define our brand voice and visuals" | Loads brand and builds messaging and visual-identity frameworks with an approval checklist. |
| "Generate slides from my outline" | Loads slides and builds a strategic HTML presentation with Chart.js and copywriting formulas. |
| "Design a logo for my startup" | Loads design and generates logo options from 55 styles with Gemini-backed imagery. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nicohodt/claude-code-ui-ux-skill/main/.claude/skills/ui-ux-pro-max/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/nicohodt/claude-code-ui-ux-skill/main/.claude/skills/design/SKILL.md | head -8
```

After installing, the skill activates automatically on UI, UX, design, layout, color, typography and accessibility requests; no slash command is needed for most assistants.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-ux-pro-max | Pass | Pass | Pass |
| design | Pass | Pass | Warn |
| design-system | Pass | Pass | Warn |
| ui-styling | Pass | Pass | Pass |
| banner-design | Pass | Warn | Warn |
| brand | Pass | Pass | Pass |
| slides | Pass | Pass | Warn |

The sample covers all 7 of 7 indexed listings, with 16 Pass, 5 Warn and 0 Fail across the three scanners. The five Warn cells land in design, design-system and slides (Snyk) and banner-design (Socket and Snyk). No Fail verdicts in the sample.

## Limitations

- Snapshot data, verified 2026-12-27: 673 combined installs across 7 indexed listings; 24 GitHub stars; MIT; last pushed 2026-09-01. Counts drift over time.
- The last push is 2026-09-01, roughly four months before this snapshot, so the repository may be in a quiet phase.
- The design database and search engine need Python 3.x (standard library only); the CLI is installed via npm.
- The README's documented style tables cover 67 named styles while `styles.csv` ships 84; the full list is in the CSV data files.
- The skill ships in several mirrored locations (.claude/skills, cli/assets/skills and src/ui-ux-pro-max), which can confuse manual installs.

## Related

- [Awwwards Web Design Skill - Setup Guide](/hermes/skills/catalog/owenisas-awwwards-web-design-setup)
- [Awwwards Skill - Scoring-Driven Web Build Method Setup](/hermes/skills/catalog/sandrohub013-awwwards-skill-setup)
- [Frontend Design Audit - Usability Audit Skill Setup](/hermes/skills/catalog/mistyhx-frontend-design-audit-setup)
- [Sketch Agents - Design and Code Skills Setup](/hermes/skills/catalog/sketch-hq-agents-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Mention your tech stack in the prompt, or it defaults to HTML plus Tailwind.
- Use `--design-system --persist` to write `design-system/MASTER.md` so the next session keeps the same design system.
- Bias the output with the `--variance`, `--motion` and `--density` dials when you want bold rather than centered defaults.
- Query the data directly with `python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --design-system`.
- The skill activates automatically; you do not need a slash command for most assistants.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
