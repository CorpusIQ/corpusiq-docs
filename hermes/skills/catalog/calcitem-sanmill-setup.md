---
title: "Sanmill Skills - Agent Skills for the Mill Game Codebase"
description: "calcitem/sanmill: 0.2K combined installs across 5 listings; formatting, testing, translation and rule-check skills for the Sanmill mill game."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/calcitem-sanmill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "board game", "mill game", "flutter"]
---

# Sanmill Skills - Setup Guide

**Source:** [calcitem/sanmill](https://www.skills.sh/calcitem/sanmill) via skills.sh - 0.2K combined installs across 5 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 206 stars, AGPL-3.0 license, `master` branch, last pushed 2026-12-12, skills under `.agents/skills/` (`<skill>/SKILL.md`), 5,420 files.
**Category:** Codebase tooling for the Sanmill mill game
**Quality Tier:** 🟢 Green. 5 of 5 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

calcitem/sanmill (Sanmill) is an open-source N men's morris game with a Flutter GUI and a native Rust AI engine, distributed under the GNU Affero General Public License v3. The repository carries a small set of project-internal agent skills under `.agents/skills/` for formatting C/C++ source, validating game rules, running Flutter tests and synchronizing ARB translations.

skills.sh indexes 5 listings for this repository. The two highest-count entries, `C++ Code Formatter` and `cpp-formatter`, are the same formatting skill listed under two display names; the other three map to skills documented in the repository's own skills catalog at `.agents/skills/README.md`.

## Installation

The README documents building the Sanmill engine and Flutter app, not a skills install. The skills live under `.agents/skills/`:

```bash
git clone https://github.com/calcitem/sanmill.git
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add calcitem/sanmill`. To build the console engine run `bash scripts/build_console_engine.sh`, and to provision the pinned Flutter SDK run `./flutter-init.sh`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| C++ Code Formatter | 123 | Format or check changed C/C++ source files in the repository. |
| New Rule Completeness Validator | 20 | Add a Mill variant or change mechanics, options or rules, then review the change. |
| Flutter Test Runner | 19 | Select, run or diagnose Sanmill Flutter tests and coverage. |
| ARB Translation Updater | 3 | Add Flutter ARB message keys or synchronize translations with the four-locale tail gate. |
| cpp-formatter | 1 | Format or check changed C/C++ source files in the repository. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Project-internal skills are the quiet kind of automation: they encode a repo's own conventions so an agent formats, validates and tests the way the maintainers already do. For Sanmill, that means a four-locale translation tail gate, a rule validator for new Mill variants and a test runner that stays inside the Flutter test harness.

For builders, the lesson is the structure, not the game: a small `.agents/skills/README.md` catalog with one-line use-when descriptions is enough to make an agent pick the right skill by name and description, and an AGENTS.md holds the project-wide rules so the skills stay self-contained.

## Usage

| You say | What happens |
|---|---|
| "Format my changed C++ files" | Loads cpp-formatter and formats or checks the changed source. |
| "Add a new Mill variant" | Loads the rule validator and reviews the mechanics change. |
| "Run the Flutter tests" | Loads the Flutter test runner and selects or diagnoses tests. |
| "Add a new translation key" | Loads the ARB updater and applies the locale tail gate. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/calcitem/sanmill/master/.agents/skills/cpp-formatter/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/calcitem/sanmill/master/.agents/skills/arb-translation-updater/SKILL.md | head -8
```

After cloning, read `.agents/skills/README.md` for the full skill catalog and each skill's use-when line.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| C++ Code Formatter | not parsed | not parsed | not parsed |
| New Rule Completeness Validator | not parsed | not parsed | not parsed |
| Flutter Test Runner | not parsed | not parsed | not parsed |
| ARB Translation Updater | not parsed | not parsed | not parsed |
| cpp-formatter | Pass | Pass | Pass |

The sample covers all 5 indexed listings. Four of the five rows carry `not parsed` for all three scanners, so only cpp-formatter has parsed verdicts (3 Pass, 0 Warn, 0 Fail); treat the other four as community code pending your own review.

## Limitations

- Snapshot data, verified 2027-01-01: 166 combined installs across 5 indexed listings; 206 GitHub stars; AGPL-3.0; last pushed 2026-12-12. Counts drift over time.
- Four of the five security verdict rows are `not parsed`; only cpp-formatter carries a parsed verdict.
- `C++ Code Formatter` and `cpp-formatter` are two listings of the same formatting skill.
- The skills are project-internal tooling for the Sanmill codebase, not general-purpose skills.
- AGPL v3 requires modified source to be made available under the same terms.

## Related

- [Game Dev Agentic Skills - Godot and Bevy Suite](/hermes/skills/catalog/game-dev-agentic-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Yuki001 Game Dev Skills - Agent Game Development Setup](/hermes/skills/catalog/yuki001-game-dev-skills-setup)
- [OpenGame Skills - Browser Game Dev Suite Setup](/hermes/skills/catalog/opengamehq-opengame-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `bash scripts/build_console_engine.sh` to build the console engine.
- Use `./flutter-init.sh` to provision the pinned Flutter SDK before opening the app.
- Apply the four-locale tail gate when adding ARB message keys.
- Follow the lowercase hyphenated skill naming in `.agents/skills/README.md`.
- Review `AGENTS.md` for the project-wide validation and commit requirements.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
