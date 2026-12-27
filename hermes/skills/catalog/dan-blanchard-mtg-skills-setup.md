---
title: "Magic: The Gathering Skills - Deck Building Setup"
description: "dan-blanchard/mtg-skills: 2.8K combined installs across 12 listings; Claude Code skills for MTG deck building, rules, cubes and proxies."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dan-blanchard-mtg-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "magic the gathering", "deck building", "game rules"]
---

# Magic: The Gathering Skills - Setup Guide

**Source:** [dan-blanchard/mtg-skills](https://www.skills.sh/dan-blanchard/mtg-skills) via skills.sh - 2.8K combined installs across 12 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 34 stars, 0BSD license, `main` branch, last pushed 2026-12-27, one skill per top-level folder (`<skill>/SKILL.md` plus GLOSSARY.md, pyproject.toml, src and uv.lock for the Python skills, with shared CLI tooling under `mtg-utils/`), 2,688 files per the repository tree.
**Category:** Magic: The Gathering deck building, rules adjudication, cube drafting, proxy printing and local game store price search for Claude Code
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 23 Pass, 11 Warn, 2 Fail.

dan-blanchard/mtg-skills is a suite of Claude Code skills for Magic: The Gathering. It covers deck building and tuning (deck-wizard, deck-forge), a read-only strategy guide (deck-strat), cube drafting (cube-wizard), rules adjudication (rules-lawyer), printable proxies (proxy-printer), local game store price search (lgs-search) and Two-Headed Giant prerelease prep (twohg-guide). Every skill shares CLI scripts through the `mtg_utils` package, so card data comes from a local MTGJSON file with Scryfall as fallback rather than from training-data recall.

The suite is opinionated about correctness: rules-lawyer refuses to answer from memory and must cite a specific Comprehensive Rules rule number, and deck-wizard runs a 12-step tuning pipeline with mana auditing, combo detection and a two-agent debate. First use downloads MTGJSON card data (about 700MB) and needs Python 3.12+ with uv.

## Installation

```bash
npx skills add dan-blanchard/mtg-skills
```

Prerequisites: Python 3.12+ and uv. On first use the skill runs `uv sync` and downloads MTGJSON card data with prices (about 700MB on disk).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deck-wizard | 473 | Build or tune MTG decks across all formats (Commander, Brawl, 60-card constructed, Sealed and Draft) with a two-phase acquire-and-tune pipeline. |
| rules-lawyer | 410 | Answer MTG rules questions by citing the Comprehensive Rules and official per-card rulings, never paraphrased from training data. |
| deck-strat | 392 | Generate a read-only strategy guide explaining how to pilot a finished Commander or Brawl deck with a rules audit pass. |
| deck-forge | 355 | Build or tune a deck interactively in a live browser UI with signal-driven synergy packages, exploration avenues and ranked candidates. |
| proxy-printer | 347 | Render printable PDF proxies for a deck's cards and tokens from the local MTGJSON card file. |
| lgs-search | 336 | Search local game stores and online sellers for a card list and allocate it across at most three carts to minimize total cost. |
| cube-wizard | 324 | Build and tune MTG cubes from Vintage through PDH with a two-phase acquire-and-tune workflow and CubeCobra export. |
| twohg-guide | 160 | Build a Two-Headed Giant prerelease cheat sheet for a new set with winning stats, partner-hitting cards and rules citations. |
| commander-tuner | 22 | Indexed listing with no counterpart in the current tree and not described in the README. |
| commander-builder | 17 | Indexed listing with no counterpart in the current tree and not described in the README. |
| deck-tuner | 1 | Indexed listing with no counterpart in the current tree and not described in the README. |
| deck-builder | 1 | Indexed listing with no counterpart in the current tree and not described in the README. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Magic: The Gathering is a domain where the rules layer is enormous and naive agents hallucinate confidently. This suite encodes the discipline directly into skills: rules-lawyer must cite a specific Comprehensive Rules number from CLI output, and deck-wizard verifies every rules-adjacent claim before acting. The deterministic core is the reusable part: card data and pricing come from a local MTGJSON snapshot, so a deck build or a legality audit does not depend on whatever the model remembers.

The pipeline structure is worth copying for other complex domains. deck-wizard separates acquisition from tuning, runs a 12-step pass with mechanical checks (mana audit, combo detection) before any creative judgment, and finishes with impact verification. deck-forge inverts that: it keeps the human in every decision while the agent surfaces ranked candidates with honest cost and a live curve. The read-only deck-strat shows a clean "do not mutate" boundary for downstream artifacts.

For a Hermes agent, the practical wins are the rules-cited answers, the deterministic deck and cube tooling, and the proxy printer that turns a deck JSON into printable PDFs. The 700MB MTGJSON download and the uv/Python 3.12 requirement are the only real setup costs.

## Usage

| You say | What happens |
|---|---|
| "Build me a Commander deck around this theme" | deck-wizard acquires a list by interview and research, then runs the 12-step tuning pipeline with mana audit and combo detection. |
| "Is this card interaction legal?" | rules-lawyer answers with citations to specific Comprehensive Rules rule numbers and per-card rulings. |
| "Write a guide for my finished Brawl deck" | deck-strat generates a read-only strategy guide with archetype-conditional sections and a parallel rules audit. |
| "Draft a vintage cube for us" | cube-wizard acquires a cube, runs the 9-step tuning pipeline and exports a CubeCobra-compatible CSV. |
| "Price this list across local stores" | lgs-search allocates the list across TGP, Atomic Empire and one online cart to minimize cost. |
| "Print proxies of my deck" | proxy-printer renders a cards PDF and a tokens PDF from the deck JSON. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dan-blanchard/mtg-skills/main/cube-wizard/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dan-blanchard/mtg-skills/main/rules-lawyer/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deck-wizard | Pass | Pass | Warn |
| rules-lawyer | Pass | Pass | Pass |
| deck-strat | Pass | Pass | Warn |
| deck-forge | Pass | Pass | Fail |
| proxy-printer | Pass | Pass | Warn |
| lgs-search | Pass | Pass | Fail |
| cube-wizard | Pass | Pass | Warn |
| twohg-guide | Pass | Pass | Warn |
| commander-tuner | Warn | Pass | Warn |
| commander-builder | Pass | Warn | Warn |
| deck-tuner | Pass | Pass | Warn |
| deck-builder | Pass | Pass | Warn |

The sample covers all 12 indexed listings with 23 Pass, 11 Warn and 2 Fail across the three scanners. The two Fail cells land in deck-forge and lgs-search (both Snyk); commander-tuner carries the only Gen Agent Trust Hub Warn and commander-builder the only Socket Warn.

## Limitations

- Snapshot data, verified 2026-12-26: 2,838 combined installs across 12 indexed listings; 34 GitHub stars; 0BSD; last pushed 2026-12-27. Counts drift over time.
- Four listings (commander-tuner, commander-builder, deck-tuner, deck-builder) have no counterpart in the current tree and are not described in the README.
- First run downloads about 700MB of MTGJSON card data and needs Python 3.12+ and uv.
- The skills target Claude Code; the interactive deck-forge browser UI assumes an interactive Claude Code session.
- The repository tree counts 2,688 files but omits several skill folders (rules-lawyer, twohg-guide, proxy-printer) whose SKILL.md files still resolve on the main branch.

## Related

- [Phaser 4 GameDev Skills - Game Dev Setup](/hermes/skills/catalog/phaser4-gamedev-setup)
- [Unity Skills - Game Development Automation Setup](/hermes/skills/catalog/unity-skills-setup)
- [Godot 4 Skills - AI Coding Assistant Setup](/hermes/skills/catalog/ziva-sh-godot-skills-setup)
- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs; deck-wizard and cube-wizard are the heavy multi-step pipelines.
- rules-lawyer works standalone or is invoked by the deck skills via the Skill tool.
- Run deck-wizard first, then deck-strat on the finished list; deck-strat is read-only and never cuts cards.
- In deck-forge, approve decisions yourself; the agent surfaces candidates and you make every call.
- Keep the local MTGJSON data current, since the tuner's values are computed from it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
