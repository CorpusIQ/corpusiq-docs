---
title: "Novel to Game - Agent Skills for Story-Driven Games"
description: "zenstory-ai/novel-to-game: 3.1K combined installs across 8 indexed listings; agent skills turning a novel into a playable game for web and mini-games."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/novel-to-game-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "game development", "novel adaptation", "story games"]
---

# Novel to Game - Setup Guide

**Source:** [zenstory-ai/novel-to-game](https://www.skills.sh/zenstory-ai/novel-to-game) via skills.sh - 3.1K combined installs across 8 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [zenstory-ai/novel-to-game](https://github.com/zenstory-ai/novel-to-game), 1,374 stars, MIT license, branch main, last pushed 2026-11-27, not archived. Five skills live under skills/<name>/SKILL.md (novel-to-game, novel-game-analyze, game-design, game-build, game-qa) with per-skill references/, while two worked example adaptations live under examples/.

**Category:** Novel-to-game adaptation: read and map a novel, design gameplay and art, build with local tools and blind-playtest.

**Quality Tier:** 🟡 Yellow. 20 Pass, 4 Warn, 0 Fail across 8 sampled skills.

novel-to-game turns a novel into a playable game. It accepts a novel, chapter breakdown or writing project in any language and coordinates the full pipeline: scope intake, full-book analysis, gameplay and art specs, local-tool builds and blind-playtest QA. It targets web, desktop, mobile, WeChat/Douyin mini-games and TapTap Maker, and supports text adventures, interactive stories and interactive film as well as RPGs.

The skills run in stages, each producing a plain markdown document so the source material and the adaptation plan stay separate. novel-game-analyze reads the book into a cited SOURCE_BIBLE; game-design picks a gameplay concept and writes CONCEPT, GAME_DESIGN and ART_DIRECTION; game-build implements the approved spec with whatever rendering libraries and generators are available locally; game-qa blind-plays the build as a first-time player and writes a verification record. The README ships two fully worked browser examples, a turn-based RPG from Journey to the West and an interactive film from Jin Ping Mei, both with playable demos and published adaptation workspaces.

## Installation

Install for a single agent CLI (all skills):

```bash
npx skills add zenstory-ai/novel-to-game -g -y -a claude-code -s '*'
npx skills add zenstory-ai/novel-to-game -g -y -a codex -s '*'
npx skills add zenstory-ai/novel-to-game -g -y -a kimi-code-cli -s '*'
```

Or install into all three CLIs at once:

```bash
npx skills add zenstory-ai/novel-to-game -g -y -s '*' -a claude-code -a codex -a kimi-code-cli
```

Claude Code plugin form:

```text
/plugin marketplace add zenstory-ai/novel-to-game
/plugin install novel-to-game@novel-to-game-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| novel-to-game | 460 | Entry skill that coordinates intake, full-book analysis, gameplay and art specs, local-tool builds and blind-playtest QA. |
| game-qa | 452 | Blind-playtest and verify a game on its target runtime as a first-time player, then write a complete-run verification record. |
| novel-game-analyze | 451 | Read and map a novel into a cited SOURCE_BIBLE covering arcs, characters, secrets, world rules and adaptation boundaries. |
| game-build | 450 | Build an approved spec into a runnable game with local rendering libraries and toolchains, from graybox to finished build. |
| game-art-direction | 375 | Set visual and audio direction for the adaptation. |
| game-world-design | 342 | Design world rules, systems, levels and branching narrative. |
| game-concept | 332 | Choose a playable gameplay concept and compare directions. |

The remaining 1 indexed listing has 199 installs.

## Why This Matters for Hermes Agents

This skill set models a complete creative production pipeline, not just code generation. Each stage writes a plain markdown document (SOURCE_BIBLE, CONCEPT, GAME_DESIGN, ART_DIRECTION), so the agent's reasoning about the source novel and its adaptation plan stays auditable and re-runnable from a checkpoint. The build stage checks which tools actually exist on the machine and refuses to silently fall back to a plain web page when the target engine is missing. The QA stage is the strongest lesson: a separate session blind-plays the build as a first-time player before any verdict is recorded. For an agent builder, the pipeline is a worked pattern for chaining analysis, design, implementation and adversarial verification into one repeatable flow.

## Usage

| You say | What happens |
|---|---|
| Turn this novel into a game | novel-to-game confirms scope, then runs analysis, design, build and blind-playtest in sequence. |
| Break this book down for adaptation | novel-game-analyze reads the book into a cited SOURCE_BIBLE of arcs, characters and world rules. |
| What game should this novel become | game-design compares gameplay directions and writes CONCEPT, GAME_DESIGN and ART_DIRECTION. |
| Build the approved spec | game-build checks the local toolchain and produces a runnable build from graybox to finished game. |
| Playtest my game as a new player | game-qa blind-plays the build on its target runtime and writes a verification record. |
| Resume where we left off | novel-to-game reads _progress.md and the produced documents to continue from the last completed stage. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/zenstory-ai/novel-to-game/main/skills/novel-to-game/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/zenstory-ai/novel-to-game/main/skills/game-build/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/zenstory-ai/novel-to-game
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| novel-to-game | Pass | Pass | Warn |
| game-qa | Pass | Pass | Pass |
| novel-game-analyze | Pass | Pass | Warn |
| game-build | Pass | Pass | Warn |
| game-art-direction | Pass | Pass | Warn |
| game-world-design | Pass | Pass | Pass |
| game-concept | Pass | Pass | Pass |
| game-design | Pass | Pass | Pass |

8 of 8 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 3,061 combined installs across 8 indexed listings; 1,374 GitHub stars; MIT license; last pushed 2026-11-27. Counts drift over time.
- Three listings, game-art-direction, game-world-design and game-concept, have no standalone skill directory in the repository tree; they map to the concept, world-design and art-direction methods referenced by the game-design skill.
- The README is written partly in Chinese; this guide is an English-language summary, so the English README (README_EN.md) is the closer reference for wording and flags.
- The two worked examples include a mature-content interactive film (Jin Ping Mei, rated 18+); the other is a turn-based RPG from Journey to the West.
- Security verdicts are sampled on 8 of 8 listings; four carry a Snyk Warn, so re-check the security pages on skills.sh before production use.

## Related

- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [OpenGame - Game Shipping Skills for Agents Setup](/hermes/skills/catalog/opengame-setup)
- [Unity Agent Plugin - Official Game Dev Skills Setup](/hermes/skills/catalog/unity-technologies-unity-agent-plugin-setup)
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all five skills with the `-s '*'` flag to get the full pipeline; the skills reference each other stage by stage.
- Use `quick` mode for a hands-off run and `director` mode when you want to approve gameplay choices, graybox trade-offs and visual samples yourself.
- Run `novel-to-game resume` after an interruption; it reads _progress.md and the produced documents to continue from the last completed stage.
- Let game-qa run in a fresh session that has not read the source or the specs; that is the point of a blind playtest.
- Ship the produced markdown documents (SOURCE_BIBLE, CONCEPT, GAME_DESIGN, ART_DIRECTION) alongside the build so the adaptation stays auditable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
