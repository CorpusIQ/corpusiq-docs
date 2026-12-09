---
title: "Finesse Skills - High-Craft Web Interface Design"
description: "mouse-lin/finesse-skill: 1.4K combined installs across 1 indexed listing; high-craft web interface design that avoids cheap, generic UI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/finesse-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "web design", "design system"]
---

# Finesse Skills - Setup Guide

**Source:** [mouse-lin/finesse-skill](https://www.skills.sh/mouse-lin/finesse-skill) via skills.sh - 1.4K combined installs across 1 indexed listing; first seen December 9, 2026 (Dec 9 morning sweep)

**GitHub:** [mouse-lin/finesse-skill](https://github.com/mouse-lin/finesse-skill), 1,092 stars, MIT license, branch main, last pushed 2026-10-23, not archived. The source of truth is skills/finesse-ui/SKILL.md with references/ (31 topic files), examples/ (30 runnable pages) and scripts/detect.mjs; four complete mirrors live under .trae/, .trae-cn/, .codebuddy/ and .doubao/, plus single-file ports (.cursor/rules/finesse-ui.mdc, AGENTS.md, .github/copilot-instructions.md).

**Category:** High-craft web interface design across brand, product, commerce, and mobile (H5) screens.

**Quality Tier:** 🟡 Yellow. 2 Pass, 1 Warn, 0 Fail across 1 sampled skill; finesse-ui carries a Gen Agent Trust Hub Warn.

finesse-skill is a design skill for AI coding assistants that produces high-craft interfaces: brand sites, product dashboards and workflows, AI workbenches, commerce, and H5/mobile screens. It refuses the merely "fine" page and ships pages with soul, craft, and details that hold up to looking at.

It routes every request into one of four registers - brand, product, commerce, or h5 - before doing anything, then turns three dials (SOUL, SPECTACLE, DENSITY), lays a premium physics layer (grain, vignette, type-weight tension, OKLCH color), and runs an anti-cheap blacklist plus a preflight self-check before delivering. A local detector, scripts/detect.mjs, mechanically scans for slop and for things claimed but not done.

## Installation

```bash
npx skills add https://github.com/mouse-lin/finesse-skill
npx skills add https://github.com/mouse-lin/finesse-skill --skill "finesse-ui"
```

Claude Code reads the .claude-plugin/ plugin.json. Trae, CodeBuddy, and Doubao use copied mirrors of skills/finesse-ui/; Cursor reads .cursor/rules/finesse-ui.mdc; Codex reads AGENTS.md; Copilot reads .github/copilot-instructions.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| finesse-ui | 1,354 | Build and refine high-craft web interfaces - brand sites, dashboards, AI workbenches, commerce, and H5 mobile screens - with routing, identity preservation, and audit workflows. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

finesse is notable for treating the workbench (the tool an operator returns to) as its own species, distinct from an admin back office, and for arguing that a workbench with an agent attached lives or dies on trust rather than readability: a running flow that replaces the spinner, an approval card that names what it will do and why, a stop control that is always present, and a cost receipt in the same frame. That framing is directly useful for Hermes agents that build agent consoles. The four-register router and the anti-cheap blacklist are a disciplined answer to generic output: the skill decides which design language a request belongs to before it touches a single style, and it ships a mechanical detector rather than relying on self-certification.

## Usage

| You say | What happens |
|---|---|
| Make a landing page for our coffee brand | The brand register picks a soul and builds one hero visual engine (Three.js, Canvas, or GSAP) fully, not five half-finished ones. |
| Build a team dashboard | The product register builds a component system with a palette decided first, so the dashboard is not blue by default. |
| Design a mobile app prototype | The h5 register locks the 390x844 frame, safe areas, and thumb zone before applying the chosen register. |
| Make this page less cheap | The anti-cheap blacklist and preflight self-check flag the AI tells and un-delivered claims. |
| Give it more soul | The divergence engine recombines five axes to produce a distinct look instead of picking from a list. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/mouse-lin/finesse-skill/main/skills/finesse-ui/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/mouse-lin/finesse-skill
```

The SKILL.md and the skills.sh source page both resolve (both return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| finesse-ui | Warn | Pass | Pass |

finesse-ui carries a Gen Agent Trust Hub Warn; Socket and Snyk are clean. 1 of 1 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 1,354 combined installs across 1 indexed listing; 1,092 GitHub stars; MIT license; last pushed 2026-10-23. Counts drift over time.
- The primary README and USAGE are written in Chinese; an English README.en.md exists, but the canonical install and usage notes are Chinese-first.
- The listing is a single skill (finesse-ui), but the repo ships four full mirrors (Trae, Trae CN, CodeBuddy, Doubao) that are derived copies; changes belong in skills/finesse-ui only.
- Backend-only tasks and pages that must be "zero personality, zero polish" are out of scope.
- Security verdicts are sampled on 1 of 1 listings; the Gen Agent Trust Hub Warn is worth re-checking before production use.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run npx skills add ... --skill "finesse-ui" to install only the one skill instead of the full set.
- Let the skill state its Design Read and wait for your confirmation before it writes code; it pauses by design.
- Copy the whole skills/finesse-ui/ directory (not a trimmed version) into Trae, CodeBuddy, or Doubao to keep the full reference depth.
- Point Doubao users at the skill by name (finesse-ui); it has no slash command there and built-in skills may intercept.
- Run scripts/detect.mjs before delivery; it needs node and is skipped quietly where node is missing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
