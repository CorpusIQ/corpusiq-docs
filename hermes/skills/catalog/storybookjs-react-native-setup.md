---
title: "Storybook React Native - Story Authoring and Setup"
description: "Setup guide for storybookjs/react-native: 1.7K combined installs across 5 listings; Storybook for React Native skills for setup and stories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/storybookjs-react-native-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "Storybook", "React Native", "UI development"]
---

# Storybook for React Native - Setup Guide

**Source:** [storybookjs/react-native](https://www.skills.sh/storybookjs/react-native) via skills.sh - 1.7K combined installs across 5 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 1,332 stars, MIT license, `next` branch, last pushed 2026-12-01. Three skills under `skills/` (setup-react-native-storybook, upgrading-react-native-storybook, writing-react-native-storybook-stories), each a SKILL.md with `references/`, inside a monorepo of `packages/`, `examples/`, and `docs/`.
**Category:** React Native component development and UI documentation
**Quality Tier:** 🟡 Beta - MIT license; no Fail cells, but react-native-best-practices carries a Socket Warn and the setup listing returned not parsed on all three auditors.

storybookjs/react-native is the official Storybook for React Native repository, and its agent skills teach an agent how to add Storybook to a React Native project and write stories for it. The two skills above 500 installs cover the full loop: setup-react-native-storybook walks through Expo, Expo Router, React Native CLI, and Re.Pack installs, while writing-react-native-storybook-stories covers Component Story Format authoring, addons, and portable stories.

The listing count outruns the tree: five listings are indexed on skills.sh, but the current tree ships three skill directories, so react-native-best-practices and setup carry install counts without a matching directory. The upgrading skill, at 363 installs, documents the supported migration paths from 5.3.x through 10.x.

## Installation

```bash
# Install the skills (works with any agent harness that supports skills)
npx skills add storybookjs/react-native
```

The repo README also documents project setup via `npm create storybook@latest` plus the `withStorybook` bundler wrapper; the skill files themselves carry the per-framework steps.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| writing-react-native-storybook-stories | 755 | Create and edit React Native Storybook stories in Component Story Format: .stories.tsx files, addons, argTypes, decorators, parameters, and portable stories for testing. |
| setup-react-native-storybook | 595 | Set up Storybook for React Native in Expo, Expo Router, React Native CLI, or Re.Pack projects, including withStorybook config and .rnstorybook files. |

The remaining 3 indexed listings range from 1 to 363 installs (upgrading-react-native-storybook 363; react-native-best-practices 21; setup 1).

## Why This Matters for Hermes Agents

React Native development splits across three bundler paths (Expo, React Native CLI, and Re.Pack), and each needs a different Storybook setup. A generic agent will guess at metro.config.js edits or invent the wrong entry-point wiring. setup-react-native-storybook pins each path, so an agent produces configuration that matches the project's actual bundler instead of approximating it.

Writing stories is where agents most often drift. Component Story Format has specific conventions for meta, stories, args, decorators, and parameters, and getting them wrong produces stories that render but do not document. writing-react-native-storybook-stories grounds the agent in those conventions and covers portable stories, so the same stories can feed Jest tests.

The upgrading skill matters for long-lived projects: it stops after a single version hop and converts remaining storiesOf stories to CSF only when the migration path calls for it. That discipline keeps an agent from attempting a five-major-version jump in one pass.

## Usage

| You say | What happens |
|---|---|
| "Add Storybook to my Expo app" | setup-react-native-storybook configures metro.config.js with withStorybook and creates the .rnstorybook files. |
| "Add Storybook to a React Native CLI project" | The setup skill applies the plain React Native CLI setup path. |
| "Write a story for this component" | writing-react-native-storybook-stories creates a .stories.tsx file in Component Story Format. |
| "Add controls and backgrounds to my stories" | The writing skill configures argTypes, decorators, parameters, and the controls, actions, and backgrounds addons. |
| "Reuse my stories in Jest tests" | The writing skill covers portable stories for unit testing. |
| "Upgrade Storybook from 8 to 9" | upgrading-react-native-storybook detects the installed version and applies only the next migration step. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe one SKILL.md on the `next` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/storybookjs/react-native/next/skills/setup-react-native-storybook/SKILL.md
```

```bash
npx skills add storybookjs/react-native
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Three skills pass all three auditors; react-native-best-practices carries a Socket Warn; and the setup listing returned not parsed across all three auditors.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| writing-react-native-storybook-stories | Pass | Pass | Pass |
| setup-react-native-storybook | Pass | Pass | Pass |
| upgrading-react-native-storybook | Pass | Pass | Pass |
| react-native-best-practices | Pass | Warn | Pass |
| setup | not parsed | not parsed | not parsed |

The sample covers all 5 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 1,735 combined installs across 5 indexed listings; 1,332 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- Two indexed listings (react-native-best-practices, setup) have no counterpart directory in the current tree, so their behavior is not documented in the repository.
- The setup listing returned not parsed on all three skills.sh auditors, so its security posture is unverified.
- The repository tracks `next` as its default branch, not `main`, so raw links and installs use that branch.
- react-native-best-practices carries a Socket Warn, so review it before production use.

## Related

- [Storybook Skills - Component Docs and UI Review Setup](/hermes/skills/catalog/storybookjs-skills-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [MattBX shadcn Skills - Discovery and Review Setup](/hermes/skills/catalog/mattbx-shadcn-skills-setup)
- [Gluestack Agent Skills - UI Component Styling Setup](/hermes/skills/catalog/gluestack-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Align all Storybook dependencies to the same major version; mixed majors cause broken behavior.
- Use entry-point swapping (STORYBOOK_ENABLED=true) on new projects so Storybook code stays out of the production bundle.
- Remember the `next` branch when reading raw SKILL.md files, since the repo does not use `main`.
- The upgrading skill stops after a single version hop; run it repeatedly for multi-version jumps.
- Set `deviceAddons` (not `addons`) in .rnstorybook/main.ts so on-device addons load only at runtime.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
