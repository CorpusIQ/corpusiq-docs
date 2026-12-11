---
title: "VGV AI Flutter Plugin - Flutter and Dart Skills Setup"
description: "verygoodopensource/vgv-ai-flutter-plugin: 1.7K combined installs across 29 listings; best-practice Flutter and Dart skills from Very Good Ventures."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vgv-ai-flutter-plugin-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "dart", "very good ventures", "claude code"]
---

# VGV AI Flutter Plugin - Setup Guide

**Source:** [verygoodopensource/vgv-ai-flutter-plugin](https://www.skills.sh/verygoodopensource/vgv-ai-flutter-plugin) via skills.sh - 1.7K combined installs across 29 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [verygoodopensource/vgv-ai-flutter-plugin](https://github.com/verygoodopensource/vgv-ai-flutter-plugin), 187 stars, MIT, branch main, last pushed 2026-12-08, not archived. Skills live under plugin/skills/<name>/SKILL.md (15 skill directories) inside a Claude Code plugin that also ships a reviewer agent, git hooks, an MCP config, and a large evals suite.

**Category:** Best-practice Flutter and Dart development skills from Very Good Ventures, packaged as a Claude Code plugin.

**Quality Tier:** 🟠 Community. 10 of 29 listings sampled; Gen Agent Trust Hub and Socket both Pass on all 10, Snyk reports 9 Pass and 1 Fail (material-theming); MIT licensed and actively maintained.

Very Good Ventures is the consultancy behind much of the modern Flutter ecosystem, and this plugin packages its engineering playbook as skills a coding agent will actually fire. The set covers the core of a production Flutter app: Material 3 theming, accessibility against WCAG 2.2, animations, static security, Bloc state management, navigation with GoRouter, testing, layered architecture, and more. Each skill is scoped tightly, stating both when it fires and when it stays out of plain Dart work.

What separates this from a loose bundle of style guides is the evals suite: hundreds of graded cases that prove each skill fires on the right trigger and produces the expected behavior. That is a stronger correctness signal than most community skills can claim, and it is why the plugin reads more like a maintained product than a personal config dump.

## Installation

The upstream README documents the plugin layout rather than a skills.sh install command, so install through the skills.sh registry:

```bash
npx skills add verygoodopensource/vgv-ai-flutter-plugin
```

The plugin itself loads from its `plugin/` folder, which contains the skills, a reviewer agent, hooks, and an MCP config.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| material-theming | 152 | Creating, modifying, or reviewing Material 3 theming: ThemeData, ColorScheme, TextTheme, component themes, spacing, and light/dark mode. |
| accessibility | 150 | Auditing or remediating Flutter widgets against WCAG 2.2 levels A, AA, and AAA across iOS, Android, Web, macOS, Windows, and Linux. |
| animations | 133 | Flutter animations via the built-in framework: implicit and explicit animations, page transitions, and Material 3 motion tokens. |
| static-security | 121 | Static security review of Flutter and Dart code: hardcoded secrets, insecure storage, unsafe network calls, and vulnerable dependencies. |
| bloc | 117 | Bloc state management best practices: Cubit versus Bloc, sealed events and states, and the Page/View split with BlocProvider. |

The remaining 24 skills hold between 9 and 109 installs each and are not tabled here; they span testing (109), navigation (83), internationalization (78), layered-architecture (77), green-gate (75), and the vgv-prefixed mirror listings.

## Why This Matters for Hermes Agents

The value of this suite is concreteness: the skills name real APIs and refuse real anti-patterns instead of offering generic advice. material-theming treats ThemeData as the single source of truth and flags any hardcoded color or inline TextStyle; accessibility names WCAG criteria and covers six platforms; static-security refuses the insecure change, not just reviews it. Because each skill also declares its negative space, the agent stops offering irrelevant guidance on plain Dart work, which is a common failure of broad knowledge packs. The evals suite is the real differentiator: it proves each skill fires and behaves as documented, giving a builder confidence the guidance will actually surface. For a team shipping Flutter with a coding agent, this is close to a drop-in quality layer for theming, state, testing, navigation, and security, with one Snyk Fail on material-theming to review before production.

## Usage

| You say | What happens |
|---|---|
| Set up a Material 3 theme for this app | The material-theming skill centralizes colors, typography, and component styles in ThemeData. |
| Audit this screen for accessibility | The accessibility skill checks WCAG 2.2 conformance and suggests semantics and contrast fixes. |
| Add a page transition to this route | The animations skill applies implicit or explicit animation patterns and motion tokens. |
| Is this code safe to ship | The static-security skill reviews secrets, storage, network calls, and dependencies. |
| Add a feature with Bloc state | The bloc skill applies Cubit/Bloc selection, sealed states, and the Page/View split. |
| Bring this package fully green | The green-gate skill runs the analyze, format, test, and coverage loop until clean. |
| Add a route with go_router | The navigation skill writes type-safe routes, redirects, and deep links. |

## Verification

```bash
npx skills add verygoodopensource/vgv-ai-flutter-plugin
curl -sL https://raw.githubusercontent.com/verygoodopensource/vgv-ai-flutter-plugin/main/plugin/skills/material-theming/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). The 15 skill directories live under `plugin/skills/` in the repository, each with its own SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| material-theming | Pass | Pass | Fail |
| accessibility | Pass | Pass | Pass |
| animations | Pass | Pass | Pass |
| static-security | Pass | Pass | Pass |
| bloc | Pass | Pass | Pass |
| testing | Pass | Pass | Pass |
| navigation | Pass | Pass | Pass |
| internationalization | Pass | Pass | Pass |
| layered-architecture | Pass | Pass | Pass |
| green-gate | Pass | Pass | Pass |

10 of 29 listings were sampled; all 10 carry real verdicts. The single Fail is material-theming on Snyk; the other 9 are Pass on all three services.

## Limitations

- Snapshot data, verified December 11, 2026: 1,674 combined installs across 29 indexed listings; 187 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- The upstream README documents the plugin layout but not a skills.sh install command, so the generic `npx skills add` path is shown here; the plugin also installs as a Claude Code plugin from its `plugin/` folder.
- material-theming carries a Snyk Fail; review that report before relying on the skill in production.
- Only 10 of 29 listings were sampled for security verdicts; the other 19 are unverified.
- The suite targets Flutter and Dart specifically; non-Flutter projects will find most skills inert.
- The 14 vgv-prefixed listings mirror the base skills rather than adding new directories, so the table covers the base skills the tree actually ships.

## Related

- [Flutter Skills - Complete Flutter and Dart Delivery Setup](/hermes/skills/catalog/thienqo-flutter-skills-setup/)
- [Flutter Claude Skills - Testing and Security Setup](/hermes/skills/catalog/harishwarrior-flutter-claude-skills-setup/)
- [Dart Language Skills Setup Guide for Hermes Agents](/hermes/skills/catalog/dart-lang-skills-setup/)
- [Flutter and Dart Skills - Architecture and Testing](/hermes/skills/catalog/dhruvanbhalara-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with material-theming and static-security; they deliver the highest-value conventions and cover most code an agent writes.
- Audit material-theming (the one Snyk Fail) before relying on it in a production pipeline.
- Lean on the green-gate skill as your definition of done: it drives the package through analyze, format, test, and coverage until clean.
- Keep the vgv-prefixed mirror listings in mind when browsing skills.sh; they point at the same base skills in the tree.
- If you run Claude Code, install the full plugin rather than single skills to also get the reviewer agent, hooks, and MCP config.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
