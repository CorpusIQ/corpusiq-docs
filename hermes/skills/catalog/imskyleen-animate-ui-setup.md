---
title: "Animate UI - Animated Components Setup"
description: "Setup guide for imskyleen/animate-ui: 1.9K combined installs across 1 indexed listing; drop-in motion primitives for Radix UI, Base UI and React Aria."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/imskyleen-animate-ui-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "react", "motion"]
---

# Animate UI - Setup Guide

**Source:** [imskyleen/animate-ui](https://www.skills.sh/imskyleen/animate-ui) via skills.sh - 1.9K combined installs across 1 indexed listing; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 5,354 stars, NOASSERTION license (README states MIT + Commons Clause), `main` branch, last pushed 2026-12-11. Single skill at `skills/animate-ui/SKILL.md`.

**Category:** Animated UI components (React and Vue, Motion-based primitives)

**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

animate-ui is an open-source animated component distribution built with React, TypeScript, Tailwind CSS, Motion and the Shadcn CLI. It ships animated drop-in primitives for Radix UI, Base UI and React Aria, so you can keep your shadcn/ui components and swap only the import to make them animate.

The single indexed skill, animate-ui, runs the `@animate-ui/cli` codemod, swaps primitive imports to `@animate-ui/react` or `@animate-ui/vue`, applies motion rules, tokens (springs, curves, scales, blur) and recipes, audits existing motion, migrates Animate UI v1 projects, and turns icons into animated icons.

## Installation

Animate every installed shadcn/ui component in one command:

```bash
npx @animate-ui/cli@latest animate all
```

Or swap a primitive's import yourself:

```tsx
// Before
import { Accordion as AccordionPrimitive } from 'radix-ui';
// After
import { Accordion as AccordionPrimitive } from '@animate-ui/react/primitives/radix-ui';
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animate-ui | 1,860 | Animate React and Vue components: run the @animate-ui/cli codemod, swap imports to @animate-ui/react or @animate-ui/vue, apply motion rules and tokens, audit motion, migrate v1 projects and animate icons. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Animation is where AI-generated UI usually falls flat: agents that hand-roll Motion or CSS transitions without a rule set produce janky, inconsistent motion. animate-ui encodes a repeatable motion system - springs, curves, scales and blur tokens plus enter/exit, press and swap recipes - so an agent can animate existing components instead of guessing at easing values.

The drop-in-primitive model is what makes it safe for agent work: the skill swaps a component's import path to `@animate-ui/react` or `@animate-ui/vue` rather than rewriting the component, so existing shadcn/ui code stays intact and reviewable. For React and Vue (including Nuxt) projects, that means an agent can animate a component, an icon, or a page transition with one codemod run.

The audit command matters for maintenance: instead of only adding motion, the skill reviews existing motion against Animate UI rules and flags slow or janky animations. That closes the loop for an agent tasked with cleaning up a codebase's animation layer, not just adding new effects.

## Usage

| You say | What happens |
|---|---|
| "Animate my shadcn/ui components" | animate-ui runs @animate-ui/cli animate all to animate every installed component. |
| "Swap this Radix primitive for the animated one" | the skill swaps the import to @animate-ui/react or @animate-ui/vue primitives. |
| "Add enter and exit animations" | the skill applies Motion enter/exit, press and swap recipes. |
| "Animate my page transitions" | the skill sets up Motion-based page transitions for React, Vue or Nuxt. |
| "Make this icon animated" | the skill turns any Lucide, Hugeicons, Tabler or custom SVG into an animated AnimateIcon. |
| "Review whether my motion follows the rules" | the skill runs the audit command to check motion against Animate UI rules. |
| "Find slow and janky animations" | the skill inspects motion for slow or janky spots and suggests fixes. |

## Verification

Review the skill's SKILL.md before installing, then animate every shadcn/ui component in one command (both confirmed against the repo):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/imskyleen/animate-ui/main/skills/animate-ui/SKILL.md
npx @animate-ui/cli@latest animate all
```

## Security

skills.sh verdicts for sampled skills (verified Dec 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animate-ui | Pass | Pass | Warn |

The sample covers 1 of the 1 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,860 combined installs across 1 indexed listing; 5,354 GitHub stars; NOASSERTION; last pushed 2026-12-11. Counts drift over time.
- GitHub reports the license as NOASSERTION, but the README states MIT + Commons Clause: use it in any application, but do not sell or redistribute the components themselves.
- Only the single animate-ui skill is indexed, so there are no additional skills or verdicts to review beyond it.
- The skill targets React and Vue (including Nuxt) projects; it installs through the @animate-ui/cli, not the skills.sh CLI, and is not a standalone Hermes skill.
- The animate all codemod rewrites primitives across many files at once; review the diff before committing.

## Related

- [Skills for Figma - Design Systems, Tokens and A11y Setup](/hermes/skills/catalog/skills-for-figma-setup)
- [Figma MCP Server Guide - Design-to-Code Workflows](/hermes/skills/catalog/figma-mcp-server-guide-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx @animate-ui/cli@latest animate all` on a clean branch; the codemod rewrites primitives across many files.
- Keep shadcn/ui installed: Animate UI swaps the import, not the component, so existing shadcn components stay.
- Use the audit command to check existing motion against Animate UI rules before adding new animations.
- Prefer the @animate-ui/react or @animate-ui/vue import path for components built directly on Radix, Base UI, React Aria or reka-ui.
- Check animate-ui.com/docs for the full component list, installation and troubleshooting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
