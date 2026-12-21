---
title: "Altitude Skills - Learn to Code by Building Setup"
description: "jasonku09/altitude-skills: 1.0K combined installs across 7 listings; agent skills that turn a coding agent into a learn-by-building tutor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jasonku09-altitude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "education", "tutoring", "learning", "plugin"]
---

# Altitude Skills - Setup Guide

**Source:** [jasonku09/altitude-skills](https://www.skills.sh/jasonku09/altitude-skills) via skills.sh - 1.0K combined installs across 7 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 29 stars, MIT license, `main` branch, last pushed 2026-10-21, 7 skills at `skills/<name>/SKILL.md` plus plugin manifests for Claude Code, Codex, Cursor and Copilot and a `hooks/` directory (105 files).
**Category:** Learn-to-code tutoring / educational agent skills
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 20 Pass, 1 Warn, 0 Fail.

Altitude is a set of agent skills that turn an AI coding agent into a tutor instead of a ghostwriter. The core idea is learn-to-code-by-building: pick or adopt a real project, plan it locally, then build it one small, fully understood step at a time, with the learner writing every line they are being taught. A subscription adds a server-planned journey, a learning map, scheduled reviews and progression gates; the standalone method works free with all state kept in plain markdown under a `learning/` folder.

The seven skills form a loop: `/start-project` (or `/adopt-project` for an existing codebase), then `/plan-journey`, then `/next-lesson` over and over. `/begin`, `/connect` and `/status` manage the optional Altitude subscription and its pairing. The repo also ships native plugins for Claude Code, Codex, Cursor and GitHub Copilot, plus session hooks that stay dormant outside bound journey projects.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add jasonku09/altitude-skills
```

The recommended route is the plugin, which updates with the repo. Start Claude Code, then inside that session run:

```text
/plugin marketplace add jasonku09/altitude-skills
/plugin install altitude@altitude
```

When the install asks where to put the plugin, choose the user scope (the "for yourself, across all projects" option). In Codex, run both lines in your terminal:

```bash
codex plugin marketplace add jasonku09/altitude-skills
codex plugin add altitude@altitude
```

For the free standalone method only, you can copy the skills directly:

```bash
git clone https://github.com/jasonku09/altitude-skills.git
cp -r altitude-skills/skills/* ~/.claude/skills/
```

That copies the skills and nothing else: no session hooks and no auto-update. With an Altitude subscription, install the plugin instead, since the hooks capture session evidence and the copied route has no `/altitude:` commands to connect or begin with.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| start-project | 172 | Kick off a learn-to-code-by-building project: interview for an idea, define an MVP, map the trunk. |
| next-lesson | 172 | Execute the next task of a free local or server-planned learning project. |
| adopt-project | 171 | Adopt an existing project into the learning method with honest triage and a file map. |
| plan-journey | 169 | Turn a scoped learning project into a sectioned build plan with understanding checks. |
| begin | 105 | Begin a server-planned Altitude journey and bind it to a local workshop. |
| status | 102 | Show local Altitude connection, binding, journey, queue and session status. |
| connect | 101 | Connect the coding agent to the user's Altitude account via device pairing. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The pedagogy is the product. Altitude inverts the usual agent relationship: the learner writes every line being taught, new concepts get drilled in a scratch file before they touch the project, and the tutor reviews only what has already been learned. The README's ground rule is explicit: never ship a single line of code you cannot explain.

For a builder shipping an agent that teaches or onboards people, this is a ready-made pattern. The state model is simple and auditable: everything lives in plain markdown under `learning/` (project, plan, knowledge-graph, file-map, scratch), so a free install is fully self-contained and inspectable.

The session-hook design is also worth studying: hooks stay fully dormant unless you are inside a project bound to a subscribed journey, and gates fail open so a crashed hook never blocks work. That is a careful, defensive integration you can copy for any optional background instrumentation.

## Usage

| You say | What happens |
|---|---|
| "Help me pick a project to learn with" | `/start-project` interviews you for an idea sized to your experience and maps the trunk. |
| "AI built this and I don't understand it" | `/adopt-project` triages the codebase and writes a plan that reclaims it piece by piece. |
| "Plan my learning project" | `/plan-journey` walks every design decision and seeds your knowledge graph. |
| "Next lesson" | `/next-lesson` runs one small task and reviews only what you have learned. |
| "Connect my Altitude account" | `/connect` runs the device pairing flow. |
| "Where am I in this journey?" | `/status` reports connection, binding, journey, queue and session state. |
| "I'm stuck" | Say "hint" and the tutor gives one rung at a time, never the unasked answer. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jasonku09/altitude-skills/main/skills/start-project/SKILL.md | head -12
```

After a plugin install, run `/plugin` in the terminal app and confirm `altitude` is listed under Installed. The README notes `/plugin` exists only in the terminal app; the VS Code and JetBrains extensions have their own graphical plugins manager.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| start-project | Pass | Pass | Pass |
| next-lesson | Pass | Pass | Pass |
| adopt-project | Pass | Pass | Pass |
| plan-journey | Pass | Pass | Pass |
| begin | Pass | Pass | Pass |
| status | Pass | Pass | Pass |
| connect | Pass | Warn | Pass |

The sample covers 7 of 7 indexed listings. Every skill passes the Gen Agent Trust Hub and Snyk; `connect` carries a single Socket Warn and the other six pass all three scanners. The plugin also bundles session hooks that capture evidence and run gates for bound journey projects; they are documented to fail open and stay dormant outside bound projects.

## Limitations

- Snapshot data, verified 2026-12-21: 992 combined installs across 7 indexed listings; 29 GitHub stars; MIT license; last pushed 2026-10-21. Counts drift over time.
- The README carries no `npx skills` install line; the documented routes are a plugin marketplace add and a direct copy of `skills/` for the free standalone method.
- The free method has no scheduling loop: a local skill cannot start a session on its own, so the learner must drive each sitting.
- A copied `skills/` install has no session hooks and no `/altitude:` commands; with a subscription the plugin is required or the learning map never fills.
- The plugin's recorded source trials cover macOS desktop/terminal and an Ubuntu terminal lesson; the README does not establish every platform or model.

## Related

- [Brag - Launch Video Skill for Agents](/hermes/skills/catalog/brag-launch-video-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)
- [Plannotator - Plan and Review Workspace Setup](/hermes/skills/catalog/plannotator-setup)
- [PMA Skills - Project Lifecycle and Code Review Setup](/hermes/skills/catalog/zzci-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Choose the user scope when the plugin asks where to install, so it follows you into the new project folder a journey creates.
- Run `/adopt-project` for any AI-written codebase you cannot fully explain; it replaces both `/start-project` and `/plan-journey`.
- Keep to one lesson per sitting; the gap between sessions is where memory consolidates and the next review quiz tests exactly that.
- In Codex, answer "Trust all and continue" to the one-time hooks prompt, since the hooks keep the local journey copy fresh outside the sandbox.
- Read the `learning/` files anytime but let the lessons write them; graph statuses move only on demonstrated evidence.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
