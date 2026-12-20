---
title: "Contentsquare Agents - Analytics SDK Skills Setup"
description: "contentsquare/agents: 0.3K combined installs across 6 listings; official Contentsquare skills for SDK integration and web tag installation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/contentsquare-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "analytics", "sdk", "mobile", "web tracking"]
---

# Contentsquare Agents - Setup Guide

**Source:** [contentsquare/agents](https://www.skills.sh/contentsquare/agents) via skills.sh - 0.3K combined installs across 6 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-12-15, skills at `skills/<name>/SKILL.md` with plugin marketplaces under `.claude-plugin/`, `.cursor-plugin/` and `.agents/plugins/` (107 files).
**Category:** Analytics and experience SDK integration
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 13 Pass, 1 Warn, 4 Fail.

Official Contentsquare artifacts for AI coding assistants (GitHub Copilot, Cursor, Claude Code, or any compatible tool). The repository ships plugin marketplaces, plugins that bundle skills and MCP servers, and standalone skills distributed through skills.sh, so an agent can handle Contentsquare configuration and analysis from the editor.

The six indexed skills cover web tag installation plus the Android, iOS, React Native and Flutter SDKs, and a helper for detecting transparent overlays on Android. A separate MCP plugin (at `https://api.contentsquare.com/mcp`) lets an agent query analytics data such as journeys, funnels and error impact in natural language.

## Installation

For Claude Code, add the marketplace and install only the plugin matching your stack:

```text
/plugin marketplace add ContentSquare/agents
/plugin install contentsquare-web@contentsquare
```

For GitHub Copilot CLI:

```text
copilot plugin marketplace add ContentSquare/agents
copilot plugin install contentsquare-web@contentsquare
```

For Codex:

```text
codex plugin marketplace add ContentSquare/agents
codex plugin add contentsquare@contentsquare
```

For standalone skills through skills.sh:

```bash
npx skills add contentsquare/agents
```

The MCP server for analytics querying is at `https://api.contentsquare.com/mcp`; your agent handles the OAuth flow on first use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| contentsquare-web-tag-install | 90 | Install and verify the Contentsquare tracking tag in web projects. |
| contentsquare-react-native-sdk | 61 | Integrate the Contentsquare React Native SDK (Session Replay, tracking). |
| contentsquare-android-sdk | 59 | Integrate the Contentsquare Android SDK (CSQ) with a healthcheck-first flow. |
| contentsquare-flutter-sdk | 57 | Integrate the Contentsquare Flutter SDK (CSQ). |
| contentsquare-ios-sdk | 56 | Integrate the Contentsquare iOS SDK (CSQ 1.11.x). |
| contentsquare-android-transparent-overlays | 3 | Detect and exclude transparent overlays from Android interaction tracking. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Analytics and session-replay SDKs are fiddly to integrate: masking, consent, screen tracking, migrations between API generations, and platform-specific gotchas are all easy to get wrong by hand. These skills encode those rules per platform, and every SDK skill starts with a mandatory project healthcheck so integration begins from a known-good data source. The web skill even drives its own verification through `npx @contentsquare/wizard verify`, which runs an embedded Playwright browser, so no separate browser-automation MCP is needed. For a builder, the repository layout is a clean model: one authored skill source, generated plugin copies kept in sync by CI, and marketplace catalogs for Claude Code, Copilot and Cursor.

## Usage

| You say | What happens |
|---|---|
| "Add Contentsquare to my website using tag ID 81c677ba742d7" | Uses contentsquare-web-tag-install to add and verify the tag. |
| "Integrate the Contentsquare Android SDK" | Runs the Android skill after a mandatory project healthcheck. |
| "Migrate our Flutter app to the CSQ API" | Uses contentsquare-flutter-sdk for the v3.x to v4.x migration. |
| "What are the top pages by sessions with errors?" | Queries the MCP server for analytics data in natural language. |
| "Find transparent overlays on this screen" | Uses contentsquare-android-transparent-overlays to detect and exclude them. |

## Verification

Confirm two representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ContentSquare/agents/main/skills/contentsquare-web-tag-install/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ContentSquare/agents/main/skills/contentsquare-android-sdk/SKILL.md | head -12
```

After installing, prompt your agent "Which skills are available for you to use?" to confirm discovery.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| contentsquare-web-tag-install | Pass | Pass | Fail |
| contentsquare-react-native-sdk | Pass | Pass | Pass |
| contentsquare-android-sdk | Pass | Pass | Fail |
| contentsquare-flutter-sdk | Pass | Pass | Fail |
| contentsquare-ios-sdk | Pass | Pass | Fail |
| contentsquare-android-transparent-overlays | Pass | Pass | Warn |

The sample covers 6 of 6 indexed listings. All six carry Pass on the Gen Agent Trust Hub and Socket; four carry a Snyk Fail (contentsquare-web-tag-install, contentsquare-android-sdk, contentsquare-flutter-sdk, contentsquare-ios-sdk) and one a Snyk Warn (contentsquare-android-transparent-overlays).

## Limitations

- Snapshot data, verified 2026-12-20: 326 combined installs across 6 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-12-15. Counts drift over time.
- The repository has no LICENSE file.
- Four of six skills carry a Snyk Fail; review before production use.
- The skills.sh index spells the React Native listing contentsquare-react-native-sdk while the repo directory is skills/contentsquare-reactnative-sdk.
- Contentsquare is not responsible for how your agent interprets or applies these instructions.

## Related

- [Mobile App Design Standards - iOS and Android UI Setup](/hermes/skills/catalog/awesome-skills-mobile-app-design-setup)
- [Stream Agent Skills - Chat, Feeds and Video SDK](/hermes/skills/catalog/getstream-agent-skills-setup)
- [Apple Design Skill - HIG Review Across Frameworks](/hermes/skills/catalog/apple-design-skill-setup)
- [Expo Skills - React Native App Development Suite](/hermes/skills/catalog/expo-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugin matching your stack; you do not need all of them.
- For web, verify with `npx @contentsquare/wizard verify` after tag install.
- Every SDK skill starts with a project healthcheck; have your data source IDs ready.
- Use the MCP plugin to query analytics without leaving the editor.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
