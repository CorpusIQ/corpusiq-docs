---
title: "Preline UI Skills - Tailwind Components Setup"
description: "htmlstreamofficial/preline: 2.0K combined installs across 3 listings; Preline UI Tailwind CSS components with agent skills for themes and docs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/htmlstreamofficial-preline-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "tailwind css", "ui components", "theme generation"]
---

# Preline UI Skills - Setup Guide

**Source:** [htmlstreamofficial/preline](https://www.skills.sh/htmlstreamofficial/preline) via skills.sh - 2.0K combined installs across 3 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 6,579 stars, NOASSERTION license, `main` branch, last pushed 2026-11-11, skills under `skills/theme-generator/SKILL.md` and `skills/get-documentation/skill.md` inside the full Preline UI library, 369 files.
**Category:** Tailwind CSS UI components, templates and agent skills (theme generation, documentation lookup, MCP integration)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

Preline UI is a large open-source Tailwind CSS component library from the Htmlstream team, with reusable blocks, templates, headless plugins, a Figma design system and three agent skills. The indexed listings cover theme generation, documentation lookup and MCP-driven component integration.

The repository is a full product library rather than a skills-only repo: 204 free blocks, 5 templates, 27 headless plugins and 369 files. Two of the three indexed listings map to in-tree skills (theme-generator and get-documentation), while the third, preline-mcp, is documented on skills.sh and backed by the hosted MCP server at mcp.preline.co rather than a SKILL.md in the repository tree.

## Installation

```bash
npx skills add htmlstreamofficial/preline
```

The library itself installs via npm (`npm i preline`) with a CSS variants import and a JavaScript include; the agent skills are installed with the skills CLI above. The MCP-backed listing connects separately through the hosted server at mcp.preline.co.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| preline-theme-generator | 1,449 | Generate, preview and validate Preline theme CSS with the bundled local generator: create a theme, match a brand color, or translate a mood into light and dark theme CSS. |
| preline-mcp | 409 | Integrate Preline components and blocks into HTML through the hosted Preline MCP server; no SKILL.md in the repository tree, documented on skills.sh and at preline.co/docs/mcp.html. |
| preline-documentation-guide | 98 | Guide the agent to the Preline docs for markup patterns, component variants and advanced usage not covered by the standard component list. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Tailwind UIs fail in predictable ways: inconsistent spacing, wrong markup for a component variant, or a hand-rolled widget that misses keyboard and screen-reader behavior. This suite gives a Hermes agent the library's documented patterns rather than guesses, so the markup matches what Preline actually ships.

The theme-generator skill is the highest-value piece for builders: it turns a brand color or a mood into light and dark theme CSS through a bundled local script, with a validation checklist before the theme file is written, and it forbids `npx` and raw shell interpolation on safety grounds.

The documentation-guide skill keeps the agent honest about component coverage, pointing it at the docs for variants and markup patterns that are not standalone components. For teams already on Preline, these skills make the agent a first-class consumer of the same library the humans use.

## Usage

| You say | What happens |
|---|---|
| "Create a Preline theme from my brand color" | The theme-generator skill resolves the theme directory, generates light and dark CSS, and validates it. |
| "Translate this mood into a theme" | The generator turns the mood into theme tokens and produces a preview before writing files. |
| "Add a floating label input to my form" | The documentation-guide skill fetches the documented markup pattern for the variant. |
| "Wire Preline components into my HTML" | The preline-mcp listing drives the hosted MCP server to list components and fetch blocks. |
| "How do I make this accordion open by default?" | The agent checks the docs for the data attributes and configuration. |
| "Validate my generated theme tokens" | The generator runs its validation checklist and reports the result. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/htmlstreamofficial/preline/main/skills/theme-generator/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/htmlstreamofficial/preline/main/skills/get-documentation/skill.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| preline-theme-generator | Pass | Pass | Pass |
| preline-mcp | Pass | Pass | Pass |
| preline-documentation-guide | Pass | Pass | Pass |

All three sampled skills carry Pass across all three scanners, for 9 Pass and 0 Warn or Fail. The theme-generator SKILL.md also enforces its own safety rules: no `npx`, no raw user text interpolated into shell commands, and generation only through the bundled script.

## Limitations

- Snapshot data, verified 2026-12-29: 1,956 combined installs across 3 indexed listings; 6,579 GitHub stars; NOASSERTION; last pushed 2026-11-11. Counts drift over time.
- The GitHub API reports NOASSERTION while the README states MIT plus a Preline UI Fair Use License; treat licensing as ambiguous for commercial reuse.
- preline-mcp has no SKILL.md in the repository tree; it is a skills.sh listing backed by the hosted MCP server at mcp.preline.co.
- This is a full component library, not a skills-only repository, so most of the 369 files are library code rather than skills.

## Related

- [affectUI - React UI for AI Agents Setup](/hermes/skills/catalog/flohoeller-affectui-setup)
- [daisyUI Skills - Tailwind Component Tokens](/hermes/skills/catalog/daisyui-skills-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [Swiss Design Skill - Swiss Style Tailwind System Setup](/hermes/skills/catalog/swiss-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the agent skills with the skills CLI separately from the `npm i preline` library install.
- Let the theme-generator skill's bundled scripts do the work; it refuses `npx` and raw shell interpolation by design.
- For the MCP listing, connect the hosted server at mcp.preline.co before expecting component integration.
- Point the documentation-guide skill at the docs whenever a component variant is not in the standard list.
- Prefer documented markup patterns over hand-rolled ones so keyboard and accessibility behavior matches the library.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
