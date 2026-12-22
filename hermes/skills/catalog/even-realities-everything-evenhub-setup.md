---
title: "Everything EvenHub Skills - G2 Smart Glasses Dev Setup"
description: "even-realities/everything-evenhub: 1.9K combined installs across 15 listings; skills for building Even Realities G2 smart glasses apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/even-realities-everything-evenhub-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "smart glasses", "sdk", "hardware"]
---

# Everything EvenHub Skills - Setup Guide

**Source:** [even-realities/everything-evenhub](https://www.skills.sh/even-realities/everything-evenhub) via skills.sh - 1.9K combined installs across 15 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 87 stars, MIT license, `main` branch, last pushed 2026-12-09, 15 skills under `plugins/everything-evenhub/skills/<name>/SKILL.md` plus a top-level `harness/SKILL.md` test kit (61 files).
**Category:** Smart glasses / hardware app development
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 38 Pass, 6 Warn, 1 Fail.

Everything EvenHub is an AI coding agent skill set for Even Realities G2 smart glasses app development. Its 15 skills cover the full lifecycle, from project scaffolding to UI composition, input handling, device features, simulation testing, font measurement, SDK and CLI reference lookups, Widgets and notifications. It works with Claude Code and Codex CLI.

An Even Hub app includes a Plugin experience and an optional Widget experience. The Simulator previews only the Plugin experience; Widgets use phone preview, and notifications require an installed build. Each skill ships a harness test that dispatches an implementer subagent and then a verifier subagent to confirm the skill produces correct output.

## Installation

The README installs via the plugin marketplaces, not a skills CLI line. Claude Code:

```text
/plugin marketplace add even-realities/everything-evenhub
/plugin install everything-evenhub@everything-evenhub
```

Codex CLI, from a terminal outside Codex:

```bash
codex plugin marketplace add even-realities/everything-evenhub
```

Then restart Codex and open the plugin browser with `/plugins`, select the `everything-evenhub` marketplace and install. The skills.sh listing command is `npx skills add even-realities/everything-evenhub`; the README carries none. Node.js v18 or later is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| glasses-ui | 156 | Build glasses display UI: text containers, lists, images, page lifecycle and layout on the 576x288 canvas. |
| sdk-reference | 152 | Look up Even Hub SDK methods, types, interfaces, enums and event models. |
| quickstart | 152 | Scaffold a new G2 app from scratch with Vite, TypeScript, SDK, simulator and CLI. |
| build-and-deploy | 152 | Package, build, pack into .ehpk, upload and promote an Even Hub app to the beta channel. |
| device-features | 151 | Use G2 hardware: microphone audio, IMU motion, location, album picker, device info and storage. |
| design-guidelines | 151 | Apply G2 display constraints, layout patterns, icon design and Unicode guidance. |
| cli-reference | 151 | Reference the Even Hub CLI: login, init, pack, qr, create, upload, update, promote and testers. |
| background-state | 150 | Persist plugin state across background/foreground transitions with setBackgroundState and onBackgroundRestore. |
| font-measurement | 149 | Predict text layout dimensions with pixel accuracy matching the LVGL rendering engine. |
| test-with-simulator | 148 | Launch, configure, debug and screenshot apps in the desktop simulator. |
| simulator-automation | 148 | Drive the simulator over its HTTP API: input, screenshots and console logs. |
| handle-input | 148 | Handle touchpad gestures, ring input, tap then long press, contextual menus and event routing. |
| harness | 24 | Run harness tests to verify a skill produces correct output via implementer and verifier subagents. |
| template | 23 | Scaffold from a curated starter template, flag-driven with minimal, asr, image and text-heavy. |
| notifications | 3 | Add optional notifications with independent POST polling and receivedIds acknowledgment. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Everything EvenHub shows how to wrap a hardware SDK as a set of small, single-purpose skills. Reference skills (sdk-reference, cli-reference, design-guidelines) stay read-only lookup tables, while implementation skills (glasses-ui, handle-input, device-features) carry the "how to build" guidance. That split keeps each skill short and lets an agent load only the reference it needs.

The harness is the notable piece: every skill ships a test case and a checklist, and the harness skill dispatches an implementer subagent followed by a verifier subagent to confirm the skill actually produces correct output. That is a concrete, reusable pattern for testing skills as artifacts, not just reading them. For teams shipping agent skills against any SDK, the per-skill case-plus-checklist structure is worth copying.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a new glasses app" | quickstart builds a blank Vite + TypeScript + SDK project, or template picks a starter. |
| "Show a 3-item menu with a title bar" | glasses-ui composes text containers, lists and images on the 576x288 canvas. |
| "Single press cycles screens, double press exits" | handle-input wires touchpad gestures and event routing. |
| "Toggle microphone recording on click" | device-features uses audio capture, IMU and device info. |
| "Size a text container for a long paragraph" | font-measurement predicts pixel-accurate layout matching the LVGL engine. |
| "Debug my app with a glow effect" | test-with-simulator launches and configures the desktop simulator. |
| "Package and promote to beta" | build-and-deploy validates app.json, packs into .ehpk and uploads the build. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/even-realities/everything-evenhub/main/plugins/everything-evenhub/skills/quickstart/SKILL.md | head -12
```

After installing, verify the plugin is present and run a harness test:

```text
/plugin marketplace update everything-evenhub
/harness quickstart
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| glasses-ui | Pass | Pass | Pass |
| sdk-reference | Pass | Pass | Pass |
| quickstart | Pass | Pass | Warn |
| build-and-deploy | Pass | Pass | Warn |
| device-features | Pass | Pass | Pass |
| design-guidelines | Pass | Pass | Warn |
| cli-reference | Pass | Pass | Fail |
| background-state | Pass | Pass | Pass |
| font-measurement | Pass | Pass | Pass |
| test-with-simulator | Pass | Pass | Warn |
| simulator-automation | Pass | Pass | Warn |
| handle-input | Pass | Pass | Pass |
| harness | Pass | Pass | Pass |
| template | Pass | Pass | Pass |
| notifications | Pass | Pass | Warn |

The sample covers all 15 indexed listings: 38 Pass, 6 Warn and 1 Fail. The single Fail is on `cli-reference` under Snyk; all 15 carry a Pass on both the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-21: 1,858 combined installs across 15 indexed listings; 87 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The tree also ships a `widgets` skill (declarative Cards and Widget preview) that skills.sh has not indexed, so it has no install count or verdicts.
- `harness` lives at the repo root rather than under the plugin skills folder, and its tests depend on Claude Code subagent dispatch.
- The skills target Even Realities G2 hardware specifically; they are not general-purpose, and the Simulator previews only the Plugin experience.
- Only 15 of the tree's 16 skill files are indexed; `cli-reference` carries a Snyk Fail worth reviewing before production use.

## Related

- [Apifox CLI Skills - API Design and Test Automation Setup](/hermes/skills/catalog/apifox-cli-skills-setup)
- [UiPath Skills - RPA and Agent Automation Setup](/hermes/skills/catalog/uipath-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Agentforce ADLC Skills - Build, Test and Observe Agents](/hermes/skills/catalog/salesforceairesearch-agentforce-adlc-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke skills with a prefix: `/quickstart my-app` in Claude Code, `$quickstart my-app` in Codex.
- Use `template --asr`, `--image`, `--text-heavy` or `--minimal` to start from the closest starter instead of a blank Vite project.
- Run `test-with-simulator` before physical glasses; the simulator is free and catches most layout and interaction issues.
- Load reference skills (sdk-reference, cli-reference) only when you hit an unknown API or flag; keep the implementation skills for the build.
- Run `/harness <skill>` after writing a new skill to verify it produces correct output end to end.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
