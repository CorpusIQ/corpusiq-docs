---
title: "Factory Skill - Live 3D Factory Simulation Setup"
description: "airsuphq/factory-skill: 0.4K combined installs across 1 listing; describe a factory in one line and Claude builds a live 3D simulation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/airsuphq-factory-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "simulation", "manufacturing", "3d"]
---

# Factory Skill - Setup Guide

**Source:** [airsuphq/factory-skill](https://www.skills.sh/airsuphq/factory-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 342 stars, NOASSERTION license (README states MIT), `main` branch, last pushed 2026-10-12, SKILL.md at the repo root with `runtime/`, `references/`, `scripts/`, `examples/` and `vendor/` (47 files).
**Category:** Manufacturing simulation and 3D factory modeling
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Factory by airsup is an open source agent skill that builds a live 3D simulation of a factory from a one-line description. Claude reads the line, writes the real process route (stations, cycle times, batches, breakdown rates, yields), sizes every station from demand, checks the line headless, and hands you one self-contained HTML file: a tilt-shift miniature model factory with machines that move and product flowing between them.

Underneath runs a real discrete event simulation, so every number on screen is computed: throughput per day against target, takt, WIP and lead time, per-station utilization split into busy, blocked, starved and down, and the bottleneck outlined in pulsing red. Six worked examples (an e-bike motor line, a croissant bakery, a battery gigafactory and more) ship in `examples/`.

## Installation

The README's quick start:

```bash
npx skills add AirsupHQ/factory-skill -g -a claude-code
```

The `-g` installs globally and `-a claude-code` targets Claude Code. For a single project, drop both flags:

```bash
npx skills add AirsupHQ/factory-skill
```

Or install by git (global or per project):

```bash
git clone https://github.com/AirsupHQ/factory-skill.git ~/.claude/skills/factory
```

No API keys and nothing to `npm install`: the scripts use only Node built-ins and the page is one self-contained HTML file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| factory | 449 | Describe a factory in one line and Claude builds a live 3D tilt-shift simulation driven by a discrete event engine, reporting throughput, takt, WIP, lead time, utilization and the bottleneck. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Manufacturing questions are quantitative and hard to eyeball: "how many CNC machines do I need for 600 housings a week at 42 minutes each" is a sizing problem, not a trivia question. Factory turns that into a repeatable agent loop: read the line, state assumptions, write the process route with real numbers, size, check headless, build, then answer with the finding.

The headless tools are the part a builder can use today without the browser. `check.mjs` prints per-station machines, capacity, busy/down/blocked/starved splits and the bottleneck, so an agent can run sizing as a pure computation step in a pipeline. The 3D page is the demo layer on top.

The design also separates method (SKILL.md) from engine (runtime/*.js), so the simulation code is plain, inspectable JavaScript shared verbatim between Node and the browser. That is a clean architecture to learn from even if you never build a factory.

## Usage

| You say | What happens |
|---|---|
| "/factory a line that makes 2,000 e-bike motors a day" | Claude writes the process route, sizes each station and hands back a self-contained 3D HTML model. |
| "/factory a bakery that bakes 10,000 croissants an hour" | Sizes proofers, a 14 m tunnel oven and a spiral cooler, and simulates the line. |
| "/factory how many CNC machines do I need for 600 gearbox housings a week at 42 minutes each?" | Sizes machines from demand and reports capacity against target. |
| `node scripts/check.mjs examples/ebike-motors/spec.js` | Sizes the line headless and runs 5 production days, printing per-station stats and the bottleneck. |
| `node scripts/build.mjs examples/ebike-motors/spec.js` | Writes the self-contained HTML page for the sized line. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AirsupHQ/factory-skill/main/SKILL.md | head -12
```

Then run the headless checker on one of the shipped examples to confirm the engine works:

```bash
node scripts/check.mjs examples/ebike-motors/spec.js
```

It prints per-station capacity, utilization and a forecast over 5 production days with the bottleneck named. A WebGL2 browser is needed to open the built HTML page.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| factory | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The skill carries Pass on the Gen Agent Trust Hub and Snyk, and a Warn on Socket. The scripts use only Node built-ins, with three.js r185 (MIT) vendored for the page, and no API keys are involved.

## Limitations

- Snapshot data, verified 2026-12-19: 449 combined installs across 1 indexed listing; 342 GitHub stars; NOASSERTION license (README states MIT); last pushed 2026-10-12. Counts drift over time.
- License is inconsistent: GitHub metadata reports NOASSERTION while the README badge and credits state MIT.
- The simulation has one sink (no rework loops), no changeovers between variants, no shared labour pool, and conveyors act as buffers without their own capacity.
- Numbers are only as good as the cycle times Claude is given or estimates; the page shows its assumptions so they can be changed.
- Node 20+ is required for the scripts, a WebGL2 browser for the page, and Playwright is optional (for capture.mjs and record.mjs).

## Related

- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)
- [AnySearch - Real-Time Search Engine Skill](/hermes/skills/catalog/anysearch-skill-setup)
- [Book-to-Skill - Book to Agent Skill Converter Setup](/hermes/skills/catalog/book-to-skill-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give real numbers when you have them (volumes, cycle times, machines, shifts); Claude fills the rest with typical values and states which ones it assumed.
- Run `check.mjs` headless first to size the line and read the bottleneck before opening the page.
- Click a station in the page to add a machine or slide its cycle time and watch the queue drain and the bottleneck move.
- Open any `examples/*/*.html` in a browser to see the finished model before writing your own line.
- Use `capture.mjs` and `record.mjs` (Playwright required) to snapshot or film the simulation for a report.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
