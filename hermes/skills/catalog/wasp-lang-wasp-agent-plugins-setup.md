---
title: "Wasp Agent Plugins - Full-Stack Framework Skills Setup"
description: "wasp-lang/wasp-agent-plugins: 1.9K combined installs across 7 listings; Wasp full-stack framework skills that turn your agent into a Wasp expert."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wasp-lang-wasp-agent-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "full-stack", "wasp", "react", "node.js"]
---

# Wasp Agent Plugins - Setup Guide

**Source:** [wasp-lang/wasp-agent-plugins](https://www.skills.sh/wasp-lang/wasp-agent-plugins) via skills.sh - 1.9K combined installs across 7 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 22 stars, no LICENSE file, `main` branch, last pushed 2026-12-08, one Wasp plugin at `plugins/wasp/` with six skills under `plugins/wasp/skills/<name>/SKILL.md`, a `hooks/` directory and `.claude-plugin/marketplace.json` (22 files).
**Category:** Full-stack web framework (React, Node.js, Prisma) agent plugin
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

Wasp Agent Plugins is the official plugin suite from the Wasp full-stack framework (React, Node.js, Prisma), aimed at coding agents including Claude Code, Codex, Cursor, Gemini CLI, Copilot and OpenCode. The main Wasp plugin gives an agent curated access to docs, workflows and best practices for building full-stack web apps with Wasp.

The indexed listings map to seven skills: initialize a project with Wasp knowledge, get expert advice, list the plugin's features, start the dev server with full debugging visibility, deploy to Railway or Fly.io, and add Wasp's batteries-included features such as auth, email and database. One listing, plugin-help, has no counterpart in the current `plugins/wasp/skills/` tree.

## Installation

For Claude Code, register the marketplace first:

```bash
claude plugin marketplace add wasp-lang/wasp-agent-plugins
```

For other agents (Cursor, Codex, Gemini, Copilot, OpenCode), install the skills directly:

```bash
npx skills add wasp-lang/wasp-agent-plugins
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wasp-plugin-init | 384 | Adds Wasp knowledge, LLM-friendly documentation fetching instructions and best practices to your project's CLAUDE.md or AGENTS.md. |
| expert-advice | 354 | Get advice on app improvements and functionality from a Wasp expert, optionally with a specific request. |
| wasp-plugin-help | 349 | Shows the Wasp plugin's available features, commands, and skills. |
| start-dev-server | 344 | Start the Wasp dev server with logs and browser console access so the agent sees client-side errors. |
| deploying-app | 314 | Deploy the Wasp app to Railway or Fly.io using the Wasp CLI. |
| add-feature | 175 | Add Wasp's built-in features: authentication (email, social providers), email sending, database setup, styling, meta tags and more. |
| plugin-help | 2 | No counterpart in the current `plugins/wasp/skills/` tree; the near-name wasp-plugin-help lists the plugin's features, commands and skills. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The Wasp suite is a compact example of framework-vendor support for agents: instead of shipping raw docs, Wasp curates a handful of skills that teach an agent the correct order of operations for a full-stack toolchain. A Hermes agent that reads these skills gets the Wasp workflow (init, add features, run the dev server, deploy) without learning the framework's CLI from scratch.

The start-dev-server skill is worth copying: it wires the dev server to browser console access so the agent can see client-side errors, not just server logs. And wasp-plugin-init writes LLM-friendly documentation-fetching instructions into the project's CLAUDE.md or AGENTS.md, a pattern that generalizes to any framework: seed the project file with the exact doc-fetching commands the agent should use.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Wasp app for my agent" | wasp-plugin-init adds Wasp knowledge and best practices to the project's CLAUDE.md or AGENTS.md. |
| "Add email login to my Wasp app" | add-feature wires Wasp's built-in authentication and email sending. |
| "Run the dev server so I can see browser errors" | start-dev-server starts Wasp with logs and browser console access. |
| "Deploy this Wasp app to Fly.io" | deploying-app walks the Wasp CLI deployment to Railway or Fly.io. |
| "What can the Wasp plugin do?" | wasp-plugin-help lists the plugin's features, commands and skills. |
| "How should I improve account management?" | expert-advice returns suggestions from a Wasp expert. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wasp-lang/wasp-agent-plugins/main/plugins/wasp/skills/expert-advice/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/wasp-lang/wasp-agent-plugins/main/plugins/wasp/skills/wasp-plugin-init/SKILL.md | head -8
```

After installing, confirm the Wasp plugin is registered and that wasp-plugin-init has written the Wasp knowledge block to the project's CLAUDE.md or AGENTS.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wasp-plugin-init | Pass | Pass | Warn |
| expert-advice | Pass | Pass | Pass |
| wasp-plugin-help | Pass | Pass | Pass |
| start-dev-server | Pass | Pass | Pass |
| deploying-app | Pass | Pass | Pass |
| add-feature | Pass | Pass | Pass |
| plugin-help | Warn | Pass | Pass |

The sample covers all 7 indexed listings. Six of seven carry Pass across all three scanners; wasp-plugin-init carries a Snyk Warn and plugin-help carries a Gen Agent Trust Hub Warn, with no Fail verdicts anywhere. The plugin ships a setup hook (`hooks/check-wasp-init.js`), so review `hooks/hooks.json` before use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,922 combined installs across 7 indexed listings; 22 GitHub stars; no LICENSE file; last pushed 2026-12-08. Counts drift over time.
- The GitHub API reports no root license, but the README declares MIT and the tree carries a per-plugin LICENSE at `plugins/wasp/LICENSE`; treat the plugin as MIT.
- The plugin-help listing has no counterpart in the current `plugins/wasp/skills/` tree and is a 2-install tail listing.
- The plugin is built for Claude Code first; other agents get skills via `npx skills add`, but the hooks and marketplace.json are Claude Code conventions.
- Deploying and adding features assume a working Wasp project and CLI are already set up.

## Related

- [Revnu Plugin - Go-to-Market Agent Suite Setup](/hermes/skills/catalog/revnu-plugin-setup)
- [SonarQube Agent Plugins - Code Quality Skills Setup](/hermes/skills/catalog/sonarsource-sonarqube-agent-plugins-setup)
- [Agents Inc Skills - Atomic Skills Marketplace Setup](/hermes/skills/catalog/agents-inc-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Register the marketplace first (`claude plugin marketplace add wasp-lang/wasp-agent-plugins`) so Claude Code can browse and install plugins.
- Use `npx skills add wasp-lang/wasp-agent-plugins` for Cursor, Codex, Gemini, Copilot and OpenCode.
- Review `plugins/wasp/hooks/hooks.json` before install; the check-wasp-init hook runs during setup.
- Each skill lives under `plugins/wasp/skills/<name>/SKILL.md`; copy the whole plugin directory for a manual install.
- Ask expert-advice for open-ended improvement questions; the plugin treats docs, workflows and best practices as the source of truth.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
