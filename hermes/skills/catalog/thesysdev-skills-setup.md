---
title: "Thesys OpenUI - Generative UI Skill Setup"
description: "thesysdev/skills: 2.9K combined installs across 2 indexed listings; OpenUI skill for generative UI apps and agents that render live interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thesysdev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "generative ui", "openui", "frontend"]
---

# Thesys OpenUI - Setup Guide

**Source:** [thesysdev/skills](https://www.skills.sh/thesysdev/skills) via skills.sh - 2.9K combined installs across 2 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [thesysdev/skills](https://github.com/thesysdev/skills), 27 stars, no LICENSE file, branch main, last pushed 2026-12-07, not archived. The tree ships a single skill at skills/openui/SKILL.md with 18 reference files under skills/openui/references/.

**Category:** Generative UI skill for building OpenUI apps and agents on the web, in native SwiftUI/Jetpack Compose apps, and in chat platforms.

**Quality Tier:** 🟠 Orange. 3 Pass, 2 Warn, 1 Fail across 2 sampled skills; thesys-c1-genui carries a Gen Agent Trust Hub Fail.

thesysdev/skills is the OpenUI skill repo: one skill that teaches an AI coding assistant to build generative UI with OpenUI, where model responses render as live interfaces instead of plain text. The single skills/openui/SKILL.md routes each job to one of 18 reference files covering scaffolding, the OpenUI Gateway, component libraries, dashboards, theming, reliability, deployment, SwiftUI, Jetpack Compose, and Slack/Teams/Discord/Telegram/WhatsApp channels.

The index lists two skills, openui (2,829 installs) and thesys-c1-genui (24 installs), but only skills/openui/SKILL.md exists in the current 21-file tree; thesys-c1-genui has no counterpart directory. The skill installs with the README's own command and covers OpenUI Lang, the @openuidev/* packages, the OpenUI Gateway, Autofix, the Search API, and the @openuidev/cli.

## Installation

```bash
npx skills add thesysdev/skills
```

Once installed, the README suggests prompts such as building a generative UI agent over sales data, starting a new OpenUI app with the shadcn design system, adding generative UI to an assistant-ui chat, moving an OpenAI Chat Completions backend to OpenUI Gateway, and deploying an app for a preview URL.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openui | 2,829 | Generative UI with OpenUI: build apps and agents whose model responses render as live interfaces. |
| thesys-c1-genui | 24 | Indexed under thesys-c1-genui with no counterpart in the current tree. |

Both indexed listings appear in the table above.

## Why This Matters for Hermes Agents

OpenUI is a generative UI system: instead of an agent answering in markdown, its model responses render as live interfaces, dashboards, and interactive chat messages. The skill packages the rules every OpenUI task follows plus a package map and per-job reference routing, so an agent does not need to hold the whole OpenUI surface in context. For builders, the reference split is the reusable pattern: one small SKILL.md that routes to focused reference files (new-app, existing-app, gateway, dashboards, theming, channels, and the rest) instead of one monolithic instruction file. The skill spans delivery targets that most agent UI work ignores: web, native SwiftUI and Jetpack Compose, and structured channel messages in Slack, Teams, Discord, Telegram, and WhatsApp. The main caveat is distribution quality: the repo has no LICENSE file and one of its two indexed listings (thesys-c1-genui) has no directory in the tree.

## Usage

| You say | What happens |
|---|---|
| Build a generative UI agent that answers questions about our sales data | The skill scaffolds an OpenUI app with the @openuidev/cli and wires the gateway. |
| Start a new OpenUI app with the shadcn design system | The new-app reference guides scaffolding, the API key handoff, customization, and verification. |
| Add generative UI to my assistant-ui chat | The existing-app reference adds a component library and points the backend at Gateway. |
| Move my OpenAI Chat Completions backend to OpenUI Gateway | The gateway reference covers client setup, BYOK, the system prompt, storage, tools, and security. |
| Build live dashboards from our orders data | The dashboards reference walks defineDashboard, data tools, and dashboard rendering and management. |
| Make our Slack bot answer with interactive cards instead of markdown | The channels reference applies createSlackUI, createEngine, interactions, and platform limits. |
| Deploy this app and give me a preview URL | The deploy reference runs `npx @openuidev/cli@latest deploy` with its options. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/thesysdev/skills/main/skills/openui/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/thesysdev/skills/main/README.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/thesysdev/skills
```

The openui SKILL.md, the README, and the skills.sh source page all resolve (the SKILL.md path and the source page return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openui | Pass | Pass | Warn |
| thesys-c1-genui | Fail | Pass | Warn |

openui passes Gen Agent Trust Hub and Socket but carries a Snyk Warn; thesys-c1-genui carries a Gen Agent Trust Hub Fail and a Snyk Warn. Both of 2 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 2,853 combined installs across 2 indexed listings; 27 GitHub stars; no LICENSE file; last pushed 2026-12-07. Counts drift over time.
- Index-vs-tree drift: only skills/openui/SKILL.md exists in the 21-file tree, while the index also lists thesys-c1-genui (24 installs), which has no matching directory.
- The repository ships no LICENSE file, so reuse terms are unspecified.
- The repo has 27 stars; the skill reflects one publisher's OpenUI workflow and is not community-vetted.
- The security verdicts cover both listings, but thesys-c1-genui carries a Gen Agent Trust Hub Fail.

## Related

- [Gluestack Agent Skills - UI Component Styling Setup](/hermes/skills/catalog/gluestack-agent-skills-setup)
- [Material UI Skills - React Component Library Setup](/hermes/skills/catalog/material-ui-setup)
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with the README's own command (`npx skills add thesysdev/skills`) rather than a manual clone.
- Let the skill route to its reference files instead of copying OpenUI rules into your own context.
- Use the new-app reference for greenfield work and existing-app for adding generative UI to a current codebase.
- Verify against the raw skills/openui/SKILL.md before relying on a workflow; the summaries here are compressed from the README.
- Treat thesys-c1-genui as unverifiable from the tree; if you need it, confirm its source on skills.sh first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
