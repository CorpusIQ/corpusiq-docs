---
title: "Tone.js - Web Audio Skill for Coding Agents Setup"
description: "plyght/tonejs-skill: 0.4K combined installs across 1 listing; expert Tone.js guidance for building interactive music apps in the browser."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/plyght-tonejs-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "web audio", "tone.js", "music"]
---

# Tone.js - Setup Guide

**Source:** [plyght/tonejs-skill](https://www.skills.sh/plyght/tonejs-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 4 stars, no LICENSE file, `master` branch, last pushed 2026-01-23, a single root `SKILL.md` plus README.md, 2 files.
**Category:** Audio / browser music applications (Tone.js Web Audio framework)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Tone.js Skill (plyght/tonejs-skill) is an expert knowledge package for building interactive music applications with the Tone.js Web Audio framework in the browser. It is a single 626-line SKILL.md plus a README, with no shipped code, and it targets Tone.js version 15.4.0.

The skill covers instruments, effects, sample-accurate scheduling, the Transport system and audio routing, with step-by-step workflows, reusable patterns and a quick-reference set of lookup tables. It emphasizes the browser gotchas that break audio apps: autoplay policies, sample-accurate timing versus JavaScript timers, memory cleanup and asset loading states.

## Installation

The README documents a git clone plus a manual copy; it carries no `npx skills add` line. The skills.sh listing command is `npx skills add plyght/tonejs-skill`.

Copy the skill file into your agent's skill directory:

```bash
git clone https://github.com/plyght/tonejs-skill.git
cd tonejs-skill
cp SKILL.md ~/.config/your-agent/skills/tonejs.md
```

There are no runtime dependencies to install; the skill is a knowledge file that an agent loads to gain Tone.js guidance.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tonejs | 375 | Build interactive browser music apps with Tone.js: synthesizers, samplers, effects, scheduling and routing. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Browser audio is full of sharp edges that a general coding model will trip over: the browser requires a user gesture before audio starts, JavaScript timers drift while the Web Audio clock stays sample-accurate, and un-disposed audio nodes leak memory. This skill packages those lessons into a loadable reference.

The emphasis on timing discipline is the transferable core: schedule with the callback's time parameter instead of trusting setTimeout, and wait for asset loading before playback. For any agent building a step sequencer, drum machine or audio-reactive visual, getting that right is the difference between a demo and a broken page.

Because it is a single markdown file with no dependencies, it is the lowest-friction way to give an agent competent Tone.js patterns without wiring in a library or a build step.

## Usage

| You say | What happens |
|---|---|
| "Build a step sequencer with Tone.js" | Loads the skill and applies its sequencer patterns and scheduling rules. |
| "Why does my audio not start until a click?" | The skill explains the autoplay policy and the required user-gesture call. |
| "Add a reverb and delay chain to my synth" | The skill provides effect routing and signal-chain guidance. |
| "Stop my audio nodes leaking memory" | The skill covers disposal patterns to prevent leaks. |
| "Synchronize visuals to the audio playback" | The skill shows how to drive visuals from the Transport and timing callbacks. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/plyght/tonejs-skill/master/SKILL.md | head -20
```

After installing, check the frontmatter with `grep -A 10 "^---" SKILL.md` to confirm the skill name and description, then verify the target Tone.js version (15.4.0) matches the library you load.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tonejs | Pass | Pass | Pass |

The single sampled skill passes all three scanners with no warnings or failures. It is a pure markdown knowledge file with no executable code or dependencies, so the risk surface is minimal, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 375 combined installs across 1 indexed listing; 4 GitHub stars; no LICENSE file; last pushed 2026-01-23. Counts drift over time.
- The README and the SKILL.md frontmatter both label the skill "MIT", but the repository has no LICENSE file; treat licensing as unclear until one is added.
- The skill targets Tone.js 15.4.0 and its patterns may drift as Tone.js evolves.
- The README's clone URL uses a placeholder username and must be replaced with the real repository path.
- This is guidance only: it provides no code, so the agent still needs Tone.js loaded in the browser.

## Related

- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [Clanker Discipline - Agent Coding Discipline Setup](/hermes/skills/catalog/clanker-discipline-setup)
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)
- [dotnet-agent-kit - .NET 10 and C# 14 Agent Skills](/hermes/skills/catalog/dotnet-agent-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the autoplay rule as a hard requirement: trigger Tone.start() from a click or touch event.
- Schedule with the callback time parameter, never with setTimeout, to stay sample-accurate.
- Dispose audio nodes when done to avoid memory leaks on long-running pages.
- Wait for Tone.loaded() before playing samples.
- Read the quick-reference tables first, then drill into the step-by-step workflows for the task at hand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
