---
title: "AntiSlopUI Skills - AI Slop Filter Setup"
description: "vanszs/antislopui: 0.4K combined installs across 6 listings; a deterministic UI skill that filters AI slop and builds branded, accessible interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vanszs-antislopui-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "anti slop", "design systems"]
---

# AntiSlopUI Skills - Setup Guide

**Source:** [vanszs/antislopui](https://www.skills.sh/vanszs/antislopui) via skills.sh - 0.4K combined installs across 6 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 68 stars, MIT license, `main` branch, last pushed 2026-11-27, one skill at the repository root (`SKILL.md`) with a `references/` library and a `ui-ux-pro-max/` research tool, 56 files.
**Category:** Anti-slop UI/UX steering (ban filter, pattern library, CSV design-system generator and opt-in award-grade craft tier)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 10 Pass, 2 Warn, 0 Fail.

vanszs/antislopui (AntiSlopUI) is a single-skill suite that stops AI-generated UI from looking machine-generated. Version 3 merged what used to be three skills into one `SKILL.md` that acts as a deterministic filter rather than advice: twelve hard gates, a closed severity vocabulary, a motion table, palette and type tables, and a Pre-Delivery Audit that returns PASS/FAIL/N-A/UNVERIFIED per item with evidence.

The skill ships with a pattern library (25 layouts, typography systems, card variants, forms, nav, tables, charts and dashboards), an opt-in award-grade craft tier weighted on the Awwwards rubric, and a vendored research tool that generates CSV-driven design systems. It installs on Claude Code, Codex, opencode, Kiro, Windsurf, Cursor and Copilot.

## Installation

Install the single skill with the skills CLI, or copy the repository manually:

```bash
npx skills add Vanszs/AntiSlopUI
```

Manual install copies the whole repository, because the references and research tool live beside `SKILL.md`:

```bash
git clone https://github.com/Vanszs/AntiSlopUI.git
mkdir -p ~/.claude/skills
cp -r AntiSlopUI ~/.claude/skills/antislop-design
```

The same shape works for Codex (`~/.agents/skills`), opencode (`~/.config/opencode/skills`) and Kiro (`your-project/.kiro/skills`). Do not place it under `.kiro/steering/`, where steering files default to always-included and inject the whole catalog into every request. The research tool and repository checks need Python 3.8+; the skill content itself is plain Markdown.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| antislop-design | 382 | The installable skill: a deterministic ban filter, pattern library and Pre-Delivery Audit for AI-generated UI. |
| Anti-AI-Slop UI/UX | 29 | A skills.sh listing name not described in the repository; the repo documents only the single merged skill. |
| component-reference-design | 28 | A v2 skill name merged into antislop-design; its component reference content now lives under references/. |
| ui-ux-pro-max | 1 | The vendored design-system research tool, merged into antislop-design and kept as the ui-ux-pro-max/ directory. |
| antislop-ui | 1 | A skills.sh listing name with no counterpart in the repository tree. |
| anti-ai-slop-ui-ux | 1 | A v2 skill name merged into antislop-design; its ban list now lives in SKILL.md. |

No indexed listings fall below the table cutoff; all 6 appear above.

## Why This Matters for Hermes Agents

Generic AI UI is a measurable failure mode: purple gradients, Inter everywhere, centered dual-CTA heroes, three-card grids, glass navbars. The cause is structural, since every unspecified design decision defaults to the most probable token. This skill gives a Hermes agent a hard filter and a positive library to vary against, so the agent ships deliberate, content-specific interfaces instead of the visual mean.

The deterministic contract is what makes it agent-safe. Rules that used to be defensive now hold by construction: one ban list, one motion table, one budget, and a Pre-Delivery Audit that reports PASS/FAIL/N-A/UNVERIFIED per item with evidence and never lets an unmeasured item pass. That audit output is exactly the kind of checkable, evidence-backed handoff a builder can gate in CI before a component ships.

## Usage

| You say | What happens |
|---|---|
| "Design a landing page for my SaaS" | Loads antislop-design, applies the ban filter and palette, then runs the Pre-Delivery Audit. |
| "Generate a design system for a spa" | Runs the ui-ux-pro-max search tool with a design-system flag for the industry. |
| "Audit my React component" | Runs the audit across the artifact and reports PASS/FAIL/N-A/UNVERIFIED per item. |
| "Pick a layout for a dashboard" | Reads the layout library by its when-to-use note and varies anatomy, widths and padding. |
| "Is this UI slop?" | Applies the 12 gates and the tell catalogue, then returns the severity per finding. |

## Verification

Confirm the single skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Vanszs/AntiSlopUI/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. The repository also ships `scripts/validate.py`, `scripts/audit.py` and `scripts/golden.py` for checking the skill and any generated artifact.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| antislop-design | Pass | Pass | Warn |
| Anti-AI-Slop UI/UX | not parsed | not parsed | not parsed |
| component-reference-design | Pass | Pass | Pass |
| ui-ux-pro-max | Warn | Pass | None |
| antislop-ui | Pass | Pass | None |
| anti-ai-slop-ui-ux | Pass | Pass | None |

The sample covers all 6 indexed listings. One listing (Anti-AI-Slop UI/UX) returned not parsed for all three scanners, and three listings return None from Snyk; across the parsed cells the suite shows 0 Fail and 2 Warn. The 10 Pass and 2 Warn counts cover only the parsed verdicts.

## Limitations

- Snapshot data, verified 2026-12-30: 442 combined installs across 6 indexed listings; 68 GitHub stars; MIT; last pushed 2026-11-27. Counts drift over time.
- Six listing names map to a single skill since v3.0.0 merged three earlier skills; five of those names are legacy or alias listings.
- The listing names Anti-AI-Slop UI/UX and antislop-ui have no counterpart in the repository tree or README.
- The research tool and repository checks require Python 3.8+; the CSV databases must be queried through the tool, not read by hand.
- The skills.sh source uses lowercase vanszs/antislopui, while the repository and install command use Vanszs/AntiSlopUI.

## Related

- [SwiftUI Design Skill - Anti-AI Slop Design Setup](/hermes/skills/catalog/wholiver-swiftui-design-skill-setup)
- [unslop-ui - De-AI Interface Copy and Chart Cleaner](/hermes/skills/catalog/unslop-ui-setup)
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup)
- [DesignTaste Skill - Real Inspiration for Agents Setup](/hermes/skills/catalog/ethanplusai-designtaste-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install once with the skills CLI; manual installs must copy the whole repository so the references and tool travel with SKILL.md.
- Keep the skill out of `.kiro/steering/` to avoid injecting the full catalog into every request.
- Grep the reference headings and read only the section you need; never load a whole reference file.
- Run `scripts/audit.py` on the finished artifact before handoff so the ban and motion gates are enforced in CI.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
