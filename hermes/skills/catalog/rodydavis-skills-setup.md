---
title: "Rody Davis Skills - Flutter, Lit and Dart Tutorials"
description: "rodydavis/skills: 3.3K combined installs across 58 listings; Flutter, Lit, Dart and SQLite tutorial skills for app releases and animations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rodydavis-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "lit web components", "dart", "sqlite"]
---

# Rody Davis Skills - Setup Guide

**Source:** [rodydavis/skills](https://www.skills.sh/rodydavis/skills) via skills.sh - 3.3K combined installs across 58 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 60 stars, no LICENSE file, `main` branch, last pushed 2026-10-13, one skill per folder under `skills/` with a `SKILL.md`, 83 files.
**Category:** Flutter, Lit web components and Dart tutorials (app releases, animations, SQLite, PocketBase, Fastlane, code editors)
**Quality Tier:** 🟡 Yellow. 20 of 58 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

rodydavis/skills is a single-author collection of short tutorial skills from Rody Davis, each walking through one concrete technique. The 58 indexed listings cover Flutter app development, Lit web components, Dart language details, SQLite recipes, PocketBase hosting, Fastlane releases and a few code-editor integrations. Most skills are self-contained markdown guides with working code samples rather than runnable automations.

The skills.sh listing names differ from the in-repo folder names in places: the listing flutter-control-and-screenshot lives at `skills/flutter_driver_control/SKILL.md`, and flutter-terminal-cheat-sheet lives at `skills/flutter-cheat-sheet/SKILL.md`. The README table maps every listing to its folder, so install by listing name and read the linked SKILL.md for the tutorial.

## Installation

Install the whole collection or one skill by name:

```bash
npx skills add rodydavis/skills
npx skills add rodydavis/skills --skill install-flutter-from-git
```

The README documents the whole-collection line; the per-skill form uses the same skills CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flutter-control-and-screenshot | 281 | Control a Flutter app with flutter_driver via MCP and capture screenshots. |
| using-fastlane-in-flutter-and-ci | 125 | Automate Flutter builds and deployments to the App Store and Google Play with Fastlane. |
| flutter-fastlane-one-click-beta | 90 | Deploy a Flutter app to both stores with Fastlane and Automator automation. |
| lightweight-flutter-animations | 87 | Build a streamlined Flutter animation widget without calling setState. |
| how-to-do-full-text-search-with-sqlite | 86 | Add full-text search to SQLite with the built-in fts5 extension. |
| how-to-build-a-native-cross-platform-project-with-flutter | 73 | Import dart:html and dart:io in one Flutter project for cross-platform plugins. |
| 2d-or-3d-force-graph-with-lit | 73 | Create interactive 2D and 3D force graphs with the Lit web component library. |
| lit-sheet-music | 71 | Render MusicXML sheet music with a Lit component and OpenSheetMusicDisplay. |
| automate-flutter-app-releases | 70 | Automate Flutter releases to beta or production with version bumping and Fastlane. |
| install-flutter-from-git | 66 | Install the Flutter SDK via git clone and configure all platforms. |
| how-to-build-a-webrtc-signal-server-with-pocketbase | 66 | Build a WebRTC video call app with PocketBase as the signaling server. |
| flutter-terminal-cheat-sheet | 64 | A collection of Flutter commands and scripts for web, package and testing workflows. |
| async-preact-signals | 62 | Manage async data with Preact Signals via a custom asyncSignal helper. |
| how-to-send-push-notifications-on-flutter-web-fcm | 59 | Implement Firebase Cloud Messaging push in a Flutter web app. |
| flutter-infinite-canvas | 58 | Build an infinite multi-touch canvas in Flutter with InteractiveViewer. |
| dynamic-themes-with-codemirror | 58 | Create a CodeMirror Lit component with Material Design dynamic theming. |

The remaining 42 indexed listings range from 2 to 57 installs.

## Why This Matters for Hermes Agents

Flutter, Lit and Dart are each easy to get subtly wrong, and the fixes are scattered across a dozen package versions. This catalog bundles that experience as one small skill per task, so a Hermes agent reaches for an exact recipe instead of re-deriving it. Each skill is a focused tutorial with runnable code, which fits the way a coding agent works: load one, apply it, move on.

The release and automation skills matter for builders who ship mobile apps: Fastlane-based store deployment and flutter_driver screenshot control turn a manual release into a scriptable, verifiable step. The SQLite skills are similarly practical, covering full-text search, key-value storage, and JSON document storage with the built-in engine rather than a new dependency.

## Usage

| You say | What happens |
|---|---|
| "Release my Flutter app to the stores" | Loads flutter-fastlane-one-click-beta and walks the Fastlane and Automator deployment. |
| "Add full-text search to my SQLite DB" | Loads how-to-do-full-text-search-with-sqlite and shows the fts5 setup. |
| "Screenshot my running Flutter app" | Loads flutter-control-and-screenshot and drives flutter_driver over MCP. |
| "Install Flutter on this machine" | Loads install-flutter-from-git and configures the SDK from a git clone. |
| "Make a 3D force graph for my data" | Loads 2d-or-3d-force-graph-with-lit and returns a Lit component. |
| "Send push notifications from my Flutter web app" | Loads how-to-send-push-notifications-on-flutter-web-fcm and wires up FCM. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rodydavis/skills/main/skills/install-flutter-from-git/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/rodydavis/skills/main/skills/flutter_driver_control/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the exact package versions it assumes.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flutter-control-and-screenshot | Pass | Pass | Pass |
| using-fastlane-in-flutter-and-ci | Pass | Pass | Pass |
| flutter-fastlane-one-click-beta | Pass | Pass | Pass |
| lightweight-flutter-animations | Pass | Pass | Pass |
| how-to-do-full-text-search-with-sqlite | Pass | Pass | Pass |
| how-to-build-a-native-cross-platform-project-with-flutter | Pass | Pass | Pass |
| 2d-or-3d-force-graph-with-lit | Pass | Pass | Pass |
| lit-sheet-music | Pass | Pass | Pass |
| automate-flutter-app-releases | Pass | Warn | Pass |
| install-flutter-from-git | Pass | Pass | Pass |
| how-to-build-a-webrtc-signal-server-with-pocketbase | Pass | Pass | Pass |
| flutter-terminal-cheat-sheet | Pass | Pass | Warn |
| async-preact-signals | Pass | Pass | Pass |
| how-to-send-push-notifications-on-flutter-web-fcm | Pass | Pass | Pass |
| flutter-infinite-canvas | Pass | Pass | Pass |
| dynamic-themes-with-codemirror | Pass | Pass | Pass |
| signals-and-flutter-hooks | Pass | Pass | Pass |
| sqlite-on-the-ui-thread | Pass | Pass | Pass |
| flutter-master-detail-view | Pass | Pass | Pass |
| deep-linking-for-flutter-web | Pass | Pass | Pass |

The sample covers 20 of the 58 indexed listings, with 58 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land in automate-flutter-app-releases (Socket) and flutter-terminal-cheat-sheet (Snyk). The other 38 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 3,262 combined installs across 58 indexed listings; 60 GitHub stars; no LICENSE file; last pushed 2026-10-13. Counts drift over time.
- Only 20 of the 58 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The repo has no LICENSE file, so licensing terms are unstated; treat the code as all-rights-reserved until clarified.
- Listing names and folder names differ in places (flutter-control-and-screenshot maps to skills/flutter_driver_control), so follow the README table when locating a SKILL.md.
- The skills are tutorials with code samples, not packaged automations; several listings (update-docs, dotfiles-management, create-flutter-app-native-ui) sit far below the mainstream counts.

## Related

- [App Store Screenshots - Store Assets Skill](/hermes/skills/catalog/app-store-screenshots-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the tutorials are independent and a short list loads faster.
- Read the SKILL.md before running its code samples; several rely on specific package versions.
- Use flutter-control-and-screenshot with an MCP-connected flutter_driver for visual verification of a running app.
- Pair the Fastlane skills with a CI job to automate App Store and Play releases end to end.
- Consult the README table when a listing name does not match its folder name.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
