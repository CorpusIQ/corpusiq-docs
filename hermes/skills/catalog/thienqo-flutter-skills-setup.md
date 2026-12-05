---
title: "Flutter Skills - Complete Flutter and Dart Delivery Setup"
description: "thienqo/flutter-skills: 5,097 combined installs across 41 indexed listings - focused Flutter and Dart skills for complete app delivery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thienqo-flutter-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "dart", "mobile development"]
---

# Flutter Skills - Setup Guide

**Source:** [thienqo/flutter-skills](https://www.skills.sh/thienqo/flutter-skills) via skills.sh - 5,097 combined installs across 41 indexed listings; first seen 2026-12-04 (Dec 4, 2026 evening sweep)

**GitHub:** [thienqo/flutter-skills](https://github.com/thienqo/flutter-skills), 21 stars, BSD-3-Clause license, branch main, last pushed 2026-11-21, not archived. 41 skills under `skills/<name>/SKILL.md`, each with a `references/` directory and a shared behavioral eval suite under `.github/evals/`.

**Category:** Flutter and Dart engineering skills

**Quality Tier:** 🟡 Yellow. 12 of 41 skills sampled: 35 Pass, 1 Warn, 0 Fail verdicts across the three scanners. Snyk returned a Warn on flutter-platform-integration.

thienqo/flutter-skills is a focused collection of 41 Flutter and Dart agent skills, built from real-world projects. Each skill is a plain Markdown SKILL.md with a description, when-to-use guidance, quick patterns, and a `references/` directory for deeper material. The set covers UI design and patterns, animation, navigation, networking, persistence, state management, security, performance, accessibility, platform integration, testing, and release delivery.

This is a different collection from zakariaf/flutter-skills, which has its own page on this site. thienqo's set pairs every skill with a behavioral evaluation case under `.github/evals/`, so routing and behavior are exercised by the repository's own test matrix rather than only asserted in prose.

## Installation

```bash
# Add all skills from this repository (skills.sh form)
npx skills add thienqo/flutter-skills

# The repository's own interactive installer
npx @thiennc/flutter-skills

# Or install a preset and manage lifecycle
npx @thiennc/flutter-skills --preset core     # Core workflow: Dart 3, architecture, state, testing
npx @thiennc/flutter-skills --preset auto     # Auto-detect packages from pubspec.yaml + core
npx @thiennc/flutter-skills presets           # List all presets (core, ui, data, ship, platform, full)
npx @thiennc/flutter-skills status            # Check installed versions
npx @thiennc/flutter-skills update            # Update installed skills
npx @thiennc/flutter-skills remove --all      # Uninstall the skills this package installed
```

Codex and Claude Code can install it as a plugin instead:

```text
codex plugin marketplace add thienqo/flutter-skills
codex plugin add flutter-skills@flutter-skills
```

```text
/plugin marketplace add thienqo/flutter-skills
/plugin install thienqo-flutter-skills@flutter-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flutter-ui-design | 259 | Design or visually transform interfaces with art direction, tokens, complete states, and rendered proof. |
| flutter-performance | 200 | Profile and improve runtime performance with profile-mode evidence, DevTools, frame analysis, and app-size tools. |
| flutter-responsive-layout | 192 | Build adaptive layouts across devices, breakpoints, constraints, overlap, and input modes. |
| flutter-ui-patterns | 171 | Build and refactor widgets, forms with async validation, previews, and UI state boundaries. |
| flutter-animation | 167 | Implement or diagnose motion: implicit, explicit, route, Hero, and physics-based animations. |
| flutter-security | 166 | Threat-model, audit, and harden apps against authorization, secrets, storage, and WebView risks. |
| flutter-navigation | 163 | Implement routing, deep links, back-stack behavior, nested navigation, and restoration. |
| flutter-persistence | 158 | Design on-device persistence, caching, schema migrations, and offline sync. |
| flutter-networking | 153 | Build remote data and transport boundaries across HTTP, GraphQL, WebSocket, and SSE. |
| flutter-accessibility | 147 | Build or audit accessibility: semantics, screen readers, focus, contrast, and target size. |
| flutter-platform-integration | 143 | Implement platform channels, Pigeon APIs, FFI, native plugins, and add-to-app boundaries. |
| flutter-observability | 140 | Design production observability: logs, error capture, breadcrumbs, traces, and privacy controls. |

This table lists the 12 skills skills.sh sampled for security, which are also the highest-installed. The remaining 29 indexed listings range from 19 to 139 installs and cover Dart language and concurrency, architecture, state management, localization, testing, CI/CD, media, payments, location, and release delivery.

## Why This Matters for Hermes Agents

A Hermes agent maintaining or building a Flutter app gets a per-concern playbook that loads only when a task matches, so the context cost is bounded. Each SKILL.md routes related concerns to their specialists (sign-in semantics go to flutter-authentication, local storage ownership to flutter-persistence), which keeps any one skill from overreaching. The behavioral eval cases under `.github/evals/` are a credibility signal: the repository encodes expected behavior and skill routing as tests, so the skills' claims are exercised rather than asserted. Installation is a single npx command, and verification is a curl of a raw SKILL.md at the pinned branch.

## Usage

| You say | What happens |
|---|---|
| "Build a screen that adapts from phone to tablet" | flutter-responsive-layout applies constraint and breakpoint rules, paired with flutter-accessibility for text scaling. |
| "Add sign-in with OAuth redirects" | flutter-authentication handles OAuth/OIDC, sessions, and passkeys; remote transport stays with flutter-networking. |
| "Profile this list for jank" | flutter-performance drives profile-mode measurement with DevTools and frame analysis. |
| "Review this form for double submits" | flutter-ui-patterns applies stale-safe async validation and duplicate-submit handling. |
| "Wire a native plugin into this app" | flutter-platform-integration covers Pigeon APIs, FFI, and platform channels. |
| "Ship a release build" | flutter-build-release handles flavors, obfuscation, and symbols. |

## Verification

```bash
npx skills add thienqo/flutter-skills

curl -s https://raw.githubusercontent.com/thienqo/flutter-skills/main/skills/flutter-ui-design/SKILL.md | head -n 5
curl -s -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/thienqo/flutter-skills/main/skills/flutter-performance/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-04) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flutter-ui-design | Pass | Pass | Pass |
| flutter-performance | Pass | Pass | Pass |
| flutter-responsive-layout | Pass | Pass | Pass |
| flutter-ui-patterns | Pass | Pass | Pass |
| flutter-animation | Pass | Pass | Pass |
| flutter-security | Pass | Pass | Pass |
| flutter-navigation | Pass | Pass | Pass |
| flutter-persistence | Pass | Pass | Pass |
| flutter-networking | Pass | Pass | Pass |
| flutter-accessibility | Pass | Pass | Pass |
| flutter-platform-integration | Pass | Pass | Warn |
| flutter-observability | Pass | Pass | Pass |

Of the 36 sampled cells, 35 are Pass and 1 is Warn, so review flutter-platform-integration's Snyk verdict before relying on it in production.

## Limitations

- Snapshot data, verified 2026-12-04: 5,097 combined installs across 41 indexed listings; 21 GitHub stars; BSD-3-Clause license; last pushed 2026-11-21. Counts drift over time.
- The install counts in the table sit within a 119-install spread (140 to 259); the collection installs as one unit, so flat counts are expected rather than a quality signal.
- Only 12 of 41 skills are sampled for security on skills.sh; the other 29 have no published verdicts here.
- flutter-platform-integration carries a Snyk Warn in the sampled verdicts, so give it more review than the rest of the suite before production use.
- Skills are guidance playbooks, not a code generator: each ships rules and when-to-use guidance an agent must still apply correctly.

## Related

- [Flutter Skills - Reusable Flutter Engineering Skills Setup](/hermes/skills/catalog/flutter-skills-setup) - the zakariaf/flutter-skills collection, a separate publisher.
- [Flutter Agent Plugins - Official Flutter Skills Setup](/hermes/skills/catalog/flutter-agent-plugins-setup) - the official Flutter team's 86-skill set.
- [Flutter AI Rules - Dart and Firebase Setup](/hermes/skills/catalog/flutter-ai-rules-setup) - a documentation-derived Flutter and Dart collection.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install with `--preset core` first to pull the Dart 3, architecture, state, and testing core before adding the rest.
- Run the repository's eval matrix (`.github/scripts/run_behavior_evals.py`) to see which skills route correctly before trusting routing claims.
- Use `npx @thiennc/flutter-skills status` to check installed versions and `update` to refresh them.
- The flutter-ui-design skill is the visual front door; route widget mechanics and responsive work to their dedicated skills.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
