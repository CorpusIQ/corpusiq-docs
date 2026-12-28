---
title: "Dev GOM Claude Code Plugins - Developer Tooling Setup"
description: "dev-gom/claude-code-marketplace: 0.6K combined installs across 11 listings; Claude Code plugins for hooks, commands, agents and Unity tooling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dev-gom-claude-code-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "unity", "blender", "developer productivity"]
---

# Dev GOM Claude Code Plugins - Setup Guide

**Source:** [dev-gom/claude-code-marketplace](https://www.skills.sh/dev-gom/claude-code-marketplace) via skills.sh - 0.6K combined installs across 11 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 98 stars, Apache-2.0 license, `main` branch, last pushed 2026-01-17, a plugins/ tree with one folder per plugin plus a .claude-plugin marketplace manifest, 577 files.
**Category:** Claude Code plugins (hooks, commands and agents for developer productivity, Unity and Blender automation)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 14 Pass, 3 Warn, 1 Fail.

dev-gom/claude-code-marketplace bundles productivity plugins for Claude Code: hooks, commands and agents that auto-commit, collect TODOs, monitor complexity, document structure, summarize sessions, pair-program, run spec-kit, drive Unity and Blender, and manage releases. The GitHub README documents 14 plugins; skills.sh indexes 11 listings under this source, several of them the Unity Dev Toolkit's individual agent skills.

Most plugins are hook-driven (they fire on Stop, PostToolUse or SessionStart), and each carries its own README plus a Korean translation. Installation is Claude Code plugin-marketplace based rather than `npx skills add`.

## Installation

The README's install path is the Claude Code plugin marketplace, not the skills CLI. Add the marketplace, then install each plugin you want:

```bash
/plugin marketplace add https://github.com/Dev-GOM/claude-code-marketplace.git
```

Then install plugins (for example):

```bash
/plugin install hook-git-auto-backup@dev-gom-plugins
/plugin install unity-dev-toolkit@dev-gom-plugins
/plugin install browser-pilot@dev-gom-plugins
```

Restart Claude Code (`claude`, or `claude -r` to resume and `claude -c` to continue) and confirm with `/plugin`. The README carries no `npx skills add` line; as the skills.sh listing command, use `npx skills add dev-gom/claude-code-marketplace`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unity-test-runner | 102 | Execute and analyze Unity Test Framework tests from the command line, parsing XML results into failure reports. |
| Unity UI Toolkit | 100 | Assist Unity UI Toolkit development: UXML structure, USS styling, VisualElement C# and data binding. |
| unity-compile-fixer | 79 | Detect and resolve Unity C# compilation errors using VSCode diagnostics, with context-aware fixes. |
| Unity Scene Optimizer | 65 | Analyze scenes for performance bottlenecks such as draw calls, batching, textures and GameObjects. |
| Unity Script Validator | 62 | Validate C# scripts for best practices, performance and Unity patterns. |
| blender-toolkit | 62 | Automate Blender geometry, materials, modifiers and Mixamo animation retargeting over WebSocket. |
| Unity Template Generator | 56 | Generate production-ready C# script templates (MonoBehaviour, ScriptableObject, Editor, tests). |
| Unity UI System Selector | 54 | Choose between UGUI and UI Toolkit for a project, with implementation guidance. |
| unity-editor-toolkit | 16 | Control the Unity Editor over WebSocket with SQLite-backed GameObject tracking. |
| browser-pilot | 10 | Chrome DevTools Protocol (CDP) browser automation, web scraping and crawling. |
| auto-release-manager | 8 | Automate version updates, changelog generation and releases across Node.js, Python, Rust, Unity and Unreal projects. |

All 11 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These plugins encode developer-workflow automation that a Hermes agent can adopt directly: session-end commits, TODO collection, complexity thresholds, structure docs and release management all run as hooks without the agent being asked. The Unity Dev Toolkit and Blender Toolkit extend the agent into game and 3D tooling via WebSocket control, which is unusual for a skills listing. The caveat is mixed security: several Unity listings returned no parsed verdicts, and browser-pilot carries a Snyk Fail, so install the plugins you need and review the rest.

## Usage

| You say | What happens |
|---|---|
| "Set up auto-commits for my Claude Code sessions" | Installs hook-git-auto-backup and commits changes when the session ends. |
| "Add TODO collection to this project" | Installs hook-todo-collector and scans TODO, FIXME and NOTE comments into a report. |
| "Fix these Unity compile errors" | Loads unity-compile-fixer and proposes fixes from VSCode diagnostics. |
| "Run my Unity tests from the command line" | Loads unity-test-runner and executes the Test Framework, parsing XML results. |
| "Scrape this page and take a screenshot" | Loads browser-pilot and drives Chrome via the DevTools Protocol. |
| "Cut a release for this project" | Loads auto-release-manager and updates versions, changelog and git tags. |

## Verification

Confirm the Unity Dev Toolkit and browser skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dev-gom/claude-code-marketplace/main/plugins/browser-pilot/skills/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dev-gom/claude-code-marketplace/main/plugins/unity-dev-toolkit/skills/unity-test-runner/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dev-gom/claude-code-marketplace/main/plugins/unity-dev-toolkit/skills/unity-compile-fixer/SKILL.md | head -8
```

After installing, confirm the plugins with `/plugin` and read each skill's SKILL.md frontmatter for its trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unity-test-runner | Pass | Pass | Pass |
| Unity UI Toolkit | not parsed | not parsed | not parsed |
| unity-compile-fixer | Pass | Pass | Pass |
| Unity Scene Optimizer | not parsed | not parsed | not parsed |
| Unity Script Validator | not parsed | not parsed | not parsed |
| blender-toolkit | Pass | Pass | Pass |
| Unity Template Generator | not parsed | not parsed | not parsed |
| Unity UI System Selector | not parsed | not parsed | not parsed |
| unity-editor-toolkit | Pass | Warn | Warn |
| browser-pilot | Warn | Pass | Fail |
| auto-release-manager | Pass | Pass | Pass |

The sample covers all 11 indexed listings, with 14 Pass, 3 Warn and 1 Fail across the three scanners. Five listings (Unity UI Toolkit, Unity Scene Optimizer, Unity Script Validator, Unity Template Generator and Unity UI System Selector) returned no parsed verdicts on any scanner, so their security is unreviewed here. The single Fail sits on the Snyk scanner for browser-pilot.

## Limitations

- Snapshot data, verified 2026-12-28: 614 combined installs across 11 indexed listings; 98 GitHub stars; Apache-2.0; last pushed 2026-01-17. Counts drift over time.
- Five of the 11 listings returned no parsed skills.sh verdicts, so their security posture is not established in this guide.
- The GitHub README documents 14 plugins while skills.sh indexes 11 listings, so the catalog size differs by source.
- Several indexed listings are Unity Dev Toolkit agent skills whose names differ from their in-tree directory names (for example the listing Unity UI Toolkit maps to the unity-uitoolkit folder).
- The GitHub README spells the owner Dev-GOM while skills.sh and raw URLs use lowercase dev-gom; both resolve to the same repository.

## Related

- [Unity MCP - Editor Bridge and Orchestrator Setup](/hermes/skills/catalog/coplaydev-unity-mcp-setup)
- [Unity Claude Skills - Game Development Setup](/hermes/skills/catalog/nice-wolf-studio-unity-claude-skills-setup)
- [Effekseer VFX Skill - Game VFX Agent Skills Setup](/hermes/skills/catalog/kanaworksai-hue-effekseer-vfx-skill-setup)
- [Claude Blender Skills - Cinematic Animation Setup](/hermes/skills/catalog/mromidev-claude-blender-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install plugins one at a time so a misbehaving hook does not slow every session.
- Add the generated report files (like .todos-report.md and .session-summary.md) to .gitignore if you do not want them committed.
- Keep `showLogs: false` (the default) to stop hook output stacking in the chat window.
- The Unity Dev Toolkit needs the Unity Editor and Node; the Blender Toolkit is experimental and opens a WebSocket port.
- Re-check browser-pilot's Snyk verdict before production use, since it is the one Fail in the sample.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
