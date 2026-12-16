---
title: "Flutter ShadcnUI - Component Library Setup"
description: "nank1ro/flutter-shadcn-ui: 0.8K combined installs across 1 listing; shadcn/ui components ported to Flutter plus a usage skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nank1ro-flutter-shadcn-ui-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "dart", "shadcn"]
---

# Flutter ShadcnUI - Setup Guide

**Source:** [nank1ro/flutter-shadcn-ui](https://www.skills.sh/nank1ro/flutter-shadcn-ui) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 2,868 stars, MIT license, `main` branch, last pushed 2026-12-15, skill at `skills/shadcn-ui-flutter/SKILL.md` inside a 723-file Flutter package published as `shadcn_ui` on pub.dev.
**Category:** Flutter component library (shadcn/ui port)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

`nank1ro/flutter-shadcn-ui` is shadcn/ui ported to Flutter: a set of high-quality, fully customizable, accessible components with matching documentation and examples. The repo is a complete Flutter package published to pub.dev as `shadcn_ui`; the skills.sh listing indexes the bundled agent skill that teaches the component APIs.

The skill ships a `SKILL.md` plus per-component reference files and guides for theming, typography, responsive behavior, decorators, and interop, so an agent can reach for the exact component usage example it needs.

## Installation

The README documents the agent skill install through the Skills CLI:

```bash
npx skills add nank1ro/flutter-shadcn-ui
```

The component library itself is distributed as the `shadcn_ui` package on pub.dev, so a Flutter project consumes it as a normal dependency; the skill is the agent-facing layer on top.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shadcn-ui-flutter | 805 | A Flutter UI library inspired by shadcn/ui with high-quality, customizable, accessible components (buttons, cards, forms, and more) plus per-component usage examples. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Flutter agent that knows the shadcn/ui component vocabulary can produce screens that match a design system instead of reimplementing each widget from scratch. This skill encodes that vocabulary with a component file per widget and dedicated guides for theming and typography.

The library targets customization and accessibility as first-class concerns, which is exactly what a builder needs when a generated screen must not look templated. The skill points at concrete usage examples rather than API signatures alone.

For builders, the repo is also a strong reference for how a large Flutter package can ship a thin, well-organized agent skill alongside 700-plus source files.

## Usage

| You say | What happens |
|---|---|
| "Build a settings dialog in Flutter" | shadcn-ui-flutter provides the dialog component and its usage example. |
| "Add a button group to this screen" | The skill points at the button and toggle group components with their variants. |
| "Give me a card with a header and footer" | The skill provides the card component and its slot layout. |
| "Build a form with validation" | The skill covers the form component and its field wrappers. |
| "Show me the toast API" | The skill supplies the toast component reference and usage. |

## Verification

Probe the skill before installing. The SKILL.md and a component reference both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/nank1ro/flutter-shadcn-ui/main/skills/shadcn-ui-flutter/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/nank1ro/flutter-shadcn-ui/main/skills/shadcn-ui-flutter/components/button.md | head -12
```

The skill lives at `skills/shadcn-ui-flutter/` with a `components/` directory of per-component files and a `guides/` directory for theming, typography, responsive, decorator, and interop topics.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shadcn-ui-flutter | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. The single skill carries a Snyk Fail verdict while Gen Agent Trust Hub and Socket both Pass.

## Limitations

- Snapshot data, verified 2026-12-16: 805 combined installs across 1 indexed listing; 2,868 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The skills.sh Snyk scan reports a Fail verdict for shadcn-ui-flutter; re-check the security page before production use.
- Some shadcn/ui components are not ported yet; the README leaves Carousel, Collapsible, Command, Data Table, Drawer, Navigation Menu, Pagination, and Skeleton unchecked.
- One indexed listing only; the repo's 723 files are package source, with the skill as a thin companion layer.
- The package is fast-moving (last pushed 2026-12-15, one day before this sweep), so component APIs can shift between releases.

## Related

- [Flutter Design Skills - Beautiful App UI Review Setup](/hermes/skills/catalog/kamranbekirovyz-skills-setup)
- [VGV AI Flutter Plugin - Flutter and Dart Skills Setup](/hermes/skills/catalog/vgv-ai-flutter-plugin-setup)
- [Juparave Dotfiles - Flutter Riverpod Expert Setup](/hermes/skills/catalog/juparave-dotfiles-setup)
- [Flutter Claude Skills - Testing and Security Setup](/hermes/skills/catalog/harishwarrior-flutter-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point the agent at the per-component files under `skills/shadcn-ui-flutter/components/` for exact usage, not just the SKILL.md summary.
- Read the theming guide before generating themed screens so the agent respects the design system.
- Prefer the `shadcn_ui` pub.dev package for the app dependency and the skill for agent guidance; they are separate installs.
- Re-check the Snyk Fail verdict before adopting the skill in a production pipeline.
- Watch the README progress list for components still unchecked before promising a full shadcn/ui parity.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
