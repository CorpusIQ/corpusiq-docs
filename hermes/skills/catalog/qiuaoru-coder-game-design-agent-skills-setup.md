---
title: "Game Design Agent Skills - Gameplay and Review Suite Setup"
description: "qiuaoru-coder/game-design-agent-skills: 0.2K combined installs across 3 listings; Codex skills that turn ideas into gameplay systems and reviews."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/qiuaoru-coder-game-design-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "game design", "gameplay", "prototyping", "codex"]
---

# Game Design Agent Skills - Setup Guide

**Source:** [qiuaoru-coder/game-design-agent-skills](https://www.skills.sh/qiuaoru-coder/game-design-agent-skills) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 14 stars, MIT license, `main` branch, last pushed 2026-08-25, one skill per top-level folder (`<skill>/SKILL.md` with `references/` and an `agents/openai.yaml`), 37 files.
**Category:** Game design and prototyping - gameplay ideation, mechanism design, evidence-based design review and prototype planning.
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

qiuaoru-coder/game-design-agent-skills is a small Codex skill suite that turns rough game ideas into structured, testable gameplay. Three skills cover the pipeline: gameplay-mechanism-designer expands a seed into distinct directions, mechanism chains and a prototype plan; game-design-reality-check stress-tests a proposal by separating design logic from assumptions and evidence; game-gmt-review is the legacy Goal-Means-Tools review tool.

The repository is deliberately honest about scope: the skills organize design reasoning and make uncertainty explicit, but they do not pretend to predict fun from a document. Installation is manual (git clone and copy, or download the release ZIPs); the GitHub README carries no `npx skills add` flow.

## Installation

The GitHub README documents a manual install: clone the repository and copy only the skills you want into the Codex skills directory.

```bash
git clone https://github.com/qiuaoru-coder/game-design-agent-skills.git
mkdir -p ~/.codex/skills
cp -R game-design-agent-skills/gameplay-mechanism-designer ~/.codex/skills/
cp -R game-design-agent-skills/game-design-reality-check ~/.codex/skills/
cp -R game-design-agent-skills/game-gmt-review ~/.codex/skills/
```

Ready-to-install release packages are also published as ZIPs on the releases page and mirrored in `dist/`. The skills.sh listing command is:

```bash
npx skills add qiuaoru-coder/game-design-agent-skills
```

The GitHub README itself carries no `npx skills add` line; use the clone-and-copy or ZIP path above.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gameplay-mechanism-designer | 64 | Expand a design seed, mechanic or rough pitch into distinct gameplay directions, mechanism chains, core loops and a prototype plan. |
| game-design-reality-check | 63 | Stress-test a design by separating logic from assumptions and evidence, and define the cheapest prototype and playtest to validate it. |
| game-gmt-review | 30 | Review a design proposal with the Goal-Means-Tools framework for completeness, balance and feasibility. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Game design documents are easy to make coherent and hard to make true: a clean spec reads like a finished game but proves nothing about whether it is fun. These skills force the separation a Hermes agent otherwise skips (design logic on one side, assumptions and evidence on the other), so a review names the weakest causal link instead of praising the prose.

The workflow is deliberately cheap-first: expand the idea into playable structure, then run the reality check to find the smallest prototype and playtest that could disprove it. That ordering prevents an agent from specing a two-week build for an idea that a one-hour greybox would kill.

The suite is also explicit about its ceiling: it cannot predict fun, market success, balance or retention. For a builder that matters, because it means the skills route the agent to the next cheap experiment rather than a confident wrong answer.

## Usage

| You say | What happens |
|---|---|
| "Turn my shadow-rotation idea into playable directions" | Loads gameplay-mechanism-designer and returns three structurally different directions plus a recommended core loop and prototype plan. |
| "Is this design actually fun?" | Loads game-design-reality-check and separates observations, logic, assumptions and unknowns, then names the weakest link. |
| "Design the cheapest test for my idea" | Loads game-design-reality-check and returns the smallest prototype and playtest that could disprove the design. |
| "Review my pitch deck" | Loads game-gmt-review and maps goals, means and tools, flagging broken links and missing tools. |
| "What does the player repeatedly do?" | Loads gameplay-mechanism-designer and derives player actions, rules, costs, failure and rewards from the seed. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/qiuaoru-coder/game-design-agent-skills/main/game-design-reality-check/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/qiuaoru-coder/game-design-agent-skills/main/gameplay-mechanism-designer/SKILL.md | head -8
```

After copying a skill into `~/.codex/skills/`, check the directory for its SKILL.md and read the frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gameplay-mechanism-designer | Pass | Pass | Pass |
| game-design-reality-check | Pass | Pass | Pass |
| game-gmt-review | Pass | Pass | Pass |

The sample covers all 3 indexed listings with 9 Pass and no Warn or Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-30: 157 combined installs across 3 indexed listings; 14 GitHub stars; MIT; last pushed 2026-08-25. Counts drift over time.
- The repository has not been pushed to since 2026-08-25; treat it as maintained-but-quiet and pin to the current release if stability matters.
- The skills target Codex explicitly and install into `~/.codex/skills/`; other agents need the manual copy path or the skills.sh listing command.
- They cannot prove a game is fun, predict market success or substitute for real playtests; treat them as reasoning aids, not predictors.

## Related

- [Game Design Skills Bundle - Design Audit Suite Setup](/hermes/skills/catalog/stanestane-game-design-skills-bundle-setup)
- [Game Design Document Skill - Setup Guide](/hermes/skills/catalog/ityes22-game-design-document-setup)
- [Agentic Gamedev Skills - Mini-Game and Godot Workflows](/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup)
- [fcsouza Agent Skills - Game Dev and Agent Toolkit Setup](/hermes/skills/catalog/fcsouza-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start new projects with gameplay-mechanism-designer then game-design-reality-check; the GitHub README recommends that order and treats game-gmt-review as the narrower legacy tool.
- Give the agent constraints (platform, team size, schedule) up front; better inputs yield more concrete directions and prototype scope.
- Use the reality check on pitch decks too, not just prototypes; it is built to catch self-confirming "this will be fun" reasoning.
- Copy only the skills a job needs into the Codex directory; a short skills list loads faster and routes more reliably.
- Treat the shadow-rotation worked example as the reference for the full path from seed to greybox and playtest.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
