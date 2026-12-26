---
title: "Flutter Agent Skills - CTS Flutter Development Setup"
description: "chunkytofustudios/flutter-skills: 0.5K combined installs across 4 listings; Flutter skills for design polish, emulator control and widget preview."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chunkytofustudios-flutter-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "flutter", "dart", "android emulator", "widget preview"]
---

# Flutter Agent Skills - Setup Guide

**Source:** [chunkytofustudios/flutter-skills](https://www.skills.sh/chunkytofustudios/flutter-skills) via skills.sh - 0.5K combined installs across 4 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-05-24, skills in `skills/<name>/SKILL.md` with scripts, tests and references, 62 files.
**Category:** Flutter development (design polish, Android emulator control, widget preview, stacktrace symbolication)
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 9 Pass, 3 Warn, 0 Fail.

chunkytofustudios/flutter-skills is a small open-source collection of Agent Skills for AI-assisted Flutter development, maintained by Chunky Tofu Studios. Four skills cover the loop a Flutter team runs daily: polishing screens, driving the app on an Android emulator, previewing a single widget in isolation, and de-obfuscating crash stacktraces from Codemagic release builds. The format works in any compatible agent (Claude Code, Codex, Copilot, Cursor and others).

The skills are self-contained directories with bash scripts and bats tests, so they lean on local tooling (adb, the Android emulator, Flutter) rather than a hosted service.

## Installation

Install everything, or one skill by name:

```bash
npx skills add chunkytofustudios/flutter-skills
npx skills add chunkytofustudios/flutter-skills --skill android-emulator
```

Pin a target agent or install globally:

```bash
npx skills add chunkytofustudios/flutter-skills --agent claude-code
npx skills add chunkytofustudios/flutter-skills --global
```

Claude Code users can also install via the plugin marketplace:

```text
/plugin marketplace add chunkytofustudios/flutter-skills
/plugin install android-emulator@chunkytofustudios
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-polish | 182 | Polish Flutter screens for visual hierarchy, typography, color, contrast and section clarity. |
| android-emulator | 152 | Run, debug, screenshot and interact with a Flutter app on an Android emulator via adb. |
| preview-widget | 89 | Preview a single Flutter widget in isolation with the built-in Widget Previewer. |
| symbolize-android-stacktrace | 72 | De-obfuscate a Google Play crash or ANR stacktrace from a Codemagic release build. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Flutter UI work is visual, which is exactly where a text-only agent struggles: it cannot see whether a screen looks right. These skills give the agent eyes and hands. android-emulator boots an AVD, launches `flutter run`, takes screenshots and dumps the accessibility tree, then taps and swipes by label or coordinates, so a Hermes agent can actually drive the app instead of guessing.

design-polish builds on that by locking in the app's existing design tone from a reference screen and iterating with an independent evaluator sub-agent, which turns a vague "make this look better" into a measured pass. preview-widget isolates a single widget so the agent can iterate fast without a full app run, and symbolize-android-stacktrace resolves `pc 0x...` frames to file and line so crashes are debuggable. Together they close the gap between writing Flutter code and verifying what it renders.

## Usage

| You say | What happens |
|---|---|
| "Make the settings screen look better" | Loads design-polish, reads a reference screen, then drives the app and refines the layout. |
| "Show me the home screen on the emulator" | Loads android-emulator, boots an AVD and captures a screenshot. |
| "Preview just the new button in dark mode" | Loads preview-widget and renders the widget in isolation through the Widget Previewer. |
| "What caused this Play Console ANR?" | Loads symbolize-android-stacktrace and resolves frames to file and line. |
| "Tap the login button and check the layout" | Loads android-emulator and taps by label, then dumps the accessibility tree. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/chunkytofustudios/flutter-skills/main/skills/android-emulator/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/chunkytofustudios/flutter-skills/main/skills/design-polish/SKILL.md | head -8
```

After installing, confirm the skill directory landed in the agent's skills folder and that a running emulator or device is reachable before using the emulator skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-polish | Pass | Warn | Pass |
| android-emulator | Pass | Pass | Warn |
| preview-widget | Pass | Pass | Pass |
| symbolize-android-stacktrace | Pass | Pass | Warn |

The sample covers all 4 indexed listings with 9 Pass, 3 Warn and 0 Fail. The three Warn cells land on design-polish (Socket), android-emulator (Snyk) and symbolize-android-stacktrace (Snyk). No Fail verdicts were reported, but the Warn cells mean a quick review before production use is still worthwhile.

## Limitations

- Snapshot data, verified 2026-12-25: 495 combined installs across 4 indexed listings; 6 GitHub stars; MIT; last pushed 2026-05-24. Counts drift over time.
- The suite is small (four skills) and covers only Flutter UI, emulator, preview and stacktrace workflows, not backend or state management work.
- preview-widget requires Flutter 3.35 or newer and skips full-app QA flows.
- symbolize-android-stacktrace only covers Codemagic release builds and skips iOS and dSYM symbolication.
- The README notes the skills do not yet ship regression evals; evals are planned.

## Related

- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)
- [Ckorhonen Claude Skills - Multi-Domain Agent Suite Setup](/hermes/skills/catalog/ckorhonen-claude-skills-setup)
- [Esri Developer Agent Skills - ArcGIS Development Setup](/hermes/skills/catalog/esri-developer-agent-skills-setup)
- [Matt Pocock Agent Workflow Suite - 20-Skill Setup Guide](/hermes/skills/catalog/mattpocock-agent-workflow-suite-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster.
- Keep an emulator or device booted before asking for screenshots or taps.
- Ask for the result, not the skill name; the agent picks the right skill from its description.
- Pair design-polish with android-emulator so the polish loop has real screenshots to judge.
- Run the bundled bats tests to confirm the scripts work in your environment.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
