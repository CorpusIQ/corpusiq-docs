---
title: "Agentic Gamedev Skills - Mini-Game and Godot Workflows"
description: "abagames/agentic-gamedev-skills: 3.0K combined installs across 39 listings; game-design, Godot, web-game and agent-workflow skills from shipped games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abagames-agentic-gamedev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "godot", "mini-games"]
---

# Agentic Gamedev Skills - Setup Guide

**Source:** [abagames/agentic-gamedev-skills](https://www.skills.sh/abagames/agentic-gamedev-skills) via skills.sh - 3.0K combined installs across 39 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 59 stars, MIT, `main` branch, last pushed 2026-12-19, `.agents/skills/<name>/SKILL.md` layout mirrored into `plugins/<plugin>/skills/`, 396 files.
**Category:** Game development / agentic game workflows (Godot, web mini-games, procedural audio)
**Quality Tier:** 🟡 Yellow. 20 of 39 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

Agentic Gamedev Skills collects agent skills extracted from real game-development work and related agentic-workflow research. The main use case is building mini-games with one-button controls, strong visual feedback, procedural audio, telemetry-guided tuning and optional pixel-art assets, plus concept exploration, adversarial review and portfolio curation around that core.

Each skill is a standalone `SKILL.md` under `.agents/skills/` with optional `references/`, `assets/`, `scripts/`, `tools/` and `agents/` directories, and the repository also packages the skills into seven plugin bundles for Codex and Claude Code.

## Installation

The README carries no `npx skills add` command; the repository distributes as plugin marketplaces for Claude Code and Codex. The skills.sh listing command is:

```bash
npx skills add abagames/agentic-gamedev-skills
```

To use the skills directly, clone the repository and invoke a skill by name (each `SKILL.md` is the canonical workflow), or add the repo as a marketplace in Claude Code or Codex and install a plugin such as `<plugin>@agentic-gamedev-skills`. The repo also ships `tools/install-external-skills.sh` to stage supported external skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| maximizing-game-feel | 150 | Improve the tactile feel of action games whose visuals work but feel flat, across players, enemies, obstacles, projectiles and items. |
| evaluating-gameplay-balance | 150 | Evaluate and improve gameplay balance from telemetry, with simulated players calibrated against replays and run summaries. |
| auditing-game-screen-readability | 118 | Audit captured game frames for text and indicators that are overlapped, clipped, faint, small or too brief. |
| implementing-gameplay-invariants | 116 | Translate design prose into engine-neutral invariants and checks that block idle, mashing or spam dominating play. |
| designing-mini-games | 110 | Design compact mini-games (rules, controls, scoring, hazards, difficulty) for any input scheme, including one-button play. |
| directing-game-visuals | 108 | Direct readable, coherent game visuals: hierarchy, palette roles, composition and event feedback. |
| smoke-testing-web-games | 100 | Smoke-test a browser game build in a headless browser, failing on console errors, uncaught exceptions or crashes. |
| designing-retro-arcade-sound-kits | 98 | Design event-driven retro-arcade sound kits (SFX plus jingles) independent of the engine. |
| stress-testing-game-concepts | 97 | Adversarially audit concepts, rulesets or prototypes for unreachable goals, dominant policies and reward exploits. |
| probing-web-game-mechanics | 94 | Verify mechanics match their spec by injecting game state and asserting transitions in a headless browser. |
| refining-game-prototypes | 88 | Drive a playable build through staged refinement of structure, difficulty, presentation and cleanup. |
| generating-dot-assets | 88 | Generate transparent pixel-art object assets with chroma-key removal, pixelization and PNG validation. |
| exploring-game-design-space | 84 | Generate structurally varied concepts and return a small set of distinct testable hypotheses. |
| verifying-turn-based-games | 83 | Verify two-player alternating-turn games through a pure-function engine contract and bot-ladder metrics. |
| designing-minimal-game-rules | 80 | Turn an abstract seed into a minimal discrete-state rule system stress-tested against simple strategies. |
| creating-godot-procedural-audio | 77 | Design and implement procedural audio for Godot games using built-in audio APIs. |

The remaining 23 indexed listings range from 4 to 75 installs.

## Why This Matters for Hermes Agents

This collection is a worked example of a domain skill suite, not a generic prompt pack. The design, presentation, verification and debugging skills form an ordered pipeline from cheapest gate to most expensive instrument, so an agent knows which check to run when rather than trying everything at once.

The skills are engine-conscious: several target Godot 4.2+ specifics while others stay engine-neutral, and the README documents exactly when one skill hands off to another (for example, smoke-testing-web-games for runtime health versus probing-web-game-mechanics for spec conformance). A Hermes agent building or finishing a mini-game can follow that division of labor instead of rediscovering it.

## Usage

| You say | What happens |
|---|---|
| "Design a one-button mini-game" | Loads designing-mini-games and produces rules, controls, scoring and difficulty curves. |
| "Make this action game feel better" | maximizing-game-feel targets animation and effects that improve responsiveness and impact. |
| "Smoke-test my web game" | Runs a headless-browser pass over load, idle and input, failing on console errors and crashes. |
| "Is this mechanic implemented correctly?" | probing-web-game-mechanics injects state and asserts the resulting transitions. |
| "Audit this game concept before I build it" | stress-testing-game-concepts finds unreachable goals and dominant simple policies. |
| "Scaffold a Godot mini-game" | scaffolding-godot-mini-games emits a Godot 4.2+ project with web export, tests and telemetry. |
| "Generate pixel-art sprites" | generating-dot-assets produces transparent PNG assets with exact canvas fitting and validation. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/abagames/agentic-gamedev-skills/main/.agents/skills/maximizing-game-feel/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/abagames/agentic-gamedev-skills/main/.agents/skills/evaluating-gameplay-balance/SKILL.md | head -12
```

After installing, confirm the skill directory exists under `.agents/skills/` and read its `SKILL.md` frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| maximizing-game-feel | Pass | Pass | Pass |
| evaluating-gameplay-balance | Pass | Pass | Warn |
| auditing-game-screen-readability | Pass | Pass | Pass |
| implementing-gameplay-invariants | Pass | Pass | Pass |
| designing-mini-games | Pass | Pass | Pass |
| directing-game-visuals | Pass | Pass | Pass |
| smoke-testing-web-games | Pass | Pass | Pass |
| designing-retro-arcade-sound-kits | Pass | Pass | Pass |
| stress-testing-game-concepts | Pass | Pass | Pass |
| probing-web-game-mechanics | Pass | Pass | Pass |
| refining-game-prototypes | Pass | Pass | Warn |
| generating-dot-assets | Pass | Pass | Pass |
| exploring-game-design-space | Pass | Pass | Pass |
| verifying-turn-based-games | Pass | Pass | Pass |
| designing-minimal-game-rules | Pass | Pass | Pass |
| creating-godot-procedural-audio | Pass | Pass | Pass |
| auditing-gameplay-implementation-coverage | Pass | Pass | Pass |
| styling-web-game-typography | Pass | Pass | Pass |
| building-era-authentic-game-audio | Pass | Pass | Pass |
| localizing-game-state-divergence | Pass | Pass | Pass |

The sample covers 20 of 39 indexed listings, with two Snyk Warns (evaluating-gameplay-balance and refining-game-prototypes) and no Fails. The web-testing skills run headless browsers and the audio and asset skills shell out to external tools, so review those before granting them write access.

## Limitations

- Snapshot data, verified 2026-12-22: 2,963 combined installs across 39 indexed listings; 59 GitHub stars; MIT; last pushed 2026-12-19. Counts drift over time.
- The primary README is in English with a Japanese mirror; several skills carry `agents/openai.yaml` configuration, so some behavior assumes an OpenAI-compatible agent runtime.
- A few skills require host tooling: smoke-testing-web-games needs Node 18+ and Playwright with Chromium, and generating-dot-assets needs ImageMagick `convert` on PATH.
- External skills are referenced via `.gitignore` and `tools/install-external-skills.sh` rather than vendored, so a fresh clone does not include them.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [JS Mastery Skills - Agentic Development Workflow](/hermes/skills/catalog/jsmastery-skills-setup)
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup)
- [Saleor Agent Skills - Ecommerce Development Setup](/hermes/skills/catalog/saleor-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke skills by name or let the task trigger them through the `description` field; each `SKILL.md` is the canonical workflow.
- Order verification cheapest-first: smoke-testing-web-games before probing-web-game-mechanics before localizing-game-state-divergence.
- Prefer gerund-style names when adding your own local skills, and keep load-bearing decisions in `SKILL.md` while routing long examples to `references/`.
- Use the plugin bundles (`plugin-bundles/`) to ship a curated subset instead of the whole 39-listing catalog.
- Keep generated tests in the repo's HWTEST_F or engine-native style where a skill enforces conventions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
