---
title: "CometChat Skills - Chat and Calling Integration Setup"
description: "cometchat/cometchat-skills - 2.3K combined installs: CometChat chat, messaging and calling skills for React, Angular, iOS, Android and Flutter."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cometchat-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "cometchat", "chat", "messaging"]
---

# CometChat Skills - Setup Guide

**Source:** [cometchat/cometchat-skills](https://www.skills.sh/cometchat/cometchat-skills) via skills.sh - 2.3K combined installs across 96 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [cometchat/cometchat-skills](https://github.com/cometchat/cometchat-skills), 184 stars, MIT license, branch main, last pushed 2026-11-13, not archived. Skills live under skills/<name>/SKILL.md with references/ subdirectories, alongside .claude-plugin, .codex-plugin and .cursor-plugin marketplace manifests plus catalogs/, registry/, contracts/ and features/ JSON files.

**Category:** Chat and Messaging Agent Skills - CometChat UI Kit and voice/video Calls SDK integration across React, Angular, React Native, iOS, Android and Flutter.

**Quality Tier:** 🟡 Yellow. 8 Pass, 1 Warn, 0 Fail across 3 sampled skills; the cometchat dispatcher carries a Snyk Warn.

cometchat/cometchat-skills is CometChat's official skill suite for adding chat, messaging and voice/video calling to an app through an AI coding agent. It is a multi-platform v5 rewrite: a thin cometchat dispatcher plus an onboarding journey, on-demand skills for six UI Kits (React v7, Angular v5, React Native v5, iOS v5, Android v6, Flutter v6), headless Calls SDK v5 skills and the Android Chat SDK v5. The README describes v5 as docs-maximal (built from the official CometChat task guides and verified against them) and two-gate tested with a deterministic reviewer plus a black-box acceptance explorer.

The installer auto-detects the project framework and installs the matching skills for Claude Code by default, with an --ide flag for Cursor, Codex, Cline, Kiro, Windsurf and other agents. A companion CometChat MCP server lets the skills read current docs and, optionally, act on the user's CometChat account after browser sign-in. Migration skills automate moving an app off Sendbird, GetStream or Twilio.

## Installation

```bash
npx @cometchat/skills add
npx @cometchat/skills add --family flutter
npx @cometchat/skills add --family js-calls
```

Then connect the CometChat MCP and confirm it is wired up: `npx @cometchat/skills doctor`. The `add` command writes the MCP entry into the agent's own config (.mcp.json for Claude Code) unless you pass --no-mcp.

A plugin install bundles every family's skills with the MCP server:

```text
/plugin marketplace add cometchat/cometchat-skills
/plugin install cometchat-skills@cometchat
```

The skills.sh CLI also works, since the repo follows the Agent Skills spec:

```bash
npx skills add cometchat/cometchat-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cometchat | 404 | Entry dispatcher that detects the framework and UI Kit version, then routes to the matching family skills for a new integration or a change. |
| cometchat-a11y | 366 | Keeping a CometChat integration accessible: WCAG 2.1 AA, contrast, focus, screen-reader context, reduced motion, RTL and calls accessibility. |
| cometchat-i18n | 360 | Localizing the UI Kit: set language, register custom translations, handle RTL, and avoid leaking raw localization keys. |
| cometchat-calls | 357 | Cross-family voice and video calling; no single directory, the v5 tree ships calls per family (react-v7-calls, ios-calls, android-v6-calls, flutter-v6-calls, angular-v5-calls, react-native-calls). |
| cometchat-theming | 24 | Cross-family theming listing; per-family theming guidance lives inside each family's -core reference set. |
| cometchat-troubleshooting | 23 | Cross-family troubleshooting listing; each family ships its own -troubleshooting skill. |
| cometchat-features | 23 | Cross-family feature listing; per-family -features skills cover reactions, custom messages and more. |
| cometchat-customization | 23 | Cross-family customization listing; per-family -customization skills handle message chrome and appearance. |
| cometchat-core | 20 | Cross-family core listing; each family's -core skill carries the concrete install, credentials and render path. |
| cometchat-components | 19 | Cross-family component listing; per-family -components skills cover the drop-in UI Kit surface. |
| cometchat-react-patterns | 18 | React integration patterns; the current tree names this cometchat-react-v7-patterns. |
| cometchat-astro-patterns | 18 | Astro glue for the React UI Kit; no dedicated directory in the current tree. |
| cometchat-production | 17 | Cross-family production listing; per-family -production skills cover server-minted auth and hardening. |
| cometchat-placement | 17 | Cross-family placement listing; per-family -placement skills cover screen composition and layout. |
| cometchat-nextjs-patterns | 17 | Next.js glue for the React UI Kit; no dedicated directory in the current tree. |
| cometchat-react-router-patterns | 16 | React Router glue; no dedicated directory in the current tree. |
| cometchat-react-testing | 12 | React testing; the current tree names this cometchat-react-v7-testing. |
| cometchat-react-nextjs | 12 | React and Next.js combined integration; no dedicated directory in the current tree. |
| cometchat-react-push | 11 | React push notifications; the current tree names this cometchat-react-v7-push. |
| cometchat-react-calls | 11 | React voice and video calls; the current tree names this cometchat-react-v7-calls. |
| cometchat-react-reactjs | 10 | Plain React (ReactJS) integration; no dedicated directory in the current tree. |
| cometchat-ios-core | 10 | iOS core install, credentials and render path via SwiftUI and Swift Package Manager. |

The remaining 74 indexed listings range from 5 to 9 installs.

Several index names reflect the pre-v5 layout and have no matching directory in the current tree: the family-agnostic names (cometchat-core, cometchat-components, cometchat-calls, cometchat-theming, cometchat-features, cometchat-customization, cometchat-production, cometchat-placement) and the v4 React glue names (cometchat-react-patterns, cometchat-react-testing, cometchat-react-push, cometchat-react-calls) now ship per family or as v7 directory names.

## Why This Matters for Hermes Agents

Chat integration is a task where an agent without vendor-specific knowledge produces subtle breakage: the wrong SDK version, a missing CometChatLocalize call, or credentials baked into client code. The suite turns CometChat's own task guides into citable, per-family skills, each with trigger vocabulary, so an agent can route "add chat to my app" to the right UI Kit and follow the install, init, login and render sequence instead of improvising. The dispatcher plus onboarding journey is the discipline that matters most: it discovers the framework, intent, placement and credentials before any code is written. The cross-family a11y and i18n skills encode defaults (WCAG 2.1 AA targeting, never leaking a localization key) that a naive agent would get wrong. The production guidance pushes server-minted auth tokens, which is the correct posture for any credential-bearing chat client. For builders, the repository is a reference for shipping one skill set with marketplace manifests for multiple agents while keeping a single skills/ tree.

## Usage

| You say | What happens |
|---|---|
| "Add chat to my app" | The cometchat dispatcher detects the framework and UI Kit version, runs the onboarding journey, then hands a scoped build directive to the platform's -core skill. |
| "Add voice and video calling" | Routes to the platform's calls skill (react-v7-calls, ios-calls, android-v6-calls, flutter-v6-calls, angular-v5-calls or react-native-calls). |
| "Translate the chat UI" | cometchat-i18n sets the UI Kit language, registers custom translations and handles RTL without leaking keys. |
| "Make the chat accessible" | cometchat-a11y checks contrast, focus, screen-reader context, reduced motion and RTL against WCAG 2.1 AA. |
| "Migrate my app from Sendbird" | cometchat-migrate-from-sendbird works on a cometchat-migration branch, replaces features, rewires the token endpoint and writes a data-migration script. |
| "Switch to server-minted auth tokens" | The family -core credentials guidance and the -production skill cover loginWithAuthToken instead of client-side auth keys. |
| "Add a details side panel" | The family -features and -customization skills pull in the right component and message-chrome guidance. |

## Verification

```bash
# Confirm the source page and two representative skills resolve on main
curl -sL -o /dev/null -w "skills.sh: %{http_code}\n" https://skills.sh/cometchat/cometchat-skills
curl -sL https://raw.githubusercontent.com/cometchat/cometchat-skills/main/skills/cometchat/SKILL.md | head -n 12
curl -sL https://raw.githubusercontent.com/cometchat/cometchat-skills/main/skills/cometchat-a11y/SKILL.md | head -n 12
```

All three URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cometchat | Pass | Pass | Warn |
| cometchat-a11y | Pass | Pass | Pass |
| cometchat-i18n | Pass | Pass | Pass |

The cometchat dispatcher carries a Snyk Warn; the a11y and i18n skills pass all three scanners. Only 3 of 96 listings carry a sampled verdict, and the MCP server can act on a signed-in CometChat account, so review its requested actions before approving.

## Limitations

- Snapshot data, verified December 7, 2026: 2,297 combined installs across 96 indexed listings; 184 GitHub stars; MIT license; last pushed 2026-11-13. Counts drift over time.
- The install index outruns the tree: the family-agnostic names and v4 React glue names in the top rows have no matching directories in the current v5 tree (see What It Provides).
- Only 3 of 96 listings carry a skills.sh security verdict; the other 93 are unscanned.
- The indexed descriptions cover only the cometchat, cometchat-a11y and cometchat-i18n skills; the rest are described from the README's per-family skill taxonomy.
- The MCP server is the primary docs path; without it the skills fall back to slower web fetching that can miss pages.

## Related

- [Assistant UI Skills - AI Chat Interface Dev Suite Setup](/hermes/skills/catalog/assistant-ui-skills-setup)
- [HeroUI Skills - React & React Native UI Component Setup](/hermes/skills/catalog/heroui-skills-setup)
- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- After install, say "add chat to my app"; the dispatcher asks about framework, intent, placement and credentials before writing code.
- Connect the CometChat MCP (npx @cometchat/skills doctor) so the skills read current docs instead of falling back to web scraping.
- Use --family to force a platform from a monorepo root, or to add headless SDK skills alongside a UI Kit.
- Expect a cometchat-migration branch and a COMETCHAT_MIGRATION.md report when running a Sendbird, GetStream or Twilio migration.
- Treat the family-agnostic index names as v4-era listings; the v5 tree ships those concepts per family.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
