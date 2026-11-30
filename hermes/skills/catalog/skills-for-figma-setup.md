---
title: "Skills for Figma - Design Systems, Tokens and A11y Setup"
description: "southleft/skills-for-figma: 1.7K combined installs. Agent skills for the native Figma MCP server: tokens, components, a11y, Slides, FigJam."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skills-for-figma-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "figma", "design systems", "accessibility"]
---

# Skills for Figma - Setup Guide

**Source:** [southleft/skills-for-figma](https://www.skills.sh/southleft/skills-for-figma) via skills.sh - 1.7K combined installs across 18 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [southleft/skills-for-figma](https://github.com/southleft/skills-for-figma) - 22 stars, MIT license, branch main, last pushed 2026-06-01; skills live under skills/<skill>/SKILL.md with scripts/ and references/ per skill, plus references/use-figma-conventions.md at the root.

**Category:** Design - agent skills for the native Figma MCP server covering tokens, components, accessibility, Slides, and FigJam

**Quality Tier:** 🟡 Yellow - four Warn cells across three skills, with no Fail cells.

This is a Figma-MCP-focused subset of the larger southleft/figma-console-mcp-skills collection, renamed with community-friendly names. Every skill runs through the native Figma MCP's use_figma tool (Plugin API execution) and needs no plan-gated APIs. The skills.sh index lists 18 listings at a combined 1,694 installs.

Each skill teaches an agent to perform one focused design-systems task in Figma: exporting and importing design tokens, analyzing component sets, linting for WCAG and design-system compliance, auditing accessibility, and building Slides and FigJam content. A separate catalog page covers the parent collection (see Related).

## Installation

The README documents three install paths:

```bash
npx skills add southleft/skills-for-figma          # install all skills
npx skills add southleft/skills-for-figma --list   # preview without installing
npx skills add southleft/skills-for-figma --skill export-tokens-figma   # just one
```

The skills CLI detects the agent and drops each skill into the right directory. Manual install for any host:

```bash
git clone https://github.com/southleft/skills-for-figma.git
cd skills-for-figma
cp -R skills/* ~/.claude/skills/
```

Requirements: a Figma MCP server connection and the official figma-use skill, which teaches the use_figma Plugin API conventions; every skill here loads it first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lint-design-figma | 112 | Lint a Figma node tree for WCAG 2.2 and design-system quality (contrast, target size, focus indicators, hardcoded colors, detached components). |
| export-tokens-figma | 105 | Export Figma variables to DTCG, CSS, Tailwind, SCSS, TypeScript, JSON, Style Dictionary, or Tokens Studio token files. |
| design-system-inventory-figma | 104 | Inventory an entire design system (variables, components, styles) in one call for code generation or coverage audits. |
| audit-accessibility-figma | 100 | Per-component accessibility scorecard covering state coverage, focus indicators, target size, and color-blind simulation. |
| check-design-parity-figma | 97 | Compare a Figma node's specs against a code spec for a 0-100 parity score and drift findings. |
| deep-component-figma | 95 | Extract a single component as a full recursive tree with resolved token bindings, reactions, and annotations. |
| import-tokens-figma | 94 | Push design tokens from code into Figma as variables with non-destructive in-place matching. |
| analyze-component-set-figma | 94 | Analyze a component set as a variant state machine, mapping variants to CSS pseudo-classes for code generation. |
| generate-component-doc-figma | 93 | Generate Markdown docs for a component covering anatomy, tokens, states, accessibility, and parity. |
| setup-design-tokens-figma | 91 | Bootstrap a complete design-token system (collection, modes, variables) in one atomic step. |
| manage-variables-figma | 91 | Create, update, rename, and delete Figma variables, collections, and modes, including batch operations. |
| component-properties-figma | 90 | Add, edit, and delete component properties and instantiate components with property values applied. |
| annotations-figma | 90 | Read and write designer annotations and annotation categories pinned to Figma nodes. |
| create-figjam-content | 89 | Author FigJam boards: stickies, connectors, shapes, sections, tables, and code blocks. |
| scan-code-accessibility-figma | 88 | Run axe-core over HTML in JSDOM to find accessibility violations on the code side of a Figma-to-code workflow. |
| library-variables-figma | 88 | Discover and import design tokens from subscribed Figma team libraries into the current file. |
| arrange-component-set-figma | 87 | Arrange a component set's variants into a clean, labeled grid on the canvas. |
| build-slides-figma | 86 | Author Figma Slides decks: create, reorder, and style slides, add text and shapes, set transitions. |

All 18 indexed listings appear above.

## Why This Matters for Hermes Agents

This collection shows how to extend a read-only MCP server with focused, write-capable skills that stay scoped to one design-systems task each. Every skill routes through the native Figma MCP's use_figma Plugin API rather than plan-gated REST endpoints, so the whole suite works on any Figma plan. The design-to-code drift checker (check-design-parity-figma) is a useful complement to code generation: instead of producing code, it validates that existing code stayed in sync with the design. The two-sided accessibility story (audit-accessibility-figma on the design side, scan-code-accessibility-figma running axe-core on HTML) is a complete pattern for a11y coverage. Note that several write-capable skills (annotations, Slides, FigJam) require the Figma Desktop app, not just the MCP server.

## Usage

| You say | What happens |
|---|---|
| "Export my Figma variables to CSS" | export-tokens-figma reads variables via the Plugin API and writes CSS custom properties. |
| "Is this component accessible?" | audit-accessibility-figma returns a 0-100 scorecard with color-blind simulation. |
| "Does my code match the Figma?" | check-design-parity-figma diffs the node against a codeSpec and returns a parity score. |
| "Build a FigJam flowchart" | create-figjam-content adds stickies, connectors, and shapes to the board. |
| "Lint this frame before handoff" | lint-design-figma walks the tree and reports WCAG findings by severity. |

## Verification

Fetch the README and the shared conventions reference before installing:

```bash
curl -sL https://raw.githubusercontent.com/southleft/skills-for-figma/main/README.md
curl -sL https://raw.githubusercontent.com/southleft/skills-for-figma/main/references/use-figma-conventions.md
```

To review a skill's instructions, fetch its SKILL.md:

```bash
curl -sL https://raw.githubusercontent.com/southleft/skills-for-figma/main/skills/lint-design-figma/SKILL.md
curl -sL https://raw.githubusercontent.com/southleft/skills-for-figma/main/skills/export-tokens-figma/SKILL.md
```

All four paths return 200 and match the in-repo layout: skills/<skill>/SKILL.md with scripts/ and references/ per skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lint-design-figma | Pass | Pass | Pass |
| export-tokens-figma | Pass | Pass | Pass |
| design-system-inventory-figma | Pass | Pass | Pass |
| audit-accessibility-figma | Pass | Pass | Pass |
| check-design-parity-figma | Pass | Pass | Pass |
| deep-component-figma | Pass | Pass | Pass |
| import-tokens-figma | Pass | Pass | Warn |
| analyze-component-set-figma | Pass | Pass | Pass |
| generate-component-doc-figma | Pass | Pass | Pass |
| setup-design-tokens-figma | Pass | Pass | Pass |
| manage-variables-figma | Pass | Pass | Pass |
| component-properties-figma | Pass | Pass | Pass |
| annotations-figma | Pass | Pass | Pass |
| create-figjam-content | Pass | Pass | Warn |
| scan-code-accessibility-figma | Pass | Warn | Warn |
| library-variables-figma | Pass | Pass | Pass |
| arrange-component-set-figma | Pass | Pass | Pass |
| build-slides-figma | Pass | Pass | Pass |

Gen Agent Trust Hub passes on all eighteen sampled skills. Snyk returns Warn on import-tokens-figma, create-figjam-content, and scan-code-accessibility-figma, and Socket returns Warn on scan-code-accessibility-figma. No skill carries a Fail, which is why the tier above is Yellow.

## Limitations

- Snapshot data, verified 2026-11-29: 1,694 combined installs across 18 indexed listings; 22 GitHub stars; MIT license; last pushed 2026-06-01. Counts drift over time.
- Every listing sits well under the 500-install mark; the largest (lint-design-figma) has 112 installs.
- Write-capable skills (annotations, FigJam, Slides) require the Figma Desktop app for Plugin API execution.
- This collection is a subset of southleft/figma-console-mcp-skills, which holds REST-API-based version-history, changelog, blame, and comments skills.
- scan-code-accessibility-figma runs axe-core over JSDOM, so visual rules (color-contrast, focus-visible, target-size) are disabled; use lint-design-figma for visual a11y.

## Related

- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup)
- [Figma MCP Server Guide - Design-to-Code Workflows](/hermes/skills/catalog/figma-mcp-server-guide-setup)
- [Designer Skills - Design Process Suite Setup](/hermes/skills/catalog/designer-skills-setup)
- [Mobbin Skills - UI Reference Research Setup](/hermes/skills/catalog/mobbin-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the figma-console-mcp-skills-setup page for the full parent collection before choosing between the two.
- Install with npx skills add southleft/skills-for-figma and let the CLI detect the host.
- Use export-tokens-figma and import-tokens-figma as a pair for code-to-Figma token sync.
- Pair audit-accessibility-figma (design) with scan-code-accessibility-figma (code) for full a11y coverage.
- Every skill loads the figma-use skill first; install that before relying on use_figma conventions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
