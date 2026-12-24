---
title: "beUI Skills - Animated Component Library Setup"
description: "starc007/ui-components: 1.6K combined installs across 2 listings; beUI and beUI Pro skills for animated React, Next.js and React Native components."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/starc007-ui-components-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "ui components", "animation", "react", "shadcn"]
---

# beUI Skills - Setup Guide

**Source:** [starc007/ui-components](https://www.skills.sh/starc007/ui-components) via skills.sh - 1.6K combined installs across 2 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 2,282 stars, MIT license, `main` branch, last pushed 2026-12-24, skills under `skills/<name>/SKILL.md` in a large components monorepo, 1,277 files.
**Category:** Animated UI components (motion primitives, agent interfaces, charts and React Native blocks for React, Next.js and Expo)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

starc007/ui-components is beUI, a motion component library for React, Next.js and React Native, plus two agent skills that point an agent at the right components. beUI brings motion to buttons, navigation, menus, charts, AI conversations and games, and beUI Pro adds licensed premium blocks.

The two skills map user intent to install slugs instead of letting an agent invent widgets: beui covers the free animated components through public MCP or the shadcn registry, and beui-pro handles licensed Pro blocks through authenticated MCP or the shadcn registry.

## Installation

Install the skill for the free components:

```bash
npx skills add starc007/ui-components --skill beui
```

Pro customers can install the licensed block workflow:

```bash
npx skills add starc007/ui-components --skill beui-pro
```

Components themselves install through shadcn, for example `npx shadcn@latest add @beui/animated-toast-stack`, or through the public MCP at https://mcp.beui.dev/mcp.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| beui | 1,329 | Pick and install free beUI animated React components through public MCP or the shadcn registry. |
| beui-pro | 275 | Choose, inspect, install and compose licensed beUI Pro premium React blocks through authenticated MCP. |

No indexed listings fall below the cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Agents default to hand-rolling UI, which produces generic, unreviewed widgets. These skills push the agent to reuse a large, tested component catalog instead, mapping intent to the exact install slug. The catalog is broad enough (motion primitives, agent chat interfaces, charts, casino games, micro-interactions and sounds) to cover most interface needs.

beUI Pro splits the free tier from licensed premium blocks, so an agent that understands the boundary can avoid accidentally pulling a licensed block into a free project. The library also ships accessibility tests and reduced-motion support, which matters when an agent generates interfaces that have to be usable.

## Usage

| You say | What happens |
|---|---|
| "Add a toast stack to this app" | beui maps to the animated-toast-stack component and installs it via shadcn. |
| "Build a chat interface with prompt input" | beui finds the agent chat components and their usage examples. |
| "I need a premium pricing section" | beui-pro selects and installs a licensed Pro block through authenticated MCP. |
| "Give me a nice onboarding signup form" | beui installs the signup-form block with its copyable usage example. |
| "What components exist for charts?" | The skill reads the registry and lists matching chart components with install commands. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/starc007/ui-components/main/skills/beui/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/starc007/ui-components/main/skills/beui-pro/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| beui | Pass | Pass | Pass |
| beui-pro | Pass | Pass | Pass |

Both indexed listings were sampled and every scanner returned Pass: 6 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 1,604 combined installs across 2 indexed listings; 2,282 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- beui-pro requires a paid Pro account and authenticated MCP or registry access; the free skill does not cover those blocks.
- Components install through the shadcn CLI, so the project needs a shadcn/ui setup first.
- The repo is large (over 1,200 files); the skills route to registry data rather than expecting the agent to read the whole tree.

## Related

- [OpenReview Next.js Skills - Vercel Engineering Suite](/hermes/skills/catalog/openreview-next-skills-setup)
- [Animate UI - Animated Components Setup](/hermes/skills/catalog/imskyleen-animate-ui-setup)
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup)
- [Starwind UI Skills - Astro and React Component Setup](/hermes/skills/catalog/starwind-ui-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the agent to the public MCP at https://mcp.beui.dev/mcp for component discovery without a license key.
- Use the beui skill to find exact @beui install slugs rather than letting the agent invent widgets.
- Point the agent at beui.dev/llms.txt for a documentation index it can read directly.
- Keep beui-pro only in projects that actually hold a Pro license.
- Prefer the registry JSON at beui.dev/r/registry.json when scripting component installs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
