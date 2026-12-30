---
title: "Silbaram AI Agent Studio - Game Design Skills Setup"
description: "silbaram/ai-agent-studio: 0.9K combined installs across 17 listings; game design skills for concept, balance, level and playtest workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/silbaram-ai-agent-studio-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "game design", "game balance", "playtesting", "roguelike"]
---

# Silbaram AI Agent Studio - Setup Guide

**Source:** [silbaram/ai-agent-studio](https://www.skills.sh/silbaram/ai-agent-studio) via skills.sh - 0.9K combined installs across 17 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-07, one skill per folder under `skills/<name>/SKILL.md` plus shared tooling in `skills/studio-data/`, 250 files.
**Category:** Game design lifecycle (concept, systems, content, numbers, levels, playtesting and production handoff)
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 45 Pass, 4 Warn, 2 Fail.

silbaram/ai-agent-studio (AI Agent Studio) is a game design skill suite for Claude Code and Codex, written and documented in Korean. It covers the pre-production lifecycle: exploring concepts, writing a falsifiable brief, splitting systems, assigning provenance-tagged numbers, composing levels, and validating each claim with a playtest verdict.

The suite's central rule is that agents must not invent numbers or promise fun without evidence. Sixteen design skills sit alongside one shared tool (studio-data), whose studio.py script validates records, runs simulations and serves a read-only browser viewer over JSON/CSV design data, keeping a project engine-agnostic across Godot, Unity, Unreal, Roblox or the web.

## Installation

Run inside the game project folder. The skills need Node.js only for the one-time install and Python 3.9 or newer with no extra packages. Install every skill for the agent you use:

Claude Code:

```bash
npx skills add silbaram/ai-agent-studio --skill '*' --agent claude-code --copy
```

Codex:

```bash
npx skills add silbaram/ai-agent-studio --skill '*' --agent codex --copy
```

Then set up the read-only judge agent and data-check hooks for Claude Code, and open the viewer:

```bash
python3 .claude/skills/studio-data/scripts/studio.py setup claude .
python3 .claude/skills/studio-data/scripts/studio.py view .
```

Codex has no judge agent or hooks; run the check and scope commands directly. Re-running the install command overwrites the copy, so do not edit the installed files.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| studio-data | 63 | Shared tooling: the studio.py entry script and Python package that validate, simulate and view all design data, plus judge-agent and hook setup. |
| progression-economy | 63 | Items, permanent upgrades and enemies in single-source JSON/CSV data with validation and roguelike meta-progression simulation. |
| numeric-provenance | 63 | Tagging every tunable number as assumed, computed, measured or decided, and checking the tags before any balance verdict. |
| concept-exploration | 63 | Turning a vague idea into testable mechanic hypotheses and a falsifiable brief with pillars, anti-pillars and a core loop. |
| stat-budget | 62 | Stat budget curves per tier or zone, checking items and enemies against them, and drafting new ones from archetypes. |
| run-growth | 61 | Modeling in-run growth choices and simulating builds to compare hits to kill and survive. |
| playtest-verdict | 61 | Recording playtests as data and proposing a holds, refuted or unknown verdict for each hypothesis from a read-only judge. |
| economy-flow | 61 | Modeling currency income per stage and an ordered purchase plan to see when each buy becomes affordable. |
| crafting-balance | 61 | Modeling enhancement and synthesis costs, value ratios, and item-multiplication loops. |
| combat-balance | 61 | One stat model and defense formula computing hits and seconds to kill and die for each stage and enemy. |
| level-design | 60 | Laying out levels as ordered encounters, scoring threat against a budget curve and pacing checklists. |
| system-design | 52 | Listing the systems a game needs with rules and dependencies, tied to the brief's pillars and MVP scope. |
| scope-guard | 50 | Connecting OpenSpec changes to the brief and system design, blocking out-of-scope work and asking before widening scope. |
| production-handoff | 45 | Choosing the engine from must-have conditions plus a small trial, and deciding whether to throw away or grow the prototype. |
| art-handoff | 39 | Collecting what the art side needs to draw from hypotheses and rules, without choosing style or colors. |
| production-milestones | 33 | Driving the real game from production start to release candidate through alpha, beta and release gates. |

The remaining 1 indexed listing is content-ideas (21 installs), game content proposals with sourced genre rules.

## Why This Matters for Hermes Agents

Agents fail game design in three predictable ways: they make up plausible numbers, they promise a game will be fun without playing it, and they drift past the agreed scope. This suite attacks all three directly. The numeric-provenance tags force every value to declare where it came from, and playtest-verdict promotes a hypothesis to "holds" only when a recorded run supports it, with final confirmation left to a human.

For builders, the payoff is a pipeline that is cheap to verify. studio.py validates the JSON/CSV design data deterministically and serves a read-only browser viewer with validation results, so an agent's design output is checked by a script instead of trusted on faith.

The suite is engine-agnostic, and the scope-guard skill hooks into OpenSpec to keep design work inside the MVP, which maps cleanly onto how a Hermes agent already manages work with a task list and a change log.

## Usage

| You say | What happens |
|---|---|
| "I have a vague idea for a card game" | Loads concept-exploration and turns it into testable hypotheses and a brief with pillars, anti-pillars and a core loop. |
| "Tag every number in my design doc" | Loads numeric-provenance and marks each value as assumed, computed, measured or decided. |
| "Record today's playtest" | Loads playtest-verdict and stores the session as data so a read-only judge proposes a verdict per hypothesis. |
| "Balance my combat stages" | Loads combat-balance and computes hits and time to kill and die per stage and enemy. |
| "Add a new elite enemy to zone 2" | Loads progression-economy and writes it into the single-source data with validation warnings surfaced. |
| "Which engine should I pick?" | Loads production-handoff and walks the must-have conditions plus a small engine trial before you decide. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/silbaram/ai-agent-studio/main/skills/studio-data/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/silbaram/ai-agent-studio/main/skills/concept-exploration/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory, then confirm the tooling runs on the sample project: `python3 skills/studio-data/scripts/studio.py check skills/studio-data/assets/sample-project --table`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| studio-data | Pass | Pass | Warn |
| progression-economy | Pass | Pass | Pass |
| numeric-provenance | Pass | Pass | Pass |
| concept-exploration | Pass | Pass | Pass |
| stat-budget | Pass | Pass | Pass |
| run-growth | Pass | Pass | Pass |
| playtest-verdict | Pass | Pass | Fail |
| economy-flow | Pass | Pass | Pass |
| crafting-balance | Pass | Pass | Pass |
| combat-balance | Pass | Pass | Pass |
| level-design | Pass | Pass | Pass |
| system-design | Pass | Pass | Pass |
| scope-guard | Pass | Pass | Fail |
| production-handoff | Pass | Pass | Warn |
| art-handoff | Pass | Pass | Pass |
| production-milestones | Pass | Pass | Warn |
| content-ideas | Pass | Pass | Warn |

All 17 indexed listings were sampled, returning 45 Pass, 4 Warn and 2 Fail across the three scanners. The Gen Agent Trust Hub and Socket verdicts are all Pass; every Warn and Fail cell falls on Snyk (Warn on studio-data, production-handoff, production-milestones and content-ideas; Fail on playtest-verdict and scope-guard).

## Limitations

- Snapshot data, verified 2026-12-30: 919 combined installs across 17 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- The suite is documented in Korean, so non-Korean readers need to translate the SKILL.md files or rely on the agent's understanding.
- Codex installs carry no judge agent or hooks; the check and scope commands must be run manually, and the design and verdict roles are not separated.
- The shared studio-data tool is required: without it, the other skills' checks and viewer do not run.
- production-handoff and art-handoff ship procedure documents only, with no validator, so those steps are not script-checked.

## Related

- [Game Design Skills Bundle - Design Audit Suite Setup](/hermes/skills/catalog/stanestane-game-design-skills-bundle-setup)
- [Game Design Document Skill - Setup Guide](/hermes/skills/catalog/ityes22-game-design-document-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install once with `--skill '*'` so studio-data lands alongside the skills that depend on it; a missing shared tool breaks the checks.
- Re-run the same install command to update; the `--copy` flag makes independent copies that do not auto-update.
- Put `$skill-name` in your sentence to force a specific skill when the agent's auto-pick is unreliable.
- Add `--fail-on-assumed` to `check` and `provenance` right before a final verdict so any remaining assumed number fails the gate.
- Read docs/guide.md for a plain-language map of what each skill blocks before your first run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
