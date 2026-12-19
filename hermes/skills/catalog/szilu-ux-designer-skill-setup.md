---
title: "UX Designer Skill - UX/UI Design Guidance Setup"
description: "szilu/ux-designer-skill: 2.1K combined installs; a comprehensive UX/UI design skill covering WCAG 2.2, interaction, forms, mobile and AI interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/szilu-ux-designer-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "ux design", "ui design", "accessibility", "design systems"]
---

# UX Designer Skill - Setup Guide

**Source:** [szilu/ux-designer-skill](https://www.skills.sh/szilu/ux-designer-skill) via skills.sh - 2.1K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 110 stars, MIT license, `main` branch, last pushed 2026-11-15, a single root `SKILL.md` with 31 `references/*.md` files loaded on demand (34 files).
**Category:** UX/UI design guidance
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

UX Designer Skill is a single Claude Code skill that gives an agent deep knowledge of user experience design, grounded in 2026 best practices. It can design new interfaces, review existing UI and frontend code, apply WCAG 2.2 AA accessibility standards, and guide interaction, form, navigation, mobile and responsive work.

The skill ships as a compact root SKILL.md that holds workflows, core rules and a routing table, plus 31 on-demand reference files. Those references span foundations (heuristics, laws of UX, visual design), flows (onboarding, notifications, search, data tables), and modern and niche domains such as AI interfaces, ethical design, barcode/QR scanning, and CLI/TUI design. Reference files load only when their topic is relevant, which keeps context usage efficient.

## Installation

The README installs by cloning into a Claude Code skills directory:

```bash
git clone https://github.com/szilu/ux-designer-skill.git ~/.claude/skills/ux-designer
git clone https://github.com/szilu/ux-designer-skill.git .claude/skills/ux-designer
```

The directory name (`ux-designer`) is the skill name. There is no `npx skills` line in the README; the skills.sh listing command is:

```bash
npx skills add szilu/ux-designer-skill
```

The skill is invocable by the user (`/ux-designer`) and auto-triggers when UX topics arise.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ux-designer | 2,102 | Comprehensive UX/UI design guidance across WCAG 2.2 accessibility, interaction, forms, mobile, AI interfaces, barcode scanning, CLIs and TUIs. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents that generate frontends are good at producing pixels and weak at producing usable products. UX Designer Skill encodes the judgment layer: which pattern fits, what state to cover, what accessibility bar to meet, and which generated-UI tells to avoid. That turns "build a settings page" from a visual guess into a structured pass.

The on-demand reference model is the technical reason to adopt it. Instead of one enormous prompt, the root SKILL.md routes to one of 31 focused files only when the topic comes up, so an agent carries deep guidance on forms or data tables without paying context cost on every unrelated turn.

The coverage is unusually broad for a single skill, reaching voice and multimodal, barcode scanning, and terminal/TUI design alongside the usual web patterns. For an agent that touches many surfaces, that breadth removes the need to assemble five different design skills.

## Usage

| You say | What happens |
|---|---|
| "Review this screen for usability issues" | Runs the audit workflow: renders extremes and returns severity-ranked findings. |
| "Design a mobile-first onboarding flow" | Applies the mobile UX and onboarding references. |
| "Make this form accessible" | Applies WCAG 2.2 AA and the forms-and-inputs guidance. |
| "Design a CLI with flags and progress output" | Loads the CLI design and terminal output/TUI references. |
| "Add a barcode scanner to this app" | Loads the camera scanning, scanner workflow and code display references. |
| "Check this flow for dark patterns" | Applies the ethical design and consent guidance. |

## Verification

Confirm the root skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/szilu/ux-designer-skill/main/SKILL.md | head -20
```

After cloning, confirm the directory landed at the expected path and that the `references/` folder is populated:

```bash
ls ~/.claude/skills/ux-designer/references
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ux-designer | Pass | Pass | Pass |

The single sampled skill passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). It is a documentation-only skill with no executable scripts, which keeps the attack surface minimal.

## Limitations

- Snapshot data, verified 2026-12-19: 2,102 combined installs across 1 indexed listing; 110 GitHub stars; MIT license; last pushed 2026-11-15. Counts drift over time.
- The skill is framed for Claude Code (`/ux-designer`); other SKILL.md-capable agents can read the guidance but the slash-command invocation is a Claude convention.
- The bulk of the content lives in 31 reference files, so the root SKILL.md alone is a thin router rather than the full guidance.
- A single indexed listing means no breadth of install data to judge long-term stability.

## Related

- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Agents Best Practices - Harness Design Skill Setup](/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the routing table in SKILL.md before loading references; it says exactly which file each topic maps to.
- Use the audit workflow (render, extremes, severity-ranked findings) before building, not after.
- Keep WCAG 2.2 AA and the European Accessibility Act in mind for EU-facing products.
- Treat the generated-UI defaults list as a checklist to sweep before shipping model-built screens.
- Load only the reference file the current task needs; on-demand loading is the skill's efficiency model.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
