---
title: "Magic UI - Animated React Component Skill Setup"
description: "magicuidesign/magicui: 2.0K combined installs; add, customize, and troubleshoot Magic UI animated components via the shadcn @magicui registry."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/magicuidesign-magicui-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "magic ui", "shadcn", "react", "nextjs", "ui components"]
---

# Magic UI - Setup Guide

**Source:** [magicuidesign/magicui](https://www.skills.sh/magicuidesign/magicui) via skills.sh - 2.0K combined installs across 1 indexed listing; surfaced in the December 10, 2026 sweep

**GitHub:** [magicuidesign/magicui](https://github.com/magicuidesign/magicui), 24,158 stars, MIT, branch main, last pushed 2026-12-11, not archived. One skill at skills/magic-ui/SKILL.md with a components reference and a recipes reference.

**Category:** Frontend design: animated React and Next.js components installed through the shadcn registry.

**Quality Tier:** 🟡 Beta. One listing sampled: Gen Agent Trust Hub Pass, Socket Pass, Snyk Warn; MIT licensed, heavily starred, and updated the day of this sweep.

Magic UI is a large, well-known library of animated React components (marquee, bento grid, particles, meteors, and the like) that you copy into your app rather than import from a package. The skill wraps that workflow for an agent: component selection, installation through the shadcn registry (`@magicui/*`), integration patterns, and quality checks for accessibility and maintainability. Instead of an agent hand-writing an animation from scratch, it points the agent at the right Magic UI component and the registry command that installs it cleanly into a React or Next.js project.

Because the library installs by copying source, the skill's real value is discipline: pick a component that already exists, add it through the registry so imports and dependencies line up, apply it in the project's own styling system, then run the accessibility and maintainability checks. That sequence is what keeps an agent from producing a tangle of bespoke CSS animation where a maintained component would have been faster and safer.

## Installation

The skill itself installs through skills.sh; the components it adds install through the shadcn registry:

```bash
npx skills add magicuidesign/magicui
npx shadcn@latest add @magicui/marquee
```

The skill body carries the component catalog and installation patterns; the `references/` directory holds the components list and recipes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| magic-ui | 1,983 | Adding, customizing, and troubleshooting Magic UI animated components in React and Next.js projects through the shadcn @magicui registry, with accessibility and maintainability checks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Animated UI is a place where agents improvise badly: hand-rolled CSS keyframes that fight the framework, components that break hydration in Next.js, and motion that ignores reduced-motion and accessibility expectations. The skill routes the agent to a maintained component and a registry install, which keeps the result inside both the library's conventions and the project's toolchain. The included quality checks push the agent to verify accessibility and maintainability rather than shipping a pretty animation that nobody can maintain. For a builder turning a design idea into a React surface quickly, that is the difference between a component that ships and one that has to be replaced.

## Usage

| You say | What happens |
|---|---|
| Add a marquee to the landing hero | Selects the Magic UI marquee and installs it via the @magicui registry. |
| Give me an animated bento grid | Chooses the bento component and wires the registry install. |
| Add a particle background | Applies a Magic UI particles component with the project's config. |
| This animation breaks in Next.js | Uses the integration patterns to fix hydration and client boundaries. |
| Does this component respect reduced motion | Runs the accessibility quality check. |
| Customize this component's colors | Follows the recipe for theming through the project's styling system. |

## Verification

```bash
npx skills add magicuidesign/magicui
curl -sL https://raw.githubusercontent.com/magicuidesign/magicui/main/skills/magic-ui/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). After adding a component, confirm the file appears in your components directory and the import matches the registry output.

## Security

skills.sh verdict for the single listing (verified 2026-12-10); re-check the skill's security page on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| magic-ui | Pass | Pass | Warn |

One of one listings sampled carries a real verdict. Gen Agent Trust Hub and Socket both Pass; Snyk reports Warn.

## Limitations

- Snapshot data, verified 2026-12-10: 1,983 combined installs across 1 indexed listing; 24,158 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- One Snyk Warn is the only non-Pass verdict; it is unverified beyond the headline, so review the Snyk report before production use.
- Magic UI targets React and Next.js through the shadcn registry; other frameworks need manual porting and lose the clean install path.
- Copy-in components become your code; the skill guides installation and checks, but you own the maintenance and upgrades after they land.

## Related

- [shadcn/ui - Component Library Setup](/hermes/skills/catalog/shadcn-ui-setup/)
- [21st.dev Skills - Registry and UI Build Setup](/hermes/skills/catalog/21st-dev-skill-setup/)
- [Gluestack Agent Skills - UI Component Styling Setup](/hermes/skills/catalog/gluestack-agent-skills-setup/)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask the agent to pick an existing Magic UI component before hand-building an animation; the library usually already has it.
- Always install through the @magicui registry so dependencies and imports match the component's source.
- Run the reduced-motion and accessibility check before shipping any animated component into a public surface.
- Keep a single motion direction across the page; mixing many animated components reads as noise, not craft.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
