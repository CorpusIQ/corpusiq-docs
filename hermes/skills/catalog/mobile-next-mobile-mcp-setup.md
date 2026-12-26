---
title: "Mobile MCP Skill - iOS and Android Device Control Setup"
description: "mobile-next/mobile-mcp: 0.1K combined installs across 1 listing; MCP server skill to drive iOS and Android simulators, emulators and real devices."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mobile-next-mobile-mcp-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "mobile", "ios", "android", "mcp server"]
---

# Mobile MCP Skill - Setup Guide

**Source:** [mobile-next/mobile-mcp](https://www.skills.sh/mobile-next/mobile-mcp) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 11,593 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-25, skill at `skills/mobile-automation/SKILL.md`, 101 files.
**Category:** Mobile device automation (iOS and Android simulators, emulators, real devices)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Mobile MCP is an MCP server that lets AI agents drive real iOS and Android apps through a platform-agnostic interface, so the agent does not need to learn separate iOS and Android knowledge. It runs against simulators, emulators and real devices, exposing taps, swipes, gestures, app launch, screenshots, structured UI element extraction, screen recording and crash reports. It works with Claude Code, Codex, Gemini, GitHub Copilot, Antigravity or any MCP client.

The repository bundles one skill, mobile-automation, which encapsulates the device-control procedures, alongside the server itself. The same tools run on local devices or on real devices in the cloud through Mobile Next Cloud.

## Installation

The skills.sh listing command is:

```bash
npx skills add mobile-next/mobile-mcp
```

The README carries no `npx skills add` line; it installs the MCP server through the agent's MCP configuration:

```json
{
  "mcpServers": {
    "mobile-mcp": {
      "command": "npx",
      "args": ["-y", "@mobilenext/mobile-mcp@latest"]
    }
  }
}
```

Prerequisites are Node.js 20 or newer, Android Platform Tools with `adb` on PATH for Android targets, and Xcode command line tools for iOS. No API key is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mobile-automation | 102 | Control Android and iOS devices, emulators and simulators (launch, tap, swipe, type, screenshots, accessibility tree). |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Mobile testing and device control are usually locked behind platform-specific tooling, and a Hermes agent that cannot see or drive a device is blind to most mobile bugs. Mobile MCP gives the agent one interface for taps, swipes, screenshots and the accessibility tree across both platforms, so a request like "reproduce this crash on the Pixel" becomes a real action instead of a suggestion.

The accessibility-tree extraction is the key capability for an agent: instead of guessing coordinates, the agent reads structured UI elements and targets them by label. That makes mobile automation reliable in a way screenshot-and-click alone is not. For builders with CI, the server pairs with Playwright for browser-style mobile testing of native apps, and the cloud option removes the need to keep physical devices and emulators on the build machine.

## Usage

| You say | What happens |
|---|---|
| "Launch the app on the iOS simulator" | Loads mobile-automation and launches the app, then lists available devices. |
| "Tap the login button and screenshot it" | Reads the accessibility tree, taps the button and captures a screenshot. |
| "Reproduce this bug on the Pixel emulator" | Drives the emulator through the repro steps and records the session. |
| "Swipe through onboarding and check each screen" | Performs the swipe sequence and extracts each screen's UI elements. |
| "What does the settings screen look like?" | Takes a screenshot and reads the accessibility tree for structure. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mobile-next/mobile-mcp/main/skills/mobile-automation/SKILL.md | head -8
```

After installing, ask the agent to call the `mobile_list_available_devices` tool; a working install returns the connected simulators, emulators and devices.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mobile-automation | Pass | Warn | Pass |

The sample covers the single indexed listing with 2 Pass, 1 Warn and 0 Fail across the three scanners. The one Warn cell is on Socket. The server runs locally over npx with no API key, so review the Socket report before trusting it in a production pipeline.

## Limitations

- Snapshot data, verified 2026-12-25: 102 combined installs across 1 indexed listing; 11,593 GitHub stars; Apache-2.0; last pushed 2026-12-25. Counts drift over time.
- The skills.sh index is a single skill, but the repository is a large MCP server; the skill installs alone do not bring the server up.
- iOS real devices need extra setup (go-ios, WebDriverAgent and a device tunnel); simulators and Android need no extra setup.
- Only one skill was sampled for the security verdict, so the broader server code is not covered by this table.
- The repo ships its own telemetry quota component, worth reviewing before unattended use.

## Related

- [Serve Sim - iOS Simulator Streaming Setup](/hermes/skills/catalog/evanbacon-serve-sim-setup)
- [Limrun Skills - Cloud iOS & Android Simulator Setup](/hermes/skills/catalog/limrun-skills-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [Mobile App Design Standards - iOS and Android UI Setup](/hermes/skills/catalog/awesome-skills-mobile-app-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Verify the server is running by calling `mobile_list_available_devices` before scripting any taps.
- Prefer reading the accessibility tree and tapping by label over raw coordinates.
- Keep a simulator or emulator booted, or a device connected, before asking for screenshots.
- Use the cloud option when a build machine lacks physical devices or emulators.
- Note that real iOS devices need the extra go-ios and WebDriverAgent setup before they appear.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
