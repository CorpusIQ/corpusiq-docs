---
title: "i18nstack - Localization Toolkit for Coding Agents Setup"
description: "i18n-agent/i18nstack: 1.9K combined installs across 55 listings; 3 CLI tools, 5 workflow commands and 46 translation skills for localization."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/i18n-agent-i18nstack-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "localization", "i18n", "translation"]
---

# i18nstack - Setup Guide

**Source:** [i18n-agent/i18nstack](https://www.skills.sh/i18n-agent/i18nstack) via skills.sh - 1.9K combined installs across 55 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-10-22, skills at the repo root with a `skills/` mirror, plus `commands/` for slash commands and `scripts/` for setup (118 files).
**Category:** Localization / internationalization
**Quality Tier:** 🟢 Green. 20 of 55 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

i18nstack turns an AI coding agent into a localization team: three CLI tools for format conversion, pseudo-translation, and validation, five workflow slash commands, and 46 language-specific translation skills. The language skills encode native-writer rules such as formality registers, plural systems, and script conventions, so translations read like a native speaker wrote them rather than a literal gloss.

The repo installs in one command through skills.sh, or by cloning and running the bundled setup script, which registers skills and slash commands with Claude Code, Grok, and Codex.

## Installation

Install all 55 skills through skills.sh:

```bash
npx skills add i18n-agent/i18nstack -g -y
```

Install a subset, or list without installing:

```bash
npx skills add i18n-agent/i18nstack -g -y --skill localize-ja --skill i18n-validate
npx skills add i18n-agent/i18nstack --list
```

The CLI tools and slash commands need a clone plus the setup script:

```bash
git clone --depth 1 https://github.com/i18n-agent/i18nstack.git ~/.claude/skills/i18nstack && ~/.claude/skills/i18nstack/setup
```

The setup script installs the CLI tools via npm (with a Homebrew fallback) and registers every skill and slash command with the agents whose config directories exist.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| localize-es | 102 | Translate into Spanish with variant, formality, and vocabulary rules. |
| localize-de | 102 | Translate into German with gender, case, and V2 word-order rules. |
| localize-fr | 99 | Translate into French with vous/tu, gender, and typography rules. |
| localize-tr | 84 | Translate into Turkish with vowel harmony, dotless-i, and case rules. |
| i18n-validate | 52 | Check locale files for missing keys, placeholder drift, and malformed plurals. |
| localize-ru | 44 | Translate into Russian with the six-case and plural systems. |
| localize-pt | 42 | Translate into Portuguese with Brazilian and European variants. |
| localize-zh | 35 | Translate into Chinese with regional variant and place-name rules. |
| localize-ja | 35 | Translate into Japanese with keigo and SOV restructuring rules. |
| localize-no | 34 | Translate into Norwegian with Bokmal and Nynorsk variants. |
| localize-ar | 34 | Translate into Arabic with RTL, ICU plural, and register rules. |
| i18n-review | 33 | Audit i18n-wrapped strings for over/under-wrapping and hardcoded values. |
| i18n-pseudo | 33 | Pseudo-translate locale files to expose hardcoded strings and RTL bugs. |
| localize-th | 33 | Translate into Thai with tone, classifier, and no-space rules. |
| localize-ko | 33 | Translate into Korean with speech-level and particle rules. |
| localize-hi | 33 | Translate into Hindi with Devanagari, SOV, and ergative rules. |

The remaining 39 indexed listings range from 24 to 32 installs.

## Why This Matters for Hermes Agents

Localization is a place where generic agents fail loudly: a direct translation ignores plural systems, formality registers, and script conventions, and the result reads wrong to native speakers. i18nstack's per-language skills turn those rules into loaded instructions, so one model can produce native-quality output across dozens of markets.

The three CLI tools fill the workflow around the language skills. i18n-convert moves locale files between 32 formats, i18n-pseudo fakes a locale to expose hardcoded strings and layout bugs before real translation, and i18n-validate acts as a CI-ready release gate with JUnit and JSON output.

For builders, the worth-noting pattern is the split between skills and commands: skills are task-triggered expertise, while the five slash commands wrap multi-step workflows such as scanning for hardcoded strings and wrapping them with the right i18n function.

## Usage

| You say | What happens |
|---|---|
| "Translate messages/en.json to Japanese" | localize-ja applies keigo, SOV, and particle rules for native Japanese output. |
| "Find hardcoded strings in this React app" | The i18n-wrap workflow scans and wraps user-facing strings with the right i18n function. |
| "Check these locale files for drift" | i18n-validate reports missing keys, placeholder mismatches, and malformed plurals. |
| "Convert en.json to Android XML" | i18n-convert converts between formats and warns before lossy conversions. |
| "Pseudo-translate before we pay for real translation" | i18n-pseudo generates a fake locale to expose layout and encoding bugs. |
| "Review the existing i18n wrapping" | i18n-review audits for over/under-wrapping and hardcoded values without writing. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/i18n-agent/i18nstack/main/localize-ja/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/i18n-agent/i18nstack/main/i18n-validate/SKILL.md | head -12
```

After a clone, run the setup script and confirm the CLI tools are on your PATH with `i18n-validate --help`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| localize-es | Pass | Pass | Pass |
| localize-de | Pass | Pass | Pass |
| localize-fr | Pass | Pass | Pass |
| localize-tr | Pass | Pass | Pass |
| i18n-validate | Pass | Pass | Pass |
| localize-ru | Pass | Pass | Pass |
| localize-pt | Pass | Pass | Pass |
| localize-zh | Pass | Pass | Pass |
| localize-ja | Pass | Pass | Pass |
| localize-no | Pass | Pass | Pass |
| localize-ar | Pass | Pass | Pass |
| i18n-review | Pass | Pass | Pass |
| i18n-pseudo | Pass | Pass | Pass |
| localize-th | Pass | Pass | Pass |
| localize-ko | Pass | Pass | Pass |
| localize-hi | Pass | Pass | Pass |
| localize-lt | Pass | Pass | Pass |
| localize-it | Pass | Pass | Pass |
| localize-uk | Pass | Pass | Pass |
| localize-id | Pass | Pass | Pass |

The sample covers 20 of 55 indexed listings, for 60 Pass and no Warn or Fail across the three scanners. All sampled skills are clean on every scanner.

## Limitations

- Snapshot data, verified 2026-12-21: 1,895 combined installs across 55 indexed listings; 11 GitHub stars; MIT license; last pushed 2026-10-22. Counts drift over time.
- The full toolset needs the clone plus setup path, not just a skills.sh install, because the CLI tools and slash commands live outside the skill definitions.
- Codex uses a different skill format, so setup writes adapter skills to its own directories rather than reusing the Claude or Grok layout.
- Only 20 of 55 listings are sampled for security verdicts; the remaining 35 are unverified by the scanners.
- Translation quality depends on the language skill being loaded for the target locale; a generic translation request without the matching skill skips the native-writer rules.

## Related

- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Basilic Skills - Slash Playbooks for Coding Agents](/hermes/skills/catalog/basilic-skills-setup)
- [Claude Code Toolkit - SQLAlchemy, PRD and Hooks Setup](/hermes/skills/catalog/cfircoo-claude-code-toolkit-setup)
- [DevKit - Claude Code Development Skills Toolkit Setup](/hermes/skills/catalog/curiouslearner-devkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite with `-g -y` for a full localization team, or name just the locales you ship plus the three CLI skills.
- Let i18n-pseudo prove every string flows through the i18n layer before you pay for real translation.
- Use i18n-validate in CI with JUnit output and exit codes so localization drift fails the build.
- Clone into the agent skills directory and run setup so a single `git pull` plus `./setup` updates everything.
- For multi-variant locales like Spanish, Portuguese, and Chinese, answer the variant question on first use so the skill locks the right rules.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
