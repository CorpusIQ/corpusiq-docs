---
title: "Frontend Design - Dark-First UI Aesthetic Skill"
description: "mager/frontend-design: 1.7K combined installs across 2 indexed listings; a dark, neon frontend design skill for Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/frontend-design-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "frontend", "ui", "design"]
---

# Frontend Design - Setup Guide

**Source:** [mager/frontend-design](https://www.skills.sh/mager/frontend-design) via skills.sh - 1.7K combined installs across 2 indexed listings; first seen 2026-12-03 (Dec 3, 2026 evening sweep)

**GitHub:** [mager/frontend-design](https://github.com/mager/frontend-design), 4 stars, MIT license declared in the README (no LICENSE file in the repo; GitHub metadata null), branch main, last pushed 2026-04-25, not archived. A two-file repository: README.md and a single SKILL.md at the repo root.

**Category:** Frontend design - a single opinionated UI design skill for Claude Code

**Quality Tier:** 🟡 Yellow. 2 of 2 skills sampled: 6 Pass, 0 Warn, 0 Fail verdicts; the clean verdicts are held back from Green because the repo ships no licence file (GitHub metadata null), though the README declares MIT.

mager/frontend-design is a single frontend design skill for Claude Code with a strongly opinionated aesthetic: dark-first themes, terminal-inspired typography (JetBrains Mono + Space Grotesk), neon accents, tactile micro-interactions and mobile-first layouts. It generates new UI, restyles existing code and gives design feedback.

This is a two-file repository (README.md plus one SKILL.md at the repo root), not a UI-system suite with many modules. The second indexed listing, mager-frontend-design (2 installs), is a duplicate listing of the same skill. The skill adapts to whatever framework you use and prefers Astro, SvelteKit or Next.js with custom CSS when starting fresh.

## Installation

```bash
npx skills add mager/frontend-design
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design | 1,665 | Generate new UI, restyle existing code and give design guidance in a dark, neon, tactile aesthetic |
| mager-frontend-design | 2 | Duplicate listing of the same frontend-design skill |

All 2 indexed listings appear in the table above. mager-frontend-design is a duplicate listing of the same skill, so the effective install base is one skill.

## Why This Matters for Hermes Agents

frontend-design matters as a compact example of a single, opinionated design skill rather than a multi-skill UI suite. Its aesthetic is specific (dark-first, neon accents, tactile hover states) and encoded directly in the skill, so an agent applies a consistent, distinctive visual language instead of generic defaults. The skill is framework-agnostic and prefers custom CSS, which keeps output portable across stacks. For Hermes agents it is a reference for how a concrete design philosophy can be distilled into a reusable prompt.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page in this style" | Generates components and pages in the dark, neon, tactile aesthetic |
| "Restyle my existing dashboard" | Applies the aesthetic to your frontend code |
| "Give me feedback on this UI" | Returns opinionated design direction |
| "Start a fresh marketing site" | Prefers Astro, SvelteKit or Next.js with custom CSS |
| "Make this feel more tactile" | Adds hover lifts, glows and border transitions |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/mager/frontend-design/main/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design | Pass | Pass | Pass |
| mager-frontend-design | Pass | Pass | Pass |

Across the 2 sampled skills there are 6 Pass cells and no Warn or Fail. The repo ships no LICENSE file (GitHub metadata null), though the README declares MIT.

## Limitations

- Snapshot data, verified 2026-12-03: 1,667 combined installs across 2 indexed listings; 4 GitHub stars; no licence file (GitHub metadata null; the README declares MIT); last pushed 2026-04-25. Counts drift over time.
- The second listing, mager-frontend-design (2 installs), is a duplicate of the same frontend-design skill, so the effective install base is one skill.
- This is a two-file repository (README.md and one SKILL.md), not a multi-skill UI system suite.
- The skill encodes one designer's taste, so its output is opinionated rather than neutral or configurable.
- Last push was 2026-04-25, so the repo has been dormant for several months before this snapshot.

## Related

- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)
- [Better UI Skills - Interface Polish Suite Setup Guide](/hermes/skills/catalog/better-ui-skills-setup)
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the skill for greenfield UI and restyling; it carries its own aesthetic, so brief it against your brand before applying it wholesale.
- The skill is framework-agnostic and prefers custom CSS; pass it your existing stack and it adapts.
- There is no LICENSE file, so confirm the README MIT declaration suits your use before production.
- Treat mager-frontend-design as an alias; installing frontend-design is the same skill.
- Dark-first output means you may need to add a light theme yourself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
