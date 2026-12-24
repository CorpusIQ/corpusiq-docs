---
title: "Xcode Skills - SwiftUI and App Intents Setup"
description: "artemnovichkov/xcode-skills: 1.0K combined installs across 22 listings; Apple's Xcode 27 agent skills for SwiftUI, App Intents and accessibility."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/artemnovichkov-xcode-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "swiftui", "app intents", "accessibility"]
---

# Xcode Skills - Setup Guide

**Source:** [artemnovichkov/xcode-skills](https://www.skills.sh/artemnovichkov/xcode-skills) via skills.sh - 1.0K combined installs across 22 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 99 stars, no LICENSE file, `main` branch, last pushed 2026-12-19, skills under `skills/<name>/SKILL.md`, 200 files.
**Category:** Apple platform development (SwiftUI, App Intents, accessibility) for agents
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 55 Pass, 2 Warn, 3 Fail.

artemnovichkov/xcode-skills repackages the agent skills bundled with Xcode 27 as a Claude Code plugin, so they can be used outside Xcode. The 22 listings cover SwiftUI best practices, App Intents, accessibility nutrition labels, localization, testing, and xctrace profiling.

The content is Apple's, extracted verbatim from Xcode 27 and repackaged for installation. Four skills (device-interaction, localization, translation and translation-coordinator) depend on Xcode's `mcpbridge` MCP server, which the plugin also registers; the rest work without Xcode installed. The README flags the material as beta and subject to change in later seeds.

## Installation

Works for Codex, Cursor, Cline, Amp, Claude Code and roughly 70 more. Project scope by default, `-g` for global:

```bash
npx skills add artemnovichkov/xcode-skills          # pick interactively
npx skills add artemnovichkov/xcode-skills --all -g # install all, globally
```

Installs to `.agents/skills/`, then links into each detected agent's own directory. For Claude Code as a plugin:

```
/plugin marketplace add artemnovichkov/xcode-skills
/plugin install xcode-skills@xcode-skills
```

Manually, clone and copy:

```bash
git clone https://github.com/artemnovichkov/xcode-skills.git
cp -R xcode-skills/skills/* ~/.agents/skills/   # Codex and most other agents
cp -R xcode-skills/skills/* ~/.claude/skills/   # Claude Code
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| swiftui-specialist | 70 | Write and tune SwiftUI: Observable, animation, ForEach identity, soft-deprecated APIs. |
| device-interaction | 67 | Verify app behavior on device via screenshots, UI hierarchy and touch input. |
| modernize-tests | 65 | Migrate XCTest and XCUIAutomation suites to Swift Testing. |
| swiftui-whats-new-27 | 64 | Adopt new SwiftUI in the 2027 OS releases: reorderable, AsyncImage caching, toolbar. |
| app-intents-whats-new-27 | 64 | Adopt new App Intents APIs in iOS 26/27: supportedModes, Spotlight indexing. |
| app-intents-specialist | 62 | Write or review App Intents: entities, queries, parameters, Shortcuts. |
| audit-xcode-security-settings | 59 | Audit and enable security build settings and Enhanced Security hardening. |
| app-resizability | 58 | Adapt layouts to resizable windows, split screen and Stage Manager. |
| adopt-c-bounds-safety | 58 | Adopt the C -fbounds-safety extension with pointer annotations. |
| translation-coordinator | 57 | Coordinate translating a project or its String Catalogs into other languages. |
| building-document-based-swiftui-applications | 57 | Build or migrate document-based SwiftUI apps with the Document protocol. |
| translation | 56 | Translate individual strings or small batches in String Catalogs. |
| accessibility-dynamic-type-specialist | 55 | Audit text scaling against the Dynamic Type accessibility label. |
| accessibility-voiceover-specialist | 54 | Audit views against the VoiceOver accessibility label. |
| accessibility-sufficient-contrast-specialist | 53 | Audit color contrast against WCAG 2.1 for the Sufficient Contrast label. |
| xctrace | 43 | Profile with Instruments' CLI: traces, object graphs, hang triage. |

The remaining 6 indexed listings range from 1 to 25 installs.

## Why This Matters for Hermes Agents

Apple platform work is where correctness depends on version-specific API knowledge: SwiftUI and App Intents churn every OS release, and a builder needs the current names and deprecations, not last year's tutorials. These skills are Apple's own guidance, so a Hermes agent gets authoritative, current answers rather than a model's recollection of old docs.

The accessibility trio is especially valuable: the Dynamic Type, VoiceOver and Sufficient Contrast skills map directly to Apple's nutrition labels, which means an agent can audit a view against a concrete, checkable standard instead of vague "make it accessible" advice.

The mcpbridge dependency is the main operational wrinkle: a handful of skills only work when Xcode 27 is installed and the MCP server is registered, so a builder needs to know which skills are safe to load without a Mac.

## Usage

| You say | What happens |
|---|---|
| "Audit this view for VoiceOver" | Loads accessibility-voiceover-specialist and checks labels, traits and custom controls. |
| "Migrate my XCTest suite to Swift Testing" | Loads modernize-tests and applies recommended patterns. |
| "What changed in App Intents for iOS 27?" | Loads app-intents-whats-new-27 and lists new APIs and deprecations. |
| "Check my contrast ratios" | Loads accessibility-sufficient-contrast-specialist and tests WCAG 2.1 ratios. |
| "Profile why this app is slow" | Loads xctrace and captures and reads a trace from the command line. |
| "Add Siri integration to my app" | Loads siri-app-integration and exposes App Intents as tools. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/artemnovichkov/xcode-skills/main/skills/swiftui-specialist/SKILL.md | head -12
```

After installing, confirm the plugin registers Xcode's `mcpbridge` server, and note that the four device and translation skills need Xcode 27 installed to work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| swiftui-specialist | Pass | Pass | Fail |
| device-interaction | Pass | Pass | Pass |
| modernize-tests | Pass | Pass | Pass |
| swiftui-whats-new-27 | Pass | Pass | Fail |
| app-intents-whats-new-27 | Pass | Pass | Pass |
| app-intents-specialist | Pass | Pass | Pass |
| audit-xcode-security-settings | Pass | Pass | Pass |
| app-resizability | Pass | Pass | Pass |
| adopt-c-bounds-safety | Warn | Pass | Pass |
| translation-coordinator | Pass | Pass | Pass |
| building-document-based-swiftui-applications | Warn | Pass | Pass |
| translation | Pass | Pass | Pass |
| accessibility-dynamic-type-specialist | Pass | Pass | Pass |
| accessibility-voiceover-specialist | Pass | Pass | Pass |
| accessibility-sufficient-contrast-specialist | Pass | Pass | Pass |
| xctrace | Pass | Pass | Fail |
| siri-app-integration | Pass | Pass | Pass |
| macos-touch-gestures | Pass | Pass | Pass |
| siri-evaluations | Pass | Pass | Pass |
| uikit-app-modernization | Pass | Pass | Pass |

The sample covers 20 of 22 indexed listings. The 3 Fail verdicts are Snyk-only (swiftui-specialist, swiftui-whats-new-27, xctrace), and the 2 Warns are Gen Agent Trust Hub flags on adopt-c-bounds-safety and building-document-based-swiftui-applications. All other verdicts are Pass.

## Limitations

- Snapshot data, verified 2026-12-23: 1,032 combined installs across 22 indexed listings; 99 GitHub stars; no LICENSE file; last pushed 2026-12-19. Counts drift over time.
- The content is Apple's, extracted verbatim from Xcode 27, and the README flags it as beta material that may change in later seeds.
- device-interaction, localization, translation and translation-coordinator depend on Xcode 27 and its mcpbridge MCP server.
- There is no LICENSE file in the tree, so redistribution terms are unclear despite the content being Apple's.

## Related

- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [iOS Accessibility Agent Skill - VoiceOver and Dynamic Type](/hermes/skills/catalog/dadederk-ios-accessibility-agent-skill-setup)
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the three accessibility specialists as a concrete audit checklist against Apple's nutrition labels.
- Keep xctrace and the accessibility skills separate from the mcpbridge-dependent ones when Xcode is not installed.
- Prefer `--all -g` only when you want the full 22-skill suite globally; otherwise install interactively.
- Treat SwiftUI and App Intents "what's new" skills as moving targets and refresh them after each OS seed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
