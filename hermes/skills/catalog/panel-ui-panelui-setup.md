---
title: "PanelUI - React Native and Web Component Skills Setup"
description: "panel-ui/panelui: 0.7K combined installs across 11 listings; skills for building PanelUI React Native and web UIs, logos and animations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/panel-ui-panelui-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "react native", "expo", "ui components", "web components"]
---

# PanelUI - Setup Guide

**Source:** [panel-ui/panelui](https://www.skills.sh/panel-ui/panelui) via skills.sh - 0.7K combined installs across 11 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 1,040 stars, MIT license, `main` branch, last pushed 2026-12-29, skills under `.agents/skills/<skill>/SKILL.md` (also `skills/` and `apps/docs/public/skills/`), 4,370 files.
**Category:** UI component libraries (React Native and Expo components, web components, logos, animations, shadcn)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 28 Pass, 4 Warn, 1 Fail.

PanelUI is an open-source React Native UI component library for Expo apps, styled with Tailwind CSS v4 and animated with Reanimated 4. It ships 144 typed component modules and a separate web collection (panelui-web) of forty components for React, all in one visual language with light and dark themes.

The 11 indexed listings cover the core panelui and panelui-web skills plus logo-maker, apparatus, shadcn, coss, coss-particles, animate-expo, remotion-best-practices, grill-me and shieldcn-badges. The skills activate on their own once a project has panelui-native in its dependencies or a panelui.json beside it.

## Installation

Install every skill with the skills CLI, or one skill by name:

```bash
npx skills add panel-ui/PanelUI
npx skills add panel-ui/PanelUI --skill panelui-web
npx skills add panel-ui/PanelUI --skill apparatus
```

As a Claude Code plugin, run `/plugin marketplace add panel-ui/PanelUI` then `/plugin install panelui`; the plugin also brings the MCP server.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| panelui | 303 | Build React Native and Expo UIs with PanelUI: components, theming, overlays, forms, and debugging unstyled screens. |
| panelui-web | 180 | Build React web UIs with the web collection, adding components from the shadcn registry or from npm. |
| logo-maker | 174 | Design an original app logo or icon that stays readable at 32 x 32 and works at every size. |
| apparatus | 73 | Build an interactive isometric explainer for a React Native or Expo app with react-native-svg and Reanimated. |
| shieldcn-badges | 1 | Create polished shieldcn README badges, badge groups, charts, headers and hero sections. |
| shadcn | 1 | Manage shadcn components and projects: adding, searching, fixing, styling and composing UI. |
| remotion-best-practices | 1 | Router for all Remotion skills. |
| grill-me | 1 | A relentless interview to sharpen a plan or design. |
| coss | 1 | Implement coss UI components correctly, including migration from shadcn/Radix to coss/Base UI. |
| coss-particles | 1 | Index of COSS UI particle examples; copy-paste-ready component patterns built on coss primitives. |
| animate-expo | 1 | Build animations in React Native and Expo with Reanimated, Gesture Handler, Expo Router and expo-haptics. |

No indexed listings fall below the table cutoff; all 11 appear above.

## Why This Matters for Hermes Agents

PanelUI's skills solve the real problem that an agent writing React Native has no idea the library is there: it writes a styled View where there is a Card, invents a prop Button does not have, and hardcodes a colour into a screen with six themes. The skill tells it, carrying an index of every component with anatomy, prop types, variants and parts generated from the library's own TypeScript.

For Hermes agents that means UI work lands in the project's actual design system instead of drifting into ad-hoc styling. The skills read from disk, so an agent with no network tool is not left guessing, and they activate automatically when a project declares the dependency.

## Usage

| You say | What happens |
|---|---|
| "Build a settings screen in React Native" | Loads panelui and composes the screen from PanelUI components with the project's theme. |
| "Add a feedback dialog to my React app" | Loads panelui-web and composes the dialog from the shadcn-registry web collection. |
| "Design a logo for my app" | Loads logo-maker and produces a vector mark or an image-model prompt from shared design rules. |
| "Explain how rate limiting works in my app" | Loads apparatus and builds an interactive isometric machine that responds to touch. |
| "Animate the sheet transition in my Expo app" | Loads animate-expo and writes the animation with Reanimated and Gesture Handler. |
| "Migrate my shadcn buttons to coss" | Loads coss and implements the coss primitives correctly, covering imports and pitfalls. |
| "Add README badges to my repo" | Loads shieldcn-badges and creates badges, charts and a README hero section. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/panel-ui/PanelUI/main/.agents/skills/coss/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/panel-ui/PanelUI/main/skills/panelui/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| panelui | Pass | Pass | Warn |
| panelui-web | Pass | Pass | Warn |
| logo-maker | Pass | Pass | Pass |
| apparatus | Pass | Pass | Pass |
| shieldcn-badges | Pass | Pass | Pass |
| shadcn | Pass | Pass | Warn |
| remotion-best-practices | Pass | Pass | Fail |
| grill-me | Pass | Pass | Pass |
| coss | Pass | Pass | Pass |
| coss-particles | Pass | Pass | Warn |
| animate-expo | Pass | Pass | Pass |

The sample covers 11 of 11 indexed listings, with 28 Pass, 4 Warn and 1 Fail across the three scanners. The single Fail cell lands in remotion-best-practices (Snyk); the four Warn cells land in Socket for panelui, panelui-web, shadcn and coss-particles.

## Limitations

- Snapshot data, verified 2026-12-29: 737 combined installs across 11 indexed listings; 1,040 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- Seven of the 11 listings sit at 1 install; the meaningful install volume is concentrated in panelui, panelui-web, logo-maker and apparatus.
- The native library runs in Expo Go with no prebuild, but the showcase example app needs a development build because the Map component uses native code.
- remotion-best-practices is a router only; the repository records no fuller description beyond routing to the Remotion skills.

## Related

- [affectUI - React UI for AI Agents Setup](/hermes/skills/catalog/flohoeller-affectui-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [Arco Design Skill - React and Vue Component Reference Setup](/hermes/skills/catalog/arco-design-arco-design-skill-setup)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the full list is long and some agents shorten long lists.
- Let the skill activate on its own: add panelui-native to dependencies or drop a panelui.json beside the project.
- Use the shadcn MCP server to search and add web components once the registry is named in components.json.
- Prefer the CLI copy route (`npx panelui-cli add button`) when you want to own and edit a component's source.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
