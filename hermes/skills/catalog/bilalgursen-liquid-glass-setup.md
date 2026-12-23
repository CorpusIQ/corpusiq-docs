---
title: "Liquid Glass - WebGL2 React Glass Controls Setup"
description: "bilalgursen/liquid-glass: 2.0K combined installs across 1 listing; WebGL2 glass React controls with spring physics for UI builders."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bilalgursen-liquid-glass-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "react", "webgl", "ui components"]
---

# Liquid Glass - Setup Guide

**Source:** [bilalgursen/liquid-glass](https://www.skills.sh/bilalgursen/liquid-glass) via skills.sh - 2.0K combined installs across 1 indexed listing; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 7,741 stars, MIT license, `main` branch, last pushed 2026-12-15, `skills/liquid-glass/SKILL.md` with component and layout references, 228 files.
**Category:** React UI components / WebGL2 effects
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Liquid Glass UI is an open-source set of glass controls for React where every button, switch, and slider is a refracting WebGL2 lens with spring physics. Each component is named for the one verb it performs (press, merge, travel, flow, drag, hold), so picking the right control takes a second, and the behavior ships with a UI SDK rather than being re-implemented. The companion agent skill tells an agent which component to use, how to install it, and to copy the component files verbatim instead of re-deriving the glass.

The repository is a full project with a docs site, demo pages, performance tooling, and a Next.js starter, but the skill itself lives at `skills/liquid-glass/SKILL.md` with a small references directory. The set is free and MIT licensed, built and maintained by a single author.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add bilalgursen/liquid-glass
```

The components themselves install via shadcn, or by copying the source directory into a project:

```bash
npx shadcn@4.24.1 add https://liquidglass.onemorethink.dev/r/liquid-glass.json
```

Requirements are React 19, Tailwind CSS v4, and an `@/` alias. Most components need the `@ui-sdk/core` and `@ui-sdk/react` packages; Vue, Svelte, Solid, and Angular are planned but not yet shipped.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| liquid-glass | 1,955 | Add liquid glass UI to a React app: copy-paste WebGL2 glass buttons, cards, widgets, tabs, sliders, switches, toggles, checkboxes, selects, menus, popovers, dialogs, accordions, and search fields, installed as real files instead of re-implemented. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The most common way an agent ships a "glass" or "glassmorphism" effect is to re-implement it with CSS blur and hope it reads as polished. This skill changes that default: it instructs the agent to copy the real WebGL2 component files verbatim, so the result matches the demo rather than approximating it. For a builder whose agent produces UI, that is the difference between a plausible mock and a working control.

The one-verb-per-component design also reduces the decision surface. An agent asked for a confirmation action, a dropdown, or a slide-to-confirm can map the request to the correct component instead of assembling a bespoke effect, which keeps the generated code consistent with the library's physics and accessibility behavior.

Because the components carry spring physics and refraction in real time, the skill matters most where the visual result is the deliverable: landing pages, dashboards, and product screens that need to feel tactile rather than templated.

## Usage

| You say | What happens |
|---|---|
| "Add glass buttons to this React app" | Installs the GlassButton files and wires the `@/` alias and UI SDK packages. |
| "Build a slide-to-confirm flow" | Uses GlassSlideToConfirm for a deliberate drag-to-confirm action with a spring-back on release. |
| "Give me a glass settings dialog" | Uses GlassDialog to raise a frosted pane with forms and an alert variant. |
| "Make a glass tab bar with a traveling lens" | Uses GlassTabs (and GlassLens for existing Radix tabs) so the selection travels as a lens. |
| "Add a search field with glass layers" | Uses GlassSearch for a field that layers its results as droplets while typing. |
| "Turn this whole page into a glass surface" | Uses the copy-file workflow to compose the full control set instead of re-implementing effects. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bilalgursen/liquid-glass/main/skills/liquid-glass/SKILL.md | head -12
```

After installing, confirm the skill directory is present under your agent's skills folder, then read the SKILL.md to verify the component mapping before generating code.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| liquid-glass | Pass | Pass | Warn |

The single sampled skill passes the Gen Agent Trust Hub and Socket scanners with one Snyk Warn. That Warn is most likely a dependency signal from the UI SDK packages the components depend on; confirm the current Snyk page before shipping to production.

## Limitations

- Snapshot data, verified 2026-12-22: 1,955 combined installs across 1 indexed listing; 7,741 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The skill maps to the component library, but the WebGL2 components themselves require React 19, Tailwind CSS v4, an `@/` alias, and the `@ui-sdk/core` and `@ui-sdk/react` packages.
- Vue, Svelte, Solid, and Angular support is announced but not yet available.
- The skill instructs agents to copy component files verbatim; the sample text, data, and links inside the demos are placeholders to replace.
- The MIT license covers the code and text; it does not grant use of the Liquid Glass name or logo.

## Related

- [ABAP Skills - Agent Skills for SAP ABAP Developers](/hermes/skills/catalog/abap-skills-setup)
- [GTM Co-Founder - Go-to-Market Skills Setup](/hermes/skills/catalog/aidevgtm-gtm-cofounder-setup)
- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point agents at the copy-the-file workflow, never at re-implementing the glass effect in CSS.
- Confirm the `@ui-sdk/core` and `@ui-sdk/react` packages are present before generating components that need them.
- Use the one-verb naming to pick a component: press, merge, travel, flow, drag, hold, share, open, unfold, grow, rise.
- Replace the demo's sample text, data, and links, which are placeholders, not production content.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
