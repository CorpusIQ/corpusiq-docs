---
title: "Flutter Skill - E2E Testing for 10 Platforms Setup"
description: "ai-dashboad/flutter-skill: 0.3K combined installs across 3 listings; AI-powered E2E testing for Flutter and nine other platforms via MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ai-dashboad-flutter-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "e2e testing", "flutter", "mcp", "mobile testing"]
---

# Flutter Skill - Setup Guide

**Source:** [ai-dashboad/flutter-skill](https://www.skills.sh/ai-dashboad/flutter-skill) via skills.sh - 0.3K combined installs across 3 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 418 stars, MIT license, `main` branch, last pushed 2026-12-24, skills at `skills/e2e-testing/SKILL.md` and `skills-submission/flutter-skill/SKILL.md`, 20,741 files.
**Category:** E2E app testing (Flutter, React Native, iOS, Android, Web, Electron, Tauri, KMP, .NET MAUI)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 3 Fail.

ai-dashboad/flutter-skill gives any AI agent eyes and hands inside a running app. It is an AI-powered E2E testing tool for 10 platforms, with 253 MCP tools and zero test code, working with Claude, Cursor, Windsurf and Copilot. Agents drive Flutter, React Native, iOS, Android, Web, Electron, Tauri, KMP and .NET MAUI apps from natural language, taking screenshots, tapping, typing and inspecting UI trees over MCP.

The repo is large (over 20,000 files) and ships two skills in-tree: e2e-testing and flutter-skill. A third listing, flutter-skill-testing, carries an install count but no matching SKILL.md in the current tree.

## Installation

Install the CLI globally:

```bash
npm install -g flutter-skill
```

Then add it to your AI as an MCP server, or wire a Flutter app with the two-line binding. The README also lists Homebrew, Scoop, Docker, pub.dev and IDE installs, plus `npx skills add ai-dashboad/flutter-skill` for the agent skill and `flutter-skill init` to auto-detect and patch an app. MCP config for Claude Desktop, Cursor, Windsurf, Copilot and Cline points the server at the `flutter-skill` command with the `server` argument.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| e2e-testing | 276 | AI-powered E2E testing for any app: Flutter, React Native, iOS, Android, Electron, Tauri, KMP and .NET MAUI via MCP with natural-language checks. |
| flutter-skill | 9 | Automate and test Flutter applications: launch apps, inspect widgets, tap, enter text, scroll, screenshot and debug via the Dart VM Service Protocol. |
| flutter-skill-testing | 2 | No SKILL.md counterpart in the current tree; appears as an indexed listing only. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

E2E testing is where agents have historically been weakest: reading an app's state takes tooling, not reasoning. This skill connects an agent to a running app over MCP, so the agent can actually take a screenshot, tap an element and read the accessibility tree instead of guessing from the code. That turns "explore every screen and report bugs" into a real, executable task.

The accessibility-tree snapshot is the token win: the CLI claims a 99% token reduction versus a raw screenshot, which matters for an agent that has to inspect many screens in a bounded context. And because it covers 10 platforms through one MCP server, a builder does not need a different driver per framework.

For Hermes specifically, the MCP server mode is the natural fit: the agent connects to the running app the same way it connects to any other tool, and drives it with plain language.

## Usage

| You say | What happens |
|---|---|
| "Launch my app, explore every screen, and report any bugs" | The agent connects over MCP, navigates the app and reports findings. |
| "Take a screenshot of the login screen" | The agent drives the running app and returns the screenshot. |
| "Tap Login and enter test@example.com" | The agent taps the element and types the value. |
| "Read the accessibility tree of this screen" | The agent returns a token-lean snapshot of the UI tree. |
| "Run a smoke test on my Flutter app" | The agent launches the app, walks the flows and validates state. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ai-dashboad/flutter-skill/main/skills/e2e-testing/SKILL.md | head -12
```

After installing the CLI, run `flutter-skill tools` to list the available tools, or `flutter-skill nav <url>` plus `flutter-skill snap` to confirm the agent can reach a running app.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| e2e-testing | Pass | Pass | Warn |
| flutter-skill | Fail | Pass | Pass |
| flutter-skill-testing | Fail | Pass | Fail |

The sample covers all 3 indexed listings, with 5 Pass, 1 Warn and 3 Fail across the three scanners. flutter-skill and flutter-skill-testing carry Gen Agent Trust Hub Fails, and flutter-skill-testing also carries a Snyk Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 287 combined installs across 3 indexed listings; 418 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- flutter-skill-testing has an install count but no matching SKILL.md in the current tree, so it is carried as an indexed listing only.
- The repo is very large (over 20,000 files), so a full clone is heavier than a single-skill install.
- The two in-tree skills have small install counts (276 and 9), so they are early in adoption.

## Related

- [Apple Design Skill - HIG Review Across Frameworks](/hermes/skills/catalog/apple-design-skill-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the MCP server mode inside Hermes; it is the same connection pattern as any other tool.
- Prefer `flutter-skill snap` over screenshots for a token-lean view of a screen.
- Run `flutter-skill init` once to auto-detect and patch an app before the first test.
- Keep the app's debug binding enabled only in development builds; the README gates it behind `kDebugMode`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
