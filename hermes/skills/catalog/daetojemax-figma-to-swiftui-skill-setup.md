---
title: "Figma to SwiftUI - iOS Implementation Skill Setup"
description: "daetojemax/figma-to-swiftui-skill: 0.3K combined installs across 1 listing; Figma designs to SwiftUI via the Figma MCP server."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/daetojemax-figma-to-swiftui-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "figma", "swiftui", "ios"]
---

# Figma to SwiftUI - Setup Guide

**Source:** [daetojemax/figma-to-swiftui-skill](https://www.skills.sh/daetojemax/figma-to-swiftui-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 27 stars, no LICENSE file, `master` branch, last pushed 2026-09-18, a single SKILL.md at the repo root (skill name figma-to-swiftui) plus twelve reference files.
**Category:** Design-to-code / Figma to SwiftUI iOS implementation
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

daetojemax/figma-to-swiftui-skill implements or updates iOS SwiftUI UI from Figma designs, driven through the Figma MCP server. It also supports implementation plans, design-token mapping and asset export for that UI.

The skill focuses on design evidence, native rendering differences and project conventions. Its short entrypoint routes to reference files only when needed and does not require a fixed sequence of calls or approval for routine implementation choices.

## Installation

```bash
npx skills add https://github.com/daetojemax/figma-to-swiftui-skill --skill figma-to-swiftui
```

For manual installation, clone the repository and install or symlink the folder according to your tool's skills documentation (Codex, Claude Code, Cursor). Live design retrieval needs an authenticated Figma MCP connection and a design link, or a selected node on a desktop server that supports selections. Existing design evidence can be reused, and an established SwiftUI project is recommended for implementation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| figma-to-swiftui | 337 | Implement or update iOS SwiftUI UI from Figma designs via the Figma MCP server, including implementation plans, token mapping and asset export. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill treats generated code as design data rather than source of truth: it reuses suitable project components and tokens, preserves architecture and existing behavior, and interprets native rendering differences. Focused discovery pulls only the relevant frames and states, so unrelated screens stay out of scope.

A brief or ticket can define behavior that is not visible in a static mockup, and the skill uses it to select frames and required states. For Hermes agents building iOS UI, this means scoped adaptation: compare the affected existing UI with the design, report limitations honestly, and respect explicit requests to skip checks.

## Usage

| You say | What happens |
|---|---|
| "Use figma-to-swiftui to implement this screen in the existing app: https://www.figma.com/design/..." | Implements the screen against the design, reusing project components and tokens. |
| "Update the existing Login screen to match this Figma frame." | Scopes to the frame, applying validation, loading, inline errors and navigation per the brief. |
| "Export the icons from this Figma frame into the existing asset catalog." | Exports authored icons as PNG, preserving source resolution, catalog scale and tint. |
| "Map this design's colors and type to our design tokens." | Maps tokens and typography onto the project's system. |
| "Why does this screen look off from the design?" | Diagnoses visual differences and fixes the observed issues. |

## Verification

Probe the skill before installing. The SKILL.md at the repo root returns 200 on the `master` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/daetojemax/figma-to-swiftui-skill/master/SKILL.md | head -20
```

The branch is `master`, not `main`; keep master in every raw URL. After install, confirm the skill shows up in your agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| figma-to-swiftui | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. figma-to-swiftui carries Pass on all three scanners, with no Warn or Fail cells. The repo has no LICENSE file, so its reuse terms are unclear despite the clean verdicts.

## Limitations

- Snapshot data, verified 2026-12-16: 337 combined installs across 1 indexed listing; 27 GitHub stars; no LICENSE file; last pushed 2026-09-18. Counts drift over time.
- No LICENSE file in the tree, so treat the skill as unlicensed rather than open source until the author clarifies.
- The branch is `master`, not `main`; keep master in every raw URL and install reference.
- Live design retrieval requires an authenticated Figma MCP connection and a design link, or a selected node; otherwise existing design evidence must be reused.
- The skill recommends an established SwiftUI project for implementation.
- Code Connect publication requires an explicit user request or existing authorization.

## Related

- [SwiftUI Skills - Apple Xcode Guidance for Agents Setup](/hermes/skills/catalog/ameyalambat-swiftui-skills-setup)
- [Figma Console MCP Skills - Design Systems and A11y Setup](/hermes/skills/catalog/figma-console-mcp-skills-setup)
- [SwiftUI Pro - Apple UI Development Skill](/hermes/skills/catalog/twostraws-swiftui-pro-setup)
- [Skills for Figma - Design Systems, Tokens and A11y Setup](/hermes/skills/catalog/skills-for-figma-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep task selection precise; the skill routes to references only when needed.
- Reuse existing design evidence across requests instead of re-fetching the same frames.
- Point the agent at references/figma-mcp-setup.md when connection or retrieval fails.
- Treat the brief or ticket as scope: it selects frames and states and keeps unrelated screens out.
- Ask for the checklist as working context, not an approval gate.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
