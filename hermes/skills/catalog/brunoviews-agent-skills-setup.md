---
title: "React Native Design Skills - Agent Skill Setup"
description: "brunoviews/agent-skills: 0.1K combined installs across 2 listings; React Native design and view-architecture skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/brunoviews-agent-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "react native", "expo", "ui design", "mobile"]
---

# React Native Design Skills - Setup Guide

**Source:** [brunoviews/agent-skills](https://www.skills.sh/brunoviews/agent-skills) via skills.sh - 0.1K combined installs across 2 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-01, two skills at the repo root under `<name>/SKILL.md` with references and scripts, 13 files.
**Category:** React Native and Expo UI design (design tokens, WCAG contrast, platform rules and view architecture)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

brunoviews/agent-skills is a two-skill suite for React Native and Expo UI work. react-native-design commits an agent to a visual direction, builds it on design tokens, measures contrast instead of guessing it, and applies the platform rules that web habits get wrong. react-native-view-architecture pairs with it, structuring every screen as a folder of up to four files with one rule for where each line goes.

The design skill works with any agent that reads SKILL.md folders and with any styling stack: StyleSheet, NativeWind, styled-components or Restyle. Its reference files load only when a task needs them, so a small UI fix does not pull every guideline into context.

## Installation

Install one skill by name with the skills CLI, or copy the folder by hand:

```bash
npx skills add brunoviews/agent-skills --skill react-native-design
```

To install by hand, copy the whole `react-native-design/` folder, not just SKILL.md, because the skill uses its `references/` and `scripts/` directories. The skill folders live at the repository root, and target folders vary by agent: `.claude/skills/` for Claude Code, `.agents/skills/` or `.cursor/skills/` for Cursor, `.agents/skills/` for Codex, and `.github/skills/` or `.agents/skills/` for GitHub Copilot in VS Code. Use `--skill react-native-view-architecture` to install the other listing. Requirements are a React Native project (Expo or bare) and Node.js for the contrast script.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-native-design | 115 | Design and restyle React Native and Expo UI with themes, palettes, screen layouts and measured contrast. |
| react-native-view-architecture | 26 | Structure React Native screens as a folder of up to four files with one rule for where each line goes. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

The design skill's core move is measurement over taste. A contrast ratio cannot be judged by eye, and a model's estimate is often wrong, so the skill ships a script the agent runs on every text-surface pair it adds or changes, blending semi-transparent colors over their background first. That converts a vague "make it accessible" into a pass/fail number.

The platform-rules reference is the other high-value piece: it captures the React Native rules that web habits get wrong, checked against React Native 0.82+ and Expo SDK 54+, including edge-to-edge on Android 16, safe areas, blur on Android and Liquid Glass on iOS 26.

The view-architecture skill gives a concrete folder contract, which is exactly the kind of deterministic structure agents need to stay consistent across a long refactor instead of drifting into per-file improvisation.

## Usage

| You say | What happens |
|---|---|
| "Create a dark theme with teal accent using NativeWind" | Loads react-native-design and builds a token system from the app idea. |
| "Improve my palette, the surfaces feel flat" | Reads the theme and screens, then proposes changed values with measured contrast. |
| "Design a detail view for a movie tracker" | Designs the screen with existing tokens, including loading, empty and error states. |
| "Audit my UI contrast and hierarchy" | Audits existing screens and reports the three highest-impact issues. |
| "Structure this screen into four files" | Loads react-native-view-architecture and splits index.tsx, styles.ts, viewmodel.ts and types.ts. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/brunoviews/agent-skills/main/react-native-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/brunoviews/agent-skills/main/react-native-view-architecture/SKILL.md | head -8
```

After installing, confirm the skill folder appears in your agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-native-design | Pass | Pass | Pass |
| react-native-view-architecture | Pass | Pass | Pass |

The sample covers both indexed listings, with 6 Pass, 0 Warn and 0 Fail across the three scanners. Every cell passes.

## Limitations

- Snapshot data, verified 2027-01-01: 141 combined installs across 2 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-01. Counts drift over time.
- The repository has zero stars and a short public history, so it is early and lightly vetted.
- The skills deliberately stay out of data fetching, state management, navigation wiring and non-visual bugs.
- The rules target React Native 0.82+; on older projects the skill checks the version before using newer style props.
- The contrast script needs Node.js, and the design rules assume a styling stack the agent can detect.

## Related

- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)
- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)
- [Expo Skills - React Native App Development Suite](/hermes/skills/catalog/expo-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy the whole skill folder, not only SKILL.md, or the references and contrast script will be missing.
- Pair react-native-design with react-native-view-architecture: one decides how a screen looks, the other where each line lives.
- Run the contrast script on every text-surface pair you add or change, not just the ones that look risky.
- Let the skill detect your styling stack and conventions instead of forcing a stack on the project.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
