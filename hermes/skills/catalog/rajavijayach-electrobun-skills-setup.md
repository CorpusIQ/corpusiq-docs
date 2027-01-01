---
title: "Electrobun Skills - Desktop App Development Setup"
description: "rajavijayach/electrobun-skills: 0.4K combined installs across 5 listings; specialized skills for building Electrobun TypeScript desktop applications."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rajavijayach-electrobun-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "electrobun", "desktop apps", "typescript", "bun"]
---

# Electrobun Skills - Setup Guide

**Source:** [rajavijayach/electrobun-skills](https://www.skills.sh/rajavijayach/electrobun-skills) via skills.sh - 0.4K combined installs across 5 indexed listings; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-02-21, one skill per top-level folder (`<skill>/SKILL.md`) plus a core `electrobun/SKILL.md`, 11 files.
**Category:** Desktop application development (Electrobun TypeScript desktop apps on Bun and native OS webviews)
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 0 Warn, 1 Fail.

rajavijayach/electrobun-skills is a collection of specialized skills for building desktop applications with Electrobun, an ultra-fast TypeScript desktop framework built on Bun and native OS webviews (WKWebView, WebView2 and WebKit2GTK). The repository ships six skills: a core `electrobun` overview plus five specialized skills for window management, native UI, RPC patterns, distribution and debugging. skills.sh indexes five listings, one per specialized skill, with the core overview carried in the tree but not separately indexed.

The five specialized skills cover the whole desktop lifecycle, from multi-window architectures and native menus to type-safe main and webview communication, packaging and code signing, and debugging. Each SKILL.md is written for progressive disclosure, with concise frontmatter that points to detailed references and scripts.

## Installation

Install the core skill, or one of the specialized skills by name:

```bash
npx skills add rajavijayach/electrobun-skills/electrobun
npx skills add rajavijayach/electrobun-skills/electrobun-rpc-patterns
npx skills add rajavijayach/electrobun-skills/electrobun-native-ui
```

Each specialized skill has its own command in the README: window management, distribution and debugging install as `npx skills add rajavijayach/electrobun-skills/<skill-name>`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| electrobun-window-management | 104 | Multi-window architectures, BrowserView embedded webviews, window lifecycle, tab systems and complex window hierarchies. |
| electrobun-native-ui | 101 | Native menus, context menus, system tray, file dialogs, keyboard shortcuts and platform-specific UI patterns. |
| electrobun-rpc-patterns | 87 | Type-safe bidirectional RPC between main and webview processes, error handling, streaming, batching and retry strategies. |
| electrobun-distribution | 83 | Packaging, code signing, notarization, installers, auto-updates and cross-platform release workflows. |
| electrobun-debugging | 64 | Debugging the main (Bun) and webview processes, DevTools, profiling, memory-leak detection and build error troubleshooting. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

Desktop apps are where type-safe process communication matters most: the main process and webview live in separate runtimes, and getting the RPC contract wrong produces silent failures. This suite gives a Hermes agent the patterns for that boundary, from type-safe bidirectional RPC with shared TypeScript definitions to window orchestration across a multi-window app. The distribution and debugging skills close the other end of the lifecycle, so an agent can take a working app to signed, notarized installers with auto-updates, and then profile and fix what breaks.

Electrobun's selling points map directly to what an agent can reason about: TypeScript end to end, Bun for fast startup and small bundles, and native OS webviews for a tiny footprint. The five specialized skills are scoped so an agent loads only the one a task needs instead of a broad desktop-development reference.

## Usage

| You say | What happens |
|---|---|
| "Build a multi-window desktop app in Electrobun" | Loads electrobun-window-management for multi-window architectures and tab systems. |
| "Add a system tray icon and native menus" | Loads electrobun-native-ui for menus, tray and platform-specific patterns. |
| "Set up type-safe RPC between main and webview" | Loads electrobun-rpc-patterns for typed communication, error handling and streaming. |
| "Package and code sign my app for release" | Loads electrobun-distribution for installers, signing, notarization and auto-updates. |
| "My desktop app is crashing, help me debug" | Loads electrobun-debugging for main and webview debugging, profiling and error handling. |
| "Start a new Electrobun project" | Loads the core electrobun skill for project setup, BrowserWindow and core APIs. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rajavijayach/electrobun-skills/main/electrobun-window-management/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/rajavijayach/electrobun-skills/main/electrobun/SKILL.md | head -8
```

After installing, confirm each skill appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| electrobun-window-management | Pass | Pass | Pass |
| electrobun-native-ui | Pass | Pass | Pass |
| electrobun-rpc-patterns | Fail | Pass | Pass |
| electrobun-distribution | Pass | Pass | Pass |
| electrobun-debugging | Pass | Pass | Pass |

The sample covers all 5 indexed listings, with 14 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail sits on electrobun-rpc-patterns under Gen Agent Trust Hub; every Socket and Snyk verdict reads Pass. Re-check electrobun-rpc-patterns on skills.sh before relying on it.

## Limitations

- Snapshot data, verified 2026-12-31: 439 combined installs across 5 indexed listings; 11 GitHub stars; MIT; last pushed 2026-02-21. Counts drift over time.
- The repository was last pushed 2026-02-21, so it has seen no commits for most of 2026.
- The core electrobun skill ships in the repository tree but is not one of the five indexed listings, so its install count is not published here.
- electrobun-rpc-patterns carries a Gen Agent Trust Hub Fail verdict; review it before production use.
- The skills target the Electrobun framework specifically and do not apply to Electron or Tauri projects.

## Related

- [Tauri 2 Skills - Secure Desktop and Mobile App Setup](/hermes/skills/catalog/fxckcode-tauri-skills-setup)
- [Tauri Skills - Desktop and Mobile App Development](/hermes/skills/catalog/tauri-skills-setup)
- [Claude Code Tauri Skills - Tauri v2 Development Setup](/hermes/skills/catalog/claude-code-tauri-skills-setup)
- [Tauri MCP Server - Tauri v2 Development Skills Setup](/hermes/skills/catalog/hypothesi-mcp-server-tauri-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the specialized skill a task needs; the five skills are scoped so a narrow skill list loads faster.
- Start a new project with the core electrobun skill, then reach for the specialized ones as the app grows.
- Keep shared TypeScript types for RPC in one place so both main and webview stay in sync.
- Use electrobun-debugging for profiling and memory-leak detection before shipping, not just after a crash.
- Confirm each skill is installed in the agent's skills directory before trusting the auto-trigger wording.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
